"""
data_loader.py
Loads and cleans unemployment datasets.
"""

import pandas as pd


def read_dataset(filepath):
    """
    Automatically detects whether the file is comma-separated or tab-separated.
    """

    # Try comma-separated first
    df = pd.read_csv(filepath)

    # If only one column exists, file is probably tab-separated
    if len(df.columns) == 1:
        df = pd.read_csv(filepath, sep="\t")

    # Clean column names
    df.columns = df.columns.str.strip()

    print("\nColumns found:")
    print(df.columns.tolist())

    return df


def load_main_data(filepath="Unemployment in India.csv"):

    df = read_dataset(filepath)

    # Remove completely empty rows
    df = df.dropna(how="all")

    # Remove spaces from text columns
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype(str).str.strip()

    # Check Date column
    if "Date" not in df.columns:
        raise ValueError(
            f"'Date' column not found.\nColumns available:\n{df.columns.tolist()}"
        )

    # Convert date
    df["Date"] = pd.to_datetime(
        df["Date"],
        dayfirst=True,
        errors="coerce"
    )

    # Remove invalid dates
    df = df.dropna(subset=["Date"])

    # Rename columns
    df.rename(columns={
        "Estimated Unemployment Rate (%)": "Unemployment_Rate",
        "Estimated Employed": "Employed",
        "Estimated Labour Participation Rate (%)": "Labour_Participation_Rate"
    }, inplace=True)

    print("\nLoaded Main Dataset")
    print("Shape:", df.shape)
    print("Date Range:",
          df["Date"].min().date(),
          "to",
          df["Date"].max().date())

    print("States:", df["Region"].nunique())
    print("Areas:", df["Area"].unique())

    return df


def load_regional_data(filepath="Unemployment_Rate_upto_11_2020.csv"):

    df = read_dataset(filepath)

    df = df.dropna(how="all")

    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype(str).str.strip()

    if "Date" not in df.columns:
        raise ValueError(
            f"'Date' column not found.\nColumns available:\n{df.columns.tolist()}"
        )

    df["Date"] = pd.to_datetime(
        df["Date"],
        dayfirst=True,
        errors="coerce"
    )

    df = df.dropna(subset=["Date"])

    df.rename(columns={
        "Estimated Unemployment Rate (%)": "Unemployment_Rate",
        "Estimated Employed": "Employed",
        "Estimated Labour Participation Rate (%)": "Labour_Participation_Rate",
        "Region.1": "Zone"
    }, inplace=True)

    print("\nLoaded Regional Dataset")
    print("Shape:", df.shape)
    print("Date Range:",
          df["Date"].min().date(),
          "to",
          df["Date"].max().date())

    if "Zone" in df.columns:
        print("Zones:", df["Zone"].unique())

    return df