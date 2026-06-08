from picamera2 import Picamera2
import cv2


import time

picam2 = None

def initialize_camera():

    global picam2

    if picam2 is None:

        picam2 = Picamera2()

        config = picam2.create_preview_configuration(
            main={"size": (1280, 720)}
        )

        picam2.configure(config)

        picam2.start()

        time.sleep(2)

        print("Camera initialized")

def capture_frame():

    global picam2

    if picam2 is None:
        initialize_camera()

    frame = picam2.capture_array()

    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

    return frame