@echo off
title AI Assistant - Auto-Reload Server
color 0A
echo.
echo ╔════════════════════════════════════════════════╗
echo ║     AI Assistant - Development Server          ║
echo ╚════════════════════════════════════════════════╝
echo.
echo [✓] Auto-reload ENABLED
echo [✓] Code changes restart server automatically
echo [✓] Web interface at http://localhost:5000
echo.
echo ┌────────────────────────────────────────────────┐
echo │ How to use:                                    │
echo │                                                │
echo │ 1. Open http://localhost:5000 in browser       │
echo │ 2. Edit any .py file and SAVE                  │
echo │ 3. Server restarts automatically!              │
echo │ 4. Click "Reload AI" button in browser         │
echo │                                                │
echo │ NO NEED TO RESTART MANUALLY!                   │
echo └────────────────────────────────────────────────┘
echo.
echo Press Ctrl+C to stop server
echo.
echo ════════════════════════════════════════════════
echo.

cd /d "%~dp0"
.venv\Scripts\python.exe app.py
pause
