# Water Harvester

Open-source community Water Harvester blueprints: solar-driven zeolite, MOF, and hydrogel atmospheric water harvesting plus zero-waste brine cleanup across 3 tiers (Aqua Pod, Aqua Array, Aqua Station).

Home region: **[Zeolite Plateau](https://github.com/Colorado-Startups/zeolite-plateau)** ([`zeolite-plateau.coloradostartups.org`](https://zeolite-plateau.coloradostartups.org)).

```mermaid
flowchart LR
  V["01_vision/<br/>5/10/20-Year Research"] --> C["02_challenges/<br/>Physics & Engineering"]
  C --> H["03_hardware/<br/>Parametric CAD & Sims"]
  H --> D["05_3d_vision/ & viewer/<br/>3D Vision + Web Explorer"]
  H --> B["Bench Demonstrator<br/>Open Test Protocol"]
```

## Quick links

| Resource | Link |
| --- | --- |
| Live 3D Explorer (GitHub Pages) | [Open Explorer](https://colorado-startups.github.io/water-harvester/) |
| Project Board (mini-plan cards) | [Open Board](https://github.com/orgs/Colorado-Startups/projects/71) |
| Discussions (ideas, Q&A, showcases) | [Discussions](https://github.com/Colorado-Startups/water-harvester/discussions) |
| Starter Issues (bugs and quick fixes) | [Issues](https://github.com/Colorado-Startups/water-harvester/issues) |
| Wiki (mirrored from `wiki/`) | [Wiki](https://github.com/Colorado-Startups/water-harvester/wiki) |
| Parent region repository | [Colorado-Startups/zeolite-plateau](https://github.com/Colorado-Startups/zeolite-plateau) |

## Repository map

| Folder | Contents |
| --- | --- |
| [`01_vision/`](01_vision/architecture.md) | Shared architecture, Three-Clock roadmap, verified research atlas, and fiction-only inspirations |
| [`02_challenges/`](02_challenges/README.md) | Open physics and engineering challenges (`CH-01` to `CH-10`) |
| [`03_hardware/`](03_hardware/mechanical_cad/README.md) | Parametric `build123d` CAD envelopes and stdlib psychrometric simulator (`>= 2.26 MJ/L` floor) |
| [`05_3d_vision/`](05_3d_vision/README.md) | Procedural Blender scene script and asset `provenance.json` ledger |
| [`viewer/`](viewer/index.html) | Zero-CDN interactive Three.js 3D Explorer deployed via `.github/workflows/pages.yml` |

## Scaling tiers (Three-Clock roadmap)

| Tier | Clock | Role |
| --- | --- | --- |
| **Aqua Pod** | Clock 1 to 2 | Off-grid solar home and emergency drinking-water unit harvesting pure water from 10% to 20% RH desert air |
| **Aqua Array** | Clock 2 | Modular orchard, ranch, and closed-loop greenhouse array combining air capture with salty runoff desalination |
| **Aqua Station** | Clock 3 | Watershed-scale water bank and zero-liquid-discharge mineral recovery station for arid communities |

Shared software layer: **Open Psychrometric & Sorbent Simulator: open dataset of zeolite, MOF-303, and hydrogel isotherms plus multi-stage latent-heat recycling calculators.**

## Regional anchors

Colorado and Gunnison river confluence, Colorado Mesa University Ruth Powell Hutchins Water Center, RAPIDS water pilot, Skyhook Solar, and Palisade high-desert orchards.

## Non-negotiable honesty guardrails

- Thermodynamics floor: condensing 1 L of water vapor moves roughly 0.63 kWh (2.26 MJ) of latent heat. Never claim free energy or perpetual yield.
- Keep dry-air drinking-water capture separate from bulk agricultural/municipal zero-waste solar desalination of salty Mancos Shale and Colorado River runoff.
- Credit MIT (Prof. Evelyn Wang lab), UC Berkeley (MOF-303), UT Austin (hygroscopic hydrogels), and USGS Shiklomanov estimates accurately.

## Open challenges (`CH-01` to `CH-10`)

See the full catalog and dependency graph in [`02_challenges/README.md`](02_challenges/README.md).

| ID | Focus area | Status |
| --- | --- | --- |
| `CH-01` | Rapid-cycle sorbent beds moving from 1 to 3 L/kg/day toward 10x daily yield goals | Open |
| `CH-02` | Multi-stage latent-heat recovery under low-grade solar thermal input (60 to 85 C) | Open |
| `CH-03` | Food-safe, UV-stable, dust-resistant cheap aluminosilicate zeolites and hydrogels | Open |
| `CH-04` | Zero-liquid-discharge solar interfacial distillation for Mancos Shale salinity | Open |
| `CH-05` | Passive radiative sky-cooling condensers for clear high-desert nights | Open |

## Contributing and licensing

See [CONTRIBUTING.md](CONTRIBUTING.md), [AGENTS.md](AGENTS.md), and [LICENSING.md](LICENSING.md). Owned docs, specs, CAD, and 3D designs are dedicated under **CC0 1.0**; code is dual-licensed **CC0 1.0 OR 0BSD**.

---

a Colorado Startups project
A joint effort with Colorado Compute
