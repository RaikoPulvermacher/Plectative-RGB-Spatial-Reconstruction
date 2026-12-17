# Plectative RGB Spatial Reconstruction
## Plektative Informationsfusion – Raumrekonstruktion aus lokalen Beobachtungen

**Forschungskonzept:** Destiny Rai-Ko Pulvermacher · [ORCID 0009-0003-9431-1001](https://orcid.org/0009-0003-9431-1001)  
**Entstehung:** 17. Dezember 2026  
**Status:** Experimenteller, reproduzierbarer Python-Prototyp (v0.1.0); keine bestätigte alternative Raumtheorie.  
**Lizenz:** [Pulvermacher Open Research License (PORL) v1.0](LICENSE), ursprüngliche Urheberangabe Raiko Pulvermacher.

![Konzeptionelle plektative RGB-Raumdarstellung](visualizations/Plektative_RGB_Raumdarstellung.png)

Das Projekt verbindet eine dreigliedrige plektative Rechenstruktur mit RGB-codierten lokalen Beobachtern, Schnittmengen, einem Doppelmarker-Verfahren und der Prüfung von Informationswidersprüchen. Die zentrale Frage ist, ob räumliches Wissen aus lokalen Informationsbeziehungen entstehen kann, ohne dass der Auswertung eine globale metrische Geometrie vorgegeben wird.

This project explores a three-channel algebra for observer provenance, local observation overlap, event markers and disagreement detection. The current prototype fuses symbolic observations and adjacency relations, not metric 3D geometry. The 3D test world is used only for synthetic data generation and visualization.

## Dokumentation / Documentation

- [Entstehungsgeschichte und Forschungsprotokoll (DE)](research/Entstehungsgeschichte_2026-12-17.md) — chronological development from the initial screenshot to simulation and literature review.
- [Forschungsansatz (DE)](research/Forschungsansatz_DE.md)
- [Research approach (EN)](research/Research_Approach_EN.md)
- [Mathematische Grundlagen](research/Mathematische_Grundlagen.md)
- [Wissenschaftliche Referenzen und Abgrenzung](research/Wissenschaftliche_Referenzen.md)
- [Versuchsanleitung](simulation/Versuchsanleitung_DE.txt)
- [Ergebnisse und Rohdaten](results/README.md)

## Ausführen / Run

Python 3.10+:

```bash
python -m pip install -r requirements.txt
python simulation/Plektativ_RGB_Mond.py --output run/dreibein
python simulation/Plektativ_RGB_Mond.py --points 2400 --frames 2 --arrangement 120grad --output run/120grad
python simulation/Plektativ_RGB_Mond.py --show
```

Drei Arten von Daten werden getrennt: die physikalisch motivierte Testwelt, lokale Beobachterdaten und die koordinatenfreie Auswertung. Der Fusionskern erhält keine globalen XYZ-Koordinaten. Die Annahmen des Generators werden offen dokumentiert.

## Erste Resultate / Initial results

| Anordnung | Abdeckung von 2.400 Merkmalen | Mehrfach beobachtet | Von allen drei beobachtet | Nachbarschaften |
|---|---:|---:|---:|---:|
| Dreibein (M000) | 2.050 / 85,417 % | 1.110 / 46,25 % | 255 | 6.202 |
| 120° (M000) | 2.394 / 99,75 % | 1.024 / 42,667 % | 0 | 7.310 |

![Simulation Dreibein](visualizations/Simulation_Dreibein.png)

Die Vergleiche gelten nur für die gewählten simulierten Anordnungen. Sie sind keine astronomische Messung. Die vollständigen Datensätze bleiben nachvollziehbar und getrennt gespeichert. Automatische Tests prüfen die Algebra, die Unabhängigkeit von der Datenpaket-Reihenfolge, die Behandlung identischer Duplikate und die Erkennung fehlender Markerquittungen.

Der Prototyp wurde im gemeinsamen Forschungsdialog mit ChatGPT entwickelt, implementiert und ausgeführt. Die Forschungsidee, physikalische Ausgangsarbeit und die Beobachter-/Marker-Konzeption stammen von Destiny Rai-Ko Pulvermacher. KI-Unterstützung bei Formalisierung, Implementierung, Visualisierung und Literaturrecherche wird ausdrücklich dokumentiert. Die Literaturprüfung ist keine abschließende Prioritäts- oder Neuheitsprüfung.

## Lizenz / License

Alle projektspezifischen Inhalte stehen unter PORL v1.0. Fremde Literatur und verlinkte Quellen unterliegen ihren eigenen Rechten; der ursprüngliche fremde Social-Media-Screenshot wird hier nicht erneut veröffentlicht. Externe Python-Abhängigkeiten behalten ihre jeweiligen Lizenzen.

Quelle des Marker-Verfahrens: *Lokale Struktur von Raum, Gravitation, Zeit und Materie*, erweiterte Gesamtausgabe 16.12.2026, insbesondere S. 12–14, 23, 31–32 und 41–48. [Forschungsrepository](https://github.com/RaikoPulvermacher/Lokale-Struktur-Raum-Gravitation-Zeit-Materie). Die Ausgangsarbeit wird referenziert, nicht in diesem Projekt dupliziert.
