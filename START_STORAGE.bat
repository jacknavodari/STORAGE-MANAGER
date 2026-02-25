@echo off
title Storage Manager - AI Assistant
color 0A

echo ==========================================
echo    Storage Manager - AI Assistant
echo ==========================================
echo.

REM Check for Python
set PY_CMD=python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    py --version >nul 2>&1
    if %errorlevel% equ 0 (
        set PY_CMD=py
    ) else (
        python3 --version >nul 2>&1
        if %errorlevel% equ 0 (
            set PY_CMD=python3
        ) else (
            echo [ERROR] Python is not installed!
            echo.
            echo Please install Python from: https://www.python.org/downloads/
            echo Make sure to check "Add Python to PATH" during installation.
            echo.
            pause
            exit /b 1
        )
    )
)

echo [OK] Using command: %PY_CMD%
echo.

REM Check if Ollama is running
echo Checking Ollama status...
curl -s http://localhost:11434/api/tags >nul 2>&1
if %errorlevel% neq 0 (
    echo [WARNING] Ollama is not running!
    echo.
    echo Please start Ollama first:
    echo   - Run "ollama serve" in a terminal
    echo   - Or make sure Ollama is installed and running
    echo.
    echo The app will still start, but AI features won't work.
    echo.
    timeout /t 3 /nobreak >nul
) else (
    echo [OK] Ollama is running
)

echo.
echo Starting Storage Manager...
echo.
echo Server will open in your browser automatically.
echo Press Ctrl+C to stop the server.
echo ==========================================
echo.

REM Start the Python server
%PY_CMD% "%~dp0run_storage.py"

pause
