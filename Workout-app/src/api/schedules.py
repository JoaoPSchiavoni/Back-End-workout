from fastapi import APIRouter

schedules_router = APIRouter(prefix="/schedules", tags=["schedules"])

@schedules_router.get("/")
def get_schedules():
    return {"message": "Schedules"}