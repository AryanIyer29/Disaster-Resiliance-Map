🌍 Disaster Resilience Map

Predicting Flood and Wildfire Risk using ML & Geospatial Data

📌 Overview

The Disaster Resilience Map is an end-to-end machine learning and geospatial project that predicts flood and wildfire risks using historical weather data, terrain elevation, and proximity to rivers.
Predictions are visualized on an interactive map, enabling intuitive risk analysis for planners and decision-makers.

🎯 Key Objectives

Predict flood-prone and wildfire-risk regions

Combine weather data + terrain data + river networks

Train interpretable ML models

Visualize predictions on an interactive map

🛠️ Tech Stack

Python

Pandas, NumPy

Scikit-learn (Random Forest)

GeoPandas, Shapely

Folium (Interactive Maps)

OpenStreetMap & HydroRIVERS data

🧠 Machine Learning Approach

Supervised learning

Two separate classifiers:

Flood Risk Model

Wildfire Risk Model

Labels generated using domain-driven heuristic rules

Feature importance used to validate physical consistency

📊 Features Used
Feature	Description
rainfall_mm	Historical rainfall
temperature_c	Surface temperature
humidity	Atmospheric moisture
wind_speed	Fire spread factor
elevation_m	Terrain elevation
distance_to_river_km	Flood susceptibility
🗺️ Interactive Risk Map

🟢 Green → Low Risk

🔵 Blue → High Flood Risk

🔴 Red → High Wildfire Risk

The map allows users to click on locations and view detailed risk attributes.

📍 Output file:

outputs/disaster_risk_map.html

📂 Project Workflow

Weather & terrain data ingestion

River proximity computation (GIS)

Feature engineering

Risk labeling (weak supervision)

ML model training

Model evaluation & feature importance

Risk prediction for new locations

Interactive map visualization

🚀 How to Run
pip install -r requirements.txt
python src/step5_train_models.py
python src/step8_risk_map.py

⚠️ Limitations

Wildfire prediction limited due to lack of historical fire occurrence data

Threshold-based labeling can be refined with real disaster records

🔮 Future Improvements

Integrate real-time weather APIs

Use MODIS / VIIRS fire datasets

Deploy as a web app using FastAPI

Time-series forecasting

👨‍💻 Author

Aryan Iyer
Computer Science | Cybersecurity | Machine Learning
## 🌍 Disaster Risk Map
![Risk Map]("C:\Users\aryan\Pictures\Screenshots\Screenshot 2025-12-29 134427.png")
