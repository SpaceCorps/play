<!-- wiki-i18n source: ed99d1dbe4a69ab2 -->
<!-- wiki-i18n title: Ranked -->
# Ranked: die Wettkampf-Warteschlange {#ranked-the-competitive-queue}

**Wettkampf** ist die gewertete Warteschlange der [Arena](/wiki/03-Mechanics/Arena.md): Kämpfe gegen Piloten deiner Stärke, eine Wertung, die sich mit jedem Match ändert, ein Rang, benannt nach einem Erz, und ein Preis am Ende der Saison. Sie ist die **einzige PvP-Rangliste**: Die alte Ruhmeshalle der Abschusspunkte ist jetzt ein Archiv ([Die Ranglistenumstellung](#the-ranking-switch)).

**In einer Minute**

- Du brauchst **Pilotenlevel 8**, das Desktop-Spiel und einen Platz zum Stehen: nicht in einem Kampf, nicht von der Arena ausgeschlossen. Aus dem Flug wirst du zuerst aus dem Flug geholt ([Aus dem Flug einsteigen](/wiki/03-Mechanics/Arena.md#entering-from-flight)).
- Zwei Warteschlangen, **1v1** und **3v3**, jede mit eigener Wertung. Deine ersten zehn Matches einer Warteschlange sind **Platzierungsmatches**.
- Ein Match geht über **drei Runden**, pro Runde ein Leben. Alles, was du besitzt, darf geflogen werden: Es gibt keine Ausrüstungsgrenzen.
- Ein Match ändert deine Wertung um höchstens 45 Punkte. Pro Match wird nichts ausgezahlt: Preise gibt es am Ende einer Saison.

## Die Suche {#searching}

Öffne die Karte **Wettkampf** auf der Arena-Seite, wähle die Warteschlange und die **Region** (Europa, Nordamerika oder Asien, jeweils mit deiner Verzögerung dorthin) und drücke **Match suchen**. Die Suche zeigt, wie lange du gewartet hast und wie viele Piloten mit dir suchen.

- **1v1** bist du allein. **3v3** nimmt dich allein (du wirst mit anderen suchenden Piloten zu einem Team), oder eine **Gruppe von genau drei**, deren Anführer Match suchen drückt: Die ganze Gruppe reiht sich ein und spielt als ein Team. Die Wertungen der Mitglieder dürfen höchstens 600 Punkte auseinanderliegen, und die Gruppe wird mit ihrer höchsten Wertung gesucht.
- Die Suche schaut innerhalb von **75 Wertungspunkten** um deine und weitet sich alle 10 Sekunden um 25. Sie bevorzugt einen anderen Gegner als deinen letzten.
- Matches werden **in deiner Region** gebildet. Nach 60 Sekunden ohne Match kann die Suche auch in der nächsten Region schauen, und das **Angebot** nennt dann den Server und deine Verzögerung, bevor du annimmst.
- Dein Setup wird **eingefroren, wenn die Suche beginnt**: Das Schiff, wie es dann ist, fliegst du. Um es zu ändern, brich ab und suche neu.

Wird ein Match gefunden, **nimm** innerhalb von **11 Sekunden an**. Lehnt jemand ab oder antwortet nicht, gehen die anderen mit der bereits gewarteten Zeit zurück in die Suche, und wer abgelehnt hat, wartet **30 Sekunden**, bevor er wieder suchen kann.

## Das Match {#the-match}

Runden dauern im 1v1 3 Minuten und im 3v3 4; bei Ablauf der Zeit gewinnt den Rundenkampf der größere Anteil an verbleibender Hülle und verbleibendem Schild. Stealth, Tarnung und EMP sind erlaubt, und im 3v3 kann eine **Miyuki** einen gefallenen Teamkameraden innerhalb von 30 Sekunden wiederbeleben. Der Fortschritt zählt: Flux, Klasse, Co-Pilot, Gabelungen, Module und Schiffsausstattung wirken alle. **Verlassen zählt als Niederlage** (nach dem Wiederverbindungsfenster von 20 Sekunden), auch vor der ersten Runde. Ein Match, in dem alle die Verbindung verlieren, ist ungültig und ändert nichts. Der Rest ist wie in jedem Kampf: [Der Kampf](/wiki/03-Mechanics/Arena.md#the-match).

## Deine Wertung {#your-rating}

Die Wertung ist eine **Glicko-2**-Zahl. Du beginnst bei **1500** mit hoher Unsicherheit, deshalb bewegen die ersten Matches sie am stärksten; das Spiel sagt **„Die Wertung pendelt sich noch ein.“**, bis sie sich eingependelt hat.

- Ein Match ändert die Wertung um **höchstens 45 Punkte**, in beide Richtungen. Im 3v3 bestimmen die Durchschnittswertungen der Teams, was erwartet wurde, und jedes Mitglied bewegt sich nach seiner eigenen Unsicherheit. Die Wertung selbst hat keine Obergrenze und **fällt nie unter 600**.
- **Platzierung:** Die ersten zehn Matches einer Warteschlange zeigen **„Platzierungsmatches: n von 10“**. Du hast keinen Rang, bis sie abgeschlossen sind, und stehst nicht in der Bestenliste.
- **Wiederholte Gegner** innerhalb von 24 Stunden zählen 100 %, 50 %, 25 % und dann 0 % einer normalen Änderung, damit Siege gegen denselben Freund immer weniger wert sind; ein Match, das 0 % zählt, ist kein Platzierungsmatch.
- Eine lange Pause erhöht die Unsicherheit („vorläufig“), **nimmt aber nichts** von deiner Wertung.

## Die Ränge {#the-ranks}

Acht Stufen, benannt nach Erzen, jede mit drei Divisionen zu je 100 Punkten (Leviathan hat keine). Die Namen werden nicht übersetzt.

| Stufe | Ab Wertung |
| :--- | ---: |
| Velkonite | 600 |
| Daraxium | 900 |
| Nyxite | 1200 |
| Cataclysite | 1500 |
| Quorvium | 1800 |
| Orvium | 2100 |
| Dark Matter | 2400 |
| Leviathan | 2700 |

Division 1 ist der Einstieg einer Stufe und 3 die höchste. Eine **Beförderung gilt sofort**; in die Division darunter fällst du erst, wenn deine Wertung **25 Punkte unter** dem Beginn deiner Division liegt. Der Reiter **Bestenliste** zeigt die besten 100 einer Warteschlange (Piloten, die ihre Platzierungsmatches beendet haben), und der Reiter **Verlauf** listet jedes Match mit deiner Wertung davor und danach. Dein Stand steht außerdem in deinem Pilotenprofil und im Ergebnis jedes gewerteten Matches.

## Saisons und Preise {#seasons-and-prizes}

Eine gewertete Saison ist **die Saison des Spiels** und endet mit dem [Wipe](/wiki/03-Mechanics/Wipe-Timeline.md). Bis zum ersten Wipe nach der Eröffnung der Arena läuft der Wettkampf als **Vorsaison**: Ihre Wertungen werden bei diesem Wipe archiviert und zurückgesetzt, sodass die erste echte Saison alle bei 1500 mit 10 Platzierungsmatches beginnt, und die Vorsaison zahlt nichts. Etwa 20 Minuten vor einem Wipe beginnt kein neues gewertetes Match mehr, und laufende Matches werden zu Ende gespielt.

Am Ende einer Saison, in einem Schritt:

1. Jeder Pilot, der gespielt hat, wird mit Wertung, Platz und Rang **archiviert**;
2. jeder Pilot, der seine Platzierungsmatches beendet hat, erhält **einen Preis nach dem besten Rang, den er in einer der beiden Warteschlangen hält**: Credits, die mit der Stufe wachsen, einen Beutebehälter ab Cataclysite und Quorvium und für Leviathan einen Titel. Die Beträge legt das Team fest, und jede Art hat pro Saison eine Obergrenze. Wer gesperrt oder von der Arena ausgeschlossen ist, bekommt nichts;
3. jede Wertung geht **zur Hälfte zurück auf 1500**, die Unsicherheit wird erhöht, und ein Pilot, der seine Platzierungsmatches beendet hatte, spielt **5** neue.

Was dir die Saison gegeben hat, steht in deinem Saisonbericht ([Saisons und Belohnungen](/wiki/03-Mechanics/Seasons-and-Rewards.md#arena-seasons)). Deine Loadouts überleben den Wipe, deine Wertung nicht ([Loadouts](/wiki/03-Mechanics/Loadouts.md#after-a-wipe)).

## Die Ranglistenumstellung {#the-ranking-switch}

Bei eingeschalteter Umstellung ist **die Arena-Wertung die einzige PvP-Rangliste.**

- **Die Ruhmeshalle wird zum Archiv.** Die letzte Abschusspunkte-Liste bleibt, wie sie war, und heißt auf der Ranglistenseite, in deinem Profil und auf der Statistikseite **PvP-Punkte (Archiv)**. Die Punkte ändern sich nicht mehr.
- **Abschüsse im PvP der offenen Welt zahlen keine Ranglistenpunkte.** Ein Abschuss zählt weiter in deiner Abschussstatistik und deinen Erfolgen, und die Regeln für wiederholte Abschüsse gelten weiter, aber er bringt keiner Rangliste etwas.
- **Der PvP-Wert eines Clans ist sein Turnierwert**, allein aus Clan-Events berechnet ([Clans](/wiki/03-Mechanics/Clans.md#clan-score-from-tournaments)).
- **Veteranen.** Die Piloten in den Top 100 der archivierten Liste einer Welt erhalten einmalig den Titel **Veteran**.
- **Arena-Wertungen werden nicht aus alten Abschusspunkten übernommen**: Sie messen Farmen, nicht Können.

Drei Erfolge gehören zur Arena: **Arena-Debüt** (gewinne einen ersten Kampf), **Ranglistenaufsteiger** (gewinne 10 Wettkampf-Matches) und **Die letzten Vier** (beende ein Turnier mit mehr als vier Teilnehmern unter den ersten vier Plätzen) ([Erfolge](/wiki/03-Mechanics/Achievements.md)).
