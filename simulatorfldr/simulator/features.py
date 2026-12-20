# All required vehicle telemetry fields

TELEMETRY_FIELDS = [

    "vehicle_id",

    "timestamp",

    "fuel_type",

    "speed",

    "rpm",

    "engine_load",

    "throttle",

    "coolant_temp",

    "maf"

]


# Numerical fields used by the ML models

NUMERIC_FEATURES = [

    "speed",

    "rpm",

    "engine_load",

    "throttle",

    "coolant_temp",

    "maf"

]


# Target column for future fuel prediction

TARGET_COLUMN = "fuel_rate"


# Available driving scenarios

DRIVING_SCENARIOS = [

    "normal",

    "aggressive",

    "traffic"

]


# Display schema information when running this file

if __name__ == "__main__":

    print("EcoDrive AI Telemetry Schema")

    print("----------------------------")

    print("\nRequired fields:")

    for field in TELEMETRY_FIELDS:
        print("-", field)

    print("\nML input features:")

    for feature in NUMERIC_FEATURES:
        print("-", feature)

    print("\nDriving scenarios:")

    for scenario in DRIVING_SCENARIOS:
        print("-", scenario)
