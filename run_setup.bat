@echo off
set PYTHON_DIR=C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python*
for /d %%i in (%PYTHON_DIR%) do set PYTHON_PATH=%%i

if not defined PYTHON_PATH (
    echo Python installation not found in default location
    echo Please install Python from python.org
    pause
    exit
)

echo Found Python at: %PYTHON_PATH%
set PATH=%PYTHON_PATH%;%PYTHON_PATH%\Scripts;%PATH%

echo Installing requirements...
pip install -r requirements.txt

echo Setup complete!
echo You can now run Python using: python main_system.py
pause
