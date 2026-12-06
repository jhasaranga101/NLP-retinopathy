import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MAX_UPLOAD_SIZE = 15 * 1024 * 1024
ALLOWED_EXTENSIONS = {".pdf", ".jpg", ".jpeg", ".png"}
TESSERACT_CMD = os.getenv("TESSERACT_CMD")
