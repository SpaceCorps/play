<!-- wiki-i18n source: 4e7b40985e42ef48 -->
<!-- wiki-i18n title: Fähigkeiten -->
# Aktive Schiffsfähigkeiten {#active-ship-abilities}

Fähigkeiten sind die Schaltflächen, die du in der Hitze des Gefechts drückst: ein Schild, der zurückkommt, ein Geschwindigkeitsschub, um außer Reichweite zu kommen, eine Reparatur, wenn deine Hülle fast aufgebraucht ist. Sie kommen von einem Gegenstand, den du in die **Fähigkeits-Slots** deines Schiffs einsetzt: einem **Schild, einem Triebwerk oder einer Repair Drone**. Je besser dieser Gegenstand ist, desto besser ist die Fähigkeit. Sie sind für den Moment gemacht, in dem du sie brauchst, nicht dafür, sie jedes Mal zu drücken, sobald die Abklingzeit vorbei ist: Jede läuft zehn bis fünfzehn Sekunden und ruht dann eineinhalb bis zwei Minuten. Einige [Schiffsdesigns](/wiki/03-Mechanics/Ship-Designs.md) haben eine weitere, eigene: siehe [Schiffsfähigkeiten](#ship-abilities).

Ein neuer Pilot beginnt mit einer: Die **Repair Drone I** der Startausrüstung steckt bereits im Fähigkeits-Slot der Protos, also ist die Schaltfläche Emergency Repair (`E`, standardmäßig) von der ersten Minute an da. Eine zweite Repair Drone I aus dem Paket sitzt in einem Extra-Slot: Sie repariert die Hülle langsam von allein und ist keine Fähigkeit (siehe [Extras](/wiki/06-Items/Extras.md#repair-drones)).

![The Afterburner](../../img/wiki-img/shots/afterburner.jpg)
![Emergency Repair: repair drones beam the hull](../../img/wiki-img/shots/emergency-repair.jpg)
![Shield Surge: a bubble of shield around the ship and its drones](../../img/wiki-img/shots/surge.jpg)

## Fähigkeits-Slots {#ability-slots}

Jedes Schiff hat im Hangar eine feste Anzahl an Fähigkeits-Slots:

- **Protos** (Startschiff): 1 Slot
- **Kitefin**: 1 Slot
- **Ostirion**: 2 Slots
- **Nomad**: 2 Slots
- **Paragon**: 3 Slots
- **Storm**: 3 Slots
- **Ironclad**: 4 Slots
- **Wraith**: 3 Slots

Ein Fähigkeits-Slot nimmt einen **Schild**, ein **Triebwerk** oder eine **Repair Drone** auf, und jedes davon erzeugt seine eigene Fähigkeit. Ziehe den Gegenstand auf den Slot. Konfiguration 1 und Konfiguration 2 haben jeweils eigene Slots. Im Hangar legt ein Klick auf einen Schild, ein Triebwerk oder eine Repair Drone sie in ihren gewohnten Slot, und in den ersten freien Fähigkeits-Slot, wenn ihre gewohnten Slots (die Generator-Slots, bei einer Repair Drone die Extras) alle belegt sind.

- **Schildzellen und Schubdüsen passen nicht in einen Fähigkeits-Slot.** Sie sind Module für Schilde, Triebwerke und adaptive Kerne.
- **Ein Gegenstand in einem Fähigkeits-Slot bringt sonst nichts.** Er gibt weder Schildkapazität, Aufladung, Absorption noch Tempo, und auch die Verlangsamung, die ein Schild sonst mit sich bringt, entfällt. Derselbe Heavy Shield Core sitzt entweder in einem Generator-Slot und liefert in jedem Moment seinen Schild, oder in einem Fähigkeits-Slot für seinen Surge. Du entscheidest.
- Ein Schild oder Triebwerk, das Schildzellen oder Schubdüsen enthält, gibt sie an dein Inventar zurück, wenn du es auf einen Fähigkeits-Slot ziehst.
- Eine Repair Drone in einem Fähigkeits-Slot erzeugt Emergency Repair und repariert die Hülle nicht von selbst. Die langsame Drohne (**REP**) braucht eine Repair Drone in einem Extra-Slot.

## Mehrere Module einer Art {#several-modules-of-one-kind}

Du kannst **mehrere Schilde, Triebwerke oder Repair Drones** in die Fähigkeits-Slots einer Konfiguration einsetzen. Sie bleiben eine Fähigkeit, eine Schaltfläche und eine Abklingzeit, aber eine stärkere:

- **Das Modul mit dem schlechtesten Rang bestimmt die Basis.** Sein Rang legt Stärke und Abklingzeit fest. Ein Heavy Shield Core neben einem Light Shield Core verhält sich wie zwei Module von Rang I: Ein besseres zweites Modul bringt den Bonus, aber nie eine bessere Stärke oder eine kürzere Abklingzeit.
- **Jedes weitere Modul fügt 50 % der Basis hinzu**, addiert, nicht multipliziert. Triebwerke verlängern die **Dauer** des Afterburners: 15 s, mit zwei Triebwerken 22,5 s, mit drei 30 s, mit vier 37,5 s (Tempobonus und Abklingzeit ändern sich nicht). Schilde lassen den Shield Surge **mehr wiederherstellen**, und Repair Drones lassen Emergency Repair **mehr heilen**, in denselben zehn Sekunden: 100 %, 150 %, 200 % und 250 % des Gesamtwerts bei einem, zwei, drei und vier Modulen.
- **Die zusätzlichen Module kosten Slots.** Ein Schiff mit drei Fähigkeits-Slots kann drei von einer Art haben, oder je eines, oder zwei und eines; die Ironclad mit vier kann vier von einer Art haben oder zwei von einer Art und je eines der beiden anderen. Eine Protos oder eine Kitefin hat nur einen Slot und kann nicht stapeln; eine Ostirion oder eine Nomad kann zwei von einer Art haben.
- Gleiche Ränge sind einfach dieser Rang. Von zwei Modulen desselben Rangs bestimmt das mit der schwächeren Verzauberung die Basis.

## Die drei Fähigkeiten {#the-three-abilities}

### Shield Surge (Schilde), Taste `Q` (standardmäßig) {#shield-surge-shields-key-q}

Zehn Sekunden lang wird der Schild deines Schiffs **repariert**: Der Surge stellt einen Anteil deines maximalen Schilds gleichmäßig wieder her, bis zum Maximum und nie darüber. Er ist keine Barriere und ändert nicht, wie Treffer aufgeteilt werden; er bringt Schild zurück, und was er zurückgebracht hat, bleibt. Er endet nicht, wenn du getroffen wirst (die normale Aufladung wartet nach einem Treffer 15 Sekunden; der Surge nicht). Ein Schiff mit vollem Schild hat wenig davon: Drücke ihn also, wenn der Schild schwindet. Der Gesamtwert ist nie kleiner als 60 % der eigenen Kapazität des Shield Core, daher bekommt auch ein Schiff mit wenig Schild eine echte Reparatur (bis zu seinem Maximum).

- Wird innerhalb des Schutzes einer Schutzzone und auf einem Schiff ganz ohne Schild abgelehnt, damit ein Fehlklick den Surge nicht vergeudet.
- Raketen mit Schilddurchdringung umgehen die Schilde weiterhin teilweise, wie sie es schon immer taten.

### Afterburner (Triebwerke), Taste `W` (standardmäßig) {#afterburner-engines-key-w}

Dein Endtempo wird für die Dauer mit dem Bonus des Rangs multipliziert. Er ändert nichts an Wenden, Anvisieren oder erlittenem Schaden: Er macht aus Zeit Strecke. Nutze ihn, um einen Kampf zu verlassen, um den Stationsring oder Portalring zu erreichen oder um ein fliehendes Ziel einzuholen. Er funktioniert überall, auch in Schutzzonen. Mehr Triebwerke verlängern ihn, machen ihn aber nicht schneller.

### Emergency Repair (Repair Drones), Taste `E` (standardmäßig) {#emergency-repair-repair-drones-key-e}

Heilt einen Anteil deiner **maximalen Hülle gleichmäßig über zehn Sekunden**, nie über das Maximum. Treffer unterbrechen sie nicht: Es ist eine Notfallfähigkeit, und sie wirkt unter Beschuss, in der Strahlung des Schwarzen Lochs, unter einer Tarnung und innerhalb eines EMP-Fensters. Sie endet, wenn die Zeit um ist oder wenn dein Schiff zerstört wird. Sie berührt deinen Schild nicht, zählt nicht als Treffer und lässt die langsame REP-Reparatur, wie sie war. Bei voller Hülle wird sie abgelehnt.

## Schiffsfähigkeiten {#ship-abilities}

Zehn der vierzehn [Schiffsdesigns](/wiki/03-Mechanics/Ship-Designs.md) haben eine Fähigkeit, die zum Design gehört, nicht zu einem Gegenstand. Sie braucht **keinen Fähigkeits-Slot** und nichts Eingebautes: Sie ist da, solange du das Design fliegst. Sie hat eine eigene Schaltfläche, die vierte in der Spalte der Aktionsleiste, und ihre Taste ist `F` (standardmäßig) (in den Einstellungen änderbar). Sie hat eine eigene Abklingzeit, die wie bei den anderen bleibt: Konfiguration wechseln, springen und ausloggen setzen sie nicht zurück, und ein zerstörtes Schiff beginnt den nächsten Flug mit allen Fähigkeiten bereit.

| Fähigkeit | Design | Was sie tut | Dauer | Abklingzeit |
| :--- | :--- | :--- | ---: | ---: |
| **Blink** | Storm NOTSUM, Ironclad TITANIC, Protosaur | Tempo 2.500 in Richtung deines Bewegungsbefehls | 1 s | 120 s |
| **Chameleon** | Storm RECON, Protosaur | Unsichtbar für jeden anderen Piloten, auch auf der Minikarte | bis sie bricht | 60 s |
| **Target** | Storm RECON | Ein ausgewähltes feindliches Schiff in deiner Laserreichweite erleidet 20 % mehr Schaden | 5 s | 60 s |
| **Slow** | Storm RECON | Ein ausgewähltes feindliches Schiff in deiner Laserreichweite fliegt 60 % langsamer | 4 s | 60 s |
| **Focus Fire** | Ironclad DUMA | Feindliche Schiffe im Umkreis von 1.000 Einheiten müssen dich angreifen | 5 s | 60 s |
| **Venom** | Wraith RAPTOR | 125.000 Schaden direkt auf die Hülle eines Ziels | 30 s | 120 s |
| **Diminisher** | Wraith BILLY | Du erleidest 75 % weniger Schaden und teilst 25 % weniger aus | 25 s | 120 s |
| **Heal Pod** | Storm BRATAN, Wraith MENATI | Eine Kapsel heilt befreundete Schiffe im Umkreis von 600 Einheiten um 20.000 + 2 % ihrer maximalen Hülle pro Sekunde | 5 s | 120 s |
| **Shield Buff** | Wraith ATARAXIS | Deine Schildkapazität verdoppelt sich und regeneriert pro Sekunde 2 % ihres Maximums | 10 s | 120 s |
| **Heal Pod** | Miyuki (I–V) | Dieselbe Kapsel, aber sie bleibt länger; ab Miyuki III heilt sie 30.000 + 3 % der maximalen Hülle pro Sekunde | 7,5 s | 120 s |
| **Channel Heal** | Miyuki (II–V) | Verbindet dich mit einem Schiff, das du im Umkreis von 1.200 Einheiten ausgewählt hast: Es erhält 50.000 Hülle pro Sekunde und du 10.000 (ab Miyuki IV erhält es 75.000) | 5 s | 120 s (100 s ab Miyuki IV) |
| **Channel Shield** | Miyuki (III-V) | Verbindet dich mit einem Schiff, das du im Umkreis von 1.200 Einheiten ausgewählt hast: Es erhält 150.000 Schild pro Sekunde und du 30.000, und jedes der beiden Schiffe bekommt zusätzlich 3 % (Miyuki III), 4 % (IV) oder 5 % (V) seines eigenen maximalen Schilds pro Sekunde | 5 s | 120 s (80 s ab Miyuki V) |
| **Revive** | Miyuki (I–V) | Holt das liegen gebliebene Schiff eines Freundes im Umkreis von 600 Einheiten zurück: 10 Sekunden in Reichweite bleiben, und es kehrt dort, wo es zerstört wurde, mit 30 % seiner Hülle und ohne Schild zurück | 10 s | 120 s |

- **Blink.** 1 Sekunde lang beträgt dein Tempo 2.500, in Richtung deines Bewegungsbefehls. Du hältst an, wo der Befehl endet, und der Rand der Karte hält dich ebenfalls an. Danach ruht sie 120 Sekunden.
- **Chameleon.** Du verschwindest: Kein anderer Pilot sieht dich, weder auf der Karte noch auf der Minikarte, und niemand kann dich erfassen. Dein eigener Konzern sieht dich weiter, als Geist. Ein EMP kann sie nicht brechen. Sie endet, wenn du irgendeinen Schaden nimmst, eine Lasersalve abfeuerst, eine Rakete startest, Target oder Slow einsetzt oder eine Kiste einsammelst, oder wenn du die Schaltfläche erneut drückst; ihre 60 Sekunden beginnen, wenn sie endet, egal wie. Du kannst sie nicht innerhalb von 10 Sekunden nach einem Schuss oder Treffer starten, nicht im Ring einer Schutzzone und nicht, solange ein Cloaking CPU an ist. Eine Schutzzone beendet sie nicht, und ein Portalsprung auch nicht: Die Tarnung geht mit dir durch das Tor. Wenn dein eigener Angriff sie beendet, erhältst du 3 Sekunden lang einen **Ambush**: 25 % mehr Schaden und 25 % mehr Tempo. Die Pilotenfertigkeit Tarnung verkürzt auch seine Wartezeit, wie die der Cloaking CPU.
- **Target.** Erfasse oder wähle ein feindliches Schiff in deiner Laserreichweite aus und drücke: 5 Sekunden lang erleidet es 20 % mehr Schaden von allen, die Wirkung der Marking Rocket, und die Schiffe ringsum sehen die Markierung. Es wirkt auf Piloten anderer Konzerne und auf Aliens, nicht auf deine Gruppe oder deinen Konzern, nicht auf ein Schiff, das eine Schutzzone schützt, und nicht dort, wo eine Laserzielerfassung abgelehnt wird (das Peace Protocol, ein Sektor ohne PvP); in einer Schutzzone wird es abgelehnt. Es zählt als Angriff: Es beendet deine Tarnung, sodass ein Chameleon, das Target einsetzt, seinen Ambush bekommt. Danach ruht es 60 Sekunden.
- **Slow.** Dasselbe, 4 Sekunden lang: Das Tempo des Schiffs sinkt um 60 %, die Wirkung der Freeze Rocket, und es ruht 60 Sekunden.
- **Focus Fire.** 5 Sekunden lang muss jeder feindliche Pilot und Alien im Umkreis von 1.000 Einheiten dich angreifen: Die Zielerfassung eines Piloten wird auf dich gesetzt und lässt sich nicht ändern, ein Alien wendet sich dir zu. Piloten deiner Gruppe und deines Konzerns, Schiffe im Schutz einer Schutzzone und getarnte Schiffe bleiben unberührt, und sie wird in einer Schutzzone oder ohne Feind in Reichweite abgelehnt. Sie können weiter fliegen, wohin sie wollen.
- **Venom.** Erfasse ein Ziel in Reichweite deiner Laser und drücke: 125.000 Schaden gehen über 30 Sekunden gleichmäßig direkt auf seine Hülle, und sein Schild nimmt keinen Anteil. Sie wirkt auf Piloten anderer Konzerne und auf Aliens gleichermaßen, nicht auf deine Gruppe oder deinen Konzern, nicht auf ein Schiff, das eine Schutzzone schützt, und nicht dort, wo eine Laser-Zielerfassung abgelehnt wird (das Friedensprotokoll, ein Sektor ohne PvP). Ein Schiff trägt jeweils ein Venom. Jeder Tick zählt als Treffer, das Ziel kann sich also bis zum Ende nicht in einer Schutzzone verstecken. Reparatur, ein Heal Pod und ein Diminisher auf dem Ziel mindern sie, sie endet, wenn das Ziel oder du stirbst, und der Abschuss und seine Punkte gehören dir.
- **Diminisher.** 25 Sekunden lang wird jeder Treffer, den du nimmst, auf ein Viertel gekürzt, bevor dein Schild seinen Anteil nimmt, sodass Schild und Hülle je ein Viertel verlieren, und jeder Treffer, den du austeilst, auf drei Viertel: Laser, direkte Raketen und Explosionen. Ein zweiter Druck bewirkt nichts, solange sie läuft.
- **Heal Pod.** Eine Kapsel fällt dort, wo du bist, und bleibt 5 Sekunden. Sie heilt jedes befreundete Schiff im Umkreis von 600 Einheiten pro Sekunde um 20.000 plus 2 % von dessen maximaler Hülle: dich, deine Gruppe und deinen Konzern, niemanden sonst, und nie über das Maximum. Die Heilung kommt mit jedem Server-Tick ein Stück an, nicht einmal pro Sekunde, sodass ein Schiff sie genau so lange erhält, wie es in Reichweite bleibt. Nichts kann die Kapsel erfassen oder beschießen, und sie heilt weiter, wenn du stirbst. Die Kapsel der Miyuki bleibt 7,5 Sekunden; ab Miyuki III heilt sie pro Sekunde 30.000 plus 3 %. Jeder Sekundenbruchteil, um den Taktik eine Kapsel verlängert, heilt ebenfalls.
- **Shield Buff.** 10 Sekunden lang ist deine Schildkapazität verdoppelt, und der Schild, den du hast, verdoppelt sich mit, und der Schild regeneriert pro Sekunde 2 % des verdoppelten Maximums. Wenn sie endet, geht die Kapazität zurück und der Schild mit ihr, mit gleichem Anteil, sie heilt dich also nie: Sie ist Platz zum Einstecken. Auf einem Schiff ohne Schild wird sie abgelehnt.
- **Channel Heal.** Wähle ein Schiff im Umkreis von 1.200 Einheiten aus und drücke (einen Freund, aber auch einen feindlichen Piloten oder Alien: Die Verbindung heilt, wen immer sie verbindet, also wähle mit Bedacht; der Boss eines Dungeons oder eines Solo-Gates lässt sich nicht verbinden): Eine Verbindung verknüpft dich 5 Sekunden lang mit ihm. Sie heilt dieses Schiff um 50.000 Hülle pro Sekunde und dich um 10.000, beide gleichzeitig und nie über das Maximum. Gezahlt wird mit jedem Server-Tick, nicht einmal pro Sekunde: Eine durch Taktik verlängerte oder vorzeitig abgebrochene Verbindung hat genau so lange geheilt, wie sie bestand. Ab Miyuki IV erhält das andere Schiff 75.000, und die Wartezeit beträgt 100 Sekunden; deine eigenen 10.000 bleiben. Deine Heilung macht beide Heilungen stärker, und die Heilung eines Feindes bringt dir keine Heilungs-XP. Die Verbindung endet, wenn ihre Zeit um ist, wenn eines der Schiffe zerstört wird oder die Karte verlässt, wenn ihr mehr als 1.200 Einheiten voneinander entfernt seid oder wenn ein EMP eines der Schiffe trifft; was geheilt wurde, bleibt.
- **Channel Shield.** Dieselbe Verbindung mit Schild: 150.000 Schild pro Sekunde für das andere Schiff und 30.000 für dich, 5 Sekunden lang, und obendrauf stellt jedes der beiden Schiffe pro Sekunde einen Teil seines eigenen maximalen Schilds wieder her: 3 % bei der Miyuki III, 4 % bei IV und 5 % bei V, sodass eine 5-sekündige Verbindung der Miyuki V zusätzlich zu den Punkten insgesamt 25 % jedes Maximums auffüllt. Punkte und Anteil kommen mit jedem Server-Tick an, wie die Hülle beim Channel Heal. Nie über den maximalen Schild. Bei der Miyuki V ruht sie 80 statt 120 Sekunden. Deine Heilung macht auch ihre Punkte und ihren Anteil stärker, und sie endet auf dieselben Arten.
- **Revive.** Wird ein Pilot deiner Gruppe oder deines Konzerns zerstört, bleibt sein Schiff 30 Sekunden lang als liegen gebliebenes Schiff auf der Karte: Du siehst es mit seinem Namen und den verbleibenden Sekunden, sonst niemand, und nichts kann es beschießen oder erfassen. Klicke es an, um es zu wählen (drückst du ohne Wahl, wird das nächste genommen), und drücke das Revive im Umkreis von 600 Einheiten; dann bleib 10 Sekunden in diesem Umkreis. Ein Treffer auf dich, ein EMP, das Verlassen der Reichweite, deine eigene Zerstörung oder das Ablaufen der 30 Sekunden unterbricht es; ein unterbrochenes Revive ruht nur 3 Sekunden. Gelingt es, ist der Pilot wieder dort, wo er starb, mit 30 % seiner Hülle, ohne Schild und mit dem Schutz eines Respawns, und das Revive ruht ab diesem Moment 120 Sekunden. Es zahlt weder Erfahrung noch Ehre, deine Fertigkeit Heilung wirkt nicht darauf, und ein Pilot, der einen Respawn wählt, gibt es auf. Es wirkt auf jeder Karte außer in einem Solo-Gate: In einem Clan-Dungeon ist der Pilot wieder im Lauf, ohne dass ein Wiedereintritt gezählt wird, und in der [Deep Void](/wiki/03-Mechanics/Deep-Void.md) bleibt er dort, wo er starb, und niemand zahlt die Überquerung erneut (wen niemand wiederbelebt, landet wie bisher an seiner Basis). Es wirkt nur für Piloten, deren Spiel aktuell ist.

Die **Miyuki** ist ein Unterstützungsschiff, kein Design, und trägt bis zu vier davon: ihren Heal Pod auf `F` (standardmäßig), ein Channel Heal ab Stufe II auf `D`, ein Channel Shield ab Stufe III auf `S` und auf jeder Stufe das Revive, immer als letzte Schaltfläche: auf `D` auf Stufe I, auf `S` auf Stufe II und ab Stufe III auf der Minustaste `-`. Die Schaltflächen der zweiten und der weiteren stehen in einer eigenen Spalte links von der ersten, jede mit eigener Abklingzeit. Eine Verbindung braucht das ausgewählte Schiff, wenn du drückst; das Spiel wählt keines für dich. Die **Storm RECON** trägt drei: ihr Chameleon auf `F` sowie Target und Slow in einer eigenen Spalte; sie brauchen ein ausgewähltes oder erfasstes feindliches Schiff.

Ein **EMP**, der in deiner Nähe zündet, sperrt die Schaltfläche für 5 Sekunden: Ein Druck wird abgelehnt, und keine Abklingzeit beginnt. Eine Fähigkeit, die schon läuft, läuft weiter, und ein Chameleon bleibt unsichtbar. Die anderen Piloten sehen diese Fähigkeiten auch: einen Streifen hinter einem Blink, einen roten Ring und Linien zu den Schiffen, die ein Focus Fire zwingt, ein Chameleon nur als Geist für den eigenen Konzern. Ein EMP, der dich oder das Schiff trifft, mit dem du verbunden bist, unterbricht auch eine Verbindung.

## Ränge {#ranks}

Die Stärke einer Fähigkeit ist ein **Anteil an einem Wert deines eigenen Schiffs** (maximaler Schild, Tempo, maximale Hülle), sie wächst also mit dem Schiff. Der Rang kommt vom Gegenstand: Ein besseres Modell gibt eine bessere Fähigkeit. Ein verzauberter Gegenstand fügt seinen Verzauberungsbonus zur Stärke hinzu, höchstens 15 %. Die Tabelle gilt für ein Modul; der Stapel steht darunter.

<!-- abilities:begin -->
<!-- Generated from server/Resources/AbilityConfig.json and the items' stats by scripts/abilities-wiki.sh: don't edit by hand. -->

| Fähigkeit | Rang | Gegenstand | Stärke (ein Modul) | Dauer | Abklingzeit | Flux | Aktiv |
| :--- | :---: | :--- | :--- | --: | --: | --: | --: |
| **Shield Surge** | I | Light Shield Core | stellt 18 % deines maximalen Schilds wieder her | 10 s | 120 s | 38 | 8,3 % |
| **Shield Surge** | II | Basic Shield Core | stellt 36 % deines maximalen Schilds wieder her | 10 s | 105 s | 38 | 9,5 % |
| **Shield Surge** | III | Heavy Shield Core, Void Aegis Core | stellt 60 % deines maximalen Schilds wieder her | 10 s | 90 s | 38 | 11,1 % |
| **Afterburner** | I | Engine I | +20 % Tempo | 15 s | 120 s | 28 | 12,5 % |
| **Afterburner** | II | Engine II | +30 % Tempo | 15 s | 105 s | 28 | 14,3 % |
| **Afterburner** | III | Engine III | +40 % Tempo | 15 s | 90 s | 28 | 16,7 % |
| **Afterburner** | IV | Engine IV | +50 % Tempo | 15 s | 90 s | 28 | 16,7 % |
| **Emergency Repair** | I | Repair Drone I | heilt 12 % deiner maximalen Hülle | 10 s | 120 s | 38 | 8,3 % |
| **Emergency Repair** | II | Repair Drone II | heilt 15 % deiner maximalen Hülle | 10 s | 105 s | 38 | 9,5 % |
| **Emergency Repair** | III | Repair Drone III | heilt 19,2 % deiner maximalen Hülle | 10 s | 90 s | 38 | 11,1 % |
| **Emergency Repair** | IV | Repair Drone IV | heilt 24 % deiner maximalen Hülle | 10 s | 75 s | 38 | 13,3 % |
| **Emergency Repair** | V | Repair Drone V | heilt 28,8 % deiner maximalen Hülle | 10 s | 60 s | 38 | 16,7 % |

Mehrere Module einer Art in einer Konfiguration: Das mit dem niedrigsten Rang bestimmt Stärke und Abklingzeit wie oben, jedes weitere fügt 50 % davon hinzu.

| Module einer Art | Afterburner hält | Shield Surge stellt wieder her | Emergency Repair heilt |
| :---: | --: | --: | --: |
| 1 | 15 s | 100 % | 100 % |
| 2 | 22,5 s | 150 % | 150 % |
| 3 | 30 s | 200 % | 200 % |
| 4 | 37,5 s | 250 % | 250 % |

<!-- abilities:end -->

Das Engine II und die Schilde und Triebwerke von Rang III (der Heavy Shield Core, Engine III) werden nicht verkauft: Du stellst sie in der [Montage](/wiki/06-Items/Overview.md#upgrading-modules) aus einem Engine I, einem Basic Shield Core und einem Engine II her, mit Thulium, Beute und Platten (4 Velkonite Reinforced Plates für das Engine II, 4 Dark Matter Plates und eine Ancient Control Unit für die anderen: [Dark Matter und Dark Matter Plates](/wiki/03-Mechanics/Dark-Matter.md)). Emergency Repair hat einen vierten Rang, die Repair Drone IV.

## Abklingzeiten und Grenzen {#cooldowns-and-limits}

- **Die Abklingzeit beginnt, wenn du die Fähigkeit drückst**, und schließt ihre Dauer ein. Ein Surge von 10 Sekunden mit 90 Sekunden Abklingzeit ist also höchstens 11 % der Zeit aktiv und nach seinem Ende 80 Sekunden lang nicht verfügbar. Mehrere Module verkürzen sie nicht (es zählt die des Moduls mit dem schlechtesten Rang); selbst drei Afterburner sind höchstens 33 % der Zeit aktiv.
- **Abklingzeiten gehören dir, nicht dem Gegenstand.** Konfiguration wechseln, den Gegenstand tauschen, in einen anderen Sektor springen und sich ausloggen setzen sie nicht zurück. Ein zerstörtes Schiff beginnt den nächsten Flug mit allen Fähigkeiten bereit.
- **Jede Fähigkeit hat ihre eigene Abklingzeit.** Wenn du eine einsetzt, sperrt das die anderen nicht.
- **Ein laufender Effekt behält die Werte, mit denen er gestartet ist.** Den Gegenstand abzulegen oder die Konfiguration zu wechseln ändert oder beendet ihn nicht. Auch ein Sprung oder ein erneutes Verbinden beendet ihn nicht; Ausloggen schon, und seine Abklingzeit bleibt.
- Andere Piloten sehen die Timer deiner Fähigkeiten auf der Karte, wie schon immer: Ein verbrauchter Surge verrät ihnen, dass die nächsten Minuten offen sind.

## Pilotenfertigkeiten {#pilot-skills}

Vier deiner [Pilotenfertigkeiten](/wiki/03-Mechanics/Pilot-Skills.md) verändern, wie Fähigkeiten laufen, auch die `F` (standardmäßig)-Fähigkeit des Designs deines Schiffs:

- **Reflexe** lassen Abklingzeiten schneller ablaufen, mit jeder Stufe etwas mehr. Eine Abklingzeit beginnt weiterhin, wenn du drückst, und schließt die Dauer der Fähigkeit ein.
- **Taktik** lässt eine Fähigkeit länger wirken. Ein Shield Surge oder eine Emergency Repair gibt über die längere Zeit dieselben Punkte pro Sekunde, stellt also insgesamt mehr wieder her, und ein Afterburner läuft länger. Die Abklingzeit wächst dadurch nicht, die Wartezeit nach dem Ende der Fähigkeit wird also kürzer.
- **Sabotage** verstärkt Gifte, etwa das Venom eines Wraith RAPTOR, in Schaden und Dauer, zusätzlich zur Taktik.
- **Heilung** macht die Heilungen deiner eigenen Ausrüstung stärker: eine Emergency Repair, eine Repair Drone in einem Extra-Slot (REP) und jede Heilung des Heal Pod, den du abwirfst (ein Heal Pod behält die Stufe, die deine Heilung beim Abwurf hatte). Sie multipliziert sich mit der Taktik, die eine Emergency Repair und einen Heal Pod länger wirken lässt (ein Heal Pod steht bis zu einem Fünftel länger und heilt während dieser ganzen Zeit): mit beiden auf Stufe 100 heilt eine Emergency Repair oder ein Heal Pod insgesamt 56 % mehr. Die Support Rocket heilt immer dieselbe feste Menge. Ein Channel Heal oder Channel Shield, den du öffnest, wirkt für beide Schiffe um diesen Faktor stärker (beim Channel Shield gilt das auch für den Anteil am maximalen Schild). Auf der Miyuki verkürzt Heilung außerdem die Wartezeit von Heal Pod, Channel Heal und Channel Shield: auf Stufe 100 um 10 %, in gerader Linie ab Stufe 1. Der Heal Pod jedes anderen Schiffs behält seine volle Wartezeit.

Die Werte jeder Stufe stehen in der Tabelle der [Pilotenfertigkeiten](/wiki/03-Mechanics/Pilot-Skills.md#the-stats).

## Tasten und Schaltflächen {#keys-and-buttons}

Standardmäßig: `Q` Shield Surge, `W` Afterburner, `E` Emergency Repair und `F` die Fähigkeit des Designs deines Schiffs; eine Miyuki hat zusätzlich `D` Channel Heal, `S` Channel Shield und als letzte das Revive (auf `D` oder `S`, solange sie weniger Schaltflächen hat, und ab Stufe III auf der Minustaste `-`; alle in den Einstellungen anpassbar). Jede Schaltfläche erscheint neben der Aktionsleiste nur, wenn deine Konfiguration diese Fähigkeit hat (die Schaltflächen der Fähigkeiten deines Schiffs, wenn das Schiff, das du fliegst, sie hat), daher ist das `E` eines neuen Piloten von der ersten Minute an da. Der Ring um ihr Symbol zeigt, wo die Fähigkeit gerade steht: ganz in der Farbe der Fähigkeit, wenn sie bereit ist, mit den verbleibenden Sekunden leerlaufend, solange sie läuft (auch bei Emergency Repair, jetzt, da sie über zehn Sekunden heilt), und sich wieder füllend, während die Abklingzeit läuft, mit den verbleibenden Sekunden in der Mitte. Ein Stapel mehrerer Module trägt sein Zeichen (`x2`, `x3`) in der Ecke der Schaltfläche. Die Schaltfläche von Emergency Repair ist abgedunkelt, solange deine Hülle voll ist, und die von Shield Surge auf einem Schiff ganz ohne Schild. Zeige auf eine Schaltfläche, um die Werte auf deinem Schiff zu sehen, den Stapel eingerechnet (zum Beispiel *Afterburner II x2: +30 % Tempo für 22,5 s*), und, während ein Surge oder eine Reparatur läuft, wie viel sie pro Sekunde gibt und wie viel noch aussteht.

## Im Hangar {#in-the-hangar}

Ziehe einen Schild, ein Triebwerk oder eine Repair Drone auf einen Fähigkeits-Slot, oder klicke in deinem Inventar mit der rechten Maustaste auf den Gegenstand, um ihn in den ersten freien Slot zu setzen. Ein zweiter und ein dritter Gegenstand derselben Art kommen in die nächsten freien Slots und stapeln sich. Name und Rang der Fähigkeit stehen unter jedem belegten Slot, zusammen mit dem Stapelzeichen und den Werten aller seiner Module (*Afterburner II x2*, *x2 · 22,5 s*; bei einer Repair Drone II auf einer Wraith *+81.000 Hülle*), und wenn du auf einen Slot zeigst, siehst du, was er auf deinem Schiff wert ist, den Stapel eingerechnet, und welches Modul des Stapels den Rang bestimmt. Jedes Modul einer Art zeigt dieselbe Fähigkeit, weil sie eine sind. Zeigst du anderswo auf den Gegenstand, siehst du die Fähigkeit mit den Anteilen deines eigenen Schiffs und einem Satz dazu, was ein weiteres Modul bringt.

## Was alle sehen {#what-everyone-sees}

Ein Shield Surge ist eine Blase um das Schiff, solange er läuft; sie flackert in seinen letzten zwei Sekunden und zieht sich zusammen, wenn er endet. Die Schildbalken (deiner im Schiffsfenster, der eines Ziels im Zielfenster) füllen sich einfach, während der Surge Schild zurückbringt, und der Balken pulsiert leicht, solange noch Platz dafür ist. Ein Afterburner lässt die Triebwerke heißer brennen, solange er läuft, 15, 22,5, 30 oder 37,5 Sekunden, und schickt beim Start einen Ring vom Schiff aus, bei einem Stapel breiter. Eine Emergency Repair schickt beim Start einen grünen Impuls aus, hüllt dann für ihre zehn Sekunden die Hülle in ein sanftes grünes Leuchten, aus dem ein paar Pluszeichen aufsteigen, blendet die Hülle, die sie jede Sekunde heilt, als schwebende Zahl über deinem eigenen Schiff ein und endet mit einem letzten Aufblitzen. Während sie läuft, umkreisen kleine Reparaturdrohnen das Schiff und bessern es aus: eine bei einer Repair Drone I, zwei bei einer II, drei bei einer III oder IV und eine mehr für jede weitere Repair Drone in einem Stapel (nie mehr als drei). Sie verlassen die Hülle, richten sanfte grüne Strahlen auf deren Platten, schicken ab Stufe II Impulse an den Strahlen entlang und fliegen zum Andocken zurück, wenn die zehn Sekunden um sind; ein Shield Surge hat bis zu zwei blaue Drohnen in seiner Blase. Jeder Pilot auf der Karte sieht alle drei Fähigkeiten, auch die Drohnen (auf dem Schiff eines anderen Piloten kleiner und auf den niedrigeren Grafikeinstellungen weniger, wobei Niedrig Strahlen und Leuchten ohne Drohnenmodelle zeigt, und ein Strahl, der mit jedem Rang der Drohne etwas breiter wird), ein verbrauchter Surge ist also ebenso ein Signal an den Feind wie an dich. Die Drohnen machen drei leise Geräusche für sich, weit leiser als der Glockenton der Reparatur: ein sanftes Blip, wenn sie die Hülle verlassen, eines beim Andocken und einen schwachen Ton unter ihren Strahlen, solange sie arbeiten (die Drohnen eines Surge etwas höher); du hörst sie von Schiffen auf deinem Bildschirm, höchstens ein paar gleichzeitig, und die Lautstärke der Soundeffekte regelt sie herunter. Mit eingeschaltetem *Bewegung reduzieren* bleibt das Leuchten gleichmäßig, die Pluszeichen entfallen, das letzte Aufblitzen wird zu einem Ausblenden, und die Drohnen bleiben mit einem gleichmäßigen Strahl neben dem Schiff geparkt (die Geräusche bleiben). Eine Repair Drone in einem Extra-Slot (REP) zeichnet ihre Drohnen ebenfalls, solange sie die Hülle repariert: eine für eine Repair Drone I, zwei für eine II, drei für eine III oder IV, sie kreisen um das Schiff und bestrahlen es, und jeder Pilot auf der Karte sieht sie. Sie fliegen zurück und docken an, wenn die Reparatur endet. Schaltest du sie mit REP ein, erklingt außerdem ein sanfter Reparaturimpuls, etwas tiefer und leiser als der der Emergency Repair, und wie eine Emergency Repair blendet sie die Hülle, die sie jede Sekunde heilt, als schwebende Zahl über deinem eigenen Schiff ein.

## Was sich geändert hat {#what-changed}

Vor dem Update 0.4.3 nahmen die Fähigkeits-Slots Schildzellen (Schildregeneration) und Schubdüsen (Tempo-Boost) auf. Schildzellen und Schubdüsen, die in Fähigkeits-Slots saßen, gingen beim Update des Spiels zurück in dein Inventar, und du behältst sie: Sie sind weiterhin Module für Schilde, Triebwerke und adaptive Kerne. Seitdem gibt der Shield Surge keine Überschild-Barriere mehr, sondern repariert deinen Schild über zehn Sekunden, Emergency Repair heilt über zehn Sekunden statt auf einmal, und du kannst mehrere Module einer Art einsetzen, für einen längeren Afterburner, einen größeren Surge oder eine größere Reparatur. Seit dem Update 0.5.0 gibt der Afterburner +20 %, +30 % und +40 % Tempo für 15 Sekunden (Rang I, II und III); vorher waren es +30 %, +45 % und +60 % für 10 Sekunden: dieselbe gewonnene Strecke, auf mehr Zeit verteilt. Die Abklingzeiten haben sich nicht geändert, und ein Stapel Triebwerke hält jetzt mit zwei 22,5 Sekunden und mit drei 30.
