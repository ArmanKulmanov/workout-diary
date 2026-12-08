import os
import sys
from pathlib import Path

ROOT_DIR = str(Path(__file__).resolve().parent.parent)
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

os.environ.setdefault(
    "DATABASE_URL",
    "postgresql+psycopg://postgres:gta7878gta@localhost:5555/workout_diary",
)

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_get_and_update_workout():
    payload = {
        "date": "2026-12-09",
        "exercise": "Squat",
        "sets": 3,
        "reps": 10,
        "weight": 100.0,
    }
    created = client.post("/workouts", json=payload)
    assert created.status_code == 201
    data = created.json()
    workout_id = data["id"]
    assert data["exercise"] == "Squat"

    fetched = client.get(f"/workouts/{workout_id}")
    assert fetched.status_code == 200
    assert fetched.json()["id"] == workout_id

    updated = client.put(
        f"/workouts/{workout_id}",
        json={
            "date": "2026-12-09",
            "exercise": "Squat",
            "sets": 4,
            "reps": 8,
            "weight": 110.0,
        },
    )
    assert updated.status_code == 200
    assert updated.json()["sets"] == 4
    assert updated.json()["weight"] == 110.0


def test_get_nonexistent_workout_returns_404():
    response = client.get("/workouts/999999")
    assert response.status_code == 404


def test_create_workout_validation_error_returns_422():
    response = client.post("/workouts", json={"exercise": ""})
    assert response.status_code == 422
