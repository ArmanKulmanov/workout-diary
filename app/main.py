from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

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
    id: int


_workouts: dict[int, WorkoutOut] = {}
_next_id = 1


@app.post("/workouts", response_model=WorkoutOut, status_code=201)
def create_workout(payload: WorkoutCreate) -> WorkoutOut:
    global _next_id
    item = WorkoutOut(id=_next_id, **payload.model_dump())
    _workouts[_next_id] = item
    _next_id += 1
    return item


@app.get("/workouts", response_model=list[WorkoutOut])
def list_workouts() -> list[WorkoutOut]:
    return list(_workouts.values())


@app.get("/workouts/{workout_id}", response_model=WorkoutOut)
def get_workout(workout_id: int) -> WorkoutOut:
    item = _workouts.get(workout_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Workout not found")
    return item


@app.put("/workouts/{workout_id}", response_model=WorkoutOut)
def update_workout(workout_id: int, payload: WorkoutUpdate) -> WorkoutOut:
    current = _workouts.get(workout_id)
    if current is None:
        raise HTTPException(status_code=404, detail="Workout not found")
    updated_data = current.model_dump(exclude={"id"})
    for key, value in payload.model_dump(exclude_unset=True).items():
        updated_data[key] = value
    updated = WorkoutOut(id=workout_id, **updated_data)
    _workouts[workout_id] = updated
    return updated
