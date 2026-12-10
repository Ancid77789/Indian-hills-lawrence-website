@echo off
REM Indian Hills Board Approval Backend Setup and Run (Python)
REM This script sets up and runs the backend server

setlocal enabledelayedexpansion

echo.
echo ==========================================
echo Indian Hills Board Approval Backend
echo ==========================================
echo.

REM Check if Python is installed
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo Error: Python is not installed.
    echo Please install Python 3 from https://www.python.org/
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo ✓ Python detected: %PYTHON_VERSION%
echo.

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating Python virtual environment...
    python -m venv venv
    echo ✓ Virtual environment created
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo ✓ Virtual environment activated
echo.

REM Install requirements
echo Installing Python packages...
pip install -r requirements.txt --quiet
if %errorlevel% neq 0 (
    echo Error: Failed to install Python packages
    pause
    exit /b 1
)
echo ✓ Dependencies installed
echo.

REM Create data directory
if not exist "data" (
    echo Creating data directory...
    mkdir data
    echo ✓ Data directory created
)

echo ==========================================
echo Starting Board Approval Server...
echo ==========================================
echo.
echo Server will run on http://localhost:5000
echo Press Ctrl+C to stop the server
echo.
echo To test the system, open in your browser:
echo file:///C:/Users/blueb/Documents/IHNA/Indian-hills-lawrence-website/board-approval-backend.html
echo.

REM Start the server
python server.py

pause
