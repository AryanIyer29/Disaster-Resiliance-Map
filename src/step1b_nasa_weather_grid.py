import requests
import pandas as pd
import numpy as np
import time
import os

BASE_URL = "https://power.larc.nasa.gov/api/temporal/monthly/point"
COMMUNITY = "AG"   # REQUIRED


def fetch_params(lat, lon, parameters):
    url = (
        f"{BASE_URL}"
        f"?community={COMMUNITY}"
        f"&parameters={parameters}"
        f"&latitude={lat}"
        f"&longitude={lon}"
        f"&start=2020"
        f"&end=2020"
        f"&format=JSON"
    )

    r = requests.get(url, timeout=30)

    if r.status_code != 200:
        raise ValueError(f"NASA API error {r.status_code}")

    data = r.json()
    if "properties" not in data:
        raise ValueError("Invalid NASA response")

    return data["properties"]["parameter"]


def get_weather(lat, lon):
    p1 = fetch_params(lat, lon, "PRECTOTCORR,T2M")
    p2 = fetch_params(lat, lon, "RH2M,WS2M")

    return {
        "rainfall_mm": sum(p1["PRECTOTCORR"].values()),
        "temperature_c": sum(p1["T2M"].values()) / len(p1["T2M"]),
        "humidity": sum(p2["RH2M"].values()) / len(p2["RH2M"]),
        "wind_speed": sum(p2["WS2M"].values()) / len(p2["WS2M"]),
    }


def generate_india_grid(step=2.0):
    lat_range = np.arange(8, 37, step)
    lon_range = np.arange(68, 97, step)
    return [(lat, lon) for lat in lat_range for lon in lon_range]


def main():
    os.makedirs("data/raw", exist_ok=True)

    grid_points = generate_india_grid(step=2.0)
    print(f"Total grid points: {len(grid_points)}")

    records = []

    for i, (lat, lon) in enumerate(grid_points):
        try:
            print(f"[{i+1}/{len(grid_points)}] ({lat:.2f}, {lon:.2f})")
            weather = get_weather(lat, lon)
            weather["lat"] = lat
            weather["lon"] = lon
            records.append(weather)
            time.sleep(2)   # VERY IMPORTANT
        except Exception as e:
            print("Skipped:", e)

    df = pd.DataFrame(records)
    df.to_csv("data/raw/nasa_weather_india_grid.csv", index=False)

    print("\n✅ STEP 1B COMPLETED")
    print(df.head())
    print(f"\nRows collected: {len(df)}")


if __name__ == "__main__":
    main()
