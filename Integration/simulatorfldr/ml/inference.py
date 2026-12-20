
import math
import warnings
from pathlib import Path

import joblib
import numpy as np

# Silence sklearn warning when predicting with a numpy array instead of DataFrame
warnings.filterwarnings(
    "ignore",
    message="X does not have valid feature names",
    category=UserWarning,
)

# Load saved models
MODEL_FOLDER = Path(__file__).resolve().parent / "models"

fuel_model = joblib.load(MODEL_FOLDER / "fuel_model.pkl")
anomaly_model = joblib.load(MODEL_FOLDER / "anomaly_model.pkl")

FEATURES = [
    "speed",
    "rpm",
    "engine_load",
    "throttle",
    "coolant_temp",
    "maf"
]

# Illustrative fuel emission factors (grams CO2 per litre)
CO2_FACTORS = {
    "petrol": 2310,
    "diesel": 2680
}


def predict_emissions(telemetry):
    # Check required fields
    missing = [field for field in FEATURES if field not in telemetry]
    if missing:
        raise ValueError(f"Missing fields: {missing}")

    # Validate numeric inputs
    values = {}
    for field in FEATURES:
        try:
            values[field] = float(telemetry[field])
        except (TypeError, ValueError):
            raise ValueError(f"Invalid value for {field}")

        if not math.isfinite(values[field]):
            raise ValueError(f"Invalid value for {field}")

    if any(value < 0 for value in values.values()):
        raise ValueError("Telemetry values cannot be negative")

    if values["engine_load"] > 100 or values["throttle"] > 100:
        raise ValueError("Engine load and throttle must be between 0 and 100")

    # Prepare model input (numpy array avoids needing pandas on AWS Lambda)
    input_data = np.array([[values[field] for field in FEATURES]], dtype=float)

    # Predict synthetic fuel proxy
    fuel_proxy = float(fuel_model.predict(input_data)[0])

    # Detect anomaly
    anomaly_prediction = int(anomaly_model.predict(input_data)[0])
    is_anomaly = anomaly_prediction == -1

    # Determine risk
    risk_level = "high" if is_anomaly else "low"

    # Illustrative CO2 calculation:
    # Assumption: 1 fuel_proxy unit = 1 litre/hour.
    fuel_type = str(telemetry.get("fuel_type", "petrol")).lower()

    if fuel_type not in CO2_FACTORS:
        raise ValueError("Fuel type must be petrol or diesel")

    co2_g_per_hour = fuel_proxy * CO2_FACTORS[fuel_type]

    speed = values["speed"]

    co2_g_per_km = (
        co2_g_per_hour / speed
        if speed > 0
        else None
    )

    return {
        "fuel_rate_proxy": round(fuel_proxy, 3),
        "co2_g_per_hour_illustrative": round(co2_g_per_hour, 2),
        "co2_g_per_km_illustrative": (
            round(co2_g_per_km, 2)
            if co2_g_per_km is not None
            else None
        ),
        "is_anomaly": is_anomaly,
        "risk_level": risk_level
    }
