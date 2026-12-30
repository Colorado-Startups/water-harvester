# CH-01: Rapid-Cycle Sorbent Beds

## Problem Statement
Single-cycle diurnal atmospheric water harvesters adsorb moisture overnight and desorb once under midday sun. That limits daily productivity per kilogram of sorbent, forcing bulky, expensive beds to supply household drinking water in `10% to 20% RH` desert air.

## Current State
Clock 2 baseline (2026). Mojave Desert MOF-303 field trials by UC Berkeley (Omar Yaghi lab) produced roughly `0.7 L/kg/day` at ~10% RH using ambient sunlight; lab rapid-cycle sorbent systems and literature reviews target `1 to 3 L/kg/day` when thermal mass and vapor diffusion paths are minimized. Zeolite 13X offers low material cost but requires higher regeneration temperatures than MOF-303 or tuned hydrogels.

## Target Goal
Clock 2/3 engineering goal: move modular sorbent cartridges from `1 to 3 L/kg/day` operating baselines toward `10x` daily yield goals through thin coated fins, low thermal-mass trays, and multi-cycle operation within each 24-hour window, while transparently reporting energy per liter above the `0.63 kWh/L` (`2.26 MJ/L`) latent-heat floor.

## How to Contribute
- Benchmark coated fin, monolith, and thin-bed geometries for vapor diffusion time and pressure drop inside `03_hardware/psychrometrics/`.
- Model desorption energy versus bed thermal mass for Zeolite 13X, MOF-303, and hydrogels.
- Share experimental cycle-count logs and drying curves from DIY test chambers in GitHub Discussions.
