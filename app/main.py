
from pathlib import Path
from tempfile import NamedTemporaryFile
import logging

from fastapi import FastAPI, File, HTTPException, UploadFile

from app.config import ALLOWED_EXTENSIONS, MAX_UPLOAD_SIZE
from app.extraction.document_reader import read_document
from app.nlp.parameter_extractor import extract_parameters
from app.nlp.test_classifier import group_parameters_by_test
from app.nlp.date_extractor import extract_report_date

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Medical Laboratory Report Extractor",
    description="Medical PDF/image OCR and parameter extraction.",
    version="1.0.0"
)


@app.get("/")
def health_check():
    return {
        "status": "running",
        "message": "Medical report extractor API"
    }


@app.post("/extract")
async def extract_report(file: UploadFile = File(...)):

    filename = Path(file.filename or "upload").name
    suffix = Path(filename).suffix.lower()

    if suffix not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Upload a PDF, JPG, JPEG or PNG file."
        )

    data = await file.read()

    if not data:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty."
        )

    if len(data) > MAX_UPLOAD_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File exceeds the 15 MB upload limit."
        )

    temp_path = None

    try:
        # Create and close the temporary file before reading it.
        with NamedTemporaryFile(delete=False, suffix=suffix) as temp:
            temp.write(data)
            temp_path = Path(temp.name)

        # The file is now closed and accessible to PDF/OCR libraries.
        document_type, pages = read_document(str(temp_path))

        parameters, unmatched_lines = extract_parameters(pages)

        tests = group_parameters_by_test(parameters)
        report_date = extract_report_date(pages)
        return {
            "filename": filename,
            "report_date": report_date,
            "tests": tests
        }

    except Exception as exc:

        logger.exception("Medical report extraction failed")

        raise HTTPException(
            status_code=500,
            detail=f"Extraction failed: {str(exc)}"
        )

    finally:
        if temp_path and temp_path.exists():
            temp_path.unlink()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
