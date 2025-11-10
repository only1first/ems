@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo Starting AI System...
echo.
.venv\Scripts\python.exe main_system.py
pause
