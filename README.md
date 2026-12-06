# Medical Lab Report Extractor — Version 1

Extracts lab parameter labels, numeric values, units, simple reference ranges and reported H/L flags from digital PDFs, scanned PDFs and JPG/JPEG/PNG images.

## Requirements
- Python 3.10+
- Tesseract OCR installed separately for scanned PDFs/images.
- Windows installer: https://github.com/UB-Mannheim/tesseract/wiki

## Windows setup
```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```
If PowerShell blocks activation:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```
If Tesseract is not at the default path:
```powershell
$env:TESSERACT_CMD = "C:\Program Files\Tesseract-OCR\tesseract.exe"
```

## Start API
```powershell
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs and use `POST /extract`.

## Important
This is a prototype, not a diagnostic system. Verify every result against the original report. Version 1 works best when the test name and result are on the same line. Complex tables, handwriting, split-line results and unusual layouts need later improvements. The dictionary is editable and not exhaustive.
