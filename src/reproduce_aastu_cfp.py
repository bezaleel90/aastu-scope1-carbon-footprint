#!/usr/bin/env python3
"""
Reproducibility and verification script for:
  Melese, W. (2026). Assessment of Scope 1 Carbon Footprint in Higher Education:
  A Case Study of Addis Ababa Science and Technology University.
  Journal of Nature-Based Solutions and Innovations (JNSI), Vol. 2(1), March 2026
  (ISSN: 3057-3661).

Reproduces and audits:
  - Baseline Scope 1 GHG inventory composition and implied activity data (Eqs. 1-6, Tables 1-3)
  - 10-year geometric progression emissions projection 2023-2033 (Eq. 10, Table 5)
  - Afforestation carbon sequestration tree count & land area (Eqs. 7-8, Table 6)
  - Vehicle electrification cost-benefit & operating-savings analysis (Eq. 9, Table 7)
  - Inflation-adjusted 10-year afforestation cost comparison (Table 8)
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pandas as pd


REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = REPO_ROOT / "data"
OUT_DIR = REPO_ROOT / "outputs"


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    t1 = pd.read_csv(DATA_DIR / "table1_emission_factors.csv")
    t3 = pd.read_csv(DATA_DIR / "table3_scope1_baseline_inventory.csv")
    t5 = pd.read_csv(DATA_DIR / "table5_ten_year_projection_2023_2033.csv")
    t6 = pd.read_csv(DATA_DIR / "table6_afforestation_requirements.csv")
    t7 = pd.read_csv(DATA_DIR / "table7_vehicle_electrification_cba.csv")
    t8 = pd.read_csv(DATA_DIR / "table8_afforestation_cost_analysis.csv")

    print("=" * 72)
    print("1. BASELINE SCOPE 1 CARBON FOOTPRINT INVENTORY (2022-2023)")
    print("=" * 72)
    total_cfp = float(t3["emissions_tco2e"].sum())
    assert abs(total_cfp - 1136.0) < 1e-6, f"Expected 1136.0 tCO2e, got {total_cfp}"

    ef_diesel = float(t1.loc[t1["fuel_or_source"] == "Diesel (Transport)", "emission_factor"].iloc[0])
    ef_wood = float(t1.loc[t1["fuel_or_source"] == "Biomass (Wood)", "emission_factor"].iloc[0])

    # Recompute exact shares and implied annual activity data (E = AD * EF)
    t3_check = t3.copy()
    t3_check["recomputed_pct"] = (t3_check["emissions_tco2e"] / total_cfp) * 100.0
    for _, row in t3_check.iterrows():
        assert abs(row["recomputed_pct"] - row["percentage"]) < 0.05
    implied_transport_liters = (624.8 * 1000.0) / ef_diesel
    implied_generator_liters = (277.2 * 1000.0) / ef_diesel
    implied_biomass_tons = (234.0 * 1000.0) / ef_wood

    print(f"Total Scope 1 Emissions : {total_cfp:,.1f} tCO2e (100.0%)")
    print(f"  Vehicle Fleet         : 624.8 tCO2e (55.0%) | Implied diesel: {implied_transport_liters:,.0f} L/yr")
    print(f"  Emergency Generators  : 277.2 tCO2e (24.4%) | Implied diesel: {implied_generator_liters:,.0f} L/yr")
    print(f"  Cafeteria Cooking     : 234.0 tCO2e (20.6%) | Implied wood  : {implied_biomass_tons:,.1f} t/yr")

    print("\n" + "=" * 72)
    print("2. 10-YEAR GEOMETRIC PROGRESSION PROJECTION (2023-2033, EQ. 10)")
    print("=" * 72)
    proj_rows = []
    for t in range(11):
        yr = 2023 + t
        tr = 624.8 * (1.02 ** t)
        en = 277.2 * (1.02 ** t)
        ck = 234.0 * (1.05 ** t)
        tot = tr + en + ck
        proj_rows.append(
            {
                "year": yr,
                "transport_tco2e": round(tr, 1),
                "energy_tco2e": round(en, 1),
                "cooking_tco2e": round(ck, 1),
                "total_tco2e": round(tot, 1),
            }
        )
    proj_df = pd.DataFrame(proj_rows)
    max_diff = float((proj_df["total_tco2e"] - t5["total_tco2e"]).abs().max())
    assert max_diff <= 0.15, f"Projection mismatch: max_diff={max_diff}"
    pct_growth = ((proj_df["total_tco2e"].iloc[-1] - total_cfp) / total_cfp) * 100.0
    print(f"2023 Baseline -> 2033 Projected: {total_cfp:.1f} -> {proj_df['total_tco2e'].iloc[-1]:.1f} tCO2e (+{pct_growth:.1f}%)")
    print(f"[PASS] Recomputed Table 5 matches published values (max rounding diff = {max_diff:.2f} tCO2e)")
    proj_df.to_csv(OUT_DIR / "verified_ten_year_projection.csv", index=False)

    print("\n" + "=" * 72)
    print("3. MITIGATION STRATEGY VERIFICATION (EQS. 7-9, TABLES 6-8)")
    print("=" * 72)
    # Afforestation (Eqs. 7-8)
    for _, row in t6.iterrows():
        n_trees = row["emissions_tco2e"] / row["sequestration_rate_tco2e_per_tree_yr"]
        land_ha = n_trees / row["planting_density_trees_per_ha"]
        assert abs(n_trees - row["trees_required"]) < 1.0
        assert abs(land_ha - row["land_ha"]) < 0.01
        print(
            f"  Afforestation [{row['time_period']}]: {row['emissions_tco2e']:.0f} tCO2e -> "
            f"{n_trees:,.0f} trees over {land_ha:.2f} ha"
        )
    print("  [PASS] Table 6 afforestation calculations verified")

    # Vehicle electrification (Table 7)
    fuel_sav = abs(float(t7.loc[t7["parameter"] == "Annual Fuel Cost", "net_difference"].iloc[0]))
    maint_sav = abs(float(t7.loc[t7["parameter"] == "Annual Maintenance", "net_difference"].iloc[0]))
    total_annual_sav = fuel_sav + maint_sav
    net_inv_reported = float(t7.loc[t7["parameter"] == "Net Investment Required", "net_difference"].iloc[0])
    simple_payback_yr = net_inv_reported / total_annual_sav
    print(
        f"  Vehicle Electrification: Annual O&M savings = {total_annual_sav:,.0f} ETB/yr | "
        f"Reported net investment = {net_inv_reported:,.0f} ETB | Simple payback = {simple_payback_yr:.2f} yr (paper: 2.3 yr)"
    )

    # Afforestation 10-year cost check (Table 8)
    plug_sum = float(t8.loc[t8["cost_component"].isin(["Initial Planting (Year 1)", "Maintenance (Years 2-10)"]), "plug_seedlings_etb"].sum())
    plug_tot = float(t8.loc[t8["cost_component"] == "Total 10-Year Cost", "plug_seedlings_etb"].iloc[0])
    fg_sum = float(t8.loc[t8["cost_component"].isin(["Initial Planting (Year 1)", "Maintenance (Years 2-10)"]), "field_grown_etb"].sum())
    fg_tot = float(t8.loc[t8["cost_component"] == "Total 10-Year Cost", "field_grown_etb"].iloc[0])
    assert abs(plug_sum - plug_tot) < 1e-6 and abs(fg_sum - fg_tot) < 1e-6
    print(
        f"  Afforestation 10-Year Cost: Plug seedlings = {plug_tot:,.0f} ETB | "
        f"Field-grown = {fg_tot:,.0f} ETB (savings: {plug_tot - fg_tot:,.0f} ETB)"
    )
    print("  [PASS] Table 8 cost totals verified")

    summary = {
        "baseline_scope1_tco2e": total_cfp,
        "projected_2033_tco2e": float(proj_df["total_tco2e"].iloc[-1]),
        "ten_year_growth_pct": round(pct_growth, 2),
        "implied_transport_diesel_liters_per_yr": round(implied_transport_liters, 1),
        "implied_generator_diesel_liters_per_yr": round(implied_generator_liters, 1),
        "implied_cafeteria_biomass_tons_per_yr": round(implied_biomass_tons, 2),
        "ev_annual_operating_savings_etb": total_annual_sav,
        "ev_reported_net_investment_etb": net_inv_reported,
        "afforestation_plug_10yr_etb": plug_tot,
        "afforestation_field_grown_10yr_etb": fg_tot,
    }
    (OUT_DIR / "verified_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print("\nALL AASTU SCOPE 1 CARBON FOOTPRINT CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
