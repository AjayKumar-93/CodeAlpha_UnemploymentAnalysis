"""
regional_analysis.py
Looks at unemployment differences across India's zones (South, North, East, West, Northeast)
using the 'Unemployment_Rate_upto_11_2020.csv' dataset.
"""

import matplotlib.pyplot as plt
import seaborn as sns


def analyze_by_zone(df):
    """Bar chart: average unemployment rate by zone."""
    zone_avg = df.groupby("Zone")["Unemployment_Rate"].mean().sort_values(ascending=False)

    plt.figure(figsize=(8, 5))
    sns.barplot(x=zone_avg.index, y=zone_avg.values, hue=zone_avg.index,
                 palette="viridis", legend=False)
    plt.title("Average Unemployment Rate by Zone (2020)")
    plt.xlabel("Zone")
    plt.ylabel("Average Unemployment Rate (%)")
    plt.tight_layout()
    plt.savefig("outputs/zone_analysis.png", bbox_inches="tight")
    plt.show()
    plt.close()

    print("Saved: outputs/zone_analysis.png")
    print("\nAverage unemployment rate by zone:")
    print(zone_avg)

    return zone_avg