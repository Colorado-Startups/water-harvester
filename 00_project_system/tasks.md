# Tasks

*Canonical work ledger for Water Harvester. Features and improvements live as mini-plan cards on [Project Board #71 ("Water Harvester")](https://github.com/orgs/Colorado-Startups/projects/71) (`Ideas`, `Next`, `Doing`, `Done` + `P0..P3`). Bounded bugs, fact verifications, and quick fixes live in [GitHub Issues](https://github.com/Colorado-Startups/water-harvester/issues) (off-board).*

```mermaid
flowchart LR
  BOARD["Project Board #71<br/>8 mini-plan cards"] --> PR["Branch + Signed Commit<br/>CI + Pinned-SHA Review"]
  ISSUES["GitHub Issues (Off-Board)<br/>0 open (#7 closed)"] --> PR
  PR --> DONE["Merged to main<br/>Wiki + Pages"]
```

## Active queue ([Project Board #71](https://github.com/orgs/Colorado-Startups/projects/71))

- **2 Next (`P0`):**
  - `01_vision`: 5/10/20-year research dossier and Three-Clock roadmap
  - `02_challenges`: Open engineering and physics challenge catalog (`CH-01` to `CH-10`)
- **4 Ideas (`P1`):**
  - `03_hardware`: Parametric CAD (`build123d`) and open physics simulation baseline
  - `05_3d_vision`: Procedural Blender vision scenes and provenance ledger
  - `viewer/`: Interactive zero-CDN Three.js 3D Explorer on GitHub Pages
  - Physical v0.1 bench demonstrator and open test protocol
- **2 Ideas (`P2`):** Contribution templates, integrity gate, and region cross-links; Wiki mirror sync and contributor onboarding walkthrough

## Closed bounded issues (off-board)

No open bounded issues. Recently closed:

| Issue | Scope | Status |
| --- | --- | --- |
| [#7](https://github.com/Colorado-Startups/water-harvester/issues/7) | Enable GitHub Pages (`Actions` source) once `viewer/` PR merges | Closed (2026-12-30 via [PR #11](https://github.com/Colorado-Startups/water-harvester/pull/11)) |

## Shipped pull requests

- **[PR #11](https://github.com/Colorado-Startups/water-harvester/pull/11) (`62cc2a9e`, merged 2026-12-30):** Added `01_vision/`, `02_challenges/` (`CH-01` to `CH-10`), `03_hardware/` (`harvester_envelopes.py`, `sorbent_cycle_sim.py`), and `05_3d_vision/` (`generate_harvester_scenes.py`, `provenance.json`). Also shipped zero-CDN Three.js `viewer/`, `.github/workflows/pages.yml`, MIT Three.js license notice, and CI dry-run/self-test steps. Closed [#7](https://github.com/Colorado-Startups/water-harvester/issues/7).

## Community links

- [Discussions](https://github.com/Colorado-Startups/water-harvester/discussions)
- [Wiki](https://github.com/Colorado-Startups/water-harvester/wiki)
- [Parent region: Zeolite Plateau](https://github.com/Colorado-Startups/zeolite-plateau) ([`zeolite-plateau.coloradostartups.org`](https://zeolite-plateau.coloradostartups.org))

---

a Colorado Startups project
A joint effort with Colorado Compute
