@echo off
echo ========================================
echo        BELCOIN BLOCKCHAIN NODE
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from https://python.org
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies if requirements.txt exists
if exist "requirements.txt" (
    echo Installing dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo WARNING: Some dependencies failed to install
        echo Continuing anyway...
    )
)

REM Run the Belcoin node
echo.
echo Starting Belcoin node...
echo Press Ctrl+C to stop the node
echo.
python main.py

REM Keep window open if there was an error
if errorlevel 1 (
    echo.
    echo Node stopped with an error. Press any key to close...
    pause >nul
)
