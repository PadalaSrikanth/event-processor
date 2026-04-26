#!/bin/bash

# Setup script for Unix-like systems (Linux/macOS)

echo "Checking for Python3 installation..."

if ! command -v python3 &> /dev/null; then
    echo "Python3 not found. Please install Python3 manually using your package manager."
    echo "For example:"
    echo "  - Ubuntu/Debian: sudo apt install python3 python3-venv"
    echo "  - CentOS/RHEL: sudo yum install python3"
    echo "  - macOS: brew install python"
    exit 1
fi

echo "Setting up virtual environment..."

python3 -m venv venv

echo "Virtual environment created in 'venv' folder."
echo "To activate: source venv/bin/activate"
echo "To deactivate: deactivate"
