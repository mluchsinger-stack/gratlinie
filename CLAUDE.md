# Gratlinie 3D – Projektnotiz für Claude

Marcos eigene 3D-Tourenkarte als Ersatz für FATMAP: Skitouren, Wandern, Bike in der Schweiz.
Live: https://mluchsinger-stack.github.io/gratlinie/ (GitHub Pages, Branch `main`, Ordner `/`).

## Zusammenarbeit mit Marco
- Marco ist Bauprojektleiter, kein Programmierer. Antworten auf Deutsch (Schweizer Schreibweise: «ss», kein «ß»), kurz und ohne Fachjargon. Erklären, was sich für ihn in der App ändert, nicht wie der Code aussieht.
- Vor `git push` kurz zusammenfassen, was sich ändert, und Marcos OK abwarten. Commit-Meldungen auf Deutsch.
- Vor dem Push lokal testen (siehe unten) und prüfen, dass es in der Browser-Konsole keine Fehler gibt.
- Grössere Umbauten zuerst als Kopie anbieten (z. B. `index_neu.html`), damit Marco vergleichen und zurück kann.
- `PENDENZEN.md` nachführen: neue Wünsche eintragen, Erledigtes mit Datum abhaken.

## Aufbau
- `index.html` – die ganze App in einer Datei (HTML, CSS, JS). Läuft auf Computer, iPad und iPhone.
- `data/slf-snow.json` – SLF-Schneehöhen, wird automatisch geschrieben. Nie von Hand ändern.
- `.github/workflows/slf-snow.yml` + `scripts/fetch_slf_snow.py` – GitHub Action, alle 30 Min. (`7,37 * * * *`), committet nur bei Änderungen als «gratlinie-bot». Darum vor eigenen Änderungen immer zuerst `git pull`.
- `README.md`, `.nojekyll`.

Lokal testen: im Projektordner `python3 -m http.server 8000` und http://localhost:8000 öffnen.
(Direkt als Datei geöffnet funktionieren die Schneehöhen nicht, weil `data/slf-snow.json` per fetch geladen wird.)

## Technik
- MapLibre GL JS 4.7.1 und maplibre-contour 0.1.0 über unpkg. Keine Build-Schritte, kein npm.
- Eigene Protokolle mit `maplibregl.addProtocol`: `demc` (bereinigte Geländekacheln, 512 px), `slope` (Hangneigung), `aspect` (Exposition) – aus dem Geländemodell im Browser berechnet.
- Geländemodell: Mapterhorn `https://tiles.mapterhorn.com/{z}/{x}/{y}.webp` (Terrarium, 512 px, in der Schweiz aus swisstopo-Daten). Nach 3 Fehlern Rückfall auf AWS-Terrarium (256 px) mit Filter gegen Spitzen («Türme»).
- Höhenlinien: maplibre-contour im Worker, Beschriftung als eigene Quelle `ctrl` (fehlende Schrift darf die Linien nicht verhindern).
- Initialisierung in `initMap()`, am Skriptende aufgerufen (wartet auf `style.load`/`load`).
- Einstellungen und Touren im `localStorage` mit Präfix `gl.`: act, base, ctr, exag, hs, is3d, mode, ovl, peaks, route, slf, snowhs, tours, view, wxstart.

## Datenquellen
- swisstopo WMTS `https://wmts.geo.admin.ch/1.0.0/{layer}/default/current/3857/{z}/{x}/{y}.{ext}`: Landeskarte farbig/Winter, SWISSIMAGE; Ebenen Hangneigung >30°, Skitouren, Schneeschuh, Wildruhezonen, Wanderwege, Mountainbike-/Veloland, Bahnen, ÖV-Haltestellen.
- swisstopo Vektorkacheln (`ch.swisstopo.base.vt`, Layer `mountain_peak`) für Gipfelnamen.
- api3.geo.admin.ch: Suche (SearchServer), Höhe/Profil (LV95), Hütten über MapServer/identify (SAC-Hütten rot mit Link `url_sac_de`, andere blau mit Websuche).
- SLF-Lawinenbulletin direkt: `https://aws.slf.ch/api/bulletin/caaml/v5/de/geojson` (CORS ok).
- SLF-Messdaten `https://measurement-api.slf.ch/public/api/...` sind im Browser per CORS gesperrt → nur über die GitHub Action. Lizenz CC BY 4.0, Quelle SLF nennen.
- Wetter: Open-Meteo mit `models=meteoswiss_icon_seamless`, 3 Tage, `timezone=Europe/Zurich`.
- ÖV-Abfahrten: transport.opendata.ch stationboard.

## Fachliche Regeln (von Marco festgelegt)
- Route: erster Punkt = **Start**, höchster Punkt = **Gipfel**, letzter Punkt = **Ziel**. «Punkt definieren» hat die Knöpfe Start, Gipfel, Ziel, Entfernen.
- Zeiten (Stunden, km und Hm):
  - Wandern: max(hor, ver) + min/2, hor = km/4, ver = up/300 + down/500
  - Skitour Aufstieg: wie Wandern, aber ver = up/350 + down/2500
  - Skitour Abfahrt: km/20 + down/1200 + up/350
  - Bike: km/18 + up/700, Abfahrt km/25 + up/700
  - Skidepot: ab Depot bis Gipfel und zurück zum Depot (Abstieg kommt näher als 120 m am Depot vorbei) gilt die Wanderzeit.
- Schlüsselstellen: Skidepot, Schlüsselstelle, Gefahr, Rast, Notiz – auf Karte, im Profil und als GPX-Wegpunkte.
- Karte beim Öffnen nach Norden. Bei der Ortssuche die Seitenleiste ausblenden.
- Register «Karte»: Modus Winter/Wandern/Bike, Ebenen als Kacheln, Zahnrad für Gipfelnamen, Höhenlinien, Relief, Überhöhung. Auf dem Handy öffnet der Ebenen-Knopf auf der Karte diese Auswahl; das Pult zeigt nur Route und Touren.
