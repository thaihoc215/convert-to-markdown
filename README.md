# MarkItDown Converter

A reusable Python application to convert files (Word documents, PDFs, etc.) to Markdown using Microsoft's `markitdown` library.

## Files

| File | Purpose |
|---|---|
| `convert_to_md.py` | Main interactive CLI script |
| `converter_utils.py` | Path resolution utility (importable) |
| `requirements.txt` | Python dependencies |
| `run_converter.bat` | Windows one-click launcher (auto-manages venv) |
| `test_converter.py` | Unit tests for path resolution |

## Usage (Windows — easiest)

1. Double-click `run_converter.bat`
2. On first run it automatically creates `.venv` and installs all dependencies
3. Paste the input file path when prompted (quotes from "Copy as path" are handled automatically)
4. Paste an output path or press Enter to save alongside the original file with a `.md` extension

## Usage (Mac/Linux — manual)

```bash
# First time only: create venv and install dependencies
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Every subsequent run
source .venv/bin/activate
python convert_to_md.py
```

## Running tests

```bash
source .venv/bin/activate   # or .venv\Scripts\activate on Windows
pytest test_converter.py -v
```

## Supported file types

| Format | Extensions | Notes |
|---|---|---|
| Word | `.docx` | Via `markitdown[docx]` + mammoth |
| PDF | `.pdf` | Via `markitdown[pdf]` + pdfplumber |
| Images (native) | `.jpg`, `.jpeg`, `.png` | EXIF metadata extraction |
| Images (via Pillow) | `.gif`, `.webp`, `.bmp`, `.tiff`, `.tif` | Converted to PNG before processing |
| Web | `.html`, `.htm` | |
| Spreadsheets | `.csv`, `.xlsx` | |
| Presentations | `.pptx` | |
| E-book | `.epub` | |
| Text | `.txt`, `.md` | |
| Archive | `.zip` | Recursively converts contents |

> **Note on images:** markitdown extracts EXIF metadata (size, title, GPS, etc.) from images.
> Pixel-level content description requires an LLM client (optional, not configured by default).
