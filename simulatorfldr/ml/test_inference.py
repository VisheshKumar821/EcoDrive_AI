
import pandas as pd
from pathlib import Path
from simulatorfldr.ml.inference import predict_emissions

data_folder = Path("simulator/data")

# Load one sample from each driving scenario
scenarios = {
    "normal": pd.read_csv(data_folder / "normal_telemetry.csv"),
    "aggressive": pd.read_csv(data_folder / "aggressive_telemetry.csv"),
    "traffic": pd.read_csv(data_folder / "traffic_telemetry.csv")
}

for name, df in scenarios.items():
    sample = df.iloc[0].to_dict()

    print(f"\n--- {name.upper()} DRIVING ---")

    result = predict_emissions(sample)

    for key, value in result.items():
        print(f"{key}: {value}")

        stationary_test = {
    "speed": 0,
    "rpm": 0,
    "engine_load": 0,
    "throttle": 0,
    "coolant_temp": 25,
    "maf": 0,
    "fuel_type": "petrol"
}

print("\n--- STATIONARY TEST ---")
print(predict_emissions(stationary_test))

# Test missing input
try:
    predict_emissions({"speed": 50})
except ValueError as error:
    print("\nMissing input test:", error)

# Test invalid input
invalid_data = {
    "speed": -10,
    "rpm": 1000,
    "engine_load": 30,
    "throttle": 20,
    "coolant_temp": 80,
    "maf": 10,
    "fuel_type": "petrol"
}

try:
    predict_emissions(invalid_data)
except ValueError as error:
    print("\nInvalid input test:", error)
