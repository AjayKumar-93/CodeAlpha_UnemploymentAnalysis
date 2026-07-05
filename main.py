"""
main.py
CodeAlpha Data Science Internship - Task 2
Unemployment Analysis with Python

Run this file: python main.py
"""

import os
from data_loader import load_main_data, load_regional_data
from eda import explore_overall_trend, explore_rural_vs_urban, explore_top_states
from covid_analysis import analyze_covid_impact
from regional_analysis import analyze_by_zone
from insights import print_insights


def main():
    print("=" * 60)
    print("STEP 1: LOADING THE DATA")
    print("=" * 60)
    df_main = load_main_data("Unemployment in India.csv")
    df_regional = load_regional_data("Unemployment_Rate_upto_11_2020.csv")

    print("\n" + "=" * 60)
    print("STEP 2: EXPLORING OVERALL TRENDS")
    print("=" * 60)
    explore_overall_trend(df_main)
    explore_rural_vs_urban(df_main)
    top_state_avg = explore_top_states(df_main, top_n=10)

    print("\n" + "=" * 60)
    print("STEP 3: COVID-19 IMPACT ANALYSIS")
    print("=" * 60)
    pre_avg, covid_avg, peak_date, peak_value = analyze_covid_impact(df_main)

    print("\n" + "=" * 60)
    print("STEP 4: ZONE-WISE (REGIONAL) ANALYSIS")
    print("=" * 60)
    zone_avg = analyze_by_zone(df_regional)

    print("\n" + "=" * 60)
    print("STEP 5: KEY INSIGHTS & POLICY RECOMMENDATIONS")
    print("=" * 60)
    print_insights(pre_avg, covid_avg, peak_date, peak_value, top_state_avg, zone_avg)

    print("\n" + "=" * 60)
    print(f"ALL DONE. Plots saved in: {os.path.abspath('outputs')}")
    print("=" * 60)


if __name__ == "__main__":
    main()