# Gratlinie 3D

Eigene 3D-Tourenkarte im Stil von FATMAP: swisstopo-Karten, 3D-Gelände (Mapterhorn), Hangneigung,
Exposition, SLF-Lawinenbulletin und Schneehöhen, Routenplanung mit Aufstieg/Abfahrt, Wetter, GPX.

## Aufbau
- `index.html` – die ganze App (eine Datei)
- `.github/workflows/slf-snow.yml` – holt alle 30 Minuten die SLF-Schneehöhen
- `scripts/fetch_slf_snow.py` – Skript dazu, schreibt `data/slf-snow.json`

## Einrichten
1. Repository öffentlich, GitHub Pages: Branch `main`, Ordner `/ (root)`.
2. Actions → «SLF-Schneehöhen abholen» → Run workflow (einmal von Hand).

Daten: swisstopo, WSL-Institut für Schnee- und Lawinenforschung SLF (CC BY 4.0), Mapterhorn,
MeteoSchweiz über Open-Meteo, transport.opendata.ch.
