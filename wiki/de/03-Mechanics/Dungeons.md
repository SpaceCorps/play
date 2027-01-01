<!-- wiki-i18n source: 2f87816823bffe40 -->
<!-- wiki-i18n title: Dungeons -->
# Dungeons

<!-- wiki-search: dungeon; dungeons; gate; gates; clan gate; clan gates; clan dungeon; summon; warlord; gate warlord; boss; maze; loot zone; chest; card; vote; stage; instance; gate delta; gate epsilon; gate zeta; gate eta; gate theta; gate iota; gate goombah; gate pirate; gate crystalys; portal; clan portal; join; clan gate alerts; clan dungeon window; clan dungeon alerts; dungeon goombah; dungeon pirate; dungeon crystalys; dungeon warlord; 75 percent; three quarters; start room; fog; guards; locked room; boss room; booster; boosters; swarm assist; focus most wanted; zone of chaos; rocket barrage; tor; tore; kriegsherr; labyrinth; stufe; beutezone; karte; portal; clan-portal; booster; nebel; wächter; startraum; verschlossener raum; schwarm-unterstützung; zone des chaos; clan-tor-hinweise; dungeon; dungeons; clan-dungeon; clan-dungeon-hinweise; drei viertel; 75 prozent; kerker; radiation donut; donut; strahlungs-donut -->

Ein **Dungeon** ist ein geschlossenes Labyrinth mit einem **Kriegsherrn** an seinem Ende (vor 0.5.2 hieß er im Spiel Tor). Ein Stellvertreter oder der Anführer eines [Clans](/wiki/03-Mechanics/Clans.md) öffnet eines und bezahlt es aus der Clan-Bank, und Mitglieder des Clans fliegen gemeinsam als eine [Gruppe](/wiki/03-Mechanics/Groups.md) hinein. Sie kämpfen sich durch die Aliens des Labyrinths, öffnen Beutezonen, um aus jeder eine Karte zu wählen, und bringen den Kriegsherrn zu Fall. Alle fliegen als eine Gruppe, und vor dem Flächenschaden einer Rakete ist eine Gruppe nicht sicher: Die Explosion einer Ember, einer Scatter oder einer N.U.K.E. und die Strahlungszone, die eine N.U.K.E. hinterlässt, verletzen dich und die Mitglieder deiner Gruppe jeweils zur Hälfte dessen, was sie einem anderen Schiff antun. Achte also darauf, wohin du feuerst (siehe [Gruppen](/wiki/03-Mechanics/Groups.md#rules-of-engagement)). Jeder Pilot, der am Kampf teilgenommen hat, wird bezahlt, wenn der Kriegsherr fällt, im Rahmen der Grenzen weiter unten. Die Dungeons findest du im Reiter **Dungeons** der Clan-Seite.

Ein Dungeon ist ein Kampf allein gegen die Aliens: Niemand kann darin einen Clankameraden oder sonst jemanden angreifen. Die Aliens zahlen, wenn sie fallen, wie die Aliens des Spiels, nach denen sie gebaut sind ([was die Aliens zahlen](#what-the-aliens-pay)). Der Durchgang gehört dem Kriegsherrn, du wirst dafür also nur bezahlt, wenn du im Kampf dabei bist, während er fällt.

Ein Dungeon ist kein [Solo-Tor](/wiki/03-Mechanics/Solo-Gates.md). Ein Solo-Tor ist eine Arena, in die nur du fliegst, geöffnet mit Teilen, die du mit dem Energie-Materialisator findest; beide haben getrennte Regeln, Auszahlungen und Grenzen.

## Auf einen Blick {#at-a-glance}

<!-- dungeons-glance:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **Öffnet**: Ab Saisontag 1
- **Wer einen Dungeon öffnet**: Ein Stellvertreter oder der Anführer, der den Preis aus der Clan-Bank zahlt
- **Gruppe**: 3 bis 10 Mitglieder des Clans in einer Gruppe
- **Dungeons pro Tag**: 6 pro Clan und UTC-Tag, immer nur eines gleichzeitig offen
- **Dungeons gleichzeitig**: 6 in einer Welt
- **Instanzen**: Gate Delta, Gate Epsilon, Gate Zeta, Gate Eta, Gate Theta, Gate Iota
- **Labyrinthe**: 8; beim Öffnen eines Dungeons wird einer ausgewählt
- **Boss-Raum**: Öffnet sich, wenn 75 % der Crystalys und ihrer Twins zerstört sind, aufgerundet, und jede Beutezone erobert ist
- **Sammeln**: 10 min zum Sammeln und Starten. Ein Dungeon, den niemand startet, schließt sich, und sein Preis geht an die Clan-Bank zurück
- **Zeitlimit**: Stufe 1: 95 min, Stufe 2: 130 min, Stufe 3: 165 min, Verdorbener Dungeon: 200 min ab dem Start. Läuft sie ab, scheitert der Dungeon und der Durchgang zahlt nichts
- **Leer**: Ein Dungeon, in dem 3 min lang niemand ist, scheitert
- **Nachdem der Kriegsherr gefallen ist**: Der Dungeon bleibt 2 min lang für die Piloten darin offen
- **Rückkehr**: Ein Pilot, der gegangen oder zerstört wurde, kann beliebig oft wieder hineinfliegen, mit mindestens 20 s Abstand zwischen zwei Rückkehren

<!-- dungeons-glance:end -->

## Der Ablauf {#how-a-run-goes}

1. **Rufen.** Im Reiter Dungeons wählt ein [Stellvertreter oder der Anführer](/wiki/03-Mechanics/Clans.md#hierarchy-roles) eine Stufe und drückt **Rufen**. Der Preis wird der [Clan-Bank](/wiki/03-Mechanics/Clans.md#clan-economy-taxation) entnommen, und der Dungeon erhält eine der oben aufgeführten Instanzen. Ein Dungeon, den niemand startet, schließt sich, und der Preis geht an die Bank zurück.
2. **Betreten.** Mitglieder des Clans drücken im Clan-Fenster **Betreten**, während sie fliegen, springen durch das Clan-Portal oder drücken auf der Hinweiskarte **Beitreten** (siehe Betreten). Alle landen im Startraum, und die Piloten im Inneren sind die Gruppe des Dungeons.
3. **Starten.** Der Startraum ist ein kleiner Raum an einem Ende des Labyrinths, und seine Tür bleibt zu, solange sich der Dungeon sammelt. Es gibt dort keine Aliens, du kannst also sicher warten. Der Dungeon **startet von selbst**, sobald jeder Pilot, auf den es wartet, drin ist und die Gruppe groß genug ist. Es wartet auf die Mitglieder des Clans, die online und nicht abwesend sind und in der Gruppe eines Piloten sind, der hineingekommen ist, und es startet sofort, wenn die Gruppe voll ist. Der Pilot, der den Dungeon geöffnet hat, oder ein Offizier kann **Starten** drücken, um früher mit den Piloten zu beginnen, die drin sind, wenn es genug sind. Ein Pilot, der geht, wird nicht mehr erwartet, und ebenso wenig einer, der noch nicht hereingekommen ist und die Gruppe verlassen hat oder offline gegangen ist. Wenn der Dungeon startet, öffnet sich die Tür für immer, und danach können nur noch Piloten zurückkehren, die schon drin waren.
4. **Durchs Labyrinth kämpfen.** Du kommst an einem Ende des Labyrinths hinein, und am anderen wartet der Kriegsherr in einem verschlossenen Raum. Das Labyrinth ist dunkel: Du siehst nur, was die Gruppe erkundet hat und was nahe an ihren Schiffen liegt. Die Aliens warten in Rudeln in den Gängen, und ein Rudel kommt heraus, sobald ein Pilot in den Gangabschnitt fliegt, in dem es wartet, und jagt dann die Gruppe durchs Labyrinth.
5. **Beutezonen öffnen.** Ringe im Labyrinth markieren die Zonen. Halte eine, und die Gruppe stimmt über eine Karte ab, die zusammen mit der Belohnung des Kriegsherrn ausgezahlt wird. Die Tür zum Raum des Kriegsherrn öffnet sich erst, wenn jede Zone erobert ist.
6. **Den Raum des Kriegsherrn entsperren.** Zerstöre drei Viertel der Crystalys und ihrer Twins des Labyrinths und erobere jede Beutezone, und die Tür zum Raum des Kriegsherrn öffnet sich. Bis dahin kann der Kriegsherr nicht verletzt werden. Die übrigen Aliens bleiben, wo sie sind, und du kannst sie auch zerstören.
7. **Den Kriegsherrn besiegen.** Brich seinen Schild und seine Hülle und antworte auf seine Fähigkeiten. Wenn er fällt, ist der Dungeon geschafft.
8. **Bezahlt werden.** Die Belohnung kommt in dem Moment, in dem der Kriegsherr fällt. Der Dungeon bleibt für die Piloten im Inneren noch etwas länger offen und schließt sich dann.

## Betreten {#entering}

Um einen Dungeon zu betreten, brauchst du ein **Schiff im Flug**, drücke also zuerst auf **Spielen** und öffne dann das Clan-Fenster, und eine [Gruppe](/wiki/03-Mechanics/Groups.md) mit genug Mitgliedern des Clans. Außerdem brauchst du das **Level**, das die Stufe verlangt, und du darfst nicht schon in einem anderen Dungeon sein. Die Gruppe eines Dungeons hat eine Größengrenze: Ist sie voll, kann niemand mehr hinein.

Ein Stellvertreter oder der Anführer öffnet einen Dungeon, für den Clan immer nur eines auf einmal und nur bis zur Zahl der Dungeons pro Tag. Die Clan-Bank muss den Preis haben. Ein Clan kann eine Stufe erst öffnen, wenn er die Stufe davor geschafft hat.

In einem Dungeon kannst du die Welt nicht wechseln, und die Jump CPU und die Base CPU funktionieren nicht. Mit der Schaltfläche **Verlassen** im Fenster Clan-Dungeon kommst du hinaus. Sie fragt vorher nach einer Bestätigung, außer wenn der Kriegsherr schon gefallen ist: Dann gehst du sofort. Ein Pilot, der gegangen ist oder zerstört wurde, kann wieder hineinfliegen; die Liste unter **Auf einen Blick** sagt, wie oft und wie lange er zwischen zwei Rückkehren warten muss.

### Das Clan-Portal und der Hinweis {#the-clan-portal-and-the-call}

Wenn ein Dungeon geöffnet wird, bekommt der Clan dafür ein **Portal** auf der Heimatkarte jedes Konzerns (`M-1`, `T-1` und `G-1`), ein Stück außerhalb der Schutzzone der Station. Nur die Piloten des Clans sehen es: Für alle anderen ist es nicht da. Es hat keine eigene Schutzzone. Fliege hin und springe wie an jedem anderen Portal, und es bringt dich nach den Regeln von **Betreten** in den Dungeon: ein Schiff im Flug, eine Gruppe mit genug Mitgliedern des Clans, das Level der Stufe und Platz in der Gruppe. Sobald der Dungeon gestartet ist, können es nur noch Piloten nutzen, die schon drin waren. Das Portal verschwindet, wenn der Dungeon vorbei ist.

Solange sich der Dungeon deines Clans sammelt und du woanders fliegst, erreicht dich ein **Hinweis**: eine Karte oben im Flugbild, mit einem Ton. Sie sagt, wer den Dungeon geöffnet hat, wie viele Piloten drin sind und wie lange der Dungeon noch offen bleibt. **Beitreten** fliegt dich hinein, so wie **Betreten** im Reiter Dungeons, und wenn du den Dungeon verlässt, kommt dein Schiff dorthin zurück, wo es war. Beitreten ist ausgegraut, solange deine Gruppe zu klein ist. **Nicht jetzt** blendet die Karte für diesen Dungeon aus. Ist deine Gruppe schon drin und wartet der Dungeon auf dich, steht das auf der Karte. Die Karte erreicht die Piloten des Clans, die fliegen (nicht die, die an einer Station angedockt sind) und die das Level haben, das die Stufe verlangt. Karte und Ton kannst du mit **Clan-Dungeon-Hinweise** unter Einstellungen › Allgemein › Gruppen ausschalten.

### Das Fenster Clan-Dungeon {#the-clan-dungeon-window}

In einem Dungeon hat der Durchgang ein eigenes Fenster, **Clan-Dungeon**. Es zeigt die vergangene und die verbleibende Zeit, wie viele Aliens fliegen und wie viele zerstört wurden, was die Gruppe jetzt tun soll (das Labyrinth erkunden, eine Zone halten, den Boss finden, drei Viertel der Crystalys und ihrer Twins zerstören und jede Beutezone erobern, den Kriegsherrn besiegen), den Haltebalken, solange du in einer Zone stehst, die Fähigkeit des Kriegsherrn mit ihrem Countdown und die Schaltfläche **Verlassen**. Es ist ein Fenster wie die anderen: Ziehe es an seiner Titelleiste und schließe es mit dem roten Licht in seiner Ecke. Es öffnet sich von selbst, wenn du einen Dungeon betrittst, einmal für jeden Dungeon: Schließt du es, bleibt es bis zum nächsten Dungeon zu. Die Symbolleiste hat dafür eine Schaltfläche **Clan-Dungeon**, solange du in einem Dungeon bist. Ist das Fenster geschlossen, erscheint eine Fähigkeit des Kriegsherrn, die gleich startet oder gerade wirkt, als einzeilige Leiste mit Namen und Countdown. Klicke auf die Leiste, um das Fenster wieder zu öffnen. Solange eine Belohnungsabstimmung oder eine Booster-Wahl offen und ihr Fenster geschlossen ist, hat das Fenster Clan-Dungeon eine Zeile dafür, mit ihrer Uhr und einer Schaltfläche **Wählen**, die sie wieder öffnet.

## Die Stufen {#the-stages}

Ein Dungeon hat eine Stufe, und die Stufe ist sein Schwierigkeitsgrad. Eine höhere Stufe hat zähere Aliens, die härter treffen, und sie zahlt mehr. Die Faktoren in der Tabelle sind die der Aliens. Schaden meint ihre Laser und Raketen. Der Kriegsherr folgt der Tabelle nicht: Er hat für jede Stufe eigene Werte, weiter unten. Die Tabelle sagt auch, wie viele Aliens eine Stufe im Vergleich zur ersten schickt. Der **Preis** wird der Clan-Bank entnommen, wenn der Dungeon geöffnet wird.

<!-- dungeons-stages:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Stufe | Voraussetzung | Hülle und Schild der Aliens | Zahl der Aliens | Schaden der Aliens | Preis des Dungeons (Credits, aus der Clan-Bank) |
| :--- | :--- | ---: | ---: | ---: | ---: |
| **Stufe 1** | Ab Level 6 | ×1 | ×1 | ×1 | 500.000 |
| **Stufe 2** | Ab Level 7 | ×1,5 | ×1 | ×1,5 | 1.000.000 |
| **Stufe 3** | Ab Level 8 | ×2 | ×1 | ×2 | 2.000.000 |
| **Verdorbener Dungeon** | Ab Level 9 | ×2,5 | ×1 | ×4 | 4.000.000 |

<!-- dungeons-stages:end -->

## Das Labyrinth {#the-maze}

Jeder Dungeon ist ein geschlossenes Labyrinth auf einer eigenen Instanz, einer der Instanzen aus der Liste oben, und das Labyrinth ist eines von mehreren Layouts. Das Labyrinth füllt die ganze Karte, von Rand zu Rand: ein Raster aus Räumen und Gängen mit festen Wänden. Schiffe können eine Wand nicht durchqueren, und eine Wand blockt Schüsse, sie ist also Deckung. Ein Meteor fällt von oben, und eine Wand hält ihn nicht auf.

**Räume und Türen.** Der Startraum, in dem du landest, und der Raum des Kriegsherrn am fernen Ende haben je eine Tür. Eine geschlossene Tür ist für Schiffe, Schüsse und Aliens gleichermaßen eine Wand. Die Starttür öffnet sich, wenn der Dungeon startet. Die Tür des Kriegsherrn bleibt verschlossen, bis drei Viertel der Crystalys und ihrer Twins zerstört sind und jede Beutezone erobert ist (siehe [Der verschlossene Raum](#the-locked-room)). Dazwischen hat das Labyrinth für jede Beutezone einen Beuteraum.

**Nebel.** Das Labyrinth ist dunkel. Im Flug siehst du seine Wände und seine Aliens nur dort, wo die Gruppe gewesen ist, und ein Stück um jedes Schiff der Gruppe herum. Ein Raum gilt als erkundet, sobald einer von euch darin ist. Die Minikarte funktioniert genauso: Sie ist eine Karte der ganzen Ebene, die sich füllt, während die Gruppe sie erkundet, mit dem Eingang, der Tür des Kriegsherrn, den Zonen, die ihr gefunden habt, und dem Kriegsherrn, sobald ihr ihn gefunden habt. Die Piloten deiner eigenen Gruppe werden immer angezeigt.

## Die Aliens {#the-aliens}

Vier Arten von Aliens bewachen das Labyrinth. Sie warten in Rudeln in den Gängen, nie in einem Raum, und ein Rudel kommt heraus, sobald ein Pilot in den Gangabschnitt fliegt, in dem es wartet. Wo noch kein Pilot war, ist nichts auf der Karte, also steht kein Rudel hinter den Wänden tief im Labyrinth, bevor du dort ankommst. Ein Rudel wartet nicht auf Platz: Es ist im selben Augenblick auf der Karte, egal wie viele Aliens schon draußen sind. Ein Gangabschnitt hält ein Rudel, also triffst du in dem Abschnitt, in den du fliegst, auf ein Rudel und nicht auf die Summe mehrerer (eine Gruppe von zehn hat mehr Rudel als Abschnitte, und dort hält ein Abschnitt zwei, die beide herauskommen). Ein Rudel, das draußen ist, wartet nicht auf dich: Es jagt die Gruppe durchs Labyrinth, und ein Rudel, das alle verliert, geht dorthin zurück, wo es herausgekommen ist, und heilt sich. Ein Rudel kommt nur einmal heraus: Eines, das du zerstörst, kommt nicht wieder, und eines, von dem du wegfliegst, bleibt auf der Karte. Die Wellen der Beutezonen sind anders: Der Dungeon hält nur eine bestimmte Zahl von Aliens gleichzeitig in der Luft, und diese Zahl wächst mit der Größe der Gruppe, sodass eine Welle, die sie überschreiten würde, auf Platz wartet und ein zerstörtes Rudel die nächste Welle hereinlässt. Eine größere Gruppe trifft im selben Verhältnis auf mehr Aliens, eine kleinere auf weniger, und eine Alienart fällt nie unter eins.

<!-- dungeons-population:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Aliens, für eine Gruppe von 5 | Stufe 1 | Stufe 2 | Stufe 3 | Verdorbener Dungeon |
| :--- | ---: | ---: | ---: | ---: |
| Dungeon Goombah | 156 | 156 | 156 | 156 |
| Dungeon Pirate | 34 | 34 | 34 | 34 |
| Dungeon Crystalys | 34 | 34 | 34 | 34 |
| Dungeon Crystalys Twin | 11 | 11 | 11 | 11 |
| Zusammen | 235 | 235 | 235 | 235 |
| Zum Öffnen des Boss-Raums | 34 | 34 | 34 | 34 |
| Die Welle einer Beutezone | 12 × Dungeon Goombah und 1 × Dungeon Crystalys | 12 × Dungeon Goombah und 1 × Dungeon Crystalys | 12 × Dungeon Goombah und 1 × Dungeon Crystalys | 12 × Dungeon Goombah und 1 × Dungeon Crystalys |

- **Die Welle einer Beutezone wartet auf Platz**: Sobald 10 je Pilot der Gruppe am Leben sind oder 70 insgesamt

<!-- dungeons-population:end -->

Die Arten der Reihe nach. Hülle und Schild sind die üblichen Werte mal dem Faktor der Stufe in der Spalte.

<!-- dungeons-enemies:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

### Dungeon Goombah

- **Sieht aus wie**: Goombah
- **Fliegt in Rudeln zu**: 6
- **Zahlt und lässt fallen wie**: Goombah

|  | Stufe 1 | Stufe 2 | Stufe 3 | Verdorbener Dungeon |
| :--- | ---: | ---: | ---: | ---: |
| Hülle | {{guide:vitals.hull@Dungeon Goombah}} | {{guide:vitals.hull*1.5@Dungeon Goombah}} | {{guide:vitals.hull*2@Dungeon Goombah}} | {{guide:vitals.hull*2.5@Dungeon Goombah}} |
| Schild | {{guide:vitals.shield@Dungeon Goombah}} | {{guide:vitals.shield*1.5@Dungeon Goombah}} | {{guide:vitals.shield*2@Dungeon Goombah}} | {{guide:vitals.shield*2.5@Dungeon Goombah}} |
| Laserschaden (eine Salve pro Sekunde) | {{guide:vitals.dps@Dungeon Goombah}} | {{guide:vitals.dps*1.5@Dungeon Goombah}} | {{guide:vitals.dps*2@Dungeon Goombah}} | {{guide:vitals.dps*4@Dungeon Goombah}} |
| Tempo | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} |
| Laserreichweite | 800 | 800 | 800 | 800 |
| Aggro-Radius | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} |
| Belohnung und Beute, Vielfaches des Originals | ×1 | ×1,5 | ×2 | ×2,5 |
| Credits pro Zerstörung | {{guide:spoils.pay.credits@Goombah#1}} | {{guide:spoils.pay.credits*1.5@Goombah#1}} | {{guide:spoils.pay.credits*2@Goombah#1}} | {{guide:spoils.pay.credits*2.5@Goombah#1}} |
| Thulium pro Zerstörung | {{guide:spoils.pay.thulium@Goombah#1}} | {{guide:spoils.pay.thulium*1.5@Goombah#1}} | {{guide:spoils.pay.thulium*2@Goombah#1}} | {{guide:spoils.pay.thulium*2.5@Goombah#1}} |
| Erfahrung pro Zerstörung | {{guide:spoils.pay.experience@Goombah#1}} | {{guide:spoils.pay.experience*1.5@Goombah#1}} | {{guide:spoils.pay.experience*2@Goombah#1}} | {{guide:spoils.pay.experience*2.5@Goombah#1}} |
| Ehre pro Zerstörung | {{guide:spoils.pay.honor@Goombah#1}} | {{guide:spoils.pay.honor*1.5@Goombah#1}} | {{guide:spoils.pay.honor*2@Goombah#1}} | {{guide:spoils.pay.honor*2.5@Goombah#1}} |

### Dungeon Pirate

- **Sieht aus wie**: Pirate Boss
- **Fliegt in Rudeln zu**: 2
- **Zahlt und lässt fallen wie**: Pirate Boss
- **Rakete**: Alle 5 s eine gerade Rakete, Reichweite 1.100 Einheiten

|  | Stufe 1 | Stufe 2 | Stufe 3 | Verdorbener Dungeon |
| :--- | ---: | ---: | ---: | ---: |
| Hülle | {{guide:vitals.hull@Dungeon Pirate}} | {{guide:vitals.hull*1.5@Dungeon Pirate}} | {{guide:vitals.hull*2@Dungeon Pirate}} | {{guide:vitals.hull*2.5@Dungeon Pirate}} |
| Schild | {{guide:vitals.shield@Dungeon Pirate}} | {{guide:vitals.shield*1.5@Dungeon Pirate}} | {{guide:vitals.shield*2@Dungeon Pirate}} | {{guide:vitals.shield*2.5@Dungeon Pirate}} |
| Laserschaden (eine Salve pro Sekunde) | {{guide:vitals.dps@Dungeon Pirate}} | {{guide:vitals.dps*1.5@Dungeon Pirate}} | {{guide:vitals.dps*2@Dungeon Pirate}} | {{guide:vitals.dps*4@Dungeon Pirate}} |
| Raketenschaden | {{guide:behaviour.ability:rocket.damage@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*1.5@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*2@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*4@Dungeon Pirate}} |
| Tempo | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} |
| Laserreichweite | 700 | 700 | 700 | 700 |
| Aggro-Radius | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} |
| Belohnung und Beute, Vielfaches des Originals | ×1 | ×1,5 | ×2 | ×2,5 |
| Credits pro Zerstörung | {{guide:spoils.pay.credits@Pirate Boss#1}} | {{guide:spoils.pay.credits*1.5@Pirate Boss#1}} | {{guide:spoils.pay.credits*2@Pirate Boss#1}} | {{guide:spoils.pay.credits*2.5@Pirate Boss#1}} |
| Thulium pro Zerstörung | {{guide:spoils.pay.thulium@Pirate Boss#1}} | {{guide:spoils.pay.thulium*1.5@Pirate Boss#1}} | {{guide:spoils.pay.thulium*2@Pirate Boss#1}} | {{guide:spoils.pay.thulium*2.5@Pirate Boss#1}} |
| Erfahrung pro Zerstörung | {{guide:spoils.pay.experience@Pirate Boss#1}} | {{guide:spoils.pay.experience*1.5@Pirate Boss#1}} | {{guide:spoils.pay.experience*2@Pirate Boss#1}} | {{guide:spoils.pay.experience*2.5@Pirate Boss#1}} |
| Ehre pro Zerstörung | {{guide:spoils.pay.honor@Pirate Boss#1}} | {{guide:spoils.pay.honor*1.5@Pirate Boss#1}} | {{guide:spoils.pay.honor*2@Pirate Boss#1}} | {{guide:spoils.pay.honor*2.5@Pirate Boss#1}} |

### Dungeon Crystalys

- **Sieht aus wie**: Crystalys
- **Fliegt in Rudeln zu**: 2
- **Zahlt und lässt fallen wie**: Crystalys

|  | Stufe 1 | Stufe 2 | Stufe 3 | Verdorbener Dungeon |
| :--- | ---: | ---: | ---: | ---: |
| Hülle | {{guide:vitals.hull@Dungeon Crystalys}} | {{guide:vitals.hull*1.5@Dungeon Crystalys}} | {{guide:vitals.hull*2@Dungeon Crystalys}} | {{guide:vitals.hull*2.5@Dungeon Crystalys}} |
| Schild | {{guide:vitals.shield@Dungeon Crystalys}} | {{guide:vitals.shield*1.5@Dungeon Crystalys}} | {{guide:vitals.shield*2@Dungeon Crystalys}} | {{guide:vitals.shield*2.5@Dungeon Crystalys}} |
| Laserschaden (eine Salve pro Sekunde) | {{guide:vitals.dps@Dungeon Crystalys}} | {{guide:vitals.dps*1.5@Dungeon Crystalys}} | {{guide:vitals.dps*2@Dungeon Crystalys}} | {{guide:vitals.dps*4@Dungeon Crystalys}} |
| Tempo | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} |
| Laserreichweite | 900 | 900 | 900 | 900 |
| Aggro-Radius | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} |
| Belohnung und Beute, Vielfaches des Originals | ×1 | ×1,5 | ×2 | ×2,5 |
| Credits pro Zerstörung | {{guide:spoils.pay.credits@Crystalys#1}} | {{guide:spoils.pay.credits*1.5@Crystalys#1}} | {{guide:spoils.pay.credits*2@Crystalys#1}} | {{guide:spoils.pay.credits*2.5@Crystalys#1}} |
| Thulium pro Zerstörung | {{guide:spoils.pay.thulium@Crystalys#1}} | {{guide:spoils.pay.thulium*1.5@Crystalys#1}} | {{guide:spoils.pay.thulium*2@Crystalys#1}} | {{guide:spoils.pay.thulium*2.5@Crystalys#1}} |
| Erfahrung pro Zerstörung | {{guide:spoils.pay.experience@Crystalys#1}} | {{guide:spoils.pay.experience*1.5@Crystalys#1}} | {{guide:spoils.pay.experience*2@Crystalys#1}} | {{guide:spoils.pay.experience*2.5@Crystalys#1}} |
| Ehre pro Zerstörung | {{guide:spoils.pay.honor@Crystalys#1}} | {{guide:spoils.pay.honor*1.5@Crystalys#1}} | {{guide:spoils.pay.honor*2@Crystalys#1}} | {{guide:spoils.pay.honor*2.5@Crystalys#1}} |

### Dungeon Crystalys Twin

- **Sieht aus wie**: Crystalys, 1,4-mal so groß
- **Fliegt in Rudeln zu**: 1
- **Zahlt und lässt fallen wie**: Crystalys

|  | Stufe 1 | Stufe 2 | Stufe 3 | Verdorbener Dungeon |
| :--- | ---: | ---: | ---: | ---: |
| Hülle | {{guide:vitals.hull@Dungeon Crystalys Twin}} | {{guide:vitals.hull*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.hull*2@Dungeon Crystalys Twin}} | {{guide:vitals.hull*2.5@Dungeon Crystalys Twin}} |
| Schild | {{guide:vitals.shield@Dungeon Crystalys Twin}} | {{guide:vitals.shield*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.shield*2@Dungeon Crystalys Twin}} | {{guide:vitals.shield*2.5@Dungeon Crystalys Twin}} |
| Laserschaden (eine Salve pro Sekunde) | {{guide:vitals.dps@Dungeon Crystalys Twin}} | {{guide:vitals.dps*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.dps*2@Dungeon Crystalys Twin}} | {{guide:vitals.dps*4@Dungeon Crystalys Twin}} |
| Tempo | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} |
| Laserreichweite | 900 | 900 | 900 | 900 |
| Aggro-Radius | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} |
| Belohnung und Beute, Vielfaches des Originals | ×2 | ×3 | ×4 | ×5 |
| Credits pro Zerstörung | {{guide:spoils.pay.credits*2@Crystalys#1}} | {{guide:spoils.pay.credits*3@Crystalys#1}} | {{guide:spoils.pay.credits*4@Crystalys#1}} | {{guide:spoils.pay.credits*5@Crystalys#1}} |
| Thulium pro Zerstörung | {{guide:spoils.pay.thulium*2@Crystalys#1}} | {{guide:spoils.pay.thulium*3@Crystalys#1}} | {{guide:spoils.pay.thulium*4@Crystalys#1}} | {{guide:spoils.pay.thulium*5@Crystalys#1}} |
| Erfahrung pro Zerstörung | {{guide:spoils.pay.experience*2@Crystalys#1}} | {{guide:spoils.pay.experience*3@Crystalys#1}} | {{guide:spoils.pay.experience*4@Crystalys#1}} | {{guide:spoils.pay.experience*5@Crystalys#1}} |
| Ehre pro Zerstörung | {{guide:spoils.pay.honor*2@Crystalys#1}} | {{guide:spoils.pay.honor*3@Crystalys#1}} | {{guide:spoils.pay.honor*4@Crystalys#1}} | {{guide:spoils.pay.honor*5@Crystalys#1}} |

<!-- dungeons-enemies:end -->

## Der Kriegsherr {#the-warlord}

Der Kriegsherr wartet im Raum am fernen Ende des Labyrinths, und sein Fall zahlt den Durchgang aus. Er zahlt keine eigene Zerstörung, wie es die anderen Aliens tun. Er ist ein riesig gewachsener Crystalys. Seine Hülle und sein Schild wachsen mit der Größe der Gruppe: Je mehr Piloten hineingehen, desto zäher ist er, im selben Verhältnis. Er verlässt seinen Raum nie, ob die Tür zu ist oder offen: Er bleibt innerhalb der Wände des Raums und jagt nicht durch die Gänge. Ein Pilot draußen kann ihn nur bis an den Rand des Raums locken, und durch eine offene Tür schießt er trotzdem auf alles, was sein Laser erreicht. Er setzt seine Fähigkeiten nacheinander in zufälliger Reihenfolge ein, jede mit eigener Abklingzeit. Ab Stufe 2 feuert sein Laser auf zwei Piloten gleichzeitig: Die beiden nächsten, die er sehen kann, bekommen jeweils eine ganze Salve ab.

<!-- dungeons-boss:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **Sieht aus wie**: Crystalys, 3-mal so groß
- **Schildaufladung**: 3.000 pro Sekunde, nach 15 s ohne Schaden

|  | Stufe 1 | Stufe 2 | Stufe 3 | Verdorbener Dungeon |
| :--- | ---: | ---: | ---: | ---: |
| Hülle | {{guide:vitals.hull@Dungeon Warlord}} | {{guide:vitals.hull*1.5@Dungeon Warlord}} | {{guide:vitals.hull*2.5@Dungeon Warlord}} | {{guide:vitals.hull*3.5@Dungeon Warlord}} |
| Schild | {{guide:vitals.shield@Dungeon Warlord}} | {{guide:vitals.shield*1.5@Dungeon Warlord}} | {{guide:vitals.shield*2.5@Dungeon Warlord}} | {{guide:vitals.shield*3.5@Dungeon Warlord}} |
| Laserschaden (eine Salve pro Sekunde) | {{guide:vitals.dps*0.875~1.125@Dungeon Warlord}} | {{guide:vitals.dps*1.3125~1.6875@Dungeon Warlord}} auf jeden von 2 Piloten | {{guide:vitals.dps*1.75~2.25@Dungeon Warlord}} auf jeden von 2 Piloten | {{guide:vitals.dps*2.45~3.15@Dungeon Warlord}} auf jeden von 2 Piloten |
| Tempo | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} |
| Laserreichweite | 1.100 | 1.100 | 1.100 | 1.100 |

Hülle und Schild oben gelten für eine Gruppe von 5. Sie wachsen mit der Gruppe: Das sind Hülle und Schild des Kriegsherrn zusammen, nach der Zahl der Piloten in der Gruppe beim Start des Dungeons.

| Piloten in der Gruppe | Stufe 1 | Stufe 2 | Stufe 3 | Verdorbener Dungeon |
| :--- | ---: | ---: | ---: | ---: |
| 3 | {{guide:vitals.hull*0.6@Dungeon Warlord}} + {{guide:vitals.shield*0.6@Dungeon Warlord}} | {{guide:vitals.hull*0.9@Dungeon Warlord}} + {{guide:vitals.shield*0.9@Dungeon Warlord}} | {{guide:vitals.hull*1.5@Dungeon Warlord}} + {{guide:vitals.shield*1.5@Dungeon Warlord}} | {{guide:vitals.hull*2.1@Dungeon Warlord}} + {{guide:vitals.shield*2.1@Dungeon Warlord}} |
| 4 | {{guide:vitals.hull*0.8@Dungeon Warlord}} + {{guide:vitals.shield*0.8@Dungeon Warlord}} | {{guide:vitals.hull*1.2@Dungeon Warlord}} + {{guide:vitals.shield*1.2@Dungeon Warlord}} | {{guide:vitals.hull*2@Dungeon Warlord}} + {{guide:vitals.shield*2@Dungeon Warlord}} | {{guide:vitals.hull*2.8@Dungeon Warlord}} + {{guide:vitals.shield*2.8@Dungeon Warlord}} |
| 5 | {{guide:vitals.hull@Dungeon Warlord}} + {{guide:vitals.shield@Dungeon Warlord}} | {{guide:vitals.hull*1.5@Dungeon Warlord}} + {{guide:vitals.shield*1.5@Dungeon Warlord}} | {{guide:vitals.hull*2.5@Dungeon Warlord}} + {{guide:vitals.shield*2.5@Dungeon Warlord}} | {{guide:vitals.hull*3.5@Dungeon Warlord}} + {{guide:vitals.shield*3.5@Dungeon Warlord}} |
| 6 | {{guide:vitals.hull*1.2@Dungeon Warlord}} + {{guide:vitals.shield*1.2@Dungeon Warlord}} | {{guide:vitals.hull*1.8@Dungeon Warlord}} + {{guide:vitals.shield*1.8@Dungeon Warlord}} | {{guide:vitals.hull*3@Dungeon Warlord}} + {{guide:vitals.shield*3@Dungeon Warlord}} | {{guide:vitals.hull*4.2@Dungeon Warlord}} + {{guide:vitals.shield*4.2@Dungeon Warlord}} |
| 7 | {{guide:vitals.hull*1.4@Dungeon Warlord}} + {{guide:vitals.shield*1.4@Dungeon Warlord}} | {{guide:vitals.hull*2.1@Dungeon Warlord}} + {{guide:vitals.shield*2.1@Dungeon Warlord}} | {{guide:vitals.hull*3.5@Dungeon Warlord}} + {{guide:vitals.shield*3.5@Dungeon Warlord}} | {{guide:vitals.hull*4.9@Dungeon Warlord}} + {{guide:vitals.shield*4.9@Dungeon Warlord}} |
| 8 | {{guide:vitals.hull*1.6@Dungeon Warlord}} + {{guide:vitals.shield*1.6@Dungeon Warlord}} | {{guide:vitals.hull*2.4@Dungeon Warlord}} + {{guide:vitals.shield*2.4@Dungeon Warlord}} | {{guide:vitals.hull*4@Dungeon Warlord}} + {{guide:vitals.shield*4@Dungeon Warlord}} | {{guide:vitals.hull*5.6@Dungeon Warlord}} + {{guide:vitals.shield*5.6@Dungeon Warlord}} |
| 9 | {{guide:vitals.hull*1.8@Dungeon Warlord}} + {{guide:vitals.shield*1.8@Dungeon Warlord}} | {{guide:vitals.hull*2.7@Dungeon Warlord}} + {{guide:vitals.shield*2.7@Dungeon Warlord}} | {{guide:vitals.hull*4.5@Dungeon Warlord}} + {{guide:vitals.shield*4.5@Dungeon Warlord}} | {{guide:vitals.hull*6.3@Dungeon Warlord}} + {{guide:vitals.shield*6.3@Dungeon Warlord}} |
| 10 | {{guide:vitals.hull*2@Dungeon Warlord}} + {{guide:vitals.shield*2@Dungeon Warlord}} | {{guide:vitals.hull*3@Dungeon Warlord}} + {{guide:vitals.shield*3@Dungeon Warlord}} | {{guide:vitals.hull*5@Dungeon Warlord}} + {{guide:vitals.shield*5@Dungeon Warlord}} | {{guide:vitals.hull*7@Dungeon Warlord}} + {{guide:vitals.shield*7@Dungeon Warlord}} |

<!-- dungeons-boss:end -->

### Der verschlossene Raum {#the-locked-room}

Die Tür zum Raum des Kriegsherrn ist ab dem Moment verschlossen, in dem der Dungeon geöffnet wird, und solange sie zu ist, kann der Kriegsherr nicht verletzt werden: Kein Laser, keine Rakete und keine Explosion trifft ihn, und er setzt keine Fähigkeit ein. Die Tür öffnet sich für immer, wenn **drei Viertel der Crystalys und ihrer Twins** zerstört sind, mit denen der Dungeon gebaut wurde, aufgerundet (die Tabelle der Aliens oben zählt sie für eine Gruppe von 5,  Die Tür wartet außerdem auf die Beutezonen: **Jede Beutezone des Labyrinths muss erobert** sein, und eine Zone gilt als erobert, sobald ihr Balken voll ist und ihre Abstimmung geöffnet hat (siehe [Beutezonen](#loot-zones)). Erst wenn beides erfüllt ist, öffnet sich die Tür. Es zählen die Crystalys und die Twins in den Rudeln des Labyrinths, gleich, wer sie zerstört. Ein Rudel kommt erst heraus, wenn ein Pilot in seinen Gangabschnitt fliegt; die Gruppe muss also genug von ihnen finden, um die Tür zu öffnen. Die übrigen Aliens, die Wellen der Beutezonen, die Goombahs, die der Kriegsherr ruft, und der Kriegsherr selbst zählen für die Tür nicht.

Das Fenster Clan-Dungeon zählt, wie viele davon noch zerstört werden müssen, um den Raum zu öffnen, und sagt in einem kleinen Feld, dass der Kriegsherr nicht verletzt werden kann, und eine Meldung sagt dir, wann der Raum entsperrt ist. Ein Rudel, das noch nicht herausgekommen ist, zählt voll, also muss die Gruppe die Crystalys und ihre Twins im Labyrinth finden und in ihre Gangabschnitte fliegen. **Die übrigen Aliens verschwinden nicht, wenn die Tür sich öffnet.** Sie bleiben im Labyrinth, kommen heraus, wenn ein Pilot in ihren Gangabschnitt fliegt, und können wie zuvor zerstört werden; eine Gruppe, die das will, kann also alle zerstören, bevor sie gegen den Kriegsherrn kämpft: Die Zahl der Aliens im Fenster läuft weiter bis zu allen Aliens, mit denen der Dungeon gebaut wurde, und steht auf voll, wenn keiner mehr übrig ist. Sie zahlen, wenn sie fallen ([was die Aliens zahlen](#what-the-aliens-pay)), und die, die noch leben, wenn der Kriegsherr fällt, verschwinden mit dem Dungeon. Auf der Minikarte ist die Tür eine rote Linie, solange sie verschlossen ist, und eine grüne, wenn sie offen ist. Ein Dungeon ist nie eine Falle: Das Zeitlimit beendet auch einen Dungeon, dessen Tür verschlossen bleibt, und ein Administrator kann den Raum eines festgefahrenen Dungeons entsperren. Das Fenster zählt neben den Aliens, die noch zu zerstören sind, auch die Beutezonen, die noch erobert werden müssen, und der Hinweis zur Tür auf der Minikarte sagt, worauf sie wartet.

### Seine Fähigkeiten {#its-abilities}

- **Der rote Ring** der Lebensraub-Aura verletzt jeden Piloten darin und heilt den Kriegsherrn mit dem Schaden. Auch die Schildabsorption hat einen roten Ring: Er entzieht den Schilden der Piloten darin Energie und lädt damit den des Kriegsherrn auf. Verlasse in beiden Fällen den Ring oder stell dich hinter eine Wand.
- **Die bernsteinfarbenen Ringe** des Meteoritenhagels zeigen, wo einen Moment später Meteore einschlagen. Bleib in Bewegung und verlasse den Ring, bevor er einschlägt.
- **Fokus auf den Meistgesuchten** markiert den Piloten, der dem Kriegsherrn den meisten Schaden zugefügt hat, mit einer goldenen Klammer an seinem Schiff, und der Kriegsherr feuert, solange es dauert, jede Sekunde einen zusätzlichen Schuss auf ihn. Sein Ziel ändert sich nicht: Er schießt weiter auf den nächsten Piloten, den er sehen kann, ein markierter Pilot, der auch der nächste ist, kassiert also beides. Der zusätzliche Schuss braucht freie Sicht und die Reichweite des Lasers des Kriegsherrn, eine Wand oder etwas Abstand rettet ihn also. Er startet nicht, solange noch niemand Schaden verursacht hat.
- **Die Raketensalve** schickt auf jeden Piloten, den der Kriegsherr sehen kann, eine zielsuchende Rakete und schickt, solange sie andauert, alle paar Sekunden eine neue Runde. Eine Wand im Weg stoppt eine Rakete. Ein Ring zeigt, welchem Piloten eine Rakete folgt. Eine EMP Charge oder eine Tarnung schüttelt sie ab.
- **Die Schwarm-Unterstützung** ist der Kriegsherr, der seine Goombahs ruft. Solange sie leben, kann er nicht verletzt werden, und er feuert nicht und setzt keine andere Fähigkeit ein. Zerstöre sie alle: Das Banner zählt, wie viele übrig sind. Vergeht eine Minute, kann der Kriegsherr wieder verletzt werden, und die übrigen Goombahs bleiben und kämpfen weiter. Sie zählen nicht für den Raum des Kriegsherrn, und sie zahlen nichts.
- **Die Zone des Chaos** ist ein violetter Ring auf dem Boden, um den Kriegsherrn herum, und solange sie andauert, geht er überallhin mit, wohin der Kriegsherr geht. Niemand im Ring kann angreifen, weder mit Lasern noch mit Raketen, doch Reparaturen, Tarnung und Fliegen funktionieren weiter, und der Kriegsherr und seine Aliens feuern wie immer. Der Ring zeigt sich einen Moment, bevor er wirkt: Tritt aus ihm heraus und bleib draußen, denn er folgt dem Kriegsherrn. Ein Pilot außerhalb kann weiter schießen, soweit seine Waffen reichen.
- **Die Phantomlanze** lässt den Kriegsherrn für eine Sekunde verschwinden. Er kommt an anderer Stelle seines Raums zurück, zusammen mit drei Trugbildern seiner selbst. Solange ein Trugbild lebt, feuert es mit der halben Salve des Kriegsherrn auf den nächsten Piloten, den es sehen kann, und heilt jede Sekunde Hülle und Schild des Kriegsherrn (die Zahlen stehen in der Tabelle der Fähigkeiten). Die Trugbilder haben eine eigene Hülle: Zerstöre sie, damit die Heilung aufhört. Sie zahlen nichts, und sie verschwinden mit dem Kriegsherrn, wenn er fällt. Der Kriegsherr kann zerstört werden, solange sie leben.
- **Der Strahlungs-Donut** lässt drei Strahlungsringe um die Stelle aufleuchten, an der der Kriegsherr stand, als er die Fähigkeit begann, nacheinander vom Kriegsherrn nach außen, mit ein bis zwei Sekunden zwischen zwei Ringen. Jeder Ring zeigt seine beiden Ränder einen Moment, bevor er aufleuchtet, und verbrennt dann jeden Piloten darin einige Sekunden lang, direkt von der Hülle (die Tabelle der Fähigkeiten nennt die Zeiten und den Anteil der Hülle pro Sekunde). Ein Ring erlischt nicht, wenn der nächste aufleuchtet: Zwei Ringe, auf den höheren Stufen auch alle drei, können gleichzeitig brennen. Das Loch um den Kriegsherrn, der Boden zwischen den Ringen und der Boden außerhalb des letzten sind sicher: Bleibe darauf und verlasse einen Ring, bevor er aufleuchtet. Eine Wand hält die Strahlung nicht auf, und eine Tarnung schützt einen Piloten nicht davor; die Strahlungstechnik senkt die Dosis.

<!-- dungeons-abilities:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Fähigkeit | Anlauf | Dauer | Abklingzeit | Ringradius (Einheiten) | Der Kriegsherr gewinnt höchstens zurück |
| :--- | ---: | :--- | ---: | ---: | :--- |
| **Lebensraub-Aura** | 2 s | 15 s | 2 min | 900 | 8 % seiner Hülle und seines Schilds |
| **Meteoritenhagel** | 1,5 s | 3 Salven, 4 s Abstand | 2 min | 546 | – |
| **Fokus auf den Meistgesuchten** | 1 s | 20 s | 2 min | – | – |
| **Raketensalve** | 1,5 s | 45 s | 2 min | – | – |
| **Schildabsorption** | 2 s | 15 s | 2 min | 900 | 6 % seines Schilds |
| **Schwarm-Unterstützung** | 2 s | Bis zu 1 min | 3 min | – | – |
| **Zone des Chaos** | 2 s | 15 s | 2 min | 900 | – |
| **Phantomlanze** | 1,5 s | 1 s | 2 min | – | – |
| **Strahlungs-Donut** | 1 s | Bis zu 10 s | 75 s | 2.150 | – |

| Fähigkeit | Stufe 1 | Stufe 2 | Stufe 3 | Verdorbener Dungeon |
| :--- | :--- | :--- | :--- | :--- |
| **Lebensraub-Aura** | {{guide:behaviour.ability:lifesteal.drainPerSec@Dungeon Warlord}} pro Sekunde | {{guide:behaviour.ability:lifesteal.drainPerSec*1.25@Dungeon Warlord}} pro Sekunde | {{guide:behaviour.ability:lifesteal.drainPerSec*1.5@Dungeon Warlord}} pro Sekunde | {{guide:behaviour.ability:lifesteal.drainPerSec*1.75@Dungeon Warlord}} pro Sekunde |
| **Meteoritenhagel** | 6 Meteore pro Salve, je {{guide:behaviour.ability:meteor.damage@Dungeon Warlord}} | 8 Meteore pro Salve, je {{guide:behaviour.ability:meteor.damage*1.25@Dungeon Warlord}} | 10 Meteore pro Salve, je {{guide:behaviour.ability:meteor.damage*1.5@Dungeon Warlord}} | 12 Meteore pro Salve, je {{guide:behaviour.ability:meteor.damage*1.75@Dungeon Warlord}} |
| **Fokus auf den Meistgesuchten** | {{guide:vitals.dps*1.3125~1.6875@Dungeon Warlord}} pro Extraschuss auf den Piloten mit dem meisten Schaden, einer alle 1 s | {{guide:vitals.dps*1.96875~2.53125@Dungeon Warlord}} pro Extraschuss auf den Piloten mit dem meisten Schaden, einer alle 1 s | {{guide:vitals.dps*2.625~3.375@Dungeon Warlord}} pro Extraschuss auf den Piloten mit dem meisten Schaden, einer alle 1 s | {{guide:vitals.dps*3.675~4.725@Dungeon Warlord}} pro Extraschuss auf den Piloten mit dem meisten Schaden, einer alle 1 s |
| **Raketensalve** | {{guide:behaviour.ability:barrage.damageMin@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage@Dungeon Warlord}} pro Rakete auf jeden Piloten, eine alle 15 s | {{guide:behaviour.ability:barrage.damageMin*1.25@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.25@Dungeon Warlord}} pro Rakete auf jeden Piloten, eine alle 15 s | {{guide:behaviour.ability:barrage.damageMin*1.5@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.5@Dungeon Warlord}} pro Rakete auf jeden Piloten, eine alle 15 s | {{guide:behaviour.ability:barrage.damageMin*1.75@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.75@Dungeon Warlord}} pro Rakete auf jeden Piloten, eine alle 15 s |
| **Schildabsorption** | {{guide:behaviour.ability:absorb.drainPerSec@Dungeon Warlord}} Schild pro Sekunde | {{guide:behaviour.ability:absorb.drainPerSec*1.25@Dungeon Warlord}} Schild pro Sekunde | {{guide:behaviour.ability:absorb.drainPerSec*1.5@Dungeon Warlord}} Schild pro Sekunde | {{guide:behaviour.ability:absorb.drainPerSec*1.75@Dungeon Warlord}} Schild pro Sekunde |
| **Schwarm-Unterstützung** | 12 Goombahs | 18 Goombahs | 24 Goombahs | 30 Goombahs |
| **Zone des Chaos** | Piloten im Ring können nicht angreifen | Piloten im Ring können nicht angreifen | Piloten im Ring können nicht angreifen | Piloten im Ring können nicht angreifen |
| **Phantomlanze** | 3 Trugbilder; jedes feuert 50 % der Salve des Kriegsherrn und heilt, solange es lebt, den Kriegsherrn um 50.000 Hülle und 50.000 Schild pro Sekunde | 3 Trugbilder; jedes feuert 50 % der Salve des Kriegsherrn und heilt, solange es lebt, den Kriegsherrn um 50.000 Hülle und 50.000 Schild pro Sekunde | 3 Trugbilder; jedes feuert 50 % der Salve des Kriegsherrn und heilt, solange es lebt, den Kriegsherrn um 50.000 Hülle und 50.000 Schild pro Sekunde | 3 Trugbilder; jedes feuert 50 % der Salve des Kriegsherrn und heilt, solange es lebt, den Kriegsherrn um 50.000 Hülle und 50.000 Schild pro Sekunde |
| **Strahlungs-Donut** | 3 Ringe, nacheinander entzündet; jeder brennt 2 s lang und nimmt 8 % der Hülle eines Piloten pro Sekunde | 3 Ringe, nacheinander entzündet; jeder brennt 3 s lang und nimmt 8 % der Hülle eines Piloten pro Sekunde | 3 Ringe, nacheinander entzündet; jeder brennt 4,5 s lang und nimmt 8 % der Hülle eines Piloten pro Sekunde | 3 Ringe, nacheinander entzündet; jeder brennt 6 s lang und nimmt 8 % der Hülle eines Piloten pro Sekunde |

<!-- dungeons-abilities:end -->

### Seine drei Schritte {#its-three-steps}

<!-- mob-ladder:begin -->
<!-- Generated from server/Resources/MobAbilities.json (and the client's locales/<language>/mobs.toml) by scripts/mob-abilities-wiki.sh: don't edit by hand. -->

Der Warlord hat drei Schritte ([so funktionieren sie](/wiki/03-Mechanics/Special-Abilities.md#the-bosses-three-steps)); jeder geschieht einmal.

- **Unter zwei Dritteln**: Die Pause zwischen seinen Fähigkeiten sinkt auf 4 s und ihre Wartezeiten auf ×0,75.
- **Unter einem Drittel**: Die Pause sinkt auf 2 s, die Wartezeiten auf ×0,5 und sein Schaden steigt auf ×1,25; es wirkt eine freie Meteor-Salve, und sein Swarm kommt nie schneller zurück als alle 120 s.
- **Eine Pause bei jedem Schritt.** Beginnt ein Schritt, kann der Warlord 3 s lang nicht verletzt werden.

<!-- mob-ladder:end -->

## Beutezonen {#loot-zones}

Ein Ring auf dem Boden des Labyrinths markiert jede Beutezone, sobald die Gruppe sie gefunden hat. Bleibe kurz darin stehen, und die Zone erwacht, und eine Welle Aliens kommt auf sie zu. Dann muss die Gruppe die Zone **halten**: einen Piloten darin lassen, bis der Balken voll ist. Je mehr Piloten im Ring stehen, desto schneller füllt sich der Balken: Eine Zahl neben dem Balken sagt, wie viel schneller, und die Tabelle unten gibt die Zeiten an. Genug Aliens im Ring halten den Balken an (die Liste unten sagt, wie viele), und er läuft zurück, solange niemand darin ist, räumt also zuerst die Welle. Wenn sich die Zone öffnet, sieht die Gruppe drei verschiedene Karten und **stimmt** über eine ab. Eine Zone öffnet sich nur einmal, und ihre Welle kommt nicht wieder. Die Abstimmung ist ein eigenes kleines Fenster am rechten Bildschirmrand mit einer Zeile für jede Belohnung: ihr Bild, ihr Name, wie viele du bekommst und wie viele Stimmen sie hat. Zeige auf eine Zeile, um zu lesen, was es ist und wer es bekommt, und drücke auf eine Zeile, um dafür zu stimmen (drücke auf eine andere Zeile, um deine Stimme zu ändern). Das Fenster öffnet sich für jede Abstimmung von selbst und verdeckt den Kampf nicht, du kannst also weiterfliegen, während die Gruppe wählt. Ziehe es, wohin du willst, oder schließe es mit dem roten Licht; die Schaltfläche **Wählen** im Fenster Clan-Dungeon öffnet es wieder. Deine Stimme zählt weiter und die Uhr läuft weiter, solange das Fenster geschlossen ist.

<!-- dungeons-zones:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **Beutezonen**: 6 in jedem Labyrinth
- **Radius**: 450 Einheiten
- **Wecken**: 2 s lang im Ring stehen
- **Halten**: Einen Piloten 30 s lang im Ring halten. Das Halten stoppt, solange 3 oder mehr Aliens im Ring sind, und läuft zurück, solange niemand darin ist
- **Wählen**: Die Gruppe hat 45 s zum Abstimmen. Die Abstimmung endet früher, wenn jeder anwesende Pilot gewählt hat oder eine Karte mehr als die Hälfte der Stimmen hat

Mehr Piloten im Ring halten eine Zone schneller. So lange dauert es, eine Zone zu halten:

| Piloten im Ring | Zeit zum Halten der Zone |
| :--- | ---: |
| 1 | 30 s |
| 2 | 20 s |
| 3 | 15 s |
| 4 | 12 s |
| 5 oder mehr | 10 s |

<!-- dungeons-zones:end -->

### Booster {#boosters}

In den Stufen 2 und 3 verdient sich die Gruppe Booster, indem sie die Aliens des Dungeons zerstört. Bei jedem Zehntel von ihnen fällt ein Booster: wenn ein Zehntel der Aliens zerstört ist, dann zwei Zehntel und so weiter bis zu allen, zehn Drops insgesamt. Es zählt jedes Alien, mit dem der Dungeon gebaut wurde, gleich, wer es zerstört (es ist die Zählung der zerstörten Aliens im Fenster Clan-Dungeon); die Wellen der Beutezonen und die Aliens, die der Kriegsherr ruft, zählen nicht, eine Zone bringt also keinen Booster. Bei jedem Drop bekommt jeder Pilot ein Fenster von einer halben Minute, um sich einen zeitweiligen Booster auszusuchen, und zwar aus drei, die das Spiel zufällig aus fünf zieht: **Schaden** (deine Laser treffen härter), **Trefferpunkte** (dein Schiff hält mehr Hülle aus), **Schild** (dein Schild hält mehr aus), **Tempo** (dein Schiff fliegt schneller) und **Schildaufladung** (dein Schild lädt sich schneller auf). Drücke auf eine Karte, um sie zu wählen. Antwortest du nicht rechtzeitig, wählt das Spiel Trefferpunkte für dich, oder die erste der drei, wenn Trefferpunkte nicht darunter sind. Eine Wahl ist in Stufe 3 3 % wert und in Stufe 2 1,5 %, zehn Wahlen summieren sich also in Stufe 3 auf höchstens dreißig Prozent und in Stufe 2 auf fünfzehn Prozent, welche Arten es auch sind. Stufe 1 hat keine Booster. Die drei Booster sind die Zeilen eines kleinen eigenen Fensters, wie bei der Belohnungsabstimmung: Es öffnet sich bei jedem Drop von selbst am rechten Bildschirmrand, und die halbe Minute ist seine Uhr. Zeige auf eine Zeile, um zu lesen, was die Art bewirkt und wie viel davon du schon hast. Ziehe das Fenster, schließe es mit dem roten Licht oder öffne es wieder mit der Schaltfläche **Wählen** im Fenster Clan-Dungeon.

Der zehnte Drop kommt mit dem letzten Alien. Eine Gruppe, die jedes Alien zerstört, bevor sie gegen den Kriegsherrn kämpft, bekommt alle zehn Drops; eine Gruppe, die den Raum des Kriegsherrn öffnet und weiterfliegt, bekommt die Drops der Aliens, die sie bis dahin zerstört hat, und die übrigen Aliens bleiben und können weiter zerstört werden. Hat der Kampf gegen den Kriegsherrn begonnen, fällt kein Booster mehr.

Ein Booster hält, bis der Dungeon geschafft ist. Verlässt du den Dungeon oder wirst du zerstört, verlierst du deine Booster, und du bekommst sie zurück, wenn du wieder hineinfliegst. Ein kleines Feld unter dem Fenster Clan-Dungeon zeigt, was du hast.

### Die Karten {#the-cards}

Die Karten werden eine nach der anderen aus dem Pool unten gezogen. Die Chance ist die einer Karte bei einem Zug. Jede Karte geht an jeden bezahlten Piloten, auch die Ausrüstungskarten: Eine Karte mit vielen Exemplaren gibt jedem so viele, eine Ausrüstungskarte gibt jedem ein eigenes, für ihn geschmiedetes Stück. Ein Pilot, der nicht bezahlt wird, bekommt auch keine Karte, und eine Zone, die in einem gescheiterten Dungeon geöffnet wurde, zahlt nichts.

<!-- dungeons-cards:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Karte | Stufe 1 | Stufe 2 | Stufe 3 | Verdorbener Dungeon | Chance | Geht an |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Thulium | 4.000 | 6.000 | 10.000 | 10.000 | 23,9 % | Jeden bezahlten Piloten |
| Velkonite Reinforced Plate | 10 | 15 | 25 | 25 | 13,65 % | Jeden bezahlten Piloten |
| Velkonite | 200 | 300 | 500 | 500 | 13,65 % | Jeden bezahlten Piloten |
| Orvium | 200 | 300 | 500 | 500 | 13,65 % | Jeden bezahlten Piloten |
| Ultra Core | 5.000 | 7.500 | 12.500 | 12.500 | 11,4 % | Jeden bezahlten Piloten |
| Experimental Fusion Core | 3.000 | 4.500 | 7.500 | 7.500 | 9,1 % | Jeden bezahlten Piloten |
| Dark Matter | 10 | 16 | 24 | 24 | 9,1 % | Jeden bezahlten Piloten |
| Dark Matter Plate | 4 | 6 | 8 | 8 | 4,55 % | Jeden bezahlten Piloten |
| Starfire-III | – | – | 1 | 1 | 0,07 % | Jeden bezahlten Piloten |
| Helios Beam | – | – | 1 | 1 | 0,07 % | Jeden bezahlten Piloten |
| Engine III | – | – | 1 | 1 | 0,07 % | Jeden bezahlten Piloten |
| Adaptive Core III | – | – | 1 | 1 | 0,07 % | Jeden bezahlten Piloten |
| Heavy Shield Core | – | – | 1 | 1 | 0,07 % | Jeden bezahlten Piloten |
| Momentum Thruster IV | – | – | 1 | 1 | 0,07 % | Jeden bezahlten Piloten |
| Impulse Thruster IV | – | – | 1 | 1 | 0,07 % | Jeden bezahlten Piloten |
| Hull Plating II | – | – | 1 | 1 | 0,07 % | Jeden bezahlten Piloten |
| Hull Plating III | – | – | 1 | 1 | 0,07 % | Jeden bezahlten Piloten |
| Damage Amp IV | – | – | 1 | 1 | 0,07 % | Jeden bezahlten Piloten |
| Crit Amp IV | – | – | 1 | 1 | 0,07 % | Jeden bezahlten Piloten |
| Penetration Amp IV | – | – | 1 | 1 | 0,07 % | Jeden bezahlten Piloten |
| Capacity Shield Cell IV | – | – | 1 | 1 | 0,08 % | Jeden bezahlten Piloten |
| Absorption Shield Cell IV | – | – | 1 | 1 | 0,08 % | Jeden bezahlten Piloten |

- **Ausrüstung**: Die Karten mit einem Exemplar sind Ausrüstung: zusammen 1 % der Karten

<!-- dungeons-cards:end -->

Die Karten mit einem Exemplar sind **Ausrüstung**, und nur ein Dungeon der Stufe 3 kann sie anbieten. Ein Ausrüstungsteil wird für jeden bezahlten Piloten bei der Auszahlung geschmiedet: Jeder würfelt eine eigene [Verzauberungsstufe](/wiki/06-Items/Overview.md#item-enchants) mit denselben Chancen wie ein Teil, das du in der Montage baust, die meisten sind also Standard, und eine höhere Stufe, bis zu Aufgestiegen, mit Buffs, ist ein seltener Fund. Jedes Stück würfelt außerdem seine [Integrität](/wiki/06-Items/Forge.md#integrity-and-fractures), so wie ein gefertigtes Stück es tut.

## Belohnung {#pay}

Wenn der Kriegsherr fällt, wird jeder Pilot, der es verdient hat, einmal für den Durchgang bezahlt. Die Karten, die die Gruppe gewählt hat, kommen zur Belohnung der Stufe hinzu. Es gibt keinen Weltfaktor: Die Belohnung ist in jeder Welt gleich.

Die **Orvium Reinforced Plates** und die **Echo Shards** und **Lattice Shards** der Schmiede sind keine Karte der Abstimmung. Sie gehören zur Belohnung der Stufe, und jeder bezahlte Pilot bekommt sie einmal für den Durchgang. Die **Heartshards** werden anders gezahlt: Die Zeile unter der Tabelle sagt, wie. Die Gegenstände, die der Durchgang auszahlt, sind nicht Handelbar: Du kannst sie nicht [in der Auktion verkaufen](/wiki/03-Mechanics/Auction.md#marketable-items).

<!-- dungeons-pay:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Stufe | Ehre | Erfahrung | Credits | Thulium | x4-Munition | Orvium Reinforced Plates | Echo Shards | Lattice Shards | PvE-Rangpunkte |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Stufe 1** | 25.000 | 600.000 | 5.000.000 | 8.000 | 4.000 | 5 | 24 | 10 | 850 |
| **Stufe 2** | 50.000 | 1.500.000 | 10.000.000 | 18.000 | 9.000 | 10 | 16 | 12 | 2.000 |
| **Stufe 3** | 100.000 | 2.400.000 | 17.500.000 | 30.000 | 15.000 | 15 | 16 | 14 | 3.400 |
| **Verdorbener Dungeon** | 200.000 | 3.300.000 | 25.000.000 | 42.000 | 21.000 | 20 | 16 | 16 | 5.300 |

- **Heartshards**: 1 beim ersten bezahlten Abschluss jeder Stufe in einer Saison und mit 5 % Wahrscheinlichkeit ein weiteres bei jedem bezahlten Abschluss.

<!-- dungeons-pay:end -->

### Wer bezahlt wird {#who-is-paid}

Diese Regeln entscheiden, wer **für den Durchgang** bezahlt wird. Ein Durchgang wird auch dann vollständig gespielt, wenn er nichts zahlt, und der Ergebnisbildschirm sagt, warum. Der Zutritt wird nie verweigert, weil du für eine Stufe schon bezahlt wurdest: Der Durchgang selbst zahlt dann nur nichts, und die Aliens, die du verletzt hast, zahlen dir trotzdem ([was die Aliens zahlen](#what-the-aliens-pay)). Die Aliens lesen dieselben Regeln, Zerstörung für Zerstörung, außer dem Anteil am Kampf und den beiden Grenzen.

<!-- dungeons-rules:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **Ein Tag**: Eine Stufe zahlt einem Piloten einmal pro UTC-Tag: an dem Tag, an dem der Kriegsherr fällt
- **Eine Woche**: Ein Pilot wird für höchstens 14 Stufen-Abschlüsse pro UTC-Woche bezahlt, Montag bis Sonntag
- **Im Dungeon**: Mindestens 2 min insgesamt
- **Anteil am Kampf**: Mindestens eines davon: Schaden in Höhe von 0,1 % der Hülle und des Schilds des Kriegsherrn verursacht; 10 Aliens des Dungeons zerstört; andere Piloten im Kampf gegen den Kriegsherrn um 50.000 geheilt

<!-- dungeons-rules:end -->

### Was ein Tag und eine Woche wert sind {#what-a-day-and-a-week-are-worth}

Was ein Pilot für die Durchgänge an einem Tag und in der besten Woche bekommen kann, die die Grenzen erlauben (die Belohnung der Aliens kommt obendrauf). Die letzte Spalte zeigt, was die Belohnung deinen [PvE-Punkten](/wiki/03-Mechanics/Ranks.md#how-you-earn-pve-points) hinzufügt.

<!-- dungeons-totals:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Belohnung je Pilot | Ehre | Erfahrung | Credits | Thulium | x4-Munition | Orvium Reinforced Plates | Echo Shards | Lattice Shards | PvE-Rangpunkte |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ein Tag, jede Stufe einmal | 375.000 | 7.800.000 | 57.500.000 | 98.000 | 49.000 | 50 | 72 | 52 | 11.550 |
| Die beste Woche: 7 × Verdorbener Dungeon und 7 × Stufe 3 | 2.100.000 | 39.900.000 | 297.500.000 | 504.000 | 252.000 | 245 | 224 | 210 | 60.900 |

Erfahrung und Ehre eines bezahlten Abschlusses zählen für deine PvE-Rangpunkte: ein Punkt je 1.000 Erfahrung und ein Punkt je 100 Ehre.

<!-- dungeons-totals:end -->

### Was die Aliens zahlen {#what-the-aliens-pay}

Jedes Alien eines Dungeons zahlt, wenn es fällt, und lässt Beute fallen, wie das Alien des Spiels, nach dem es gebaut ist: ein Dungeon Goombah wie ein [Goombah](/wiki/04-Aliens/Goombah.md), ein Dungeon Crystalys und sein Twin wie ein [Crystalys](/wiki/04-Aliens/Crystalys.md), ein Dungeon Pirate wie der Pirate Boss aus dem [Pirate-Schwarm](/wiki/05-Swarms/Pirate-Swarm.md). Was die Zerstörung eines Aliens zahlt und fallen lässt, ist das, was das Original zahlt und fallen lässt, **mal dem Verhältnis ihrer Hülle und ihres Schilds zusammen**: Ein Alien, das so zäh ist wie sein Original, zahlt, was das Original zahlt; eines, das doppelt so zäh ist, zahlt doppelt so viel und lässt von jedem Gegenstand doppelt so viel fallen, und so weiter. Der Abschnitt jeder Alien-Art unter [Die Aliens](#the-aliens) nennt das Verhältnis und die Belohnung einer Zerstörung in jeder Stufe.

- **Wer bezahlt wird.** Die Piloten, die das Alien verletzt haben, nach dem Schaden, den sie angerichtet haben, wie bei den Aliens der Schwärme: Ein Pilot oder eine Gruppe, die es nur gestreift hat, bekommt nichts, eine Gruppe wird als eine bezahlt, und innerhalb einer Gruppe teilen die Mitglieder, die in der Nähe des Wracks sind und kürzlich gefeuert haben, das Bezahlte nach Level. Ein Pilot, der dem Alien keinen Schaden zugefügt hat, bekommt nichts dafür, egal wie nah er flog, und ein Alien, das kein Pilot verletzt hat, zahlt niemandem. Wer den Dungeon verlassen hat oder noch nicht lange genug drin war, bekommt für die Aliens nichts, und die anderen haben seinen Teil. Wer für die Stufe heute schon bezahlt wurde oder alle bezahlten Durchgänge der Woche hatte, wird für die Aliens trotzdem bezahlt, zu dem Satz, den das Original zahlt (siehe **Die Grenzen**), und das nimmt den Piloten, die die Regeln oben bezahlen, nichts weg. Eine Zerstörung verlangt keinen Anteil am Kampf: Das Alien verletzt zu haben ist der Anteil. Ist das Mitglied einer Gruppe, das am meisten Schaden angerichtet hat, zerstört oder nicht mehr auf der Karte, teilen die Mitglieder, die in der Nähe des Wracks sind und kürzlich gefeuert haben, ohne es.
- **Was bezahlt wird.** Credits, Thulium, Erfahrung und Ehre, einmal pro zerstörtem Alien. Bezahlt wird, was das Original in Alpha zahlt, in jeder Welt: Ein Dungeon hat keinen Welt-Multiplikator. Deine Booster, Formation und die Boni deines Clans zählen wie bei jeder Zerstörung, und die Erfahrung zählt wie die des Durchgangs für deine [PvE-Punkte](/wiki/03-Mechanics/Ranks.md#how-you-earn-pve-points).
- **Die Beute.** Sie wird mit den Chancen des Originals gewürfelt, nur der Echo Shard ist doppelt so wahrscheinlich und fällt gleich zu zweit, danach wird jede Menge mit dem Verhältnis multipliziert (ein Bruchteil einer Einheit ist eine Chance auf eine weitere). Sie fällt als Kiste am Wrack, zuerst für den Piloten mit dem meisten Schaden und seinen Clan, später für jeden auf der Karte, und dann ist sie weg. Hat die [Gruppe](/wiki/03-Mechanics/Groups.md) des Piloten mit dem meisten Schaden zwei oder mehr Piloten, die [sich einen Anteil verdient haben](/wiki/03-Mechanics/Cargo.md#personal-crates) und ihn bekommen können, wird die Beute stattdessen zu gleichen Teilen auf [persönliche Kisten](/wiki/03-Mechanics/Cargo.md#personal-crates) aufgeteilt, eine für jeden, jede zunächst nur für ihren Piloten, später für jeden auf der Karte. Ein Gruppenmitglied ohne verdienten Anteil oder das noch nicht lange genug drin ist, bekommt keine Kiste, ebenso wenig ein Pilot, den das Tages- oder Wochenlimit zurückhält, wenn auch ein nach den obigen Regeln bezahlter Pilot das Alien getroffen hat (siehe **Die Limits**). Andere Gruppen und allein fliegende Piloten werden für ihren Anteil bezahlt und bekommen aus dieser Beute keine Kiste. Die Karte fasst nur eine bestimmte Zahl von Kisten auf einmal, hol sie also ab, während du kämpfst; was auf der Karte liegt, wenn der Dungeon schließt, verschwindet mit ihm. Anders als die Gegenstände des Durchgangs ist das gewöhnliche Beute eines Aliens: Sie kann [in der Auktion verkauft](/wiki/03-Mechanics/Auction.md#marketable-items) werden, wenn der Gegenstand Handelbar ist.
- **Was nicht zahlt.** Der Kriegsherr zahlt keine Zerstörung, nur den Durchgang. Die Goombahs, die er ruft, zahlen nichts, weil der Ruf wiederkehrt, solange der Kampf dauert. Für [Missionen](/wiki/03-Mechanics/Quests.md#where-it-counts) zählen sie trotzdem, wie jeder Dungeon Goombah.
- **Keine Zerstörung des Spiels.** Eine Zerstörung in einem Dungeon zählt nicht für Erfolge, Zerstörungszähler, Wipe-Punkte, die PvE-Punkte einer Zerstörung, Drohnen oder P.E.T.s. Für Quests zählt sie nur in zwei Fällen ([Wo es zählt](/wiki/03-Mechanics/Quests.md#where-it-counts)): für einen Schritt, der die eigenen Aliens des Dungeons verlangt, etwa Dungeon Goombahs, und für einen Abschuss-Schritt, der keinen Sektor nennt: Dort zählt ein Dungeon Goombah als Goombah und ein Dungeon Crystalys oder sein Twin als Crystalys.
- **Die Grenzen.** Die Tages- und Wochengrenzen oben halten **den Durchgang** zurück und den eigenen Satz des Dungeons für seine Aliens, aber nicht die Belohnung der Aliens. Wer für die Stufe heute schon bezahlt wurde oder alle bezahlten Durchgänge der Woche hatte, wird für jedes Alien, das er verletzt, trotzdem bezahlt, was das Original zahlt: ohne Verhältnis von Hülle und Schild (der Twin und die Aliens der späteren Stufen sind zäher als ihre Originale, zahlen so einem Piloten also weniger als den anderen), ohne Echo-Shard-Bonus und ohne Weltmultiplikator, wie für alle hier. Sein Teil ist sein Anteil am gesamten Schaden, den er und die Piloten, die die Regeln oben bezahlen, angerichtet haben: Ein Fünftel davon ist ein Fünftel von dem, was das Original zahlt, und wie überall ist ein Anteil unter einem Zwanzigstel nichts. Das wird zusätzlich zu dem gezahlt, was die anderen Piloten bekommen, deren Teil sich nicht ändert. Haben nur solche Piloten das Alien verletzt, teilen sie sich seine ganze Belohnung nach Schaden, und seine Beute wird wie bei jedem Alien hier gelegt: als Kiste des Piloten mit dem meisten Schaden oder, innerhalb seiner Gruppe, als persönliche Kiste für jeden Piloten, der sich [einen Anteil verdient](/wiki/03-Mechanics/Cargo.md#personal-crates) hat; hat auch ein Pilot, den die Regeln oben bezahlen, es verletzt, gehört die Beute ihm, und ihnen bleibt allein die Belohnung. Ein Dungeon, der nicht abgeschlossen wird, zahlt seine Zerstörungen wie oben und für den Durchgang nichts.

## Die Belohnung der Clan-Bank {#clan-bank-reward}

Auch die Clan-Bank wird bezahlt, in Credits und nicht in Thulium, wenn der Clan eine Stufe zum ersten Mal in einer Saison schafft. Der Clan muss alt genug sein, und genug Piloten dieses Durchgangs müssen bezahlt werden. Die Bank wird pro Stufe einmal in einer Saison bezahlt.

<!-- dungeons-clan:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Stufe | Credits für die Clan-Bank |
| :--- | ---: |
| **Stufe 1** | 10.000.000 |
| **Stufe 2** | 20.000.000 |
| **Stufe 3** | 30.000.000 |
| **Verdorbener Dungeon** | 40.000.000 |

- **Alter des Clans**: Mindestens 3 T
- **Bezahlte Piloten**: Mindestens 3 im Dungeon

<!-- dungeons-clan:end -->

## Tipps {#tips}

- Räume die Welle einer Zone, bevor du versuchst, sie zu halten, und kämpfe im Ring, wenn Aliens hereinkommen.
- Bring die ganze Gruppe zu einer Zone: Je mehr Piloten im Ring stehen, desto schneller wird sie gehalten.
- Suche im Labyrinth die Crystalys und ihre Twins und erobere jede Beutezone: Die Tür des Kriegsherrn öffnet sich, wenn drei Viertel von ihnen tot sind und jede Beutezone erobert ist, und nicht früher. Die übrigen Aliens können warten oder auch zerstört werden.
- Nutze die Wände: Laser durchqueren sie nicht, die roten Ringe der Auren des Kriegsherrn enden an ihnen, und eine Wand stoppt auch die Raketen des Kriegsherrn.
- Spare eine EMP Charge für die Raketensalve auf.
- Ruft der Kriegsherr seine Goombahs, zerstöre sie zuerst: Er kann nicht verletzt werden, bis sie weg sind. Tritt in der Zone des Chaos aus dem Ring, bevor du schießt.
- Behalte die Uhr im Fenster Clan-Dungeon im Blick. Läuft die Zeit ab, scheitert der Dungeon und der Durchgang zahlt nichts.
