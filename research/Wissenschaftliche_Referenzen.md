# Wissenschaftliche Referenzen und Abgrenzung
**Destiny Rai-Ko Pulvermacher** · Stand 17.12.2026 · [PORL v1.0](../LICENSE)

Diese Zusammenstellung entstand beim Vergleich des bereits entwickelten Prototyps mit verwandter Forschung. Die Suche ist nicht systematisch vollständig und begründet keinen Neuheitsnachweis. Die Recherche zu pleccativen Rechenregeln erfolgte bereits zur Implementierung.

## Forschungsgrundlagen und Lizenz
- Pulvermacher, Raiko (2026): *Tensor der Realitäten (TdR): Fundament der Natur – Eine Bottom-Up-Beschreibung der Realität*, v1.04. Working Paper. Zenodo, [Tensor der Realitäten (TdR)](https://doi.org/10.5281/zenodo.18727529) (DOI: 10.5281/zenodo.18727529). [GitHub](https://github.com/RaikoPulvermacher/Tensor-Realit-ten). Übergeordnete konzeptionelle Grundlage dieser Weiterentwicklung.
- Pulvermacher, Raiko (2026): [Tensor-Sim v1.17.1](https://doi.org/10.5281/zenodo.18301082). Forschungssoftware, Zenodo, 19.01.2026. DOI: 10.5281/zenodo.18301082. Verwandtes Forschungswerkzeug; kein übernommener Programmcode.
- Pulvermacher, Destiny Rai-Ko (2026): *Lokale Struktur von Raum, Gravitation, Zeit und Materie*. Erweiterte Gesamtausgabe 16.12.2026. Insbesondere S. 12–14 (lokale Spuren), S. 23 (Raum als abgeleitete Struktur), S. 31–32 (Doppelmarker), S. 41–48 (Entstehung, Ausbreitung, Absorption). [Lokale Struktur von Raum, Gravitation, Zeit und Materie](https://github.com/RaikoPulvermacher/Lokale-Struktur-Raum-Gravitation-Zeit-Materie). Noch nicht separat veröffentlicht; ausschließlich GitHub-Link, keine eigene DOI.
- Pulvermacher, Raiko (2026): *Pulvermacher Open Research License*, [PORL v1.0](https://doi.org/10.5281/zenodo.18757232). DOI: 10.5281/zenodo.18757232. [Originalrepository](https://github.com/RaikoPulvermacher/PORL). Diese DOI gehört zur Lizenz, nicht zur lokalen physikalischen Ausgangsarbeit.

Die DOI-Angaben stammen aus der von der Urheberin am 17.12.2026 vorgelegten Publikationsübersicht.

## Pleccative numbers / zyklische Rechenstruktur
- MathBeast, im Forschungsdialog gezeigter Social-Media-Screenshot, Dezember 2026. Quelle der sichtbaren Rechenregel ▼ · ▼ = ω. Die Originalgrafik wird nicht erneut veröffentlicht.
- Dave Pearson: [Pleccative Python library – documentation](https://pleccative.davep.dev/). Zyklische Vorzeichenmultiplikation und eine vorgeschlagene Addition.
- [Pleccative numbers – Vorpish Lexicon](https://vorpish.com/learn/pleccative-numbers). Darstellung verschiedener Rechenregeln.
- [Agreed stipulations – Pleccative community wiki](https://www.shovel.one/u/pleccative/w/pleccative/agreed-stipulations). Dokumentiert alternative Addition und Assoziativitätsproblem. Keine begutachtete mathematische Fachpublikation.
- E. Moorhouse: *Cyclotomic Fields with Applications*, Abschnitt Group Rings, Beispiel der Gruppenalgebra einer zyklischen Gruppe. [Vorlesungsunterlagen](https://ericmoorhouse.org/handouts/cyclotomic_fields.pdf). Der im Prototyp verwendete Gruppenhalbring ist mit bekannten algebraischen Konstruktionen verwandt.

## Raumverständnis aus eigener Erfahrung
- Laflaquière, A., et al. (2018). *Discovering space — Grounding spatial topology and metric regularity in a naive agent's sensorimotor experience*. Neural Networks 105, 371–392. [DOI 10.1016/j.neunet.2018.06.001](https://doi.org/10.1016/j.neunet.2018.06.001). Vergleich: Lernen von räumlichen Regularitäten aus sensorimotorischer Erfahrung.
- Laflaquière, A., Garcia Ortiz, M. (2019). *Unsupervised Emergence of Egocentric Spatial Structure from Sensorimotor Prediction*. NeurIPS 32. [Proceedings](https://proceedings.neurips.cc/paper/2019/hash/0dd1bc593a91620daecf7723d2235624-Abstract.html). Vergleich: naive Agenten können räumliche Regularitäten selbst erlernen.
- Laflaquière, A. (2020). *Emergence of Spatial Coordinates via Exploration*. [arXiv:2010.15469](https://arxiv.org/abs/2010.15469). Vergleich: interne räumliche Koordinaten durch selbstüberwachtes Lernen. Preprint.

## Koordinatenfreie Sensornetzwerke und Fusion
- de Silva, V., Ghrist, R. (2006). *Coordinate-free Coverage in Sensor Networks with Controlled Boundaries via Homology*. International Journal of Robotics Research 25(12). [DOI 10.1177/0278364906072252](https://doi.org/10.1177/0278364906072252). Vergleich: Abdeckung aus Konnektivität unter Modellannahmen.
- de Silva, V., Ghrist, R. (2007). *Coverage in sensor networks via persistent homology*. Algebraic & Geometric Topology 7, 339–358. [DOI 10.2140/agt.2007.7.339](https://doi.org/10.2140/agt.2007.7.339).
- Robinson, M. (2017). *Sheaves are the canonical data structure for sensor integration*. Information Fusion 36, 208–224. [DOI 10.1016/j.inffus.2016.12.002](https://doi.org/10.1016/j.inffus.2016.12.002). Vergleich: lokale Informationsbeziehungen, Überlappungen, Konsistenzprüfung.
- Green, T. J., Karvounarakis, G., Tannen, V. (2007). *Provenance Semirings*. PODS 2007. [Originalpaper](https://www.cs.ucdavis.edu/~green/papers/pods07.pdf). Vergleich: formal-algebraische Herkunftsverfolgung von Daten; besonders relevant für die erhaltende Drei-Quellen-Addition.
- MIT, *Foundations of Computer Vision*, [Multiview Geometry and Structure from Motion](https://visionbook.mit.edu/multiview.html). Vergleich: Rekonstruktion aus überlappenden Bildern mit geometrischem Kamera-/Projektionsmodell. Geeigneter Kontrollansatz, nicht Bestandteil des Fusionskerns.

## Ereignisordnung und zuverlässige Kommunikation
- Lamport, L. (1978). *Time, Clocks, and the Ordering of Events in a Distributed System*. Communications of the ACM 21(7), 558–565. [Originalpaper](https://lamport.org/pubs/time-clocks.pdf). Vergleich: kausale Ereignisordnung unabhängig von absoluten Uhren. Das Doppelmarker-Protokoll ist damit verwandt, aber nicht identisch.
- Lamport, L., Shostak, R., Pease, M. (1982). *The Byzantine Generals Problem*. ACM TOPLAS 4(3), 382–401. [SRI](https://www.sri.com/publication/information-computer-science-pubs/the-byzantine-generals-problem/). Vergleich: Konsens bei widersprüchlichen oder unehrlichen Systemen; die notwendige Fehlertoleranz hängt vom Kommunikationsmodell ab.

## Eigenständige Forschungsfrage
Untersucht wird die Kombination dieser Themen mit der spezifischen RGB-Quellenalgebra, der plektativen zyklischen Regel, dem Doppelmarker-Verfahren und der Unterscheidung der lokalen physikalischen Messprozesse. Dass verwandte Forschung existiert, begründet keine Übereinstimmung sämtlicher Methoden. Bislang wurde bei der Recherche keine Publikation mit exakt dieser Kombination gefunden. Ob sie einen Vorteil gegenüber bekannten Algorithmen liefert, ist experimentell zu prüfen.
