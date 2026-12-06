from app.nlp.parameter_extractor import extract_line, extract_parameters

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
