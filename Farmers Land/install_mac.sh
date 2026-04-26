#!/bin/bash

# ============================================
# Farmers Land - Installer for macOS
# ============================================
# © Copyright Leo Göttlinger(aka. SampleCraft) 2025-2026
# Code by: SampleCraft
# ============================================

echo "============================================"
echo "Farmers Land - Installer for macOS"
echo "============================================"
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Get script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

echo -e "${GREEN}Farmers Land - Setup wird gestartet...${NC}"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Python 3 ist nicht installiert!${NC}"
    echo ""
    echo "Bitte installiere Python 3.12.2 von:"
    echo "https://www.python.org/downloads/"
    echo ""
    echo "Oder nutze Homebrew:"
    echo "  brew install python@3.12"
    echo ""
    read -p "Drücke Enter um zu beenden..."
    exit 1
fi

# Check Python version
PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo -e "${GREEN}Python Version gefunden: $PYTHON_VERSION${NC}"

# Check if pip is available
if ! python3 -m pip &> /dev/null; then
    echo -e "${RED}pip ist nicht verfügbar!${NC}"
    echo "Bitte installiere pip:"
    echo "  python3 -m ensurepip --upgrade"
    echo "  python3 -m pip install --upgrade pip"
    echo ""
    read -p "Drücke Enter um zu beenden..."
    exit 1
fi

echo ""
echo -e "${GREEN}Erstelle virtuelle Umgebung...${NC}"

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

echo -e "${GREEN}Installiere Abhängigkeiten aus requirements.txt...${NC}"

# Upgrade pip first
python3 -m pip install --upgrade pip

# Install dependencies from requirements.txt
python3 -m pip install -r requirements.txt


echo ""
echo -e "${GREEN}Abhängigkeiten erfolgreich installiert!${NC}"
echo ""

# Check if Game.py exists
if [ ! -f "Game.py" ]; then
    echo -e "${RED}Game.py nicht gefunden!${NC}"
    echo "Bitte stelle sicher, dass alle Dateien vorhanden sind."
    deactivate
    read -p "Drücke Enter um zu beenden..."
    exit 1
fi

# Check if Map1.tmx exists (required for game)
if [ ! -f "Map1.tmx" ]; then
    echo -e "${YELLOW}[WARNUNG] Map1.tmx nicht gefunden!${NC}"
    echo "Das Spiel startet mit leerer Szene. Bitte füge Map1.tmx hinzu."
    echo ""
fi


echo ""
echo "------------------------------------------------"
echo "Farmers Land Beta 0.1 Setup gestartet!"
echo "------------------------------------------------"
echo "SETUP ASSISTENT:"
echo "------------------------------------------------"
echo "Willkommen zu Farmers Land!"
echo "------------------------------------------------"
echo "Info:"
echo "Code by SampleCraft"
echo "Map by Benjamin Hodzic, SampleCraft"
echo "------------------------------------------------"
echo "Copyright Info:"
echo "Dieses Spiel und der gesamte Code ist urheberrechtlich geschützt!"
echo "Jegliche Vervielfältigung, Verbreitung oder sonstige Nutzung ist ohne ausdrückliche Genehmigung des Urhebers verboten!"
echo "© Copyright Leo Göttlinger(aka. SampleCraft) 2025-2026"
echo "-S-C- aka. SampleCraft"
echo "Code by: SampleCraft"
echo "Map by: Benjamin Hodzic, SampleCraft"
echo "COPYING THIS CODE IS FORBIDDEN!"
echo "------------------------------------------------"
echo "Steuerung:"
echo "Bewegung: Pfeiltasten oder WASD"
echo "Feld nachpflanzen: Leertaste"
echo "Feld ernten: J"
echo "Spiel beenden: Q"
echo "Item aufnehmen: E"
echo "Item ablegen: T"
echo "Spiel neu starten: R"
echo "------------------------------------------------"
echo "Viel Spaß beim spielen!"
echo "------------------------------------------------"
echo "AGBs und Bedingungen:"

echo ""
echo "Durch das starten des Spiels akzeptierst du die Copyright Bedingungen und die Nutzungsbedingungen und folgenden Bedingungen!:"
echo "Ich bestätige das ich Sicherheits Lücken oder sonstige Fehler im Spiel nicht ausnutzen werde und diese dem Entwickler melden werde!"
echo "Ich bestätige das ich den Code oder den GESAMTEN ORDNER davon(Tile-Map inbegriffen) nicht kopieren, verbreiten sondern nur so wie gedacht nutzen werde außer ich habe eine ausdrückliche Genehmigung des Urhebers!"
echo "Ich bestätige das ich das Spiel nur für den privaten Gebrauch nutze und nicht für kommerzielle Zwecke ohne eine ausdrückliche Genehmigung des Urhebers!"
echo "Ich bestätige das ich keine Cheats, Hacks, Mods oder sonstige Veränderungen am Spiel vornehme die das Spielerlebnis verändern oder verbessern!"
echo "Ich bestätige das ich keine Inhalte aus dem Spiel extrahiere/kopiere um diese anderweitig zu nutzen!"
echo "Ich bestätige das ich keine Inhalte aus dem Spiel für eigene Projekte nutze ohne eine ausdrückliche Genehmigung des Urhebers!"
echo "Ich bestätige auch, dass ich keine Inhalte aus dem Spiel hochlade, veröffentliche oder anderweitig verbreite ohne eine ausdrückliche Genehmigung des Urhebers!"
echo "Ich bestätige zudem das ich an dem Code/Der Tile-Map oder generell am Spiel/ an einem Part des Spiels nicht´s ohne ausdrückliche Genehmigung des Urhebers ändere, modifiziere oder sonstige Versuche unternehme um das Spiel zu verändern!"
echo "Ich bestätige das ich das Spiel nicht dekompiliere, reverse engineere oder sonstige Versuche unternehme um an den Quellcode zu kommen!"
echo "Dies kann nicht wiederrufen werden!"
echo "Wenn du nicht einverstanden bist, wird das Spiel nicht gestartet!"
echo "------------------------------------------------"
echo -n "Um dies zu bestätigen, antworten sie mit 'OK' und drücken sie Enter: "
read confirmation
if [[ ! "$confirmation" =~ ^[Oo][Kk]$ ]]; then
    echo "Bestätigung fehlgeschlagen. Setup wird beendet."
    deactivate
    exit 1
fi
echo "------------------------------------------------"
echo "Danke das du die Bedingungen akzeptiert hast!"
echo "Das Spiel wird nun normal gestartet!"
echo "Warte einen Augenblick..."
echo "Game-Daten werden geladen..."
echo "Sprites werden geladen..."
echo "Level wird geladen..."
echo "Spieler wird erstellt..."
echo "Map wird geladen..."
echo "------------------------------------------------"
echo "Viel Spaß beim spielen!"
echo "Liebe Grüße, SampleCraft & Benjamin Hodzic"
echo "Game wird nun geladen..."
echo "Fenster wird erstellt..."
echo "Game erfolgreich gestartet!"
echo "Viel Glück! Möge deine Farm die größte werden!"
echo "Developer Note: Um das Game abzuwürgen(NICHT EMPFOHLEN: NUR wenn es sich aufgehängt hat -> ANSONSTEN: Q (im Game)) drücke Control + C(Mac) im Terminal!"
echo "------------------------------------------------"

# Run the game
python3 Game.py

