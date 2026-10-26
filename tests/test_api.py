from fastapi.testclient import TestClient

from src.app.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_predict_valid_input():
    response = client.post(
        "/predict",
        json={
            "tenure_months": 5,
            "monthly_fee": 89.9,
            "contract": "month-to-month",
            "internet_service": "fiber",
            "support_calls": 0,
        },
    )

    assert response.status_code == 200
    assert "churn_probability" in response.json()


def test_predict_rejects_negative_tenure():
    response = client.post(
        "/predict",
        json={
            "tenure_months": -1,
            "monthly_fee": 89.9,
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
            "monthly_fee": 89.9,
            "contract": "month-to-month",
            "internet_service": "fiber",
        },
    )

    assert response.status_code == 422


def test_prediction_is_deterministic():
    customer = {
        "tenure_months": 5,
        "monthly_fee": 89.9,
        "contract": "month-to-month",
        "internet_service": "fiber",
        "support_calls": 0,
    }

    first = client.post("/predict", json=customer)
    second = client.post("/predict", json=customer)

    assert first.status_code == 200
    assert second.status_code == 200
    assert first.json() == second.json()


def test_predict_rejects_negative_monthly_fee():
    response = client.post(
        "/predict",
        json={
            "tenure_months": 5,
            "monthly_fee": -10,
            "contract": "month-to-month",
            "internet_service": "fiber",
            "support_calls": 0,
        },
    )

    assert response.status_code == 422
