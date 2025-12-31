import pandas as pd
import geopandas as gpd
from shapely.geometry import Point

INPUT_FILE = "data/processed/weather_with_elevation.csv"
RIVER_FILE = "data/gis/hydrorivers/HydroRIVERS_v10_shp/HydroRIVERS_v10.shp"
OUTPUT_FILE = "data/processed/weather_with_elevation_river.csv"


def main():
    print("Loading weather + elevation data...")
    df = pd.read_csv(INPUT_FILE)

    # Convert points to GeoDataFrame
    geometry = [Point(lon, lat) for lon, lat in zip(df["lon"], df["lat"])]
    gdf = gpd.GeoDataFrame(df, geometry=geometry, crs="EPSG:4326")

    print("Loading HydroRIVERS shapefile...")
    rivers = gpd.read_file(RIVER_FILE)

    # Keep only river geometries
    rivers = rivers[rivers.geometry.type.isin(["LineString", "MultiLineString"])]

    # Project to metric CRS for distance calculation
    rivers = rivers.to_crs("EPSG:3857")
    gdf = gdf.to_crs("EPSG:3857")

    print("Calculating distance to nearest river...")
    distances = []

    for i, point in enumerate(gdf.geometry):
        dist = rivers.distance(point).min() / 1000  # meters → km
        distances.append(dist)

        if i % 25 == 0:
            print(f"Processed {i}/{len(gdf)}")

    gdf["distance_to_river_km"] = distances

    gdf.drop(columns="geometry").to_csv(OUTPUT_FILE, index=False)

    print("\n✅ STEP 3 COMPLETED SUCCESSFULLY")
    print(gdf.head())


if __name__ == "__main__":
    main()
