#!/usr/bin/env python3
"""Standard-library psychrometric and sorbent cycle baseline simulator.

Implements:
1. Tetens/Magnus saturation vapor pressure, partial vapor pressure, absolute
   humidity, dew point, and minimum air volume per liter captured.
2. Strict first-law latent-heat energy floor enforcement (>= 2.26 MJ/L, ~0.63 kWh/L)
   rejecting any unrecovered claim below the condensation phase-change floor.
3. Representative Zeolite 13X, MOF-303, and hygroscopic hydrogel cycle estimates
   under Grand Junction high-desert conditions (10% to 20% RH).

Usage:
  python3 03_hardware/psychrometrics/sorbent_cycle_sim.py --dry-run
  python3 03_hardware/psychrometrics/sorbent_cycle_sim.py --self-test
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from dataclasses import asdict, dataclass

# First-law condensation latent-heat floor for pure water vapor (100 C, 1 atm).
LATENT_HEAT_FLOOR_MJ_PER_L = 2.26
MJ_PER_KWH = 3.6
LATENT_HEAT_FLOOR_KWH_PER_L = LATENT_HEAT_FLOOR_MJ_PER_L / MJ_PER_KWH  # ~0.6278 kWh/L

# Specific gas constant for water vapor, J/(kg*K).
RV_WATER_VAPOR = 461.5

# Standard water density approximation, kg/L.
WATER_DENSITY_KG_PER_L = 1.0


@dataclass(frozen=True)
class SorbentMaterial:
    id: str
    name: str
    source_note: str
    desorb_temp_c: float
    binding_enthalpy_mj_per_kg: float
    # Representative working uptake (kg water / kg dry sorbent) at low RH (simplified baseline for CH-10).
    uptake_10rh: float
    uptake_15rh: float
    uptake_20rh: float

    def working_uptake(self, rh_percent: float) -> float:
        if rh_percent <= 10.0:
            return self.uptake_10rh
        if rh_percent <= 15.0:
            t = (rh_percent - 10.0) / 5.0
            return self.uptake_10rh + t * (self.uptake_15rh - self.uptake_10rh)
        if rh_percent <= 20.0:
            t = (rh_percent - 15.0) / 5.0
            return self.uptake_15rh + t * (self.uptake_20rh - self.uptake_15rh)
        return self.uptake_20rh


SORBENTS: tuple[SorbentMaterial, ...] = (
    SorbentMaterial(
        id="zeolite_13x",
        name="Zeolite 13X",
        source_note="Commercial aluminosilicate baseline (high desorption enthalpy, durable)",
        desorb_temp_c=110.0,
        binding_enthalpy_mj_per_kg=3.35,
        uptake_10rh=0.14,
        uptake_15rh=0.16,
        uptake_20rh=0.18,
    ),
    SorbentMaterial(
        id="mof_303",
        name="MOF-303",
        source_note="UC Berkeley Omar Yaghi lab reference (steep low-RH step, aluminum-based)",
        desorb_temp_c=75.0,
        binding_enthalpy_mj_per_kg=2.68,
        uptake_10rh=0.22,
        uptake_15rh=0.31,
        uptake_20rh=0.36,
    ),
    SorbentMaterial(
        id="hygroscopic_hydrogel",
        name="Hygroscopic Hydrogel",
        source_note="UT Austin Guihua Yu lab reference (low-temp polymer-salt matrix)",
        desorb_temp_c=65.0,
        binding_enthalpy_mj_per_kg=2.52,
        uptake_10rh=0.10,
        uptake_15rh=0.18,
        uptake_20rh=0.28,
    ),
)


def saturation_vapor_pressure_kpa(temp_c: float) -> float:
    """Tetens/Magnus formula for saturation vapor pressure over liquid water (kPa)."""
    return 0.61078 * math.exp((17.27 * temp_c) / (temp_c + 237.3))


def vapor_pressure_kpa(temp_c: float, rh_percent: float) -> float:
    if not (0.0 < rh_percent <= 100.0):
        raise ValueError(f"rh_percent must be in (0, 100], got {rh_percent}")
    return saturation_vapor_pressure_kpa(temp_c) * (rh_percent / 100.0)


def dew_point_c(temp_c: float, rh_percent: float) -> float:
    """Inverse Magnus dew-point temperature (C)."""
    es = saturation_vapor_pressure_kpa(temp_c)
    ea = es * (rh_percent / 100.0)
    gamma = math.log(ea / 0.61078)
    return (237.3 * gamma) / (17.27 - gamma)


def absolute_humidity_g_per_m3(temp_c: float, rh_percent: float) -> float:
    """Ideal-gas absolute humidity in g water vapor per m3 air."""
    ea_pa = vapor_pressure_kpa(temp_c, rh_percent) * 1000.0
    temp_k = temp_c + 273.15
    rho_kg_m3 = ea_pa / (RV_WATER_VAPOR * temp_k)
    return rho_kg_m3 * 1000.0


def check_energy_claim(
    claimed_mj_per_l: float,
    stages: int = 1,
    recovery_efficiency: float = 0.0,
) -> dict[str, object]:
    """Enforce first-law latent-heat floor (>= 2.26 MJ/L per unrecovered stage).

    For single-stage systems (stages == 1 or recovery_efficiency == 0.0), any
    claim below LATENT_HEAT_FLOOR_MJ_PER_L is rejected outright. Multi-stage
    systems (inspired by MIT dual-stage heat recovery) must stay above the
    thermodynamically recoverable lower bound computed with explicit stage count
    and heat-recovery efficiency (< 1.0).
    """
    if stages < 1:
        raise ValueError("stages must be >= 1")
    if not (0.0 <= recovery_efficiency < 1.0):
        raise ValueError("recovery_efficiency must be in [0.0, 1.0)")

    if stages == 1 or recovery_efficiency == 0.0:
        min_external_mj_per_l = LATENT_HEAT_FLOOR_MJ_PER_L
    else:
        # Geometric heat-recycling factor: 1 + r + r^2 + ... + r^(n-1)
        effective_stages = sum(recovery_efficiency**k for k in range(stages))
        min_external_mj_per_l = LATENT_HEAT_FLOOR_MJ_PER_L / effective_stages

    accepted = claimed_mj_per_l + 1e-9 >= min_external_mj_per_l
    return {
        "accepted": accepted,
        "claimed_mj_per_l": round(claimed_mj_per_l, 4),
        "claimed_kwh_per_l": round(claimed_mj_per_l / MJ_PER_KWH, 4),
        "per_stage_phase_floor_mj_per_l": LATENT_HEAT_FLOOR_MJ_PER_L,
        "min_external_mj_per_l": round(min_external_mj_per_l, 4),
        "min_external_kwh_per_l": round(min_external_mj_per_l / MJ_PER_KWH, 4),
        "stages": stages,
        "recovery_efficiency": recovery_efficiency,
        "reason": (
            "OK: meets first-law latent-heat floor"
            if accepted
            else "REJECTED: below first-law latent-heat floor (no free energy or perpetual yield)"
        ),
    }


def simulate_cycle(
    material: SorbentMaterial,
    ambient_temp_c: float,
    rh_percent: float,
    sorbent_mass_kg: float = 5.0,
    cycles_per_day: int = 1,
    capture_fraction: float = 0.72,
    stages: int = 1,
    recovery_efficiency: float = 0.0,
) -> dict[str, object]:
    """Compute representative daily yield and thermal energy floor for one sorbent bed."""
    if material.binding_enthalpy_mj_per_kg < LATENT_HEAT_FLOOR_MJ_PER_L:
        raise ValueError(f"{material.id}: binding enthalpy below latent-heat floor")
    abs_hum = absolute_humidity_g_per_m3(ambient_temp_c, rh_percent)
    uptake = material.working_uptake(rh_percent)
    water_per_cycle_l = sorbent_mass_kg * uptake * capture_fraction / WATER_DENSITY_KG_PER_L
    daily_yield_l = water_per_cycle_l * cycles_per_day

    # Air volume required if bed removes 50% of incoming moisture.
    effective_removal_g_m3 = max(abs_hum * 0.5, 1e-6)
    air_m3_per_l = 1000.0 / effective_removal_g_m3

    if stages > 1 and recovery_efficiency > 0.0:
        effective_stages = sum(recovery_efficiency**k for k in range(stages))
        external_mj_per_l = material.binding_enthalpy_mj_per_kg / effective_stages
    else:
        external_mj_per_l = material.binding_enthalpy_mj_per_kg

    gate = check_energy_claim(external_mj_per_l, stages=stages, recovery_efficiency=recovery_efficiency)
    if not gate["accepted"]:
        raise RuntimeError(f"Internal error: {material.id} failed thermodynamic floor check: {gate}")

    return {
        "material": material.id,
        "ambient_temp_c": ambient_temp_c,
        "rh_percent": rh_percent,
        "dew_point_c": round(dew_point_c(ambient_temp_c, rh_percent), 2),
        "absolute_humidity_g_per_m3": round(abs_hum, 2),
        "min_air_m3_per_l_at_50pct_removal": round(air_m3_per_l, 1),
        "sorbent_mass_kg": sorbent_mass_kg,
        "cycles_per_day": cycles_per_day,
        "estimated_yield_l_per_day": round(daily_yield_l, 3),
        "specific_yield_l_per_kg_day": round(daily_yield_l / sorbent_mass_kg, 3),
        "external_thermal_mj_per_l": round(external_mj_per_l, 3),
        "external_thermal_kwh_per_l": round(external_mj_per_l / MJ_PER_KWH, 3),
        "daily_thermal_input_kwh": round((daily_yield_l * external_mj_per_l) / MJ_PER_KWH, 3),
        "floor_check": gate["reason"],
    }


def run_grand_junction_baseline() -> dict[str, object]:
    results = []
    # Grand Junction overnight/morning reference temperature ~18 C across 10%, 15%, 20% RH.
    for mat in SORBENTS:
        for rh in (10.0, 15.0, 20.0):
            results.append(simulate_cycle(mat, ambient_temp_c=18.0, rh_percent=rh, sorbent_mass_kg=5.0, cycles_per_day=1))
    return {
        "status": "ok",
        "mode": "dry-run",
        "latent_heat_floor_mj_per_l": LATENT_HEAT_FLOOR_MJ_PER_L,
        "latent_heat_floor_kwh_per_l": round(LATENT_HEAT_FLOOR_KWH_PER_L, 4),
        "location_reference": "Grand Junction, CO (Zeolite Plateau, 10% to 20% RH)",
        "sorbents": [asdict(s) for s in SORBENTS],
        "simulations": results,
    }


def self_test() -> int:
    failures: list[str] = []

    # 1. Tetens/Magnus anchor checks: 0 C -> ~0.611 kPa, 20 C -> ~2.338 kPa, 100 C -> ~101.3 kPa
    es0 = saturation_vapor_pressure_kpa(0.0)
    es20 = saturation_vapor_pressure_kpa(20.0)
    es100 = saturation_vapor_pressure_kpa(100.0)
    if not (0.60 <= es0 <= 0.62):
        failures.append(f"es(0 C) out of range: {es0}")
    if not (2.30 <= es20 <= 2.38):
        failures.append(f"es(20 C) out of range: {es20}")
    if not (99.0 <= es100 <= 103.5):
        failures.append(f"es(100 C) out of range: {es100}")

    # 2. Reject single-stage claims below 2.26 MJ/L (~0.63 kWh/L)
    for bad in (0.0, 0.5, 1.5, 2.25):
        res = check_energy_claim(bad, stages=1, recovery_efficiency=0.0)
        if res["accepted"]:
            failures.append(f"incorrectly accepted sub-floor single-stage claim {bad} MJ/L")

    # 3. Accept valid single-stage claim at or above 2.26 MJ/L
    if not check_energy_claim(2.26, stages=1, recovery_efficiency=0.0)["accepted"]:
        failures.append("rejected valid 2.26 MJ/L single-stage claim")

    # 4. Dual-stage with 0.7 recovery allows external heat down to 2.26 / 1.7 = 1.329 MJ/L, rejects 1.0 MJ/L
    if check_energy_claim(1.0, stages=2, recovery_efficiency=0.7)["accepted"]:
        failures.append("incorrectly accepted 1.0 MJ/L dual-stage claim")
    if not check_energy_claim(1.6, stages=2, recovery_efficiency=0.7)["accepted"]:
        failures.append("rejected valid 1.6 MJ/L dual-stage claim")

    # 5. Reject impossible recovery_efficiency >= 1.0
    try:
        check_energy_claim(1.0, stages=2, recovery_efficiency=1.0)
        failures.append("did not raise ValueError for recovery_efficiency == 1.0")
    except ValueError:
        pass

    # 6. Check all baseline simulations succeed and stay strictly positive & physical
    payload = run_grand_junction_baseline()
    if len(payload["simulations"]) != 9:
        failures.append(f"expected 9 baseline simulations, got {len(payload['simulations'])}")
    for row in payload["simulations"]:
        if row["estimated_yield_l_per_day"] <= 0.0:
            failures.append(f"non-positive yield in {row}")
        if row["external_thermal_mj_per_l"] < LATENT_HEAT_FLOOR_MJ_PER_L:
            failures.append(f"single-stage simulation violated latent-heat floor: {row}")

    # 7. Dew point at 100% RH must equal ambient temp
    dp = dew_point_c(22.0, 100.0)
    if abs(dp - 22.0) > 0.05:
        failures.append(f"dew point at 100% RH mismatch: {dp}")

    if failures:
        for f in failures:
            print(f"self-test: FAIL: {f}", file=sys.stderr)
        return 1
    print("self-test: PASS (Tetens/Magnus, latent-heat floor >= 2.26 MJ/L, dual-stage bound, 9 Grand Junction cycles)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Psychrometric and sorbent cycle baseline simulator.")
    parser.add_argument("--dry-run", action="store_true", help="Print baseline Grand Junction simulation JSON.")
    parser.add_argument("--self-test", action="store_true", help="Run physics and thermodynamic floor self-tests.")
    parser.add_argument("--temp-c", type=float, default=18.0, help="Ambient temperature (C).")
    parser.add_argument("--rh", type=float, default=15.0, help="Relative humidity (percent).")
    parser.add_argument("--claim-mj-per-l", type=float, default=None, help="Verify a claimed external thermal input (MJ/L).")
    parser.add_argument("--stages", type=int, default=1, help="Heat-recovery stage count.")
    parser.add_argument("--recovery", type=float, default=0.0, help="Inter-stage heat-recovery efficiency [0, 1).")
    args = parser.parse_args()

    if args.self_test:
        return self_test()

    if args.claim_mj_per_l is not None:
        gate = check_energy_claim(args.claim_mj_per_l, stages=args.stages, recovery_efficiency=args.recovery)
        print(json.dumps(gate, indent=2))
        return 0 if gate["accepted"] else 1

    if args.dry_run:
        print(json.dumps(run_grand_junction_baseline(), indent=2))
        return 0

    sims = [simulate_cycle(m, ambient_temp_c=args.temp_c, rh_percent=args.rh) for m in SORBENTS]
    print(json.dumps({"status": "ok", "temp_c": args.temp_c, "rh_percent": args.rh, "simulations": sims}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
