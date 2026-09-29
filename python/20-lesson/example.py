# FastAPI example (run with uvicorn)
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class HabitIn(BaseModel):
    name: str
    target: int = 1

@app.post("/habits")
def create_habit(habit: HabitIn):
    return {"id": 1, **habit.model_dump()}
