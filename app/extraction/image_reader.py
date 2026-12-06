import numpy as np
import cv2
import pytesseract
from PIL import Image
from app.config import TESSERACT_CMD

if TESSERACT_CMD:
    pytesseract.pytesseract.tesseract_cmd = TESSERACT_CMD

def ocr_pil_image(image: Image.Image) -> str:
    rgb = np.array(image.convert("RGB"))
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)

    if gray.shape[1] < 1800:
        scale = min(2.0, 1800 / max(gray.shape[1], 1))
        gray = cv2.resize(gray, None, fx=scale, fy=scale,
                          interpolation=cv2.INTER_CUBIC)

    gray = cv2.medianBlur(gray, 3)
    processed = cv2.adaptiveThreshold(
        gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY, 31, 11
    )
    return pytesseract.image_to_string(processed, config="--oem 3 --psm 6")

def extract_image_text(path: str) -> str:
    with Image.open(path) as image:
        return ocr_pil_image(image)
