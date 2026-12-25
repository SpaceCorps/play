# Module Bay

Every hull has a **module grid**. Your Ship level opens its cells, and you fit **modules** into them. A module is an item that gives your ship a bonus for as long as it stands in the grid. Open the [Hangar](/wiki/03-Mechanics/Hangar.md) at the station and pick the **Modules** view. The view appears when your server has the Module Bay, and the Hangar window in flight does not have it: modules are changed at a dock.

<!-- wiki-search: module; modules; module bay; module grid; grid; cell; cells; ship level; ship xp; seal; group seal; clan seal; play style; plating bar; flux cell; heartshard -->

## One grid for each hull

There is one grid for each of the nine hulls. Every ship of a hull shares it, whatever its design: a Wraith RAPTOR uses the Wraith's grid, the Protosaur uses the Protos grid and every Miyuki level uses the Miyuki grid. Both configurations of a ship use the same grid.

A grid starts with a few open cells in the middle. The rest are closed, except the rocks, which never hold anything. A few cells carry a [seal](#seals).

| Hull | Start cells | Highest Ship level | All of them cost | Rocks | Group seals | Clan seals |
| :--- | ---: | ---: | :--- | ---: | ---: | ---: |
| Protos | 4 | 11 | 81,000 Thulium | 1 | 1 | 0 |
| Kitefin | 4 | 22 | 198,000 Thulium, 6 Heartshards | 1 | 1 | 1 |
| Ostirion | 5 | 26 | 246,000 Thulium, 9 Heartshards | 2 | 1 | 1 |
| Nomad | 5 | 35 | 351,000 Thulium, 16 Heartshards | 3 | 2 | 2 |
| Paragon | 6 | 42 | 474,000 Thulium, 25 Heartshards | 4 | 2 | 2 |
| Storm | 6 | 38 | 408,000 Thulium, 18 Heartshards | 2 | 1 | 2 |
| Miyuki | 8 | 38 | 405,000 Thulium, 20 Heartshards | 4 | 2 | 2 |
| Ironclad | 8 | 50 | 579,000 Thulium, 28 Heartshards | 4 | 2 | 2 |
| Wraith | 8 | 42 | 498,000 Thulium, 28 Heartshards | 6 | 2 | 2 |

## Ship level and Ship XP {#ship-level}

Each hull has its own **Ship level**. It grows from **Ship XP**: when you are paid XP while flying a ship of a hull, that hull gets the same amount as Ship XP. Alien kills, dungeon clears, [solo gate](/wiki/03-Mechanics/Solo-Gates.md) rewards and the first light of a Lantern in the [Deep Void](/wiki/03-Mechanics/Deep-Void.md) all count. Quest rewards, the expedition and a group's pot give no Ship XP.

## Opening cells

Each Ship level lets you open **one** closed cell. You choose which one, but it has to touch an open cell by an edge. Press **Open cells**, pick a lit cell and confirm. A cell you open stays open: it cannot be closed or paid back.

A cell costs more the further it is from the start cells:

| Steps from the start cells | Price |
| ---: | :--- |
| 1 | 6,000 Thulium |
| 2 | 9,000 Thulium |
| 3 | 12,000 Thulium and 1 Heartshard |
| 4 | 15,000 Thulium and 1 Heartshard |
| 5 | 18,000 Thulium and 1 Heartshard |
| 6 | 21,000 Thulium and 1 Heartshard |

Heartshards come from [dungeons](/wiki/03-Mechanics/Dungeons.md) and [solo gates](/wiki/03-Mechanics/Solo-Gates.md), among other places. If you cannot pay, nothing is taken.

## Getting modules

A module is made like other gear:

1. Research it in the [Research Centre](/wiki/03-Mechanics/Research.md).
2. Craft it in Assembly. It takes Credits, Thulium and time, no materials.
3. If you like, strengthen it at the [Forge](/wiki/06-Items/Forge.md). A forged module is worth up to 15 % more.

The buttons **Research**, **Craft** and **Forge** on a module in the Module Bay take you there. A module never wears out. It does not stack, it cannot be sold at the Auction and it does not drop from containers.

## Fitting modules

Your loose modules are listed beside the grid.

- **With a mouse:** drag a module onto the grid, or click it and then a cell. **R** (by default) or a right click turns it, **M** (by default) mirrors it and **Esc** puts it down. You can change both keys in **Settings › Controls**.
- **With a finger:** tap a module, tap a cell to see where it would stand, then tap again to place it.

A module fits only on open cells that no other module covers. The game shows in red where it cannot stand. Click a fitted module, then press **Move** or **Take out**.

A module stands in one grid at a time. To use it on another hull, take it out first. You can fit as many copies of a module as you own and have room for, but once the copies of one module add up to more than +20 %, each further copy counts for less (see [Many copies of one module](#many-copies)). A module in the Transport Cache cannot be fitted. In the Hangar's inventory, a module that stands in a grid carries a grid mark. While it stands there it cannot be thrown away, used up in a Forge merge or put in the Transport Cache.

## The fourteen modules

There are four kinds of module: **Hull**, **Weapon**, **Thruster** and **Relay**. Each module has a shape. Its bonus is the bonus per cell, times its number of cells, times the factor of its shape. Awkward shapes are harder to place and have a higher factor.

| Module | Kind | Shape (cells) | Shape factor | Bonus per cell |
| :--- | :--- | :--- | ---: | :--- |
| Plating Bar | Hull | I (4) | 1.25 | +2 % max hull |
| Shield Block | Hull | O (4) | 1.25 | +2 % shield capacity |
| Absorber T | Hull | T (4) | 1.4 | +1 % of your shields' own absorbance |
| Shield Pip | Hull | Single (1) | 1.0 | +2 % shield capacity |
| Focus Lens | Weapon | L (4) | 1.35 | +1.5 % laser damage |
| Crit Coil | Weapon | S (4) | 1.5 | +1 % critical chance |
| Penetrator | Weapon | Line (3) | 1.15 | +1.5 % shield penetration |
| Drive Line | Thruster | Line (3) | 1.15 | +2 % speed |
| Loop Engine | Thruster | T (4) | 1.4 | -2 % ability cooldowns |
| Evasion Fin | Thruster | Corner (3) | 1.2 | +0.8 % dodge |
| Flux Cell | Relay | O (4) | 1.25 | +8 max Flux |
| Mender | Relay | S (4) | 1.5 | +4 % healing done |
| Regen Coil | Relay | Domino (2) | 1.1 | +0.3 Flux per second |
| Aura Bar | Relay | I (4) | 1.25 | your group's ships within 800 units regenerate 0.25 % shield per second |

A Plating Bar, for example, gives 2 % x 4 x 1.25 = 10 % max hull. The **Effects** list beside the grid adds up everything that is fitted.

The **Aura Bar** is a group module. Every ship of your group within 800 units of your ship, yours too, regenerates that share of its own maximum shield each second, in combat as well. The Aura Bars of one ship add up, but the auras of different pilots do not: a ship takes only the strongest aura in reach, so ten pilots with Aura Bars give a group one aura, not ten. Every extra Aura Bar still adds something, but less and less: the first 2.5 % per second count in full, of what lies between 2.5 % and 5 % per second 50 % counts, and of what lies above 5 % per second 25 % counts. The bonus of a full row counts before this, so a full row is still worth having. The same holds in Arena and Ranked matches, where a ship alone in its team gets its own aura.

## Many copies of one module {#many-copies}

The copies of one module count in full up to **+20 %** (20 points for critical chance and dodge). That is the total of all the copies, after the cells, the shape factor, full rows and the Forge. Above +20 % each further copy adds less and less, and the total is at most **+30 %**. A cut counts the same by its size: the Loop Engine's cooldown cut never passes -30 %.

For example, four Plating Bars add up to +40 % max hull, and your ship gets +28.6 %. However many you fit, the total never goes above +30 %.

- The **Effects** list beside the grid shows the number your ship really gets. A line ends in "(capped)" when the copies of one module behind it are above +20 %.
- Different modules still add up. Shield capacity is the only bonus that two modules give (Shield Block and Shield Pip), so together they can reach almost +60 %.
- The Flux Cell and the Regen Coil give an amount of Flux, so they count against the ship's own base: 100 Flux plus a bonus of the hull type (a Wraith has 125) for the Flux Cell, 2 Flux per second for the Regen Coil. Up to +20 % of that base counts in full, and the total is at most +30 % of it; what your pilot's attributes add comes on top. One Flux Cell on a Wraith (+40 Flux) already counts as +33.7 Flux.
- The Aura Bar gives a rate of its own, and this rule does not touch it.

## Full rows

A row is **full** when every cell of it, rocks aside, is covered by a module. A closed seal in the row keeps it from being full.

- A full row gives every module in it **+10 %**.
- If all the modules in the full row are of one kind, it gives **+20 %** instead.
- A full row that has a rock in it gives only **half** of that: **+5 %**, or **+10 %** when all its modules are of one kind. One rock or several, it is the same half.
- A module that lies in several full rows gets the best of them, once.

The Plating Bar above, in a full row of Hull modules with no rock in it, gives 12 % max hull. In a full row with a rock it gives 11 %.

## Play style

The grid names your ship's play style from the kinds of module on it. The kind that covers the most cells counts. A second kind counts too if it covers at least half as many. It is a name only and changes no number.

| Kinds | Play style |
| :--- | :--- |
| Hull | Bulwark |
| Weapon | Striker |
| Thruster | Pathfinder |
| Relay | Medic |
| Hull and Weapon | Vanguard |
| Hull and Thruster | Ram |
| Hull and Relay | Warden |
| Weapon and Thruster | Raider |
| Weapon and Relay | Battery |
| Thruster and Relay | Lifeline |

## Seals

A sealed cell cannot be opened with a Ship level. A seal opens only for the hull you flew when you earned it, so each hull needs its own run.

- **Group seals** open when you clear stage 3 of a [dungeon](/03-Mechanics/Dungeons.md) within its time limit (165 minutes) and are [paid for that clear](/03-Mechanics/Dungeons.md#who-is-paid). A clear that pays you nothing, such as a second stage 3 in the same UTC day, opens nothing. The seals open on the hull you flew the longest in the dungeon run, and all the group seals of that hull open together.
- **Clan seals** open when a [Clan Warden](/wiki/03-Mechanics/Clans.md#clan-wardens) is destroyed and you dealt at least 0.1 % of the damage. All the clan seals of the hull open together.

An open seal cell is used like any other open cell. It stays open if you leave your clan.

## The wipe

The [wipe](/wiki/03-Mechanics/Wipe-Timeline.md) keeps your Ship XP, the cells you opened, your seals and every module, in the grid or in your inventory.
