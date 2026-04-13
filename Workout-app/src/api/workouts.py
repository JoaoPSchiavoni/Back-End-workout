from fastapi import APIRouter

workouts_router = APIRouter(prefix="/workouts", tags=["workouts"])

@workouts_router.get("/")
def get_workouts():
    return {"message": "Workouts"}