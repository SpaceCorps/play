# SpaceCorps ship builds: plan a loadout

2026-12-16 · ui, ships

![The Builds page of SpaceCorps 2027 with the Scrap Hunter preset open, an Ostirion loadout of three lasers, generators, two extras and drones laid out in slots, and the list of presets from Early to Late on the left](https://play.spacecorps.tech/img/blog/2026-12-16-builds.webp)

SpaceCorps ship builds are loadouts you can plan, price and share before you fit a single part. The screenshot shows the Builds page in the Library with the Scrap Hunter preset open: an Ostirion with three Quantum Laser IIs, light shields, two Engine Is and two armed Slave Drones, laid out slot by slot, with the presets from Early to Late in the list on the left.

The facts below come from the [Recipe Book and Builds wiki article](https://play.spacecorps.tech/wiki/01-General/Recipe-Book.md) and the notes of [version 0.4.21](https://play.spacecorps.tech/patchnotes-v0.4.21.html), which brought the page. SpaceCorps 2027 is in Early Access, so details can still change.

## What are ship builds in SpaceCorps?

A build is the loadout of one ship, written as item names so that it means the same on every server. It holds the ship, the lasers with their amps, the shields, engines and Adaptive Cores with their cells and thrusters, the extras, the pieces in the ability slots, the hull plates, the drones with what they carry, a formation, and the ammo and rockets to carry. It also has a name, a note, a stage (Early, Mid or Late) and an archetype.

Think of it as a recipe card for a ship. The idea is old in games, often called a [loadout](https://en.wikipedia.org/wiki/Loadout), but here the card is also a shopping list: the page works out what the whole thing costs.

## Where do I find the Builds page?

Open the station menu and choose **Library**, then **Builds**. It sits under the Wiki and next to the [Recipe Book](https://play.spacecorps.tech/blog/2026-12-06-recipe-book/), which answers the same question for a single item. The Library is the planning side of the game: nothing you do there changes your ship or your inventory.

The list on the left has the presets by stage, then My builds, New build and Import. Pick a build and you see its board, its stats and its cost. In a narrow window the list becomes a row of tabs.

![The list of builds: presets by stage, Early, Mid and Late, each with its ship and a rough price](https://play.spacecorps.tech/img/blog/builds-2.webp)

## What are the 15 presets?

Fifteen builds are ready to use. There are three stages of the game, Early, Mid and Late, and five kinds in each:

- **Farming** gets the most kills for what it costs.
- **Defense** has the biggest shield and the fastest regeneration.
- **Offense** has the most damage and penetration.
- **Situative** picks its fights with cloaking, jumping and speed.
- **Tank** has the most hull and shield together.

The patch notes call this a first set that will be tuned in later releases, so treat the presets as a starting point and not as a verdict. A preset cannot be changed. **Edit a copy** opens it as your own draft, and **Add to My builds** keeps it exactly as it is. Each row shows a rough price worked out from the recipes as you look, which is why the numbers follow the game when a price changes.

## How do I edit a ship build?

A build is drawn like a Hangar: lasers, generators, extras, abilities, plates and drones, then the Extra Slots CPU level, a formation and the ammo and rockets to carry. The second picture shows that board for the preset in the main screenshot.

![The board of the Scrap Hunter build: lasers 3 of 5, generators 7 of 9, extras 2 of 2 and drones, with the action buttons above](https://play.spacecorps.tech/img/blog/builds-3.webp)

Click an empty slot and a list shows only what fits it, with its price or the way to get it. Click a piece to replace it, add a module or remove it. A drone carries a laser or a shield core. If you change the ship, the pieces that still fit stay and the rest are listed as kept off, so you never lose track of what did not make the move.

Give the build a name, a stage, an archetype and a note, then Save, Save as copy, Delete or Close. Close asks first when changes are not saved. The slots follow the real ones: the [Hangar](https://play.spacecorps.tech/wiki/03-Mechanics/Hangar.md) explains them, and so do the articles on [extras](https://play.spacecorps.tech/wiki/06-Items/Extras.md), [hull plating](https://play.spacecorps.tech/wiki/06-Items/Hull-Plating.md) and [drones](https://play.spacecorps.tech/wiki/03-Mechanics/Drones.md).

## What do the stats and the cost show?

Under the board is the Hangar's own stat card: hitpoints, damage, range, critical chance, shields and their recharge, absorbance, speed, the shield and speed bonuses and penetration. The server works the numbers out with the same code as your Hangar, for a build that is not fitted on any ship. Two switches set the Forge tier and the drone level the numbers assume. Formations work in flight, so they are listed as text and are not counted, and nor are boosters or your own [Forge](https://play.spacecorps.tech/wiki/06-Items/Forge.md) tiers.

The cost has four blocks:

- **Totals**: Credits, Thulium, Dark Matter and every raw item with what you need, have and miss, plus the times. "You still need" is what is left once what you own is taken off.
- **Where the money goes**: every part, the dearest first.
- **Steps**: research, get, buy, press and craft, in order, for the whole build.
- **Before you start**: what is not a part, such as Extra Slots CPU levels, the research of hull plate slots, drones you still have to buy and the Skylab Core level the Forgery needs.

Three switches change the sum: Count what I own (on by default), Include what is fitted (off) and Include ammo and rockets (off, because they are used up again and again and so are not the price of the build). Switch the first one off to see what a build costs from nothing, for example before a new season.

## How do I import, save and share a build?

**Import** opens a sheet with three doors: paste the text of a build, use Paste from clipboard, or pick a file from the exports folder of the game's data folder. You see what comes in before anything is saved, and the game says exactly what it could not import: an item that is not in this game, a piece that does not go in its place, more pieces than the ship has slots, or a build made by a newer game. "Imported without changes" means all of it came in.

You can import the loadout of one of your own ships, in either configuration, as a build you can edit. Forge tiers, enchant rolls, drone levels, boosters, the P.E.T., the look of your ship and the other Hangar configuration are not part of a build, so import the other configuration as a second build if you want it.

My builds are saved on your account, on the server and not on your computer, so they follow you to any computer. You can keep up to 50. The patch notes add that the season wipe keeps them, which the [wipe timeline post](https://play.spacecorps.tech/blog/2026-12-11-wipe-timeline/) explains in full. A saved build holds only item names, a few labels and the name and note you typed, and no other pilot can see it.

To give one to a friend, press **Export**. The sheet shows the build as text in [JSON](https://en.wikipedia.org/wiki/JSON) form. Copy it into a chat, or Save to file, which writes a file into the exports folder and never overwrites an older one. The text holds the item names, the ship and the build's name and note, and nothing of your account.

## Why plan a ship before you buy it?

Two ships can share a name and still be very different purchases. The [Nomad](https://play.spacecorps.tech/blog/2026-12-06-nomad/) and the [Storm](https://play.spacecorps.tech/blog/2026-12-05-storm/) are both ships you can fit for a role, and a build tells you in advance which parts you are missing. The wiki suggests three habits:

1. Start from a preset: Edit a copy, swap one part, and the stats and the cost follow.
2. Count from nothing by switching Count what I own off, then back on to see what is left.
3. Read the [Item Trees](https://play.spacecorps.tech/wiki/06-Items/Item-Trees.md) as well, which show every kind of item side by side.

Parts you lack can often be bought from other pilots: see the [Auction post](https://play.spacecorps.tech/blog/2026-12-06-auction/).

## Watch it

[SpaceCorps 2027 Trailer | Free Space MMO (Early Alpha)](https://www.youtube.com/watch?v=Mbr-jYsxyNI)

The [SpaceCorps 2027 story page](https://spacecorps.tech/blog/spacecorps-2027.html) on the main site tells where the game comes from.

## Questions pilots ask

### Does a build change my ship?

No. The Builds page is a planner. It does not fit anything, spend anything or touch your inventory. To change a ship you use the Hangar.

### How many builds can I keep?

Up to 50 on your account. When the list is full, the page asks you to delete one before you can save another.

### Can other pilots see my builds?

No. A saved build is private to your account. You share one on purpose, by exporting it as text or as a file and giving it to a friend.

## See it yourself

SpaceCorps 2027 is a cross-platform space MMORPG in Early Access: Windows, macOS and Linux today, with Android and iOS in testing. Download the game from the [play site](https://play.spacecorps.tech/), open Library then Builds and press Edit a copy on a preset. Tell us on [Discord](https://discord.gg/VjW67tkrTb) which build you would share first. The [blog index](https://play.spacecorps.tech/blog/) lists more features, and the [Space3d engine](https://space3d.dev/) draws the game.

## More from the blog

- [SpaceCorps Hangar in flight: swap ships and gear](https://play.spacecorps.tech/blog/2027-01-01-hangar-in-flight/)
- [SpaceCorps ship skins, auras and exhaust looks](https://play.spacecorps.tech/blog/2026-12-25-cosmetics/)
- [SpaceCorps engines and thrusters: how speed works](https://play.spacecorps.tech/blog/2026-12-23-propulsion/)
- [SpaceCorps extra slots: cloaks, repair and CPUs](https://play.spacecorps.tech/blog/2026-12-21-extras/)
- [SpaceCorps ship abilities: Surge, Afterburner, Repair](https://play.spacecorps.tech/blog/2026-12-21-abilities/)

Play: https://play.spacecorps.tech/ · Discord: https://discord.gg/VjW67tkrTb
