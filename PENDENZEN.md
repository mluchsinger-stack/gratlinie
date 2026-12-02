# Pendenzen Gratlinie 3D

Stand 02.12.2026. Neue Punkte oben in «Offen» eintragen, Erledigtes mit Datum nach unten verschieben.

## Offen

### Nadeln im 3D-Gelände bei Safari mit Tracking-Schutz – auf dem iPhone des Freundes testen
Umgesetzt 02.12.: Safari (iOS 26, «Erweiterter Schutz vor Tracking und Fingerprinting») verfälschte beim Auslesen der Höhenkacheln einzelne Pixel → Nadeln von Hunderten Metern. Die App erkennt das jetzt und liest die Höhen auf einem unverfälschten Weg. Testen: Freund öffnet die Seite neu, ohne «Schutz reduzieren» – Gelände muss glatt sein.

### Mobile Optimierung (iPhone und iPad) – als Nächstes
Eine Datei für alle Geräte.
- Speicher: auf Handys weniger Geländekacheln zwischenspeichern, damit Safari die Seite nicht neu lädt
- App-Gefühl: umgesetzt 02.12. (Symbol «Abendsonne mit Snowboardspur», Web-App-Manifest, Start ohne Browserleiste) – auf dem iPhone testen: Seite in Safari → Teilen → «Zum Home-Bildschirm»
- Bedienung: Knöpfe in Fingergrösse, Notch und Home-Leiste beachten, iPad im Hochformat prüfen

### Touren auf allen Geräten und Profile für Freunde – Stufe 2, später
Heute sind Touren nur im Browser des jeweiligen Geräts gespeichert (iPhone, iPad und Computer getrennt; Safari kann sie nach längerer Nichtnutzung löschen → wichtige Touren als GPX sichern).
- Online-Speicher mit Anmeldung (z. B. Supabase, Server in der EU), Anmeldung per Mail-Link ohne Passwort
- Jeder Freund mit eigenem Profil, eigene Touren automatisch auf allen Geräten
- Marco eröffnet dazu ein Konto beim Anbieter; Datenschutz der Freunde beachten
- Zuerst als Kopie (`index_neu.html`) bauen

### Tour als Link teilen – Stufe 1, auf dem iPhone testen
Umgesetzt 02.12.: Knopf «Teilen» im Register Route. Auf iPhone/iPad öffnet sich das Teilen-Menü (WhatsApp, Mail …), am Computer wird der Link kopiert. Wer den Link öffnet, sieht die Tour und kann sie mit «Bei mir speichern» ablegen.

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
- 02.12. Standardkarte ist neu das Luftbild (auch auf bisherigen Geräten einmal umgestellt, danach gilt die eigene Wahl)
- 02.12. Tour öffnen, Ortssuche und GPS: Ziel in der Mitte des freien Kartenteils (Suchleiste und Pult berücksichtigt), Flug mit Heraus-/Hineinzoomen bleibt
- 02.12. Höhenlinien werden auf iPhone und iPad angezeigt (von Marco geprüft)
- 02.12. Punkte mit dem Finger ziehen: grössere Punkte und Fangzone im Bearbeiten-Modus, Karte bewegt sich beim Ziehen nicht mehr mit, Punkt springt nicht unter den Finger (von Marco auf dem iPhone geprüft)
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
