from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Workout

app = FastAPI(title="Workout Diary")


class WorkoutCreate(BaseModel):
    date: str = Field(..., min_length=1)
    exercise: str = Field(..., min_length=1)
    sets: int = Field(..., ge=1)
    reps: int = Field(..., ge=1)
    weight: float = Field(..., ge=0)


class WorkoutUpdate(BaseModel):
    date: str | None = Field(default=None, min_length=1)
    exercise: str | None = Field(default=None, min_length=1)
    sets: int | None = Field(default=None, ge=1)
    reps: int | None = Field(default=None, ge=1)
    weight: float | None = Field(default=None, ge=0)


class WorkoutOut(WorkoutCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int


@app.post("/workouts", response_model=WorkoutOut, status_code=201)
def create_workout(payload: WorkoutCreate, db: Session = Depends(get_db)) -> Workout:
    item = Workout(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@app.get("/workouts", response_model=list[WorkoutOut])
def list_workouts(db: Session = Depends(get_db)) -> list[Workout]:
    stmt = select(Workout).order_by(Workout.id)
    return list(db.scalars(stmt).all())


@app.get("/workouts/{workout_id}", response_model=WorkoutOut)
def get_workout(workout_id: int, db: Session = Depends(get_db)) -> Workout:
    item = db.get(Workout, workout_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Workout not found")
    return item


@app.put("/workouts/{workout_id}", response_model=WorkoutOut)
def update_workout(
    workout_id: int,
    payload: WorkoutUpdate,
    db: Session = Depends(get_db),
) -> Workout:
    item = db.get(Workout, workout_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Workout not found")
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item
