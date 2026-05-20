#!/bin/bash

# AstroLife Installation Script
# Quick setup for testing the 16-planetary astrology app

set -e  # Exit on error

echo "🌟 AstroLife Installation Script"
echo "================================"
echo ""

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Functions
print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

# Check Python
echo "Checking Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    print_success "Python found: $PYTHON_VERSION"
else
    print_error "Python 3 not found. Please install Python 3.11+"
    exit 1
fi

# Check Node.js
echo ""
echo "Checking Node.js installation..."
if command -v node &> /dev/null; then
    NODE_VERSION=$(node --version)
    print_success "Node.js found: $NODE_VERSION"
else
    print_warning "Node.js not found. MCP server will not be available."
    print_info "Install from: https://nodejs.org/"
fi

echo ""
echo "================================"
echo "Installing Backend Dependencies"
echo "================================"
echo ""

cd backend

# Create virtual environment
if [ ! -d "venv" ]; then
    print_info "Creating Python virtual environment..."
    python3 -m venv venv
    print_success "Virtual environment created"
else
    print_info "Virtual environment already exists"
fi

# Activate virtual environment
print_info "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
print_info "Installing Python packages..."
echo ""

# Install core packages
pip install --upgrade pip setuptools wheel

# Install required packages one by one with status
packages=(
    "fastapi"
    "uvicorn[standard]"
    "pydantic"
    "pydantic-settings"
    "pyswisseph"
    "pytz"
    "geopy"
    "python-dotenv"
)

for package in "${packages[@]}"; do
    print_info "Installing $package..."
    pip install "$package" --quiet
    if [ $? -eq 0 ]; then
        print_success "$package installed"
    else
        print_error "Failed to install $package"
    fi
done

echo ""
print_success "Backend dependencies installed!"

# Test the calculator
echo ""
echo "================================"
echo "Testing Chart Calculator"
echo "================================"
echo ""

if python test_calculator.py; then
    print_success "Chart calculator test passed!"
else
    print_error "Chart calculator test failed"
    exit 1
fi

echo ""
echo "================================"
echo "Installation Complete!"
echo "================================"
echo ""

print_success "Backend is ready to use!"
echo ""
echo "Next steps:"
echo ""
echo "  1️⃣  Start Backend API:"
echo "     cd backend"
echo "     source venv/bin/activate"
echo "     python main.py"
echo ""
echo "  2️⃣  Test the API:"
echo "     curl http://localhost:8000/api/test-chart"
echo ""
echo "  3️⃣  Install Mobile App (optional):"
echo "     cd mobile"
echo "     npm install"
echo "     npm start"
echo ""
echo "  4️⃣  Install MCP Server (optional):"
echo "     cd mcp-server"
echo "     npm install"
echo "     npm run build"
echo ""
echo "📖 Documentation:"
echo "   • TEST_GUIDE.md - Complete testing guide"
echo "   • QUICKSTART.md - Quick start guide"
echo "   • SETUP.md - Detailed setup instructions"
echo ""
print_success "Happy star gazing! 🌟"
