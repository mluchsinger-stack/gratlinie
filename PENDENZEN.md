# Pendenzen Gratlinie 3D

Stand 02.12.2026. Neue Punkte oben in «Offen» eintragen, Erledigtes mit Datum nach unten verschieben.

## Offen

### Mobile Optimierung (iPhone und iPad) – als Nächstes
Eine Datei für alle Geräte. Test 28.–29.11. auf dem iPhone: Punkte verschieben klappt nicht immer, Höhenlinien fehlen.
- Ziehen mit dem Finger: auf dem iPhone/iPad selbst testen (umgesetzt 02.12., noch nicht live)
- Höhenlinien auf dem iPhone: Ersatzweg ohne Hintergrundberechnung (Worker), falls Safari nicht mitmacht
- Speicher: auf Handys weniger Geländekacheln zwischenspeichern, damit Safari die Seite nicht neu lädt
- App-Gefühl: Web-App-Manifest und Symbol für den Home-Bildschirm (Start ohne Browserleiste)
- Bedienung: Knöpfe in Fingergrösse, Notch und Home-Leiste beachten, iPad im Hochformat prüfen

### Schlankere Kartenansicht – zu prüfen
Seit 02.12. live auf GitHub (Modus Winter/Wandern/Bike, Kacheln, Klapp-Abschnitte, Zahnrad, Ebenen-Knopf auf dem Handy). Die frühere Ansicht liegt nicht im Repository.

### Im Browser testen – zu prüfen
- Lädt das Wetter? Stimmen die Hütten-Farben (SAC rot, andere blau)?
- Gipfelnamen und Höhen korrekt?
- Aufstieg-/Abfahrtszeiten realistisch? Skidepot-Zeit plausibel?
- Zeigen alle swisstopo-Ebenen etwas an (leere Ebene = falscher Ebenenname)?
- Beschriftung der Höhenlinien (Zahlen) sichtbar?
- Offene Frage: Skitour-Aufstieg rein mit 350 Hm/h rechnen, ohne Distanzanteil? (heute mit Distanzanteil)

### Liftstatus pro Skigebiet – abklären
Nur geöffnete Anlagen als Zahl pro Gebiet, z. B. «5/10 Anlagen offen», als Symbol auf der Karte. Dazu Schneehöhe Berg/Tal der Skigebiete.
Keine offene Datenquelle gefunden (Stand 27.11.). Nächster Schritt: swisstopo (support-cd@swisstopo.ch) nach der Quelle des Betriebsstatus in der swisstopo-App fragen, bei Schweiz Tourismus nachfragen oder kostenpflichtigen Anbieter prüfen.

### Webcams als Symbole mit Livebild – zurückgestellt
Über die Windy-Webcam-Schnittstelle, braucht einen Gratis-Schlüssel von api.windy.com.

## Erledigt
- 02.12. Punkte mit dem Finger ziehen: grössere Punkte und Fangzone im Bearbeiten-Modus, Karte bewegt sich beim Ziehen nicht mehr mit, Punkt springt nicht unter den Finger
- 02.12. App auf GitHub Pages veröffentlicht, GitHub Action für Schneehöhen läuft
- 02.12. SLF-Schneehöhen: 218 Stationen werden angezeigt (Daten über die GitHub Action)
- 30.11. Schlankere Kartenansicht gebaut
- 27.11. Touren bearbeiten (Punkte ziehen, einfügen, löschen, Rückgängig; Aktualisieren / Als neue Tour speichern)
- 27.11. Schlüsselstellen (Skidepot, Schlüsselstelle, Gefahr, Rast, Notiz), auch im GPX
- 27.11. Route in Aufstieg und Abfahrt teilen (Start / Gipfel / Ziel)
- 27.11. Gipfelnamen auf allen Grundkarten (ab Zoom 9, Höhe ab Zoom 12)
- 27.11. Geländemodell Mapterhorn statt AWS
- 27.11. Expositions-Ebene
- 27.11. Wetter unterwegs mit Startzeit
- 27.11. Hütten & Unterkünfte als Ebene mit SAC-Link
- 27.11. ÖV-Haltestellen mit Abfahrten
- 27.11. SLF-Lawinenbulletin als Ebene (im Browser getestet)
- 27.11. Bergbahnen auch auf dem Luftbild, Höhenlinien auf dem Luftbild
- 27.11. Karte beim Öffnen nach Norden, Seitenleiste bei Ortssuche ausblenden
