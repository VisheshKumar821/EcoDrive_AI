import pandas as pd
import joblib
from pathlib import Path
from sklearn.ensemble import IsolationForest

df = pd.read_csv("simulator/data/normal_telemetry.csv")

features = [
    "speed",
    "rpm",
    "engine_load",
    "throttle",
    "coolant_temp",
    "maf"
]

X = df[features]

print("Normal driving data loaded:", X.shape)

model = IsolationForest(
    n_estimators=100,
    contamination=0.05,
    random_state=42
)

model.fit(X)

model_folder = Path("ml/models")
model_folder.mkdir(parents=True, exist_ok=True)

joblib.dump(model, model_folder / "anomaly_model.pkl")

print("Anomaly detection model saved successfully!")


# Load aggressive driving data
aggressive = pd.read_csv("simulator/data/aggressive_telemetry.csv")
X_aggressive = aggressive[features]

# Predict anomalies
normal_predictions = model.predict(X)
aggressive_predictions = model.predict(X_aggressive)

print("\nNormal driving:")
print("Anomalies detected:", (normal_predictions == -1).sum())

print("\nAggressive driving:")
print("Anomalies detected:", (aggressive_predictions == -1).sum())
