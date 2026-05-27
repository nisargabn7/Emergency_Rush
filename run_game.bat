@echo off
cd /d %~dp0
echo ==========================================
echo   Emergency Rush: Game Setup
echo ==========================================
echo.

echo [1/3] Checking for Python...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in your system PATH.
    echo Please install Python 3.x and check 'Add to PATH' during installation.
    pause
    exit /b
)

echo [2/3] Installing/Updating Game Library (Pygame)...
echo This may take a minute...
echo.

:: Try standard pygame
python -m pip install pygame --user
if %errorlevel% neq 0 (
    echo Standard pygame failed. Trying pygame-ce (Community Edition)...
    python -m pip install pygame-ce --user
)

if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Failed to install Pygame. 
    echo Please try running 'python -m pip install pygame' manually in a terminal with Admin rights.
    pause
    exit /b
)

echo.
echo [3/3] Launching Emergency Rush Game...
echo.
python main.py

if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Game crashed or failed to start.
    echo Check if all files (main.py, settings.py, etc.) are in this folder.
)

pause
