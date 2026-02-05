import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# -------------------------------
# 🔹 Data Cleaning Utilities
# -------------------------------

def handle_missing_values(df):
    """
    Cleans missing values in the dataframe.
    - Drops duplicate rows
    - Fills missing numeric columns with median
    - Fills missing categorical columns with mode
    """
    df = df.drop_duplicates()

    for col in df.columns:
        if df[col].isnull().sum() > 0:
            if pd.api.types.is_numeric_dtype(df[col]):
                df[col] = df[col].fillna(df[col].median())
            else:
                df[col] = df[col].fillna(df[col].mode()[0])

    return df


# -------------------------------
# 🔹 Figure Saving Utilities
# -------------------------------

FIG_DIR = "reports/figures"
os.makedirs(FIG_DIR, exist_ok=True)

def save_fig(name):
    """Save plots to reports/figures/ as PNG."""
    path = os.path.join(FIG_DIR, f"{name}.png")
    plt.savefig(path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"✅ Figure saved: {path}")


# -------------------------------
# 🔹 Data Loading
# -------------------------------

import pandas as pd

def load_data():
    try:
        df = pd.read_parquet("data_processed/citibike_final.parquet")
        print("✅ Data loaded successfully")
        return df
    except Exception as e:
        print("❌ Error loading data:", e)
        return None


# -------------------------------
# 🔹 Exploratory Visuals
# -------------------------------

def plot_basic_stats(df):
    """Print basic info and missing values summary."""
    print("Rows:", len(df))
    print("\nColumns:\n", df.columns.tolist())
    print("\nMissing values:\n", df.isnull().sum())


def plot_ride_duration(df):
    plt.figure(figsize=(10, 5))
    sns.histplot(df["trip_duration_min"], bins=50, kde=True)
    plt.title("Distribution of Ride Duration (min)")
    plt.xlabel("Duration (min)")
    plt.ylabel("Frequency")
    save_fig("ride_duration")


def plot_hourly_trend(df):
    plt.figure(figsize=(10, 5))
    sns.countplot(x="start_hour", data=df, color="skyblue")
    plt.title("Rides by Hour of Day")
    plt.xlabel("Hour")
    plt.ylabel("Ride Count")
    save_fig("hourly_trend")


def plot_daily_trend(df):
    daily = df.groupby("date").size()
    plt.figure(figsize=(12, 6))
    daily.plot()
    plt.title("Daily Ride Count Trend")
    plt.xlabel("Date")
    plt.ylabel("Ride Count")
    save_fig("daily_trend")


def plot_top_stations(df):
    top_starts = df["start_station_name"].value_counts().head(10)
    top_ends = df["end_station_name"].value_counts().head(10)

    plt.figure(figsize=(10, 5))
    top_starts.plot(kind="bar", color="royalblue")
    plt.title("Top 10 Start Stations")
    plt.ylabel("Ride Count")
    save_fig("top_start_stations")

    plt.figure(figsize=(10, 5))
    top_ends.plot(kind="bar", color="orange")
    plt.title("Top 10 End Stations")
    plt.ylabel("Ride Count")
    save_fig("top_end_stations")


def plot_rider_type(df):
    plt.figure(figsize=(6, 4))
    sns.countplot(x="rider_type", data=df, palette="viridis")
    plt.title("Ride Count by Rider Type")
    plt.xlabel("Rider Type")
    plt.ylabel("Count")
    save_fig("rider_type")
