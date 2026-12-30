# CH-06: Dust Fouling and Low-RH Airflow

## Problem Statement
Desert air at `10% to 20% RH` holds only roughly `2 to 5 g` of water vapor per cubic meter at typical desert temperatures. Capturing even `1 L` of water requires moving `200 to 500 m3` of ambient air past the sorbent bed, carrying fine alkaline silt, cottonwood fluff, pollen, and wildfire smoke straight into delicate pores.

## Current State
Clock 2 engineering wall (2026). High-efficiency MERV/HEPA filters block fine dust but raise fan power consumption, eroding the off-grid solar energy budget. Passive convection vents stay power-free but suffer slow moisture delivery at low wind speeds and gradually accumulate fine silt layers.

## Target Goal
Clock 2 target: design a low-pressure-drop intake baffle, cleanable washable pre-mesh, and wind-assisted duct path that delivers target volumetric airflow for overnight adsorption while keeping fine particulate accumulation off the sorbent surface and capping fan energy below `5%` of the thermal energy floor.

## How to Contribute
- Compare inertial cyclone pre-separators, stainless mesh screens, and solar-chimney passive drafts in airflow estimates.
- Design tool-free snap-in dust screens inside `03_hardware/mechanical_cad/harvester_envelopes.py`.
- Document post-windstorm cleaning intervals from Western Slope outdoor test enclosures.
