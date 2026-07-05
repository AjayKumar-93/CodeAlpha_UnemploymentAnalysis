"""
insights.py
Summarizes key findings and gives policy-relevant recommendations.
"""


def print_insights(pre_avg, covid_avg, peak_date, peak_value, top_state_avg, zone_avg):
    print("KEY FINDINGS")
    print("-" * 60)

    increase_pct = ((covid_avg - pre_avg) / pre_avg) * 100
    print(f"1. Covid-19 caused unemployment to jump from {pre_avg:.2f}% to "
          f"{covid_avg:.2f}% ({increase_pct:.0f}% relative increase).")

    print(f"2. The worst month was {peak_date.strftime('%B %Y')}, "
          f"with unemployment reaching {peak_value:.2f}% - "
          f"this lines up with India's strictest lockdown period.")

    worst_state = top_state_avg.index[0]
    print(f"3. {worst_state} had the highest average unemployment rate "
          f"over the period studied ({top_state_avg.iloc[0]:.2f}%).")

    worst_zone = zone_avg.index[0]
    print(f"4. The {worst_zone} zone had the highest average unemployment "
          f"rate among all zones ({zone_avg.iloc[0]:.2f}%).")

    print("\nPOLICY RECOMMENDATIONS")
    print("-" * 60)
    print("- Prioritize emergency employment schemes (e.g. MGNREGA-style programs)")
    print("  in states/zones showing consistently higher unemployment.")
    print("- Build a rapid-response safety net (unemployment benefits, food security)")
    print("  that can activate automatically during future lockdown-like disruptions.")
    print("- Since Urban unemployment spiked sharper than Rural during Covid,")
    print("  urban informal-sector workers may need targeted support during crises.")
    print("- Monitor monthly unemployment data closely to catch early warning signs")
    print("  of future economic shocks before they peak.")