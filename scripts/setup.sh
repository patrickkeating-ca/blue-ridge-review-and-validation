#!/bin/bash
# Blue Ridge Setup Script for Linux/Mac

set -e

echo "========================================"
echo "Blue Ridge Setup"
echo "========================================"
echo ""

# Check Python version
echo "Checking Python version..."
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
REQUIRED_VERSION="3.8"

if ! python3 -c "import sys; exit(0 if sys.version_info >= (3, 8) else 1)"; then
    echo "ERROR: Python 3.8 or higher is required (found $PYTHON_VERSION)"
    echo "Please upgrade Python"
    exit 1
fi

echo "Python version OK ($PYTHON_VERSION)"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "Virtual environment created"
else
    echo "Virtual environment already exists"
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo ""
echo "Installing dependencies..."
if ! pip install -r requirements.txt; then
    echo ""
    echo "WARNING: Some dependencies failed to install"
    echo "Running fallback installation..."
    python scripts/install_deps.py
fi

# Create necessary directories
echo ""
echo "Creating necessary directories..."
mkdir -p data/input
mkdir -p data/output
mkdir -p data/guides
mkdir -p reports
mkdir -p logs

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo ""
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "Please review and update .env with your settings"
fi

# Create .gitkeep files
touch data/output/.gitkeep
touch reports/.gitkeep

# Make scripts executable
chmod +x scripts/*.sh

echo ""
echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "Next steps:"
echo "1. Review and update .env file with your settings"
echo "2. Activate the virtual environment: source venv/bin/activate"
echo "3. Review documentation in docs/ folder"
echo "4. Try the web interface: open web/index.html in your browser"
echo "5. Run a test validation: python src/main.py --help"
echo ""
echo "For help, see docs/user-guide/getting-started.md"
echo ""
