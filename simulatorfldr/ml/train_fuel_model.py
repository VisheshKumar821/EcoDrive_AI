
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

print("Libraries imported successfully!")

# Load combined vehicle telemetry dataset

df = pd.read_csv("simulator/data/combined_telemetry.csv")

print("\nDataset loaded successfully!")

print("\nDataset shape:")
print(df.shape)

print("\nFirst five records:")
print(df.head())

print("\nColumn names:")
print(df.columns.tolist())


# Select input features (X)

features = [
    "speed",
    "rpm",
    "engine_load",
    "throttle",
    "coolant_temp",
    "maf"
]

X = df[features]

# Select target (y)

y = df["fuel_rate"]

# Display results

print("\nInput features (X):")
print(X.head())

print("\nTarget variable (y):")
print(y.head())

print("\nInput shape:", X.shape)
print("Target shape:", y.shape)

# Split data into training and testing sets

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Display dataset sizes

print("\nTraining and Testing Data")

print("Training features:", X_train.shape)
print("Testing features:", X_test.shape)

print("Training targets:", y_train.shape)
print("Testing targets:", y_test.shape)


# Create Random Forest model

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

# Train the model

print("\nTraining Random Forest model...")

model.fit(X_train, y_train)

print("Model training completed!")

# Make predictions

predictions = model.predict(X_test)

print("\nFirst 10 predictions:")

print(predictions[:10])

mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("\nModel Evaluation:")
print("Mean Absolute Error (MAE):", round(mae, 4))
print("R² Score:", round(r2, 4))

from pathlib import Path

model_folder = Path("ml/models")
model_folder.mkdir(parents=True, exist_ok=True)

joblib.dump(model, model_folder / "fuel_model.pkl")

print("\nModel saved successfully!")


