# AI381 Lab 2 – Churn Prediction API

![CI](https://github.com/Ehdaa-Rami/AI381-Lab2-/actions/workflows/ci.yml/badge.svg)

## Project Overview

This project packages a customer churn prediction model into a REST API using FastAPI. It includes automated testing, code quality checks, Docker containerization, and security scanning using Trivy.

## Technologies

- Python 3.12
- FastAPI
- Scikit-learn
- Pydantic
- Pytest
- Ruff
- Docker
- GitHub Actions
- Trivy
- GitHub Container Registry (GHCR)

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks API health |
| POST | `/predict` | Predicts customer churn probability |

## Run with Docker

```bash
docker pull ghcr.io/ehdaa-rami/ai381-lab2:faa6ad882bc25d6fef0e9081199d5ca04ee1ab71

docker run -d --name ai381-lab2 -p 8000:8000 ghcr.io/ehdaa-rami/ai381-lab2:faa6ad882bc25d6fef0e9081199d5ca04ee1ab71
```

Open the API documentation:

http://localhost:8000/docs

## Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the API:

```bash
uvicorn src.app.main:app --reload
```

## Run Tests

```bash
ruff check src tests
python -m pytest -v
```

## Docker Security

The Docker image uses:

- Multi-stage build.
- Non-root application user.
- Docker HEALTHCHECK.
- Trivy vulnerability scanning.

The latest Trivy scan reported zero HIGH and CRITICAL vulnerabilities.

## CI/CD Pipeline

GitHub Actions automatically runs:

1. Ruff lint checks.
2. Pytest tests.
3. Docker image build.
4. Trivy security scan.
5. Pushes the Docker image to GHCR on pushes to the main branch.

## Docker Image

**Image:**

`ghcr.io/ehdaa-rami/ai381-lab2`

**Image Tag:**

`faa6ad882bc25d6fef0e9081199d5ca04ee1ab71`

**Image Digest:**

`sha256:00766cba8f18ecfd23ee2983e3e87ec40545094f3cc93a105f3a4987ae753638`

## Repository

https://github.com/Ehdaa-Rami/AI381-Lab2-

---

AI381 – MLOps Lab 2


## Pull Request Validation

This section demonstrates the automated CI checks that run when a Pull Request is created or updated. The changes are checked using Ruff and Pytest before merging into the main branch.

