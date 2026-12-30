# CH-02: Multi-Stage Latent-Heat Recovery

## Problem Statement
Condensing `1 L` of water vapor moves roughly `0.63 kWh` (`2.26 MJ`) of latent heat. In a single-stage solar harvester, all of that condensation heat is dumped to ambient air as waste, strictly capping liters produced per square meter of sunlight in Grand Junction's climate.

## Current State
Clock 2 lab frontier (2026). MIT (Prof. Evelyn Wang lab, LaPotin et al., *Joule* 2021) demonstrated a passive dual-stage atmospheric water harvester that recycles condensation heat from an upper stage to drive desorption in a lower stage, increasing water yield per unit solar area without violating the first law of thermodynamics.

## Target Goal
Clock 2/3 engineering goal: design an open, service-friendly 2-stage and 3-stage heat-recovery cartridge operating on low-grade solar thermal input (`60 to 85 C` for hydrogels/MOFs) with low parasitic thermal losses and clear thermodynamic accounting of external solar heat versus internally recycled heat.

## How to Contribute
- Extend `03_hardware/psychrometrics/sorbent_cycle_sim.py` to model thermal resistance across intermediate condenser-evaporator plates.
- Compare copper, aluminum, and coated stainless plate heat exchangers for cost, corrosion resistance, and food safety.
- Publish open thermal-imaging or thermocouple stack tests from bench prototypes.
