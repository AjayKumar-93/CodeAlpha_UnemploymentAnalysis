"""
eda.py
Explores overall trends in unemployment data - over time, by area, by state.
"""

import os
import matplotlib.pyplot as plt
import seaborn as sns


def explore_overall_trend(df):
    """Line chart: national average unemployment rate over time."""
    os.makedirs("outputs", exist_ok=True)

    monthly_avg = df.groupby("Date")["Unemployment_Rate"].mean().reset_index()

    plt.figure(figsize=(12, 5))
    plt.plot(monthly_avg["Date"], monthly_avg["Unemployment_Rate"],
              marker="o", color="#2563eb", linewidth=2)
    plt.title("Average Unemployment Rate in India Over Time (2019-2020)")
    plt.xlabel("Date")
    plt.ylabel("Unemployment Rate (%)")
    plt.xticks(rotation=45)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig("outputs/overall_trend.png", bbox_inches="tight")
    plt.show()
    plt.close()

    print("Saved: outputs/overall_trend.png")


def explore_rural_vs_urban(df):
    """Compares unemployment trend in Rural vs Urban areas."""
    monthly_avg = df.groupby(["Date", "Area"])["Unemployment_Rate"].mean().reset_index()

    plt.figure(figsize=(12, 5))
    sns.lineplot(data=monthly_avg, x="Date", y="Unemployment_Rate", hue="Area",
                  marker="o", linewidth=2)
    plt.title("Unemployment Rate: Rural vs Urban")
    plt.xlabel("Date")
    plt.ylabel("Unemployment Rate (%)")
    plt.xticks(rotation=45)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig("outputs/rural_vs_urban.png", bbox_inches="tight")
    plt.show()
    plt.close()

    print("Saved: outputs/rural_vs_urban.png")


def explore_top_states(df, top_n=10):
    """Bar chart: states with highest average unemployment rate."""
    state_avg = (
        df.groupby("Region")["Unemployment_Rate"]
        .mean()
        .sort_values(ascending=False)
        .head(top_n)
    )

    plt.figure(figsize=(10, 6))
    sns.barplot(x=state_avg.values, y=state_avg.index, hue=state_avg.index,
                 palette="Reds_r", legend=False)
    plt.title(f"Top {top_n} States by Average Unemployment Rate (2019-2020)")
    plt.xlabel("Average Unemployment Rate (%)")
    plt.ylabel("State")
    plt.tight_layout()
    plt.savefig("outputs/top_states.png", bbox_inches="tight")
    plt.show()
    plt.close()

    print("Saved: outputs/top_states.png")
    print("\nTop states by unemployment rate:")
    print(state_avg)

    return state_avg