import cv2
import torch
import numpy as np
import torch.nn.functional as F
import uuid

from PIL import Image

from app.config import MODEL_PATH, RESULTS_DIR
from u2net import U2NET

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

print("Loading U2Net...")

model = U2NET(3, 1)

model.load_state_dict(
    torch.load(MODEL_PATH, map_location=device)
)

model.to(device)

model.eval()

print("U2Net loaded")

def process_measurement(
    image,
    x,
    y,
    width,
    height,
    distance_cm
):

    roi = image[y:y+height, x:x+width].copy()

    if roi.size == 0:
        return None

    img_resized = cv2.resize(roi, (320, 320))

    img_norm = img_resized.astype(np.float32) / 255.0

    inp = torch.from_numpy(
        img_norm.transpose(2, 0, 1)
    ).unsqueeze(0).to(device)

    with torch.no_grad():

        d1, *_ = model(inp)

        pred = torch.sigmoid(d1[0, 0, :, :]).cpu().numpy()

        pred = cv2.resize(pred, (width, height))

    binary = (pred > 0.5).astype(np.uint8) * 255

    contours, _ = cv2.findContours(
        binary,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    if not contours:
        return None

    chosen = max(contours, key=cv2.contourArea)

    rect = cv2.minAreaRect(chosen)

    (cx, cy), (w2, h2), angle = rect

    branch_width_px = min(w2, h2)

    branch_length_px = max(w2, h2)

    box = cv2.boxPoints(rect)

    box = np.int32(box)

    annotated = roi.copy()

    cv2.drawContours(
        annotated,
        [box],
        0,
        (0, 255, 0),
        2
    )

    sensor_width_mm = 3.0

    focal_length_mm = 3.6

    px_to_cm_factor = (
        sensor_width_mm * distance_cm
    ) / (image.shape[1] * focal_length_mm)

    diameter_mm = branch_width_px * px_to_cm_factor * 10

    length_mm = branch_length_px * px_to_cm_factor * 10

    cv2.putText(
        annotated,
        f"Diameter: {diameter_mm:.2f} mm",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    filename = f"{uuid.uuid4()}.jpg"

    result_path = RESULTS_DIR / filename

    cv2.imwrite(str(result_path), annotated)

    return {
        "diameter_mm": diameter_mm,
        "length_mm": length_mm,
        "result_image": f"/static/results/{filename}"
    }