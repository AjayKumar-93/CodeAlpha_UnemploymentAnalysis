"""
covid_analysis.py
Compares unemployment before and during the Covid-19 lockdown period.
India's nationwide lockdown started 25 March 2020.
"""

import matplotlib.pyplot as plt
import pandas as pd


def analyze_covid_impact(df):
    """Compares average unemployment rate: Pre-Covid vs Covid period."""

    # Split into Pre-Covid (before March 2020) and Covid period (March 2020 onward)
    covid_start = pd.Timestamp("2020-03-25")

    pre_covid = df[df["Date"] < covid_start]
    during_covid = df[df["Date"] >= covid_start]

    pre_avg = pre_covid["Unemployment_Rate"].mean()
    covid_avg = during_covid["Unemployment_Rate"].mean()
    increase = covid_avg - pre_avg
    increase_pct = (increase / pre_avg) * 100

    print("Pre-Covid average unemployment rate:", round(pre_avg, 2), "%")
    print("During-Covid average unemployment rate:", round(covid_avg, 2), "%")
    print(f"Increase: {increase:.2f} percentage points ({increase_pct:.1f}% relative increase)")

    # Find the single worst month (peak unemployment)
    monthly_avg = df.groupby("Date")["Unemployment_Rate"].mean()
    peak_date = monthly_avg.idxmax()
    peak_value = monthly_avg.max()
    print(f"\nPeak unemployment month: {peak_date.strftime('%B %Y')} "
          f"at {peak_value:.2f}%")

    # Bar chart comparing the two periods
    plt.figure(figsize=(6, 5))
    bars = plt.bar(
        ["Pre-Covid\n(before Mar 2020)", "During Covid\n(Mar 2020 onward)"],
        [pre_avg, covid_avg],
        color=["#22c55e", "#ef4444"]
    )
    plt.title("Impact of Covid-19 on Unemployment Rate")
    plt.ylabel("Average Unemployment Rate (%)")
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, height + 0.3,
                  f"{height:.1f}%", ha="center", fontweight="bold")
    plt.tight_layout()
    plt.savefig("outputs/covid_impact.png", bbox_inches="tight")
    plt.show()
    plt.close()

    print("Saved: outputs/covid_impact.png")

    return pre_avg, covid_avg, peak_date, peak_value