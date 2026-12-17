# Versuchsdaten / Experimental data
**Destiny Rai-Ko Pulvermacher** · [PORL v1.0](../LICENSE) · 17.12.2026

Originalausgaben der am 17.12.2026 ausgeführten Python-Simulation, getrennt nach Versuchsaufbau. Kein realer Satelliten- oder Mondmessdatensatz.

- `dreibein/`: 2.400 Merkmale, 8 Markerzustände, drei unabhängige Beobachtungsrichtungen.
- `120grad/`: 2.400 Merkmale, 2 Markerzustände, drei Richtungen um 120° in einer Ebene.
- `Ergebnisse.json`: aggregierte Statistiken und Ankunftsreihenfolge.
- `Doppelmarker.json`: lokale Markerzeiten und Quittungsmeldungen.
- `Lokale_Rohdaten.jsonl.gz`: unverändert komprimierte simulierte lokale Aufzeichnungen.
- `Fusion.jsonl.gz`: unverändert komprimierte zusammengeführte Werte und Herkunft.
- `Nachbarschaften.jsonl.gz`: unverändert komprimierte Nachbarschaftsgraphen.

Jede JSONL-Zeile ist ein eigenständiges JSON-Objekt. Alle Dateien können einzeln dekomprimiert und verarbeitet werden. Beispiel in Python:

```python
import gzip, json
with gzip.open("results/dreibein/Fusion.jsonl.gz", "rt", encoding="utf-8") as f:
    record = json.loads(next(f))
    print(record)
```

Für M000 im Dreibein-Aufbau wurden von 2.400 Merkmalen 2.050 beobachtet und 350 nicht beobachtet. 940 waren nur einmal beobachtet. Die 2.050 erfassten Werte verteilen sich in 1.971 korrekte, 50 offene Konflikte und 29 falsche Werte (gegen die simulierte Wahrheit). 27 Abweichungen wurden per Mehrheit erkannt. Die Simulation setzt eine Verfälschungswahrscheinlichkeit von 8 % bei G voraus, die übrigen Beobachter geben korrekte Werte an. Das ist keine empirisch gemessene Zuverlässigkeit.

Die Visualisierungen befinden sich separat in [visualizations/](../visualizations/). Die Konfiguration und Grenzen sind in [simulation/Versuchsanleitung_DE.txt](../simulation/Versuchsanleitung_DE.txt) beschrieben.
