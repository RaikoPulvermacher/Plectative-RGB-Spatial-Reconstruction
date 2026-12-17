# Mathematische Grundlagen
**Destiny Rai-Ko Pulvermacher** · [PORL v1.0](../LICENSE) · Stand 17.12.2026

## Symbolische Dreierstruktur
Wir bezeichnen die drei elementaren Kanalterme mit B = 1 (blau, +), G = p (grün, ▼) und R = p² (rot, ω). Die vorgeschlagene Multiplikation setzt p³ = 1 voraus. Damit:

| × | B (+) | G (▼) | R (ω) |
|---|---|---|---|
| B (+) | B | G | R |
| G (▼) | G | R | B |
| R (ω) | R | B | G |

Die im MathBeast-Bild dargestellte Operation (4B + G) · G = 4G + R lässt sich damit reproduzieren. Die zyklische Vervollständigung ist konsistent mit einer bekannten zyklischen Dreiergruppe C₃.

## Erhaltende Addition
Für die Datenfusion verwenden wir die *formale* Summe bB + gG + rR mit nichtnegativen ganzen Koeffizienten. Die Addition addiert die Koeffizienten komponentenweise. Die Multiplikation faltet zyklisch: cₖ = Σᵢⱼ aᵢbⱼ, wobei i+j ≡ k (mod 3). Das entspricht dem Gruppenhalbring ℕ[C₃]; anders als die komplexen dritten Einheitswurzeln erzwingen wir **nicht** B+G+R=0. Die drei formalen Terme sind unabhängig in diesem Halbring.

Diese formale Algebra ist eine bekannte mathematische Konstruktion, keine Behauptung einer völlig neuen Mathematik. Das Forschungsinteresse betrifft ihren Einsatz in der lokalen Beobachter- und Markerstruktur.

Die alternative Stornierungsaddition auf drei Strahlen, bei der gleich große unterschiedliche Terme sich aufheben, ist im Allgemeinen nicht assoziativ. Bei einer Zusammenführung in beliebiger Reihenfolge würde Information verlorengehen. Diese Variante wird im Code als Gegenbeispiel getestet, jedoch nicht für die Fusion eingesetzt.

Die Multiplikation dient im Prototyp als reversible Kanalumcodierung — nicht als physikalische räumliche Drehung. Ein Kanalterm ist keine Raumkoordinate.

## Beobachterprovenienz
Für jedes Merkmal m und jeden Szenenmarker M entsteht eine formale Summe der bestätigten Quellen. Doppelte Übertragungen derselben Quelle werden vorher dedupliziert. Die boolesche Anwesenheit der Koeffizienten ergibt:
- 0: unbekannt / keine Beobachtung
- R, G, B: einzelne Quelle
- R+G: Gelb; R+B: Magenta; G+B: Cyan
- R+G+B: Weiß (drei Quellen)

Farbüberlagerung kennzeichnet die Herkunft, nicht den Wahrheitsgehalt eines Messwertes. Bei uneinigen Werten werden eindeutige Mehrheiten oder offene Konflikte protokolliert. Es wird keine allgemeine byzantinische Fehlertoleranz behauptet.

## Raum und Ereignisse
Der rekonstruierte Gegenstand ist ein Graph von Merkmalen und beobachteten Nachbarschaftsrelationen mit Quellenkennungen. Ein Graph allein definiert nicht eindeutig eine physische Metrik. Die Marker-ID verbindet die lokalen Aufzeichnungen; die lokalen Uhren werden in der Fusion weder durch eine globale Zeit ersetzt noch korrigiert. Aus der Quittung allein folgt keine Gleichzeitigkeit.

Für den späteren methodischen Vergleich ist zu prüfen, ob die zyklische Multiplikation einen messbaren Vorteil gegenüber einer einfachen Quellenmaske erzielt. Diese Prüfung ist noch offen.
