# Psychrometrics & Sorbent Cycle Simulator

Standard-library Python simulator anchoring every Water Harvester yield claim to the first law of thermodynamics: condensing `1 L` (`1 kg`) of water vapor moves at least **`2.26 MJ` (`0.63 kWh`)** of latent heat.

## What `sorbent_cycle_sim.py` computes

- **Tetens/Magnus saturation vapor pressure** (`kPa`), partial vapor pressure, dew-point temperature (`C`), absolute humidity (`g/m3`), and minimum air volume (`m3/L`) required at `10% to 20% RH`.
- **First-law energy floor guard** (`check_energy_claim`): rejects any single-stage claim below `2.26 MJ/L` (`0.63 kWh/L`) and transparently separates *gross phase-change latent heat* from *external solar heat* when multi-stage heat recovery recycles condensation energy.
- **Representative sorbent cycle comparison** across `Zeolite 13X`, `MOF-303`, and a `Hygroscopic Hydrogel` at Grand Junction high-desert conditions (`10%`, `15%`, and `20% RH`).

```bash
python3 03_hardware/psychrometrics/sorbent_cycle_sim.py --dry-run
python3 03_hardware/psychrometrics/sorbent_cycle_sim.py --self-test
```

Note: Representative isotherm parameters are simplified starting baselines for community benchmarking (`CH-10`), not certified vendor or peer-reviewed datasheet tables.
