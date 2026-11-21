
from fastapi.testclient import TestClient

from src.app.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()
    assert data["status"] == "ok"
    assert data["model_version"] == "2"
    assert data["mlflow_run_id"]
    assert "git_sha" in data


def test_predict_valid_input():
    response = client.post(
        "/predict",
        json={
            "tenure_months": 5,
            "monthly_charges": 89.9,
            "contract": "month-to-month",
            "internet_service": "fiber",
            "support_calls": 0,
        },
    )

    assert response.status_code == 200
    assert "churn_probability" in response.json()
    assert "model_version" in response.json()


def test_predict_rejects_negative_tenure():
    response = client.post(
        "/predict",
        json={
            "tenure_months": -1,
            "monthly_charges": 89.9,
            "contract": "month-to-month",
            "internet_service": "fiber",
            "support_calls": 0,
        },
    )

    assert response.status_code == 422


def test_predict_rejects_missing_field():
    response = client.post(
        "/predict",
        json={
            "tenure_months": 5,
            "monthly_charges": 89.9,
            "contract": "month-to-month",
            "internet_service": "fiber",
        },
    )

    assert response.status_code == 422


def test_prediction_is_deterministic():
    customer = {
        "tenure_months": 5,
        "monthly_charges": 89.9,
        "contract": "month-to-month",
        "internet_service": "fiber",
        "support_calls": 0,
    }

    first = client.post("/predict", json=customer)
    second = client.post("/predict", json=customer)

    assert first.status_code == 200
    assert second.status_code == 200
    assert first.json() == second.json()


def test_predict_rejects_negative_monthly_charges():
    response = client.post(
        "/predict",
        json={
            "tenure_months": 5,
            "monthly_charges": -10,
            "contract": "month-to-month",
            "internet_service": "fiber",
            "support_calls": 0,
        },
    )

    assert response.status_code == 422

