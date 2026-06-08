from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from app.services.camera_service import capture_frame

import cv2

router = APIRouter()

@router.get("/capture")
def capture():

    frame = capture_frame()

    success, buffer = cv2.imencode(".jpg", frame)

    return StreamingResponse(
        iter([buffer.tobytes()]),
        media_type="image/jpeg"
    )

def generate_frames():

    while True:

        frame = capture_frame()

        success, buffer = cv2.imencode(".jpg", frame)

        frame_bytes = buffer.tobytes()

        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n" +
            frame_bytes +
            b"\r\n"
        )

@router.get("/stream")
def stream():

    return StreamingResponse(
        generate_frames(),
        media_type="multipart/x-mixed-replace; boundary=frame"
    )