from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from mangum import Mangum

from run_predictions import predict_for_vehicle, predict_latest_for_vehicle

app = FastAPI(title="EcoDrive AI API")

# Allow React frontend requests (replace "*" with your React URL in production).
# NOTE: Leave CORS OFF in Lambda Function URL / API Gateway settings so headers
# are not duplicated.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def health_check():
    return {"status": "ok", "service": "EcoDrive AI API"}


@app.get("/data/latest/{vehicle_id}")
async def get_latest_data(vehicle_id: str):
    latest = await predict_latest_for_vehicle(vehicle_id)

    if not latest:
        raise HTTPException(status_code=404, detail="Data not found")

    return latest


@app.get("/data/{vehicle_id}")
async def get_data(vehicle_id: str):
    matches = await predict_for_vehicle(vehicle_id)

    if not matches:
        raise HTTPException(status_code=404, detail="Data not found")

    return matches


# AWS Lambda entry point (Handler: api.handler)
handler = Mangum(app)
