@echo off
REM Start Backend Server Script for Windows

echo ==========================================
echo   Starting Backend Server
echo ==========================================
echo.

REM Check if virtual environment exists
if not exist venv (
    echo X Virtual environment not found. Please run setup.bat first.
    pause
    exit /b 1
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if .env file exists
if not exist .env (
    echo ! Warning: .env file not found. Using default configuration.
    echo Please create .env file with your API credentials for production use.
    echo.
)

REM Start the backend server
echo Starting FastAPI server...
echo Backend will be available at: http://localhost:8000
echo WebSocket endpoint: ws://localhost:8000/ws
echo.
echo Press Ctrl+C to stop the server
echo.

cd backend
python main.py

