<!-- wiki-i18n source: 8e8fb2568c9172f1 -->
<!-- wiki-i18n title: Auktion -->
# Auktion {#auction}

Die Auktion ist der Markt der Piloten und zugleich die stündlichen Lose des Spiels, auf einer Seite des Stationsmenüs. Im Flug öffnet sie sich als Fenster: Die Schaltfläche **Auktion** (ein Auktionshammer) in der Symbolleiste oben links zeigt dieselbe Seite über dem Spiel, und Position und Größe des Fensters werden gemerkt. Sie funktioniert wie an der Station, nur dass Munition, Raketen und EMP Charges im Flug gezählt werden, du sie also von der Station aus einstellst (das Verkaufsblatt zeigt sie gesperrt, mit dem Grund); kaufen und bieten kannst du von überall. Sie hat fünf Bereiche. **Markt** zeigt, was andere Piloten verkaufen, und nach allen ihren Angeboten den Vorrat des fliegenden Händlers: jede Sorte, die die Auktion führt, zu einem Vielfachen des Shop-Preises, als Zeilen mit seinem Namen in Gold, einem **NPC**-Abzeichen und einem Unendlichkeitszeichen; was der Shop nicht verkauft, kostet so viel, dass der Kauf bei ihm der letzte Ausweg ist, und die seltenen Herstellungsressourcen noch einmal das Tausendfache ([Davidski](/wiki/03-Mechanics/Davidski.md)). **Kaufaufträge** zeigt, was Piloten kaufen möchten, und dort gibst du eigene Aufträge auf ([Kaufaufträge](#buy-orders)). **Lose** sind die eigenen Angebote des Spiels, drei pro Stunde. **Meine Angebote** zeigt, was du selbst verkaufst. **Verlauf** zeigt deine Verkäufe, deine Käufe und die Lose, die du gewonnen hast, und wie dein Handel gelaufen ist.

![The hourly Lots: the ammo, rockets and EMP Charges the Auction puts up every hour, for Credits](../../img/wiki-img/shots/auction-lots.jpg)
![A listing picked in the Auction: the lots to buy, the price and what it leaves of your daily limit; Davidski's stock is in the list as rows marked NPC](../../img/wiki-img/shots/auction-market.jpg)
![My listings: the open ones with their time left, and what was sold or cancelled recently](../../img/wiki-img/shots/auction-mine.jpg)
![The sell sheet: the item, the lot size, the currency, the price with its Minimum, Quick and Fair chips, the time and the fees](../../img/wiki-img/shots/auction-sell.jpg)
![The Auction in flight: its page opens in a window over the game, from the gavel button of the toolbar](../../img/wiki-img/shots/auction-window.jpg)

<!-- market-glance:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

- Du brauchst **Level 5**, um die Auktion zu nutzen: zum Einstellen, Kaufen und Bieten.
- Ein Angebot wird je Posten in ganzen Credits oder in ganzem Thulium bepreist (nicht beides) und nie unter dem Mindestpreis der Sorte. Einen **Höchstpreis gibt es nicht**.
- Ein Preis in Thulium beträgt mindestens den Mindestpreis in Credits geteilt durch 1.000, aufgerundet, und gilt nur für Sorten, deren Mindestpreis 1 Thulium oder mehr ergibt. Mehr macht der Kurs nicht: **1 Thulium = 1.000 Credits ist eine Regel für den Mindestpreis, kein Wechselkurs.** Nichts wird getauscht, kein Wert wird angezeigt, und Credits und Thulium werden nie zusammengezählt.
- 120 Sorten lassen sich einstellen, und 119 davon können auch in Thulium bepreist werden.
- Ein Angebot läuft 168 / 336 / 504 Stunden, wie du es wählst: Die Auswahl ist auf jedem Level dieselbe.
- Die **Einstellgebühr** beträgt 0,25 % des Preises für jeweils 24 Stunden Laufzeit, mindestens 50 Credits oder 1 Thulium. Du zahlst sie beim Einstellen; sie wird nie erstattet, auch nicht, wenn du das Angebot zurückziehst.
- Ab Level 10 beträgt die Einstellgebühr 0,4 %.
- Deine ersten 10 Angebote jedes UTC-Tages kosten gar keine Einstellgebühr, bei jeder Laufzeit und jedem Preis. Ein Angebot, das du zurückziehst, zählt trotzdem als eingestellt. Die Steuer eines Verkaufs ist bei jedem Angebot gleich.
- Die **Steuer** beträgt 5 % des Preises. Sie wird von dem abgezogen, was der Verkäufer erhält, wenn das Angebot verkauft wird.
- Einstellgebühr und Steuer werden vernichtet: Sie gehen an niemanden.
- Ab Saisontag 28 bis zum Wipe gibt es weder Einstellgebühr noch Steuer.
- Ab Saisontag 30 ist die Auktion bis zum Start der neuen Saison geschlossen: Nichts kann eingestellt, gekauft oder mit Geboten belegt werden. Deine Angebote kannst du weiterhin zurückziehen.
- Jede Währung hat ein eigenes Limit dafür, wie viel du in 24 Stunden verkaufen und wie viel du kaufen kannst (Leveltabelle unten). Gewonnene Lose zählen nicht mit.
- Zwischen zwei Piloten, von denen einer vom anderen kauft, gehen in 24 Stunden höchstens 32.000.000 Credits oder 160.000 Thulium über.

<!-- market-glance:end -->

## Handelbare Gegenstände {#marketable-items}

Verkaufen kannst du nur Gegenstände, die du **verdient** hast. Alles, was du verdienst, trägt im [Hangar](/wiki/03-Mechanics/Inventory.md#marketable-items) ein kleines Etikett, **Handelbar**: was du im All aufsammelst (Beute von Aliens, Schwärmen, Wardens und dem Schwarzen Loch: [Frachtkisten](/wiki/03-Mechanics/Cargo.md)), was eine Mission auszahlt ([Quests](/wiki/03-Mechanics/Quests.md#rewards)) und alles, was die Montage und die Schmiede herstellen. Was du im Shop **gekauft**, in einem Los gewonnen, auf dem Markt gekauft, bei [Davidski](/wiki/03-Mechanics/Davidski.md) gekauft, über einen Bonuscode, ein Einladungspaket oder das Starterpaket bekommen oder als Erstattung zurückerhalten hast, ist nicht handelbar und kann nie wieder verkauft werden, damit nichts nur zum Weiterverkauf gekauft wird. Auch die Platten aus der Schmiede des Skylab sind nicht handelbar; die Reinforced Plates, die eine Mission auszahlt, sind es. Auch die Munition und die Raketen, die der Munitionsdrucker und die Raketenfabrik des Skylab herstellen, sind nicht handelbar. Auch die Gegenstände, die die Wiederholung einer Mission zahlt, sind nicht handelbar.

Das Etikett ist eine Anzahl von Einheiten, kein Schalter: Ein Munitionsstapel kann gekaufte und verdiente Schuss enthalten, und die Karte zeigt „Handelbar (3 von 5)“. Wenn du einen Teil eines Stapels verbrauchst (Schießen, Herstellen), gehen zuerst die einfachen Einheiten weg, sodass die handelbaren am längsten halten. Beim Zusammenführen zweier Stücke in der [Schmiede](/wiki/06-Items/Forge.md#merge) bleibt das Etikett nur, wenn beide Stücke es hatten, und die Vorschau sagt das.

Der Chip **Nur Handelbares** im Hangar zeigt nur, was du verkaufen kannst, und der **Auktionshammer** neben dem Mülleimer eines markierten Gegenstands öffnet das Verkaufsblatt der Auktion dafür. In der Montage sagt ein Rezept, dessen Ergebnis handelbar ist, das dazu, und bei einem Material, das dir fehlt, öffnet ein Link die Auktion mit dem Namen im Suchfeld.

Als die Auktion kam (0.4.12), wurden die Ausrüstung, die du schon besaßt und die der Shop nicht verkauft, sowie die Ressourcen einmalig markiert. Nicht markiert wurden diese, weil der Shop sie einmal verkauft hat oder weil das, was du besitzt, gekaufte und verdiente Stücke mischt: der Quantum Laser III, die Absorption Shield Cells II und III, das Engine II, der Adaptive Core II, die Impulse Thrusters II und III, die beiden Reinforced Plates und die älteste Base CPU I jedes Piloten (die des Starterpakets). Neue davon, die du verdienst oder herstellst, sind markiert.

## Was verkauft werden kann {#what-can-be-sold}

<!-- market-kinds:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Typ | Sorten, die du verkaufen kannst | Anzahl |
| :--- | :--- | ---: |
| **Laser** | Quantum Laser I, Quantum Laser II, Quantum Laser III, Starfire-III, Helios Beam, Abyssal Lance | 6 |
| **Laserverstärker** | Damage Amp I, Crit Amp I, Penetration Amp I, Damage Amp II, Crit Amp II, Penetration Amp II, Damage Amp III, Crit Amp III, Penetration Amp III, Damage Amp IV, Crit Amp IV, Penetration Amp IV, Damage Amp V, Crit Amp V, Penetration Amp V | 15 |
| **Schildkerne** | Light Shield Core, Basic Shield Core, Heavy Shield Core, Void Aegis Core | 4 |
| **Triebwerke** | Engine I, Engine II, Engine III, Engine IV | 4 |
| **Adaptive Cores** | Adaptive Core I, Adaptive Core II, Adaptive Core III, Adaptive Core IV | 4 |
| **Schildzellen** | Absorption Shield Cell I, Capacity Shield Cell I, Absorption Shield Cell II, Capacity Shield Cell II, Absorption Shield Cell III, Capacity Shield Cell III, Absorption Shield Cell IV, Capacity Shield Cell IV, Absorption Shield Cell V, Capacity Shield Cell V | 10 |
| **Schubdüsen** | Impulse Thruster I, Momentum Thruster I, Impulse Thruster II, Momentum Thruster II, Impulse Thruster III, Momentum Thruster III, Impulse Thruster IV, Momentum Thruster IV, Impulse Thruster V, Momentum Thruster V | 10 |
| **Lasermunition** | Standard Battery (in Posten zu 100), Siphon Battery (in Posten zu 10), Advanced Plasma (in Posten zu 10), Siphon Battery II (in Posten zu 10), Antimatter Battery I (in Posten zu 10), Ultra Core (in Posten zu 10), Dark Matter Ammo I (in Posten zu 10), Antimatter Battery II, Experimental Fusion Core, Dark Matter Ammo II | 10 |
| **Raketen** | Ember I, Lancet I, Rivet I, Scatter I, Ember II, Lancet II, Rivet II, Scatter II, Ricochet, Ember III, Lancet III, Rivet III, Scatter III, Flares, Marking Rocket, Freeze Rocket, Toxic Rocket, EMP Rocket, Shield Breaker, Support Rocket, Cooldown Rocket | 21 |
| **Verbrauchsgüter** | EMP Charge, Energetic Wall II | 2 |
| **Extras** | Repair Drone I, Repair Drone II, Repair Drone III, Repair Drone IV, Cloaking CPU S, Base CPU I, Laser Optics I, Cloaking CPU M, Auto-Repair CPU, Cloaking CPU L, Auto-Rocket CPU, Laser Optics II, Base CPU II, Laser Optics III, Laser Optics IV, Rocket Launcher II, Laser Optics V, Repair Drone V, Rocket Launcher III, Rocket Launcher IV | 20 |
| **Hüllenpanzerung** | Hull Plating II, Hull Plating III, Hull Plating IV | 3 |
| **Ressourcen** | Cataclysite (in Posten zu 100), Ship Fragment (in Posten zu 100), Daraxium (in Posten zu 100), Nyxite (in Posten zu 100), Quorvium (in Posten zu 10), Reinforced Hull Plate (in Posten zu 10), Power Core, Velkonite Reinforced Plate, Dark Matter, Orvium Reinforced Plate, Void Alloy | 11 |

<!-- market-kinds:end -->

Schiffe, Drohnen, Drohnenformationen, Booster, Abos und [P.E.T.s](/wiki/03-Mechanics/Pets.md) können nie verkauft werden, ebenso wenig die Ancient Control Unit, die Erze Velkonite und Orvium, die Dark Matter Plate, die Jump CPU, die Extra Slots CPUs, die P.E.T. Station I bis III, die drei Cluster Chunks, die Energetic Wall I, die N.U.K.E. und die N.I.K.E. Dark Matter Plates gibt es in der Auktion gar nicht, weder als Ware noch als Preis. Ein Gegenstand, der ausgerüstet, in einen anderen Gegenstand eingesetzt, im Triebwerks- oder Verteidigungsmodul deines Skylab eingebaut ist, Module enthält oder im [Transport-Cache](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-) liegt, kann nicht eingestellt werden, ebenso wenig eine benutzte Cloaking CPU, EMP Charge oder Base CPU. Munition und Raketen werden von der Station aus verkauft: Lande zuerst dein Schiff.

## Verkaufen {#selling}

Drücke **Gegenstand verkaufen** (oder den Auktionshammer im Hangar), wähle, was du verdient hast (ein Auswahlmenü für Kategorien grenzt die Liste ein, mit denselben Kategorien wie im Markt), entscheide dich für Credits oder Thulium, lege den Preis eines Postens fest und wie lange das Angebot läuft: 7, 14 oder 21 Tage (das Blatt beginnt mit 7). Das Blatt zeigt den Mindestpreis, drei Chips, die einen Preis eintragen (**Minimum**; **Schnellverkauf**, einen unter dem niedrigsten Angebot im Moment; und **Fair**, der Preis des letzten Verkaufs), sowie Einstellgebühr, Steuer und das, was du erhältst, noch bevor du einstellst. Unter dem Preis zeigt **Ähnliche Angebote** in einem Diagramm, was die anderen Piloten für denselben Gegenstand mit derselben Verzauberung verlangen, in der Währung, die du gewählt hast: Dein Preis ist eine Linie darin, das Günstigste und der Median der anderen, der Mindestpreis, der letzte Verkauf und der Preis im Shop sind markiert, eine Zeile in Worten sagt, wo dein Preis stünde, und darunter stehen die drei günstigsten Angebote (bei weniger als drei anderen Angeboten tritt eine einfache Liste an die Stelle des Diagramms). Die **Diagramm-Schaltfläche** eines offenen Angebots in Meine Angebote öffnet dasselbe Diagramm für dieses Angebot. Ein Stück ist ein Posten zu eins; Munition und manche Ressourcen werden in Posten zu 10 oder 100 verkauft, und du verkaufst eine ganze Zahl von Posten. Was du einstellst, verlässt dein Inventar und wird vom Server gehalten, bis es sich verkauft, du es zurückziehst oder es abläuft; dann kommt es mit seinem Etikett zurück. Du kannst jederzeit zurückziehen, auch in den letzten Tagen einer Saison. Ein Angebot ist eine Momentaufnahme: Um einen Preis zu ändern, ziehe das Angebot zurück und stelle es neu ein (die Einstellgebühr wird dann erneut fällig). Ein geschmiedetes Stück zeigt das Blatt so, wie das Angebot es tragen wird: die Boni seiner Sockel mit den Rissen darauf und seine Integrität.

Jede Sorte hat einen **Mindestpreis**, und es gibt **keinen Höchstpreis**: Verlange, was du willst. Die Tabelle zeigt den Mindestpreis einiger Sorten.

<!-- market-bands:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Sorte | Verkauft in Posten zu | Mindestpreis, Credits | Mindestpreis, Thulium |
| :--- | ---: | ---: | ---: |
| Quantum Laser II | 1 | 32.000 | 32 |
| Quantum Laser III | 1 | 220.000 | 220 |
| Helios Beam | 1 | 1.800.000 | 1.800 |
| Absorption Shield Cell IV | 1 | 1.700.000 | 1.700 |
| Heavy Shield Core | 1 | 1.300.000 | 1.300 |
| Impulse Thruster IV | 1 | 1.600.000 | 1.600 |
| EMP Charge | 1 | 40.000 | 40 |
| Cloaking CPU S | 1 | 400.000 | 400 |
| Ultra Core | 10 | 800 | 1 |
| Lancet I | 1 | 200 | 1 |
| Ship Fragment | 100 | 600 | 1 |
| Dark Matter | 1 | 33.000 | 33 |

<!-- market-bands:end -->

Ein Preis in Thulium folgt einer einzigen Regel: der Mindestpreis in Credits geteilt durch den Kurs, aufgerundet. Der Kurs ist kein Wert, den das Spiel dem Thulium beimisst. Er legt nur fest, wie der Mindestpreis in Thulium berechnet wird, und deshalb kann ein Angebot in Thulium für einen Piloten mit Thulium günstig sein. Die meisten Verkäufer werden Credits verlangen. Jede Sorte außer **Quorvium** kann in Thulium bepreist werden, auch die günstigen (Munition, Raketen, die gewöhnlichen Ressourcen): Ihr Mindestpreis ist dann 1 Thulium, der kleinste Schritt. Nur Quorvium gibt es allein in Credits, weil 1 Thulium mehr wäre, als ein Posten davon wert ist.

Deine **offenen Angebote** (und ein Angebot, das ein Admin angehalten hat) belegen Plätze. Mit steigendem Level bekommst du mehr Plätze, bis zu einem Höchstwert, und du darfst pro Tag mehr verkaufen und kaufen. Wie lange ein Angebot laufen darf, ist auf jedem Level gleich.

<!-- market-limits:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Level | Offene Angebote | Längste Laufzeit | Pro Tag, Credits (Verkauf / Kauf) | Pro Tag, Thulium (Verkauf / Kauf) | Einstellgebühr je 24 h |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 5 | 20 | 504 h | 90.000.000 / 18.000.000 | 450.000 / 90.000 | 0,25 % |
| 6 | 40 | 504 h | 120.000.000 / 24.000.000 | 600.000 / 120.000 | 0,25 % |
| 7 | 70 | 504 h | 150.000.000 / 30.000.000 | 750.000 / 150.000 | 0,25 % |
| 8 | 100 | 504 h | 170.000.000 / 34.000.000 | 850.000 / 170.000 | 0,25 % |
| 9 | 100 | 504 h | 200.000.000 / 40.000.000 | 1.000.000 / 200.000 | 0,25 % |
| 10 | 100 | 504 h | 300.000.000 / 60.000.000 | 1.500.000 / 300.000 | 0,4 % |
| 11 | 100 | 504 h | 300.000.000 / 60.000.000 | 1.500.000 / 300.000 | 0,4 % |
| 12 | 100 | 504 h | 300.000.000 / 60.000.000 | 1.500.000 / 300.000 | 0,4 % |
| 13 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4 % |
| 14 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4 % |
| 15 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4 % |
| 16 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4 % |
| 17 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4 % |
| 18 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4 % |
| 19 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4 % |
| 20 und höher | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4 % |

<!-- market-limits:end -->

## Gebühren {#fees}

Ein Angebot kostet eine **Einstellgebühr**, die beim Einstellen fällig wird und nie erstattet wird, und ein Verkauf kostet eine **Steuer**, die von dem abgezogen wird, was der Verkäufer erhält. Beide werden in der Währung des Angebots gezahlt und **vernichtet**: Sie gehen an niemanden, also gewinnt keiner dadurch, dass er mit sich selbst handelt. Deine **ersten zehn Angebote jedes UTC-Tages** kosten gar keine Einstellgebühr, bei jeder Laufzeit und jedem Preis; ein Angebot, das du zurückziehst, zählt trotzdem als eingestellt, und die Steuer eines Verkaufs ist bei jedem Angebot gleich. Ein Angebot, das das Ende der Saison abkürzt, zahlt die Einstellgebühr für die Tage, die es läuft, nicht für die gewählte Zeit. In den letzten zwei Tagen einer Saison gibt es weder Einstellgebühr noch Steuer. Ein Kaufauftrag zahlt dieselbe Einstellgebühr, wenn er aufgegeben wird, und der Verkäufer, der ihn erfüllt, zahlt die Steuer ([Kaufaufträge](#buy-orders)).

<!-- market-fees:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Angebot | Preis | Einstellgebühr | Steuer | Der Verkäufer erhält |
| :--- | ---: | ---: | ---: | ---: |
| Quantum Laser III: Level 6, 168 h | 220.000 Credits | 3.850 Credits | 11.000 Credits | 209.000 Credits |
| Quantum Laser III: Level 10, 336 h | 220 Thulium | 13 Thulium | 11 Thulium | 209 Thulium |
| Helios Beam: Level 12, 504 h | 2.500.000 Credits | 210.000 Credits | 125.000 Credits | 2.375.000 Credits |
| Helios Beam: Level 12, 504 h, in den letzten Tagen einer Saison | 2.500.000 Credits | 0 Credits | 0 Credits | 2.500.000 Credits |

<!-- market-fees:end -->

Deine Fähigkeit **Commerce** nimmt bis zur Hälfte von der Einstellgebühr deiner Angebote und Kaufaufträge ab (aufgerundet, nie auf null). Die Steuer ist für alle gleich, und die Tabelle oben zeigt den Wert eines Piloten auf dem ersten Level. Jeder Verkauf und jeder erfüllte Kaufauftrag trainiert die Fähigkeit, beim Verkäufer wie beim Käufer.

## Kaufen {#buying}

Der **Markt** zeigt, was andere Piloten verkaufen. Grenze die Liste mit den **Kategorie-Chips** ein (einer für jede Art von Gegenstand, mit der Zahl der Angebote darin), suche nach Namen, filtere nach Verzauberung und Währung und sortiere nach Preis, danach, was zuerst endet, oder danach, was am neuesten ist. Wähle ein Angebot, um zu sehen, was es ist, wer es verkauft, wie lange es läuft und wie sein Preis zum letzten Verkauf, zum niedrigsten Preis im Moment und zum Preis im Shop steht. Ein Stapel wird in ganzen Posten gekauft. Ein großer Kauf fragt noch einmal nach. Der Verkäufer wird sofort bezahlt, abzüglich der Steuer; du zahlst weder Einstellgebühr noch Steuer. Was du kaufst, ist **nicht handelbar**: Die Seite sagt neben **Kaufen für …** „Du erhältst: nicht handelbar“, weil nur verkauft werden kann, was du verdienst. Dein eigenes Angebot kannst du nicht kaufen. Ein Angebot, das sich verkauft, während du es ansiehst, meldet „Dieses Angebot ist nicht mehr da.“

**Davidskis Zeilen** stehen nach den Angeboten der Piloten. Jede Sorte, die er verkauft, hat eine Zeile in Credits und eine in Thulium, mit seinem Namen in Gold, einem **NPC**-Abzeichen und einem Unendlichkeitszeichen für die Menge und die Restzeit: Sein Vorrat geht nie zur Neige, und er schließt nie. Die Suche, die Kategorie-Chips und die Filter nach Verzauberung und Währung grenzen seine Zeilen ein wie jedes Angebot (seine Gegenstände sind Standard, daher zeigt keine andere Verzauberung sie); in jeder Sortierung, **Niedrigster Preis**, **Endet bald** oder **Neueste**, kommen sie nach dem letzten Angebot eines Piloten, so billig sie auch sind, und innerhalb jeder der beiden Gruppen gilt deine Sortierung. Die Liste lädt seitenweise, daher erscheinen sie erst, wenn die letzte Seite der Angebote der Piloten geladen ist: Drücke **Mehr anzeigen**, bis es verschwindet. Wähle eine, und **Kaufen für …** geht an ihn, nicht an einen Piloten ([Davidski](/wiki/03-Mechanics/Davidski.md#buying-from-him)): Seine Preise sind ein Vielfaches des Shop-Preises, das tägliche Kauflimit zählt ihn nicht mit, es gibt keinen Verkäufer, der bezahlt wird, und was du bekommst, ist nicht handelbar. Er steckt in keinem Preishinweis, im Verlauf und in keiner Statistik; die gehören den Piloten.

## Kaufaufträge {#buy-orders}

Ein **Kaufauftrag** ist der Markt andersherum. Statt zu warten, bis ein Pilot einstellt, was du brauchst, sagst du, was du willst, wie viele Posten und was du für einen Posten zahlst, und jeder Pilot, der es hat, kann es dir verkaufen. Der Bereich **Kaufaufträge** hat zwei Ansichten: **Gesucht**, die Aufträge der anderen Piloten, und **Meine Aufträge**, deine eigenen. Du brauchst Level 5, wie für alles in der Auktion.

**Einen Auftrag aufgeben.** Drücke **Neuer Kaufauftrag**, wähle die Sorte, die Zahl der Posten, Credits oder Thulium, den Preis für einen Posten und wie lange der Auftrag läuft: 7, 14 oder 21 Tage. Der Preis liegt nie unter dem Mindestpreis der Sorte, und es gibt keinen Höchstpreis; Thulium steht denselben Sorten offen wie bei einem Angebot. Bevor du aufgibst, zeigt das Blatt, was es kostet: Der **ganze Preis wird festgehalten**, also sofort von deinem Konto genommen (die Seite zählt ihn unter **In Aufträgen**), und eine **Einstellgebühr** wie bei einem Angebot wird gezahlt und vernichtet. Deine ersten zehn Einstellungen jedes UTC-Tages, Angebote und Aufträge zusammen, kosten keine Einstellgebühr. Das Blatt warnt dich in Worten, wenn schon Angebote zu deinem Preis oder darunter da sind (dann ist Kaufen billiger), wenn dein Preis weit über dem niedrigsten Angebot liegt, wenn dein Guthaben zu klein ist oder alle Plätze belegt sind, und ein großer Auftrag fragt noch einmal nach. Aufträge haben Plätze wie Angebote, mit denselben Zahlen je Level (die Tabelle unter Verkaufen), getrennt von deinen Angeboten gezählt, und ein Auftrag darf nicht mehr wert sein als dein ganzes Tageslimit fürs Kaufen.

**Nur Standard-Gegenstände.** Ein Auftrag verlangt Gegenstände der Stufe Standard: nicht geschmiedet, also kein erwachtes, resonantes, strahlendes oder aufgestiegenes Stück und keine ausgewürfelten Boni. Ein Preis muss eine Sache meinen, und ein geschmiedetes Stück ist jedes Mal etwas anderes. Geschmiedete Stücke verkaufen sich weiter als Angebote, mit ihrer Verzauberung und ihren Boni sichtbar. Ihre Integrität wird ebenfalls angezeigt, und ein Stück mit einem offenen Angebot der Schmiede lässt sich erst einstellen, wenn du daraus gewählt hast; ein tagelang liegengelassenes Angebot wird entschieden, wenn du das Stück in der Schmiede auswählst, die Auktion selbst entscheidet es nie ([Schmiede](/wiki/06-Items/Forge.md#sockets)).

**Wenn er erfüllt wird.** Ein Pilot, der an deinen Auftrag verkauft, wird sofort bezahlt, und du bekommst die Gegenstände sofort, mit einem Toast und einem eigenen Ton; eine Folge von Erfüllungen ist ein Toast. Die Gegenstände sind **nicht handelbar**, wie alles, was du kaufst. Der Auftrag bleibt für die noch gewünschten Posten offen, bis er erfüllt ist, du ihn zurückziehst oder er abläuft. Du kannst jederzeit zurückziehen, auch in den letzten Tagen einer Saison: Der Preis der übrigen Posten kommt ganz zurück. Die Einstellgebühr kommt nicht zurück, und niemand erhält sie: Sie wird vernichtet.

**An einen Auftrag verkaufen.** Wähle unter **Gesucht** einen Auftrag und drücke **Verkaufen**. Das Blatt listet deine passenden Gegenstände und bei jedem, der nicht passt, den Grund; ein Zähler stellt die Zahl der Posten ein, und **Du erhältst** zeigt, was du bekommst: den Preis **abzüglich der Steuer von 5 %**, die der Käufer nicht zahlt. Der Chip **Ich kann liefern** zeigt nur die Aufträge, die du aus deinem Hangar erfüllen könntest. Was einen Auftrag erfüllt, muss handelbar (verdient, nicht gekauft) und Standard sein und darf nicht angelegt, in einen anderen Gegenstand eingebaut, im Transport-Cache oder mit Modulen bestückt sein; ein Cloaking CPU, ein EMP Charge oder ein Base CPU darf nicht benutzt worden sein. Munition, Raketen und EMP Charges verkaufst du von der Station aus, wie bei einem Angebot. Deinen eigenen Auftrag kannst du nicht erfüllen, und ein Auftrag, der erfüllt wird, während du ihn ansiehst, meldet „Dieser Kaufauftrag ist nicht mehr da.“ Das Verkaufsblatt eines Gegenstands, den du einstellen willst, zeigt den besten offenen Auftrag dafür, damit du stattdessen an ihn verkaufen kannst.

**Die Limits.** Ein Auftrag nutzt die Limits eines Angebots und eines Verkaufs: Level 5, die Plätze, die Tageslimits und das Limit zwischen zwei Piloten. Eine Erfüllung zählt zum Tageslimit des Käufers fürs Kaufen und zum Tageslimit des Verkäufers fürs Verkaufen, jedes in seiner eigenen Währung; darum kann eine Erfüllung abgelehnt werden, wenn der Käufer oder du eines erreicht hast. Die Tragegrenze für Raketen und EMP Charges zählt, was du bestellt hast: Du kannst nicht mehr bestellen, als du tragen darfst.

**Gebühren.** Der Käufer zahlt die Einstellgebühr, wenn der Auftrag aufgegeben wird, für die Tage, die der Auftrag läuft, und der Verkäufer zahlt die Steuer bei jeder Erfüllung. Beides wird in der Währung des Auftrags gezahlt und **vernichtet**. In den letzten zwei Tagen einer Saison gibt es keins von beiden. Ein Auftrag, den niemand erfüllt, kostet seine Einstellgebühr und sonst nichts.

**Rückzahlung.** Wird ein Auftrag zurückgezogen, läuft er ab, wird er von einem Administrator abgebrochen oder endet er mit dem Wipe, geht der Preis der noch gewünschten Posten ganz auf dein Konto zurück. Aufträge treffen nie von selbst auf Angebote: Willst du ein eingestelltes Stück zu seinem Preis, kaufe es.

## Limits

Jede Währung hat ein eigenes Tageslimit dafür, wie viel du verkaufen und wie viel du kaufen kannst, gezählt über die letzten 24 Stunden, und ein Limit dafür, was zwischen zwei Piloten fließt, damit ein zweiter Account kein schneller Weg ist, ein Vermögen zu verschieben. Credits und Thulium werden nie zusammengezählt: Wer für Thulium verkauft, verbraucht sein Thulium-Limit und sonst nichts. Das Verkaufsblatt warnt dich, wenn ein Verkauf dein Tageslimit fürs Verkaufen überschreiten würde, und wenn ein Kauf dein Tageslimit fürs Kaufen überschreiten würde, sagt der Markt es dir und sperrt **Kaufen für …**. Die Limits wachsen mit dem Level, und Premium ändert keines davon. Gewonnene Lose zählen nicht mit.

Das Verkaufslimit ist ein **gleitendes Fenster**, kein Zurücksetzen zu einer festen Uhrzeit: Jeder Verkauf zählt ab dem Moment, in dem er stattfindet, 24 Stunden lang mit und fällt dann aus der Summe, und nur sein eigener Betrag kommt zurück. Die Auktion zeigt dir, wie viel davon du verbraucht hast: eine Plakette in der Kopfzeile der Seite, sofern die Seite breit genug dafür ist (was du verkauft hast und dein Limit, für die Währung, von der du mehr verbraucht hast; fahre darüber, um beide Währungen zu sehen und wann dein ältester Verkauf nicht mehr mitzählt) und eine Karte oben im Verkaufsblatt und im Verkauf an einen Kaufauftrag, für die Währung, in der du verkaufst. Ab 80 % des Limits wird sie gelb, am Limit rot. Ein Angebot, das mehr wert ist als dein ganzes Limit, wird abgelehnt. Ein Angebot, das das Limit überschreiten würde, ist erlaubt, kann sich aber erst verkaufen, wenn ältere Verkäufe nicht mehr mitzählen, und die Schaltfläche **Verkaufen** eines Verkaufs an einen Kaufauftrag wartet, wenn der Verkauf das Limit überschreiten würde. Einige Sorten, die Laser Optics VI und der Rocket Launcher V, lassen sich auf keinem Level verkaufen: Ihr Mindestpreis liegt über dem, was das höchste Level an einem Tag verkaufen kann, oder über dem, was zwischen zwei Piloten fließen kann. Sie bleiben in der Liste des Verkaufsblatts, ausgegraut, mit dem Grund: „Auf keinem Level verkäuflich“.

Raketen in einem Angebot, in einem Los, das du anführst, und in deinem Frachtraum zählen alle zur größten Zahl einer Rakete, die du tragen darfst: Mit einem Angebot lässt sich nicht mehr tragen, als der Stapel des Shops erlaubt.

## Meine Angebote und Verlauf {#my-listings-and-history}

**Meine Angebote** zeigt deine Plätze und jedes Angebot mit seinem Zustand (offen, verkauft, abgebrochen, abgelaufen, zurückgegeben oder angehalten), einer Schaltfläche **Zurückziehen**, einer **Diagramm-Schaltfläche**, die deinen Preis neben das stellt, was die anderen Piloten für den Gegenstand verlangen, **Erneut einstellen** für ein beendetes und einem Chip **Unterboten**, wenn ein anderes Angebot derselben Sache weniger verlangt. Ein Angebot, das abgelaufen ist, kommt von selbst in dein Inventar zurück. Der **Verlauf** beginnt mit deinem Handel der letzten 30 Tage: deine Verkäufe und Käufe, was du eingenommen und ausgegeben hast, die Gebühren und Steuern, die du bezahlt hast, dein Gesamtergebnis, dein bester Verkauf, dein durchschnittlicher Verkauf und der Gegenstand, den du am meisten gehandelt hast, dazu zwei Liniendiagramme: deine Einnahmen pro Tag und dein Ergebnis bisher (für Credits oder für Thulium, jeweils eines). Darunter steht die Liste dessen, was du verkauft, gekauft und gewonnen hast, samt Steuer. Das Spiel bewahrt das Hauptbuch der Auktion 90 Tage auf. Deine Kaufaufträge haben eine eigene Liste, **Meine Aufträge**, mit der erfüllten Menge jedes Auftrags, dem noch festgehaltenen Preis, der Restzeit und **Zurückziehen**; der Verlauf zeigt eine Erfüllung wie einen gewöhnlichen Verkauf oder Kauf.

Du erfährst, wenn etwas verkauft wird oder dein Auftrag erfüllt wird: durch einen Toast, den Ton der Auktion und den neuen Kontostand, und durch ein Zeichen am Eintrag der Auktion, solange die Seite geschlossen ist. Eine Folge von Verkäufen ist ein Toast. Die Auktion hat eigene leise Töne, einen für alles, was du dort tust oder was dir dort geschieht (Einstellen, Beenden, ein Verkauf, ein Gebot, überboten werden, gewinnen, einen Auftrag aufgeben, ein erfüllter Auftrag, an einen Auftrag verkaufen), und sie folgen der Lautstärke der Oberfläche.

## Die stündlichen Lose {#the-hourly-lots}

Die Lose sind die eigenen Angebote des Spiels: Munition, Raketen und EMP Charges, drei Lose jede Stunde (zwölf sind gleichzeitig offen), auf Gebote. Sie sind eine Möglichkeit, Munition günstiger zu bekommen, als der Shop sie verlangt, und eine Senke: Das Gewinngebot wird vernichtet. Es öffnen nur die Lose aus der Tagestabelle unten (nie x1- oder x4-Munition, nie Siphon Batteries, nie eine Rakete der Stufe I, die der Shop verkauft, und nie eine besondere Rakete). Die Raketenlose sind Raketen der Stufen II und III, die der Shop nicht verkauft. **Auf jedes Los wird in Credits geboten**, was auch immer der Shop für die Ware verlangt: Ein Los mit Waren, die der Shop für Thulium verkauft (zum Beispiel die x2- und x3-Munition und die EMP Charge), öffnet mit dem Wert dieses Thulium-Preises in Credits, zu 200 Credits pro Thulium, sodass du auf jedes Los ganz ohne Thulium bieten kannst. Du kannst auf jedes Los bieten, egal was du schon trägst: Ein gewonnenes Los gehört dir ganz, auch wenn es dich über den Stapel hebt, den dir der Shop zu kaufen erlaubt.

<!-- market-lots:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

- Zu Beginn jeder UTC-Stunde öffnen 3 neue Lose, jedes mit anderer Ware, und jedes bleibt 4 Stunden offen, sodass 12 gleichzeitig offen sind.
- Jede Welt hat ihre eigenen Lose: Alpha, Beta und Gamma bekommen diese Lose zu jeder Stunde, zur selben Stunde mit anderen Waren, in einer Größe, die sich nach den Piloten der jeweiligen Welt richtet. Du siehst, bietest auf und gewinnst nur die Lose der Welt, in der du fliegst. Der Markt und die Kaufaufträge sind für alle drei Welten gemeinsam.
- Das Startgebot beträgt 20 % des Shop-Preises der Ware. Jedes weitere Gebot muss mindestens 5 % über dem Höchstgebot liegen und mindestens 100 Credits mehr betragen.
- Eine Rakete der Stufe II oder III, die der Shop nicht verkauft, beginnt bei 20 % ihres Werts, dem Preis ihrer Herstellung.
- Dein Gebot wird sofort bezahlt und gehalten. Wirst du überboten, bekommst du es sofort zurück.
- Ein Gebot in den letzten 2 min eines Loses verschiebt dessen Ende auf 2 min nach dem Gebot, höchstens 5-mal.
- Was du gewinnst, ist zum Fliegen da, nicht zum Handeln: Es ist nie handelbar. Das Gewinngebot wird vernichtet. Auf ein Los, auf das niemand bietet, wird nichts verkauft, und es kostet niemanden etwas.
- Wie groß ein Los ist, richtet sich nach den Piloten ab Level 5, die in den letzten 3 Tagen in die Auktion geschaut haben: Bei keinem sind es 10 % der Größe in der Tabelle, ab 30 die volle Größe, in Schritten von 500 bei Munition, 50 bei Raketen und 1 bei EMP Charges.
- In den letzten 6 Stunden einer Saison wird kein Los mehr gemacht. Der Wipe bricht die noch offenen Lose ab, und jedes Gebot geht zurück.

<!-- market-lots:end -->

<!-- market-day:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| UTC-Stunde | Los | Volle Größe | Startgebot bei voller Größe |
| :--- | :--- | ---: | ---: |
| 00:00 | Scatter II | 450 | 126.180 Credits |
| 00:00 | Advanced Plasma | 50.000 | 1.000.000 Credits |
| 00:00 | Ultra Core | 10.000 | 400.000 Credits |
| 01:00 | Advanced Plasma | 25.000 | 500.000 Credits |
| 01:00 | Ultra Core | 50.000 | 2.000.000 Credits |
| 01:00 | Scatter II | 450 | 126.180 Credits |
| 02:00 | Lancet II | 4.450 | 1.247.780 Credits |
| 02:00 | Advanced Plasma | 10.000 | 200.000 Credits |
| 02:00 | EMP Charge | 5 | 100.000 Credits |
| 03:00 | EMP Charge | 5 | 100.000 Credits |
| 03:00 | Advanced Plasma | 50.000 | 1.000.000 Credits |
| 03:00 | Lancet II | 4.450 | 1.247.780 Credits |
| 04:00 | Ultra Core | 25.000 | 1.000.000 Credits |
| 04:00 | Advanced Plasma | 25.000 | 500.000 Credits |
| 04:00 | Rivet II | 4.450 | 1.247.780 Credits |
| 05:00 | Rivet III | 550 | 495.880 Credits |
| 05:00 | Advanced Plasma | 25.000 | 500.000 Credits |
| 05:00 | EMP Charge | 5 | 100.000 Credits |
| 06:00 | Advanced Plasma | 10.000 | 200.000 Credits |
| 06:00 | Ultra Core | 50.000 | 2.000.000 Credits |
| 06:00 | Ember III | 550 | 495.660 Credits |
| 07:00 | Advanced Plasma | 50.000 | 1.000.000 Credits |
| 07:00 | Ultra Core | 25.000 | 1.000.000 Credits |
| 07:00 | Rivet III | 550 | 495.880 Credits |
| 08:00 | Ember II | 4.450 | 1.247.780 Credits |
| 08:00 | Advanced Plasma | 10.000 | 200.000 Credits |
| 08:00 | EMP Charge | 5 | 100.000 Credits |
| 09:00 | Ultra Core | 50.000 | 2.000.000 Credits |
| 09:00 | Advanced Plasma | 25.000 | 500.000 Credits |
| 09:00 | Lancet III | 150 | 135.240 Credits |
| 10:00 | Scatter III | 550 | 495.880 Credits |
| 10:00 | Advanced Plasma | 25.000 | 500.000 Credits |
| 10:00 | EMP Charge | 5 | 100.000 Credits |
| 11:00 | EMP Charge | 5 | 100.000 Credits |
| 11:00 | Advanced Plasma | 50.000 | 1.000.000 Credits |
| 11:00 | Lancet II | 4.450 | 1.247.780 Credits |
| 12:00 | Advanced Plasma | 50.000 | 1.000.000 Credits |
| 12:00 | Ultra Core | 25.000 | 1.000.000 Credits |
| 12:00 | Scatter III | 550 | 495.880 Credits |
| 13:00 | Lancet III | 150 | 135.240 Credits |
| 13:00 | Advanced Plasma | 50.000 | 1.000.000 Credits |
| 13:00 | Ultra Core | 10.000 | 400.000 Credits |
| 14:00 | Ultra Core | 10.000 | 400.000 Credits |
| 14:00 | Advanced Plasma | 50.000 | 1.000.000 Credits |
| 14:00 | Ember II | 4.450 | 1.247.780 Credits |
| 15:00 | Advanced Plasma | 25.000 | 500.000 Credits |
| 15:00 | Ultra Core | 50.000 | 2.000.000 Credits |
| 15:00 | Lancet III | 150 | 135.240 Credits |
| 16:00 | Ultra Core | 50.000 | 2.000.000 Credits |
| 16:00 | Advanced Plasma | 10.000 | 200.000 Credits |
| 16:00 | Ember III | 550 | 495.660 Credits |
| 17:00 | Rivet II | 4.450 | 1.247.780 Credits |
| 17:00 | Advanced Plasma | 10.000 | 200.000 Credits |
| 17:00 | EMP Charge | 5 | 100.000 Credits |
| 18:00 | Advanced Plasma | 50.000 | 1.000.000 Credits |
| 18:00 | Ultra Core | 25.000 | 1.000.000 Credits |
| 18:00 | Scatter III | 550 | 495.880 Credits |
| 19:00 | Ember III | 550 | 495.660 Credits |
| 19:00 | Advanced Plasma | 25.000 | 500.000 Credits |
| 19:00 | EMP Charge | 5 | 100.000 Credits |
| 20:00 | Ultra Core | 25.000 | 1.000.000 Credits |
| 20:00 | Advanced Plasma | 25.000 | 500.000 Credits |
| 20:00 | Rivet II | 4.450 | 1.247.780 Credits |
| 21:00 | Advanced Plasma | 25.000 | 500.000 Credits |
| 21:00 | Ultra Core | 25.000 | 1.000.000 Credits |
| 21:00 | Rivet III | 550 | 495.880 Credits |
| 22:00 | Advanced Plasma | 10.000 | 200.000 Credits |
| 22:00 | Ultra Core | 50.000 | 2.000.000 Credits |
| 22:00 | Scatter II | 450 | 126.180 Credits |
| 23:00 | EMP Charge | 5 | 100.000 Credits |
| 23:00 | Advanced Plasma | 50.000 | 1.000.000 Credits |
| 23:00 | Ember II | 4.450 | 1.247.780 Credits |

<!-- market-day:end -->

Wenn wenige Piloten die Auktion nutzen, sind die Lose klein, damit einer Handvoll Piloten nicht jede Stunde Tausende Schuss angeboten werden; sie wachsen, je mehr Piloten hinschauen.

**Bieten mit einem Maximalgebot.** Schalte im Gebotsfenster *Automatisch bieten bis zu einem Maximalgebot* ein und gib ein, wie viel du höchstens zahlen willst. Die Auktion bietet dann für dich: Sie nimmt das niedrigste Gebot, das das Los annimmt, und wenn dich jemand überbietet, bietet sie erneut, jeweils um die kleinste Erhöhung über dem Höchstgebot, bis zu deinem Maximalgebot und nicht weiter. Das Gebot, mit dem du vorn liegst, ist das niedrigste, das das nächstbeste Maximalgebot schlägt, nicht dein Maximalgebot: Bei Maximalgeboten von 500 und 800 Credits auf einem Los, das bei 100 begann, liegt das höhere bei 600 vorn, nicht bei 800. Sind zwei Maximalgebote gleich, gewinnt das, das zuerst gesetzt wurde. Dein ganzes Maximalgebot wird beim Setzen von deinem Guthaben gebunden, daher kann kein automatisches Gebot an fehlendem Geld scheitern; wenn das Los endet, zahlst du nur das Gewinngebot und der Rest kommt zurück, und wenn dein Maximalgebot überboten wird, kommt alles sofort zurück und du wirst benachrichtigt. Auf einem Los, bei dem du vorn liegst, erhöht der Knopf **Maximalgebot** dein Maximalgebot jederzeit oder senkt es bis auf dein aktuelles Gebot. Ein Maximalgebot zu setzen ist kein Gebot, aber jedes Gebot zählt für die Verlängerungsregel, auch das der Auktion. Das Setzen eines Maximalgebots hat einen eigenen leisen Ton auf der Lautstärke der Soundeffekte.

## Die Saison und der Wipe {#the-season-and-the-wipe}

Die Auktion folgt der Saison (siehe [Wipe-Zeitleiste](/wiki/03-Mechanics/Wipe-Timeline.md)). In den letzten zwei Tagen gibt es keine Gebühren. Ab Tag 30, wenn der fünfminütige Countdown des Wipes beginnt, ist sie geschlossen: Nichts wird eingestellt, gekauft, bestellt oder geboten, ein Los, das dann endet, wird abgebrochen und sein Gebot zurückgegeben, und deine eigenen Angebote kannst du weiterhin zurückziehen. Ein Angebot läuft nie über das Ende der Saison hinaus.

Beim Wipe **kommt jedes offene Angebot zu seinem Verkäufer zurück** als lose Gegenstände, und der Wipe löscht lose Gegenstände dann wie alle anderen (nur was du in den [Transport-Cache](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-) legst, bleibt): Verkaufe also, oder brich ab und lege in den Cache, was du behalten willst. Die Lose, die noch offen sind, werden abgebrochen und die Gebote erstattet. Deine offenen Kaufaufträge enden ebenfalls: Der Preis, den sie noch festhalten, geht ganz auf dein Konto zurück, und die Einstellgebühr ist weg. Credits und Thulium werden ebenfalls nicht gewipet, bis zu den [Obergrenzen](/wiki/03-Mechanics/Wipe-Timeline.md#the-caps): Das Geld, das aus Geboten auf Lose und aus Kaufaufträgen auf dein Konto zurückkommt, zählt, bevor die Obergrenzen angewandt werden.

## Was die Auktion dir nicht gibt {#what-the-auction-does-not-give-you}

Die Auktion dient dem Handel mit dem, was du verdienst, und sie ist ehrlich über ihre Grenzen.

- **Beute zu verkaufen ist kein Grind.** Rohe Alien-Beute besteht nur aus Ressourcen und ist 0,4 bis 0,9 Prozent dessen wert, was dieselbe Jagdstunde auf Level 5 an Abschüssen auszahlt. Was der Markt einem neuen Piloten gibt, ist die Ausrüstung, die seine Missionen auszahlen und die er nicht braucht (einmalig), die Ressourcen der Herausforderungs-Missionen, die Kisten der Schwarm-Bosse und das, was er herstellt.
- **Es gibt keinen Händler.** Ein Kaufauftrag gehört einem Piloten und wird mit seinem eigenen Geld gedeckt: Die Auktion kauft zu keinem Preis von dir. Kaufaufträge, bei denen ein Pilot sagt, was er kaufen will und für wie viel, geben einem Verkäufer einen Käufer, der immer da ist, und dem Handwerker, der Materialien kauft, in der Montage Ausrüstung herstellt und sie verkauft, eine Möglichkeit, sie zu bestellen; ein Auftrag kann auch auf einen Verkäufer warten oder ablaufen, und dann ist seine Einstellgebühr vernichtet. Am ersten Punkt ändern sie nichts.
- **Shop-Ausrüstung ist nicht zum Weiterverkauf da.** Ausrüstung, die du im Shop gekauft hast, kann nicht wieder in der Auktion verkauft werden: Dazu gehören der Quantum Laser I und II, der Light und der Basic Shield Core, Engine I und II, die erste Stufe der Zellen und Schubdüsen, die Amps, die der Shop verkauft, und gekaufte Munition. Der eine handelbare Quantum Laser II eines Piloten ist der, den eine Mission einmal auszahlt. Der Shop selbst nimmt die Einheiten zurück, die du in ihm gekauft hast und die noch nicht eingebaut sind, für einen Bruchteil seines Preises (etwas mehr mit deiner Fähigkeit **Commerce**), und sonst nichts: Was du verdient, hergestellt, von anderen Piloten gekauft oder geschenkt bekommen hast, nimmt er nicht zurück.
- **Platten kommen aus Missionen.** Die Velkonite und Orvium Reinforced Plates auf dem Markt sind die, die die Herausforderungs-Missionen auszahlen. Die Platten der Schmiede bleiben draußen, sonst wären sie die größte Ware des Markts.

Wenn ein Angebot nicht stimmt, melde es auf dem üblichen Weg: Die Admins des Spiels können ein Angebot anhalten, es zurückgeben, die Auktion pausieren oder einen Piloten davon ausschließen, und jede solche Handlung wird aufgezeichnet.
