import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
import joblib
import os

DATA_FILE = "data/processed/labeled_disaster_data.csv"
MODEL_DIR = "models"


def train_model(X, y, model_name):
    print(f"\nTraining model: {model_name}")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=10,
        random_state=42,
        n_jobs=-1
    )

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    print(f"Accuracy ({model_name}): {accuracy_score(y_test, y_pred):.3f}")
    print(classification_report(y_test, y_pred))

    os.makedirs(MODEL_DIR, exist_ok=True)
    joblib.dump(model, f"{MODEL_DIR}/{model_name}.joblib")

    print(f"Model saved to models/{model_name}.joblib")


def main():
    print("Loading labeled dataset...")
    df = pd.read_csv(DATA_FILE)

    feature_cols = [
        "rainfall_mm",
        "temperature_c",
        "humidity",
        "wind_speed",
        "distance_to_river_km"
    ]

    # auto-detect elevation column
    elevation_col = [c for c in df.columns if "elev" in c.lower()][0]
    feature_cols.append(elevation_col)

    X = df[feature_cols]

    # Flood model
    y_flood = df["flood_risk"]
    train_model(X, y_flood, "flood_risk_model")

    # Wildfire model
    y_fire = df["wildfire_risk"]
    train_model(X, y_fire, "wildfire_risk_model")

    print("\n✅ STEP 5 COMPLETED SUCCESSFULLY")


if __name__ == "__main__":
    main()
