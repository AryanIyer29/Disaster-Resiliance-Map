import requests
import pandas as pd
import numpy as np
import time
import os

BASE_URL = "https://power.larc.nasa.gov/api/temporal/monthly/point"
COMMUNITY = "AG"  # REQUIRED FOR PRECIPITATION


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
        raise ValueError("Invalid NASA response structure")

    return data["properties"]["parameter"]


def get_weather(lat, lon):
    # Call 1: Rainfall + Temperature
    p1 = fetch_params(lat, lon, "PRECTOTCORR,T2M")

    # Call 2: Humidity + Wind
    p2 = fetch_params(lat, lon, "RH2M,WS2M")

    return {
        "rainfall_mm": sum(p1["PRECTOTCORR"].values()),
        "temperature_c": sum(p1["T2M"].values()) / len(p1["T2M"]),
        "humidity": sum(p2["RH2M"].values()) / len(p2["RH2M"]),
        "wind_speed": sum(p2["WS2M"].values()) / len(p2["WS2M"]),
    }


def main():
    os.makedirs("data/raw", exist_ok=True)

    records = []

    for i in range(5):
        lat = np.random.uniform(8, 37)
        lon = np.random.uniform(68, 97)

        try:
            print(f"Fetching {i+1}/5 → ({lat:.2f}, {lon:.2f})")
            weather = get_weather(lat, lon)

            weather["lat"] = lat
            weather["lon"] = lon
            records.append(weather)

            time.sleep(2)

        except Exception as e:
            print("Skipped due to:", e)

    df = pd.DataFrame(records)
    df.to_csv("data/raw/nasa_weather_india.csv", index=False)

    print("\n✅ STEP 1 COMPLETED SUCCESSFULLY")
    print(df)


if __name__ == "__main__":
    main()
