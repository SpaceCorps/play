<!-- wiki-i18n source: 2fd2ae37d0a1a10c -->
<!-- wiki-i18n title: Modulraum -->
# Modulraum {#module-bay}

Jeder Schiffstyp hat ein **Modulraster**. Dein Schiffslevel öffnet seine Zellen, und in sie baust du **Module** ein. Ein Modul ist ein Gegenstand, der deinem Schiff einen Bonus gibt, solange er im Raster steht. Öffne in der Station den [Hangar](/wiki/03-Mechanics/Hangar.md) und wähle die Ansicht **Module**. Die Ansicht erscheint, wenn dein Server den Modulraum hat. Das Hangar-Fenster im Flug hat sie nicht: Module werden nur angedockt gewechselt.

<!-- wiki-search: modul; module; modulraum; modulraster; raster; zelle; zellen; schiffslevel; schiffs-ep; siegel; gruppensiegel; clansiegel; spielstil; plating bar; flux cell; heartshard -->

## Ein Raster für jeden Schiffstyp {#one-grid-for-each-hull}

Es gibt ein Raster für jeden der neun Schiffstypen. Alle Schiffe eines Typs teilen es sich, egal mit welchem Design: Ein Wraith RAPTOR nutzt das Raster der Wraith, der Protosaur das Raster der Protos, und jede Miyuki-Stufe das Raster der Miyuki. Beide Konfigurationen eines Schiffs nutzen dasselbe Raster.

Ein Raster beginnt mit einigen offenen Zellen in der Mitte. Der Rest ist geschlossen, bis auf die Felsen, in die nie etwas passt. Einige Zellen tragen ein [Siegel](#seals).

| Schiffstyp | Startzellen | Höchstes Schiffslevel | Alle zusammen kosten | Felsen | Gruppensiegel | Clansiegel |
| :--- | ---: | ---: | :--- | ---: | ---: | ---: |
| Protos | 4 | 11 | 81.000 Thulium | 1 | 1 | 0 |
| Kitefin | 4 | 22 | 198.000 Thulium, 6 Heartshards | 1 | 1 | 1 |
| Ostirion | 5 | 26 | 246.000 Thulium, 9 Heartshards | 2 | 1 | 1 |
| Nomad | 5 | 35 | 351.000 Thulium, 16 Heartshards | 3 | 2 | 2 |
| Paragon | 6 | 42 | 474.000 Thulium, 25 Heartshards | 4 | 2 | 2 |
| Storm | 6 | 38 | 408.000 Thulium, 18 Heartshards | 2 | 1 | 2 |
| Miyuki | 8 | 38 | 405.000 Thulium, 20 Heartshards | 4 | 2 | 2 |
| Ironclad | 8 | 50 | 579.000 Thulium, 28 Heartshards | 4 | 2 | 2 |
| Wraith | 8 | 42 | 498.000 Thulium, 28 Heartshards | 6 | 2 | 2 |

## Schiffslevel und Schiffs-EP {#ship-level}

Jeder Schiffstyp hat sein eigenes **Schiffslevel**. Es wächst mit **Schiffs-EP**: Wenn du EP bekommst, während du ein Schiff eines Typs fliegst, erhält dieser Typ dieselbe Menge als Schiffs-EP. Abschüsse von Aliens, Dungeon-Abschlüsse, Belohnungen aus [Solo-Toren](/wiki/03-Mechanics/Solo-Gates.md) und das erste Entzünden einer Laterne in der [Deep Void](/wiki/03-Mechanics/Deep-Void.md) zählen alle. Questbelohnungen, die Expedition und der Topf einer Gruppe geben keine Schiffs-EP.

## Zellen öffnen {#opening-cells}

Jedes Schiffslevel lässt dich **eine** geschlossene Zelle öffnen. Du wählst welche, aber sie muss mit einer Kante an eine offene Zelle grenzen. Drücke **Zellen öffnen**, wähle eine leuchtende Zelle und bestätige. Eine geöffnete Zelle bleibt offen: Sie lässt sich nicht schließen und nicht erstatten.

Eine Zelle kostet mehr, je weiter sie von den Startzellen entfernt ist:

| Schritte von den Startzellen | Preis |
| ---: | :--- |
| 1 | 6.000 Thulium |
| 2 | 9.000 Thulium |
| 3 | 12.000 Thulium und 1 Heartshard |
| 4 | 15.000 Thulium und 1 Heartshard |
| 5 | 18.000 Thulium und 1 Heartshard |
| 6 | 21.000 Thulium und 1 Heartshard |

Heartshards kommen unter anderem aus [Dungeons](/wiki/03-Mechanics/Dungeons.md) und [Solo-Toren](/wiki/03-Mechanics/Solo-Gates.md). Wenn du nicht bezahlen kannst, wird nichts abgezogen.

## Module bekommen {#getting-modules}

Ein Modul entsteht wie andere Ausrüstung:

1. Erforsche es im [Forschungszentrum](/wiki/03-Mechanics/Research.md).
2. Stelle es in der Montage her. Es braucht Credits, Thulium und Zeit, keine Materialien.
3. Wenn du willst, verstärke es in der [Schmiede](/wiki/06-Items/Forge.md). Ein geschmiedetes Modul ist bis zu 15 % mehr wert.

Die Schaltflächen **Forschen**, **Herstellen** und **Schmieden** an einem Modul im Modulraum bringen dich dorthin. Ein Modul nutzt sich nie ab. Es stapelt sich nicht, lässt sich nicht in der Auktion verkaufen und fällt nicht aus Containern.

## Module einbauen {#fitting-modules}

Deine freien Module stehen neben dem Raster.

- **Mit der Maus:** Ziehe ein Modul auf das Raster, oder klicke es an und dann eine Zelle. **R** (standardmäßig) oder ein Rechtsklick dreht es, **M** (standardmäßig) spiegelt es und **Esc** legt es ab. Beide Tasten kannst du unter **Einstellungen › Steuerung** ändern.
- **Mit dem Finger:** Tippe ein Modul an, tippe eine Zelle an, um zu sehen, wo es stünde, und tippe dann erneut, um es einzusetzen.

Ein Modul passt nur auf offene Zellen, die kein anderes Modul bedeckt. Das Spiel zeigt in Rot, wo es nicht stehen kann. Klicke ein eingebautes Modul an, um **Versetzen** oder **Ausbauen** zu wählen.

Ein Modul steht immer nur in einem Raster. Um es in einem anderen Schiffstyp zu nutzen, baue es zuerst aus. Du kannst so viele Exemplare eines Moduls einbauen, wie du besitzt und Platz hast, doch sobald die Exemplare eines Moduls zusammen mehr als +20 % ergeben, zählt jedes weitere weniger (siehe [Viele Exemplare eines Moduls](#many-copies)). Ein Modul im Transport-Cache kann nicht eingebaut werden. Im Inventar des Hangars trägt ein Modul, das in einem Raster steht, ein Rasterzeichen. Solange es dort steht, kann es nicht weggeworfen, beim Zusammenführen in der Schmiede verbraucht oder in den Transport-Cache gelegt werden.

## Die vierzehn Module {#the-fourteen-modules}

Es gibt vier Arten von Modulen: **Hülle**, **Waffe**, **Antrieb** und **Relais**. Jedes Modul hat eine Form. Sein Bonus ist der Bonus je Zelle mal die Zahl seiner Zellen mal der Faktor seiner Form. Sperrige Formen sind schwerer unterzubringen und haben einen höheren Faktor.

| Modul | Art | Form (Zellen) | Formfaktor | Bonus je Zelle |
| :--- | :--- | :--- | ---: | :--- |
| Plating Bar | Hülle | I (4) | 1,25 | +2 % maximale Hülle |
| Shield Block | Hülle | O (4) | 1,25 | +2 % Schildkapazität |
| Absorber T | Hülle | T (4) | 1,4 | +1 % der eigenen Absorption der Schilde |
| Shield Pip | Hülle | Einzeln (1) | 1,0 | +2 % Schildkapazität |
| Focus Lens | Waffe | L (4) | 1,35 | +1,5 % Laserschaden |
| Crit Coil | Waffe | S (4) | 1,5 | +1 % kritische Trefferchance |
| Penetrator | Waffe | Linie (3) | 1,15 | +1,5 % Schilddurchdringung |
| Drive Line | Antrieb | Linie (3) | 1,15 | +2 % Geschwindigkeit |
| Loop Engine | Antrieb | T (4) | 1,4 | -2 % Abklingzeit der Fähigkeiten |
| Evasion Fin | Antrieb | Ecke (3) | 1,2 | +0,8 % Ausweichen |
| Flux Cell | Relais | O (4) | 1,25 | +8 maximales Flux |
| Mender | Relais | S (4) | 1,5 | +4 % geleistete Heilung |
| Regen Coil | Relais | Domino (2) | 1,1 | +0,3 Flux pro Sekunde |
| Aura Bar | Relais | I (4) | 1,25 | die Schiffe deiner Gruppe im Umkreis von 800 Einheiten regenerieren 0,25 % Schild pro Sekunde |

Ein Plating Bar gibt zum Beispiel 2 % x 4 x 1,25 = 10 % maximale Hülle. Die Liste **Wirkungen** neben dem Raster zählt alles Eingebaute zusammen.

Der **Aura Bar** ist ein Gruppenmodul. Jedes Schiff deiner Gruppe im Umkreis von 800 Einheiten um dein Schiff, auch deins, regeneriert pro Sekunde diesen Anteil seines eigenen maximalen Schilds, auch im Kampf. Die Aura Bars eines Schiffs addieren sich, die Auren verschiedener Piloten aber nicht: Ein Schiff erhält nur die stärkste Aura in Reichweite, zehn Piloten mit Aura Bars geben einer Gruppe also eine Aura, nicht zehn. Jeder weitere Aura Bar bringt trotzdem etwas, aber immer weniger: Die ersten 2,5 % pro Sekunde zählen voll, von dem, was zwischen 2,5 % und 5 % pro Sekunde liegt, zählen 50 %, und von dem, was über 5 % pro Sekunde liegt, zählen 25 %. Der Bonus einer vollen Reihe wird vorher eingerechnet, eine volle Reihe lohnt sich also weiterhin. Dasselbe gilt in Arena- und Ranked-Matches; ein Schiff, das allein in seinem Team ist, bekommt dort seine eigene Aura.

## Viele Exemplare eines Moduls {#many-copies}

Die Exemplare eines Moduls zählen bis **+20 %** voll (bei kritischer Trefferchance und Ausweichen: 20 Punkte). Gemeint ist die Summe aller Exemplare, nach Zellen, Formfaktor, vollen Reihen und Schmiede. Über +20 % bringt jedes weitere Exemplar immer weniger, und die Summe beträgt höchstens **+30 %**. Eine Senkung zählt nach ihrer Größe genauso: Die Senkung der Abklingzeit durch die Loop Engine geht nie über -30 % hinaus.

Zum Beispiel ergeben vier Plating Bars zusammen +40 % maximale Hülle, und dein Schiff bekommt +28,6 %. Egal wie viele du einbaust, die Summe geht nie über +30 % hinaus.

- Die Liste **Wirkungen** neben dem Raster zeigt die Zahl, die dein Schiff wirklich bekommt. Eine Zeile endet auf „(gedeckelt)“, wenn die Exemplare eines Moduls dahinter über +20 % liegen.
- Verschiedene Module addieren sich weiterhin. Schildkapazität ist der einzige Bonus, den zwei Module geben (Shield Block und Shield Pip); zusammen erreichen sie fast +60 %.
- Flux Cell und Regen Coil geben eine Menge Flux und werden deshalb an der Basis des Schiffs gemessen: 100 Flux plus ein Bonus des Schiffstyps (ein Wraith hat 125) bei der Flux Cell, 2 Flux pro Sekunde bei der Regen Coil. Bis +20 % dieser Basis zählt voll, die Summe beträgt höchstens +30 % davon; was die Attribute deines Piloten dazugeben, kommt obendrauf. Eine einzelne Flux Cell auf einem Wraith (+40 Flux) zählt schon nur als +33,7 Flux.
- Die Aura Bar gibt eine eigene Rate; diese Regel betrifft sie nicht.

## Volle Reihen {#full-rows}

Eine Reihe ist **voll**, wenn jede ihrer Zellen, Felsen ausgenommen, von einem Modul bedeckt ist. Ein geschlossenes Siegel in der Reihe verhindert, dass sie voll ist.

- Eine volle Reihe gibt jedem Modul darin **+10 %**.
- Sind alle Module der vollen Reihe von einer Art, gibt sie stattdessen **+20 %**.
- Eine volle Reihe, in der ein Fels liegt, gibt nur die **Hälfte** davon: **+5 %**, oder **+10 %**, wenn alle ihre Module von einer Art sind. Ein Fels oder mehrere: es ist dieselbe Hälfte.
- Ein Modul, das in mehreren vollen Reihen liegt, bekommt den besten Bonus davon, einmal.

Der Plating Bar von oben gibt in einer vollen Reihe aus Hüllenmodulen ohne Fels 12 % maximale Hülle. In einer vollen Reihe mit Fels sind es 11 %.

## Spielstil {#play-style}

Das Raster benennt den Spielstil deines Schiffs nach den Arten der Module darin. Es zählt die Art, die die meisten Zellen bedeckt. Eine zweite Art zählt mit, wenn sie mindestens halb so viele bedeckt. Es ist nur ein Name und ändert keine Zahl.

| Arten | Spielstil |
| :--- | :--- |
| Hülle | Bollwerk |
| Waffe | Angreifer |
| Antrieb | Pfadfinder |
| Relais | Sanitäter |
| Hülle und Waffe | Vorhut |
| Hülle und Antrieb | Ramme |
| Hülle und Relais | Wächter |
| Waffe und Antrieb | Plünderer |
| Waffe und Relais | Batterie |
| Antrieb und Relais | Rettungsleine |

## Siegel {#seals}

Eine versiegelte Zelle lässt sich nicht mit einem Schiffslevel öffnen. Ein Siegel öffnet sich nur für den Schiffstyp, den du geflogen bist, als du es verdient hast. Jeder Typ braucht also seinen eigenen Lauf.

- **Gruppensiegel** öffnen sich, wenn du Stufe 3 eines [Dungeons](/03-Mechanics/Dungeons.md) innerhalb des Zeitlimits (165 Minuten) abschließt und [für diesen Abschluss bezahlt wirst](/03-Mechanics/Dungeons.md#who-is-paid). Ein Abschluss, der dir nichts zahlt, etwa eine zweite Stufe 3 am selben UTC-Tag, öffnet nichts. Die Siegel öffnen sich für den Schiffstyp, den du im Dungeon-Durchlauf am längsten geflogen bist, und alle Gruppensiegel dieses Schiffstyps öffnen sich zusammen.
- **Clansiegel** öffnen sich, wenn ein [Clan-Wächter](/wiki/03-Mechanics/Clans.md#clan-wardens) zerstört wird und du mindestens 0,1 % des Schadens verursacht hast. Alle Clansiegel des Schiffstyps öffnen sich zusammen.

Eine offene Siegelzelle wird wie jede andere offene Zelle genutzt. Sie bleibt offen, wenn du deinen Clan verlässt.

## Der Wipe {#the-wipe}

Der [Wipe](/wiki/03-Mechanics/Wipe-Timeline.md) behält deine Schiffs-EP, die geöffneten Zellen, deine Siegel und jedes Modul, ob im Raster oder im Inventar.
