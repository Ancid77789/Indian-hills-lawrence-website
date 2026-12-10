@echo off
REM Indian Hills Board Approval Backend Setup Script (Windows)
REM This script sets up and runs the backend server

setlocal enabledelayedexpansion

echo.
echo ==========================================
echo Indian Hills Board Approval Backend Setup
echo ==========================================
echo.

REM Check if Node.js is installed
where node >nul 2>nul
if %errorlevel% neq 0 (
    echo Error: Node.js is not installed.
    echo Please install Node.js from https://nodejs.org/
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('node --version') do set NODE_VERSION=%%i
echo ✓ Node.js detected: %NODE_VERSION%
echo.

REM Check if npm is installed
where npm >nul 2>nul
if %errorlevel% neq 0 (
    echo Error: npm is not installed.
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('npm --version') do set NPM_VERSION=%%i
echo ✓ npm detected: %NPM_VERSION%
echo.

REM Install dependencies
echo Installing dependencies...
call npm install
if %errorlevel% neq 0 (
    echo Error: Failed to install dependencies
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

echo.
echo ==========================================
echo Setup Complete!
echo ==========================================
echo.
echo To start the server, run:
echo   npm start          (production mode)
echo   npm run dev        (development mode with auto-reload)
echo.
echo The server will run on http://localhost:3000
echo.
echo Open board-approval-backend.html in your browser to test the system.
echo.
pause
