from pydantic import BaseModel

class ROIRequest(BaseModel):

    x: int
    y: int
    width: int
    height: int

    distance_cm: float