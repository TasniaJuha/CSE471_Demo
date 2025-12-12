@echo off
echo 🍽️  Starting Restaurant Menu Manager...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.7+ first.
    pause
    exit /b 1
)

REM Check if Node is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js is not installed. Please install Node.js 14+ first.
    pause
    exit /b 1
)

REM Install Python dependencies
echo 📦 Installing Python dependencies...
pip install -q Flask flask-cors

REM Install Node dependencies if needed
if not exist "frontend\node_modules" (
    echo 📦 Installing Node.js dependencies...
    cd frontend
    call npm install --silent
    cd ..
)

echo.
echo ✅ Dependencies installed!
echo.
echo 🚀 Starting servers...
echo.
echo Backend will run on: http://localhost:5000
echo Frontend will run on: http://localhost:3000
echo.
echo Press Ctrl+C to stop both servers
echo.

REM Start Flask backend
start "Flask Backend" cmd /k "python app.py"

REM Wait a moment
timeout /t 2 /nobreak >nul

REM Start React frontend
cd frontend
start "React Frontend" cmd /k "npm start"
cd ..

echo.
echo Servers are starting in separate windows...
echo Close those windows to stop the servers.
pause

