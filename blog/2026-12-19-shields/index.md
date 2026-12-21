# SpaceCorps shields: absorbance, recharge, limits

2026-12-19 · ships, combat

![A white Ironclad ship seen from above in flight over a red nebula, a white shield flash at its centre, orange hit rings and an orange explosion on a red alien ship ahead](https://play.spacecorps.tech/img/blog/2026-12-19-shields.webp)

SpaceCorps shields are the layer between an enemy volley and your hull, and most of what they do comes down to one number: absorbance. The screenshot is a live frame of the biggest hull in flight, the Ironclad, over a red nebula, with a white flash at its centre where shots land and an alien ship burning ahead.

Everything below comes from the [Shield Mechanics wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Shields.md) and the [patch notes of version 0.5.6](https://play.spacecorps.tech/patchnotes-v0.5.6.html). SpaceCorps 2027 is in Early Access, so numbers can still change.

## What does a shield actually do?

A shield soaks up a share of every hit, and the rest goes straight to your hitpoints. That share is your absorbance. A shield alone has 45 to 55%: a Light Shield Core 45%, a Basic 50% and a Heavy 55%. With no shield equipped your absorbance is 0% and the hull takes every hit.

Shields also have a capacity, the shield points you can lose, and a recharge rate, the points you get back per second. The wiki gives the final capacity and recharge as the base total multiplied by one plus your shield bonus percent.

The [combat post](https://play.spacecorps.tech/blog/2026-12-12-combat/) shows how a volley is rolled before the shield sees it, and the [Combat wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Combat.md) has the damage side.

## How do several shields stack?

Shields are ranked best first, and each rank counts for less. The wiki's table of marginal efficiency:

- The 1st to 4th shield count 100%.
- The 5th counts 85%, the 6th 70% and the 7th 55%.
- The 8th and later count 50% (it was 25% up to version 0.4.7).

On top of the rank, the slot counts: core 100%, support 75%, auxiliary 50%. A shield on one of your [drones](https://play.spacecorps.tech/wiki/03-Mechanics/Drones.md) is ranked with the ship's own, in a slot that counts as core. This is the same idea as in the [speed post](https://play.spacecorps.tech/blog/2026-12-18-speed/): each extra piece adds less than the one before, a rule known in economics as [diminishing returns](https://en.wikipedia.org/wiki/Diminishing_returns).

The wiki promises that fitting more never lowers your shield: a new piece takes the place it earns. Absorbance is the exception, because it is the average of your shields, so a new shield weaker than your average pulls it down. A shield cell never does.

![The Ironclad with a blue shield ring around it while an alien ship ahead fires a red laser](https://play.spacecorps.tech/img/blog/2026-12-19-shields-2.webp)

## How do shield cells change absorbance?

Cells fit into a shield and add absorbance points on top of it:

- Capacity Shield Cell I to IV: +3%, +4%, +5% and +6%.
- Absorption Shield Cell I to IV: +6%, +8%, +10% and +12%.

The wiki's example: a Basic Shield Core (50%) with two Absorption Shield Cell Is makes 62%. Add a Light Shield Core (45%) and the average is 53.5%. The best you can get out of the box is 91%, a Heavy Shield Core with three Absorption Shield Cell IVs in every slot. Mixing in weaker shields lowers that average.

Adaptive Cores have no absorbance of their own and are left out of the average. Cells inside one add capacity and recharge only, and with no real shield equipped those points go unused, so fit a shield next to it. Items live in the [Inventory](https://play.spacecorps.tech/wiki/03-Mechanics/Inventory.md), explained in the [Hangar inventory post](https://play.spacecorps.tech/blog/2026-12-18-inventory/).

## What is shield penetration?

Some attacks take points off your absorbance for that one hit. The share your shields take is your absorbance minus the penetration, never below 0 and never above 100%. The hull takes the rest.

Where it comes from, according to the wiki:

- Direct rockets: Lancet I 10%, Lancet II 25%, Lancet III 35%, N.I.K.E. 35%. See [Rockets](https://play.spacecorps.tech/wiki/06-Items/Rockets.md).
- Laser ammo: Ultra Core 5% and Experimental Fusion Core 10%. See [Lasers and Ammo](https://play.spacecorps.tech/wiki/06-Items/Lasers.md).
- Penetration Amps on the shooter's lasers, and some drone formations.

Aliens have no penetration. The wiki's example: 91% absorbance against a Lancet III (35%) means the shields take 56% of the hit and the hull 44%. Against the best laser (85%), even the best shield out of the box takes only 6% of the hit. A shield that is too low to cover its share passes the difference to hitpoints, and at 0 shield points all damage hits the hull.

In fiction the idea is the [deflector shield](https://en.wikipedia.org/wiki/Deflector_shield); in SpaceCorps it is a number you can read in the Hangar.

## How do shields recharge?

Passively. If your shields are below maximum, they restore your recharge rate in points every second. The catch is the combat interrupt: regeneration stops when you take damage and starts again only after 15 seconds without damage.

The Adamant and Redoubt [drone formations](https://play.spacecorps.tech/wiki/03-Mechanics/Formations.md) are the exception in the wiki: they give shield back every second, in a fight too. A Shield Regen Booster raises recharge, and Shield Wall Booster I and II and the permanent Shield Capacity Boost raise capacity. All the numbers are in [Boosters](https://play.spacecorps.tech/wiki/06-Items/Boosters.md).

## Can absorbance go past 100%?

Yes, the stat is not capped at 100%. It is what the shields would take of a hit before penetration is taken off, so a ship at 112% still takes a whole hit from an attacker with up to 12% penetration. The wiki lists these sources:

- **Season Store.** The Shield Absorbance Boost gives +0.1 points per level, at most +10 points over 100 levels at 25 Wipe Points each. It is a permanent buff: see the [Season Store post](https://play.spacecorps.tech/blog/2026-12-17-season-store/) and the [Wipe Points post](https://play.spacecorps.tech/blog/2026-12-16-wipe-points/).
- **The Forge.** Shields and cells can roll an Absorbance buff that multiplies the stat. The [Forge post](https://play.spacecorps.tech/blog/2026-12-05-forge/) covers how rolls work, and the [Forge wiki article](https://play.spacecorps.tech/wiki/06-Items/Forge.md) has the numbers.
- **Field Theory.** The Pilot research adds +4, +7 and +10 points at levels I, II and III, in all, to every ship with a shield. See [Research](https://play.spacecorps.tech/wiki/03-Mechanics/Research.md).
- **Shield absorption.** The 19th [pilot skill](https://play.spacecorps.tech/wiki/03-Mechanics/Pilot-Skills.md), new in 0.5.6, adds 0, 2.5 and 5 points at level 1, 50 and 100, with no ceiling. It trains by taking hits on your shield.
- **Designs and formations.** A [design](https://play.spacecorps.tech/wiki/03-Mechanics/Ship-Designs.md) with +10% shield absorption and the Rampart formation (+17%) multiply the shields' absorbance before the flat points are added.

The wiki's own total for a plain ship after one wipe is 119.05% at most, and 149.1% with a design and the Rampart formation. A ship with no shield equipped stays at 0% whatever the buffs.

![The Ironclad banking through a field of debris with blue engine trails and a red laser beam crossing below it](https://play.spacecorps.tech/img/blog/2026-12-19-shields-3.webp)

## How do I check my shield?

Open the Hangar and hover the Shields tile of the combat stats. It lists your shields by place and says what one more would count for. A shield that counts for less than all of its strength wears a small percentage on its slot, for example 64% for a fifth shield in a support slot. The Ship window in flight shows the same lists when you hover its shield bar.

The hull matters too. The [Ironclad post](https://play.spacecorps.tech/blog/2026-12-05-ironclad/) describes the heavy hull in the screenshot, and the [Space3d engine](https://space3d.dev/) draws the flashes and rings you see in flight. Shields come at a price in speed, as the [Speed wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Speed.md) explains.

## Watch it

[SpaceCorps 2027 Trailer | Free Space MMO (Early Alpha)](https://www.youtube.com/watch?v=Mbr-jYsxyNI)

The [SpaceCorps 2027 story page](https://spacecorps.tech/blog/spacecorps-2027.html) on the main site tells more about the game.

## Questions pilots ask

### Is a higher absorbance always better?

Mostly, but it is a share of each hit, not a pool. The pool is your capacity, and an attacker with high penetration can leave your shields almost no share of a hit. Both numbers matter, and so does the recharge.

### Does a weak shield hurt a strong one?

It can. Absorbance is the simple average of your shields, so adding a shield weaker than your average lowers it. Capacity and recharge never go down when you add a shield, according to the wiki.

### Do I need a shield at all?

With none equipped your absorbance is 0% and the hull takes every hit. Fit at least one real shield.

## See it yourself

SpaceCorps 2027 is a cross-platform space MMORPG in Early Access: Windows, macOS and Linux today, with Android and iOS in testing. Download the game from the [play site](https://play.spacecorps.tech/), compare the Shields tile with two different fits, then tell us on [Discord](https://discord.gg/VjW67tkrTb) what you found. The [blog index](https://play.spacecorps.tech/blog/) lists more features.

## More from the blog

- [SpaceCorps ship abilities: Surge, Afterburner, Repair](https://play.spacecorps.tech/blog/2026-12-21-abilities/)
- [Drones in SpaceCorps 2027: Levels, Slots, Master Drone](https://play.spacecorps.tech/blog/2026-12-08-drones/)
- [SpaceCorps extra slots: cloaks, repair and CPUs](https://play.spacecorps.tech/blog/2026-12-21-extras/)
- [SpaceCorps hull plating: armour that adds hull](https://play.spacecorps.tech/blog/2026-12-20-hull-plating/)
- [SpaceCorps drone formations: 16 shapes, 16 trade-offs](https://play.spacecorps.tech/blog/2026-12-20-formations/)

Play: https://play.spacecorps.tech/ · Discord: https://discord.gg/VjW67tkrTb
