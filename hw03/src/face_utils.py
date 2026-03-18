import cv2
import numpy as np
from PIL import Image, ImageDraw
from typing import List, Dict, Tuple


def detect_faces(image: Image.Image) -> Tuple[Image.Image, List[Dict]]:
    rgb_image = np.array(image.convert("RGB"))
    gray = cv2.cvtColor(rgb_image, cv2.COLOR_RGB2GRAY)

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    result_image = image.convert("RGB").copy()
    draw = ImageDraw.Draw(result_image)

    results = []

    for (x, y, w, h) in faces:
        left, top, right, bottom = x, y, x + w, y + h
        draw.rectangle([(left, top), (right, bottom)], outline="red", width=3)

        results.append({
            "name": "Face",
            "location": {
                "top": top,
                "right": right,
                "bottom": bottom,
                "left": left
            }
        })

    return result_image, results