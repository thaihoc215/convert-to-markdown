@echo off
setlocal

echo === MarkItDown Converter Environment Setup ===

:: Check if .venv exists
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv

    echo Activating virtual environment and installing dependencies...
    call .venv\Scripts\activate.bat
    pip install -r requirements.txt
) else (
    echo Activating virtual environment...
    call .venv\Scripts\activate.bat
)

echo Starting converter application...
echo.
python convert_to_md.py

echo.
pause
