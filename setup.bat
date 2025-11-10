@echo off
setlocal enabledelayedexpansion

echo Checking Python installation...

where python >nul 2>nul
if %errorlevel% neq 0 (
    echo Python is not found in PATH
    echo Please download and install Python from:
    echo https://www.python.org/downloads/
    echo.
    echo IMPORTANT: During installation, CHECK "Add Python to PATH"
    echo.
    start https://www.python.org/downloads/
    pause
    exit /b 1
)

echo Python found! Installing requirements...
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

echo Starting the AI system...
python main_system.py
pause
