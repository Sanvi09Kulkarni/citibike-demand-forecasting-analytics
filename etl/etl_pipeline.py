import os
import glob
import pandas as pd
from tqdm import tqdm


# ----------------------------------
# PATHS
# ----------------------------------

RAW_DATA_DIR = "data/raw"              # your raw CSV folders
PROCESSED_DIR = "data_processed"       # cleaned output folder
OUTPUT_FILE = f"{PROCESSED_DIR}/citibike_cleaned.parquet"


# ----------------------------------
# LOAD + CONCAT
# ----------------------------------

def load_and_concat():
    print("\n📥 Loading CSV files recursively...")

    # find CSV files inside all subfolders (202407, 202408, etc.)
    files = glob.glob(os.path.join(RAW_DATA_DIR, "**/*.csv"), recursive=True)

    if not files:
        raise FileNotFoundError(
            f"❌ No CSV files found in '{RAW_DATA_DIR}' or its subfolders!\n"
            f"Make sure your structure is: data/raw/202407-*/file.csv"
        )

    print(f"✅ Found {len(files)} CSV files.")

    df_list = []
    for file in tqdm(files):
        try:
            df_list.append(pd.read_csv(file))
        except Exception as e:
            print(f"⚠️ Failed to load file {file}: {e}")

    return pd.concat(df_list, ignore_index=True)


# ----------------------------------
# CLEAN DATA
# ----------------------------------
def clean_data(df):
    print("\n🧼 Cleaning dataset...")

    # Convert timestamps
    df["started_at"] = pd.to_datetime(df["started_at"], errors="coerce")
    df["ended_at"] = pd.to_datetime(df["ended_at"], errors="coerce")

    # Remove rows with invalid dates
    df = df.dropna(subset=["started_at", "ended_at"])

    # Trip duration
    df["duration_min"] = (df["ended_at"] - df["started_at"]).dt.total_seconds() / 60

    # Remove negative or 0 durations
    df = df[(df["duration_min"] > 0) & (df["duration_min"] < 180)]

    # Drop duplicates
    df = df.drop_duplicates()

    # ✅ Fix for Parquet errors
    id_cols = ["start_station_id", "end_station_id", "bike_id"]
    for col in id_cols:
        if col in df.columns:
            df[col] = df[col].astype(str).fillna("UNKNOWN")
            df[col] = df[col].replace("nan", "UNKNOWN")

    print("✅ Cleaning complete.")
    print(f"📊 Final row count: {len(df)}")

    return df


# ----------------------------------
# SAVE OUTPUT
# ----------------------------------

def save_data(df):
    print("\n💾 Saving cleaned dataset...")

    os.makedirs(PROCESSED_DIR, exist_ok=True)

    df.to_parquet(OUTPUT_FILE, index=False)

    print(f"✅ Saved cleaned dataset to: {OUTPUT_FILE}")


# ----------------------------------
# MAIN
# ----------------------------------

def main():
    print("\n🚀 Starting ETL Pipeline for CitiBike Data...\n")

    df = load_and_concat()
    df = clean_data(df)
    save_data(df)

    print("\n✅ ETL Pipeline Completed Successfully!\n")


if __name__ == "__main__":
    main()
