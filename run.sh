#!/bin/bash

echo "========================================"
echo "        BELCOIN BLOCKCHAIN NODE"
echo "========================================"
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed or not in PATH"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

# Check Python version
python_version=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
required_version="3.8"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then
    echo "ERROR: Python $required_version or higher is required. Found: $python_version"
    exit 1
fi

echo "Python $python_version detected"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to create virtual environment"
        exit 1
    fi
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies if requirements.txt exists
if [ -f "requirements.txt" ]; then
    echo "Installing dependencies..."
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "WARNING: Some dependencies failed to install"
        echo "Continuing anyway..."
    fi
fi

# Run the Belcoin node
echo
echo "Starting Belcoin node..."
echo "Press Ctrl+C to stop the node"
echo
python3 main.py

# Check exit status
if [ $? -ne 0 ]; then
    echo
    echo "Node stopped with an error."
fi
