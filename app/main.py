from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.routes.camera import router as camera_router
from app.routes.sensor import router as sensor_router
from app.routes.measurement import router as measurement_router
from app.routes.health import router as health_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static"
)

app.include_router(camera_router)

app.include_router(sensor_router)

app.include_router(measurement_router)

app.include_router(health_router)

@app.get("/")
def root():

    return {
        "message": "FastAPI Vision Server Running"
    }