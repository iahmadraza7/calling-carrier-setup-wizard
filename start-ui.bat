@echo off
echo Starting Carrier Setup Wizard UI...
echo.

if exist ".venv" (
    call .venv\Scripts\activate
) else if exist "venv" (
    call venv\Scripts\activate
) else (
    echo Creating virtual environment...
    python -m venv .venv
    call .venv\Scripts\activate
    echo Installing dependencies...
    pip install -r requirements.txt
)

echo Starting Streamlit UI...
echo The UI will open automatically in your browser
echo.
echo Press Ctrl+C to stop the UI
echo.

cd ui
streamlit run streamlit_app.py
