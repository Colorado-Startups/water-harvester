# Water Harvester Architecture

**One open psychrometric and sorbent standard scaling from an off-grid solar drinking-water pod to a watershed-scale water bank and zero-liquid-discharge (ZLD) mineral recovery station.**

This specification defines the community reference architecture for `Colorado-Startups/water-harvester` inside the [Zeolite Plateau](https://github.com/Colorado-Startups/zeolite-plateau) region. Target figures below are **horizon design goals** unless attributed to a published source in [`research_atlas.md`](research_atlas.md).

```mermaid
flowchart TB
  subgraph SIM["Shared Software Layer: Open Psychrometric & Sorbent Simulator"]
    ISO["Isotherm Library<br/>Zeolite 13X · MOF-303 · Hydrogels"]
    THERMO["First-Law Energy Gate<br/>&gt;= 0.63 kWh (2.26 MJ) / L condensed"]
    MHR["Multi-Stage Latent-Heat<br/>Recycling Calculator"]
    ISO --> THERMO --> MHR
  end

  subgraph DRY["Track A: Dry-Air Potable Capture (10% to 20% RH)"]
    POD["Aqua Pod (Clock 1 to 2)<br/>Solar sorbent home & emergency unit"]
    ARR_A["Aqua Array AWH Bays (Clock 2)<br/>Orchard & greenhouse drinking/mist water"]
  end

  subgraph ZLD["Track B: Bulk Solar Desalination (Salty Runoff)"]
    ARR_B["Aqua Array Brine Channel (Clock 2)<br/>Interfacial distillation of runoff"]
    STA["Aqua Station (Clock 3)<br/>Watershed bank + ZLD mineral recovery"]
  end

  SIM --> DRY
  SIM --> ZLD
  POD --> ARR_A
  ARR_B --> STA
```

## Non-negotiable thermodynamics floor

Condensing `1 L` (`1 kg`) of water vapor releases approximately **`0.63 kWh` (`2.26 MJ`)** of latent heat at `100 C` (and roughly `2.45 MJ/kg` near `20 C`). Sorption-based atmospheric water harvesters must also supply the binding enthalpy required to desorb water from the porous bed (`2.5` to `3.6 MJ/kg` depending on zeolite, MOF, or hydrogel chemistry) unless internal multi-stage heat recovery recycles part of the condensation heat.

- **Single-stage upper limit:** Without latent-heat recycling, every liter condensed requires at least `0.63 kWh` (`2.26 MJ`) of net thermal input.
- **Multi-stage heat recovery:** Cascading condensation heat from stage `N` to drive desorption in stage `N+1` reduces *external* solar aperture energy per liter (as demonstrated by MIT's dual-stage architecture), but never violates the `2.26 MJ/L` phase-change floor inside each stage.
- **No free energy or perpetual yield:** Any design claim implying net energy below the thermodynamic floor without explicitly stating recovered heat stages and condenser rejection temperature is rejected by `03_hardware/psychrometrics/sorbent_cycle_sim.py`.

## Strict separation: Dry-air AWH vs. ZLD desalination

Water Harvester deliberately separates two distinct physical missions so energy budgets, maintenance schedules, and water-quality rules never blur:

| Track | Feedstock | Primary Output | Energy Driver | Key Regional Context |
| --- | --- | --- | --- | --- |
| **Track A: Dry-Air AWH** | `10% to 20% RH` ambient desert air | Off-grid drinking water and emergency potable supply | Solar-thermal desorption + night radiative sky cooling | Grand Junction / Palisade high-desert air, off-grid homes, emergency kits |
| **Track B: ZLD Desalination** | Saline Mancos Shale seepage and Colorado River irrigation return runoff | Bulk agricultural/municipal water plus dry salt/mineral cakes | Solar interfacial distillation + multi-stage evaporation | Grand Valley Salinity Control Unit, selenium/sulfate-rich runoff |

Atmospheric water harvesting provides resilient drinking water where pipes do not reach. Zero-liquid-discharge solar desalination handles larger agricultural and municipal runoff volumes while keeping dissolved Mancos Shale salts out of the Colorado River.

## Shared building block: Solar Sorbent Cartridge

Every dry-air tier uses the same modular mechanical and thermal cartridge envelope (`600 x 400 x 65 mm` v0.1 goal) defined in [`03_hardware/mechanical_cad/harvester_envelopes.py`](../03_hardware/mechanical_cad/harvester_envelopes.py). Swapping an improved zeolite, MOF-303, or hydrogel tray upgrades all tiers at once.

| Subsystem | Role | Clock 1/2 Baseline (2026) | Clock 3 Horizon Goal (2031 to 2046) | Related Challenge |
| --- | --- | --- | --- | --- |
| **Solar Collector & Desorber** | Raises sorbent bed to `60 to 85 C` (hydrogels/MOFs) or higher (zeolites) using low-grade sun | Selective glazed box absorber, single daily cycle | Low-loss evacuated/aerogel collector with rapid thermal swing | `CH-01`, `CH-08` |
| **Sorbent Bed Cartridge** | Captures vapor at `10% to 20% RH` overnight and releases vapor under sunlight | Zeolite 13X pellets, lab-scale MOF-303 and hydrogel sheets | Food-safe, UV-stable, dust-resistant rapid-cycle beds (`10x` yield goal) | `CH-01`, `CH-03`, `CH-06` |
| **Heat Recovery & Condenser** | Rejects latent heat to ambient/sky and recycles condensation heat across stages | Single air-cooled fin plate; dual-stage lab prototypes (MIT) | Multi-stage latent-heat recycling paired with passive night radiative cooling | `CH-02`, `CH-05` |
| **ZLD Brine Channel** | Separates saline runoff into clean distillate and recoverable dry salts | Open solar stills and lab interfacial evaporators | Fouling-resistant multi-effect crystallizer towers for Mancos Shale water | `CH-04`, `CH-09` |
| **Potable Finish & Telemetry** | Mineralizes distillate, disinfects, and logs yield, RH, and irradiance | Inline calcite remineralization, UV-C LED, sub-`$500` logger | Autonomous water-quality monitoring feeding open isotherm database | `CH-07`, `CH-08`, `CH-10` |

## Three scaling tiers

All capacities, footprints, and yields below are **community design goals**, not shipping products.

| Tier | Clock | Role | Cartridge Slots (Goal) | Track Separation |
| --- | --- | --- | --- | --- |
| **Aqua Pod** | Clock 1 to 2 | Off-grid solar home and emergency drinking-water unit harvesting from `10% to 20% RH` desert air | 2 cartridges (`~0.5 m2` solar aperture) | Track A only (potable air capture) |
| **Aqua Array** | Clock 2 | Modular orchard, ranch, and closed-loop greenhouse rack | 12 cartridges + paired brine trough | Track A AWH bays separated from Track B runoff channel |
| **Aqua Station** | Clock 3 | Watershed-scale water bank and ZLD mineral recovery station for arid communities | 48+ cartridges per bay + crystallizer towers | Dedicated potable cisterns and isolated ZLD salt recovery loop |

### Aqua Pod (home and emergency)
A tilted solar-glazed frame built around replaceable sorbent trays, anodized aluminum radiative condenser fins, and a food-grade potable tank with calcite remineralization and UV-C polish. Designed for Grand Junction's clear high-desert sky and `10% to 20% RH` afternoon lows.

### Aqua Array (orchard and greenhouse)
A modular rack suited for Palisade orchards, ranches, and closed-loop greenhouses. Dedicated Track A sorbent bays deliver low-mineral potable and propagation water, while an isolated Track B solar interfacial channel concentrates salty agricultural runoff before it can return to the river.

### Aqua Station (watershed bank and ZLD recovery)
A community-scale solar collector bank paired with dual-loop zero-liquid-discharge crystallizer towers and elevated storage cisterns. Long-term goal: bank clean water during sunny shoulder seasons and recover dry sulfate/sodium salts from Mancos Shale drainage instead of dumping brine back into the watershed.
