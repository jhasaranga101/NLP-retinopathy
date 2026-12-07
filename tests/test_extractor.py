from app.nlp.parameter_extractor import extract_line, extract_parameters
from app.nlp.date_extractor import extract_report_date, parse_date

def test_hba1c():
    item = extract_line("HbA1c: 7.2 % 4.0 - 5.6 H", 1, "PDF_TEXT")
    assert item["parameter"] == "HbA1c"
    assert item["value"] == 7.2
    assert item["unit"] == "%"

def test_creatinine():
    item = extract_line("Serum Creatinine 0.9 mg/dL", 1, "PDF_TEXT")
    assert item["parameter"] == "Creatinine"
    assert item["value"] == 0.9

def test_unmatched_line():
    assert extract_line("Patient name: Example", 1, "PDF_TEXT") is None

def test_page_collection():
    pages = [{
        "page": 1,
        "method": "PDF_TEXT",
        "text": "HbA1c 7.2 %\nSerum Creatinine 0.9 mg/dL"
    }]
    results, unmatched = extract_parameters(pages)
    assert len(results) == 2


def test_report_date_numeric():
    pages = [{"page": 1, "method": "PDF_TEXT",
              "text": "Patient Report\nReport Date: 12/05/2025"}]
    assert extract_report_date(pages) == "2025-05-12"


def test_report_date_month_name():
    pages = [{"page": 1, "method": "OCR",
              "text": "Collection Date - 7 Dec 2024"}]
    assert extract_report_date(pages) == "2024-12-07"


def test_report_date_missing():
    pages = [{"page": 1, "method": "PDF_TEXT",
              "text": "Patient name: Example"}]
    assert extract_report_date(pages) is None


def test_parse_dotted_date():
    assert parse_date("2026.12.07") == "2026-12-07"
