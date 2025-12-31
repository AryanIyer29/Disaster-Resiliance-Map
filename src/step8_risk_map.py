import pandas as pd
import folium

INPUT_FILE = "data/processed/labeled_disaster_data.csv"
OUTPUT_MAP = "outputs/disaster_risk_map.html"


def get_color(flood, fire):
    if flood == 1:
        return "blue"      # Flood risk
    if fire == 1:
        return "red"       # Wildfire risk
    return "green"         # Low risk


def main():
    print("Loading labeled data...")
    df = pd.read_csv(INPUT_FILE)

    # Center map roughly over India (adjustable)
    center_lat = df["lat"].mean()
    center_lon = df["lon"].mean()

    m = folium.Map(location=[center_lat, center_lon], zoom_start=5)

    print("Adding points to map...")
    for _, row in df.iterrows():
        color = get_color(row["flood_risk"], row["wildfire_risk"])

        popup_text = f"""
        <b>Flood Risk:</b> {'HIGH' if row['flood_risk'] == 1 else 'LOW'}<br>
        <b>Wildfire Risk:</b> {'HIGH' if row['wildfire_risk'] == 1 else 'LOW'}<br>
        <b>Rainfall:</b> {row['rainfall_mm']} mm<br>
        <b>Temperature:</b> {row['temperature_c']} °C<br>
        <b>Elevation:</b> {row[[c for c in df.columns if 'elev' in c.lower()][0]]} m
        """

        folium.CircleMarker(
            location=[row["lat"], row["lon"]],
            radius=6,
            color=color,
            fill=True,
            fill_opacity=0.7,
            popup=popup_text
        ).add_to(m)

    m.save(OUTPUT_MAP)

    print(f"\n✅ STEP 8 COMPLETED SUCCESSFULLY")
    print(f"Map saved to {OUTPUT_MAP}")


if __name__ == "__main__":
    main()
