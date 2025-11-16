@echo off
REM Start Frontend Server Script for Windows

echo ==========================================
echo   Starting Frontend Server
echo ==========================================
echo.

REM Check if node_modules exists
if not exist frontend\node_modules (
    echo X Frontend dependencies not found. Please run setup.bat first.
    pause
    exit /b 1
)

REM Start the frontend server
echo Starting React development server...
echo Frontend will be available at: http://localhost:3000
echo.
echo Press Ctrl+C to stop the server
echo.

cd frontend
npm start

