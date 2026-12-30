#!/usr/bin/env python3
"""Parametric mechanical CAD starter for Water Harvester (build123d).

Defines the shared modular solar sorbent cartridge and all three scaling tiers:
aqua_pod (Track A potable unit), aqua_array (Track A AWH bays + isolated Track B
brine channel), and aqua_station (watershed collector bank + ZLD crystallizer bay).

All dimensions are millimeters and represent community v0.1 design goals.

Run stdlib validation (CI default):
  python3 03_hardware/mechanical_cad/harvester_envelopes.py --dry-run

Run STEP/STL export (cloud runner or local build123d env):
  python3 03_hardware/mechanical_cad/harvester_envelopes.py --out build/
"""

from __future__ import annotations

import argparse
import importlib.metadata
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True)
class HarvesterDims:
    name: str
    width_mm: float
    depth_mm: float
    height_mm: float
    wall_mm: float
    cartridge_slots: int
    condenser_fins: int = 0
    has_isolated_brine_channel: bool = False
    zld_crystallizer_towers: int = 0


SORBENT_CARTRIDGE = HarvesterDims(
    name="sorbent_cartridge",
    width_mm=600.0,
    depth_mm=400.0,
    height_mm=65.0,
    wall_mm=3.0,
    cartridge_slots=1,
)

TIERS: tuple[HarvesterDims, ...] = (
    HarvesterDims(
        name="aqua_pod",
        width_mm=760.0,
        depth_mm=560.0,
        height_mm=980.0,
        wall_mm=4.0,
        cartridge_slots=2,
        condenser_fins=12,
        has_isolated_brine_channel=False,
    ),
    HarvesterDims(
        name="aqua_array",
        width_mm=2400.0,
        depth_mm=1400.0,
        height_mm=1850.0,
        wall_mm=6.0,
        cartridge_slots=12,
        condenser_fins=28,
        has_isolated_brine_channel=True,
    ),
    HarvesterDims(
        name="aqua_station",
        width_mm=6000.0,
        depth_mm=4200.0,
        height_mm=3600.0,
        wall_mm=12.0,
        cartridge_slots=48,
        condenser_fins=64,
        has_isolated_brine_channel=True,
        zld_crystallizer_towers=2,
    ),
)


def validate_specs() -> list[str]:
    errs: list[str] = []
    if SORBENT_CARTRIDGE.width_mm <= 2 * SORBENT_CARTRIDGE.wall_mm:
        errs.append("SORBENT_CARTRIDGE width too thin for walls")
    if SORBENT_CARTRIDGE.height_mm <= 2 * SORBENT_CARTRIDGE.wall_mm:
        errs.append("SORBENT_CARTRIDGE height too thin for walls")
    for tier in TIERS:
        if tier.wall_mm <= 0.0:
            errs.append(f"{tier.name}: wall_mm must be > 0")
            continue
        inner_w = tier.width_mm - 2 * tier.wall_mm
        inner_d = tier.depth_mm - tier.wall_mm
        inner_h = tier.height_mm - 2 * tier.wall_mm
        if inner_w < SORBENT_CARTRIDGE.width_mm:
            errs.append(f"{tier.name}: inner width {inner_w} mm < cartridge width {SORBENT_CARTRIDGE.width_mm} mm")
        if inner_d < SORBENT_CARTRIDGE.depth_mm:
            errs.append(f"{tier.name}: inner depth {inner_d} mm < cartridge depth {SORBENT_CARTRIDGE.depth_mm} mm")
        if inner_h < SORBENT_CARTRIDGE.height_mm:
            errs.append(f"{tier.name}: inner height {inner_h} mm < cartridge height {SORBENT_CARTRIDGE.height_mm} mm")
        if tier.cartridge_slots < 1:
            errs.append(f"{tier.name}: must hold at least 1 cartridge slot")
        if tier.name == "aqua_pod" and tier.has_isolated_brine_channel:
            errs.append("aqua_pod must remain Track A potable dry-air capture only (no brine channel)")
        if tier.name == "aqua_station" and tier.zld_crystallizer_towers < 2:
            errs.append("aqua_station requires >= 2 dual-loop ZLD crystallizer towers")
    return errs


def build_cad(out_dir: Path) -> dict[str, object]:
    import build123d as bd  # imported lazily so --dry-run stays stdlib-only

    bd_version = importlib.metadata.version("build123d")
    out_dir.mkdir(parents=True, exist_ok=True)
    exported: list[str] = []
    solids: list[dict[str, object]] = []

    def _validate_and_export(name: str, part: object) -> None:
        if not bool(getattr(part, "is_valid", False)):
            raise RuntimeError(f"{name}: exported B-Rep solid is invalid")
        vol = float(getattr(part, "volume", 0.0))
        if vol <= 0.0:
            raise RuntimeError(f"{name}: exported B-Rep solid has non-positive volume ({vol})")
        step_path = out_dir / f"{name}.step"
        stl_path = out_dir / f"{name}.stl"
        bd.export_step(part, str(step_path))
        bd.export_stl(part, str(stl_path))
        if step_path.stat().st_size <= 0 or stl_path.stat().st_size <= 0:
            raise RuntimeError(f"{name}: exported STEP or STL file is empty")
        exported.extend([str(step_path), str(stl_path)])
        solids.append(
            {
                "name": name,
                "is_valid": True,
                "volume_mm3": round(vol, 2),
                "step_bytes": step_path.stat().st_size,
                "stl_bytes": stl_path.stat().st_size,
            }
        )

    with bd.BuildPart() as cartridge:
        bd.Box(SORBENT_CARTRIDGE.width_mm, SORBENT_CARTRIDGE.depth_mm, SORBENT_CARTRIDGE.height_mm)
        # Sorbent bed recess (open to solar glazing) and rear vapor exhaust manifold slot.
        with bd.Locations((0.0, 0.0, 12.0)):
            bd.Box(
                SORBENT_CARTRIDGE.width_mm - 2 * 18.0,
                SORBENT_CARTRIDGE.depth_mm - 2 * 18.0,
                42.0,
                mode=bd.Mode.SUBTRACT,
            )
        with bd.Locations((0.0, SORBENT_CARTRIDGE.depth_mm / 2.0 - 12.0, -8.0)):
            bd.Box(220.0, 24.0, 24.0, mode=bd.Mode.SUBTRACT)
    _validate_and_export(SORBENT_CARTRIDGE.name, cartridge.part)

    for tier in TIERS:
        with bd.BuildPart() as shell:
            bd.Box(tier.width_mm, tier.depth_mm, tier.height_mm)
            with bd.Locations((0.0, -tier.wall_mm, 0.0)):
                bd.Box(
                    tier.width_mm - 2 * tier.wall_mm,
                    tier.depth_mm,
                    tier.height_mm - 2 * tier.wall_mm,
                    mode=bd.Mode.SUBTRACT,
                )
            if tier.has_isolated_brine_channel:
                # Exterior Track B solar interfacial brine trough kept physically separated from Track A.
                trough_w = tier.width_mm * 0.88
                trough_d = max(tier.depth_mm * 0.16, 180.0)
                trough_h = max(tier.height_mm * 0.12, 160.0)
                with bd.Locations((0.0, -(tier.depth_mm / 2.0 + trough_d / 2.0 + 40.0), -tier.height_mm / 2.0 + trough_h / 2.0)):
                    bd.Box(trough_w, trough_d, trough_h)
            if tier.zld_crystallizer_towers:
                tower_r = 320.0
                tower_h = tier.height_mm * 0.92
                offset_x = tier.width_mm / 2.0 + tower_r + 180.0
                for idx in range(tier.zld_crystallizer_towers):
                    sy = -600.0 + idx * 1200.0
                    with bd.Locations((offset_x, sy, -tier.height_mm / 2.0 + tower_h / 2.0)):
                        bd.Cylinder(radius=tower_r, height=tower_h)
        _validate_and_export(tier.name, shell.part)

    return {"build123d_version": bd_version, "files": exported, "solids": solids}


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate or export parametric Water Harvester CAD.")
    parser.add_argument("--dry-run", action="store_true", help="Validate dimensions and track separation without build123d.")
    parser.add_argument("--out", type=Path, default=Path("build"), help="Output directory for STEP/STL.")
    args = parser.parse_args()

    errs = validate_specs()
    if errs:
        for e in errs:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    if args.dry_run:
        payload = {
            "status": "ok",
            "mode": "dry-run",
            "sorbent_cartridge": asdict(SORBENT_CARTRIDGE),
            "tiers": [asdict(t) for t in TIERS],
        }
        print(json.dumps(payload, indent=2))
        return 0

    result = build_cad(args.out)
    print(json.dumps({"status": "ok", "mode": "build", **result}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
