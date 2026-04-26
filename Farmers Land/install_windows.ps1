# ============================================
# Farmers Land - Installer for Windows (PowerShell)
# ============================================
# © Copyright Leo Göttlinger(aka. SampleCraft) 2025-2026
# Code by: SampleCraft
# ============================================

Write-Host "============================================" -ForegroundColor Cyan
Write-Host "Farmers Land - Installer for Windows" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# Get script directory
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $ScriptDir

Write-Host "[INFO] Farmers Land - Setup wird gestartet..." -ForegroundColor Green
Write-Host ""

# Check if Python is installed
try {
    $pythonVersion = python --version 2>&1
    Write-Host "[INFO] Python Version gefunden: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "[FEHLER] Python 3 ist nicht installiert!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Bitte installiere Python 3.12.2 von:" -ForegroundColor Yellow
    Write-Host "https://www.python.org/downloads/" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "WICHTIG: Bei der Installation 'Add Python to PATH' auswaehlen!" -ForegroundColor Yellow
    Write-Host ""
    Read-Host "Druecke Enter um zu beenden..."
    exit 1
}

# Check if pip is available
try {
    python -m pip --version | Out-Null
} catch {
    Write-Host "[FEHLER] pip ist nicht verfuegbar!" -ForegroundColor Red
    Write-Host "Bitte installiere pip:"
    Write-Host "  python -m ensurepip --upgrade"
    Write-Host "  python -m pip install --upgrade pip"
    Write-Host ""
    Read-Host "Druecke Enter um zu beenden..."
    exit 1
}

Write-Host ""
Write-Host "[INFO] Erstelle virtuelle Umgebung..." -ForegroundColor Green

# Create virtual environment
python -m venv venv

# Activate virtual environment
& "$ScriptDir\venv\Scripts\Activate.ps1"

Write-Host "[INFO] Installiere Abhängigkeiten..." -ForegroundColor Green
Write-Host "  - arcade==3.3.2" -ForegroundColor Cyan
Write-Host "  - pyglet==2.0.17" -ForegroundColor Cyan

# Upgrade pip first
python -m pip install --upgrade pip

# Install dependencies
python -m pip install arcade==3.3.2 pyglet==2.0.17 PyYAML==6.0.1

Write-Host ""
Write-Host "[INFO] Abhängigkeiten erfolgreich installiert!" -ForegroundColor Green
Write-Host ""

# Check if Game.py exists
if (-Not (Test-Path "Game.py")) {
    Write-Host "[FEHLER] Game.py nicht gefunden!" -ForegroundColor Red
    Write-Host "Bitte stelle sicher, dass alle Dateien vorhanden sind."
    deactivate
    Read-Host "Druecke Enter um zu beenden..."
    exit 1
}

Write-Host "[INFO] Starte Farmers Land..." -ForegroundColor Green
Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "Viel Spass beim Spielen!" -ForegroundColor Green
Write-Host "Code by: SampleCraft" -ForegroundColor Green
Write-Host "Map by: Benjamin Hodzic, SampleCraft" -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# Run the game
python Game.py

