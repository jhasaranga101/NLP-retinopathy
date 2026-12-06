from pathlib import Path
from app.extraction.image_reader import extract_image_text
from app.extraction.pdf_reader import extract_pdf_pages

def read_document(path: str):
    suffix = Path(path).suffix.lower()
    if suffix == ".pdf":
        return "pdf", extract_pdf_pages(path)
    if suffix in {".jpg", ".jpeg", ".png"}:
        return "image", [{
            "page": 1,
            "text": extract_image_text(path),
            "method": "OCR"
        }]
    raise ValueError("Unsupported file type")
