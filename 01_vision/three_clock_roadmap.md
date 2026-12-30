# Three-Clock Roadmap

Honest sequencing keeps community hardware credible. Water Harvester never blurs what operates today (Clock 1) with what is piloting or standing up (Clock 2) or what remains a 5 to 20 year frontier goal (Clock 3).

```mermaid
flowchart LR
  C1["Clock 1: Operating Today<br/>Tetens psychrometrics · Zeolite 13X<br/>build123d · Blender · Three.js<br/>CMU Hutchins Water Center"] --> C2["Clock 2: 2026 to 2028<br/>Sub-$500 Grand Junction bench rig<br/>Open isotherm dataset · Logged RH/sun<br/>Modular orchard Aqua Array pilot"]
  C2 --> C3["Clock 3: 2031 to 2046<br/>Aqua Station watershed bank<br/>ZLD Mancos Shale mineral recovery<br/>10x rapid-cycle sorbent yield goal"]
```

| Clock | Timeframe | What Is True / Target | Key Proof or Milestone |
| --- | --- | --- | --- |
| **Clock 1: Operating today** | `2026` | Classical psychrometrics (Tetens/Magnus vapor pressure, `2.26 MJ/kg` latent heat), commercial aluminosilicate zeolites (e.g., Zeolite 13X), passive air-cooled condensers, UV-C LED disinfection, and open tools (`build123d`, Blender, Three.js, Python stdlib) run today. CMU's Ruth Powell Hutchins Water Center, Mesa County's RAPIDS consortium, and Skyhook Solar operate in Grand Junction. | This repository's parametric envelopes, first-law psychrometric simulator (`sorbent_cycle_sim.py`), interactive zero-CDN 3D Explorer, and open challenge catalog. |
| **Clock 2: Piloting and standing up** | `2026 to 2028` | Standing up a sub-`$500` open-source Grand Junction benchtop solar zeolite demonstrator logging liters/day, ambient temperature, relative humidity, bed temperature, and solar irradiance. Integrating dual-stage heat recovery ideas (inspired by MIT's published lab prototypes) and developing a modular **Aqua Array** orchard/greenhouse pilot with separated runoff desalination testing near Palisade. | Published 90-day open telemetry CSV from the Grand Junction bench rig; validated BOM under `$500`; community-contributed isotherm database covering Zeolite 13X, MOF-303, and hydrogels. |
| **Clock 3a: 5-year horizon** | `~2031` | Field-hardened multi-stage **Aqua Pod** and **Aqua Array** designs resisting high-desert dust fouling and UV degradation. Reliable solar interfacial brine concentration for Mancos Shale drainage at ranch/orchard scale (all open engineering goals). | Multi-season durability logs across summer heat and winter freeze-thaw cycles in Mesa County. |
| **Clock 3b: 10 to 20-year horizon** | `2036 to 2046` | Watershed-scale **Aqua Station** water banks, zero-liquid-discharge crystallizer towers recovering clean mineral cakes from saline irrigation return flows, and rapid-cycle sorbent beds moving from `1 to 3 L/kg/day` baselines toward `10x` daily yield goals (subject to the `0.63 kWh/L` thermodynamic floor per stage). | Complete open-source municipal/watershed blueprint verified against real water-balance and life-cycle cost data. |

## Standing honesty rules

- **Respect the first law across all three clocks.** Every yield milestone pairs liters/day with measured collector area (`m2`), solar irradiance (`kWh/m2/day`), ambient RH/temperature, and number of heat-recovery stages.
- **Keep AWH and ZLD separate.** Benchtop potable air-capture progress (Clock 2) does not automatically prove large-scale Mancos Shale desalination economics (Clock 2/3).
- **Label goals as goals.** A `10x` daily yield target or sub-`$500` rig budget is a design target until measured on hardware and documented with receipts and raw logs.
