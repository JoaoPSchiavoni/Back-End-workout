from fastapi import APIRouter

exercises_router = APIRouter(prefix="/exercises", tags=["exercises"])

@exercises_router.get("/")
def get_exercises():
    return {"message": "Exercises"}