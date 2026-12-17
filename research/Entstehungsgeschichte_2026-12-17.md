# Entstehungsgeschichte und Forschungsprotokoll
**Datum:** 17. Dezember 2026  
**Forschungsurheberschaft:** Destiny Rai-Ko Pulvermacher, ORCID 0009-0003-9431-1001  
**Protokollgrundlage:** Forschungsdialog mit ChatGPT und dessen im selben Dialog erzeugter, geprüfter Python-Prototyp.  
**Lizenz:** [PORL v1.0](../LICENSE)

Dieses Protokoll dokumentiert die Reihenfolge der Entwicklung. Es handelt sich um eine aus dem Gespräch rekonstruierte Chronologie, nicht um ein wortgetreues vollständiges Transkript oder unabhängiges Zeitmessprotokoll. Die Urheberin beschrieb den Kern der Idee unmittelbar danach als weniger als eine halbe Stunde alt. Die einzelnen Gesprächsschritte werden nicht mit erfundenen Zeitstempeln versehen.

## 1. Auslöser: ein Bild mit einer dritten Zahlenrichtung
Pulvermacher zeigte im Gespräch einen Screenshot des Beitrags von MathBeast über plekative/plektative Zahlen. Dargestellt war eine dreigliedrige Zahlenstruktur mit den Zeichen +, ▼ und ω. Besonders auffällig war die Rechenregel ▼ · ▼ = ω und ein gemischter Ausdruck, dessen Multiplikation die Zeichen zyklisch verschiebt.

Die erste Frage der Urheberin lautete sinngemäß, ob sich damit Räume darstellen ließen, ohne den Vektorraum als Ausgangspunkt vorzugeben. ChatGPT verwies zunächst auf komplexe Einheitswurzeln und auf den Unterschied zwischen drei Richtungen in einer Ebene und drei unabhängigen Dimensionen. Die ursprüngliche pleccative Idee entstand als Internetexperiment; ihre Regeln sind nicht einheitlich festgelegt.

## 2. Physikalischer Ausgangspunkt: Inseln und Lichtinformation
Pulvermacher wechselte zur Frage, ob der Beobachtungsort mit einem Zentrum des Universums verwechselt werden darf. Ihr Modell einer Signallampe zwischen Inseln verdeutlichte, dass ein Lichtsignal auch Beobachter außerhalb des beabsichtigten Empfangsortes erreichen kann. Zwei weitere Beobachter wurden in 10 m und 40 m Höhe eingeführt. Die Hypothese über gravitative Empfangsbedingungen und die Reihenfolge der Registrierung wurde diskutiert; sie ist nicht durch diese Diskussion oder die spätere RGB-Simulation bestätigt.

Die Urheberin legte anschließend ihre bereits verfasste Arbeit *Lokale Struktur von Raum, Gravitation, Zeit und Materie* (erweiterte Gesamtausgabe 16.12.2026) zugrunde. Kapitel 05 unterscheidet Entstehungsimpuls, Wellenausbreitung und Absorption. Das frühere Inselbeispiel steht auf S. 42; das Verfahren der lokalen Messung und Ereignismarker auf S. 12–14 und 31–32. Die postulierte gravitationsabhängige Impulsstreckung bleibt Gegenstand eigenständiger experimenteller Prüfung.

## 3. Mondexperiment: die lokale Sicht ist begrenzt
Pulvermacher entwickelte am Beispiel des Mondes einen anderen Zugang zur Raumdarstellung. Ein Beobachter erfasst seiner Position entsprechend nur einen Teil der Oberfläche. Ein Beobachter auf der gegenüberliegenden Seite besitzt andere Informationen, kann jedoch bei verdeckter direkter Sichtverbindung nicht unmittelbar mit dem ersten kommunizieren.

Sie ergänzte weitere Beobachter und formulierte die Idee, die Überlappungen ihrer Beobachtungen als Schnittmengen für den Abgleich zu nutzen und die jeweils fehlenden Informationen zu ergänzen. Anschließend brachte sie die Möglichkeit falscher Angaben einzelner Beobachter und die zusätzliche Prüfbarkeit durch mehrere unabhängige Quellen ein.

Als erkenntnistheoretischen Vergleich führte sie die Schwierigkeit an, eine Farbe einem Menschen zu erklären, der sie nicht selbst wahrnehmen kann. Der Gedanke war, lokale Wahrnehmung, physikalische Wirklichkeit und mathematische Beschreibung auseinanderzuhalten.

## 4. RGB als drei elementare Beobachtungsrichtungen
Den entscheidenden Übergang formulierte Pulvermacher mit Rot, Grün und Blau: drei unabhängig codierte Beobachter, deren kombinierte Abdeckung weitere Informationszustände bildet. In der Diskussion wurden Gelb, Cyan und Magenta als paarweise Schnittbereiche sowie Weiß als Dreifachabdeckung verwendet.

Pulvermacher wies die anfängliche flächige Darstellung zurück und verlangte eine dreidimensionale Darstellung. Im Dialog entstand die konzeptionelle Grafik [Plektative RGB-Raumdarstellung](../visualizations/Plektative_RGB_Raumdarstellung.png). Sie illustriert die drei Beobachtungsrichtungen, den Mond und farbliche Überlappungen. Die Grafik ist eine Illustration, keine berechnete Abdeckung.

## 5. Drei Satelliten, künstliche Intelligenz und Doppelmarker
Pulvermacher übertrug das Modell auf drei Satelliten, deren Beobachtungsdaten eine KI parallel verarbeiten könnte. Auf den Einwand unterschiedlicher Signal- und Datenlaufzeiten verwies sie auf ihre bereits entwickelte Marker-Methode. Damit müssen Datenpakete nicht gleichzeitig eintreffen: lokale Messungen werden gespeichert, mit einer Ereigniskennung versehen, quittiert und anschließend zusammengeführt.

Die Forschungsfrage wurde damit konkret: Kann ein künstliches System aus getrennten, markierten Beobachtungen, Überlappungen und Informationsbeziehungen eine räumliche Repräsentation gewinnen, ohne dass ein globales metrisches Koordinatensystem die Eingabe bestimmt?

## 6. Umsetzung in Python
Auf ausdrücklichen Wunsch der Urheberin recherchierte ChatGPT die pleccativen Regeln und las die relevanten Seiten ihrer Arbeit, bevor ein reproduzierbarer Python-Prototyp erstellt wurde.

- Die Symbolzuordnung folgt dem Screenshot: Blau = +, Grün = ▼, Rot = ω (der ursprünglich orange Ast wird in RGB als Rot dargestellt).
- Eine zyklische Multiplikation bildet die Screenshot-Rechenregel exakt ab.
- Die Addition wurde bewusst als erhaltende, formale Drei-Komponenten-Addition implementiert. Diese Erweiterung wurde von ChatGPT vorgeschlagen und ist keine Behauptung über eine einheitliche originale Pleccative-Definition.
- Die synthetische Welt enthält 2.400 Oberflächenmerkmale, drei Beobachter, lokale Uhrspuren, künstliche Signal- und Paketlaufzeiten, Quittungen sowie künstlich verfälschte Angaben des grünen Beobachters.
- Der Auswertungsalgorithmus erhält keine 3D-Koordinaten. Er übernimmt Merkmalskennungen, Werte, Nachbarschaften, Kanalterme und bestätigte Ereignismarker. Die simulierte Geometrie wird lediglich zur Testdatenerzeugung und zur Darstellung verwendet.
- Der ausgeführte Code prüfte seine algebraischen Regeln, vertauschte Paketankünfte, Duplikate und fehlende Quittungen.

Die Simulation ergab bei der Dreibein-Anordnung 85,417 % Abdeckung, bei der 120°-Anordnung 99,75 %. Beide Aufbauten zeigen einen unterschiedlichen Kompromiss zwischen Abdeckung und mehrfacher Bestätigung. Sie sind Modellresultate, keine astronomischen Messungen.

## 7. Nachträglicher wissenschaftlicher Vergleich
**Erst nach der Erstellung des konkreten Python-Prototyps** bat Pulvermacher um die gezielte Recherche nach vergleichbaren Forschungsansätzen. Gefunden wurden Parallelen zu selbstüberwachtem räumlichem Lernen, koordinatenfreier Sensorabdeckung, Garben-Theorie, Ereignisordnung in verteilten Systemen, byzantinischer Fehlertoleranz und zyklischen Algebren. Sie werden separat in den [wissenschaftlichen Referenzen](Wissenschaftliche_Referenzen.md) dokumentiert.

Die Recherche zeigte, dass mehrere Bestandteile wissenschaftlich etabliert sind. Eine Arbeit mit genau der hier untersuchten Kombination wurde bei dieser begrenzten Suche nicht festgestellt. Daraus folgt kein abschließender Neuheits- oder Prioritätsnachweis.

## 8. Wissenschaftlicher Status und Weiterführung
Die untersuchte Kombination wurde in diesem Dialog zu einem ausführbaren Forschungsprototyp entwickelt. ChatGPT war dabei Werkzeug und Gesprächspartner: Es setzte die Kriterien in Python um, führte Tests aus, erstellte die Visualisierung und recherchierte danach Vergleichsarbeiten. Es ist kein unabhängiger Zeuge außerhalb des Gesprächs und keine menschliche Mitautorenschaft wird beansprucht.

Die Urheberin initiierte den Forschungsansatz, die Verbindung von Mondbeobachtung, RGB, lokaler Information und ihrer Marker-Methode. Die Wahl der formalen Erhaltungsaddition und reversible Kanalumcodierung sind dokumentierte Implementierungsentscheidungen von ChatGPT. Das nächste Experiment soll mit realistischeren Sensordaten prüfen, ob eine lernende KI eine metrische Raumrepräsentation aus diesen Beziehungen entwickeln kann. Auch die spezielle gravitationsabhängige Lichtentstehung ist nicht Bestandteil des numerischen Prototyps.

Dieses Repository wurde anschließend auf Wunsch der Urheberin öffentlich eingerichtet, um die Entwicklung, die Rechenregeln, den Quellcode, die Ausgaben und die wissenschaftliche Einordnung nachvollziehbar festzuhalten.

## 9. Einordnung in das bestehende Forschungsprogramm (nachträgliche Klarstellung)

Nach Einrichtung des Repositorys wies die Urheberin ausdrücklich darauf hin, dass der neue Ansatz auf ihrem [Tensor der Realitäten (TdR)](https://doi.org/10.5281/zenodo.18727529) basiert. Sie legte dazu ihre Publikationsübersicht mit den DOI-Angaben des TdR (10.5281/zenodo.18727529), von [Tensor-Sim v1.17.1](https://doi.org/10.5281/zenodo.18301082) und der [PORL v1.0](https://doi.org/10.5281/zenodo.18757232) vor. Die lokale physikalische Arbeit [Lokale Struktur von Raum, Gravitation, Zeit und Materie](https://github.com/RaikoPulvermacher/Lokale-Struktur-Raum-Gravitation-Zeit-Materie) ist noch nicht separat veröffentlicht und wird daher nur über GitHub referenziert. Die beiden Sprachfassungen des Working Papers dokumentieren diese Forschungslinie, ohne die ursprüngliche Chronologie umzudeuten.
