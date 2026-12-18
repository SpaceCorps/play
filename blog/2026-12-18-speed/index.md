# SpaceCorps ship speed: how engines add up

2026-12-18 · ships, flight

![A white ship seen from above in flight over a red nebula, with a green shield ring, glowing engine trails and an orange explosion among alien ships ahead of it](https://play.spacecorps.tech/img/blog/2026-12-18-speed.webp)

SpaceCorps ship speed is one number on the Hangar page, but it is built from a short formula that is worth knowing before you buy an engine. The screenshot is a live frame in flight: a ship seen from above over a red nebula, its shield ring glowing green and its engines trailing blue light as it fights alien ships ahead.

The rules below come from the [Speed Calculation wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Speed.md), which the server follows. SpaceCorps 2027 is in Early Access, so numbers can change; the newest notes are on the [patch notes page of version 0.5.6](https://play.spacecorps.tech/patchnotes-v0.5.6.html).

## What decides how fast my ship is?

Speed decides how fast you move on the spacemap, so it matters when you chase a target, run from a fight or cross a sector. The server calculates it with one formula, as the wiki gives it:

- Final speed = (ship base speed + total engine speed) x (1 + total speed bonus percent)

Three things feed it: the ship itself, the engines and thrusters you fit, and a bonus percentage that shields and other items push up or down. Everything else on this page is a detail of one of those three. The [Hangar inventory post](https://play.spacecorps.tech/blog/2026-12-18-inventory/) shows where you fit the items.

## Does the ship matter, or only the engines?

Both. The ship has a base speed, and a [ship design](https://play.spacecorps.tech/wiki/03-Mechanics/Ship-Designs.md) changes it: the wiki says THUNDER adds 40 base speed and DUMA takes 20 away. Two other designs, NOTSUM and RECON, multiply the final speed by one more factor, +2% and +5%. The [ship designs post](https://play.spacecorps.tech/blog/2026-12-11-ship-designs/) explains the designs in full.

The hull you choose is a bigger decision than any one engine. The [Ironclad](https://play.spacecorps.tech/blog/2026-12-05-ironclad/) is a heavy wall of generator slots, while the [Storm](https://play.spacecorps.tech/blog/2026-12-05-storm/) is described in its post as the fastest crafted hull.

## How do engines and thrusters add speed?

Every engine you equip makes speed, and so does every Adaptive Core that holds thrusters. A thruster nested in an engine changes the engine's speed in two ways, which the wiki writes as:

- Engine speed = (engine base speed + thruster flat bonus) x thruster multiplier

The flat bonus is the sum of the flat speed the thrusters add; the wiki's example is Impulse Thruster III with +12.75. The multiplier is the product of the thruster multipliers, for example 1.0765 for a Momentum Thruster III and 1.0255 for an Impulse Thruster III. It multiplies everything the engine makes.

The worked example in the wiki: an Engine III with base speed 15 and three Momentum Thruster IVs makes 63.3, and the same engine with three Impulse Thruster IVs makes 62.3. So the two thruster families come out close, one through a bigger multiplier and the other through a bigger flat bonus. The items themselves are listed in the [Propulsion wiki article](https://play.spacecorps.tech/wiki/06-Items/Propulsion.md).

![A second frame of the same flight, with blue laser beams leaving the ship toward the aliens above it](https://play.spacecorps.tech/img/blog/2026-12-18-speed-2.webp)

## Why does a ninth engine not double my speed?

Because of diminishing returns. All engines are sorted by what they contribute, strongest first, and counted in that order. The wiki's table gives each rank a share:

- The 1st to 4th engine count 100%.
- The 5th counts 85%, the 6th 70% and the 7th 55%.
- The 8th and every later one count 25%.

Adaptive Cores and shield cores are ranked the same way, each kind in a group of its own. On top of the rank, the engine's slot counts: a core slot gives 100%, a support slot 75% and an auxiliary slot 50%. The idea that each extra unit adds less than the one before is an old one, called [diminishing returns](https://en.wikipedia.org/wiki/Diminishing_returns), and the game uses it on purpose so that nobody stacks endless engines for endless speed.

## How do shields slow me down?

The speed bonus percentage is the sum of the bonuses from your engines and hybrids, minus the penalties of your shields. An Engine III adds +4% in the wiki's example, and a Heavy Shield Core takes 5% away. These percentages are scaled by the slot too, and a shield on one of your drones slows you as one in a core slot does. However many shields you carry, speed never falls below zero.

This is the price of staying alive. The [Shields wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Shields.md) explains what the shields give you, and the speed penalty is what you pay for it.

## What else changes the final number?

Four more things sit on top of the formula, according to the wiki:

- **Pilot skill.** Your Thruster theory skill raises speed by a share, a little more with every level. The [pilot skills post](https://play.spacecorps.tech/blog/2026-12-08-pilot-skills/) covers how skills are trained.
- **Drone formations.** A worn [drone formation](https://play.spacecorps.tech/wiki/03-Mechanics/Formations.md) changes the final speed as a factor of its own: Gyre +10%, Cordon -3%, Auger -9%, Culler -10%, Redoubt -11% and Rampart -17%.
- **The Afterburner.** It multiplies the result. The Engine I version gives +20% speed for 15 seconds with a 120 second cooldown, and engines make it last longer: 22.5 seconds with two and 30 with three. The [Abilities article](https://play.spacecorps.tech/wiki/03-Mechanics/Abilities.md) has the full table.
- **The Forge.** A Forge buff on a thruster grows the part of its multiplier above 1, so +15% on 1.0935 makes 1.1075.

## How do I check my speed before I fly?

Open the [Hangar](https://play.spacecorps.tech/wiki/03-Mechanics/Hangar.md) and read the Speed card in the combat stats. It shows the real result of your fit, and moving an engine from a support slot to a core slot changes it at once. You can change the fit in flight too, but only from inside a safe zone and out of combat.

![The ship at the moment a shot lands, a white burst at its nose and a red alien ship with a shield ring ahead](https://play.spacecorps.tech/img/blog/2026-12-18-speed-3.webp)

Speed is also a physics-flavoured idea: in real spaceflight the change in velocity a craft can achieve is called [delta-v](https://en.wikipedia.org/wiki/Delta-v). SpaceCorps keeps it simpler, as a number you can raise by fitting things, and the [Space3d engine](https://space3d.dev/) draws the result.

## Watch it

[SpaceCorps 2027 gameplay video, captured in version 0.4.22](https://spacecorps.tech/blog/media/spacecorps-2027.mp4)

The [SpaceCorps 2027 story page](https://spacecorps.tech/blog/spacecorps-2027.html) on the main site tells more about the game.

## Questions pilots ask

### Is more engines always better?

No. The 1st to 4th engine count in full, but the 8th and later count only 25%, and every engine also pays for a slot that a shield or a laser could use. Fit your strongest engines in core slots first.

### Do heavy shields make me slower?

Yes. The wiki gives a Heavy Shield Core as -5% speed, scaled by its slot. Speed never goes below zero, but a ship loaded with shields moves visibly less than one with engines.

### Can a thruster fit on any engine?

A thruster nests in an engine, and in an Adaptive Core or hybrid generator too. The wiki's compatibility table in the [Inventory article](https://play.spacecorps.tech/wiki/03-Mechanics/Inventory.md) lists engines and hybrid generators as the items that take them.

## See it yourself

SpaceCorps 2027 is a cross-platform space MMORPG in Early Access: Windows, macOS and Linux today, with Android and iOS in testing. Download the game from the [play site](https://play.spacecorps.tech/), open the Hangar, compare the Speed card with two different fits, then tell us on [Discord](https://discord.gg/VjW67tkrTb) what you found. The [blog index](https://play.spacecorps.tech/blog/) lists more features.

## More from the blog

- [SpaceCorps ship builds: plan a loadout](https://play.spacecorps.tech/blog/2026-12-16-builds/)
- [Ship Designs in SpaceCorps 2027: 13 Conversions](https://play.spacecorps.tech/blog/2026-12-11-ship-designs/)
- [Drones in SpaceCorps 2027: Levels, Slots, Master Drone](https://play.spacecorps.tech/blog/2026-12-08-drones/)
- [Protos Starter Ship Guide: Stats, Slots, Upgrades](https://play.spacecorps.tech/blog/2026-12-07-protos/)
- [Ostirion Interceptor Guide: Stats, Price, Pirate Fights](https://play.spacecorps.tech/blog/2026-12-07-ostirion/)

Play: https://play.spacecorps.tech/ · Discord: https://discord.gg/VjW67tkrTb
