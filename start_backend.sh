#!/bin/bash

# Start Backend Server Script

echo "=========================================="
echo "  Starting Backend Server"
echo "=========================================="
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Please run setup.sh first."
    exit 1
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate 2>/dev/null || source venv/Scripts/activate 2>/dev/null

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "⚠ Warning: .env file not found. Using default configuration."
    echo "Please create .env file with your API credentials for production use."
    echo ""
fi

# Start the backend server
echo "Starting FastAPI server..."
echo "Backend will be available at: http://localhost:8000"
echo "WebSocket endpoint: ws://localhost:8000/ws"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

cd backend
python main.py

