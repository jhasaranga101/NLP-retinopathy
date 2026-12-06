import fitz
from PIL import Image
from app.extraction.image_reader import ocr_pil_image

def extract_pdf_pages(path: str):
    pages = []
    with fitz.open(path) as pdf:
        for index, page in enumerate(pdf):
            text = page.get_text("text") or ""
            if len(text.strip()) >= 30:
                method = "PDF_TEXT"
            else:
                pix = page.get_pixmap(dpi=250, alpha=False)
                image = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
                text = ocr_pil_image(image)
                method = "OCR"
            pages.append({"page": index + 1, "text": text, "method": method})
    return pages
