
from pathlib import Path
import json
import os

import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parents[2]

MODEL_PATH = ROOT / "artifacts" / "model.joblib"
CHAMPION_PATH = ROOT / "artifacts" / "champion.json"

model = joblib.load(MODEL_PATH)

with open(CHAMPION_PATH, "r") as file:
    champion = json.load(file)

MODEL_VERSION = str(champion["mlflow_model_version"])
MLFLOW_RUN_ID = champion["mlflow_run_id"]
GIT_SHA = os.getenv("GIT_SHA", "unknown")

FEATURES = [
    "tenure_months",
    "monthly_charges",
    "contract",
    "internet_service",
    "support_calls",
]

app = FastAPI(title="AI381 Lab 3 Churn API")


class CustomerInput(BaseModel):
    tenure_months: int = Field(ge=0)
    monthly_charges: float = Field(ge=0)
    contract: str = Field(min_length=1)
    internet_service: str = Field(min_length=1)
    support_calls: int = Field(ge=0)


@app.get("/health")
def health():
    return {
        "status": "ok",
        "model_version": MODEL_VERSION,
        "mlflow_run_id": MLFLOW_RUN_ID,
        "git_sha": GIT_SHA,
    }


@app.post("/predict")
def predict(customer: CustomerInput):
    data = customer.model_dump()
    X = pd.DataFrame([data], columns=FEATURES)

    probability = float(model.predict_proba(X)[0, 1])

    return {
        "churn_probability": round(probability, 3),
        "model_version": MODEL_VERSION,
    }

