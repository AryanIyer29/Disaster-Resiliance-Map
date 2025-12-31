import joblib
import pandas as pd

MODEL_DIR = "models"

def main():
    # Example: new location input (can later come from API or UI)
    new_data = {
        "rainfall_mm": 75,
        "temperature_c": 32,
        "humidity": 28,
        "wind_speed": 6,
        "distance_to_river_km": 2,
        "elevation_m": 150
    }

    df = pd.DataFrame([new_data])

    # Load flood model
    flood_model = joblib.load(f"{MODEL_DIR}/flood_risk_model.joblib")
    flood_pred = flood_model.predict(df)[0]
    flood_prob = flood_model.predict_proba(df)[0][1]

    print("🌊 Flood Risk Prediction:")
    print("Risk Level:", "HIGH" if flood_pred == 1 else "LOW")
    print(f"Probability: {flood_prob:.2f}")

    # Load wildfire model
    wildfire_model = joblib.load(f"{MODEL_DIR}/wildfire_risk_model.joblib")
    fire_pred = wildfire_model.predict(df)[0]

    print("\n🔥 Wildfire Risk Prediction:")
    print("Risk Level:", "HIGH" if fire_pred == 1 else "LOW")


if __name__ == "__main__":
    main()
