# CH-10: Open Isotherm Database and Psychrometrics

## Problem Statement
Water uptake curves (isotherms) for zeolites, MOF-303, and hygroscopic hydrogels are scattered across paywalled papers, inconsistent units, and single-temperature plots. Builders comparing two materials often accidentally mix mass-fraction bases, ignore desorption enthalpy, or project unrealistic yields at `10% to 20% RH`.

## Current State
Clock 1/2 foundation (2026). `03_hardware/psychrometrics/sorbent_cycle_sim.py` implements standard-library Tetens/Magnus vapor-pressure math, a strict first-law latent-heat floor guard (`>= 2.26 MJ/L`), and representative baseline curves for Zeolite 13X, MOF-303, and a hygroscopic hydrogel. A peer-verified community dataset citing raw digitized literature curves is not yet compiled.

## Target Goal
Clock 1/2 target: grow an open, CC0-licensed JSON/CSV isotherm library storing temperature-indexed adsorption/desorption curves, cycling stability notes, binding enthalpy (`MJ/kg`), bulk cost estimates, and exact paper DOIs, validated automatically in CI against thermodynamic bounds.

## How to Contribute
- Add open-access or manually digitized adsorption/desorption curves with DOI, temperature (`C`), RH (`%`), and uptake (`g/g`) units.
- Add unit tests verifying Clausius-Clapeyron consistency and non-negative regeneration heat above `2.26 MJ/kg`.
- Cross-check simulated yields against published Mojave Desert MOF-303 and MIT dual-stage lab benchmarks.
