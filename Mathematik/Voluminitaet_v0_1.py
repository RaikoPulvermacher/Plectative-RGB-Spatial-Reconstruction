#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Voluminität v0.1: symbolischer, geometry-freier Prüf-Kern.

Konzept: Destiny Rai-Ko Pulvermacher; Implementierung und Testdaten: ChatGPT.
Quellen: Tensor der Realitäten, insbesondere S. 2–3, 7, 9–10, 12;
Handskizzen der drei Dreiecke und des P-F-R-Dreiecks; Gespräch 19.12.2026.

Keine physikalische Simulation. Keine räumliche Metrik, Kraftgleichung,
Kalibrierung, frei erfundene Übergangsregel oder automatische Wahl einer
Fibonacci-Grenze. Identitäten und Energieposten sind nur symbolische
Buchungsmarker, keine Annahme über diskrete Materie/Energie oder Quanten.
Die Gruppierung ist durch vorgegebene Trennungen/Verbindungen definiert;
sie ist keine geometrische Form. Alle Testwerte sind künstlich.
Python 3.10+, Standardbibliothek. Start: python Voluminitaet_v0_1.py
Optional: python Voluminitaet_v0_1.py --json Ergebnisse.json
"""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass, replace
from pathlib import Path
from itertools import combinations

GRUNDMATRIX = {
    "Mikrokosmos": ("Energie (E)", "Tunnel-Effekt (T)", "Information (I)"),
    "Makrokosmos": ("Zeit (Z)", "Gravitation (G)", "Materie (M)"),
    "Mechanik": ("Primlogik (P)", "Fibonacci-Logik (F)", "Raum (R)"),
}

# Festgelegte Grundsätze; keine zusätzlichen physikalischen Gleichungen.
GRUNDSAETZE = (
    "Volumen primär; Geometrie als möglicher Spezialfall",
    "Addition verbindet; Trennung ändert Zugehörigkeit",
    "Die entfernte Existenz bleibt im Gesamtsystem erhalten",
    "Beobachter ist Teil des Systems; Nullpunkt lokal",
    "Plektative Marker +, ω, ▼ bleiben unterscheidbar",
    "Fibonacci auf innerer Ebene; lokaler Prozess ist endlich",
    "Primlogik auf äußerer Strukturebene",
    "Energieerhaltung bei jeder zulässigen Zustandsänderung",
)

OFFENE_REGELN = (
    "Wirk-/Übergangsregel: wie E, T, I lokale materielle Veränderungen bewirken",
    "Teilchenebene: welche materiellen Einheiten sich nach der Fibonacci-Regel verbinden",
    "Lokale Abbruchbedingung: wann die endliche Fibonacci-Struktur abgeschlossen ist",
    "Primlogik: welche konkrete äußere Struktureigenschaft P bezeichnet",
    "Kopplung von F, P und R; keine Ableitung einer sichtbaren Form vorgegeben",
    "Plektative physische Ortsbeziehungen und Transformation zwischen Beobachtern",
    "Dynamische Regel für Energieübertragung, Verdichtung und gravitative Wechselwirkung",
)

class RegelFehlt(ValueError):
    """Eine gewünschte Berechnung benötigt eine noch nicht definierte Regel."""

class Unzulaessig(ValueError):
    """Verletzt eine der überprüften formalen Bedingungen."""

def require(condition, message):
    if not condition:
        raise Unzulaessig(message)

@dataclass(frozen=True)
class Struktur:
    name: str
    marken: frozenset[str]

@dataclass(frozen=True)
class Energieposten:
    identitaet: str
    betrag: int      # exakt vorgegebener Testwert, keine reale Einheit
    traeger: str

@dataclass(frozen=True)
class Zustand:
    inventar: frozenset[str]
    strukturen: tuple[Struktur, ...]
    energie: tuple[Energieposten, ...]
    historie: tuple[str, ...] = ()

    def __post_init__(self):
        require(bool(self.inventar), "Das Testinventar darf nicht leer sein.")
        ids = set()
        belegt = set()
        for s in self.strukturen:
            require(bool(s.name) and s.name not in ids, "Strukturname mehrfach oder leer.")
            require(bool(s.marken), "Leere betrachtete Struktur.")
            require(not (belegt & s.marken), "Doppelzählung von Herkunftsmarkern.")
            ids.add(s.name)
            belegt.update(s.marken)
        require(belegt == self.inventar, "Herkunftsmarker fehlt oder ist neu.")
        energie_ids = set()
        for e in self.energie:
            require(e.identitaet not in energie_ids, "Energieposten doppelt.")
            require(type(e.betrag) is int and e.betrag >= 0, "Ungültiger Testbetrag.")
            require(e.traeger in self.inventar, "Energieposten hat keinen internen Träger.")
            energie_ids.add(e.identitaet)

    def struktur(self, name):
        for s in self.strukturen:
            if s.name == name:
                return s
        raise Unzulaessig("Unbekannte Struktur: " + name)

    def energiebilanz(self):
        return sum(e.betrag for e in self.energie)

    def energie_nach_struktur(self):
        return {s.name: sum(e.betrag for e in self.energie if e.traeger in s.marken)
                for s in self.strukturen}

    def signatur(self):
        """Nur die Zugehörigkeitsstruktur; keine Form, Größen oder Abstände."""
        return tuple(sorted(tuple(sorted(s.marken)) for s in self.strukturen))

    def berichten(self):
        return {
            "Strukturen": {s.name: sorted(s.marken) for s in self.strukturen},
            "Anzahl_Strukturen": len(self.strukturen),
            "Energieposten": self.energie_nach_struktur(),
            "Gesamtenergie_Testwert": self.energiebilanz(),
            "Historie": list(self.historie),
        }

def pruefe_uebergang(vor, nach):
    """Prüft Erhalt aller Identitäts- und Energieposten, nicht physische Dynamik."""
    require(vor.inventar == nach.inventar, "Inventar verändert.")
    a = {e.identitaet: e.betrag for e in vor.energie}
    b = {e.identitaet: e.betrag for e in nach.energie}
    require(a == b, "Energieposten verändert oder verschwunden.")
    require(vor.energiebilanz() == nach.energiebilanz(), "Energieerhaltung verletzt.")
    return nach

def verbinden(z, namen, neuer_name):
    namen = tuple(namen)
    require(len(namen) >= 2 and len(set(namen)) == len(namen),
            "Addition benötigt mindestens zwei verschiedene Strukturen.")
    teile = tuple(z.struktur(n) for n in namen)
    rest = tuple(s for s in z.strukturen if s.name not in namen)
    neu = Struktur(neuer_name, frozenset().union(*(s.marken for s in teile)))
    nach = replace(z, strukturen=rest + (neu,),
                   historie=z.historie + ("Addition " + " + ".join(namen) + " → " + neuer_name,))
    return pruefe_uebergang(z, nach)

def trennen(z, name, neue_teile):
    alt = z.struktur(name)
    teile = tuple(Struktur(n, frozenset(m)) for n, m in neue_teile)
    require(len(teile) >= 2, "Trennung benötigt mindestens zwei getrennte Strukturen.")
    belegt = set()
    for teil in teile:
        require(not (belegt & teil.marken), "Trennung würde Marker doppelt zählen.")
        belegt.update(teil.marken)
    require(belegt == alt.marken, "Trennung darf keine Herkunft vernichten oder hinzufügen.")
    rest = tuple(s for s in z.strukturen if s.name != name)
    nach = replace(z, strukturen=rest + teile,
                   historie=z.historie + ("Trennung " + name + " → " + ", ".join(t.name for t in teile),))
    return pruefe_uebergang(z, nach)

def energie_uebertragen(z, post_id, neuer_traeger):
    """Nur eine ausdrücklich angegebene Übertragung; kein selbst gewählter Kontakt."""
    require(neuer_traeger in z.inventar, "Der Träger ist außerhalb des Testsystems.")
    require(any(e.identitaet == post_id for e in z.energie), "Unbekannter Energieposten.")
    nach = replace(z, energie=tuple(replace(e, traeger=neuer_traeger)
                                   if e.identitaet == post_id else e for e in z.energie),
                   historie=z.historie + (f"Vorgegebener Energietransfer {post_id} → {neuer_traeger}",))
    return pruefe_uebergang(z, nach)

@dataclass(frozen=True)
class Plektativ:
    plus: int = 0
    omega: int = 0
    dreieck: int = 0

    def __post_init__(self):
        require(all(type(v) is int and v >= 0 for v in self.werte()), "Ungültiger Marker.")

    def werte(self):
        return (self.plus, self.omega, self.dreieck)

    def __add__(self, other):
        # Erhaltende RGB-Variante aus dem Projekt, nicht originale Stornierungsaddition.
        return Plektativ(self.plus + other.plus, self.omega + other.omega,
                         self.dreieck + other.dreieck)

def beobachten(z, beobachter, ziel, angabe=None):
    """Speichert lokale, gegebene Angaben; berechnet keine Lage aus einem leeren Raum."""
    require(beobachter in z.inventar and ziel in z.inventar,
            "Beobachter und Ziel müssen im Testsystem existieren.")
    if beobachter == ziel:
        require(angabe is None or angabe == Plektativ(), "Eigener lokaler Nullpunkt ist Null.")
        return Plektativ()
    if angabe is None:
        raise RegelFehlt("Keine Bildungsregel für räumliche Beziehung zwischen diesen Existenzen.")
    require(isinstance(angabe, Plektativ), "Angabe muss plektativ sein.")
    return angabe

def fibonacci(stufen):
    """Endliche arithmetische Folge. Die Stufenzahl wird von außen als Testparameter gewählt."""
    require(type(stufen) is int and stufen >= 1, "Endliche positive Teststufenzahl erforderlich.")
    a, b = 1, 1
    folge = []
    takte = []
    u, v = "U", "U"
    while len(folge) < stufen:
        folge.append(a)
        takte.append(u)
        a, b = b, a + b
        u, v = v, "G" if u == v else "U"
    return folge, takte

def paritaet(n):
    s = 0
    while s < n:
        s += 2
    return "G" if s == n else "U"

def prim_pruefung(n):
    """Arithmetischer Einzeltest; definiert NICHT die äußere Eigenschaft P."""
    require(type(n) is int and n >= 1, "Positive Anzahl erforderlich.")
    if n == 1:
        return {"zahl": n, "prim": False, "grund": "Ursprungseinheit, keine Primzahl im üblichen Sinn"}
    d = 2
    while d + d <= n:
        s = d + d
        gruppen = 2
        while s < n:
            s += d
            gruppen += 1
        if s == n:
            return {"zahl": n, "prim": False, "gleich grosse additive Gruppen": [d, gruppen]}
        d += 1
    return {"zahl": n, "prim": True}

def physikalischer_schritt(z):
    """Kein erfundener Mechanismus. Gibt bewusst keinen Nachfolgezustand vor."""
    return {"status": "UNBESTIMMT", "grund": list(OFFENE_REGELN),
            "aktueller_zustand_unveraendert": z.berichten()}

def alle_partitionen(ids):
    """Alle ungeordneten Zugehörigkeitszustände einer endlichen Testmenge.
    Die Marker sind keine räumlichen Gitterpunkte.
    """
    if not ids:
        yield ()
        return
    erster, *rest = ids
    for p in alle_partitionen(rest):
        yield (frozenset((erster,)),) + p
        for i, g in enumerate(p):
            neu = []
            for j, t in enumerate(p):
                neu.append(t | {erster} if j == i else t)
            yield tuple(neu)

def protokoll():
    checks = []

    def check(name, cond):
        if not cond:
            raise AssertionError(name)
        checks.append({"Pruefung": name, "bestanden": True})

    def abgewiesen(name, operation, fehler=Unzulaessig):
        try:
            operation()
        except fehler:
            check(name, True)
        else:
            check(name, False)

    # Seil: vorgegebene Herkunftsmarker, zunächst eine zusammenhängende Einheit.
    # O ist ein eingebetteter Beobachter, selbst eine Einheit des Testsystems.
    ids = frozenset(("A", "B", "C", "O"))
    e = tuple(Energieposten("e"+i, n, i) for i, n in zip(("A","B","C","O"), (2,3,5,1)))
    start = Zustand(ids, (Struktur("Seil", frozenset(("A","B","C"))),
                         Struktur("Beobachter", frozenset(("O",)))), e)
    geschnitten = trennen(start, "Seil", (("A", ("A",)), ("B", ("B",)), ("C", ("C",))))
    rest = verbinden(geschnitten, ("A","C"), "Verbleibend")
    wieder = verbinden(rest, ("Verbleibend","B"), "Wiedervereint")
    check("Seil: drei tatsächlich getrennte Teilstrukturen", len(geschnitten.strukturen) == 4)
    check("B bleibt außerhalb des lokalen Verbandes existent", rest.struktur("B").marken == {"B"})
    check("Wiedervereinigung erhält alle Herkunftsmarker", wieder.signatur() == start.signatur())
    check("Energiebilanz aller vier Zustände", all(z.energiebilanz() == start.energiebilanz()
          for z in (geschnitten, rest, wieder)))
    abgewiesen("Doppelzählung bei Addition", lambda: verbinden(geschnitten, ("A","A"), "X"))
    abgewiesen("Vernichtung eines Markers bei Trennung",
               lambda: trennen(start, "Seil", (("A", ("A",)), ("C", ("C",)))))
    abgewiesen("Doppelte Herkunft bei Trennung",
               lambda: trennen(start, "Seil", (("AB", ("A","B")), ("BC", ("B","C")))))
    abgewiesen("Energieposten nicht still veränderbar",
               lambda: pruefe_uebergang(start, replace(start, energie=e[1:])))
    transfer = energie_uebertragen(rest, "eB", "A")
    check("Explizite Energieweitergabe ohne Korrektur", transfer.energiebilanz() == rest.energiebilanz()
          and transfer.energie_nach_struktur()["B"] == 0)
    check("Eigener lokaler Nullpunkt", beobachten(start, "O", "O").werte() == (0,0,0))
    check("Zweiter eingebetteter lokaler Nullpunkt", beobachten(start, "A", "A").werte() == (0,0,0))
    abgewiesen("Kein außenstehender Beobachter", lambda: beobachten(start, "extern", "A"))
    abgewiesen("Keine erfundene Position", lambda: beobachten(start, "O", "A"), RegelFehlt)
    p = Plektativ(2) + Plektativ(omega=1) + Plektativ(dreieck=5)
    check("Drei Herkunftskanäle additiv erhalten", p.werte() == (2,1,5))
    check("Zusätzliche gleichartige Marker bleiben sichtbar",
          (p + Plektativ(1,1,1)).werte() != p.werte())
    check("Vorgegebene lokale Beobachtungen bleiben getrennt",
          beobachten(start, "O", "A", p) != beobachten(start, "A", "O", Plektativ(1,3,2)))
    f, t = fibonacci(30)
    check("Fibonacci ausschließlich durch Addition", f[:8] == [1,1,2,3,5,8,13,21])
    check("Parität stimmt mit unabhängigem additiven Prüfer überein",
          t == [paritaet(v) for v in f])
    erwarteter_takt = []
    for _ in range(10):
        erwarteter_takt.extend(("U","U","G"))
    check("U-U-G-Takt für alle 30 Teststufen", t == erwarteter_takt)
    pp = [prim_pruefung(v) for v in (1,2,3,4,5,8,11,13,21,34,37,89)]
    check("Primprüfung als eigenständige additive Arithmetik",
          [o["zahl"] for o in pp if o["prim"]] == [2,3,5,11,13,37,89])

    # Kollisionsbeispiel: dieselbe Ausgangsstruktur, verschiedene zulässige
    # vom Test vorgegebene Folgeereignisse – keine physikalische Vorauswahl.
    material = ("Kern","Split1","Split2","Staub1","Staub2","O")
    energy = tuple(Energieposten("q"+x, n, x) for x,n in zip(material,(8,2,1,3,1,1)))
    ast0 = Zustand(frozenset(material), (
        Struktur("Grosser_Asteroid", frozenset(material[:3])),
        Struktur("Kleiner_Asteroid", frozenset(material[3:5])),
        Struktur("Beobachter", frozenset(("O",)))), energy)
    impact = verbinden(ast0, ("Grosser_Asteroid","Kleiner_Asteroid"), "Kontaktverband")
    a1 = trennen(impact, "Kontaktverband", (("Kernverband", ("Kern","Split1","Split2")),
                  ("Truemmer", ("Staub1","Staub2"))))
    a2 = trennen(impact, "Kontaktverband", (("Kernverband", ("Kern","Staub1")),
                  ("Fragment", ("Split1","Staub2")), ("Einzelfragment", ("Split2",))))
    a3 = verbinden(a2, ("Kernverband","Fragment"), "Neuorganisation")
    check("Unterschiedliche Folgezustände aus gleicher Grundmatrix zulässig",
          a1.signatur() != a2.signatur())
    check("Vorgegebene erneute Addition zulässig", len(a3.strukturen) == 3)
    check("Kollisionstest: Inventar und Energie erhalten",
          all(z.inventar == ast0.inventar and z.energiebilanz() == ast0.energiebilanz()
              for z in (impact,a1,a2,a3)))

    # Vollständige kleine Zustandsraumprüfung: alle 52 Zugehörigkeitspartitionen
    # von fünf Unterscheidungsmarkern und alle paarweisen Verbindungen.
    small = ("a","b","c","d","e")
    tests = tuple(Energieposten("q"+x, n, x) for x,n in zip(small,(1,2,4,7,9)))
    partitions = list(alle_partitionen(small))
    signatures = set()
    edges = 0
    for part in partitions:
        state = Zustand(frozenset(small), tuple(Struktur("g"+str(i), g)
                        for i,g in enumerate(part)), tests)
        signatures.add(state.signatur())
        for s1, s2 in combinations(state.strukturen, 2):
            joined = verbinden(state, (s1.name,s2.name), "neu")
            back = trennen(joined,"neu",((s1.name,s1.marken),(s2.name,s2.marken)))
            if back.signatur() != state.signatur() or back.energiebilanz() != state.energiebilanz():
                raise AssertionError("Vollständiger Zustandsraum: Rückführung fehlgeschlagen.")
            edges += 1
    check("Alle 52 Zugehörigkeitszustände ohne Duplikate erfasst",
          len(partitions) == len(signatures) == 52)
    check("Alle enumerierten Verbindungen und Rücktrennungen geprüft", edges > 0)

    blocked = physikalischer_schritt(ast0)
    check("Fehlende physikalische Regeln blockieren Vorhersage statt Ergebnis zu erzwingen",
          blocked["status"] == "UNBESTIMMT")

    return {
        "Version": "0.1 – symbolischer Prüf-Kern",
        "Konzept": "Destiny Rai-Ko Pulvermacher",
        "Grundmatrix": GRUNDMATRIX,
        "Grundsaetze": GRUNDSAETZE,
        "Implementierung": "ChatGPT; keine zusätzliche physikalische Bildungsregel",
        "Ergebnis": {
            "Tests": len(checks), "Bestanden": sum(int(c["bestanden"]) for c in checks),
            "vollstaendige_Zugehoerigkeitszustaende": len(signatures),
            "Verbindungen": edges, "Ruecktrennungen": edges,
            "physikalische_Vorhersage": "UNBESTIMMT",
        },
        "Einzelpruefungen": checks,
        "Seil_Testdaten": [z.berichten() for z in (start,geschnitten,rest,wieder,transfer)],
        "Kollision_Testdaten": [z.berichten() for z in (ast0,impact,a1,a2,a3)],
        "Plektative_Testangabe": p.werte(),
        "Fibonacci_30_Stufen": f,
        "UUG": t,
        "Prim_Arithmetik_getrennt_von_Aussenstruktur": pp,
        "fehlende_Bildungsregeln": list(OFFENE_REGELN),
        "Hinweis": "Alle Werte und Ereignisse sind Testvorgaben. Erhaltene Buchungsidentitäten "
                   "beweisen weder eine reale Energieerhaltung noch physische oder geometrische Gesetze."
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path, help="Vollständiges Protokoll an diesem Pfad speichern.")
    args = parser.parse_args()
    result = protokoll()
    if args.json:
        args.json.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    print(json.dumps(result["Ergebnis"], ensure_ascii=False, indent=2))
    print("Offene kopplungs- und dynamische Regeln:")
    for rule in result["fehlende_Bildungsregeln"]:
        print(" -", rule)
