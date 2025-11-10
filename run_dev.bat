@echo off
echo ========================================
echo   AI Assistant - Development Server
echo ========================================
echo.
echo Starting with auto-reload enabled...
echo Any code changes will restart the server automatically!
echo.
echo Press Ctrl+C to stop
echo ========================================
echo.

cd /d "%~dp0"
call .venv\Scripts\activate.bat
set FLASK_ENV=development
set FLASK_DEBUG=1
python app.py
