import asyncio
import json
import os

import boto3
from boto3.dynamodb.conditions import Key

from simulatorfldr.ml.inference import predict_emissions

TABLE_NAME = os.getenv("TABLE_NAME", "EcoDrive_Telemetry")
AWS_REGION = os.getenv("AWS_REGION", "ap-south-1")

# Created once and reused across warm Lambda calls
_dynamodb = boto3.resource("dynamodb", region_name=AWS_REGION)
_table = _dynamodb.Table(TABLE_NAME)


def _fetch_all_sync():
    items = []
    response = _table.scan()
    items.extend(response.get("Items", []))
    while "LastEvaluatedKey" in response:
        response = _table.scan(ExclusiveStartKey=response["LastEvaluatedKey"])
        items.extend(response.get("Items", []))
    return items


def _fetch_by_vehicle_sync(vehicle_id: str):
    items = []
    response = _table.query(
        KeyConditionExpression=Key("vehicle-id").eq(vehicle_id)
    )
    items.extend(response.get("Items", []))
    while "LastEvaluatedKey" in response:
        response = _table.query(
            KeyConditionExpression=Key("vehicle-id").eq(vehicle_id),
            ExclusiveStartKey=response["LastEvaluatedKey"],
        )
        items.extend(response.get("Items", []))
    return items


def _fetch_latest_by_vehicle_sync(vehicle_id: str):
    response = _table.query(
        KeyConditionExpression=Key("vehicle-id").eq(vehicle_id),
        ScanIndexForward=False,  # sort descending by timestamp
        Limit=1,
    )
    items = response.get("Items", [])
    return items[0] if items else None


async def fetch_telemetry_items():
    """Fetch all rows from the DynamoDB table without blocking."""
    return await asyncio.to_thread(_fetch_all_sync)


async def fetch_items_by_vehicle(vehicle_id: str):
    """Query DynamoDB directly by partition key (vehicle-id)."""
    return await asyncio.to_thread(_fetch_by_vehicle_sync, vehicle_id)


async def fetch_latest_item_by_vehicle(vehicle_id: str):
    """Query DynamoDB for the single latest item by vehicle-id."""
    return await asyncio.to_thread(_fetch_latest_by_vehicle_sync, vehicle_id)


def predict_item(item):
    """Run the ML model on a single DynamoDB item."""
    telemetry_input = {
        "speed": float(item["speed"]),
        "rpm": float(item["rpm"]),
        "engine_load": float(item["engine_load"]),
        "throttle": float(item["throttle"]),
        "coolant_temp": float(item["coolant_temp"]),
        "maf": float(item["maf"]),
        "fuel_type": str(item.get("fuel_type", "petrol")),
    }

    prediction = predict_emissions(telemetry_input)

    return {
        "vehicle-id": item.get("vehicle-id"),
        "timestamp": item.get("timestamp"),
        **prediction,
    }


async def predict_for_vehicle(vehicle_id: str):
    """Fetch one vehicle's rows from DynamoDB and run predictions on each."""
    items = await fetch_items_by_vehicle(vehicle_id)
    return [predict_item(item) for item in items]


async def predict_latest_for_vehicle(vehicle_id: str):
    """Fetch the latest row for a vehicle from DynamoDB and run prediction."""
    item = await fetch_latest_item_by_vehicle(vehicle_id)
    return predict_item(item) if item else None


async def main():
    items = await fetch_telemetry_items()

    results = []
    for item in items:
        result = predict_item(item)
        results.append(result)
        print(json.dumps(result, indent=2))

    return results


if __name__ == "__main__":
    asyncio.run(main())
