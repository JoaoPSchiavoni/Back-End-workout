from fastapi import APIRouter

exercises_router = APIRouter(prefix="/exercises", tags=["exercises"])

@exercises_router.get("/")
async def get_exercises():
    """
Exercise Catalog Module.

Provides access to the global list of available exercises. This module
is primarily read-only for standard users and includes administrative 
tools for data seeding.

Endpoints:
    - GET /exercises: Retrieve a list of all exercises with optional filtering.
    - GET /exercises/{id}: Get detailed information about a specific exercise.
    - POST /exercises/seed: (Admin only) Populate the database with initial data.
"""
    return {"message": "Exercises"}