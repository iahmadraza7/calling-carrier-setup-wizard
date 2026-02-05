@echo off
echo Starting Carrier Setup Wizard Backend...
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

if not defined BACKEND_PORT (
    set BACKEND_PORT=8000
)

echo Starting FastAPI server on http://localhost:%BACKEND_PORT%
echo API docs available at http://localhost:%BACKEND_PORT%/docs
echo.

if "%BACKEND_PORT%"=="8001" (
    echo If port 8001 is in use, set BACKEND_PORT environment variable:
    echo   set BACKEND_PORT=8001
    echo   start-backend.bat
) else (
    echo If port 8000 is in use, set BACKEND_PORT environment variable:
    echo   set BACKEND_PORT=8001
    echo   start-backend.bat
)

echo.
echo Press Ctrl+C to stop the server
echo.

cd backend
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port %BACKEND_PORT%
