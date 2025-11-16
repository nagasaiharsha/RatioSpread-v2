@echo off
REM Option Trading System Setup Script for Windows

echo ==========================================
echo   Option Trading System - Setup Script
echo ==========================================
echo.

REM Check if Python is installed
echo Checking prerequisites...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [X] Python 3 is not installed. Please install Python 3.8 or higher.
    exit /b 1
) else (
    echo [V] Python 3 found
)

REM Check if Node.js is installed
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [X] Node.js is not installed. Please install Node.js 14 or higher.
    exit /b 1
) else (
    echo [V] Node.js found
)

echo.
echo ==========================================
echo   Backend Setup
echo ==========================================
echo.

REM Create virtual environment
echo Creating Python virtual environment...
echo --- Attempting to create venv ---
python -m venv venv
echo --- venv command finished ---

IF NOT EXIST venv (
    echo [X] FAILED: The 'venv' directory was not created.
    echo Please check your Python installation. The 'venv' module might be missing or corrupted.
    pause
    exit /b 1
) ELSE (
    echo [V] SUCCESS: The 'venv' directory was created.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install Python dependencies
echo Installing Python dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

if %errorlevel% equ 0 (
    echo [V] Backend dependencies installed successfully
) else (
    echo [X] Failed to install backend dependencies
    exit /b 1
)

REM Create .env file if it doesn't exist
if not exist .env (
    echo.
    echo Creating .env file from template...
    copy .env.example .env
    echo [!] Please edit .env file with your API credentials
) else (
    echo [V] .env file already exists
)

echo.
echo ==========================================
echo   Frontend Setup
echo ==========================================
echo.

REM Install frontend dependencies
cd frontend
echo Installing frontend dependencies...
call npm install

if %errorlevel% equ 0 (
    echo [V] Frontend dependencies installed successfully
) else (
    echo [X] Failed to install frontend dependencies
    exit /b 1
)

cd ..

echo.
echo ==========================================
echo   Setup Complete!
echo ==========================================
echo.
echo Next steps:
echo.
echo 1. Configure your API credentials:
echo    Edit .env file with your Shoonya and Dhan credentials
echo.
echo 2. Start the backend server:
echo    venv\Scripts\activate
echo    cd backend
echo    python main.py
echo.
echo 3. Start the frontend (in a new terminal):
echo    cd frontend
echo    npm start
echo.
echo 4. Open your browser:
echo    http://localhost:3000
echo.
echo Happy Trading! 
echo.

pause

