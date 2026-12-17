
import pandas as pd
from pathlib import Path

# Locate the data folder
data_folder = Path(__file__).resolve().parent / "data"

# Load all three datasets
normal = pd.read_csv(data_folder / "normal_telemetry.csv")

aggressive = pd.read_csv(data_folder / "aggressive_telemetry.csv")

traffic = pd.read_csv(data_folder / "traffic_telemetry.csv")

# Combine datasets
combined = pd.concat(
    [normal, aggressive, traffic],
    ignore_index=True
)

# Save combined dataset
output_file = data_folder / "combined_telemetry.csv"

combined.to_csv(output_file, index=False)

# Display results
print("EcoDrive AI - Combined Dataset")
print("--------------------------------")

print("\nDataset shape:")
print(combined.shape)

print("\nDriving mode distribution:")
print(combined["driving_mode"].value_counts())

print("\nFirst five records:")
print(combined.head())

print("\nSaved successfully at:")
print(output_file)
