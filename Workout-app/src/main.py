from fastapi import FastAPI
from src.api.auth import auth_router
from src.api.exercises import exercises_router
from src.api.workouts import workouts_router
from src.api.schedules import schedules_router
from src.api.users import users_router


app = FastAPI()


app.include_router(auth_router)
app.include_router(exercises_router)
app.include_router(workouts_router)
app.include_router(schedules_router)
app.include_router(users_router)

@app.get("/")
def read_root():
    return {"OLA": "MUNDO"}