<!-- wiki-i18n source: 74bb4fdfd85c5479 -->
<!-- wiki-i18n title: Solo-Tore -->
# Solo-Tore {#solo-gates}

<!-- wiki-search: solo gates; solo gate; gate; gates; galaxy gates; rift; rifts; alpha rift; beta breach; gamma foundry; delta siege; omega vault; chrono gate; chrono-gate; materializer; energy materializer; scan; spin; gate part; gate parts; guarantee; pity; consolation; wave; waves; nuke wave; skip; boss; lives; resume; abandon; speedrun; no death; challenge; achievement; thulium cap; davidski's nightmare; nightmare; evil davidski; angry davidski; evil ships; golden ships; solo-tore; solo-tor; galaxietore; torteil; torteile; energie-materialisator; scan; garantie; welle; wellen; leben; fortsetzen; aufgeben; ohne tod; herausforderung; erfolg; thulium-obergrenze; evil-schiffe; goldene schiffe; wütender davidski -->

Die **Solo-Tore** sind fünf Tore der Galaxietore, die du allein fliegst: **Alpha Rift**, **Beta Breach**, **Gamma Foundry**, **Delta Siege** und **Omega Vault**. Jedes ist eine leere Arena für sich, in der Wellen von Aliens nacheinander auf dich zukommen und am Ende ein Boss wartet. **Davidski's Nightmare** ist ein sechstes Tor, abgesetzt von diesen fünf: Seine Wellen sind keine Aliens, sondern **Evil-Schiffe**, Schiffe des Spiels, die gegen dich fliegen, und es ist das teuerste Tor zum Bauen. Du baust ein Tor mit seinen **Teilen**, die du findest, indem du den Energie-Materialisator mit Thulium scannst, und ein Abschluss zahlt Credits, Thulium, Erfahrung, Ehre, Erz, Platten und Munition.

Ein Solo-Tor ist kein [Clan-Dungeon](/wiki/03-Mechanics/Dungeons.md). Ein Dungeon ist ein Labyrinth, das ein Clan für eine Gruppe öffnet, mit einem Kriegsherrn an seinem Ende; ein Solo-Tor ist eine Arena, in der nur du bist und in die niemand sonst mit dir hineinkann. Beide haben getrennte Regeln, Auszahlungen und Grenzen. Die Seite Galaxietore hat auch das **Chrono-Gate**, das kein Ort zum Fliegen ist, sondern das Tor, das für den Wipe deinen [Transport-Cache](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-) öffnet: Seine Teile werden mit denselben Scans gefunden.

## Auf einen Blick {#at-a-glance}

<!-- solo-glance:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

- **Tore**: 7: das Chrono-Gate und 6 Solo-Tore, Alpha Rift, Beta Breach, Gamma Foundry, Delta Siege, Omega Vault und Davidski's Nightmare
- **Scan**: 100 Thulium pro Scan und 1, 5, 10, 100 oder 1.000 Scans auf einmal
- **Chance auf ein Teil**: 13 % pro Scan, in jeder Kategorie, die du scannst. Das Teil gehört zu einem der Tore dieser Kategorie, alle gleich wahrscheinlich: Das Chrono-Gate allein bekommt alles, Alpha Rift, Beta Breach und Gamma Foundry bekommen je 4,33 % und Delta Siege und Omega Vault je 6,5 %. Ist das Chrono-Gate komplett, gibt es in seiner Kategorie nichts mehr zu scannen
- **Garantie**: Nach 24 Scans in Folge ohne Teil steigt die Chance mit jedem Scan, und nach 47 findet der nächste Scan immer eines. Ein Teil eines beliebigen Tors beginnt die Zählung von vorn
- **Leben**: 3 pro Versuch; jeder Tod kostet eines
- **Countdown**: 5 s vor jeder Welle, auch vor der ersten und vor der des Bosses. Eine Welle hat keinen Timer und ein Lauf auch nicht
- **Arena**: Freier Raum von 8.000 × 6.000 Einheiten ohne Felsen, und du bist allein darin. Eine Welt hat 16 davon, und wenn alle belegt sind, kannst du nicht hinein
- **Aliens gleichzeitig**: Höchstens 60 einer Welle leben gleichzeitig, und 250 in einer optionalen Welle. Die übrigen warten auf Platz
- **Bosse**: Ein Boss kann 3 s lang nicht verletzt werden, wenn er die Phase wechselt
- **Thulium-Obergrenze**: Ein Tor zahlt höchstens 50 % des Thuliums zurück, das du für Scans ausgegeben hast. Der Rest wird gekappt, und das Ergebnis sagt, wie viel

<!-- solo-glance:end -->

## Torteile finden {#finding-gate-parts}

Öffne die Seite **Galaxietore** und scanne mit dem Energie-Materialisator. Jeder Scan wird in Thulium bezahlt und findet höchstens ein Teil. Wähle zuerst eine **Kategorie**: das **Chrono-Gate**, **Alpha–Gamma** (Alpha Rift, Beta Breach und Gamma Foundry), **Delta–Omega** (Delta Siege und Omega Vault) oder **Davidski's Nightmare**, das eine eigene Kategorie hat. Die Chance auf ein Teil ist in jeder Kategorie gleich, und das Teil gehört zu einem der Tore der gewählten Kategorie, alle gleich wahrscheinlich. Du brauchst eine Anzahl Teile eines Tors, um es zu bauen, und die Teile gehören dir, bis du sie einsetzt. Ein Scan ohne Teil ist nicht verloren: Er zahlt eine Belohnung ([unten](#a-spin-without-a-part)). Jeder Scan wird berechnet. Ist das Chrono-Gate komplett, ist sein Eintrag gesperrt, weil es darin nichts mehr zu finden gibt, und die beiden anderen Kategorien behalten ihre Chance, ein Teil eines Solo-Tors kostet also mit oder ohne es dasselbe.

Die Tabelle gibt die Kosten jedes Tors in Teilen und was sie im Schnitt **mit der Garantie** kosten, wenn du die Kategorie scannst, in der das Tor liegt (ein Scan ist eine Lotterie, ein glücklicher Pilot zahlt also weniger und ein unglücklicher mehr, bis zur längsten Reihe von Scans, die die Garantie zulässt).

<!-- solo-parts:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Tor | Teile bis zum Abschluss | Chance auf ein Teil pro Scan | Scans im Schnitt | Thulium im Schnitt |
| :--- | ---: | ---: | ---: | ---: |
| **Chrono-Gate** | 13 | 13 % | 99 | 9.851 |
| **Alpha Rift** | 14 | 4,33 % | 318 | 31.825 |
| **Beta Breach** | 33 | 4,33 % | 750 | 75.016 |
| **Gamma Foundry** | 68 | 4,33 % | 1.546 | 154.579 |
| **Delta Siege** | 96 | 6,5 % | 1.455 | 145.486 |
| **Omega Vault** | 119 | 6,5 % | 1.803 | 180.343 |
| **Davidski's Nightmare** | 238 | 13 % | 1.803 | 180.343 |

<!-- solo-parts:end -->

Die Teile des Chrono-Gates fallen beim Wipe auf null zurück, und du findest sie jede Saison neu. **Die Teile der Solo-Tore bleiben**, ebenso der Zähler der Garantie und die Aufzeichnung dessen, was du für Scans ausgegeben hast und was die Tore zurückgezahlt haben; der Wipe nimmt nichts davon ([Tore und der Wipe](#gates-and-the-wipe)).

### Ein Scan ohne Teil {#a-spin-without-a-part}

Die meisten Scans finden kein Teil. Jeder von ihnen zahlt eine Belohnung, gewählt nach den Chancen unten: Laser-Munition des zweiten Multiplikators oder besser, einen Raketenstapel der zweiten oder dritten Stufe und hin und wieder einen [Spezialgegenstand](/wiki/06-Items/Special-Items.md) oder einen [Container](/wiki/06-Items/Containers.md). Eine Belohnung, die nicht gegeben werden kann (zum Beispiel, weil die Spezialgegenstände oder die Container abgeschaltet sind), wird mit demselben Wurf zu einem Stapel Munition oder Raketen, ein Scan zahlt also nie weniger als seine Tabelle. Die Belohnung ist deutlich weniger wert, als der Scan kostet: Die Tore sind eine Thulium-Senke.

<!-- solo-prizes:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Belohnung | Chance pro Scan |
| :--- | ---: |
| Ein Container: Chroma Archive | 0,01 % |
| Ein Spezialgegenstand: Magic Hammer | 0,2 % |
| Ein Spezialgegenstand: Schematics | 0,2 % |
| Ein Spezialgegenstand: Philosopher's Stone | 0,2 % |
| Ein Spezialgegenstand: Forger's Seal | 0,2 % |
| Ein Spezialgegenstand: Workforce Contract | 0,2 % |
| Ein Spezialgegenstand: Tinkerer's Badge | 0,1 % |
| Laser-Munition: Advanced Plasma ×75 | 12,88 % |
| Laser-Munition: Antimatter Battery I ×62 | 8,59 % |
| Laser-Munition: Ultra Core ×40 | 8,59 % |
| Laser-Munition: Antimatter Battery II ×29 | 4,29 % |
| Laser-Munition: Dark Matter Ammo I ×31 | 4,29 % |
| Laser-Munition: Experimental Fusion Core ×17 | 2,15 % |
| Laser-Munition: Dark Matter Ammo II ×17 | 2,15 % |
| Raketen: Lancet II ×4 | 8,59 % |
| Raketen: Rivet II ×4 | 8,59 % |
| Raketen: Ember II ×4 | 8,59 % |
| Raketen: Scatter II ×4 | 8,59 % |
| Raketen: Lancet III ×1 | 2,15 % |
| Raketen: Rivet III ×1 | 2,15 % |
| Raketen: Ember III ×1 | 2,15 % |
| Raketen: Scatter III ×1 | 2,15 % |

<!-- solo-prizes:end -->

## Hineingehen {#going-in}

Du **baust** ein Tor auf der Seite Galaxietore und **springst** durch sein Portal hinein. Das Bauen geht von der Station aus, mit angedocktem Schiff, und auch im Flug: Das **Galaxietore-Fenster**, das die Tore-Schaltfläche der Werkzeugleiste öffnet, scannt, baut und wählt das Ziel wie die Seite. Es braucht:

- die Teile des Tors: Sie werden **einmal beim Bauen** genommen, und ein abgelehntes Bauen nimmt nichts;
- das Tor selbst noch nicht gebaut: Du kannst **jedes** Tor zugleich gebaut haben, mit je einem Portal, und du spielst eines nach dem anderen; ein gebautes Tor wird durch sein Portal betreten oder aufgegeben, bevor du es noch einmal baust;
- den Heimserver (ein Tor wird nur auf dem Heimserver gebaut: Auf einem regionalen Server kehrst du zuerst zur Basis zurück).

Das gebaute Tor steht in deinem **Heimatsektor** (`M-1`, `T-1` oder `G-1`, je nach deinem Konzern) als ein nach ihm benanntes Portal, und die Seite Galaxietore sagt dir, wo es steht. **Drücke auf Spielen, fliege zum Portal und springe** hindurch wie durch jedes Portal. Ein Rift in deiner Welt muss frei sein, wenn du hineingehst: Jede Welt hat eine Anzahl davon, und wenn alle belegt sind, wartest du. Du siehst nur **deine eigenen** Tore: Die Portale der Tore anderer Piloten im selben Sektor werden dir nicht angezeigt. Du kannst **alle fünf Tore gleichzeitig gebaut haben**, jedes mit einem eigenen Portal, und du spielst eines nach dem anderen: **Solange du in einer Arena bist, steht keines deiner Portale**; sie kommen wieder, wenn du draußen bist.

**Auf den regionalen Servern (Singapore, US East).** Ein gebautes Tor wird auch dort gespielt. Das Portal deines Tors steht auf einem regionalen Server wie auf dem Heimserver in deinem Heimatsektor, und du wirst bei der Ankunft darauf hingewiesen. **Springe hindurch, und du gehst in eine Arena dieses Servers**, mit dessen Latenz statt der des Heimservers. Ein regionaler Server hat nur **zwei Arenen pro Welt**, der Heimserver dagegen weit mehr: Sind beide belegt, wartest du, wie du auf dem Heimserver auf einen freien Rift wartest. Der Heimserver bleibt der einzige Ort, der deinen Lauf, deine Teile und deine Auszahlung führt: Die Auszahlung erreicht dein Konto, sobald der Heimserver den Lauf gezählt hat, wenige Sekunden nach seinem Ende, und das **Guthaben in deinem Flugfenster zieht beim Andocken nach**. In deinen nächsten Lauf gehst du erst, wenn der letzte gezählt ist. Einen Lauf, den du in der Arena verlässt, betrittst du wieder durch das Portal; willst du ihn aufgeben, tust du das in der Arena oder an der Station. Ist die Arena eines regionalen Servers ausgeschaltet, bringt dich sein Portal stattdessen zum Heimserver zurück, wo du wie oben in dein Tor gelangst. Was sonst auf einem Regionalserver funktioniert, steht unter [Server](/wiki/03-Mechanics/Servers.md).

Du landest allein in der Mitte einer leeren Arena. Niemand kann dich darin angreifen, und die Jump CPU und die Base CPU funktionieren nicht.

## Wie ein Lauf abläuft {#how-a-run-goes}

1. **Vor jeder Welle kommt ein Countdown**, auch vor der ersten und vor der des Bosses. Eine Welle hat keinen Timer und der Lauf auch nicht: Er dauert so lange, wie du brauchst.
2. **Eine Welle** erscheint auf einem Ring um dich und fliegt auf dich zu, im Tempo des Tors. Nur so viele von ihr leben gleichzeitig, und die übrigen warten auf Platz. Sie endet, wenn ihr letztes Alien tot ist.
3. **Dein Fortschritt wird nach jeder Welle gespeichert.** Wenn du gehst, beginnt eine laufende Welle bei deiner Rückkehr wieder ganz von vorn.
4. **Eine optionale Welle** ist eine riesige Welle Seeker, und Delta Siege und Omega Vault haben je eine. Während ihres Countdowns kannst du sie überspringen: Sie gilt dann als erledigt und zahlt **nichts**. Kämpfst du sie, zahlen ihre Abschüsse wie die jeder Welle.
5. **Die letzte Welle ist der Boss.** Er wechselt die Phase, wenn seine Hülle fällt, und bei jedem Wechsel kann er einen Moment lang nicht verletzt werden. Stirbt der Boss, ist der Lauf abgeschlossen, und der Abschluss wird sofort ausgezahlt.

**Leben.** Ein Tod kostet ein Leben und schickt dich wie jeder andere Tod zu deiner Basis; der Lauf wartet auf dich, ohne dass eine Uhr läuft. Solange der Lauf offen ist und du außerhalb der Arena bist, steht **das Portal jedes Tors, das du gebaut hast, in deinem Heimatsektor**, und ein Sprung durch eines davon bringt dich wie **Fortsetzen** mit den Leben, die du noch hast, in der gespeicherten Welle wieder hinein; es verlangt keine neuen Teile. Ist dein letztes Leben weg, endet der Versuch, aber der Lauf bleibt bei der letzten abgeschlossenen Welle offen, und das erneute Hineingehen füllt deine Leben wieder auf. **Verlassen**, ein Abmelden oder ein Weltwechsel hält den Lauf an, ohne ein Leben zu kosten. Ein Neustart des Servers hält deinen Lauf ebenfalls offen. **Aufgeben** gibt den Lauf auf: Seine Teile sind weg, und die Aliens, die du getötet hast, werden so bezahlt, wie sie stehen. **Fortsetzen** geht nur mit einem fliegenden Schiff: Nach einem Tod wartet die Schaltfläche auf dem Ergebnisbildschirm, mit einer Zeile, die sagt warum, bis du wieder respawnt hast. Ein respawntes Schiff kehrt mit begrenzter Hülle zurück; liegt deine Hülle unter der Hälfte, warnt dich der Ergebnisbildschirm, und **Fortsetzen** bringt dich trotzdem so zurück, wie du bist. Die Reparaturschiffe an deiner Basis reparieren dich innerhalb ihrer Aura.

Jede Welt kämpft dasselbe Tor: Stärke und Auszahlung der Aliens hängen nicht von der Welt ab, in der du fliegst.

### Die Wellen {#the-waves}

Die Aliens sind die des Spiels (Seeker, Phantasm, Bulwark, Goombah und Crystalys), vom Tor härter oder weicher gemacht. Die Wellen von **Davidski's Nightmare** sind stattdessen **Evil-Schiffe**: eines für jede Hülle, die ein Pilot fliegen kann, im Farbkleid des Dormant-Schwarms. Die kleinen Hüllen kommen zuerst, und jede Welle bringt mehr davon und größere, bis zur letzten Welle vor dem Boss. Ein Evil-Schiff trägt, was das Schiff eines Piloten trägt: Laser, eine **Rakete**, die es alle paar Sekunden auf dich abfeuert, und eine **Reparaturdrohne**, die seine Hülle heilt, solange nichts auf sie trifft; ein Schiff, das du in Ruhe lässt, heilt sich also. Die geplante Zeit ist die, die das Tor für einen Piloten auf dem Startlevel der Lasertechnik vorsieht ([Pilotenfertigkeiten](/wiki/03-Mechanics/Pilot-Skills.md)); ein Pilot, der seine Lasertechnik gesteigert hat, ist früher fertig.

Manche Wellen bringen einen **Schwarm**: einen Boss-NPC des Spiels (Boss Seeker, Boss Phantasm, Boss Goombah oder Boss Crystalys) mit seinen Wächtern, die als eine Gruppe angreifen. Jedes Schiff eines Schwarms gehört zu seiner Welle, und die Welle endet, wenn das letzte davon tot ist. Sie zahlen wie die anderen Schiffe der Welle, mit den Werten aus [der Tabelle der Aliens](#the-aliens). **Ein Boss-NPC lässt seine Beute fallen wie in den Sektoren des Spiels**: Erz, Platten, Munition und Raketen (was jeder fallen lässt, steht auf [den Seiten der Schwärme](/wiki/05-Swarms/Swarms.md)). In einem Tor gibt es keine Kiste zum Aufsammeln: Die Beute kommt mit der Auszahlung, direkt in dein Inventar, und wie die Auszahlung nur einmal je Lauf. Seine Wächter lassen nichts fallen, im Tor wie in den Sektoren, und sie heilen ihren Boss weder noch kommen sie zurück. Die Tabelle unten sagt, welche Wellen jedes Tores einen Schwarm bringen.

<!-- solo-waves:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Tor | Wellen, die des Bosses eingeschlossen | Aliens in den Wellen | Boss-NPCs und Schwärme | Boss | Geplante Zeit |
| :--- | ---: | :--- | :--- | :--- | :--- |
| **Alpha Rift** | 10 | 44 Seeker, 140 Phantasm | Welle 5: 1 Seeker Swarm, 1 Phantasm Swarm | Enhanced Phantasm | 10 bis 15 min |
| **Beta Breach** | 14 | 64 Seeker, 158 Phantasm, 80 Bulwark, 20 Goombah | Welle 4: 2 Seeker Swarm; Welle 9: 1 Phantasm Swarm | Enhanced Bulwark | 15 bis 25 min |
| **Gamma Foundry** | 18 | 78 Phantasm, 117 Bulwark, 91 Goombah, 8 Crystalys | Welle 4: 1 Phantasm Swarm; Welle 9: 1 Goombah Swarm; Welle 14: 1 Goombah Swarm | Elite Crystalys | 25 bis 35 min |
| **Delta Siege** | 22 | 250 Seeker, 200 Phantasm, 141 Bulwark, 130 Goombah, 12 Crystalys | Welle 5: 2 Phantasm Swarm; Welle 10: 2 Goombah Swarm; Welle 15: 1 Goombah Swarm; Welle 20: 1 Crystalys Swarm | Siege Construct | 35 bis 45 min |
| **Omega Vault** | 26 | 250 Seeker, 236 Phantasm, 170 Bulwark, 174 Goombah, 25 Crystalys | Welle 6: 1 Goombah Swarm; Welle 11: 2 Goombah Swarm; Welle 16: 1 Crystalys Swarm; Welle 22: 1 Phantasm Swarm | Omega Guardian | 50 bis 60 min |
| **Davidski's Nightmare** | 13 | 50 Evil Protos, 66 Evil Kitefin, 31 Evil Ostirion, 19 Evil Nomad, 22 Evil Paragon, 7 Evil Storm, 8 Evil Wraith, 2 Evil Ironclad |  | Evil Davidski | 45 bis 60 min |

- **Delta Siege**: Welle 18 (250 Seeker) ist optional: Du kannst sie überspringen, solange ihr Countdown läuft, und sie zahlt nichts
- **Omega Vault**: Welle 17 (250 Seeker) ist optional: Du kannst sie überspringen, solange ihr Countdown läuft, und sie zahlt nichts; die Wellen 22 bis 24 sind Elite, mit ×1,5 Hülle, Schild und Schaden

<!-- solo-waves:end -->

### Die Bosse {#the-bosses}

Ein Boss ist das Schiff eines Aliens, vergrößert, mit einer eigenen Hülle, einem eigenen Schild und einer eigenen Salve, die keine Einstellung des Tors oder der Welt ändert. Eine Phase beginnt, wenn die Hülle des Bosses auf die Zahl in der Tabelle fällt: Sein Schild kann neu gesetzt werden, seine Salve oder sein gesamter Schaden ändern sich, und er kann eine Bewegung beginnen. Jede Bewegung wird angekündigt: Ein Kreis, ein Ring oder eine Markierung auf deinem Schiff zeigt einen Moment vor dem Einschlag, wohin es geht. Die Aliens, die ein Boss ruft, zahlen nichts und lassen nichts fallen. Eine Bewegung, die schon begonnen hat, wenn der Boss die Phase wechselt, wird nicht abgebrochen: Sie schlägt so ein, wie sie angekündigt wurde. Ein Kreis, ein Ring oder ein Meteor trifft dich auch unter einer Tarnung und im Fenster deines EMP, und eine Tarnung endet mit dem Treffer; nur der Schutz eines Respawns verschont dich.

**Evil Davidski**, der Boss von Davidski's Nightmare, fliegt Davidskis eigenen Ironclad in einem dunkleren Gold. Er feuert Dormant Lance ab, Lenkraketen, die dir über eine weite Strecke folgen, und kämpft mit Meteoren, einem Ring und Evil-Schiffen, die er ruft. Bei einem Drittel der Hülle wird er zum **WÜTENDEN DAVIDSKI**: Seine Melodie spielt, er schlägt härter zu, und um ihn erscheint ein **goldenes Schiff von jedem Schiff des Spiels**. Solange eines der goldenen Schiffe lebt, kann ihm gar nichts schaden: Deine Laser und Raketen können sich nicht auf ihn aufschalten, und nichts, was du tust, berührt seine Hülle oder seinen Schild; du kämpfst dich also zuerst durch sie hindurch. Wenn das letzte fällt, ist der Schutz für immer weg. Zu Beginn jeder Welle verhöhnt er dich aus einem eigenen Fenster. Ihn zu töten zählt als Abschuss von Davidski für die Missionen, die einen verlangen, in einem Tor wie in den Gefahrensektoren. Ein Spiel, das nicht auf dem neuesten Stand ist, zeigt das Tor nicht.

<!-- solo-bosses:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Boss | Tor | Hülle | Schild | Laser-Salve |
| :--- | :--- | ---: | ---: | ---: |
| **Enhanced Phantasm** | Alpha Rift | {{guide:vitals.hull@Enhanced Phantasm}} | {{guide:vitals.shield@Enhanced Phantasm}} | {{guide:vitals.dps*0.9007633587786259~1.099236641221374@Enhanced Phantasm}} |
| **Enhanced Bulwark** | Beta Breach | {{guide:vitals.hull@Enhanced Bulwark}} | {{guide:vitals.shield@Enhanced Bulwark}} | {{guide:vitals.dps*0.9019607843137255~1.0980392156862746@Enhanced Bulwark}} |
| **Elite Crystalys** | Gamma Foundry | {{guide:vitals.hull@Elite Crystalys}} | {{guide:vitals.shield@Elite Crystalys}} | {{guide:vitals.dps*0.896551724137931~1.103448275862069@Elite Crystalys}} |
| **Siege Construct** | Delta Siege | {{guide:vitals.hull@Siege Construct}} | {{guide:vitals.shield@Siege Construct}} | {{guide:vitals.dps*0.8974358974358975~1.1025641025641026@Siege Construct}} |
| **Omega Guardian** | Omega Vault | {{guide:vitals.hull@Omega Guardian}} | {{guide:vitals.shield@Omega Guardian}} | {{guide:vitals.dps*0.896551724137931~1.103448275862069@Omega Guardian}} |
| **Evil Davidski** | Davidski's Nightmare | {{guide:vitals.hull@Evil Davidski}} | {{guide:vitals.shield@Evil Davidski}} | {{guide:vitals.dps*0.896551724137931~1.103448275862069@Evil Davidski}} |

| Boss | Phase | Verbleibende Hülle | Was er tut |
| :--- | :--- | :--- | :--- |
| **Enhanced Phantasm** | Enhanced Phantasm | 100 % bis 66 % | Er schießt nur. |
|  | Reinforced | 66 % bis 33 % | Sein Schild wird auf ×1 des eigenen Schilds des Bosses gesetzt. Alle 10 min ruft er 4 Phantasm herbei, höchstens 4 davon am Leben; sie zahlen nichts und lassen nichts fallen. |
|  | Second attack | 33 % bis 0 % | Seine Salve ist ×1,3. Alle 30 s trifft eine Explosion von {{guide:behaviour.ability:phases.ringBlast@Enhanced Phantasm}} alles im Umkreis von 500 Einheiten um den Boss; der Ring zeigt 2 s vor dem Einschlag. |
| **Enhanced Bulwark** | Shielded | 100 % bis 66 % | Sein Schild wird auf ×4 des eigenen Schilds des Bosses gesetzt. |
|  | Rocket barrage | 66 % bis 33 % | Er feuert 4 Raketen Dormant Lance auf dich ab, je {{guide:behaviour.ability:phases.rocketBarrage@Enhanced Bulwark}}, eine alle 0,5 s, in einer Salve alle 30 s. |
|  | Second attack | 33 % bis 0 % | Seine Salve ist ×1,3. Alle 10 min ruft er 4 Phantasm herbei, höchstens 4 davon am Leben; sie zahlen nichts und lassen nichts fallen. |
| **Elite Crystalys** | Elite | 100 % bis 66 % | Er schießt nur. |
|  | Renewed shield | 66 % bis 33 % | Sein Schild wird auf ×1 des eigenen Schilds des Bosses gesetzt. |
|  | Reinforced | 33 % bis 0 % | Sein Schild wird auf ×2 des eigenen Schilds des Bosses gesetzt. Alle 10 min ruft er 10 Goombah herbei, höchstens 10 davon am Leben; sie zahlen nichts und lassen nichts fallen. |
| **Siege Construct** | Siege Construct | 100 % bis 66 % | Alle 1 min lässt er 3 Salven von 8 Meteoren niedergehen, je {{guide:behaviour.ability:phases.meteors@Siege Construct}} auf alles im Umkreis von 420 Einheiten um den Einschlag, 50 % davon auf dich gezielt; jeder Kreis zeigt 3 s vor dem Einschlag. |
|  | Rocket barrage | 66 % bis 33 % | Alle 1 min lässt er 3 Salven von 8 Meteoren niedergehen, je {{guide:behaviour.ability:phases.meteors2@Siege Construct}} auf alles im Umkreis von 420 Einheiten um den Einschlag, 50 % davon auf dich gezielt; jeder Kreis zeigt 3 s vor dem Einschlag. Er feuert 6 Raketen Dormant Lance auf dich ab, je {{guide:behaviour.ability:phases.rocketBarrage@Siege Construct}}, eine alle 0,5 s, in einer Salve alle 1 min. |
|  | Frenzy | 33 % bis 0 % | Alle 30 s lässt er 3 Salven von 8 Meteoren niedergehen, je {{guide:behaviour.ability:phases.meteors3@Siege Construct}} auf alles im Umkreis von 420 Einheiten um den Einschlag, 50 % davon auf dich gezielt; jeder Kreis zeigt 3 s vor dem Einschlag. Er feuert 6 Raketen Dormant Lance auf dich ab, je {{guide:behaviour.ability:phases.rocketBarrage2@Siege Construct}}, eine alle 0,5 s, in einer Salve alle 30 s. |
| **Omega Guardian** | Shield Fortress | 100 % bis 66 % | Sein Schild wird auf ×1,5 des eigenen Schilds des Bosses gesetzt. Alle 40 s ruft er 6 Bulwark herbei, höchstens 12 davon am Leben; sie zahlen nichts und lassen nichts fallen. |
|  | Swarm Protocol | 66 % bis 33 % | Alle 25 s ruft er 12 Phantasm herbei, höchstens 24 davon am Leben; sie zahlen nichts und lassen nichts fallen. Alle 30 s trifft eine Explosion von {{guide:behaviour.ability:phases.ringBlast@Omega Guardian}} alles im Umkreis von 700 Einheiten um den Boss; der Ring zeigt 2 s vor dem Einschlag. |
|  | Overload | 33 % bis 0 % | Sein Schild wird auf ×0,1 des eigenen Schilds des Bosses gesetzt. Sein gesamter Schaden ist ×2,5. Nach 2 min in der Phase wird sein gesamter Schaden noch einmal mit ×2 multipliziert. Alle 25 s trifft eine Explosion von {{guide:behaviour.ability:phases.ringBlast2@Omega Guardian}} alles im Umkreis von 700 Einheiten um den Boss; der Ring zeigt 2 s vor dem Einschlag. |
| **Evil Davidski** | Evil Davidski | 100 % bis 66 % | Er schießt nur. |
|  | Davidski attacks | 66 % bis 33 % | Er feuert 6 Raketen Dormant Lance auf dich ab, je {{guide:behaviour.ability:phases.rocketBarrage@Evil Davidski}}, eine alle 0,5 s, in einer Salve alle 30 s. Alle 1 min lässt er 2 Salven von 8 Meteoren niedergehen, je {{guide:behaviour.ability:phases.meteors@Evil Davidski}} auf alles im Umkreis von 400 Einheiten um den Einschlag, 50 % davon auf dich gezielt; jeder Kreis zeigt 3 s vor dem Einschlag. Alle 40 s ruft er 5 Evil Protos herbei, höchstens 10 davon am Leben; sie zahlen nichts und lassen nichts fallen. |
|  | Angry | 33 % bis 0 % | Sein Schild wird auf ×0,5 des eigenen Schilds des Bosses gesetzt. Sein gesamter Schaden ist ×1,5. Nach 8 min in der Phase wird sein gesamter Schaden noch einmal mit ×2 multipliziert. Er feuert 6 Raketen Dormant Lance auf dich ab, je {{guide:behaviour.ability:phases.rocketBarrage2@Evil Davidski}}, eine alle 0,4 s, in einer Salve alle 30 s. Alle 1 min lässt er 3 Salven von 8 Meteoren niedergehen, je {{guide:behaviour.ability:phases.meteors2@Evil Davidski}} auf alles im Umkreis von 420 Einheiten um den Einschlag, 50 % davon auf dich gezielt; jeder Kreis zeigt 3 s vor dem Einschlag. Alle 45 s trifft eine Explosion von {{guide:behaviour.ability:phases.ringBlast@Evil Davidski}} alles im Umkreis von 700 Einheiten um den Boss; der Ring zeigt 2 s vor dem Einschlag. Alle 40 s ruft er 3 Evil Kitefin herbei, höchstens 6 davon am Leben; sie zahlen nichts und lassen nichts fallen. |

<!-- solo-bosses:end -->

## Was ein Abschluss zahlt {#what-a-clear-pays}

Ein Abschluss zahlt seine Tabelle **einmal**, auf einen Schlag, in dem Moment, in dem der Boss stirbt: die Credits, das Thulium, die Erfahrung und die Ehre, das Erz, die Platten und Power Cores und die Munition. Erfahrung und Ehre zählen für deine PvE-Rangpunkte, wie die eines Dungeons.

<!-- solo-pay:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Tor | Credits | Thulium | EP | Ehre |
| :--- | ---: | ---: | ---: | ---: |
| **Alpha Rift** | 450.000 | 5.000 | 70.000 | 1.000 |
| **Beta Breach** | 1.500.000 | 12.000 | 180.000 | 2.500 |
| **Gamma Foundry** | 4.000.000 | 25.000 | 400.000 | 5.500 |
| **Delta Siege** | 8.000.000 | 40.000 | 800.000 | 10.000 |
| **Omega Vault** | 15.000.000 | 60.000 | 1.500.000 | 20.000 |
| **Davidski's Nightmare** | 15.000.000 | 60.000 | 1.500.000 | 20.000 |

- **Alpha Rift**: Ship Fragment ×300, Nyxite ×300, Daraxium ×400, Echo Shard ×4, Lattice Shard ×6; Munition: Advanced Plasma ×15.000, Ultra Core ×3.750, Experimental Fusion Core ×15.000
- **Beta Breach**: Ship Fragment ×700, Nyxite ×750, Daraxium ×800, Cataclysite ×400, Quorvium ×100, Echo Shard ×9, Lattice Shard ×13; Munition: Advanced Plasma ×37.500, Ultra Core ×15.000, Experimental Fusion Core ×22.500
- **Gamma Foundry**: Ship Fragment ×1.150, Nyxite ×1.000, Cataclysite ×900, Quorvium ×400, Power Core ×15, Echo Shard ×18, Lattice Shard ×27; Munition: Advanced Plasma ×22.500, Ultra Core ×45.000, Experimental Fusion Core ×37.500
- **Delta Siege**: Ship Fragment ×2.000, Nyxite ×1.750, Cataclysite ×1.500, Quorvium ×1.000, Reinforced Hull Plate ×70, Power Core ×40, Ancient Control Unit ×3, Echo Shard ×29, Lattice Shard ×44; Munition: Advanced Plasma ×30.000, Ultra Core ×67.500, Experimental Fusion Core ×56.250
- **Omega Vault**: Ship Fragment ×3.250, Nyxite ×2.750, Cataclysite ×2.250, Quorvium ×1.600, Reinforced Hull Plate ×150, Power Core ×80, Ancient Control Unit ×10, Echo Shard ×34, Lattice Shard ×54; Munition: Advanced Plasma ×37.500, Ultra Core ×75.000, Experimental Fusion Core ×75.000
- **Davidski's Nightmare**: Ship Fragment ×3.250, Nyxite ×2.750, Cataclysite ×2.250, Quorvium ×1.600, Reinforced Hull Plate ×150, Power Core ×80, Ancient Control Unit ×10, Echo Shard ×34, Lattice Shard ×54; Munition: Advanced Plasma ×37.500, Ultra Core ×75.000, Experimental Fusion Core ×75.000
- **Heartshards**: 1 beim ersten Abschluss jedes Tors in einer Saison und mit 5 % Wahrscheinlichkeit 1 weitere bei jedem Abschluss.

<!-- solo-pay:end -->

**Das Thulium wird auf eine Obergrenze gekappt.** Die Tore dürfen nicht mehr als einen Anteil des Thuliums zurückzahlen, das du für Scans ausgegeben hast, gezählt über alle deine Tore und alle deine Scans (der Anteil steht in der Liste ganz oben). Was ein Abschluss und seine Aliens darüber hinaus zahlen würden, wird gekappt, und der Ergebnisbildschirm sagt, wie viel. Credits, Erfahrung, Ehre, Erz, Platten und Munition werden nie gekappt.

### Die Aliens {#the-aliens}

Jedes Alien, das du in einem Tor tötest, zahlt mit den Zahlen, die es in Alpha hat, in welcher Welt du auch fliegst: Kein Weltmultiplikator, kein Booster und kein Premium-Bonus ändert sie. Eine Welle zahlt für ihre Aliens **einmal** je Lauf, wie oft du auch gehst und zurückkommst. Die Auszahlung kommt mit dem Ende jedes Abschnitts des Laufs: wenn du gehst, stirbst, keine Leben mehr hast, aufgibst oder abschließt. Die Abschüsse eines Abschnitts bleiben nur beim Wipe und bei einem Neustart des Servers unbezahlt, während du drin bist (dein Lauf bleibt offen, aber die Abschüsse dieses Abschnitts gehen verloren). Die Abschüsse in einem Tor zählen für die [Missionen](/wiki/03-Mechanics/Quests.md#where-it-counts), die keinen Sektor nennen (etwa die großen Jagden der Linie der Herausforderungen), und zwar sobald sie geschehen (eine Welle zählt dafür **einmal** je Lauf, so wie sie nur einmal zahlt). Die fünf Aliens mit [Meilensteinen für Wipe-Punkte](/wiki/03-Mechanics/Wipe-Timeline.md#earning-wipe-points) (Seeker, Phantasm, Bulwark, Goombah und Crystalys) zählen auch für die Wipe-Punkte, so wie dieselben Abschüsse auf einer Karte, eine Welle **einmal** je Lauf: Ein Boss Seeker, ein Seeker Slave und der letzte Boss eines Tors gehören nicht zu den fünf, wie auf einer Karte. Für die Zähler der Erfolge, den Kill-Feed und die Erfahrung deiner Drohnen und P.E.T.s zählen die Abschüsse in einem Tor nicht. Dagegen zählen sie für deine Abschussstatistik und für deine PvE-Rangpunkte: Jedes Alien wird unter seinem eigenen Namen gezählt (auch ein Boss Seeker und ein Seeker Slave), sobald seine Auszahlung kommt, mit denselben Punkten wie dasselbe Alien auf einer Karte, eine Welle **einmal** je Lauf. Die Erfahrung und die Ehre, die sie zahlen, zählen ebenfalls für die Punkte, wie Erfahrung und Ehre eines Abschlusses. Die Evil-Schiffe von Davidski's Nightmare und der letzte Boss eines Tors bringen keine Abschusspunkte. Die Beute der Aliens kommt mit der Auszahlung, direkt in dein Inventar.

<!-- solo-kills:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Alien | Credits | Thulium | EP | Ehre |
| :--- | ---: | ---: | ---: | ---: |
| **Seeker** | {{guide:spoils.pay.credits@Seeker#1}} | {{guide:spoils.pay.thulium@Seeker#1}} | {{guide:spoils.pay.experience@Seeker#1}} | {{guide:spoils.pay.honor@Seeker#1}} |
| **Phantasm** | {{guide:spoils.pay.credits@Phantasm#1}} | {{guide:spoils.pay.thulium@Phantasm#1}} | {{guide:spoils.pay.experience@Phantasm#1}} | {{guide:spoils.pay.honor@Phantasm#1}} |
| **Bulwark** | {{guide:spoils.pay.credits@Bulwark#1}} | {{guide:spoils.pay.thulium@Bulwark#1}} | {{guide:spoils.pay.experience@Bulwark#1}} | {{guide:spoils.pay.honor@Bulwark#1}} |
| **Goombah** | {{guide:spoils.pay.credits@Goombah#1}} | {{guide:spoils.pay.thulium@Goombah#1}} | {{guide:spoils.pay.experience@Goombah#1}} | {{guide:spoils.pay.honor@Goombah#1}} |
| **Crystalys** | {{guide:spoils.pay.credits@Crystalys#1}} | {{guide:spoils.pay.thulium@Crystalys#1}} | {{guide:spoils.pay.experience@Crystalys#1}} | {{guide:spoils.pay.honor@Crystalys#1}} |
| **Boss Seeker** | {{guide:spoils.pay.credits@Boss Seeker#1}} | {{guide:spoils.pay.thulium@Boss Seeker#1}} | {{guide:spoils.pay.experience@Boss Seeker#1}} | {{guide:spoils.pay.honor@Boss Seeker#1}} |
| **Seeker Slave** | {{guide:spoils.pay.credits@Seeker Slave#1}} | {{guide:spoils.pay.thulium@Seeker Slave#1}} | {{guide:spoils.pay.experience@Seeker Slave#1}} | {{guide:spoils.pay.honor@Seeker Slave#1}} |
| **Boss Phantasm** | {{guide:spoils.pay.credits@Boss Phantasm#1}} | {{guide:spoils.pay.thulium@Boss Phantasm#1}} | {{guide:spoils.pay.experience@Boss Phantasm#1}} | {{guide:spoils.pay.honor@Boss Phantasm#1}} |
| **Phantasm Guard** | {{guide:spoils.pay.credits@Phantasm Guard#1}} | {{guide:spoils.pay.thulium@Phantasm Guard#1}} | {{guide:spoils.pay.experience@Phantasm Guard#1}} | {{guide:spoils.pay.honor@Phantasm Guard#1}} |
| **Boss Goombah** | {{guide:spoils.pay.credits@Boss Goombah#1}} | {{guide:spoils.pay.thulium@Boss Goombah#1}} | {{guide:spoils.pay.experience@Boss Goombah#1}} | {{guide:spoils.pay.honor@Boss Goombah#1}} |
| **Goombah Guard** | {{guide:spoils.pay.credits@Goombah Guard#1}} | {{guide:spoils.pay.thulium@Goombah Guard#1}} | {{guide:spoils.pay.experience@Goombah Guard#1}} | {{guide:spoils.pay.honor@Goombah Guard#1}} |
| **Boss Crystalys** | {{guide:spoils.pay.credits@Boss Crystalys#1}} | {{guide:spoils.pay.thulium@Boss Crystalys#1}} | {{guide:spoils.pay.experience@Boss Crystalys#1}} | {{guide:spoils.pay.honor@Boss Crystalys#1}} |
| **Crystalys Guard** | {{guide:spoils.pay.credits@Crystalys Guard#1}} | {{guide:spoils.pay.thulium@Crystalys Guard#1}} | {{guide:spoils.pay.experience@Crystalys Guard#1}} | {{guide:spoils.pay.honor@Crystalys Guard#1}} |
| **Evil Protos** | {{guide:spoils.pay.credits@Evil Protos}} | {{guide:spoils.pay.thulium@Evil Protos}} | {{guide:spoils.pay.experience@Evil Protos}} | {{guide:spoils.pay.honor@Evil Protos}} |
| **Evil Kitefin** | {{guide:spoils.pay.credits@Evil Kitefin}} | {{guide:spoils.pay.thulium@Evil Kitefin}} | {{guide:spoils.pay.experience@Evil Kitefin}} | {{guide:spoils.pay.honor@Evil Kitefin}} |
| **Evil Ostirion** | {{guide:spoils.pay.credits@Evil Ostirion}} | {{guide:spoils.pay.thulium@Evil Ostirion}} | {{guide:spoils.pay.experience@Evil Ostirion}} | {{guide:spoils.pay.honor@Evil Ostirion}} |
| **Evil Nomad** | {{guide:spoils.pay.credits@Evil Nomad}} | {{guide:spoils.pay.thulium@Evil Nomad}} | {{guide:spoils.pay.experience@Evil Nomad}} | {{guide:spoils.pay.honor@Evil Nomad}} |
| **Evil Paragon** | {{guide:spoils.pay.credits@Evil Paragon}} | {{guide:spoils.pay.thulium@Evil Paragon}} | {{guide:spoils.pay.experience@Evil Paragon}} | {{guide:spoils.pay.honor@Evil Paragon}} |
| **Evil Storm** | {{guide:spoils.pay.credits@Evil Storm}} | {{guide:spoils.pay.thulium@Evil Storm}} | {{guide:spoils.pay.experience@Evil Storm}} | {{guide:spoils.pay.honor@Evil Storm}} |
| **Evil Wraith** | {{guide:spoils.pay.credits@Evil Wraith}} | {{guide:spoils.pay.thulium@Evil Wraith}} | {{guide:spoils.pay.experience@Evil Wraith}} | {{guide:spoils.pay.honor@Evil Wraith}} |
| **Evil Ironclad** | {{guide:spoils.pay.credits@Evil Ironclad}} | {{guide:spoils.pay.thulium@Evil Ironclad}} | {{guide:spoils.pay.experience@Evil Ironclad}} | {{guide:spoils.pay.honor@Evil Ironclad}} |

| Tor | Credits | Thulium | EP | Ehre |
| :--- | ---: | ---: | ---: | ---: |
| **Alpha Rift** | 514.000 | 2.099 | 55.296 | 1.018 |
| **Beta Breach** | 1.298.500 | 5.939 | 187.744 | 2.470 |
| **Gamma Foundry** | 3.064.500 | 13.693 | 541.944 | 4.696 |
| **Delta Siege** | 5.239.625 | 22.338 | 882.676 | 7.850 |
| **Omega Vault** | 7.088.125 | 29.196 | 1.196.828 | 10.022 |
| **Davidski's Nightmare** | 7.081.950 | 29.124 | 1.196.445 | 9.968 |

<!-- solo-kills:end -->

## Herausforderungen und Erfolge {#challenges-and-achievements}

Zwei optionale Herausforderungen können bei jedem Abschluss gewonnen werden, und sie zahlen je einen Erfolg und **kein Thulium**. Ein Abschluss **ohne Tod** ist einer ohne jeden Tod im ganzen Lauf, über alle Male, die du hineingegangen bist. Ein **Speedrun** ist ein Abschluss innerhalb der kürzesten geplanten Zeit des Tors, gezählt nach der Zeit, die du in der Arena verbringst. Die anderen sechs Erfolge gibt es fürs Abschließen jedes Tors und aller fünf:

<!-- solo-achievements:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

- **Riss geschlossen** (Gewöhnlich): Schließe den Alpha Rift im Alleingang ab.
- **Bresche versiegelt** (Ungewöhnlich): Schließe den Beta Breach im Alleingang ab.
- **Gießerei stillgelegt** (Selten): Schließe die Gamma Foundry im Alleingang ab.
- **Belagerung gebrochen** (Selten): Brich die Delta Siege im Alleingang.
- **Tresor geknackt** (Episch): Knacke den Omega Vault im Alleingang.
- **Torwächter** (Legendär): Schließe alle fünf Solo-Tore ab: Alpha, Beta, Gamma, Delta und Omega.
- **Unantastbar** (Selten): Schließe ein Solo-Tor ab, ohne ein Leben zu verlieren.
- **Gegen die Uhr** (Selten): Schließe ein Solo-Tor in höchstens seiner kürzesten Zeit ab: 10, 15, 25, 35 oder 50 Minuten für Alpha bis Omega.

<!-- solo-achievements:end -->

## Gegenstände aus einem Tor {#items-from-a-gate}

Was ein Tor dir gibt, ist **handelbar**: Das Erz, die Platten, die Power Cores, die Munition und die Beute der Aliens können wie ein Drop oder eine Questbelohnung in der [Auktion](/wiki/03-Mechanics/Auction.md) angeboten werden, mit denselben Ausnahmen wie für jeden Gegenstand. Die Belohnungen eines Scans ohne Teil sind es nicht: Sie kommen von einem Scan, nicht von einem Tor.

## Tore und der Wipe {#gates-and-the-wipe}

- **Der Wipe beendet jeden offenen Lauf** und gibt dir seine Teile zurück. Ein Lauf geht nicht in die nächste Saison weiter.
- **Durch den Wipe bleiben:** die Teile der fünf Solo-Tore, der Zähler der Garantie und die Aufzeichnung dessen, was du für Scans ausgegeben hast und was die Tore zurückgezahlt haben, die Obergrenze für das Thulium gilt also über die Saisons hinweg. Die Erfolge gehören dir für immer.
- **Beim Wipe verloren:** die Teile des Chrono-Gates, wie zuvor. Deine Scans kaufen sie neu.
- **Das Löschen eines Accounts** löscht die Teile, den Zähler und die Aufzeichnung.
