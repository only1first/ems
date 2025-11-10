@echo off
setlocal

REM Try different possible Python paths
SET paths=^
C:\Python39\python.exe;^
C:\Python310\python.exe;^
C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python39\python.exe;^
C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python310\python.exe;^
C:\Program Files\Python39\python.exe;^
C:\Program Files\Python310\python.exe

for %%p in (%paths%) do (
    if exist %%p (
        echo Found Python: %%p
        %%p main_system.py
        goto :end
    )
)

echo Python not found in common locations.
echo Please install Python from https://www.python.org/downloads/
echo Make sure to check "Add Python to PATH" during installation
pause

:end

powershell -ExecutionPolicy Bypass -File "%~dp0setup_and_run.ps1"
pause
