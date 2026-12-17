<!-- wiki-i18n source: ebe3cc8a0d83df4c -->
<!-- wiki-i18n title: Schilde -->
# Schilde & Verteidigung {#shields-defense}

Defensive Module liefern Schildkapazität, absorbieren Schaden und laden deine Verteidigung wieder auf.

<!-- item-tree:begin -->
<!-- Generated from server/Data/Seeds/{items,recipes}.json and Resources/Rockets.json by scripts/trees-wiki.sh: don't edit by hand. -->

## Gegenstandsbaum {#item-tree}

Was die Montage herstellt, braucht zuerst seine Technologie; zeige auf einen Gegenstand, um zu sehen, wie lange die Forschung dauert. Der Technologiebaum, der Treibstoff und der Boost: [Forschung](/wiki/03-Mechanics/Research.md).

```tree
Light Shield Core | shield, shoddy | buy 20000 Credits | /wiki/06-Items/Shields.md#shield-cores
Basic Shield Core | shield, common | buy 2000 Thulium | /wiki/06-Items/Shields.md#shield-cores
Heavy Shield Core | shield, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Basic Shield Core, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cores
Void Aegis Core | shield, eternal | craft 18000000 Credits, 180000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Heavy Shield Core, 300 Ship Fragment, 84 Reinforced Hull Plate, 20 Power Core, 100 Cataclysite, 30 Dark Matter, 5 Revenant Ash, 6 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cores
Adaptive Core I | hybrid-generator, shoddy | buy 100000 Credits | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Adaptive Core II | hybrid-generator, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Adaptive Core I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Adaptive Core III | hybrid-generator, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Adaptive Core II, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Adaptive Core IV | hybrid-generator, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Adaptive Core III, 200 Ship Fragment, 42 Reinforced Hull Plate, 20 Power Core, 20 Dark Matter, 2 Shade Mask, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Absorption Shield Cell I | shield-cell, shoddy | buy 30000 Credits | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell I | shield-cell, shoddy | buy 30000 Credits | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell II | shield-cell, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Absorption Shield Cell I, 50 Ship Fragment, 8 Reinforced Hull Plate, 20 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell II | shield-cell, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Capacity Shield Cell I, 50 Ship Fragment, 8 Reinforced Hull Plate, 20 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell III | shield-cell, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Absorption Shield Cell II, 50 Ship Fragment, 10 Reinforced Hull Plate, 2 Power Core, 25 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell III | shield-cell, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Capacity Shield Cell II, 50 Ship Fragment, 10 Reinforced Hull Plate, 2 Power Core, 25 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell IV | shield-cell, epic | craft 5000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Absorption Shield Cell III, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell IV | shield-cell, epic | craft 5000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Capacity Shield Cell III, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell V | shield-cell, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Capacity Shield Cell IV, 150 Ship Fragment, 56 Reinforced Hull Plate, 12 Power Core, 80 Cataclysite, 20 Dark Matter, 4 Revenant Ash, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell V | shield-cell, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Absorption Shield Cell IV, 150 Ship Fragment, 56 Reinforced Hull Plate, 12 Power Core, 80 Cataclysite, 20 Dark Matter, 4 Revenant Ash, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cells

Light Shield Core -> Basic Shield Core => Heavy Shield Core => Void Aegis Core
Adaptive Core I => Adaptive Core II => Adaptive Core III => Adaptive Core IV
Absorption Shield Cell I => Absorption Shield Cell II => Absorption Shield Cell III => Absorption Shield Cell IV => Absorption Shield Cell V
Capacity Shield Cell I => Capacity Shield Cell II => Capacity Shield Cell III => Capacity Shield Cell IV => Capacity Shield Cell V
```
<!-- item-tree:end -->

## Schilde {#shield-cores}

Rüste Schilde aus, um aktive Schutzbarrieren zu erzeugen, in den Generator-Slots deines Schiffs oder an deinen [Drohnen](/wiki/03-Mechanics/Drones.md) (der Slot einer Drohne zählt als Kern-Slot). Beachte, dass schwere Schilde dein Tempo drücken. Ein Schild in einem **Fähigkeits-Slot** gibt dir stattdessen den **Shield Surge** aus der Spalte Spezialeffekt, eine Schildreparatur über zehn Sekunden, und bringt selbst keinen Schild (siehe [Fähigkeiten](/wiki/03-Mechanics/Abilities.md)).

| Name | Seltenheit | Kapazität | Aufladerate | Absorption | Schild % | Tempo % | Zellen-Slots | Spezialeffekt | Kosten |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Light Shield Core** | Minderwertig | 10.000 | 333/s | 45 % | +5 % | -1 % | 1 | Shield Surge I | 20.000 Credits |
| **Basic Shield Core** | Gewöhnlich | 15.000 | 500/s | 50 % | +10 % | -3 % | 2 | Shield Surge II | 2.000 Thulium |
| **Heavy Shield Core** | Selten | 25.000 | 833/s | 55 % | +20 % | -5 % | 3 | Shield Surge III | Nur herstellbar |
| **Void Aegis Core** | Ewig | 35.000 | 1.166/s | 60 % | +30 % | -5 % | 3 | Shield Surge III | Nur herstellbar |

Der **Heavy Shield Core** wird in der [Montage](/wiki/06-Items/Overview.md#upgrading-modules) aus einem Basic Shield Core hergestellt, mit 4.000 Thulium, 30 Cataclysite, 12 Reinforced Hull Plates, 2 Power Cores, 1 Ancient Control Unit und 4 Dark Matter Plates ([Dark Matter und Dark Matter Plates](/wiki/03-Mechanics/Dark-Matter.md)). Er behält die Verzauberungsstufe und die Boni des Kerns, den er verbraucht ([Modul-Upgrades](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Nimm den Basic Shield Core zuerst von deinem Schiff (und seine Zellen aus ihm): Ein Kern, der ausgerüstet ist oder Zellen enthält, wird nicht verbraucht.

Die **Absorption** ist der Anteil jedes Treffers, den deine Schilde nehmen; den Rest nimmt die Hülle. Ein Schild allein hat **45 bis 55 %**, und seine Zellen steuern den Rest bei: Der beste Schild mit den besten Zellen (ein Heavy Shield Core mit drei Absorption Shield Cell IV) hat **91 %**, das meiste, was ein Schiff ab Werk hat. Drei dauerhafte Boosts kommen dazu: der Schildabsorptions-Boost des Saison-Shops (+0,1 Punkte pro Level, 100 Level, je 25 Wipe-Punkte), die Absorptionsboni der Schmiede und die Pilot-Forschung Field Theory (+4, +7 oder +10 Punkte). Die Quellen für Wipe-Punkte (bis zu 1.105 pro Wipe, sie beginnen bei jedem Wipe von vorn) kaufen im ersten Wipe 44 dieser 100 Level (+4,4 Punkte), womit ein voll geschmiedetes aufgestiegenes Set etwa **106 %** erreicht, mit Field Theory III etwa **116 %**. Der Wert ist jedoch nicht auf 100 % begrenzt: Die *Schilddurchdringung* eines Angreifers wird davon abgezogen, was ein Schiff über 100 % hat, ist also sein Spielraum gegen Durchdringung. Siehe [Schildmechanik](/wiki/03-Mechanics/Shields.md#2-shield-absorbance-damage-split-).

---

## Hybridgeneratoren (adaptive Kerne) {#hybrid-generators-adaptive-cores-}

Adaptive Kerne arbeiten als Hybridgeneratoren und verbinden Schild- und Tempofähigkeiten. Sie nehmen in ihren Slots sowohl Schubdüsen als auch Schildzellen auf (ein Modul pro Slot, von beiden Arten). Ihr Schild- und Tempobonus zählt wie der eines Schilds oder eines Triebwerks (die vier besten, mal dem Anteil des Slots). Sie haben keine Absorption: Sie ändern die Absorption deines Schiffs nicht, und Zellen in ihnen steuern nur Kapazität und Aufladung bei. Nur Schilde nehmen einen Anteil eines Treffers, Zellen in einem adaptiven Kern brauchen daher auch einen Schild auf dem Schiff.

| Name | Seltenheit | Schildbonus % | Tempobonus % | Slots | Spezialeffekt | Kosten |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **Adaptive Core I** | Minderwertig | +4 % | +1,29 % | 1 | — | 100.000 Credits |
| **Adaptive Core II** | Gewöhnlich | +6,4 % | +2,14 % | 2 | — | Nur herstellbar |
| **Adaptive Core III** | Selten | +8 % | +2,57 % | 3 | — | Nur herstellbar |
| **Adaptive Core IV** | Ewig | +9,6 % | +3 % | 3 | — | Nur herstellbar |

Der **Adaptive Core II** wird in der [Montage](/wiki/06-Items/Overview.md#upgrading-modules) aus einem Adaptive Core I hergestellt, mit 2.000 Thulium, 60 Ship Fragments, 1 Power Core und 4 Velkonite Reinforced Plates. Der **Adaptive Core III** wird dort aus einem Adaptive Core II hergestellt, mit 4.000 Thulium, 110 Ship Fragments, 5 Power Cores, 1 Ancient Control Unit und 4 Dark Matter Plates ([Dark Matter und Dark Matter Plates](/wiki/03-Mechanics/Dark-Matter.md)). Jeder behält die Verzauberungsstufe und die Boni des Kerns, den er verbraucht ([Modul-Upgrades](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Nimm den Kern, der verbraucht wird, zuerst von deinem Schiff (und seine Schubdüsen und Zellen aus ihm): Ein Kern, der ausgerüstet ist oder Module enthält, wird nicht verbraucht. Der **Adaptive Core IV** ist ein Void-Forged-Gegenstand: Die Montage stellt ihn aus einem Adaptive Core III her, mit Void Plates, einem Abyssal Core, Dark Matter, 140.000 Thulium und 14.000.000 Credits ([das Rezept](/wiki/06-Items/Overview.md#upgrading-modules)).

---

## Schildzellen {#shield-cells}

Schildzellen werden in Schilde oder adaptive Kerne eingesetzt (so viele, wie der Kern Slots hat), um diesen Kern zu verstärken. In einem Schild erhöhen sie auch seine Absorption, in Punkten, und damit den Anteil jedes Treffers, den deine Schilde nehmen. Es gibt zwei Familien mit je fünf Stufen: Die **Capacity Shield Cells** bringen am meisten Schild und Aufladung, die **Absorption Shield Cells** am meisten Absorption (auf jeder Stufe doppelt so viel Absorption und halb so viel Schild und Aufladung wie die Capacity-Zelle derselben Stufe). Capacity hilft einem Schiff, bei dem der Schild den Kampf entscheidet, Absorption einem Schiff, bei dem die Hülle ihn entscheidet. Ein Kern, dessen Slots alle mit einer Zellenart gefüllt sind: Ein Light Shield Core (1 Slot) hat 48 bis 57 %, ein Basic Shield Core (2 Slots) 56 bis 74 % und ein Heavy Shield Core (3 Slots) 64 bis 91 %, von den Capacity-Zellen der Stufe I bis zu den Absorption-Zellen der Stufe IV. Legst du den Kern ab oder verbrauchst ihn als Spender eines Zusammenführens in der [Schmiede](/wiki/06-Items/Forge.md), kommen seine Zellen zurück ins Inventar.

| Name | Seltenheit | Kapazitäts-Boost | Auflade-Boost | Absorptions-Boost | Kosten |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Capacity Shield Cell I** | Minderwertig | +4.000 | +250/s | +3 % | 30.000 Credits |
| **Capacity Shield Cell II** | Gewöhnlich | +8.000 | +500/s | +4 % | Nur herstellbar |
| **Capacity Shield Cell III** | Selten | +12.000 | +750/s | +5 % | Nur herstellbar |
| **Capacity Shield Cell IV** | Episch | +16.000 | +1.000/s | +6 % | Nur herstellbar |
| **Capacity Shield Cell V** | Ewig | +20.000 | +1.250/s | +7 % | Nur herstellbar |
| **Absorption Shield Cell I** | Minderwertig | +2.000 | +125/s | +6 % | 30.000 Credits |
| **Absorption Shield Cell II** | Gewöhnlich | +4.000 | +250/s | +8 % | Nur herstellbar |
| **Absorption Shield Cell III** | Selten | +6.000 | +375/s | +10 % | Nur herstellbar |
| **Absorption Shield Cell IV** | Episch | +8.000 | +500/s | +12 % | Nur herstellbar |
| **Absorption Shield Cell V** | Ewig | +10.000 | +625/s | +14 % | Nur herstellbar |

Stufe I jeder Familie wird für 30.000 Credits verkauft. Die Stufen II bis IV werden in der [Montage](/wiki/06-Items/Overview.md#upgrading-modules) hergestellt, jede aus der Zelle derselben Familie eine Stufe darunter (eine Capacity Shield Cell II aus einer Capacity Shield Cell I, eine III aus einer II, eine IV aus einer III), mit Thulium, Beute und Platten: 4 Velkonite Reinforced Plates aus deinem Skylab für Stufe II oder III und 4 Dark Matter Plates und eine Ancient Control Unit für Stufe IV. Eine Zelle wechselt nie die Familie: Capacity oder Absorption wählst du beim Kauf der Stufe I. Die neue Zelle behält die Verzauberungsstufe und die Boni der Zelle, die sie verbraucht ([Modul-Upgrades](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Zellen passen nicht in einen [Fähigkeits-Slot](/wiki/03-Mechanics/Abilities.md); sie gehören in Schilde und adaptive Kerne.
