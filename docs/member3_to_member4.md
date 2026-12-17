# Member 3 → Member 4: ML Integration Contract

## 1. Python module
File: `ml/inference.py`

Function:
`predict_emissions(telemetry)`

The function accepts a Python dictionary and returns a dictionary containing predictions.

## 2. Input telemetry

Required fields:

| Field | Example |
|---|---:|
| speed | 60 |
| rpm | 2000 |
| engine_load | 35 |
| throttle | 25 |
| coolant_temp | 85 |
| maf | 12 |
| fuel_type | petrol |

All numeric values must be valid and non-negative. Engine load and throttle must be between 0 and 100.

## 3. Output example

```json
{
  "fuel_rate_proxy": 2.45,
  "co2_g_per_hour_illustrative": 5659.5,
  "co2_g_per_km_illustrative": 94.33,
  "is_anomaly": false,
  "risk_level": "low"
}
```

The numbers above are illustrative examples, not actual model output.

When speed is zero, `co2_g_per_km_illustrative` returns null.

## 4. Integration notes
- Import `predict_emissions` from `ml.inference`.
- Pass telemetry as a Python dictionary.
- Return the resulting dictionary through the backend API.
- Handle `ValueError` for invalid or missing telemetry.
- Ensure the backend runs with the same Python environment and dependencies.

## 5. Important limitation
Fuel rate and CO₂ outputs are based on synthetic data and illustrative assumptions. They must not be presented as validated real-world measurements.