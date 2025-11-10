@echo off
setlocal enabledelayedexpansion

echo Checking if "python" is available in PATH...
where python >nul 2>nul
if %errorlevel%==0 (
    echo Python found in PATH:
    python --version
    goto :run
)

echo Python not found in PATH. Searching common install locations...
set "PY_EXE="

rem Search for typical install folders
for %%P in (
  "%LOCALAPPDATA%\Programs\Python\Python*"
  "C:\Program Files\Python*"
  "C:\Program Files (x86)\Python*"
  "C:\Python*"
) do (
  for /d %%D in (%%~P) do (
    if exist "%%~D\python.exe" (
      set "PY_EXE=%%~D\python.exe"
      goto :found
    )
  )
)

:found
if defined PY_EXE (
    echo Found python at: "%PY_EXE%"
    for %%I in ("%PY_EXE%") do set "PY_DIR=%%~dpI"
    rem Remove possible trailing backslash (setx can handle it but keep consistent)
    if "!PY_DIR:~-1!"=="\" set "PY_DIR=!PY_DIR:~0,-1!"
    echo Python directory: !PY_DIR!

    rem Add to PATH for current session
    set "OLD_PATH=%PATH%"
    set "PATH=!PY_DIR!;!PY_DIR!\Scripts;!OLD_PATH!"
    echo Temporarily added to PATH for this session.
    python --version

    rem Ask user whether to add to user PATH permanently
    echo.
    choice /m "Do you want to add Python and Scripts to your USER PATH permanently (recommended)?"
    if errorlevel 2 (
        echo Skipping permanent PATH update.
    ) else (
        rem Use setx to update USER PATH (may be truncated if very long)
        echo Updating user PATH...
        setx PATH "!PATH!" >nul
        if %errorlevel% equ 0 (
            echo User PATH updated. You may need to restart any open command prompts.
        ) else (
            echo Failed to update user PATH with setx.
        )
    )
    goto :run
) else (
    echo No local Python installation found.
    echo Opening Python download page...
    start "" "https://www.python.org/downloads/"
    echo Please install Python and make sure to check "Add Python to PATH" during setup.
    pause
    exit /b 1
)

:run
echo.
echo Launching main_system.py...
python "%~dp0main_system.py" %*
pause
