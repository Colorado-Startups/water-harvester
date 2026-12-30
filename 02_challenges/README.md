# Grand Challenges (`CH-01` to `CH-10`)

Ten open physics, materials, and engineering challenges separating today's benchtop solar sorbents from reliable **Aqua Pod**, **Aqua Array**, and **Aqua Station** systems. Every challenge obeys the `0.63 kWh/L` (`2.26 MJ/L`) per-stage latent-heat floor and keeps dry-air drinking-water capture separate from ZLD desalination of saline runoff.

```mermaid
flowchart LR
  CH10["CH-10<br/>Isotherm DB"] --> CH01["CH-01<br/>Rapid-Cycle Beds"]
  CH03["CH-03<br/>Zeolite & Hydrogels"] --> CH01
  CH01 --> CH02["CH-02<br/>Latent-Heat Recovery"]
  CH05["CH-05<br/>Night Sky Cooling"] --> CH02
  CH06["CH-06<br/>Dust & Low-RH Airflow"] --> CH01
  CH02 --> CH08["CH-08<br/>Sub-$500 Bench Rig"]
  CH07["CH-07<br/>Mineralization & UV"] --> CH08
  CH08 --> CH09["CH-09<br/>Orchard Integration"]
  CH04["CH-04<br/>ZLD Mancos Shale"] --> CH09
```

| ID | Challenge | Horizon Clock | Track |
| --- | --- | --- | --- |
| [`CH-01`](CH-01_rapid_cycle_sorbent_beds.md) | Rapid-cycle sorbent beds moving from 1 to 3 L/kg/day toward 10x daily yield goals | Clock 2/3 | Track A: AWH |
| [`CH-02`](CH-02_multistage_latent_heat_recovery.md) | Multi-stage latent-heat recovery under low-grade solar thermal input (60 to 85 C) | Clock 2/3 | Track A: Thermal |
| [`CH-03`](CH-03_food_safe_zeolite_and_hydrogel_durability.md) | Food-safe, UV-stable, dust-resistant cheap aluminosilicate zeolites and hydrogels | Clock 2/3 | Track A: Materials |
| [`CH-04`](CH-04_zld_mancos_shale_desalination.md) | Zero-liquid-discharge solar interfacial distillation for Mancos Shale salinity | Clock 2/3 | Track B: ZLD |
| [`CH-05`](CH-05_passive_radiative_sky_cooling.md) | Passive radiative sky-cooling condensers for clear high-desert nights | Clock 2 | Track A: Thermal |
| [`CH-06`](CH-06_dust_fouling_and_low_rh_airflow.md) | Dust fouling protection and low-pressure-drop airflow at 10% to 20% RH | Clock 2 | Track A: Mechanical |
| [`CH-07`](CH-07_potable_mineralization_and_uv_safety.md) | Potable remineralization, UV-C LED disinfection, and taste/safety assurance | Clock 1/2 | Track A: Water Quality |
| [`CH-08`](CH-08_sub_500_bench_telemetry_rig.md) | Sub-`$500` open-source Grand Junction bench demonstrator and telemetry rig | Clock 2 | Track A: Field Rig |
| [`CH-09`](CH-09_modular_orchard_and_greenhouse_integration.md) | Modular Aqua Array integration for Palisade orchards and closed greenhouses | Clock 2/3 | Track A + B (Isolated) |
| [`CH-10`](CH-10_open_isotherm_database_and_psychrometrics.md) | Open isotherm database and standardized psychrometric simulation benchmarks | Clock 1/2 | Shared Software |
