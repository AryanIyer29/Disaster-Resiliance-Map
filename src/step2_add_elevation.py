import pandas as pd
import requests
import os
import time

INPUT_FILE = "data/raw/nasa_weather_india_grid.csv"
OUTPUT_FILE = "data/processed/weather_with_elevation.csv"


def get_elevation(lat, lon):
    """
    Uses Open-Elevation API (no login required)
    """
    url = f"https://api.open-elevation.com/api/v1/lookup?locations={lat},{lon}"
    r = requests.get(url, timeout=20)

    if r.status_code != 200:
        return None

    data = r.json()
    return data["results"][0]["elevation"]


def main():
    os.makedirs("data/processed", exist_ok=True)

    df = pd.read_csv(INPUT_FILE)
    print("Rows:", len(df))

    elevations = []

    for i, row in df.iterrows():
        try:
            elev = get_elevation(row["lat"], row["lon"])
            elevations.append(elev)
            time.sleep(1)  # IMPORTANT: avoid rate limit
        except Exception:
            elevations.append(None)

        if i % 20 == 0:
            print(f"Processed {i}/{len(df)}")

    df["elevation_m"] = elevations
    df.to_csv(OUTPUT_FILE, index=False)

    print("\n✅ STEP 2 DONE (Elevation added)")
    print(df.head())


if __name__ == "__main__":
    main()
