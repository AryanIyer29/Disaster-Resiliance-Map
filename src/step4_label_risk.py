import pandas as pd

INPUT_FILE = "data/processed/weather_with_elevation_river.csv"
OUTPUT_FILE = "data/processed/labeled_disaster_data.csv"


def main():
    print("Loading dataset...")
    df = pd.read_csv(INPUT_FILE)

    # Auto-detect elevation column
    elevation_col = None
    for col in df.columns:
        if "elev" in col.lower():
            elevation_col = col
            break

    if elevation_col is None:
        raise ValueError("No elevation column found in dataset")

    print(f"Using elevation column: {elevation_col}")

    # Flood risk labeling
    df["flood_risk"] = (
        (df["rainfall_mm"] > 50) &
        (df["distance_to_river_km"] < 5) &
        (df[elevation_col] < 300)
    ).astype(int)

    # Wildfire risk labeling
    df["wildfire_risk"] = (
        (df["temperature_c"] > 30) &
        (df["humidity"] < 30) &
        (df["wind_speed"] > 5)
    ).astype(int)

    df.to_csv(OUTPUT_FILE, index=False)

    print("\n✅ STEP 4 COMPLETED SUCCESSFULLY")
    print(df[["flood_risk", "wildfire_risk"]].value_counts())


if __name__ == "__main__":
    main()
