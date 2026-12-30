# Research Atlas

Verified scientific literature, global water estimates, and regional Grand Valley anchors informing `Colorado-Startups/water-harvester`. Fiction inspirations stay strictly separated in [`scifi_inspirations.md`](scifi_inspirations.md).

## Foundational atmospheric water harvesting research

| Institution & Lab | Key Material / Architecture | Landmark Contribution | Verified Reference |
| --- | --- | --- | --- |
| **MIT (Prof. Evelyn Wang lab)** | **MOF-801** and **dual-stage adsorption** (zeolite/sorbent) | First passive solar-powered AWH device harvesting water from low-humidity air (~20% RH) under ambient sunlight (<1 sun) in collaboration with UC Berkeley; subsequent **dual-stage** design recycling condensation heat internally to drive a second desorption stage for scalable solar-driven water production. | Kim et al., *Science* (2017), DOI `10.1126/science.aam8743`; LaPotin et al., *Joule* 5(1), 166 to 182 (2021), DOI `10.1016/j.joule.2020.09.008`, "Dual-Stage Atmospheric Water Harvesting Device for Scalable Solar-Driven Water Production." |
| **UC Berkeley (Prof. Omar M. Yaghi lab)** | **MOF-303** (aluminum-based metal-organic framework) | Water-stable, microporous aluminum-based MOF designed via reticular chemistry for lower cost, steeper low-RH sorption step, and rapid cycling. Field-tested in the Mojave Desert (Twenty-Nine Palms, CA), producing roughly `0.7 L` of water per kg of MOF per day at relative humidity down to ~10% under ambient sunlight. | Fathieh et al., *Science Advances* (2018); Hanikel et al., *ACS Central Science* (2019) / UC Berkeley & LBL Mojave Desert MOF-303 field trials. |
| **UT Austin (Prof. Guihua Yu lab)** | **Hygroscopic hydrogels** and thermoresponsive polymer networks | Engineered hydrogel matrices combining hygroscopic salts or zwitterionic groups with photothermal elements to capture atmospheric moisture at low RH and release trapped water under mild solar heating. Also investigates molecularly confined hydration to reduce desorption temperature and layered cyclic harvesting architectures. | Zhao et al., *Nature Nanotechnology* (2018/2020); Zhou et al., *Science Advances* / *PNAS* studies on hygroscopic hydrogels and molecularly confined hydration for solar water harvesting. |

## Global water distribution and salinity science

| Source | Verified Estimate / Finding | Relevance to Water Harvester |
| --- | --- | --- |
| **USGS / Igor Shiklomanov (1993)** (*Water in Crisis*, ed. Peter H. Gleick, Oxford University Press) | Total global water is roughly `1.386 billion km3` (`~96.5%` saline oceans). Only **`~2.5%`** is freshwater (with `~68.7%` in ice caps/glaciers and `~30.1%` in groundwater). Freshwater lakes represent **`~0.007%`** of total water, and rivers **`~0.0002%`**. Earth's atmosphere holds approximately **`12,900 km3`** of water vapor (`~0.001%` of total water; roughly `2.5 cm` of rain if condensed globally at once), cycling roughly `495,000 km3/year` via evaporation and precipitation. | Explains why atmospheric moisture is a continuously renewed, decentralized drinking-water flux rather than a bulk reservoir capable of replacing whole river basins. |
| **USGS Upper Colorado River Basin / Grand Valley Salinity Studies** | The Cretaceous marine **Mancos Shale** formation underlies much of the Grand Valley and contains soluble salts (sodium chloride, calcium sulfate, magnesium sulfate) and trace selenium. Irrigation water percolating through Mancos Shale soils mobilizes dissolved solids back into the Colorado River via shallow groundwater and drainage, intensifying salinity during low-flow periods. Supports the federal Colorado River Basin Salinity Control Program. | Grounds **Track B (ZLD Desalination)** in real regional geology: keeping dissolved salts and selenium out of return flows matters as much as capturing clean distillate. |

## Regional Grand Valley and Western Slope anchors

| Anchor | Location | Role / Connection |
| --- | --- | --- |
| **Colorado Mesa University Ruth Powell Hutchins Water Center** | Grand Junction, CO | Regional hub for interdisciplinary research, education (including the Colorado Water Fellows Program), and public dialogue on Upper Colorado River Basin water issues. |
| **RAPIDS Water Pilot** | Mesa County / Grand Junction, CO | Locally anchored at the CMU Ruth Powell Hutchins Water Center, Mesa County's RAPIDS consortium pursues secure water management pilot strategies aimed at safeguarding the Colorado River. |
| **Skyhook Solar** | 740 Scarlet Street, Grand Junction, CO | Manufactures transportable industrial-grade solar generators (Solar Stations) in Grand Junction; demonstrates local off-grid solar hardware assembly and Rural Jump-Start manufacturing capacity. |
| **Palisade High-Desert Orchards** | Palisade, CO (Grand Valley) | Renowned high-desert orchard agriculture (peaches, vineyards) operating at the arid Colorado River valley margin; primary regional reference site for modular **Aqua Array** closed-loop water efficiency and runoff salinity control. |
| **Colorado and Gunnison River Confluence** | Grand Junction, CO | Geographic anchor of the Zeolite Plateau region; underscores seasonal river variability, irrigation diversions, and downstream water-quality obligations. |

## Thermodynamic baseline note

Standard latent heat of vaporization of pure water at `100 C` and `1 atm` is **`2.257 MJ/kg`** (`~2.26 MJ/L`, or **`0.627 kWh/L`**, rounded to **`0.63 kWh/L`** in project guardrails). Near ambient desert condensation temperatures (`20 C`), latent heat is slightly higher (`~2.45 MJ/kg`, or `0.68 kWh/L`). Water Harvester enforces `>= 2.26 MJ/L` (`0.63 kWh/L`) as the strict minimum per-stage phase-change floor in code and documentation.
