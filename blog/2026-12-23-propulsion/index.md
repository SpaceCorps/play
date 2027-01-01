# SpaceCorps engines and thrusters: how speed works

2026-12-23 · ships, items

![A white Paragon seen from behind, its SpaceCorps engines and thrusters leaving two long blue trails as it flies toward an orange blast over red nebula clouds](https://play.spacecorps.tech/img/blog/2026-12-23-propulsion.webp)

SpaceCorps engines and thrusters decide how fast your ship crosses a sector: engines make the speed, and thrusters sit inside them to add more. The screenshot shows a white Paragon in flight, two long blue trails behind it, heading into an orange blast above red clouds. This guide covers what to buy, what to craft and where each thruster belongs.

The numbers come from the [Propulsion wiki article](https://play.spacecorps.tech/wiki/06-Items/Propulsion.md) as it stands today, with the [patch notes of version 0.5.17](https://play.spacecorps.tech/patchnotes-v0.5.17.html), which added the top tier of propulsion gear. SpaceCorps 2027 is in Early Access, so they can change again.

## How do SpaceCorps engines and thrusters work together?

An engine has a base speed and one to three thruster sockets. An Engine I holds one thruster, an Engine II two, and Engines III and IV three. Adaptive Cores take thrusters too, one for each socket their tier gives them, but have no base speed of their own.

The sum inside one engine is simple. Add the engine's base speed to the flat boost of every thruster in it, then multiply that by each thruster's multiplier. A thruster you only carry does nothing.

- **Engine I:** +3.75 speed, sold for 20,000 Credits.
- **Engine II:** +7.5 speed, crafted.
- **Engine III:** +11.25 speed, crafted.
- **Engine IV:** +15 speed, the Void-Forged top tier.

Each engine also adds a percentage bonus to the whole ship, from 1.6% on the first to 4% on the last.

## Impulse or Momentum: which thruster family?

Impulse Thrusters add more flat speed. Momentum Thrusters add less of it but multiply harder. Each family has five tiers, and every tier is better than the one below in both numbers. You choose the family when you buy tier I, and a thruster never changes family afterwards.

The rule of thumb is short. Put Momentum in a full Engine III or IV, with all three sockets taken, because there is a lot of speed there to multiply. Put Impulse in an Adaptive Core, which has little to multiply. With tier IV thrusters, three Momentum in an Engine III make 54.3 against 53.8 for three Impulse. An Adaptive Core II goes the other way: 27.1 with Impulse against 24.8 with Momentum.

In the smaller engines the two families stay close at tiers I and II, and Impulse leads from tier III on.

![The Paragon banking with two blue engine trails behind it, an alien ship ahead and red nebula below](https://play.spacecorps.tech/img/blog/2026-12-23-propulsion-2.webp)

## How do I get better engines and thrusters?

Tier I of each thruster family is sold for 20,000 Credits, like the Engine I. Everything above that is researched in your [Skylab](https://play.spacecorps.tech/wiki/03-Mechanics/Skylab.md) and made in Assembly from the piece one tier down.

- An Engine II needs an Engine I, 2,000 Thulium, Ship Fragments, a Power Core and Velkonite Reinforced Plates.
- An Engine III and a tier IV thruster ask for an Ancient Control Unit and Dark Matter Plates, see [Dark Matter](https://play.spacecorps.tech/wiki/03-Mechanics/Dark-Matter.md).
- The Engine IV costs 18,000,000 Credits and 180,000 Thulium, and a tier V thruster 9,000,000 Credits and 90,000 Thulium, both with Deep Void materials.

Research for the second tier takes half an hour. The [Research wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Research.md) explains the queue, and the [Research Centre post](https://play.spacecorps.tech/blog/2026-12-05-research-centre/) shows it in the game. A crafted part keeps the enchant tier and buffs of the part it uses up, but you must take that part off your ship first. An engine that still holds thrusters is not used up.

## Why does a fifth engine add less speed?

The server ranks your engines by what they contribute and applies diminishing returns, an idea you also meet in [economics](https://en.wikipedia.org/wiki/Diminishing_returns). The first four count in full. The fifth counts 85%, the sixth 70%, the seventh 55% and every one after that 25%.

Where you fit the engine matters as well. A core slot gives the full value, a support slot 75% and an auxiliary slot 50%. Adaptive Cores are ranked in a group of their own, so a mixed ship gets a first four of each.

The finished engine speed is added to the hull's base speed, and the percentage bonuses are applied on top. Heavy shields subtract: a Heavy Shield Core takes 5%. The [Speed wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Speed.md) has the full formula, and the [speed post](https://play.spacecorps.tech/blog/2026-12-18-speed/) walks through the wider picture.

![The Paragon seen at an angle with short blue thruster flames while pink and red laser beams cross the sector](https://play.spacecorps.tech/img/blog/2026-12-23-propulsion-3.webp)

## Can I outrun aliens with cheap parts?

Yes, in the right hull. The fastest of the five aliens the wiki lists for this comparison, the Crystalys, flies at 230. An Ostirion with one Engine II and two Impulse Thruster I flies at 282.4, and that thruster is the one you can buy. Climbing to tier V raises the same ship to 304.8, a real gain but not what decides the escape.

See the [Ostirion article](https://play.spacecorps.tech/wiki/02-Ships/Ostirion.md) for the hull, or the [Paragon article](https://play.spacecorps.tech/wiki/02-Ships/Paragon.md) for the ship in the picture, which has a base speed of 270.

## What does an engine in an ability slot do?

It stops adding speed and gives you the Afterburner instead, on the `W` key by default. An Engine I gives a 20% burst and an Engine IV 50%. It lasts 15 seconds with one engine and longer with more, up to 37.5 seconds with four. The [abilities post](https://play.spacecorps.tech/blog/2026-12-21-abilities/) and the [Abilities article](https://play.spacecorps.tech/wiki/03-Mechanics/Abilities.md) cover cooldowns. An [afterburner](https://en.wikipedia.org/wiki/Afterburner) on a jet is a different machine, but the trade is familiar: a short sprint, then a wait.

The [Forge](https://play.spacecorps.tech/wiki/06-Items/Forge.md) can buff a thruster. On a multiplier, the buff grows only the part above 1, and no buff is rolled on a multiplier of 1.04 or less.

## Questions pilots ask

### Should I buy tier I Impulse or Momentum?

In an Engine I or II, Impulse is the safe pick. Choose Momentum if you plan to fill an Engine III or IV with all three.

### Do engines weaken my shields?

No. The item data lists a shield figure for engines, but the wiki says the game has never applied it.

### Did 0.5.17 slow ships down?

The patch notes say the best build of every ship lost 9.4 to 14.1% of its speed until its pilot makes Void-Forged engine parts, which bring it back to the earlier figure.

## Watch it

[SpaceCorps 2027 Trailer | Free Space MMO (Early Alpha)](https://www.youtube.com/watch?v=Mbr-jYsxyNI)

For the real thing, Wikimedia Commons hosts footage of [NASA testing a Space Launch System rocket booster](https://commons.wikimedia.org/wiki/File:NASA_Tests_Space_Launch_System_Rocket_Booster_for_Artemis_Missions.webm). Gentler drives, such as the [ion thruster](https://en.wikipedia.org/wiki/Ion_thruster), push softly for a long time. NASA's [Dawn mission](https://science.nasa.gov/mission/dawn/) used them.

## See it yourself

SpaceCorps 2027 is a cross-platform space MMORPG in Early Access: Windows, macOS and Linux today, with Android and iOS in testing. Download it from the [play site](https://play.spacecorps.tech/), buy your first thruster and compare the speed on the Hangar card before and after. Then tell us your build on [Discord](https://discord.gg/VjW67tkrTb). The [Space3d engine](https://space3d.dev/) draws the trails, and the [blog index](https://play.spacecorps.tech/blog/) has more guides.

## More from the blog

- [SpaceCorps extra slots: cloaks, repair and CPUs](https://play.spacecorps.tech/blog/2026-12-21-extras/)
- [SpaceCorps hull plating: armour that adds hull](https://play.spacecorps.tech/blog/2026-12-20-hull-plating/)
- [SpaceCorps Hangar in flight: swap ships and gear](https://play.spacecorps.tech/blog/2027-01-01-hangar-in-flight/)
- [SpaceCorps ship skins, auras and exhaust looks](https://play.spacecorps.tech/blog/2026-12-25-cosmetics/)
- [SpaceCorps boosters: prices, effects, stacking](https://play.spacecorps.tech/blog/2026-12-23-boosters/)

Play: https://play.spacecorps.tech/ · Discord: https://discord.gg/VjW67tkrTb
