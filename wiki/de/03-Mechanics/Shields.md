<!-- wiki-i18n source: ac0b49af3a6d25a4 -->
<!-- wiki-i18n title: Schilde -->
# Schildmechanik {#shield-mechanics}

Schilde absorbieren den Großteil des eingehenden Schadens und schützen die Hülle deines Schiffs vor direktem Schaden.

## Schildberechnungen {#shield-calculations}

Die endgültigen Schildwerte deines Schiffs werden so berechnet:

\[\text{Endgültige Schildkapazität} = \text{Gesamte Grundkapazität} \times (1,0 + \text{Gesamter Schildbonus in Prozent})\]
\[\text{Endgültige Schildaufladerate} = \text{Gesamte Grundaufladung} \times (1,0 + \text{Gesamter Schildbonus in Prozent})\]

### 1. Slot-Wirkungsgrad & abnehmender Ertrag {#1-slot-efficiency-diminishing-returns}

Ähnlich wie bei Triebwerken werden ausgerüstete Schilde (und Hybridgeneratoren) mit den besten zuerst gereiht und dem Wirkungsgrad ihres Slots (Kern: 100 %, Support: 75 %, Hilfs: 50 %, der Slot einer Drohne: 100 %, wie ein Kern-Slot) sowie einer Kurve des abnehmenden Ertrags nach ihrem Rang unterworfen. Ein Schild wird nach dem gereiht, was von ihm zählt: seine Kapazität mal der Anteil seines Slots. Die Aufladung hat ihre eigene Reihenfolge (ihr Wert mal der Anteil des Slots), und die **vier besten** Schildboni zählen. Ein Schild auf einer deiner [Drohnen](/wiki/03-Mechanics/Drones.md) wird mit den eigenen Schilden des Schiffs eingereiht:

- **1. bis 4. Schild**: **100 %** (1,0) Grenzeffizienz.
- **5. Schild**: **85 %** (0,85) Grenzeffizienz.
- **6. Schild**: **70 %** (0,70) Grenzeffizienz.
- **7. Schild**: **55 %** (0,55) Grenzeffizienz.
- **Ab dem 8. Schild**: **50 %** (0,50) Grenzeffizienz. (Bis Version 0.4.7 waren es 25 %, wie bei den Triebwerken; Triebwerke behalten 25 %, siehe [Tempo](/wiki/03-Mechanics/Speed.md).)

**Mehr Ausrüstung senkt deinen Schild nie.** Ein Schild oder eine Schildzelle, die du hinzufügst, senkt nie deine Schildkapazität oder deine Aufladung: Jede Zahl wird mit dem Besten zuerst gereiht, nach dem, was zählt, also nimmt ein neues Teil den Platz ein, den es verdient. Die Absorption ist der Durchschnitt deiner Schilde, daher senkt sie ein neuer Schild, der schwächer ist als dein Durchschnitt; eine Zelle nie.

**Der Hangar zeigt es.** Ein Schild, ein Triebwerk oder ein Adaptiver Kern, der nicht mit seiner vollen Stärke zählt, trägt auf seinem Slot eine kleine Prozentangabe (zum Beispiel `64%`: das 5. Schild mit 85 % in einem Support-Slot mit 75 %); beim Darüberfahren siehst du die Aufschlüsselung. Fährst du über die Kacheln Schilde und Tempo der Kampfwerte, siehst du deine Gegenstände nach Rang und was ein weiterer zählen würde. Das Fenster Schiff im Flug zeigt dieselben Listen, wenn du über seine Schildleiste und das Tempo fährst.

### 2. Schildabsorption (Schadensaufteilung) {#2-shield-absorbance-damage-split-}

Absorption ist der Anteil jedes Treffers, den deine Schilde nehmen; der Rest geht direkt an die Trefferpunkte (HP).
- **Pro Schild**: die Absorption eines Schilds plus die Absorption der Schildzellen, die darin eingesetzt sind. Ein Schild allein hat **45 bis 55 %** (Light 45 %, Basic 50 %, Heavy 55 %); Zellen fügen je 3 bis 12 Punkte hinzu (Capacity Shield Cell I bis IV +3 %, +4 %, +5 %, +6 %; Absorption Shield Cell I bis IV +6 %, +8 %, +10 %, +12 %).
- **Durchschnittliche Absorption**: Die Absorption deines Schiffs ist der einfache Durchschnitt über die Schilde in Kern-, Support- und Hilfs-Slots und auf deinen Drohnen. Adaptive Kerne haben keine eigene Absorption und zählen im Durchschnitt nicht mit (Zellen in einem adaptiven Kern fügen nur Kapazität und Aufladung hinzu). Ohne ausgerüsteten Schild liegt deine Absorption bei 0 %: Die Hülle nimmt jeden Treffer, und die Schildpunkte aus Zellen in einem adaptiven Kern bleiben ungenutzt, rüste also nebenbei einen Schild aus.
- **Ab Werk sind höchstens 91 % möglich**: der beste Schild mit den besten Zellen, ein Heavy Shield Core mit drei Absorption Shield Cell IV in jedem Slot. Schwächere Schilde dazwischen senken den Durchschnitt. Weder ein Buff aus dem Saison-Shop noch ein Schmiede-Buff ist Teil dieser Zahl.
- **Beispiel**: Ein Basic Shield Core (50 %) mit zwei Absorption Shield Cell I ergibt 62 %; kommt ein Light Shield Core (45 %) hinzu, liegt der Durchschnitt bei 53,5 %.
- **Der Wert ist nicht auf 100 % begrenzt.** Er gibt an, was die Schilde von einem Treffer nehmen würden, bevor die *Schilddurchdringung* des Angreifers abgezogen wird, ein Schiff kann also mehr als einen ganzen Treffer tragen: 112 % nehmen immer noch einen ganzen Treffer von einem Angreifer mit bis zu 12 % Durchdringung.

#### Schilddurchdringung {#shield-penetration}

Manche Angriffe haben eine **Schilddurchdringung**: Punkte, die für diesen Treffer von deiner Absorption abgezogen werden. Der Anteil, den deine Schilde nehmen, ist

\[\text{Schildanteil} = \text{Begrenzen}(\text{Absorption} - \text{Durchdringung};\ 0;\ 100\%)\]

- Die Schilde nehmen höchstens `round(damage x share)` des Treffers; die Hülle nimmt den Rest. Ein Schild, der für seinen Anteil zu niedrig ist, gibt die Differenz an die HP weiter, und stehen die Schilde auf 0, trifft der gesamte Schaden direkt die HP.
- **Woher die Durchdringung kommt**: die *Schilddurchdringung* einer direkten Rakete (Lancet I 10 %, Lancet II 25 %, Lancet III 35 %, Rivet I 5 %, Rivet II 25 %, Rivet III 35 %, N.I.K.E. 35 %; Flächenschaden hat keine, siehe [Raketen](/wiki/06-Items/Rockets.md)) und die der Lasermunition (Ultra Core 5 %, Experimental Fusion Core 10 %; siehe [Laser & Munition](/wiki/06-Items/Lasers.md)). Aliens haben keine, ebenso wenig die Munition x1 und x2. Ein Lasertreffer nimmt außerdem die Penetration Amps der Laser des Schützen (+5,6 % bis +24 % pro Slot, Stufen I bis V, der Mittelwert über seine Laser) und die Durchdringung einer Drohnenformation (Gemini +12 %; die Stiletto gibt nur einer direkten Rakete +25 %); eine direkte Rakete addiert die der Formation zu ihrer eigenen. **Nichts begrenzt die Summe**: Die Schilde fangen die Absorption abzüglich all dessen ab, bis hinunter zu nichts vom Treffer ([so setzt sich ein Lasertreffer zusammen](/wiki/06-Items/Lasers.md#shield-penetration-of-a-laser-hit)).
- **Beispiele**: 91 % Absorption gegen eine Lancet III (35 %): Die Schilde nehmen 56 % des Treffers, die Hülle 44 %. 100 % dagegen: 65 % und 35 %. 112 % gegen 12 % Durchdringung: der ganze Treffer. 45 % (ein Light Shield Core allein) gegen 35 %: 10 % auf den Schild, der Rest auf die Hülle. Eine Rakete allein durchdringt keinen Kern vollständig, aber eine Lancet III mit einer Stiletto (35 % + 25 % = 60 %) lässt einem Light Shield Core allein (45 %) nichts vom Treffer, und der beste Laser (82 %) ebenso: Gegen diesen Laser nimmt der beste Schild (91 %) 9 % des Treffers und die Hülle 91 %.
- Aliens haben keinen Absorptionswert: Sie teilen jeden Treffer 85 % / 15 % auf, abzüglich der Durchdringung des Treffers. Die Kreaturen der Deep Void sind die Ausnahme: Sie teilen jeden Treffer 95 % / 5 % auf.
- Der Schaden einer Siphon Battery geht allein vom Schild ab: Absorption und Durchdringung spielen dabei keine Rolle.

**Wo die Schilde nichts nehmen.** Eine Durchdringung in Höhe der Absorption oder darüber lässt den Schilden nichts vom Treffer: Die Hülle nimmt alles. Die Tabelle zeigt, was die Schilde von einem Treffer des besten Lasers (82 %; ein Antimatter Battery statt des Experimental Fusion Core ergibt 92 % bei x3 Schaden) und der besten direkten Rakete (eine Lancet III oder eine Rivet III mit einer Stiletto, 60 %) nehmen:

| Schild | Absorption | Schilde nehmen, bester Laser (82 %) | Schilde nehmen, beste direkte Rakete (60 %) |
| :--- | ---: | ---: | ---: |
| Light Shield Core | 45 % | 0 % | 0 % |
| Basic Shield Core | 50 % | 0 % | 0 % |
| Heavy Shield Core | 55 % | 0 % | 0 % |
| Der beste Schild ab Werk | 91 % | 9 % | 31 % |
| Ein Schild mit 100 % | 100 % | 18 % | 40 % |
| Ein Schild mit 120 % | 120 % | 38 % | 60 % |

#### 100 % erreichen und überschreiten {#reaching-and-passing-100-}

- **Ab Werk**: höchstens 91 % (siehe oben).
- **Schildabsorptions-Boost**: ein dauerhafter Buff aus dem Saison-Shop, mit Wipe-Punkten gekauft, **+0,1 Punkte pro Level, höchstens +10 Punkte** (100 Level, je 25 WP). Er fügt der Absorption deines Schiffs feste Punkte hinzu, auf jedem Schiff mit Schild gleich: 91 % werden mit 4 Leveln (100 WP) zu 91,4 %, und die 45 % eines Light Shield Core werden mit 12 Leveln (300 WP) zu 46,2 %. Ein Schiff ohne ausgerüsteten Schild bleibt bei 0 %. Die 100 Level kosten 2.500 WP, ein Ziel für mehrere Wipes: Die Quellen für Wipe-Punkte (die Abschuss-Meilensteine, die Missionen und die fünf Dormant-Knowledge-Forschungen) zahlen bis zu 1.105 WP pro Wipe und beginnen bei jedem Wipe von vorn, dein Rang bringt beim Wipe 5 bis 400 dazu, und 1.105 kaufen 44 Level, +4,4 Punkte. Siehe [Saison & Wipe-Punkte](/wiki/03-Mechanics/Wipe-Timeline.md#cross-season-progression-permanent-buffs-).
- **Schmiede**: Schilde und Schildzellen können einen **Absorptions**-Buff würfeln, der den Wert multipliziert: +5 % auf einen Schild mit 55 % sind +2,75 Punkte. Ein voll geschmiedetes bestes Set der Stufe Aufgestiegen (Kern und drei Zellen, jeder Buff am oberen Rand gewürfelt, +15 %) bringt bis zu 13,65 Punkte, im Durchschnitt etwa 11 (siehe [Die Schmiede](/wiki/06-Items/Forge.md)).
- **Absorber T**: Dieses Modul aus dem [Modulraum](/wiki/03-Mechanics/Module-Bay.md) multipliziert die Absorption der Schilde, bevor feste Punkte dazukommen: +5,6 % auf einen Schild mit 50 % sind +2,8 Punkte. Mehrere zählen bis +20 % voll und höchstens mit +30 %. In den Zahlen unter **Zusammen** ist es nicht enthalten.
- **Field Theory**: Die Pilot-Forschung Field Theory I, II und III ([Forschung](/wiki/03-Mechanics/Research.md#pilot-technologies)) fügt der Absorption all deiner Schiffe **+4, +7 und +10 Punkte** hinzu, insgesamt und nicht jede Stufe obendrauf, für Credits, Thulium und Dark Matter. Wie der Buff des Saison-Shops sind es feste Punkte auf jedem Schiff mit Schild, und sie bleiben über den Wipe hinweg erhalten.
- **Schildtechnik**: Die [Pilotenfertigkeit](/wiki/03-Mechanics/Pilot-Skills.md#the-stats) fügt der Absorption, die dein Schiff aus allem Obigen hat, auf Stufe 100 bis zu **+5 Punkte** hinzu, ohne Obergrenze für die Summe: Ein Schiff mit 119 % kommt auf 124 %, und ein Schiff ohne ausgerüsteten Schild bleibt bei 0 %. In den Zahlen unter **Zusammen** ist sie nicht enthalten.
- **Zusammen**: 91 % ab Werk, +4,4 Punkte Buff (die 1.105 Wipe-Punkte eines Wipes), bis zu +13,65 Punkte aus Schmiede-Buffs und +10 Punkte aus Field Theory III ergeben nach einem Wipe höchstens **119,05 %** auf einem schlichten Schiff, also ohne [Design](/wiki/03-Mechanics/Ship-Designs.md) und ohne [Formation](/wiki/03-Mechanics/Formations.md); mit allen 100 Leveln des Buffs (+10 Punkte, 2.500 WP) wären es 124,65 %. Ein Design mit +10 % Schildabsorption (Paragon BUCKY, Wraith ATARAXIS) oder +15 % (Ironclad DUMA) und die Formation Rampart (+17 %) wirken als Faktor auf die Absorption der Schilde, noch bevor die festen Punkte von Buff und Field Theory hinzukommen; dasselbe Schiff mit der DUMA und der Rampart erreicht daher nach einem Wipe **155,21 %** (160,81 % mit allen 100 Leveln), mit einem Design mit +10 % 149,1 % (154,7 %). Jedes der drei überschreitet 100 % für sich allein: der Buff am Limit und Field Theory III ergeben 101 %, ein voll gewürfeltes Set der Stufe Aufgestiegen 104,65 %; ein Set der Stufe Aufgestiegen zusammen mit Field Theory III erreicht 109 bis 115 %, und die Level des Buffs kommen noch obendrauf. Alle diese Werte zählen nur die Quellen der Wipe-Punkte, nicht die 5 bis 400 Wipe-Punkte, die dein Rang beim Wipe zahlt und die weitere Level des Buffs kaufen.

### Schild-Boosts: Kapazität, Absorption, Aufladung {#shield-boosts-capacity-absorbance-recharge}

Jeder Schild-Boost erhöht einen der drei Werte und steht im Fenster Booster unter seiner eigenen Art:

- **Kapazität** (maximale Schildpunkte): Shield Wall Booster I und II und der dauerhafte Schildkapazitäts-Boost.
- **Absorption** (der Anteil eines Treffers, den deine Schilde nehmen): der dauerhafte Schildabsorptions-Boost (+0,1 Punkte pro Level, höchstens +10 Punkte) und die Pilotenfertigkeit Schildtechnik (bis zu +5 Punkte).
- **Aufladung** (pro Sekunde wiederhergestellte Schildpunkte): der Shield Regen Booster und die Pilotenfertigkeit Schildtechnik (bis zu +50 % auf Stufe 100).

Die Zahlen stehen unter [Booster](/wiki/06-Items/Boosters.md).

---

## Passive Schildregeneration {#shield-passive-regeneration}

Schilde regenerieren sich mit der Zeit passiv, damit du kampfbereit bleibst.

- **Regenerationsschritt**: Liegen die Schilde unter der maximalen Kapazität, stellen sie pro Sekunde so viele Schildpunkte wieder her, wie deine Aufladerate beträgt.
- **Kampfunterbrechung (15 s Verzögerung)**: Die Regeneration endet, sobald du Schaden nimmst, und setzt erst nach **15 Sekunden** ohne Schaden wieder ein. Die Drohnenformationen Adamant und Redoubt ([Drohnenformationen](/wiki/03-Mechanics/Formations.md)) sind die Ausnahme: Sie geben jede Sekunde Schild zurück, auch im Kampf.
