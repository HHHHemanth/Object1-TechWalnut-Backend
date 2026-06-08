from fastapi import APIRouter
import cv2

from app.schemas.roi import ROIRequest

from app.services.camera_service import capture_frame

from app.services.measurement_service import process_measurement

router = APIRouter()

@router.post("/measure")
def measure(data: ROIRequest):

    frame = capture_frame()

    result = process_measurement(
        frame,
        data.x,
        data.y,
        data.width,
        data.height,
        data.distance_cm
    )

    if result is None:

        return {
            "success": False
        }

    return {
        "success": True,
        **result
    }