#!/bin/bash

# Start Frontend Server Script

echo "=========================================="
echo "  Starting Frontend Server"
echo "=========================================="
echo ""

# Check if node_modules exists
if [ ! -d "frontend/node_modules" ]; then
    echo "❌ Frontend dependencies not found. Please run setup.sh first."
    exit 1
fi

# Start the frontend server
echo "Starting React development server..."
echo "Frontend will be available at: http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

cd frontend
npm start

