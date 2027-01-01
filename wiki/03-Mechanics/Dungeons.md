# Dungeons

<!-- wiki-search: dungeon; dungeons; gate; gates; clan gate; clan gates; clan dungeon; summon; warlord; gate warlord; boss; maze; loot zone; chest; card; vote; stage; instance; gate delta; gate epsilon; gate zeta; gate eta; gate theta; gate iota; gate goombah; gate pirate; gate crystalys; portal; clan portal; join; clan gate alerts; clan dungeon window; clan dungeon alerts; dungeon goombah; dungeon pirate; dungeon crystalys; dungeon warlord; 75 percent; three quarters; start room; fog; guards; locked room; boss room; booster; boosters; swarm assist; focus most wanted; zone of chaos; rocket barrage; phantom's lance; illusion; illusions; radiation donut; donut; radiation rings -->

A **dungeon** is a closed maze with a **Warlord** at its end (before 0.5.2 the game called it a gate). A co-leader or the leader of a [clan](/wiki/03-Mechanics/Clans.md) opens one and pays for it from the clan bank, and members of the clan fly in together as one [group](/wiki/03-Mechanics/Groups.md). They fight through the aliens of the maze, open loot zones to choose a card from each, and bring the Warlord down. Everyone flies as one group, and a group is not spared the area damage of a rocket: the blast of an Ember, a Scatter or a N.U.K.E., and the radiation zone a N.U.K.E. leaves, hurt you and the members of your group for half of what they do to another ship. So mind where you fire (see [Groups](/wiki/03-Mechanics/Groups.md#rules-of-engagement)). Every pilot who took part in the fight is paid when the Warlord falls, within the limits further down. The dungeons are on the **Dungeons** tab of the clan page.

A dungeon is a fight against the aliens only: nobody can attack a clan mate, or anyone else, inside one. The aliens pay as they fall, like the aliens of the game they are modelled on ([what the aliens pay](#what-the-aliens-pay)). The clear is the Warlord's, so the only way to be paid for it is to be in the fight when it falls.

A dungeon is not a [solo gate](/wiki/03-Mechanics/Solo-Gates.md). A solo gate is an arena that only you fly in, opened with parts you find with the Energy Materializer; the two have separate rules, pay and limits.

## At a glance

<!-- dungeons-glance:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **Opens**: From season day 1
- **Who opens a dungeon**: A co-leader or the leader, who pays the price from the clan bank
- **Party**: 3 to 10 members of the clan, in one group
- **Dungeons a day**: 6 for each clan in a UTC day, one open at a time
- **Dungeons at once**: 6 in a world
- **Maps**: Gate Delta, Gate Epsilon, Gate Zeta, Gate Eta, Gate Theta, Gate Iota
- **Mazes**: 8; one is picked when a dungeon is opened
- **Boss room**: Opens when 75% of the Crystalys and their Twins are destroyed, rounded up, and every loot zone is captured
- **Gathering**: 10 min to gather and start. A dungeon nobody starts closes, and its price goes back to the clan bank
- **Time limit**: Stage 1: 95 min, Stage 2: 130 min, Stage 3: 165 min, Corrupt Dungeon: 200 min from the start. When it runs out the dungeon fails and the clear pays nothing
- **Left empty**: A dungeon with nobody inside for 3 min fails
- **After the Warlord falls**: The dungeon stays open for 2 min, for the pilots inside
- **Coming back**: A pilot who left or was destroyed can fly back in as often as he likes, with at least 20 s between two returns

<!-- dungeons-glance:end -->

## How a run goes

1. **Summon.** On the Dungeons tab a [co-leader or the leader](/wiki/03-Mechanics/Clans.md#hierarchy-roles) picks a stage and presses **Summon**. The price comes out of the [clan bank](/wiki/03-Mechanics/Clans.md#clan-economy-taxation), and the dungeon takes one of the maps listed above. A dungeon that nobody starts closes, and the price goes back to the bank.
2. **Enter.** Members of the clan press **Enter** in the Clan window while they are flying, jump through the clan portal, or press **Join** on the call card (see Entering). Everyone lands in the start room, and the pilots inside are the dungeon's party.
3. **Start.** The start room is a small room at one end of the maze, and its door is shut while the dungeon gathers. There are no aliens in it, so it is safe to wait there. The dungeon **starts by itself** when every pilot it is waiting for is inside and the party is big enough. It waits for the members of the clan who are online, not away and in the group of a pilot who has come in, and it starts at once when the party is full. The pilot who opened the dungeon, or an officer, can press **Start** to begin sooner with the pilots who are inside, if there are enough of them. A pilot who leaves is not waited for any more, and neither is one who has not come in and has left the group or gone offline. When the dungeon starts, the door opens for good, and after that only the pilots who were already inside can come back.
4. **Fight through the maze.** You come in at one end of the maze and the Warlord waits at the other, in a locked room. The maze is dark: you see only what the party has explored and what is close to its ships. The aliens wait in packs in the corridors, and a pack comes out the moment a pilot flies into the stretch of corridor where it waits, then hunts the party through the maze.
5. **Open the loot zones.** Rings in the maze mark the zones. Hold one and the party votes for a card, which is paid out with the Warlord's pay. The Warlord's room opens only when every zone has been captured.
6. **Unlock the boss room.** Destroy three quarters of the Crystalys and their Twins of the maze and capture every loot zone, and the door of the Warlord's room opens. Until then the Warlord cannot be hurt. The other aliens stay where they are, and you can destroy them too.
7. **Defeat the Warlord.** Break its shield and hull, and answer its abilities. When it falls the dungeon is cleared.
8. **Get paid.** The pay comes at the moment the Warlord falls. The dungeon stays open a little longer for the pilots inside, then closes.

## Entering

To enter a dungeon you need a **ship in flight**, so press **Play** first and then open the Clan window, and a [group](/wiki/03-Mechanics/Groups.md) with enough members of the clan in it. You also need the **level** that the stage asks for, and you cannot be inside another dungeon. The dungeon's party has a size limit: once it is full nobody else can enter.

A co-leader or the leader opens a dungeon, one at a time for the clan, and only up to the number of dungeons a day. The clan bank has to hold the price. A clan can open a stage only after it has cleared the stage before it.

Inside a dungeon you cannot change world, and the Jump CPU and the Base CPU do not work. The **Leave** button in the Clan dungeon window takes you out. It asks you to confirm first, unless the Warlord has already fallen: then you go at once. A pilot who left, or who was destroyed, can fly back in; the list under **At a glance** says how often, and how long he waits between two returns.

### The clan portal and the call

When a dungeon is opened, the clan gets a **portal** for it on the home map of each company (`M-1`, `T-1` and `G-1`), a little way outside the safe zone of the station. Only the pilots of the clan can see it: for everyone else it is not there. It has no safe zone of its own. Fly up to it and jump as at any other portal, and it takes you into the dungeon under the rules of **Enter**: a ship in flight, a group with enough members of the clan, the level of the stage and room in the party. Once the dungeon has started, only the pilots who were already inside can use it. The portal is gone when the dungeon is over.

While the clan's dungeon is gathering and you are flying somewhere else, a **call** comes to you: a card at the top of the flight screen, with a sound. It says who opened the dungeon, how many pilots are inside and how long the dungeon stays open. **Join** flies you in, as **Enter** does on the Dungeons tab, and when you leave the dungeon your ship comes back to where it was. Join is greyed out while your group is too small. **Not now** hides the card for that dungeon. If your group is already inside and the dungeon is waiting for you, the card says so. The card reaches the pilots of the clan who are flying, not the ones docked at a station, and who have the level that the stage asks. You can turn the card and its sound off with **Clan dungeon alerts** in Settings › General › Groups.

### The Clan dungeon window

Inside a dungeon the run has a window of its own, **Clan dungeon**. It shows the time that has gone and what is left, how many aliens fly and how many have been destroyed, what the party should do now (explore the maze, hold a zone, find the boss, destroy three quarters of the Crystalys and their Twins and capture every loot zone, defeat the Warlord), the hold bar while you stand in a zone, the Warlord's ability with its countdown, and the **Leave** button. It is a window like the others: drag it by its title bar and close it with the red light in its corner. It opens by itself when you enter a dungeon, once for each dungeon: if you close it, it stays closed until the next dungeon. The toolbar has a **Clan dungeon** button for it while you are in a dungeon. While the window is closed, an ability of the Warlord that is about to start or is at work shows as a one-line strip with its name and countdown. Click the strip to open the window again. While a reward vote or a booster choice is open and its window is closed, the Clan dungeon window has a line for it, with its clock and a **Choose** button that opens it again.

## The stages

A dungeon has a stage, and the stage is its difficulty. A higher stage has tougher aliens that hit harder, and it pays more. The multipliers in the table are the aliens'. Damage means their lasers and rockets. The Warlord does not follow the table: it keeps its own numbers for each stage, further down. The table also says how many aliens a stage sends compared with the first. The **price** is taken from the clan bank when the dungeon is opened.

<!-- dungeons-stages:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Stage | Needs | Hull and shield of the aliens | Number of aliens | Damage of the aliens | Price of the dungeon (credits, from the clan bank) |
| :--- | :--- | ---: | ---: | ---: | ---: |
| **Stage 1** | From level 6 | ×1 | ×1 | ×1 | 500,000 |
| **Stage 2** | From level 7 | ×1.5 | ×1 | ×1.5 | 1,000,000 |
| **Stage 3** | From level 8 | ×2 | ×1 | ×2 | 2,000,000 |
| **Corrupt Dungeon** | From level 9 | ×2.5 | ×1 | ×4 | 4,000,000 |

<!-- dungeons-stages:end -->

## The maze

Each dungeon is a closed maze on a map of its own, one of the maps in the list above, and the maze is one of several layouts. The maze fills the whole map, from edge to edge: a grid of rooms and corridors with solid walls. Ships cannot cross a wall, and a wall blocks shots, so a wall is cover. A meteor falls from above, and a wall does not stop it.

**Rooms and doors.** The start room, where you land, and the Warlord's room, at the far end, each have one door. A shut door is a wall to ships, shots and aliens alike. The start door opens when the dungeon starts. The Warlord's door stays locked until three quarters of the Crystalys and their Twins are destroyed and every loot zone is captured (see [the locked room](#the-locked-room)). Between them the maze has a loot room for each loot zone.

**Fog.** The maze is dark. In flight you see its walls and its aliens only where the party has been, and a short way round each ship of the party. A room counts as explored as soon as one of you is in it. The minimap is the same: a chart of the whole floor that fills in as the party explores it, with the entrance, the door of the Warlord's room, the zones you have found and the Warlord once you have found it. The pilots of your own party are always shown.

## The aliens

Four kinds of alien guard the maze. They wait in packs in the corridors, never in a room, and a pack comes out the moment a pilot flies into the stretch of corridor where it waits. Nothing is on the map where no pilot has been, so no pack stands behind the walls, deep in the maze, before you get there. A pack does not wait for room: it is on the map in that same moment, however many aliens are already out. A stretch of corridor holds one pack, so the stretch you fly into has one pack to meet and not the sum of several (a party of ten has more packs than stretches, and there one stretch holds two, which both come out). A pack that is out does not wait for you: it hunts the party through the maze, and a pack that loses everyone goes back to where it came out and heals. A pack comes out once: one that you destroy does not come back, and one that you fly away from stays on the map. The waves of the loot zones are different: the dungeon keeps only so many aliens in the air at once, and that number grows with the size of the party, so a wave that would pass it waits for room, and a pack that you destroy lets the next wave in. A bigger party meets more aliens in proportion, a smaller party fewer, and a kind of alien never drops below one.

<!-- dungeons-population:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Aliens, for a party of 5 | Stage 1 | Stage 2 | Stage 3 | Corrupt Dungeon |
| :--- | ---: | ---: | ---: | ---: |
| Dungeon Goombah | 156 | 156 | 156 | 156 |
| Dungeon Pirate | 34 | 34 | 34 | 34 |
| Dungeon Crystalys | 34 | 34 | 34 | 34 |
| Dungeon Crystalys Twin | 11 | 11 | 11 | 11 |
| Together | 235 | 235 | 235 | 235 |
| To open the boss room | 34 | 34 | 34 | 34 |
| The wave of a loot zone | 12 × Dungeon Goombah and 1 × Dungeon Crystalys | 12 × Dungeon Goombah and 1 × Dungeon Crystalys | 12 × Dungeon Goombah and 1 × Dungeon Crystalys | 12 × Dungeon Goombah and 1 × Dungeon Crystalys |

- **A loot zone's wave waits for room**: Once 10 for each pilot of the party are alive, or 70 in all

<!-- dungeons-population:end -->

Each kind in turn. The hull and shield are the usual ones times the multiplier of the stage in the column.

<!-- dungeons-enemies:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

### Dungeon Goombah

- **Looks like**: Goombah
- **Flies in packs of**: 6
- **Pays and drops like**: Goombah

|  | Stage 1 | Stage 2 | Stage 3 | Corrupt Dungeon |
| :--- | ---: | ---: | ---: | ---: |
| Hull | {{guide:vitals.hull@Dungeon Goombah}} | {{guide:vitals.hull*1.5@Dungeon Goombah}} | {{guide:vitals.hull*2@Dungeon Goombah}} | {{guide:vitals.hull*2.5@Dungeon Goombah}} |
| Shield | {{guide:vitals.shield@Dungeon Goombah}} | {{guide:vitals.shield*1.5@Dungeon Goombah}} | {{guide:vitals.shield*2@Dungeon Goombah}} | {{guide:vitals.shield*2.5@Dungeon Goombah}} |
| Laser damage (a volley a second) | {{guide:vitals.dps@Dungeon Goombah}} | {{guide:vitals.dps*1.5@Dungeon Goombah}} | {{guide:vitals.dps*2@Dungeon Goombah}} | {{guide:vitals.dps*4@Dungeon Goombah}} |
| Speed | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} |
| Laser range | 800 | 800 | 800 | 800 |
| Aggro radius | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} |
| Pay and loot, times the original's | ×1 | ×1.5 | ×2 | ×2.5 |
| Credits for a kill | {{guide:spoils.pay.credits@Goombah#1}} | {{guide:spoils.pay.credits*1.5@Goombah#1}} | {{guide:spoils.pay.credits*2@Goombah#1}} | {{guide:spoils.pay.credits*2.5@Goombah#1}} |
| Thulium for a kill | {{guide:spoils.pay.thulium@Goombah#1}} | {{guide:spoils.pay.thulium*1.5@Goombah#1}} | {{guide:spoils.pay.thulium*2@Goombah#1}} | {{guide:spoils.pay.thulium*2.5@Goombah#1}} |
| Experience for a kill | {{guide:spoils.pay.experience@Goombah#1}} | {{guide:spoils.pay.experience*1.5@Goombah#1}} | {{guide:spoils.pay.experience*2@Goombah#1}} | {{guide:spoils.pay.experience*2.5@Goombah#1}} |
| Honor for a kill | {{guide:spoils.pay.honor@Goombah#1}} | {{guide:spoils.pay.honor*1.5@Goombah#1}} | {{guide:spoils.pay.honor*2@Goombah#1}} | {{guide:spoils.pay.honor*2.5@Goombah#1}} |

### Dungeon Pirate

- **Looks like**: Pirate Boss
- **Flies in packs of**: 2
- **Pays and drops like**: Pirate Boss
- **Rocket**: A straight rocket every 5 s, range 1,100 units

|  | Stage 1 | Stage 2 | Stage 3 | Corrupt Dungeon |
| :--- | ---: | ---: | ---: | ---: |
| Hull | {{guide:vitals.hull@Dungeon Pirate}} | {{guide:vitals.hull*1.5@Dungeon Pirate}} | {{guide:vitals.hull*2@Dungeon Pirate}} | {{guide:vitals.hull*2.5@Dungeon Pirate}} |
| Shield | {{guide:vitals.shield@Dungeon Pirate}} | {{guide:vitals.shield*1.5@Dungeon Pirate}} | {{guide:vitals.shield*2@Dungeon Pirate}} | {{guide:vitals.shield*2.5@Dungeon Pirate}} |
| Laser damage (a volley a second) | {{guide:vitals.dps@Dungeon Pirate}} | {{guide:vitals.dps*1.5@Dungeon Pirate}} | {{guide:vitals.dps*2@Dungeon Pirate}} | {{guide:vitals.dps*4@Dungeon Pirate}} |
| Rocket damage | {{guide:behaviour.ability:rocket.damage@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*1.5@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*2@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*4@Dungeon Pirate}} |
| Speed | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} |
| Laser range | 700 | 700 | 700 | 700 |
| Aggro radius | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} |
| Pay and loot, times the original's | ×1 | ×1.5 | ×2 | ×2.5 |
| Credits for a kill | {{guide:spoils.pay.credits@Pirate Boss#1}} | {{guide:spoils.pay.credits*1.5@Pirate Boss#1}} | {{guide:spoils.pay.credits*2@Pirate Boss#1}} | {{guide:spoils.pay.credits*2.5@Pirate Boss#1}} |
| Thulium for a kill | {{guide:spoils.pay.thulium@Pirate Boss#1}} | {{guide:spoils.pay.thulium*1.5@Pirate Boss#1}} | {{guide:spoils.pay.thulium*2@Pirate Boss#1}} | {{guide:spoils.pay.thulium*2.5@Pirate Boss#1}} |
| Experience for a kill | {{guide:spoils.pay.experience@Pirate Boss#1}} | {{guide:spoils.pay.experience*1.5@Pirate Boss#1}} | {{guide:spoils.pay.experience*2@Pirate Boss#1}} | {{guide:spoils.pay.experience*2.5@Pirate Boss#1}} |
| Honor for a kill | {{guide:spoils.pay.honor@Pirate Boss#1}} | {{guide:spoils.pay.honor*1.5@Pirate Boss#1}} | {{guide:spoils.pay.honor*2@Pirate Boss#1}} | {{guide:spoils.pay.honor*2.5@Pirate Boss#1}} |

### Dungeon Crystalys

- **Looks like**: Crystalys
- **Flies in packs of**: 2
- **Pays and drops like**: Crystalys

|  | Stage 1 | Stage 2 | Stage 3 | Corrupt Dungeon |
| :--- | ---: | ---: | ---: | ---: |
| Hull | {{guide:vitals.hull@Dungeon Crystalys}} | {{guide:vitals.hull*1.5@Dungeon Crystalys}} | {{guide:vitals.hull*2@Dungeon Crystalys}} | {{guide:vitals.hull*2.5@Dungeon Crystalys}} |
| Shield | {{guide:vitals.shield@Dungeon Crystalys}} | {{guide:vitals.shield*1.5@Dungeon Crystalys}} | {{guide:vitals.shield*2@Dungeon Crystalys}} | {{guide:vitals.shield*2.5@Dungeon Crystalys}} |
| Laser damage (a volley a second) | {{guide:vitals.dps@Dungeon Crystalys}} | {{guide:vitals.dps*1.5@Dungeon Crystalys}} | {{guide:vitals.dps*2@Dungeon Crystalys}} | {{guide:vitals.dps*4@Dungeon Crystalys}} |
| Speed | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} |
| Laser range | 900 | 900 | 900 | 900 |
| Aggro radius | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} |
| Pay and loot, times the original's | ×1 | ×1.5 | ×2 | ×2.5 |
| Credits for a kill | {{guide:spoils.pay.credits@Crystalys#1}} | {{guide:spoils.pay.credits*1.5@Crystalys#1}} | {{guide:spoils.pay.credits*2@Crystalys#1}} | {{guide:spoils.pay.credits*2.5@Crystalys#1}} |
| Thulium for a kill | {{guide:spoils.pay.thulium@Crystalys#1}} | {{guide:spoils.pay.thulium*1.5@Crystalys#1}} | {{guide:spoils.pay.thulium*2@Crystalys#1}} | {{guide:spoils.pay.thulium*2.5@Crystalys#1}} |
| Experience for a kill | {{guide:spoils.pay.experience@Crystalys#1}} | {{guide:spoils.pay.experience*1.5@Crystalys#1}} | {{guide:spoils.pay.experience*2@Crystalys#1}} | {{guide:spoils.pay.experience*2.5@Crystalys#1}} |
| Honor for a kill | {{guide:spoils.pay.honor@Crystalys#1}} | {{guide:spoils.pay.honor*1.5@Crystalys#1}} | {{guide:spoils.pay.honor*2@Crystalys#1}} | {{guide:spoils.pay.honor*2.5@Crystalys#1}} |

### Dungeon Crystalys Twin

- **Looks like**: Crystalys, 1.4 times as big
- **Flies in packs of**: 1
- **Pays and drops like**: Crystalys

|  | Stage 1 | Stage 2 | Stage 3 | Corrupt Dungeon |
| :--- | ---: | ---: | ---: | ---: |
| Hull | {{guide:vitals.hull@Dungeon Crystalys Twin}} | {{guide:vitals.hull*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.hull*2@Dungeon Crystalys Twin}} | {{guide:vitals.hull*2.5@Dungeon Crystalys Twin}} |
| Shield | {{guide:vitals.shield@Dungeon Crystalys Twin}} | {{guide:vitals.shield*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.shield*2@Dungeon Crystalys Twin}} | {{guide:vitals.shield*2.5@Dungeon Crystalys Twin}} |
| Laser damage (a volley a second) | {{guide:vitals.dps@Dungeon Crystalys Twin}} | {{guide:vitals.dps*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.dps*2@Dungeon Crystalys Twin}} | {{guide:vitals.dps*4@Dungeon Crystalys Twin}} |
| Speed | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} |
| Laser range | 900 | 900 | 900 | 900 |
| Aggro radius | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} |
| Pay and loot, times the original's | ×2 | ×3 | ×4 | ×5 |
| Credits for a kill | {{guide:spoils.pay.credits*2@Crystalys#1}} | {{guide:spoils.pay.credits*3@Crystalys#1}} | {{guide:spoils.pay.credits*4@Crystalys#1}} | {{guide:spoils.pay.credits*5@Crystalys#1}} |
| Thulium for a kill | {{guide:spoils.pay.thulium*2@Crystalys#1}} | {{guide:spoils.pay.thulium*3@Crystalys#1}} | {{guide:spoils.pay.thulium*4@Crystalys#1}} | {{guide:spoils.pay.thulium*5@Crystalys#1}} |
| Experience for a kill | {{guide:spoils.pay.experience*2@Crystalys#1}} | {{guide:spoils.pay.experience*3@Crystalys#1}} | {{guide:spoils.pay.experience*4@Crystalys#1}} | {{guide:spoils.pay.experience*5@Crystalys#1}} |
| Honor for a kill | {{guide:spoils.pay.honor*2@Crystalys#1}} | {{guide:spoils.pay.honor*3@Crystalys#1}} | {{guide:spoils.pay.honor*4@Crystalys#1}} | {{guide:spoils.pay.honor*5@Crystalys#1}} |

<!-- dungeons-enemies:end -->

## The Warlord

The Warlord waits in the room at the far end of the maze, and its fall is what pays the clear. It pays no kill of its own, as the other aliens do. It is a Crystalys grown huge. Its hull and shield grow with the size of the party: the more pilots enter, the tougher it is, in proportion. It never leaves its room, whether the door is shut or open: it keeps inside the room's walls and does not hunt through the corridors. A pilot outside can draw it only to the edge of the room, and it still shoots through an open door at whatever its laser reaches. It uses its abilities one at a time, in a random order, each with a cooldown of its own. From stage 2 its laser fires at two pilots at once: the two nearest ones it can see each take a whole volley.

<!-- dungeons-boss:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **Looks like**: Crystalys, 3 times as big
- **Shield recharge**: 3,000 a second, after 15 s without damage

|  | Stage 1 | Stage 2 | Stage 3 | Corrupt Dungeon |
| :--- | ---: | ---: | ---: | ---: |
| Hull | {{guide:vitals.hull@Dungeon Warlord}} | {{guide:vitals.hull*1.5@Dungeon Warlord}} | {{guide:vitals.hull*2.5@Dungeon Warlord}} | {{guide:vitals.hull*3.5@Dungeon Warlord}} |
| Shield | {{guide:vitals.shield@Dungeon Warlord}} | {{guide:vitals.shield*1.5@Dungeon Warlord}} | {{guide:vitals.shield*2.5@Dungeon Warlord}} | {{guide:vitals.shield*3.5@Dungeon Warlord}} |
| Laser damage (a volley a second) | {{guide:vitals.dps*0.875~1.125@Dungeon Warlord}} | {{guide:vitals.dps*1.3125~1.6875@Dungeon Warlord}} at each of 2 pilots | {{guide:vitals.dps*1.75~2.25@Dungeon Warlord}} at each of 2 pilots | {{guide:vitals.dps*2.45~3.15@Dungeon Warlord}} at each of 2 pilots |
| Speed | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} |
| Laser range | 1,100 | 1,100 | 1,100 | 1,100 |

The hull and shield above are for a party of 5. They grow with the party: these are the Warlord's hull and shield together, by the number of pilots in the party when the dungeon starts.

| Pilots in the party | Stage 1 | Stage 2 | Stage 3 | Corrupt Dungeon |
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

### The locked room

The door of the Warlord's room is shut from the moment the dungeon is opened, and while it is shut the Warlord cannot be hurt: no laser, rocket or blast touches it, and it uses no ability. The door opens, for good, when **three quarters of the Crystalys and their Twins** that the dungeon was made with are destroyed, rounded up (the table of the aliens above counts them for a party of 5, and its last row says how many it takes). The door also waits for the loot zones: **every loot zone of the maze has to be captured** too, and a zone is captured once its hold bar is full and its vote has opened (see [Loot zones](#loot-zones)). The door opens only when both are true. The aliens that count are the Crystalys and the Twins in the packs of the maze, and whoever destroys them. A pack comes out only when a pilot flies into its stretch of corridor, so the party has to find enough of them to open the door. The other aliens, the waves of the loot zones, the Goombahs that the Warlord calls and the Warlord itself do not count toward the door.

The Clan dungeon window counts how many more of them have to be destroyed to open the room and says, in a chip, that the Warlord cannot be hurt, and a message tells you when the room is unlocked. A pack that has not come out yet counts in full, so the party has to find the Crystalys and their Twins in the maze and fly into their stretches of corridor. **The other aliens do not go away when the door opens.** They stay in the maze, come out when a pilot flies into their stretch of corridor and can be destroyed as before, so a party that wants to can destroy all of them before it fights the Warlord: the count of aliens in the window goes on to all the aliens the dungeon was made with, and reads full when none is left. They pay as they fall ([what the aliens pay](#what-the-aliens-pay)), and the ones that are still alive when the Warlord falls leave with the dungeon. On the minimap the door is a red line while it is locked and a green one when it is open. A dungeon is never a trap: the time limit still ends a dungeon whose door stays shut, and an administrator can unlock the room of a stuck dungeon. The window counts the loot zones still to be captured as well as the aliens still to be destroyed, and the tip of the door on the minimap says what it waits for.

### Its abilities

- **The red ring** of the Lifesteal aura hurts every pilot inside it and heals the Warlord with the damage. The Shield absorption has a red ring too: it drains the shields of the pilots inside and charges the Warlord's. In both, leave the ring, or stand behind a wall.
- **The amber rings** of the Meteor drop show where meteors will land a moment later. Keep moving and get out of the ring before it lands.
- **Focus Most Wanted** marks the pilot who has dealt the most damage to the Warlord, with a gold bracket on his ship, and the Warlord fires an extra bolt at him every second while it lasts. Its aim does not change: it goes on shooting the nearest pilot it can see, so a marked pilot who is also the nearest takes both. The extra bolt needs a clear line and the reach of the Warlord's laser, so a wall or some distance saves him. It does not start while nobody has dealt any damage.
- **The Rocket barrage** sends a homing rocket at every pilot the Warlord can see, and sends another round every few seconds while it lasts. A wall in the way stops a rocket. A ring shows which pilot a rocket follows. An EMP Charge or a cloak shakes them off.
- **The Swarm assist** is the Warlord calling its Goombahs. While they live it cannot be hurt, and it does not fire or use any other ability. Destroy them all: the banner counts how many are left. If a minute goes by, the Warlord can be hurt again and the Goombahs that are left stay and fight on. They do not count for the boss room, and they pay nothing.
- **The Zone of Chaos** is a violet ring on the ground, round the Warlord, and for as long as it lasts it goes wherever the Warlord goes. Nobody inside the ring can attack, with lasers or rockets, though repairs, cloaks and flying still work, and the Warlord and its aliens fire as ever. The ring shows a moment before it takes hold: step out of it and stay out, because it follows the Warlord. A pilot outside can still fire, as far as his weapons reach.
- **Phantom's Lance** makes the Warlord vanish for a second. It comes back somewhere else in its room with three illusions of itself. While an illusion lives it fires at the nearest pilot it can see with half of the Warlord's volley and heals the Warlord's hull and shield every second (the table of the abilities has the numbers). The illusions have a hull of their own: destroy them to stop the healing. They pay nothing, and they leave with the Warlord when it falls. The Warlord can be destroyed while they live.
- **The Radiation Donut** lights three rings of radiation round the place where the Warlord stood when it began the ability, one after another from the Warlord outward, with a second or two between two rings. Each ring shows its two edges a moment before it lights, and then burns every pilot inside it for a few seconds, straight from the hull (the table of the abilities has the times and the share of the hull a second). A ring does not go out when the next one lights: two rings, and at the higher stages all three, can burn at once. The hole round the Warlord, the ground between the rings and the ground outside the last one are safe: stay on them, and leave a ring before it lights. A wall does not stop the radiation and a cloak does not save a pilot from it; the Radiation tech lowers the dose.

<!-- dungeons-abilities:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Ability | Warm-up | Lasts | Cooldown | Ring radius (units) | The Warlord regains, at most |
| :--- | ---: | :--- | ---: | ---: | :--- |
| **Lifesteal aura** | 2 s | 15 s | 2 min | 900 | 8% of its hull and shield |
| **Meteor drop** | 1.5 s | 3 volleys, 4 s apart | 2 min | 546 | – |
| **Focus Most Wanted** | 1 s | 20 s | 2 min | – | – |
| **Rocket barrage** | 1.5 s | 45 s | 2 min | – | – |
| **Shield absorption** | 2 s | 15 s | 2 min | 900 | 6% of its shield |
| **Swarm assist** | 2 s | Up to 1 min | 3 min | – | – |
| **Zone of Chaos** | 2 s | 15 s | 2 min | 900 | – |
| **Phantom's Lance** | 1.5 s | 1 s | 2 min | – | – |
| **Radiation Donut** | 1 s | Up to 10 s | 75 s | 2,150 | – |

| Ability | Stage 1 | Stage 2 | Stage 3 | Corrupt Dungeon |
| :--- | :--- | :--- | :--- | :--- |
| **Lifesteal aura** | {{guide:behaviour.ability:lifesteal.drainPerSec@Dungeon Warlord}} a second | {{guide:behaviour.ability:lifesteal.drainPerSec*1.25@Dungeon Warlord}} a second | {{guide:behaviour.ability:lifesteal.drainPerSec*1.5@Dungeon Warlord}} a second | {{guide:behaviour.ability:lifesteal.drainPerSec*1.75@Dungeon Warlord}} a second |
| **Meteor drop** | 6 meteors a volley, {{guide:behaviour.ability:meteor.damage@Dungeon Warlord}} each | 8 meteors a volley, {{guide:behaviour.ability:meteor.damage*1.25@Dungeon Warlord}} each | 10 meteors a volley, {{guide:behaviour.ability:meteor.damage*1.5@Dungeon Warlord}} each | 12 meteors a volley, {{guide:behaviour.ability:meteor.damage*1.75@Dungeon Warlord}} each |
| **Focus Most Wanted** | {{guide:vitals.dps*1.3125~1.6875@Dungeon Warlord}} an extra bolt at the pilot with the most damage dealt, one every 1 s | {{guide:vitals.dps*1.96875~2.53125@Dungeon Warlord}} an extra bolt at the pilot with the most damage dealt, one every 1 s | {{guide:vitals.dps*2.625~3.375@Dungeon Warlord}} an extra bolt at the pilot with the most damage dealt, one every 1 s | {{guide:vitals.dps*3.675~4.725@Dungeon Warlord}} an extra bolt at the pilot with the most damage dealt, one every 1 s |
| **Rocket barrage** | {{guide:behaviour.ability:barrage.damageMin@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage@Dungeon Warlord}} a rocket at every pilot, one every 15 s | {{guide:behaviour.ability:barrage.damageMin*1.25@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.25@Dungeon Warlord}} a rocket at every pilot, one every 15 s | {{guide:behaviour.ability:barrage.damageMin*1.5@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.5@Dungeon Warlord}} a rocket at every pilot, one every 15 s | {{guide:behaviour.ability:barrage.damageMin*1.75@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.75@Dungeon Warlord}} a rocket at every pilot, one every 15 s |
| **Shield absorption** | {{guide:behaviour.ability:absorb.drainPerSec@Dungeon Warlord}} shield a second | {{guide:behaviour.ability:absorb.drainPerSec*1.25@Dungeon Warlord}} shield a second | {{guide:behaviour.ability:absorb.drainPerSec*1.5@Dungeon Warlord}} shield a second | {{guide:behaviour.ability:absorb.drainPerSec*1.75@Dungeon Warlord}} shield a second |
| **Swarm assist** | 12 Goombahs | 18 Goombahs | 24 Goombahs | 30 Goombahs |
| **Zone of Chaos** | Pilots inside the ring cannot attack | Pilots inside the ring cannot attack | Pilots inside the ring cannot attack | Pilots inside the ring cannot attack |
| **Phantom's Lance** | 3 illusions; each fires 50% of the Warlord's volley and, while it lives, heals the Warlord 50,000 hull and 50,000 shield a second | 3 illusions; each fires 50% of the Warlord's volley and, while it lives, heals the Warlord 50,000 hull and 50,000 shield a second | 3 illusions; each fires 50% of the Warlord's volley and, while it lives, heals the Warlord 50,000 hull and 50,000 shield a second | 3 illusions; each fires 50% of the Warlord's volley and, while it lives, heals the Warlord 50,000 hull and 50,000 shield a second |
| **Radiation Donut** | 3 rings, lit one after another; each burns for 2 s and takes 8% of a pilot's hull a second | 3 rings, lit one after another; each burns for 3 s and takes 8% of a pilot's hull a second | 3 rings, lit one after another; each burns for 4.5 s and takes 8% of a pilot's hull a second | 3 rings, lit one after another; each burns for 6 s and takes 8% of a pilot's hull a second |

<!-- dungeons-abilities:end -->

### Its three steps

<!-- mob-ladder:begin -->
<!-- Generated from server/Resources/MobAbilities.json (and the client's locales/<language>/mobs.toml) by scripts/mob-abilities-wiki.sh: don't edit by hand. -->

The Warlord has three steps ([how they work](/wiki/03-Mechanics/Special-Abilities.md#the-bosses-three-steps)); each one happens once.

- **Under two thirds**: The gap between its abilities falls to 4 s and their waits to ×0.75.
- **Under a third**: The gap falls to 2 s, their waits to ×0.5 and its damage rises to ×1.25; it casts one free Meteor volley, and its Swarm never comes back faster than every 120 s.
- **A pause at each step.** When a step begins the Warlord cannot be hurt for 3 s.

<!-- mob-ladder:end -->

## Loot zones

A ring on the floor of the maze marks each loot zone once the party has found it. Stand inside it for a moment and the zone wakes, and a wave of aliens comes for it. Then the party has to **hold** the zone: keep a pilot inside until the bar fills. The more pilots stand in the ring, the faster the bar fills: a number beside the bar says how many times faster, and the table below gives the times. Enough aliens in the ring stop the bar (the list below says how many), and it runs back while nobody is inside, so clear the wave first. When the zone opens, the party sees three different cards and **votes** for one. A zone opens once, and its wave does not come again. The vote is a small window of its own on the right side of the screen, with a row for each reward: its picture, its name, how many you get and how many votes it has. Point at a row to read what it is and who gets it, and press a row to vote for it (press another row to change your vote). The window opens by itself for each vote and does not cover the fight, so you can fly on while the party chooses. Drag it where you like, or close it with the red light; the **Choose** button in the Clan dungeon window opens it again. Your vote still counts, and the clock keeps running, while the window is closed.

<!-- dungeons-zones:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **Loot zones**: 6 in every maze
- **Radius**: 450 units
- **Waking**: Stand inside the ring for 2 s
- **Holding**: Keep a pilot inside for 30 s. The hold stops while 3 or more aliens are in the ring, and runs back while nobody is
- **Choosing**: The party has 45 s to vote. The vote ends sooner when every pilot present has voted, or one card has more than half of the votes

More pilots in the ring hold a zone faster. How long a zone takes to hold:

| Pilots in the ring | Time to hold the zone |
| :--- | ---: |
| 1 | 30 s |
| 2 | 20 s |
| 3 | 15 s |
| 4 | 12 s |
| 5 or more | 10 s |

<!-- dungeons-zones:end -->

### Boosters

At stages 2 and 3 the party earns boosters by destroying the aliens of the dungeon. A booster drops at every tenth of them: when a tenth of the aliens is destroyed, then two tenths, and so on up to all of them, ten drops in all. Every alien the dungeon was made with counts, whoever destroys it (it is the count of aliens destroyed in the Clan dungeon window); the waves of the loot zones and the aliens the Warlord calls do not, so a zone brings no booster. At each drop every pilot gets a window of half a minute to pick a temporary booster for himself out of three that the game draws at random from five: **Damage** (your lasers hit harder), **HP** (your ship holds more hull), **Shield** (your shield holds more), **Speed** (your ship flies faster) and **Shield Recharge** (your shield refills faster). Press a card to pick it. If you do not answer in time, the game picks HP for you, or the first of the three if HP is not one of them. A pick is worth 3% at stage 3 and 1.5% at stage 2, so ten picks add up to thirty percent at the most at stage 3 and fifteen percent at stage 2, whichever kinds they are. Stage 1 has no boosters. The three boosters are the rows of a small window of their own, like the reward vote: it opens by itself at every drop on the right side of the screen, and the half minute is its clock. Point at a row to read what the kind does and how much of it you already have. Drag the window, close it with the red light, or open it again with the **Choose** button in the Clan dungeon window.

The tenth drop comes with the last alien. A party that destroys every alien before it fights the Warlord gets all ten drops; a party that opens the room of the Warlord and flies on gets the drops of the aliens it has destroyed by then, and the aliens that are left stay and can still be destroyed. Once the fight with the Warlord has begun, no booster drops any more.

A booster lasts until the dungeon is cleared. If you leave the dungeon, or are destroyed, you lose your boosters, and you get them back when you fly in again. A chip under the Clan dungeon window lists what you have.

### The cards

The cards are drawn one by one from the pool below. The chance is that of a card in one draw. Every card goes to every pilot who is paid, gear cards too: a card with many copies gives each of them that many, and a gear card gives each of them a piece of his own, forged for him. A pilot who is not paid gets no card either, and a zone that was opened in a dungeon that fails pays nothing.

<!-- dungeons-cards:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Card | Stage 1 | Stage 2 | Stage 3 | Corrupt Dungeon | Chance | Goes to |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Thulium | 4,000 | 6,000 | 10,000 | 10,000 | 23.9% | Every paid pilot |
| Velkonite Reinforced Plate | 10 | 15 | 25 | 25 | 13.65% | Every paid pilot |
| Velkonite | 200 | 300 | 500 | 500 | 13.65% | Every paid pilot |
| Orvium | 200 | 300 | 500 | 500 | 13.65% | Every paid pilot |
| Ultra Core | 5,000 | 7,500 | 12,500 | 12,500 | 11.4% | Every paid pilot |
| Experimental Fusion Core | 3,000 | 4,500 | 7,500 | 7,500 | 9.1% | Every paid pilot |
| Dark Matter | 10 | 16 | 24 | 24 | 9.1% | Every paid pilot |
| Dark Matter Plate | 4 | 6 | 8 | 8 | 4.55% | Every paid pilot |
| Starfire-III | – | – | 1 | 1 | 0.07% | Every paid pilot |
| Helios Beam | – | – | 1 | 1 | 0.07% | Every paid pilot |
| Engine III | – | – | 1 | 1 | 0.07% | Every paid pilot |
| Adaptive Core III | – | – | 1 | 1 | 0.07% | Every paid pilot |
| Heavy Shield Core | – | – | 1 | 1 | 0.07% | Every paid pilot |
| Momentum Thruster IV | – | – | 1 | 1 | 0.07% | Every paid pilot |
| Impulse Thruster IV | – | – | 1 | 1 | 0.07% | Every paid pilot |
| Hull Plating II | – | – | 1 | 1 | 0.07% | Every paid pilot |
| Hull Plating III | – | – | 1 | 1 | 0.07% | Every paid pilot |
| Damage Amp IV | – | – | 1 | 1 | 0.07% | Every paid pilot |
| Crit Amp IV | – | – | 1 | 1 | 0.07% | Every paid pilot |
| Penetration Amp IV | – | – | 1 | 1 | 0.07% | Every paid pilot |
| Capacity Shield Cell IV | – | – | 1 | 1 | 0.08% | Every paid pilot |
| Absorption Shield Cell IV | – | – | 1 | 1 | 0.08% | Every paid pilot |

- **Gear**: The cards with one copy are gear: together 1% of the cards

<!-- dungeons-cards:end -->

The cards with one copy are **gear**, and only a stage 3 dungeon can offer them. A piece of gear is forged for every paid pilot as it is paid out: each of them rolls an [enchant tier](/wiki/06-Items/Overview.md#item-enchants) of his own with the same chances as a piece you build in the Assembly, so most come as Standard, and a higher tier, up to Ascendant, with buffs, is a rare find. Each piece also rolls its [integrity](/wiki/06-Items/Forge.md#integrity-and-fractures), the way a piece you craft does.

## Pay

When the Warlord falls, every pilot who earned it is paid, once for the clear. The cards that the party chose come on top of the pay of the stage. There is no world multiplier: the pay is the same in every world.

The **Orvium Reinforced Plates** and the Forge's **Echo Shards** and **Lattice Shards** are not a card of the vote. They are part of the pay of the stage, and each paid pilot gets them once for the clear. The **Heartshards** are paid differently: the line under the table says how. The items that the clear pays are not Marketable: you cannot [sell them at the Auction](/wiki/03-Mechanics/Auction.md#marketable-items).

<!-- dungeons-pay:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Stage | Honor | Experience | Credits | Thulium | x4 ammo | Orvium Reinforced Plates | Echo Shards | Lattice Shards | PvE ranking points |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Stage 1** | 25,000 | 600,000 | 5,000,000 | 8,000 | 4,000 | 5 | 24 | 10 | 850 |
| **Stage 2** | 50,000 | 1,500,000 | 10,000,000 | 18,000 | 9,000 | 10 | 16 | 12 | 2,000 |
| **Stage 3** | 100,000 | 2,400,000 | 17,500,000 | 30,000 | 15,000 | 15 | 16 | 14 | 3,400 |
| **Corrupt Dungeon** | 200,000 | 3,300,000 | 25,000,000 | 42,000 | 21,000 | 20 | 16 | 16 | 5,300 |

- **Heartshards**: 1 with the first paid clear of each stage in a season, and a 5% chance of one more with every paid clear.

<!-- dungeons-pay:end -->

### Who is paid

These rules decide who is paid **for the clear**. A clear is played in full even when it pays nothing, and the result screen says why. Entering is never refused because you were paid for a stage already: the clear itself just pays nothing, and the aliens you hurt still pay you ([what the aliens pay](#what-the-aliens-pay)). The aliens read the same rules, one kill at a time, except the share in the fight and the two limits.

<!-- dungeons-rules:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **A day**: A stage pays a pilot once in a UTC day: the day the Warlord falls
- **A week**: A pilot is paid for at most 14 stage clears in a UTC week, Monday to Sunday
- **Inside**: At least 2 min in all
- **A share in the fight**: At least one of these: dealt 0.1% of the Warlord's hull and shield; destroyed 10 of the dungeon's aliens; healed other pilots for 50,000 during the fight with the Warlord

<!-- dungeons-rules:end -->

### What a day and a week are worth

What a pilot can be paid for the clears in one day, and in the best week that the limits allow (the pay of the aliens comes on top). The last column is what the pay adds to your [PvE ranking points](/wiki/03-Mechanics/Ranks.md#how-you-earn-pve-points).

<!-- dungeons-totals:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Pay for each pilot | Honor | Experience | Credits | Thulium | x4 ammo | Orvium Reinforced Plates | Echo Shards | Lattice Shards | PvE ranking points |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| One day, every stage once | 375,000 | 7,800,000 | 57,500,000 | 98,000 | 49,000 | 50 | 72 | 52 | 11,550 |
| The best week: 7 × Corrupt Dungeon and 7 × Stage 3 | 2,100,000 | 39,900,000 | 297,500,000 | 504,000 | 252,000 | 245 | 224 | 210 | 60,900 |

The experience and the honor of a paid clear count for your PvE ranking points: one point for every 1,000 experience and one for every 100 honor.

<!-- dungeons-totals:end -->

### What the aliens pay

Every alien of a dungeon pays when it falls, and drops loot, like the alien of the game it is modelled on: a Dungeon Goombah like a [Goombah](/wiki/04-Aliens/Goombah.md), a Dungeon Crystalys and its Twin like a [Crystalys](/wiki/04-Aliens/Crystalys.md), a Dungeon Pirate like the Pirate Boss of the [Pirate Swarm](/wiki/05-Swarms/Pirate-Swarm.md). What a kill pays and drops is the original's **times the ratio of their hull and shield together**: an alien that is as tough as its original pays what the original pays, one that is twice as tough pays twice as much and drops twice as much of each item, and so on. The section of each kind of alien under [The aliens](#the-aliens) gives the ratio and the pay of one kill in each stage.

- **Who is paid.** The pilots who hurt the alien, by the damage they dealt, as for the aliens of the Swarms: a pilot or a group that only grazed it gets nothing, a group is paid as one, and inside a group the members who are near the wreck and have fired lately share what is paid by level. A pilot who dealt no damage to the alien is paid nothing for it, however close he flew, and an alien that no pilot hurt pays nobody. A pilot who left, or who has not been inside long enough, is paid nothing for the aliens, and the others have his part. A pilot who was paid for the stage today, or who has had all the paid clears of the week, is paid for the aliens too, at the rate the original pays (see **The limits**), and that never takes anything from the pilots the rules above pay. A kill does not ask for the share in the fight: having hurt the alien is the share. If the member of a group who dealt the most has been destroyed or is no longer on the map, the members who are near the wreck and have fired lately share it without him.
- **What is paid.** Credits, Thulium, experience and honor, once for the kill. The pay is what the original pays in Alpha, in every world: a dungeon has no world multiplier. Your boosters, formation and your clan's bonuses count as they do for any kill, and the experience counts for your [PvE ranking points](/wiki/03-Mechanics/Ranks.md#how-you-earn-pve-points) like the experience of the clear.
- **The loot.** Rolled with the original's chances, except that the Echo Shard is twice as likely and drops two at a time, and then every quantity is multiplied by the ratio (a part of a unit is a chance of one more). It falls as a box at the wreck, first for the pilot who dealt the most and his clan, later for anyone on the map, and then it is gone. If the [group](/wiki/03-Mechanics/Groups.md) of the pilot who dealt the most has two or more pilots who [earned a share](/wiki/03-Mechanics/Cargo.md#personal-crates) and can have it, the loot is instead split equally into [personal crates](/wiki/03-Mechanics/Cargo.md#personal-crates), one for each of them, each first its pilot's alone, later anyone's on the map. A group mate who earned no share or who has not been inside long enough gets no crate, and neither does a pilot the day or week limit holds back when a pilot the rules above pay hurt the alien too (see **The limits**). Other groups and pilots flying alone are paid for their share and get no crate from this loot. The map holds only so many boxes at once, so pick them up as you go, and what lies on the map when the dungeon closes goes with it. Unlike the items of the clear, these are ordinary drops of an alien: they can be [sold at the Auction](/wiki/03-Mechanics/Auction.md#marketable-items) when the item is Marketable.
- **What does not pay.** The Warlord pays no kill, only the clear. The Goombahs it calls pay nothing, because the call comes back for as long as the fight lasts. They still count for [missions](/wiki/03-Mechanics/Quests.md#where-it-counts), like any Dungeon Goombah.
- **Not a kill of the game.** A kill in a dungeon does not count for achievements, kill counts, the Wipe Points, the PvE points of a kill, drones or P.E.T.s. For missions it counts in two cases only ([Where it counts](/wiki/03-Mechanics/Quests.md#where-it-counts)): for a step that asks for the dungeon's own aliens, such as Dungeon Goombahs, and for a kill step that names no sector, where a Dungeon Goombah counts as a Goombah and a Dungeon Crystalys or its Twin as a Crystalys.
- **The limits.** The day and week limits above hold back **the clear**, and the dungeon's own rate for its aliens, but not the aliens' pay. A pilot who was paid for the stage today, or has had all the paid clears of the week, is still paid for every alien he hurts what the original pays: with no ratio of hull and shield (the Twin and the aliens of the later stages are tougher than their originals, so they pay such a pilot less than they pay the others), no Echo Shard bonus, and no world multiplier, as for everybody here. His part is his share of all the damage dealt by him and by the pilots the rules above pay, a fifth of it is a fifth of the original's pay, and, as everywhere, a share under a twentieth is nothing. It is paid on top of what the other pilots are paid, whose part does not change. When only such pilots hurt the alien, they share its whole pay by their damage, and its loot is laid as for any alien here: the box of the pilot who dealt the most, or, inside his group, a personal crate for each pilot who [earned a share](/wiki/03-Mechanics/Cargo.md#personal-crates); when a pilot the rules above pay hurt it too, the loot is his and theirs is the pay alone. A dungeon that is not cleared pays its kills as above, and nothing for the clear.

## The clan bank's reward {#clan-bank-reward}

The clan bank is paid too, in credits and not in Thulium, the first time the clan clears a stage in a season. The clan has to be old enough, and enough pilots of that clear have to be paid. The bank is paid once for each stage in a season.

<!-- dungeons-clan:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Stage | Credits for the clan bank |
| :--- | ---: |
| **Stage 1** | 10,000,000 |
| **Stage 2** | 20,000,000 |
| **Stage 3** | 30,000,000 |
| **Corrupt Dungeon** | 40,000,000 |

- **Clan age**: At least 3 d
- **Paid pilots**: At least 3 in the dungeon

<!-- dungeons-clan:end -->

## Tips

- Clear a zone's wave before you try to hold the zone, and fight inside the ring if the aliens come in.
- Bring the whole party to a zone: the more pilots in the ring, the faster it is held.
- Look for the Crystalys and their Twins in the maze, and capture every loot zone: the Warlord's door opens when three quarters of them are dead and every zone is captured, and not before. The other aliens can wait, or be destroyed too.
- Use the walls: lasers do not cross them, the red rings of the Warlord's auras stop at them, and a wall stops the Warlord's rockets too.
- Keep an EMP Charge for the Rocket barrage.
- When the Warlord calls its Goombahs, destroy them first: it cannot be hurt until they are gone. In the Zone of Chaos, step out of the ring before you shoot.
- Watch the clock in the Clan dungeon window. When the time runs out the dungeon fails and the clear pays nothing.
