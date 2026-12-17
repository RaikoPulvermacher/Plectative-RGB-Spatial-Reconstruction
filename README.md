# Plectative RGB Spatial Reconstruction
## Plektative Informationsfusion – Raumrekonstruktion aus lokalen Beobachtungen

**Forschungskonzept:** Destiny Rai-Ko Pulvermacher · [ORCID 0009-0003-9431-1001](https://orcid.org/0009-0003-9431-1001)  
**Entstehung:** 17. Dezember 2026  
**Status:** Experimenteller, reproduzierbarer Python-Prototyp (v0.1.0); keine bestätigte alternative Raumtheorie.  
**Lizenz:** [Pulvermacher Open Research License (PORL) v1.0](LICENSE), ursprüngliche Urheberangabe Raiko Pulvermacher.

![Konzeptionelle plektative RGB-Raumdarstellung](visualizations/Plektative_RGB_Raumdarstellung.png)

Das Projekt verbindet eine dreigliedrige plektative Rechenstruktur mit RGB-codierten lokalen Beobachtern, Schnittmengen, einem Doppelmarker-Verfahren und der Prüfung von Informationswidersprüchen. Die zentrale Frage ist, ob räumliches Wissen aus lokalen Informationsbeziehungen entstehen kann, ohne dass der Auswertung eine globale metrische Geometrie vorgegeben wird.

This project explores a three-channel algebra for observer provenance, local observation overlap, event markers and disagreement detection. The current prototype fuses symbolic observations and adjacency relations, not metric 3D geometry. The 3D test world is used only for synthetic data generation and visualization.

## Working Papers / Preprints

| Sprache / Language | Manuskript / Manuscript |
|---|---|
| Deutsch | [Plektative RGB-Informationsfusion – Working Paper v0.1.0 (PDF, 12 Seiten)](papers/Plektative_RGB_Informationsfusion_Working_Paper_DE.pdf) |
| English | [Plectative RGB Information Fusion – Working Paper v0.1.0 (PDF, 12 pages)](papers/Plectative_RGB_Information_Fusion_Working_Paper_EN.pdf) |

Beide Fassungen enthalten Abstract, Vorwort, Entstehungsgeschichte, mathematische Grundlagen, Versuchsaufbau, Ergebnisse, Diskussion, Reproduzierbarkeit und 20 Quellen. Nicht begutachtet; eigene DOI noch nicht vergeben. / Both versions include the abstract, preface, development history, mathematical foundations, experimental design, results, discussion, reproducibility and 20 references. Not peer-reviewed; no DOI for this manuscript yet.

## Forschungsgrundlage / Research lineage

- **Übergeordnetes Forschungsprogramm / Overarching research programme:** [Tensor der Realitäten (TdR)](https://doi.org/10.5281/zenodo.18727529), Working Paper v1.04, DOI: 10.5281/zenodo.18727529 ([GitHub](https://github.com/RaikoPulvermacher/Tensor-Realit-ten)).
- **Lokale physikalische Ausgangsarbeit / Local physical foundation:** [Lokale Struktur von Raum, Gravitation, Zeit und Materie](https://github.com/RaikoPulvermacher/Lokale-Struktur-Raum-Gravitation-Zeit-Materie), erweiterte Gesamtausgabe / extended compilation, 16.12.2026. Nur GitHub; noch keine eigene DOI / GitHub only; no separate DOI.
- **Verwandtes Forschungswerkzeug / Related research tool:** [Tensor-Sim v1.17.1](https://doi.org/10.5281/zenodo.18301082), DOI: 10.5281/zenodo.18301082. Eigenständige Implementierung hier; kein Tensor-Sim-Code übernommen / Independent implementation; no Tensor-Sim code reused.
- **Lizenz / Licence:** [PORL v1.0](https://doi.org/10.5281/zenodo.18757232), DOI: 10.5281/zenodo.18757232.

Das vorliegende Projekt ist eine methodische Weiterentwicklung des TdR-Forschungsprogramms. / This project is a methodological development within the TdR research programme.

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
