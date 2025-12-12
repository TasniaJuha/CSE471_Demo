#!/bin/bash

echo "🍽️  Starting Restaurant Menu Manager..."
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.7+ first."
    exit 1
fi

# Check if Node is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js 14+ first."
    exit 1
fi

# Install Python dependencies if needed
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

echo "📦 Installing Python dependencies..."
source venv/bin/activate
pip install -q Flask flask-cors

# Install Node dependencies if needed
if [ ! -d "frontend/node_modules" ]; then
    echo "📦 Installing Node.js dependencies..."
    cd frontend
    npm install --silent
    cd ..
fi

echo ""
echo "✅ Dependencies installed!"
echo ""
echo "🚀 Starting servers..."
echo ""
echo "Backend will run on: http://localhost:5000"
echo "Frontend will run on: http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop both servers"
echo ""

# Start Flask backend in background
source venv/bin/activate
python app.py &
FLASK_PID=$!

# Wait a moment for Flask to start
sleep 2

# Start React frontend
cd frontend
npm start &
REACT_PID=$!

# Wait for user interrupt
trap "kill $FLASK_PID $REACT_PID 2>/dev/null; exit" INT TERM

wait

