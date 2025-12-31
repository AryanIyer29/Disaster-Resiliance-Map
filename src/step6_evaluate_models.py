import pandas as pd
import joblib
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import os

DATA_FILE = "data/processed/labeled_disaster_data.csv"
MODEL_DIR = "models"


def evaluate_model(model_name, X, y):
    print(f"\nEvaluating {model_name}...")

    model = joblib.load(f"{MODEL_DIR}/{model_name}.joblib")

    y_pred = model.predict(X)

    cm = confusion_matrix(y, y_pred)
    disp = ConfusionMatrixDisplay(confusion_matrix=cm)
    disp.plot()
    plt.title(model_name)
    plt.show()

    # Feature importance
    importance = model.feature_importances_
    feature_df = pd.DataFrame({
        "feature": X.columns,
        "importance": importance
    }).sort_values(by="importance", ascending=False)

    print("\nFeature Importance:")
    print(feature_df)

    return feature_df


def main():
    print("Loading dataset...")
    df = pd.read_csv(DATA_FILE)

    # Features
    feature_cols = [
        "rainfall_mm",
        "temperature_c",
        "humidity",
        "wind_speed",
        "distance_to_river_km"
    ]

    elevation_col = [c for c in df.columns if "elev" in c.lower()][0]
    feature_cols.append(elevation_col)

    X = df[feature_cols]

    # Flood evaluation
    y_flood = df["flood_risk"]
    flood_features = evaluate_model("flood_risk_model", X, y_flood)

    # Wildfire evaluation
    y_fire = df["wildfire_risk"]
    fire_features = evaluate_model("wildfire_risk_model", X, y_fire)

    print("\n✅ STEP 6 COMPLETED SUCCESSFULLY")


if __name__ == "__main__":
    main()
