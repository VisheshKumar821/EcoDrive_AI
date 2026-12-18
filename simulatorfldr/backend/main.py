
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from pathlib import Path
import sys

# Make the project root importable
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from simulatorfldr.ml.inference import predict_emissions

app = FastAPI(title="EcoDrive AI")

class Telemetry(BaseModel):
    speed: float
    rpm: float
    engine_load: float
    throttle: float
    coolant_temp: float
    maf: float
    fuel_type: str = "petrol"


@app.get("/")
def home():
    return {"message": "EcoDrive AI API is running"}


@app.post("/predict")
def predict(data: Telemetry):
    try:
        return predict_emissions(data.model_dump())
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

