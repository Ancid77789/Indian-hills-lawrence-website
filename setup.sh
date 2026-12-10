#!/bin/bash

# Indian Hills Board Approval Backend Setup Script
# This script sets up and runs the backend server

set -e

echo "=========================================="
echo "Indian Hills Board Approval Backend Setup"
echo "=========================================="
echo ""

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "Error: Node.js is not installed."
    echo "Please install Node.js from https://nodejs.org/"
    exit 1
fi

echo "✓ Node.js detected: $(node --version)"
echo ""

# Check if npm is installed
if ! command -v npm &> /dev/null; then
    echo "Error: npm is not installed."
    exit 1
fi

echo "✓ npm detected: $(npm --version)"
echo ""

# Install dependencies
echo "Installing dependencies..."
npm install
echo "✓ Dependencies installed"
echo ""

# Create data directory
if [ ! -d "data" ]; then
    echo "Creating data directory..."
    mkdir -p data
    echo "✓ Data directory created"
fi

echo ""
echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo "To start the server, run:"
echo "  npm start          (production mode)"
echo "  npm run dev        (development mode with auto-reload)"
echo ""
echo "The server will run on http://localhost:3000"
echo ""
echo "Open board-approval-backend.html in your browser to test the system."
echo ""
