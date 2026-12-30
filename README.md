# Assessment of Scope 1 Carbon Footprint in Higher Education: A Case Study of Addis Ababa Science and Technology University (AASTU)

[![Journal](https://img.shields.io/badge/Journal-JNSI%20Vol.%202(1)%20%C2%B7%20March%202026-006699.svg)](manuscript/final_submission.pdf)
[![ISSN](https://img.shields.io/badge/ISSN-3057--3661-blue.svg)](manuscript/final_submission.pdf)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](requirements.txt)

Reproducibility archive (structured inventory & mitigation datasets, verified Python calculation script, publication figures, and finalized LaTeX/PDF manuscript) for:

> **Assessment of Scope 1 Carbon Footprint in Higher Education: A Case Study of Addis Ababa Science and Technology University**  
> **Walelign Melese**\*  
> *Department of Environmental Engineering, Addis Ababa Science and Technology University (AASTU), Addis Ababa, Ethiopia*  
> *Journal of Nature-Based Solutions and Innovations (JNSI)* · ISSN: `3057-3661` · Vol. 2(1), March 2026  
> \*Corresponding author: `hanielcj1234@gmail.com`

---

## Graphical Abstract

![AASTU Scope 1 Carbon Footprint Graphical Abstract](figures/carbon_footprint_graphical_abstract.png)

---

## Repository Structure

```text
aastu-scope1-carbon-footprint/
├── src/
│   └── reproduce_aastu_cfp.py                      # Reproduces & verifies Eqs. 1-10 and Tables 1-8
├── data/
│   ├── table1_emission_factors.csv                 # IPCC (2019) transport/stationary diesel & biomass emission factors
│   ├── table2_gwp_values.csv                       # IPCC (2014) 100-year GWP values (CH4, N2O)
│   ├── table3_scope1_baseline_inventory.csv        # 2022-2023 AASTU Scope 1 emissions by sector (1,136.0 tCO2e)
│   ├── table4_comparative_universities.csv         # International & African university Scope 1 benchmark comparison
│   ├── table5_ten_year_projection_2023_2033.csv    # 10-year geometric progression forecast (2023-2033)
│   ├── table6_afforestation_requirements.csv       # Eucalyptus globulus tree count & land area (2023 & 2033)
│   ├── table7_vehicle_electrification_cba.csv      # 6-vehicle diesel-to-EV cost-benefit & payback analysis
│   └── table8_afforestation_cost_analysis.csv      # Inflation-adjusted 10-year plug vs. field-grown seedling costs
├── figures/
│   ├── carbon_footprint_graphical_abstract.png     # Graphical abstract
│   └── study_map.png                               # Akaki-Kaliti / AASTU campus study area map (8.8852°N, 38.8098°E)
├── manuscript/
│   ├── main.tex                                    # Finalized JNSI LaTeX manuscript source
│   └── final_submission.pdf                        # Compiled JNSI Vol. 2(1) article PDF
├── outputs/
│   ├── verified_ten_year_projection.csv            # Script-verified 2023-2033 projection table
│   └── verified_summary.json                       # Machine-readable audit summary
├── CITATION.cff
├── LICENSE
├── requirements.txt
└── README.md
```

---

## Key Verified Findings

### 1. Baseline Scope 1 Inventory (2022–2023 Academic Year; ~8,000 Students)

| Emission Source | Annual Emissions (tCO₂e) | Share (%) | GHG Protocol Scope | Projected Growth Rate |
| :--- | :---: | :---: | :---: | :---: |
| **University Vehicle Fleet** | 624.8 | 55.0% | Scope 1 | 2% / yr |
| **Emergency Generators** | 277.2 | 24.4% | Scope 1 | 2% / yr |
| **Student Cafeteria Cooking** | 234.0 | 20.6% | Scope 1 | 5% / yr |
| **Total Scope 1 Emissions** | **1,136.0** | **100.0%** | **Scope 1** | **+30.3% by 2033 (`1,480.7 tCO₂e`)** |

*Per-capita Scope 1 footprint:* **0.12 tCO₂e / person**. Scope 2 (purchased electricity) was excluded because Ethiopia's national grid is ~92% hydropower, ~7% wind, and <1% geothermal.

### 2. Evaluated Mitigation Pathways & Cost-Benefit Summary

| Mitigation Strategy | Scale / Requirement | Financial Cost (Inflation-Adjusted ETB) | Key Outcome |
| :--- | :--- | :--- | :--- |
| **Afforestation (*Eucalyptus globulus*)** | 45,440 trees / 18.18 ha (2023 baseline); 59,240 trees / 23.70 ha (2033) *(abstract eucalyptus target: 58,562 trees / 23.42 ha)* | **3,251,418 ETB** (plug seedlings) vs. **670,808 ETB** (field-grown seedlings) over 10 years | Long-term carbon sequestration; field-grown seedlings cut 10-year cost by 79.4% |
| **Fleet Electrification (6 diesel vehicles → EV)** | Replace 6 high-usage diesel institutional vehicles | **3,430,000 ETB** net investment (29.0M purchase; 25.77M diesel sale); **1,248,000 ETB/yr** fuel + maintenance savings | Immediate ~55% Scope 1 reduction; **2.3-year** payback period |

---

## Quick Start & Verification

```bash
git clone https://github.com/bezaleel90/aastu-scope1-carbon-footprint.git
cd aastu-scope1-carbon-footprint
pip install -r requirements.txt
python src/reproduce_aastu_cfp.py
```

The verification script checks all baseline totals and percentage shares, computes implied annual diesel and biomass activity volumes, reproduces the 2023–2033 geometric progression (`Table 5`), verifies afforestation land/tree counts (`Table 6`), and validates vehicle electrification and seedling cost totals (`Tables 7–8`).

---

## Citation

```bibtex
@article{Melese2026AASTUCarbonFootprint,
  author  = {Melese, Walelign},
  title   = {Assessment of Scope 1 Carbon Footprint in Higher Education: A Case Study of Addis Ababa Science and Technology University},
  journal = {Journal of Nature-Based Solutions and Innovations (JNSI)},
  year    = {2026},
  month   = {mar},
  volume  = {2},
  number  = {1},
  issn    = {3057-3661}
}
```
