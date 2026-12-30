# 3D Vision Pipeline & Provenance

This folder tracks procedural 3D concept geometry, headless Blender exports, and asset provenance metadata for the Water Harvester scaling tiers (**Aqua Pod**, **Aqua Array**, and **Aqua Station**).

## Approved open-source community tools

| Tool | Purpose | License Compatibility |
| --- | --- | --- |
| **Blender** (`blender/generate_harvester_scenes.py`) | Procedural solar glazing, sorbent trays, condenser fins, brine channels, GLB exports | CC0 1.0 outputs |
| **`build123d` / FreeCAD** (`03_hardware/mechanical_cad/`) | Parametric, Git-diffable mechanical CAD (STEP/STL) | CC0 1.0 outputs |
| **Python stdlib** (`03_hardware/psychrometrics/`) | Tetens/Magnus psychrometrics and first-law latent-heat floor simulator | CC0 1.0 OR 0BSD |
| **Three.js (vendored MIT)** (`viewer/`) | Zero-CDN interactive browser 3D Explorer on GitHub Pages | MIT (`LICENSES/MIT-threejs.txt`) |

## Note on Meshy Pro

Colorado Startups maintains a Meshy Pro subscription for brand artwork (`Colorado-Startups/brand` `art/LICENSES.md`). Per Meshy ToS 2.6 ("Brand art only"), required FIBO 2.0 input rules, and pending training opt-out confirmation, this repository uses **100% open procedural tooling (`Blender`, `build123d`, `Three.js`)** for v1 (`$0` extra spend). Any future Meshy exploration waits for explicit ToS scope confirmation and completed opt-out verification.

## Provenance rule

Every new 3D, CAD, or simulation asset must be logged in `05_3d_vision/provenance.json` with `asset`, `tool`, `license`, `ai_generated`, and `source_notes`. `04_tools/check_repo_integrity.py` validates this schema and enforces the `#001970` navy ink floor across both `viewer/` and `05_3d_vision/`.
