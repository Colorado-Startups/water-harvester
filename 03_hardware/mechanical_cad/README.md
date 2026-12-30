# Mechanical CAD Envelopes (`build123d`)

Parametric Python CAD definitions for the shared **Solar Sorbent Cartridge** and all three scaling tiers (community `v0.1` dimension goals, millimeters).

| Assembly | Envelope (`W x D x H mm`) | Cartridge Slots (Goal) | Track & Key Feature |
| --- | --- | --- | --- |
| `sorbent_cartridge` | `600 x 400 x 65` | 1 | Shared tray with vapor exhaust manifold pocket (`CH-01`, `CH-06`) |
| `aqua_pod` | `760 x 560 x 980` | 2 | Track A only: tilted solar glazing frame, radiative sky-cooling condenser fins, potable tank bay |
| `aqua_array` | `2400 x 1400 x 1850` | 12 | Track A AWH bays + isolated Track B solar interfacial brine channel (`CH-04`, `CH-09`) |
| `aqua_station` | `6000 x 4200 x 3600` | 48 | Clock 3 goal: watershed collector bay frame, dual-loop ZLD crystallizer towers, cistern pad |

```bash
python3 03_hardware/mechanical_cad/harvester_envelopes.py --dry-run
python3 03_hardware/mechanical_cad/harvester_envelopes.py --out build/
```
