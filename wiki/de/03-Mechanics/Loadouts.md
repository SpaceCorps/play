<!-- wiki-i18n source: 845b8be3ae0b697e -->
<!-- wiki-i18n title: Loadouts -->
# Loadouts

Ein **Loadout** ist ein Schiff und **alles, was daran angelegt ist**, gespeichert nach Gegenstand: Laser, Schilde, Triebwerke und Adaptive Cores mit ihren Verstärkern, Zellen und Triebwerksmodulen, Extras, Fähigkeitsplätze, Rumpfplatten, Drohnen mit ihrer Formation, die Schnellleiste und die Schmiedestufe und Verzauberungen jedes Teils. Die Munition und Raketen, die du mitführst, werden mit Name und Anzahl gespeichert. Wende es an, und das Schiff hat dieselbe Ausrüstung und dieselben Werte. Du kannst **30 Loadouts** behalten, jedes mit einem Namen von bis zu 40 Zeichen.

**In einer Minute**

- Auf der Seite **Hangar** speichert die Leiste **Loadouts** unter dem Schiffsbrett das Schiff, das du ansiehst, und wendet ein gespeichertes an.
- Ein Gegenstand in einem Loadout ist **gesperrt**: Er kann nicht verkauft, im Auktionshaus angeboten, als Spender einer Schmiede-Verschmelzung weggegeben oder gelöscht werden. Nur ein **Ausrüstungs-Upgrade in der Montage** darf ihn noch verbrauchen: Es fragt zuerst, und die Loadouts bekommen dann das aufgewertete Teil. Auch jeder einzelne Gegenstand kann ein **Vorhängeschloss** bekommen, das auch das verweigert.
- **Anwenden** zeigt zuerst, was sich ändern würde. Auf einem Schiff ist immer nur ein Loadout.
- In einem [Arena](/wiki/03-Mechanics/Arena.md)-Kampf wird dein Setup beim Öffnen des Kampfs **kopiert**, sodass nichts davon verloren gehen kann.

## Speichern und Anwenden {#saving-and-applying}

- **Speichern** hält das Schiff, wie es gerade ist, unter einem Namen fest, den du tippst. Die **C-Taste** hält seine zwei Konfigurationen: Standardmäßig werden **Beide** gespeichert, oder nur **Konfig. 1** oder **Konfig. 2**. Die Gegenstände bleiben deine.
- **Anwenden** öffnet ein Blatt mit dem, was **aufs Schiff kommt**, was **abgenommen wird**, was **im Loadout bleibt**, was **von einem anderen Schiff von dir kommt** und was **fehlt**, und erst sein Knopf **Anwenden** ändert das Schiff. Auf dem eigenen Schiff des Loadouts kehrt jeder Gegenstand in seinen Platz zurück. Auf **einem anderen Rumpf** nehmen die stärksten passenden Gegenstände die Plätze ein, und der Rest bleibt im Loadout: Fünf Laser auf einer Protos mit zwei Laserplätzen montieren die zwei besten, auf einem größeren Schiff alle fünf. Die Werte weichen dann von denen des ursprünglichen Schiffs ab.
- **Ein Gegenstand sitzt immer nur auf einem Schiff.** Anwenden nimmt Gegenstände von dem Schiff, auf dem sie waren, und das Blatt sagt es.
- Anwenden folgt den eigenen Regeln des Hangars: eine **Sicherheitszone** und einige Sekunden außerhalb des Kampfs ([Der Hangar im Flug](/wiki/03-Mechanics/Hangar.md#when-it-is-open)). Der Wechsel der C-Taste zwischen den beiden Konfigurationen wird durch Loadouts nicht verändert.
- Der **Look**, den du gespeichert hast kommt wieder darauf, wo er dir gehört und zum Schiff passt.
- **Umbenennen**, **Überschreiben** (das Loadout enthält dann, was das Schiff jetzt hat) und **Löschen** fragen vorher nach. Ein Loadout zu löschen verkauft und verliert nichts: Seine Gegenstände werden freigegeben, außer ein anderes Loadout oder ein Vorhängeschloss hält sie.

## Gesperrte Gegenstände {#locked-items}

Ein Gegenstand ist **gesperrt**, solange er in **irgendeinem** Loadout ist oder unter einem **Vorhängeschloss** liegt. Derselbe Gegenstand darf in mehreren Loadouts stehen und bleibt gesperrt, bis er sie alle verlassen hat. Eine kleine Markierung auf seiner Kachel sagt, warum: **Mit Vorhängeschloss**, **In einem Loadout** oder beides. Der Knopf des Vorhängeschlosses erscheint beim Darüberfahren: anlegen oder abnehmen. Munition, Raketen und Ressourcen kommen in Stapeln und können kein Vorhängeschloss bekommen.

Die Ablehnung ist überall gleich: *Dieser Gegenstand ist in einem Loadout oder mit einem Vorhängeschloss gesperrt. Gib ihn zuerst frei.* Sie gilt für das Auktionshaus, den Spender einer Schmiede-Verschmelzung, das Löschen im Hangar und jede Verwendung eines Teils mit **Vorhängeschloss** (auch das Upgrade einer Drohne). Aufwerten, Abstimmen, Neu-Anordnen und Reparieren in der Schmiede verändern ein Teil, ohne es zu verbrauchen, und brauchten die Sperre nie.

Das Inventar hat **Chips**, um danach zu filtern: **Alle**, **Gesperrt**, **In einem Loadout**, **Vorhängeschloss** und **Frei**. Es hat außerdem ein Menü für die **Seltenheit**, ein Menü für die **Schmiedestufe**, **Vergleichen** (wähle zwei Gegenstände, um sie nebeneinander zu sehen) und **Filter**, gespeicherte Kombinationen davon ([Inventar & Ausrüstung](/wiki/03-Mechanics/Inventory.md)).

### Ein Teil aufwerten, das in einem Loadout steckt {#upgrading-a-piece-in-a-loadout}

Ein Ausrüstungs-Upgrade in der Montage ([Modul-Upgrades](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly): ein Damage Amp III zu einem Damage Amp IV, ein Starfire-III zu einem Helios Beam) verbraucht ein Teil und macht ein neues. Steckt das gewählte Teil in Loadouts, **fragt** die Montage **zuerst** und nennt sie (die ersten fünf, dann „und N weitere“). Sagst du Ja, startet der Auftrag wie immer, zum selben Preis und mit derselben Dauer.

- **Wenn du es abholst,** enthält jedes Loadout, das das alte Teil hielt, stattdessen das neue, im **selben Slot** derselben Konfiguration, mit den **selben Modulen** (ein Laser behält die mit ihm gespeicherten Verstärker). Das neue Teil ist in ihnen vom ersten Moment an gesperrt.
- **Solange der Auftrag läuft,** haben diese Loadouts in diesem Slot kein Teil: Beim Anwenden eines davon steht es unter dem, was fehlt. Der Platz bleibt für das neue Teil reserviert, und nichts wird als verloren markiert.
- **Brichst du den Auftrag ab,** kommt das alte Teil zurück, und die Loadouts folgen ihm. Ein Auftrag, der beim Wipe noch wartet, wird vom Wipe auf dieselbe Weise abgebrochen.
- **Weiterhin abgelehnt:** ein Teil mit **Vorhängeschloss**, ein Teil, das **auf einem Schiff getragen** wird (nimm es zuerst ab: Das aufgewertete Teil kommt lose zurück, und das Loadout legt es beim Anwenden wieder an), und ein Laser, Schild, Triebwerk oder Core, in dem Module **wirklich angelegt** sind. Ein Laser, dessen Verstärker nur in einem Loadout gespeichert sind, lässt sich aufwerten.

## Stärke {#power}

Jedes Loadout zeigt seine **Stärke** (Power): wie stark das Setup im Kampf ist, vom Server aus dem tatsächlichen Schaden, Schild, Rumpf und Tempo berechnet, mit Schmiedestufen und Verzauberungen. **Dein Fortschritt zählt mit:** Deine Pilotenfertigkeiten, deine Klasse, dein Co-Pilot, deine Gabelungen und die Module im Raster des Schiffstyps verändern diese Werte; dieselben Gegenstände können für einen Piloten mit Fortschritt also in einer höheren Power-Klasse landen. Schiffsausstattung, Flux und Fähigkeiten zählen bei der Power nicht. Die **Klasse** (**Früh**, **Mittel** oder **Spät**) ist der Bereich, in den es fällt. Turniere dürfen die Power-Klasse begrenzen ([Turniere](/wiki/03-Mechanics/Tournaments.md#gear-rules)); der Wettkampf hat keine Ausrüstungsgrenze.

## Nach einem Wipe {#after-a-wipe}

Das Loadout, sein Name, Schiff, Platzaufbau, Fähigkeiten, Drohnen, Formation und Schnellleiste, **überlebt den Wipe**; seine **Gegenstände folgen den eigenen Regeln des Wipes** ([Der Wipe und deine Schiffe](/wiki/03-Mechanics/Hangar.md#the-wipe-and-your-ships)). Was fehlt, steht als **„n Gegenstände fehlen“**, und die Karte **Um das Fehlende zu ersetzen** nennt den Preis des Ersatzes in Credits, Thulium und Materialien mit deinem Shop-Rabatt (Schmiedestufen sind nicht enthalten; fehlt auch das Schiff, wird sein Preis dazugerechnet).

## Builds

Ein **Build** ist die teilbare Form eines Setups (Gegenstandsnamen); ein Loadout ist die Form, die du besitzt (Gegenstand für Gegenstand). **Als Loadout speichern** auf der Builds-Seite hält fest, was du von einem Build besitzt, **Ausrüsten** legt ihn an dein Schiff an, und **Als Build exportieren** in der Loadout-Leiste schreibt ein Loadout in **Meine Builds** ([Builds](/wiki/01-General/Recipe-Book.md)).
