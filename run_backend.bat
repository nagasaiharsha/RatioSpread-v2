@echo off
title Backend Server - Dhan Trading System

echo ==========================================
echo   Backend Server - Dhan Trading System
echo ==========================================
echo.
echo Starting backend server...
echo Server will run on: http://localhost:8000
echo WebSocket endpoint: ws://localhost:8000/ws
echo.
echo KEEP THIS WINDOW OPEN while using the app
echo Press Ctrl+C to stop the server
echo.
echo ==========================================
echo.

cd backend
python main.py

pause

