# CH-08: Sub-$500 Bench Telemetry Rig

## Problem Statement
Without open, repeatable outdoor measurements, atmospheric water harvesting claims drift into anecdote and optimism. Community builders need an affordable, replicable Grand Junction benchtop demonstrator that measures real grams of water collected alongside exact sunlight, temperature, and humidity inputs.

## Current State
Clock 2 priority (2026). Low-cost microcontrollers, calibrated temperature/RH sensors, load cells, and DIY pyranometers are widely accessible, but no standardized open-source Grand Junction solar zeolite rig bundles a sub-`$500` bill of materials, enclosure CAD, wiring diagram, and CSV telemetry schema under one public repo.

## Target Goal
Clock 2 milestone (`2026 to 2028`): build, publish, and run a sub-`$500` open-source Grand Junction benchtop solar zeolite test rig logging daily water mass (`g` and `L/day`), bed/condenser/ambient temperatures (`C`), relative humidity (`% RH`), and solar irradiance (`W/m2`), plus explicit comparison against the `0.63 kWh/L` (`2.26 MJ/L`) latent-heat floor.

## How to Contribute
- Draft an itemized BOM with current retail prices keeping total parts cost under `$500` (shipping and tools noted separately).
- Define a clean CSV/JSON telemetry schema linking directly to `03_hardware/psychrometrics/sorbent_cycle_sim.py`.
- Volunteer a backyard, rooftop, or makerspace site in Mesa County for synchronized seasonal logging.
