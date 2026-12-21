# Hull Plating

<!-- wiki-search: hull plate; hull plate slot; hull plate slots; plate slot; plate; armour; armor; hpl -->

The study of the Dormant swarm showed advancements in armour technology. Using this technology, ships are able to improve their hull: **Hull Plating** is armour that fits a hull plate slot of a ship (or of an Abyssal Drone) and adds hull points to it. It is not the Hull Plating **Booster** of the [Boosters](/wiki/06-Items/Boosters.md) page, which is a timed bonus.

![The Hull plates card of the Hangar: the slots researched hold Hull Plating, the others show a padlock](../img/wiki-img/shots/hull-plates.jpg)

<!-- item-tree:begin -->
<!-- Generated from server/Data/Seeds/{items,recipes}.json and Resources/Rockets.json by scripts/trees-wiki.sh: don't edit by hand. -->

## Item tree

What Assembly makes needs its technology first; point at an item to see how long it takes to research. The technology tree, the fuel and the boost: [Research](/wiki/03-Mechanics/Research.md).

```tree
Hull Plating I | hull-plating, uncommon | buy 5000 Thulium | /wiki/06-Items/Hull-Plating.md#the-three-platings
Hull Plating II | hull-plating, rare | craft 2500 Thulium, 300 s | research 86400 s, 86400 science, 25 Dark Matter | 1 Hull Plating I, 150 Ship Fragment, 20 Reinforced Hull Plate, 6 Power Core, 5 Dark Matter Plate | /wiki/06-Items/Hull-Plating.md#the-three-platings
Hull Plating III | hull-plating, epic | craft 4000 Thulium, 600 s | research 172800 s, 172800 science, 40 Dark Matter | 1 Hull Plating II, 300 Ship Fragment, 40 Reinforced Hull Plate, 12 Power Core, 1 Ancient Control Unit, 8 Dark Matter Plate | /wiki/06-Items/Hull-Plating.md#the-three-platings
Hull Plating IV | hull-plating, eternal | craft 9000000 Credits, 90000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Hull Plating III, 400 Ship Fragment, 140 Reinforced Hull Plate, 30 Power Core, 20 Dark Matter, 2 Leviathan Scale, 5 Void Plate, 1 Abyssal Core | /wiki/06-Items/Hull-Plating.md#the-three-platings

Hull Plating I => Hull Plating II => Hull Plating III => Hull Plating IV
```
<!-- item-tree:end -->

## The three platings

| Item | Hull it adds | Where it comes from |
| :--- | ---: | :--- |
| **Hull Plating I** | 7,000 | Shop, 5,000 Thulium |
| **Hull Plating II** | 14,000 | Assembly, from a Hull Plating I |
| **Hull Plating III** | 20,000 | Assembly, from a Hull Plating II |

Hull Plating I is bought. **II and III are upgrades**: Assembly uses up one plating of the tier below (loose in your inventory) and asks for Thulium, materials and **Dark Matter Plates**, 5 for the II and 8 for the III, where the last tier of any other piece of equipment asks 4 and an Ancient Control Unit. Each one needs its technology first, in the Hull Plating tree of the [Research](/wiki/03-Mechanics/Research.md#tree-hull-plating) page: 1 day and 25 Dark Matter for the II, 2 days and 40 for the III, on top of the technology of the Dark Matter Plate itself. The tree above has the prices, the materials and the times.

The [Forge](/wiki/06-Items/Forge.md) takes every plating, and an upgrade keeps the Forge tier and the buff of the plating it used up. A plating has one stat, its hull, so it holds one buff, +2% to +15% by tier: a Hull Plating III at Ascendant adds up to 23,000. The [Auction](/wiki/03-Mechanics/Auction.md) lists Hull Plating II and III, never Hull Plating I, which the Shop sells.

## Hull plate slots

Hull Plating fits only in **hull plate slots**, a kind of slot of its own that every ship has besides its laser, generator, extra, ability and drone slots (an Abyssal Drone has one too, see the list below). The ships you craft in Assembly have the most: the four in the table, and the [Miyuki](/wiki/02-Ships/Miyuki.md) with 5 to 9, one more with each level:

| Ship | Hull plate slots | A full set of Hull Plating III adds |
| :--- | ---: | ---: |
| **Paragon** | 5 | 100,000 |
| **Storm** | 8 | 160,000 |
| **Ironclad** | 15 | 300,000 |
| **Wraith** | 10 | 200,000 |

- **Locked at first on a crafted ship.** A slot opens when you research it in the Skylab: one technology for each slot, 1 hour and 10 Dark Matter, in order from the first. The [Research](/wiki/03-Mechanics/Research.md#ship-technologies) view shows a ship's slots as one card with a pip for each.
- **The Shop's four ships have three, open from the start.** The Protos, Kitefin, Ostirion and Nomad each have 3 hull plate slots and nothing to research: they are open from the first flight. A full set of Hull Plating III adds 60,000 to each of them.
- **A kind of ship, not one ship.** The slots you opened for the Paragon are open on every Paragon design too ([Ship Designs](/wiki/03-Mechanics/Ship-Designs.md)). A technology is yours for good: the wipe keeps it.
- **Both configurations share them.** The plates belong to the ship: swapping configuration leaves them on, and the Hangar shows the same plates in both.
- **Any mix.** A slot takes any Hull Plating, and two of a kind are fine.
- **A drone can hold one too.** An [Abyssal Drone](/wiki/03-Mechanics/Drones.md#abyssal-drone) has a third slot, besides the two for a laser or a shield, that takes a Hull Plating and nothing else. It is not one of the ship's own slots: it needs no research, it works on a ship that has none, and the plate adds its hull to the ship the drone is fitted on.
- **Your share of hull stays.** Fitting or taking off a plate keeps the share of hull you have, so a plate never heals you and never hurts you.
- **Like any gear**, you fit and take off plates in the Hangar, or in its window from a safe zone, never in the field. A slot you have not researched refuses a plate.

In the Hangar the **Hull plates** card shows the slots. An open one takes a plate by drag and drop, as every slot does; a locked one shows a padlock and a click opens the Skylab's research. A tile beside the other stats adds up what the fitted plates give.

## How the hull adds up

A plate adds its hull to the ship's own, and the Hangar and the Ship window show the bigger number. The ship's hull plus its plates then goes through the multipliers it always did: a [Hull Plating Booster](/wiki/06-Items/Boosters.md) and the [drone formation](/wiki/03-Mechanics/Formations.md) you wear. A design that changes the hull (BUCKY has 25% more) changes the ship's own hull, and the plates come on top of that. A plate in an Abyssal Drone's slot adds its hull the same way, on top of the ship's own plates.

## Hull Plating or Hull Plating Booster? {#hull-plating-or-booster}

Two things share the name. **Hull Plating** (this page) is armour: a plate that sits in a hull plate slot of a ship and adds its hull for as long as it is fitted. The **Hull Plating Booster** is a timed bonus of the [Boosters](/wiki/06-Items/Boosters.md) page, +10% max hitpoints for 10 hours on whatever ship you fly, and has nothing to fit. They add up: the plates come first and the Booster's 10% is taken from the total.
