@echo off
title Expand AI Vocabulary
color 0B
echo.
echo ╔════════════════════════════════════════════════╗
echo ║      Expand AI Vocabulary - Easy Mode          ║
echo ╚════════════════════════════════════════════════╝
echo.

cd /d "%~dp0"
.venv\Scripts\python.exe expand_knowledge.py
echo.
pause
