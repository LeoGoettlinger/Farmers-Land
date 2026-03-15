@echo off
REM ============================================
REM Farmers Land - Installer for Windows
REM ============================================
REM © Copyright Leo Göttlinger(aka. SampleCraft) 2025-2026
REM Code by: SampleCraft
REM ============================================

echo ============================================
echo Farmers Land - Installer for Windows
echo ============================================
echo.

REM Get script directory
set SCRIPT_DIR=%~dp0
cd /d "%SCRIPT_DIR%"

echo [INFO] Farmers Land - Setup wird gestartet...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [FEHLER] Python 3 ist nicht installiert!
    echo.
    echo Bitte installiere Python 3.12.2 von:
    echo https://www.python.org/downloads/
    echo.
    echo WICHTIG: Bei der Installation "Add Python to PATH" auswaehlen!
    echo.
    pause
    exit /b 1
)

REM Check Python version
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo [INFO] Python Version gefunden: %PYTHON_VERSION%

REM Check if pip is available
python -m pip --version >nul 2>&1
if errorlevel 1 (
    echo [FEHLER] pip ist nicht verfuegbar!
    echo Bitte installiere pip:
    echo   python -m ensurepip --upgrade
    echo   python -m pip install --upgrade pip
    echo.
    pause
    exit /b 1
)

echo.
echo [INFO] Erstelle virtuelle Umgebung...

REM Create virtual environment
python -m venv venv

REM Activate virtual environment
call venv\Scripts\activate.bat

echo [INFO] Installiere Abhängigkeiten aus requirements.txt...

REM Upgrade pip first
python -m pip install --upgrade pip

REM Install dependencies from requirements.txt
python -m pip install -r requirements.txt


echo.
echo [INFO] Abhängigkeiten erfolgreich installiert!
echo.

REM Check if Game.py exists
if not exist "Game.py" (
    echo [FEHLER] Game.py nicht gefunden!
    echo Bitte stelle sicher, dass alle Dateien vorhanden sind.
    deactivate
    pause
    exit /b 1
)

REM Check if Map1.tmx exists (required for game)
if not exist "Map1.tmx" (
    echo [WARNUNG] Map1.tmx nicht gefunden!
    echo Das Spiel startet mit leerer Szene. Bitte fuege Map1.tmx hinzu.
    echo.
)


echo [INFO] Starte Farmers Land...
echo.
echo ============================================
echo Viel Spass beim Spielen!
echo Code by: SampleCraft
echo Map by: Benjamin Hodzic, SampleCraft
echo ============================================
echo.

REM Run the game
python Game.py

