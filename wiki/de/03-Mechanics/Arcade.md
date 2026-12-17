<!-- wiki-i18n source: 25fb5a83c21182df -->
<!-- wiki-i18n title: Arcade -->
# Die Arcade {#the-arcade}

Die **Arcade** enthält die Spielmodi der [Arena](/wiki/03-Mechanics/Arena.md): Kämpfe mit eigenen Regeln, zum Spaß gespielt. Ein Modus besteht aus **Daten**, einer Liste von Regeln mit einer Grenze für jede Zahl, sodass das Team Modi ohne neue Spielversion hinzufügen kann. Die Arcade ist **nie gewertet und zahlt nichts**, jeder Kampf wird aufgezeichnet ([Wiederholungen](/wiki/03-Mechanics/Replays.md)) und kann angesehen werden, und sie wird auf deinem **Heimserver** gespielt.

**In einer Minute**

- Öffne die Karte **Arcade** der Arena-Seite. Die Modi sind nach **Beliebteste**, **Neueste** oder **Meistgespielte** sortiert; ein Feld öffnet einen Modus über seinen **Code** (3 bis 8 Buchstaben und Ziffern).
- **Spielen** oder **Beitreten**: Du fliegst dein eigenes Schiff, eine Kopie, mit deinem **Piloten-Fortschritt**, wie in jedem Arena-Kampf. Andere Piloten haben **eine halbe Minute**, um beizutreten, und Bots nehmen alle übrigen Plätze ein.
- Die Modi des Spiels sind **Team-Deathmatch**, **Jeder gegen jeden** und **Last Ship Flying**.
- Das Team veröffentlicht zuerst Modi; das Veröffentlichen durch Piloten ab Level 8 ist ein Schalter, der aus ist.

## Die Lobby {#the-lobby}

Ein Modus mit wartenden Piloten zeigt **Beitreten** statt Spielen. Der **Warteraum** listet, wer drin ist, wie viele Plätze der Kampf hat und die verbleibende Zeit. Der Kampf beginnt **30 Sekunden**, nachdem der Raum geöffnet wurde, **sofort, wenn jeder Platz einen Piloten hat**, oder wenn der Pilot, der am längsten wartet, **Jetzt starten** drückt. **Verlassen** gibt deinen Platz auf. Schwierigkeit der Bots (Leicht, Normal oder Schwer) und Karte bestimmt der, der den Raum öffnete. In einem Teammodus nehmen die Piloten abwechselnd einen Platz in jedem Team, sodass zwei Freunde auf **gegnerischen** Seiten spielen; eine Seite kannst du nicht wählen. Dein Kampf öffnet sich von jeder Seite der Station aus und auch aus dem Flug ([Aus dem Flug einsteigen](/wiki/03-Mechanics/Arena.md#entering-from-flight)).

Du kannst einen Modus mit **Gefällt mir** bewerten (und die Bewertung zurücknehmen) oder ihn melden: **Er funktioniert nicht**, **Anstößiger Name oder Text**, **Unfaire Regeln** oder **Etwas anderes**. Die Modi des Spiels können weder bewertet noch gemeldet werden.

## Die Modi des Spiels {#the-games-modes}

| Modus | Form | Sieg |
| :--- | :--- | :--- |
| Team-Deathmatch | 2 Teams mit bis zu 3 | das erste Team mit 25 Abschüssen oder die meisten Abschüsse nach 5 Minuten |
| Jeder gegen jeden | 2 bis 8 Piloten | der Erste mit 15 Abschüssen oder die meisten Abschüsse nach 5 Minuten |
| Last Ship Flying | 16 Piloten, jeder allein | der letzte fliegende Pilot oder der größere Anteil an Hülle und Schild nach 10 Minuten |

In den ersten beiden kehrst du nach wenigen Sekunden zurück (standardmäßig 3), der Kampf geht also um Abschüsse; sie spielen dein eigenes Schiff auf einer der beiden kleinen Karten. Die Karte eines Modus erklärt alles in Worten: die Grenzen, die Leben, die Multiplikatoren für Hülle, Schild, Schaden und Geschwindigkeit, die erlaubten Schiffe, ob **Stealth** und **EMP** aus sind und ob eine Miyuki einen Teamkameraden wiederbeleben kann.

## Last Ship Flying

Sechzehn Piloten landen am Rand einer großen Karte, **Weite**, und kämpfen, bis einer übrig ist. **Alle fliegen dasselbe Standardschiff**, eine Protos mit einem schwachen Quantum Laser I und ohne Schild; dein eigenes Schiff und deine Ausrüstung bleiben also zurück (dein Piloten-Fortschritt zählt trotzdem, nur die Schiffsausstattung nicht). Die Zahlen unten sind Startwerte und können sich ändern.

- **Landung.** Etwa 60 Sekunden, mit **sicheren Waffen**, bis die erste Stufe des Rings sich geschlossen hat.
- **Behälter.** Etwa 120 liegen auf der Karte: **Gewöhnlich**, **Selten** und **Episch**, in den besseren mit besseren Gegenständen. Fliege nahe heran und **nimm** einen (oder drücke seine Taste): Jeder Gegenstand darin wird **sofort angelegt**, in einen freien Platz oder anstelle eines schwächeren Gegenstands derselben Art, und die Box sagt, was sich geändert hat. Was nirgends passt, bleibt in der Box.
- **Wracks und Abwürfe.** Ein zerstörtes Schiff hinterlässt ein **Wrack** mit seinen besten angelegten Gegenständen (bis zu vier). Ein **Versorgungsabwurf** mit Spitzengegenständen fällt etwa alle 75 Sekunden, eine Minute vorher angekündigt.
- **Der Ring.** Ein Kreis schließt sich in **fünf Stufen** und verbrennt die Hülle jedes Schiffs außerhalb, auch getarnter, mit 1 % bis 12 % der Hülle pro Sekunde, mit jeder Stufe steigend. Er stoppt die Reparaturdrohne. Der Bildschirm zeigt die Stufe, die Zeit bis zum Schließen und eine Warnung.
- **Das Ende.** Der letzte fliegende Pilot gewinnt. Nach 10 Minuten gewinnt der größere Anteil an Hülle und Schild. Die Plätze richten sich danach, wer noch fliegt, dann nach den Gefallenen, die zuletzt Gefallenen zuerst. Stealth funktioniert, aber der Ring brennt trotzdem.

Nichts aus einem Last-Ship-Flying-Kampf gelangt in dein Inventar, deine Fracht, deine Missionen, deine Auszahlung oder deine Statistik: Eine Box enthält Gegenstandsdefinitionen, nicht deine Gegenstände.

## Last-Ship-Flying-Cups

Ein **Last-Ship-Flying-Cup** ist ein [Turnier](/wiki/03-Mechanics/Tournaments.md), das kein Turnierbaum ist, sondern eine **Punktetabelle über mehrere Last-Ship-Flying-Kämpfe** (standardmäßig 3, 1 bis 5). Piloten melden sich allein an und checken allein ein, werden auf Tische mit bis zu 16 verteilt (ausgeglichen in der Stärke) und drücken für jeden Kampf **Bereit**; **Bots** füllen die übrigen Plätze und punkten nie. Alle fliegen das Standardschiff des Modus.

- **Punkte standardmäßig:** 15, 12, 10, 8, 6, 4, 4, 4, 2, 2, 2 und 2 für die Plätze 1 bis 12 und nichts danach, dazu **2 für jeden Abschuss**. Ein Tod im Ring schreibt niemandem etwas gut.
- Die Tabelle ordnet die Piloten nach Punkten, dann nach dem **besten Einzelplatz**, dann nach **Abschüssen**, dann nach der **früheren Anmeldung**.
- Vor jedem nächsten Kampf werden die Tische **nach dem Stand** neu verteilt, sodass die Besten aufeinandertreffen. Ein Pilot, der nicht bereit war, fliegt diesen Kampf nicht mit und erhält dafür 0 Punkte.
- Die Preise richten sich nach dem Endplatz in der Tabelle. Für alle gelten gleiche Arena-Regeln, und keine Wertung ändert sich.
