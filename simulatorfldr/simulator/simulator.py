#Generate synthetic vehicle telemetry---

import numpy as np
import pandas as pd

from datetime import datetime, timedelta
from pathlib import Path

from simulatorfldr.simulator.features import TELEMETRY_FIELDS


class VehicleSimulator:

    def __init__(self, vehicle_id="ECO001", seed=42):

        # Unique vehicle identification
        self.vehicle_id = vehicle_id

        # Random number generator
        self.rng = np.random.default_rng(seed)

        # Fuel type
        self.fuel_type = "petrol"

    def generate_normal_data(self, seconds=300):

        print("Generating normal driving data...")

        # --------------------------------
        # 1. Generate vehicle speed
        # --------------------------------

        speed = np.zeros(seconds)

        speed[0] = 40

        for i in range(1, seconds):

            change = self.rng.normal(0, 2)

            speed[i] = speed[i - 1] + change

        speed = np.clip(speed, 25, 75)

        # --------------------------------
        # 2. Generate throttle position
        # --------------------------------

        throttle = (
            10 + speed * 0.35
            + self.rng.normal(0, 3, seconds)
        )

        throttle = np.clip(throttle, 0, 100)

        # --------------------------------
        # 3. Generate engine load
        # --------------------------------

        engine_load = (
            10 + throttle * 0.55
            + self.rng.normal(0, 3, seconds)
        )

        engine_load = np.clip(engine_load, 0, 100)

        # --------------------------------
        # 4. Generate engine RPM
        # --------------------------------

        rpm = (
            800
            + speed * 20
            + engine_load * 10
            + self.rng.normal(0, 60, seconds)
        )

        rpm = np.clip(rpm, 800, 6000)

        # --------------------------------
        # 5. Generate coolant temperature
        # --------------------------------

        coolant_temp = self.rng.normal(
            85, 2, seconds
        )

        coolant_temp = np.clip(
            coolant_temp, 70, 110
        )

        # --------------------------------
        # 6. Generate Mass Air Flow (MAF)
        # --------------------------------

        maf = (
            2
            + (rpm / 6000) * 25
            + (engine_load / 100) * 45
            + self.rng.normal(0, 2, seconds)
        )

        maf = np.clip(maf, 1, 100)

        # --------------------------------
        # 7. Generate synthetic fuel rate
        # --------------------------------

        fuel_rate = (
            0.3
            + (rpm / 6000) * 2
            + (engine_load / 100) * 4
            + maf * 0.015
        )

        fuel_rate += self.rng.normal(
            0, 0.1, seconds
        )

        fuel_rate = np.clip(fuel_rate, 0.2, 15)

        # --------------------------------
        # 8. Generate timestamps
        # --------------------------------

        start_time = datetime.now()

        timestamps = [
            (start_time + timedelta(seconds=i)).isoformat()
            for i in range(seconds)
        ]

        # --------------------------------
        # 9. Combine all vehicle readings
        # --------------------------------

        data = pd.DataFrame({

            "vehicle_id": self.vehicle_id,

            "timestamp": timestamps,

            "fuel_type": self.fuel_type,

            "speed": np.round(speed, 2),

            "rpm": rpm.astype(int),

            "engine_load": np.round(engine_load, 2),

            "throttle": np.round(throttle, 2),

            "coolant_temp": np.round(coolant_temp, 2),

            "maf": np.round(maf, 2),

            # Additional synthetic fields
            "driving_mode": "normal",

            "fuel_rate": np.round(fuel_rate, 3)

        })

        # --------------------------------
        # 10. Validate required fields
        # --------------------------------

        assert all(
            field in data.columns
            for field in TELEMETRY_FIELDS
        )

        return data


    def generate_aggressive_data(self, seconds=300):

        print("Generating aggressive driving data...")

        # 1. Generate rapidly changing vehicle speed

        speed = np.zeros(seconds)

        speed[0] = 30

        for i in range(1, seconds):

            # Sudden acceleration and deceleration
            change = self.rng.normal(0, 8)

            if self.rng.random() < 0.15:
                change += self.rng.uniform(10, 25)

            speed[i] = speed[i - 1] + change

        speed = np.clip(speed, 20, 130)

        # 2. Generate aggressive throttle

        throttle = self.rng.uniform(
            45, 95, seconds
        )

        # 3. Generate high engine load

        engine_load = (
            throttle * 0.75
            + self.rng.normal(0, 5, seconds)
        )

        engine_load = np.clip(
            engine_load, 0, 100
        )

        # 4. Generate higher RPM

        rpm = (
            800
            + speed * 25
            + engine_load * 15
            + self.rng.normal(0, 100, seconds)
        )

        rpm = np.clip(rpm, 800, 6000)

        # 5. Generate coolant temperature

        coolant_temp = self.rng.normal(
            90, 3, seconds
        )

        coolant_temp = np.clip(
            coolant_temp, 70, 110
        )

        # 6. Generate MAF

        maf = (
            2
            + (rpm / 6000) * 30
            + (engine_load / 100) * 50
            + self.rng.normal(0, 3, seconds)
        )

        maf = np.clip(maf, 1, 100)

        # 7. Generate synthetic fuel rate

        fuel_rate = (
            0.3
            + (rpm / 6000) * 2
            + (engine_load / 100) * 4
            + maf * 0.015
        )

        fuel_rate += self.rng.normal(
            0, 0.15, seconds
        )

        fuel_rate = np.clip(
            fuel_rate, 0.2, 15
        )

        # 8. Generate timestamps

        start_time = datetime.now()

        timestamps = [
            (start_time + timedelta(seconds=i)).isoformat()
            for i in range(seconds)
        ]

        # 9. Combine data

        data = pd.DataFrame({

            "vehicle_id": self.vehicle_id,

            "timestamp": timestamps,

            "fuel_type": self.fuel_type,

            "speed": np.round(speed, 2),

            "rpm": rpm.astype(int),

            "engine_load": np.round(engine_load, 2),

            "throttle": np.round(throttle, 2),

            "coolant_temp": np.round(coolant_temp, 2),

            "maf": np.round(maf, 2),

            "driving_mode": "aggressive",

            "fuel_rate": np.round(fuel_rate, 3)

        })

        assert all(
            field in data.columns
            for field in TELEMETRY_FIELDS
        )

        return data

    def generate_traffic_data(self, seconds=300):

        print("Generating traffic driving data...")

        # 1. Generate stop-and-go speed

        speed = np.zeros(seconds)

        for i in range(seconds):

            cycle = i % 40

            if cycle < 12:
                speed[i] = 0

            elif cycle < 25:
                speed[i] = self.rng.uniform(5, 25)

            else:
                speed[i] = self.rng.uniform(0, 18)

        # Add small variations
        speed += self.rng.normal(0, 1, seconds)
        speed = np.clip(speed, 0, 35)

        # 2. Generate throttle

        throttle = (
            3 + speed * 0.8
            + self.rng.normal(0, 2, seconds)
        )

        throttle = np.clip(throttle, 0, 45)

        # 3. Generate engine load

        engine_load = (
            8 + throttle * 0.65
            + self.rng.normal(0, 3, seconds)
        )

        engine_load = np.clip(engine_load, 5, 60)

        # 4. Generate RPM

        rpm = (
            800 + speed * 15
            + engine_load * 8
            + self.rng.normal(0, 40, seconds)
        )

        rpm = np.clip(rpm, 700, 3500)

        # 5. Coolant temperature

        coolant_temp = self.rng.normal(
            88, 2, seconds
        )

        # 6. Mass Air Flow

        maf = (
            2 + (rpm / 6000) * 20
            + (engine_load / 100) * 35
            + self.rng.normal(0, 1.5, seconds)
        )

        maf = np.clip(maf, 1, 60)

        # 7. Synthetic fuel rate

        fuel_rate = (
            0.3
            + (rpm / 6000) * 2
            + (engine_load / 100) * 4
            + maf * 0.015
        )

        fuel_rate += self.rng.normal(
            0, 0.1, seconds
        )

        fuel_rate = np.clip(fuel_rate, 0.2, 15)

        # 8. Timestamps

        start_time = datetime.now()

        timestamps = [
            (start_time + timedelta(seconds=i)).isoformat()
            for i in range(seconds)
        ]

        # 9. Create DataFrame

        data = pd.DataFrame({

            "vehicle_id": self.vehicle_id,
            "timestamp": timestamps,
            "fuel_type": self.fuel_type,
            "speed": np.round(speed, 2),
            "rpm": rpm.astype(int),
            "engine_load": np.round(engine_load, 2),
            "throttle": np.round(throttle, 2),
            "coolant_temp": np.round(coolant_temp, 2),
            "maf": np.round(maf, 2),
            "driving_mode": "traffic",
            "fuel_rate": np.round(fuel_rate, 3)

        })

        assert all(
            field in data.columns
            for field in TELEMETRY_FIELDS
        )

        return data

# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    simulator = VehicleSimulator()

    data = simulator.generate_traffic_data(
        seconds=300
    )

    print("\nFirst five traffic readings:")
    print(data.head())

    print("\nDataset shape:")
    print(data.shape)

    output_folder = (
        Path(__file__).resolve().parent / "data"
    )

    output_folder.mkdir(
        parents=True,
        exist_ok=True
    )

    output_file = (
        output_folder / "traffic_telemetry.csv"
    )

    data.to_csv(output_file, index=False)

    print("\nTraffic simulation completed!")
    print("File saved at:", output_file)

    print("\nAverage speed:")
    print(data["speed"].mean())

    print("\nAverage RPM:")
    print(data["rpm"].mean())

    print("\nAverage fuel rate:")
    print(data["fuel_rate"].mean())
