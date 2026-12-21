# Drone Mechanics

Drones are autonomous support units that fly alongside your ship. They provide additional equipment slots and contribute directly to your ship's combat performance. A Slave Drone also grows: it earns experience every time you destroy an alien and rises through **eight levels**, from a small armoured sphere to a crescent-winged gunship. In the Assembly a Slave Drone can be upgraded into a **Master Drone**, which starts its levels again (see Master Drone below). Drones also let you wear a **drone formation**: it works only when you have at least one drone in your fleet (see [Drone Formations](/wiki/03-Mechanics/Formations.md)). A Master Drone can in turn be upgraded into an **Abyssal Drone**, which has one more slot and loses nothing (see Abyssal Drone below).

![Emergency Repair: repair drones beam the hull](../img/wiki-img/shots/emergency-repair.jpg)

## Getting Drones

Every drone you hold, a **Slave Drone**, a Master Drone or an Abyssal Drone, opens its drone slots (one for a Slave Drone, two for a Master Drone, three for an Abyssal Drone), up to **8** drones. The Shop sells Slave Drones for Credits, and from the fourth on for Thulium too. Each one costs more than the last: the prices are in [Drones](/wiki/06-Items/Drones.md).

## Flight Layout & Movement {#formation-movement}

With no [drone formation](/wiki/03-Mechanics/Formations.md) worn, your drones fly the standard **"Wingman" layout (2-2-4)**, the **Standard** layout:

- **2 Drones** beside the ship, one on each flank.
- **2 Drones** beside and just behind it.
- **4 Drones** trailing behind.

They utilize a smooth following algorithm that adjusts their position based on your ship's speed and rotation, tightening the layout during sharp maneuvers. In this layout nobody flies ahead of you.

Drones are small, and they stay close: a level-8 drone is about 19.5 units across (a Protos is 50) and a level-1 drone is a ball of about 8, so the whole layout fits within roughly 135 units to each side of your ship and behind it. The drone you bought first has the most experience and flies on your left flank in this layout, the second on your right, and the newest trail behind.

Wear a [drone formation](/wiki/03-Mechanics/Formations.md) and the drones leave this layout: **each of the 16 formations has its own shape**, a roof over the wings, a diamond, a heart, wings, a sword, a drill and more, and the drones glide to it in under a second. The shape is made for the drones you have, up to 8, and it turns with your ship. Other pilots see it too. [How they fly](/wiki/03-Mechanics/Formations.md#how-they-fly) shows all sixteen. Wear **Standard**, the entry of the hotbar's Formations list that is no formation, and the drones fly the Wingman layout again.

You can switch the drones off in Settings › Interface: **Show My Drones** for yours and **Show Enemy Drones** for those of other pilots. Drones wear a **livery** too: you choose it in the Hangar's Drones view, and **Show other pilots' looks** decides whether you see the liveries of other pilots' drones ([Cosmetics](/wiki/06-Items/Cosmetics.md#drone-liveries)).

## Equipment & Stats

Drones function as extending equipment racks for your ship.

- A Slave Drone has **1 slot**, a Master Drone **2** and an Abyssal Drone **3** (the third takes a hull plate only), up to **8 drones**.
- You can equip **Lasers** and **Shields** into these slots, in either slot of a Master Drone and in the first two slots of an Abyssal Drone. The third slot of an Abyssal Drone takes a **Hull Plating** and nothing else. Nothing else fits anywhere: no engines, no Adaptive Cores.
- **Lasers count fully.** A laser on a drone fires when you fire, adds its damage to your volley and uses ammo like any other laser (each laser burns one unit of ammo a volley). The two lasers of a Master Drone are two lasers.
- **Shields count fully too.** A shield on a drone counts like one in a core slot, in either slot: its capacity and recharge with its cells, its absorbance in your ship's average, its shield bonus and its speed penalty. It is ranked with your ship's own shields by what counts after the slot's share (a drone's slot counts 100%; the four best count in full, the fifth and later for less, see [Shield Mechanics](/wiki/03-Mechanics/Shields.md)), and Forge buffs, the Season Store's buffs and an attacker's shield penetration work on it as on any shield. The drone's level raises its laser only, never its shield. While a drone is being upgraded, its slots are offline, the shield as well as the laser. Before 0.4.7 a shield on a drone added nothing.
- **A laser or a shield?** Each of these slots holds one or the other: a laser adds a laser to your volley, a shield adds its shield points. On a small ship with good shields the extra points add little, because its hull runs out first; on a big hull they let you take much more.
- **Formations need a drone, not a slot.** A [drone formation](/wiki/03-Mechanics/Formations.md) works as long as you own at least one drone. It takes no drone slot, and the number of drones, their levels and what they carry do not change it.

## Levels

Every Slave Drone starts at level 1 and gains experience (XP) whenever you destroy an alien. A Master Drone starts at level 1 too, with no XP, and levels the same way. Each level asks for more than the one before, and the look changes with it, so you can see how far a drone has come. The table gives, for each level, the XP it takes to climb there from the level before and how many kills of one kind of alien that is on its own (in the Alpha world: Beta needs about half as many, Gamma about a third):

<!-- drones:begin -->
<!-- Generated from server/Resources/drone-levels.json by scripts/drones-wiki.sh: don't edit by hand. -->

- **Level 1, Seed:** a small armoured sphere with one cyan lens.
- **Level 2, Halo:** the sphere in a floating ring.
- **Level 3, Disc:** a flat disc under a glass dome.
- **Level 4, Saucer:** a saucer with armour plates and intakes.
- **Level 5, Gunship:** a prow and two cannons join the saucer.
- **Level 6, Wingbuds:** cannons and short wing blades on pylons.
- **Level 7, Halfwings:** longer wing blades with gold tips.
- **Level 8, Crescent:** the finished gunship: full crescent wings with cyan light strips.

| Level | XP to reach | XP for the level | Laser damage | Seeker kills | Bulwark kills | Goombah kills |
| --: | --: | --: | --: | --: | --: | --: |
| 1 | 0 | – | – | – | – | – |
| 2 | 350 | 350 | – | 350 | 44 | 15 |
| 3 | 900 | 550 | +1% | 550 | 69 | 23 |
| 4 | 2,000 | 1,100 | +2% | 1,100 | 138 | 46 |
| 5 | 3,700 | 1,700 | +3% | 1,700 | 213 | 71 |
| 6 | 6,000 | 2,300 | +4% | 2,300 | 288 | 96 |
| 7 | 9,500 | 3,500 | +5% | 3,500 | 438 | 146 |
| 8 | 14,000 | 4,500 | +7% | 4,500 | 563 | 188 |

| Alien | XP for each drone |
| :--- | --: |
| Seeker | 1 |
| Phantasm | 2 |
| Bulwark | 8 |
| Goombah | 24 |
| Crystalys | 72 |

<!-- drones:end -->

### How drones earn XP

- **Every drone you own earns the same XP** for each alien kill you are paid for: the first 8 drones, whether or not they carry a laser. A drone you buy later starts at level 1 with no XP, so your first drones are always the highest level.
- **Tougher aliens are worth more.** The XP an alien gives is in the second table above (the Crystalys is worth 72 Seekers). Any other alien gives 1.
- **Worlds pay more.** Beta doubles the XP, Gamma triples it (the aliens there also have more health). Boosters and Premium do not change it.
- **Kills count when they pay you.** An alien you finish while another pilot holds its claim pays nothing to your drones, just as it pays nothing to you. Player kills, quests and company pilots' own kills give no drone XP.
- **Level 8 is the last level.** XP keeps counting after it.

### What a level gives

The **laser fitted in a drone's slot** deals more base damage as its drone levels up: nothing at levels 1 and 2, then +1% at level 3 up to **+7% at level 8**. The bonus multiplies that laser's own damage (after its enchant); the amps fitted into it are added on top and are not multiplied. The Hangar shows each drone's level, its XP bar and the kills the next level asks for, and its damage figures already include the bonus. When a drone levels up, the Game Log says so ("Drone 2 reached level 4.") and the drone pops with a ring of light.

### How long it takes

The curve is set so that a new drone reaches level 2 in about an hour of normal play (hunting Bulwarks and Goombahs), and level 8 in roughly 27 hours of play. Those hours are for a pilot who buys the first drone at about the level-7 quests; with weaker gear it takes longer (up to about 4 hours for level 2 and 150 hours for level 8). Hunting one kind of alien on its own is at best about half as fast again as a normal mix. Drones stay through the season wipe with their levels and experience, so those hours are spent once, over as many seasons as it takes: a pilot who plays half an hour a day gets there in a couple of seasons.

### Master Drone

A Slave Drone becomes a **Master Drone** when you upgrade it in the Assembly, once the Master Drone's technology is researched ([Research](/wiki/03-Mechanics/Research.md)). The recipe costs 1,000,000 Credits, 50,000 Thulium, 250 Ship Fragments, 10 Dark Matter Plates, 5 Orvium Reinforced Plates, 5 Velkonite Reinforced Plates and 2 Ancient Control Units and takes 60 seconds, and it does not use up a drone: **you pick which Slave Drone it is** (the picker shows the level and XP of each), and that same drone, with its number, its drone slot and everything fitted in it, turns into a Master Drone when the job finishes, with a second slot that is empty. Nothing goes into your inventory and there is nothing to collect: the Game Log tells you when it is done, also for an upgrade that finished while you were away.

**Its level and XP are reset to 0 when the upgrade finishes.** A Master Drone starts again at level 1, with no XP, and levels the way a Slave Drone does (the table above); the laser bonus of the level it had goes with it. The Assembly says so before you start, and asks you to confirm, naming the drone, when it has any XP. The default choice is the drone with the least XP.

While the upgrade runs the drone is locked: you cannot upgrade it again or delete it, and its slot is **offline**, so the laser in it does not fire until the job finishes (it is still a Slave Drone with one slot until then). It is queued behind your other jobs, like any craft.

A Master Drone is one of your 8 drones: it counts for the drone limit and for the price of the next Slave Drone, so upgrading changes neither, and it stays through the season wipe with its level and XP. In flight it is the finished gunship in gold. A Master Drone has **two equipment slots** where a Slave Drone has one: each takes a laser or a shield, and the level bonus applies to the laser in either. Otherwise it is a Slave Drone: the same eight levels and the same laser bonus. Master Drones you made before it had the second slot have it now, with what they carried where it was. Master Drones crafted before upgrades in place existed are ordinary items in your inventory and do not fly.

### Abyssal Drone

A Master Drone becomes an **Abyssal Drone**, the Void-Forged drone, when you upgrade it in the Assembly, once the Abyssal Drone's technology is researched ([Research](/wiki/03-Mechanics/Research.md)). The recipe costs 230,000,000 Credits, 2,300,000 Thulium, 15 Void Plates, 4 Abyssal Cores, 1 Flagship Log, 2 Listener Shards, 100 Dark Matter, 1,000 Ship Fragments, 280 Reinforced Hull Plates and 100 Power Cores and takes 4 hours (the Void items come from the [Deep Void](/wiki/03-Mechanics/Deep-Void.md)). Like the Master Drone's upgrade it does not use up a drone: **you pick which Master Drone it is** (the picker shows the level and XP of each), and that same drone, with its number and everything fitted in it, turns into an Abyssal Drone when the job finishes. Nothing goes into your inventory and there is nothing to collect: the Game Log tells you when it is done, also for an upgrade that finished while you were away.

**Nothing is reset:** an Abyssal Drone keeps the level and XP of its Master Drone, and what it carried stays where it was. The only change is **one more slot**: a third one, where a Master Drone has two. The first two are as before, each taking a laser or a shield, with the level bonus applying to the laser in either. The third takes a [hull plate](/wiki/06-Items/Hull-Plating.md#hull-plate-slots) and nothing else, and that is the lore of the Abyssal Drone: through quantum tunnelling, each drone adds the hull of its plate to your ship. The plate raises the ship's maximum hull wherever you fly, on top of the ship's own plates, and it works on a ship that has no plate slots of its own. The slot needs no research, and eight Abyssal Drones hold eight plates. Fitting or taking off the plate keeps the share of hull you have, so it never heals you and never hurts you. The gold gunship, the damage, the hull, the speed, the abilities and the weight are those of the Master Drone. While the job runs the drone is locked and its slots are offline, as for any upgrade, and the job is queued behind your other jobs. An Abyssal Drone counts as one of your 8 drones and as one for the price of the next Slave Drone, and it stays through the season wipe with its level, XP and what it carries.

## Combat Behavior

- **Lasers**: Drones will fire their equipped lasers at your locked target.
- **Damage**: Drones can take damage (if distinct entity logic exists, currently they share ship pool mostly but visually distinct). _Note: Currently, Drones are indestructible extensions of the ship._
- **Repair Drones**: the Repair Drone items (I to IV) are [extras](/wiki/06-Items/Extras.md#repair-drones), not drones of your fleet. While one mends your hull, little repair drones fly out of the ship, circle it and beam it, and the pilots near you see them.
