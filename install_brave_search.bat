@echo off
title Install Brave Search API Support
color 0A
echo.
echo ╔════════════════════════════════════════════════╗
echo ║   Installing Brave Search API Dependencies     ║
echo ╚════════════════════════════════════════════════╝
echo.
echo This will install:
echo   - python-dotenv (for .env file support)
echo   - brave-search-python (for Brave Search API)
echo.
echo Press any key to continue or Ctrl+C to cancel...
pause >nul
echo.
echo ════════════════════════════════════════════════
echo.

cd /d "%~dp0"

echo [1/3] Activating virtual environment...
call .venv\Scripts\activate
if errorlevel 1 (
    echo ❌ Failed to activate virtual environment
    echo Please run setup.bat first to create the virtual environment
    pause
    exit /b 1
)
echo ✓ Virtual environment activated
echo.

echo [2/3] Installing python-dotenv...
pip install python-dotenv
if errorlevel 1 (
    echo ❌ Failed to install python-dotenv
    pause
    exit /b 1
)
echo ✓ python-dotenv installed
echo.

echo [3/3] Installing brave-search-python...
pip install brave-search-python
if errorlevel 1 (
    echo ❌ Failed to install brave-search-python
    pause
    exit /b 1
)
echo ✓ brave-search-python installed
echo.

echo ════════════════════════════════════════════════
echo.
echo ✅ Installation Complete!
echo.
echo Next steps:
echo   1. Get FREE Brave Search API key from:
echo      https://brave.com/search/api/
echo.
echo   2. Copy .env.example to .env:
echo      copy .env.example .env
echo.
echo   3. Edit .env and add your API key:
echo      notepad .env
echo.
echo   4. Launch the application:
echo      START_HERE.bat
echo.
echo ════════════════════════════════════════════════
echo.
pause
