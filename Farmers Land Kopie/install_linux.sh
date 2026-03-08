#!/bin/bash

# ============================================
# Farmers Land - Installer for Linux
# ============================================
# © Copyright Leo Göttlinger(aka. SampleCraft) 2025-2026
# Code by: SampleCraft
# ============================================

echo "============================================"
echo "Farmers Land - Installer for Linux"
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
    echo "Bitte installiere Python 3.12.2:"
    echo ""
    echo "Debian/Ubuntu:"
    echo "  sudo apt update"
    echo "  sudo apt install python3.12 python3.12-venv python3-pip"
    echo ""
    echo "Fedora:"
    echo "  sudo dnf install python3.12"
    echo ""
    echo "Arch Linux:"
    echo "  sudo pacman -S python"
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

echo -e "${GREEN}Installiere Abhängigkeiten...${NC}"
echo "  - arcade==3.3.2"
echo "  - pyglet==2.0.17"

# Upgrade pip first
python3 -m pip install --upgrade pip

# Install dependencies
python3 -m pip install arcade==3.3.2 pyglet==2.0.17 PyYAML==6.0.1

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

echo -e "${GREEN}Starte Farmers Land...${NC}"
echo ""
echo "============================================"
echo "Viel Spaß beim Spielen!"
echo "Code by: SampleCraft"
echo "Map by: Benjamin Hodzic, SampleCraft"
echo "============================================"
echo ""

# Run the game
python3 Game.py

