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


echo.
echo ------------------------------------------------
echo Farmers Land Beta 0.1 Setup gestartet!
echo ------------------------------------------------
echo SETUP ASSISTENT:
echo ------------------------------------------------
echo Willkommen zu Farmers Land!
echo ------------------------------------------------
echo Info:
echo Code by SampleCraft
echo Map by Benjamin Hodzic, SampleCraft
echo ------------------------------------------------
echo Copyright Info:
echo Dieses Spiel und der gesamte Code ist urheberrechtlich geschützt!
echo Jegliche Vervielfältigung, Verbreitung oder sonstige Nutzung ist ohne ausdrückliche Genehmigung des Urhebers verboten!
echo ^© Copyright Leo Göttlinger(aka. SampleCraft) 2025-2026
echo -S-C- aka. SampleCraft
echo Code by: SampleCraft
echo Map by: Benjamin Hodzic, SampleCraft
echo COPYING THIS CODE IS FORBIDDEN!
echo ------------------------------------------------
echo Steuerung:
echo Bewegung: Pfeiltasten oder WASD
echo Feld nachpflanzen: Leertaste
echo Feld ernten: J
echo Spiel beenden: Q
echo Item aufnehmen: E
echo Item ablegen: T
echo Spiel neu starten: R
echo ------------------------------------------------
echo Viel Spaß beim spielen!
echo ------------------------------------------------
echo AGBs und Bedingungen:

echo.
echo Durch das starten des Spiels akzeptierst du die Copyright Bedingungen und die Nutzungsbedingungen und folgenden Bedingungen!:
echo Ich bestätige das ich Sicherheits Lücken oder sonstige Fehler im Spiel nicht ausnutzen werde und diese dem Entwickler melden werde!
echo Ich bestätige das ich den Code oder den GESAMTEN ORDNER davon(Tile-Map inbegriffen) nicht kopieren, verbreiten sondern nur so wie gedacht nutzen werde außer ich habe eine ausdrückliche Genehmigung des Urhebers!
echo Ich bestätige das ich das Spiel nur für den privaten Gebrauch nutze und nicht für kommerzielle Zwecke ohne eine ausdrückliche Genehmigung des Urhebers!
echo Ich bestätige das ich keine Cheats, Hacks, Mods oder sonstige Veränderungen am Spiel vornehme die das Spielerlebnis verändern oder verbessern!
echo Ich bestätige das ich keine Inhalte aus dem Spiel extrahiere/kopiere um diese anderweitig zu nutzen!
echo Ich bestätige das ich keine Inhalte aus dem Spiel für eigene Projekte nutze ohne eine ausdrückliche Genehmigung des Urhebers!
echo Ich bestätige auch, dass ich keine Inhalte aus dem Spiel hochlade, veröffentliche oder anderweitig verbreite ohne eine ausdrückliche Genehmigung des Urhebers!
echo Ich bestätige zudem das ich an dem Code/Der Tile-Map oder generell am Spiel/ an einem Part des Spiels nicht´s ohne ausdrückliche Genehmigung des Urhebers ändere, modifiziere oder sonstige Versuche unternehme um das Spiel zu verändern!
echo Ich bestätige das ich das Spiel nicht dekompiliere, reverse engineere oder sonstige Versuche unternehme um an den Quellcode zu kommen!
echo Dies kann nicht wiederrufen werden!
echo Wenn du nicht einverstanden bist, wird das Spiel nicht gestartet!
echo ------------------------------------------------
set /p confirmation="Um dies zu bestätigen, antworten sie mit 'OK' und drücken sie Enter: "
if /i not "%confirmation%"=="OK" (
    echo Bestätigung fehlgeschlagen. Setup wird beendet.
    deactivate
    pause
    exit /b 1
)
echo ------------------------------------------------
echo Danke das du die Bedingungen akzeptiert hast!
echo Das Spiel wird nun normal gestartet!
echo Warte einen Augenblick...
echo Game-Daten werden geladen...
echo Sprites werden geladen...
echo Level wird geladen...
echo Spieler wird erstellt...
echo Map wird geladen...
echo ------------------------------------------------
echo Viel Spaß beim spielen!
echo Liebe Grüße, SampleCraft ^& Benjamin Hodzic
echo Game wird nun geladen...
echo Fenster wird erstellt...
echo Game erfolgreich gestartet!
echo Viel Glück! Möge deine Farm die größte werden!
echo Developer Note: Um das Game abzuwürgen(NICHT EMPFOHLEN: NUR wenn es sich aufgehängt hat -^> ANSONSTEN: Q (im Game)) drücke Control + C im Terminal!
echo ------------------------------------------------

REM Run the game
python Game.py

