#!/bin/bash
# Kitchen Bots - Start Script

echo "🤖 Starting Kitchen Bots..."

# Check if in correct directory
if [ ! -d "backend" ]; then
    echo "❌ Error: Please run this script from the kitchen-bots directory"
    exit 1
fi

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 is not installed"
    exit 1
fi

# Check if solo-cli is available
if ! command -v solo &> /dev/null; then
    echo "⚠️  Warning: solo-cli not found in PATH"
    echo "   Make sure solo is installed and accessible"
fi

# Create data directory if it doesn't exist
mkdir -p data

# Check if requirements are installed
echo "📦 Checking dependencies..."

# Use the parent directory's virtual environment
VENV_PATH="../.venv"
if [ ! -d "$VENV_PATH" ]; then
    echo "❌ Error: Virtual environment not found at $VENV_PATH"
    echo "   Please create it first: python3 -m venv $VENV_PATH"
    exit 1
fi

echo "🔧 Activating virtual environment..."
source "$VENV_PATH/bin/activate"

echo "📦 Installing dependencies..."
cd backend
uv pip install -q -r requirements.txt

# Start the server
echo "🚀 Starting Kitchen Bots server..."
echo "   Navigate to http://localhost:8080 in your browser"
echo ""
echo "   Press Ctrl+C to stop the server"
echo ""

python run.py

