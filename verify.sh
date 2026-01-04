#!/bin/bash
# Kitchen Bots - Verification Script

echo "🔍 Verifying Kitchen Bots Installation..."
echo ""

ERRORS=0

# Check Python
if command -v python3 &> /dev/null; then
    echo "✅ Python 3: $(python3 --version)"
else
    echo "❌ Python 3 not found"
    ERRORS=$((ERRORS+1))
fi

# Check uv pip
if command -v uv &> /dev/null; then
    echo "✅ uv installed"
else
    echo "❌ uv not found"
    ERRORS=$((ERRORS+1))
fi

# Check solo-cli
if command -v solo &> /dev/null; then
    echo "✅ solo-cli: $(solo --version 2>&1 | head -n1)"
else
    echo "⚠️  solo-cli not found in PATH (you can configure this later)"
fi

# Check directory structure
echo ""
echo "📁 Checking directory structure..."

check_dir() {
    if [ -d "$1" ]; then
        echo "  ✅ $1"
    else
        echo "  ❌ $1 (missing)"
        ERRORS=$((ERRORS+1))
    fi
}

check_file() {
    if [ -f "$1" ]; then
        echo "  ✅ $1"
    else
        echo "  ❌ $1 (missing)"
        ERRORS=$((ERRORS+1))
    fi
}

check_dir "backend"
check_dir "backend/app"
check_dir "backend/app/api"
check_dir "backend/app/services"
check_dir "frontend"
check_dir "frontend/public"
check_dir "frontend/public/src"
check_dir "data"

echo ""
echo "📄 Checking key files..."

check_file "backend/requirements.txt"
check_file "backend/run.py"
check_file "backend/app/main.py"
check_file "frontend/public/index.html"
check_file "frontend/public/src/app.js"
check_file "README.md"
check_file "QUICKSTART.md"

# Check and activate virtual environment
echo ""
echo "🐍 Checking virtual environment..."

VENV_PATH="../.venv"
if [ -d "$VENV_PATH" ]; then
    echo "  ✅ Virtual environment found at $VENV_PATH"
    source "$VENV_PATH/bin/activate"
    echo "  ✅ Virtual environment activated"
else
    echo "  ⚠️  Virtual environment not found at $VENV_PATH"
fi

# Check Python dependencies
echo ""
echo "📦 Checking Python dependencies..."

if [ -f "backend/requirements.txt" ]; then
    cd backend
    if python3 -c "import fastapi" 2>/dev/null; then
        echo "  ✅ FastAPI installed"
    else
        echo "  ⚠️  FastAPI not installed (run: uv pip install -r requirements.txt)"
    fi
    
    if python3 -c "import uvicorn" 2>/dev/null; then
        echo "  ✅ Uvicorn installed"
    else
        echo "  ⚠️  Uvicorn not installed (run: uv pip install -r requirements.txt)"
    fi
    
    if python3 -c "import pydantic" 2>/dev/null; then
        echo "  ✅ Pydantic installed"
    else
        echo "  ⚠️  Pydantic not installed (run: uv pip install -r requirements.txt)"
    fi
    
    if python3 -c "import websockets" 2>/dev/null; then
        echo "  ✅ WebSockets installed"
    else
        echo "  ⚠️  WebSockets not installed (run: uv pip install -r requirements.txt)"
    fi
    cd ..
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

if [ $ERRORS -eq 0 ]; then
    echo "✅ All checks passed!"
    echo ""
    echo "🚀 You're ready to start Kitchen Bots!"
    echo ""
    echo "Next steps:"
    echo "  1. Install dependencies: source ../.venv/bin/activate && cd backend && uv pip install -r requirements.txt"
    echo "  2. Start the server: ./start.sh"
    echo "  3. Open browser: http://localhost:8080"
    echo ""
    echo "📖 Read QUICKSTART.md for more details"
else
    echo "❌ Found $ERRORS error(s)"
    echo ""
    echo "Please fix the errors above before starting Kitchen Bots"
fi

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

