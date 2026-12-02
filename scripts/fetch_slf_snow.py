"""Holt die Schneehöhen der SLF-Messstationen und speichert sie als data/slf-snow.json.

Läuft als GitHub Action alle 30 Minuten. Die App liest die Datei vom eigenen Server,
weil der Browser einen direkten Abruf beim SLF blockiert (CORS).
Daten: WSL-Institut für Schnee- und Lawinenforschung SLF, CC BY 4.0, www.slf.ch
"""
import json
import os
import urllib.request
from datetime import datetime, timezone

API = "https://measurement-api.slf.ch/public/api"


def get(path):
    req = urllib.request.Request(API + path, headers={"User-Agent": "Gratlinie (GitHub Action)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def main():
    imis_stations = get("/imis/stations")
    plot_stations = get("/study-plot/stations")
    daily = get("/imis/daily-snow?period_in_days=7")
    plot = get("/study-plot/measurements")

    # Letzter Halbstundenwert der Schneehöhe pro automatischer Station (letzte 24 h)
    latest = {}
    try:
        for r in get("/imis/measurements"):
            code, hs, t = r.get("station_code"), r.get("HS"), r.get("measure_date")
            if code and hs is not None and (code not in latest or str(t) > str(latest[code]["measure_date"])):
                latest[code] = {"HS": hs, "measure_date": t}
    except Exception as err:  # Halbstundenwerte sind ein Zusatz, die Datei soll trotzdem entstehen
        print("Halbstundenwerte nicht verfügbar:", err)

    # Nur die Felder behalten, die die App braucht (kleinere Datei)
    keep_st = ("code", "label", "lon", "lat", "elevation", "canton_code", "type")
    keep_m = ("station_code", "measure_date", "HS", "HN_1D")
    out = {
        "updated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "source": "WSL-Institut für Schnee- und Lawinenforschung SLF, CC BY 4.0, www.slf.ch",
        "imisStations": [{k: s.get(k) for k in keep_st} for s in imis_stations],
        "plotStations": [{k: s.get(k) for k in keep_st} for s in plot_stations],
        "daily": [{k: r.get(k) for k in keep_m} for r in daily],
        "plot": [{k: r.get(k) for k in keep_m} for r in plot],
        "latest": latest,
    }
    os.makedirs("data", exist_ok=True)
    with open("data/slf-snow.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    print(f"{len(out['imisStations'])} IMIS-Stationen, {len(out['plotStations'])} Messfelder, {len(latest)} Halbstundenwerte")


if __name__ == "__main__":
    main()
