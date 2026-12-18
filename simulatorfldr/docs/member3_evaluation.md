# Member 3 – ML, Data & Emissions Evaluation

## 1. Data Generation
Generated 900 synthetic telemetry records:
- 300 normal driving records
- 300 aggressive driving records
- 300 traffic driving records

The dataset includes speed, RPM, engine load, throttle, coolant temperature and MAF.

## 2. Machine Learning Models

### Random Forest Regressor
- Purpose: Predict synthetic fuel-consumption proxy (`fuel_rate`).
- Evaluation: Mean Absolute Error (MAE) and R² score.
- Saved model: `ml/models/fuel_model.pkl`

### Isolation Forest
- Purpose: Identify unusual driving patterns.
- Training data: Normal synthetic driving records.
- Contamination setting: 0.05
- Saved model: `ml/models/anomaly_model.pkl`

## 3. Inference
The inference module returns:
- Predicted fuel-rate proxy
- Illustrative CO₂ emissions per hour
- Illustrative CO₂ emissions per kilometre
- Anomaly status
- Risk level

## 4. CO₂ Assumptions and Limitations
The fuel-rate target is synthetic and has no validated physical unit.

For demonstration only, the inference module assumes one fuel-proxy unit equals one litre per hour. Petrol and diesel emission factors are illustrative.

CO₂ estimates are therefore not real-world measurements.

CO₂ per kilometre returns null when vehicle speed is zero.

## 5. Testing
Tested:
- Normal, aggressive and traffic scenarios
- Anomaly detection
- Stationary vehicle behaviour
- Missing telemetry fields
- Invalid negative telemetry values

## 6. Limitations
- Models are trained on synthetic data, not real vehicle measurements.
- Anomaly detection does not establish dangerous driving.
- CO₂ estimates depend on an unvalidated fuel-rate assumption.
- NOx and particulate matter are not predicted.

## 7. Conclusion
The Member 3 prototype generates synthetic telemetry, trains two machine-learning models, and provides a combined inference module for fuel-proxy prediction, anomaly detection and illustrative CO₂ estimation.