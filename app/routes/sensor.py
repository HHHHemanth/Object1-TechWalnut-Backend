from fastapi import APIRouter

from app.services.hcsr04_service import get_distance

router = APIRouter()

@router.get("/distance")
def distance():

    value = get_distance()

    return {
        "distance_cm": value
    }