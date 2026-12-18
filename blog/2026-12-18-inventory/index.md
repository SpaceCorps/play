# SpaceCorps Hangar inventory and equipment slots

2026-12-18 · hangar, items

![The Hangar page of SpaceCorps 2027 showing a Wraith ship with its combat stats, six fitted lasers in fourteen slots, the generator slot bands, and an inventory panel holding two items](https://play.spacecorps.tech/img/blog/2026-12-18-inventory.webp)

The SpaceCorps Hangar inventory is where you decide what your ship is made of: which lasers, shields and engines you fit, and in which slot. The screenshot shows the Hangar page for a fresh test pilot with a Wraith selected, its combat stats in the middle, the laser row and the generator slot bands below, and the inventory panel on the right with two items in it.

Everything here comes from the [Inventory and Equipment wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Inventory.md) and the [Hangar in Flight article](https://play.spacecorps.tech/wiki/03-Mechanics/Hangar.md). SpaceCorps 2027 is in Early Access, so details can change; the newest notes are on the [patch notes page of version 0.5.6](https://play.spacecorps.tech/patchnotes-v0.5.6.html).

## What is the Hangar in SpaceCorps?

The Hangar is the station page where you manage your ships and your equipment. At the top it has three views: Spaceship, Drones and P.E.T., plus two configurations, Config 1 and Config 2. The label beside them says which configuration is in flight. The [drones post](https://play.spacecorps.tech/blog/2026-12-08-drones/) covers the Drones view, and the [pets post](https://play.spacecorps.tech/blog/2026-12-09-pets/) covers the P.E.T. view.

In the screenshot the Ships row lists two owned ships, a Protos and a Wraith, and the Wraith has the green Active tag. Click a ship to view and configure it. The Hangar shows the stats the fitted ship really has, so you see the result before you launch.

## How do equipment slots work?

A ship has several kinds of slot, and they do not all count the same. The wiki describes them like this:

- **Laser slots** are for weapons and always work at 100% damage and range.
- **Generator slots** are shared by shields, engines and Adaptive Cores, and come in three bands.
- **Extra slots** are for utility items such as Repair Drones.
- **Hull plate slots** are for [Hull Plating](https://play.spacecorps.tech/wiki/06-Items/Hull-Plating.md), which adds hull. Only the four ships you craft have them.

The screenshot shows the laser row as 6 of 14 slots used, and the generator row as 3 of 15. The empty numbered tiles are free slots waiting for an item.

![The Hangar window with the stats panel, the empty laser slots 8 to 14 and the generator slot bands](https://play.spacecorps.tech/img/blog/2026-12-18-inventory-3.webp)

## What are core, support and auxiliary slots?

This is the part new pilots miss. A generator slot sits in one of three bands, and the band decides how much of an item's base stats count:

- **Core slots** give 100% of the stats. Every ship has them.
- **Support slots** give 75%. Every ship has them.
- **Auxiliary slots** give 50%. Every ship has at least one; the Wraith has 4.

The practical advice from the wiki is to put your strongest shields and engines in the core slots and use the auxiliary slots for extra, weaker ones. Under the laser and generator rows of the screenshot you can read the three headers: Core Slots 100% stats, Support Slots 75% stats and Auxiliary Slots 50% stats.

Stacking fades as well. Shields and engines are ranked strongest first, and the first to fourth count in full while the later ones count less. The [Shields](https://play.spacecorps.tech/wiki/03-Mechanics/Shields.md) and [Speed](https://play.spacecorps.tech/wiki/03-Mechanics/Speed.md) articles give the exact steps, so a pile of identical cheap shields is not the answer.

## How do I read the combat stats?

The middle panel is a summary of the fitted ship. For the Wraith in the screenshot it reads 256,000 of 256,000 hitpoints, damage 611 to 1,146, average range 833, shields 32,000 and speed 230. It also shows crit chance, recharge, absorbance, penetration and hull plates, and one line under them: "Each hit: shields 55% / hull 45%". That line is the damage split between shield and hull.

Every figure has an (i) button that explains it. If you want the reason a ship is slow, look at the Speed card before you buy anything.

## What are sub-sockets?

Some items can carry a second item that boosts them. You drag the support item onto the primary item in the inventory. The wiki's compatibility table lists these pairs:

- A **laser** takes a Laser Amplifier, which raises damage and critical stats, or takes points off the target's absorbance if it is a Penetration Amp.
- A **shield core** takes a Shield Cell for more capacity and recharge.
- An **engine** takes a Thruster for more speed.
- A **hybrid generator** takes a Shield Cell or a Thruster.
- A **drone** can carry a laser or a shield in each of its slots.

The [Lasers wiki article](https://play.spacecorps.tech/wiki/06-Items/Lasers.md) lists the lasers and amps themselves, and the [Extras article](https://play.spacecorps.tech/wiki/06-Items/Extras.md) lists the Extras slot items.

## How do I keep a big inventory under control?

The inventory panel on the right has a search box and a row of category chips, one glyph each, with the number of items you hold in that kind. Click a chip to show or hide the kind, Shift-click or double-click to leave only that kind on, and use **All** and **None** to switch every chip at once. Your choice is remembered with your pilot. The order is the same as the Shop's, so lasers sit with amps and ammo, shields with cells, and so on.

![The Hangar in full, a Wraith over its combat stats and slot rows, with the inventory panel on the right](https://play.spacecorps.tech/img/blog/2026-12-18-inventory-2.webp)

Items you earned, such as drops, mission rewards and what the Assembly and the [Forge](https://play.spacecorps.tech/blog/2026-12-05-forge/) make, carry a small Marketable tag. The Marketable only chip shows just those, and the gavel on a tagged item opens the sell sheet of the [Auction](https://play.spacecorps.tech/blog/2026-12-06-auction/). What you bought, won or were given has no tag and cannot be sold again.

## Can I equip many items at once?

Yes. Press on an empty part of the inventory and drag: a translucent rectangle selects every tile it touches, and the title row counts them. Hold Shift, Ctrl or Cmd to add to the selection. Then drag one of the selected tiles, or press the arrow button beside the trash, and each item goes to its best slot. The wiki's order of preference is lasers first, then shields, engines and Adaptive Cores, then the extras, the hull plates and last the amps, cells and thrusters. One message says how many went in, for example "Equipped 7 of 9", and why the rest did not.

The trash button in the same row deletes the selected items after a question that lists them. If the Hangar window in flight is locked, neither the trash nor the arrow is offered. The idea of dragging and dropping items is a long-standing user-interface pattern, described on [Wikipedia](https://en.wikipedia.org/wiki/Drag_and_drop), and the game's [Space3d engine](https://space3d.dev/) is what draws the screen.

## Watch it

[SpaceCorps 2027 gameplay video, captured in version 0.4.22](https://spacecorps.tech/blog/media/spacecorps-2027.mp4)

The [SpaceCorps 2027 story page](https://spacecorps.tech/blog/spacecorps-2027.html) on the main site tells more about the game. The [Wraith post](https://play.spacecorps.tech/blog/2026-12-06-wraith/) and the [Ironclad post](https://play.spacecorps.tech/blog/2026-12-05-ironclad/) show two of the ships you will be fitting.

## Questions pilots ask

### Can I change my fit during a flight?

Yes, with conditions. From inside a safe zone you can open the Hangar window, change what is fitted, swap configuration or fly another ship you own. You must be protected by the safe zone and out of combat for a few seconds: 10 by default, according to the wiki. The [Hangar in Flight article](https://play.spacecorps.tech/wiki/03-Mechanics/Hangar.md) lists every condition.

### Why does an item give less than its listed stats?

Most likely it is in a support or auxiliary slot, which count 75% and 50%, or it is a later one in the stack of shields or engines. Move your strongest item to a core slot and read the combat stats again.

### Are Config 1 and Config 2 separate fits?

They are two configurations, and the label in the Hangar says which one is in flight. You can swap between them in the safe zone. The hull plate slots are the same in both configurations, as the wiki notes.

## See it yourself

SpaceCorps 2027 is a cross-platform space MMORPG in Early Access: Windows, macOS and Linux today, with Android and iOS in testing. Download the game from the [play site](https://play.spacecorps.tech/), open the Hangar and try your ship's core slots with your best shield, then tell us on [Discord](https://discord.gg/VjW67tkrTb) what your fit looks like. The [blog index](https://play.spacecorps.tech/blog/) lists more features.

## More from the blog

- [Protos Starter Ship Guide: Stats, Slots, Upgrades](https://play.spacecorps.tech/blog/2026-12-07-protos/)
- [Ostirion Interceptor Guide: Stats, Price, Pirate Fights](https://play.spacecorps.tech/blog/2026-12-07-ostirion/)
- [The Wraith: 14-Laser Battleship Guide, SpaceCorps 2027](https://play.spacecorps.tech/blog/2026-12-06-wraith/)
- [The Paragon: Balanced Heavy Cruiser, SpaceCorps 2027](https://play.spacecorps.tech/blog/2026-12-06-paragon/)
- [The Nomad: Hammerhead Cruiser Guide, SpaceCorps 2027](https://play.spacecorps.tech/blog/2026-12-06-nomad/)

Play: https://play.spacecorps.tech/ · Discord: https://discord.gg/VjW67tkrTb
