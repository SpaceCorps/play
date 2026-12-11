# Pilot Skills Guide: The 19-Stat Skill Tree Explained

2026-12-08 · progression, ui

![The Pilot Skills page of SpaceCorps 2027: six groups of skills (Attributes, Weapons, Combat, Ship control, Skylab and Trading), each line with a level on the right and a thin purple XP bar under its name](https://play.spacecorps.tech/img/blog/2026-12-08-pilot-skills.webp)

Pilot Skills in SpaceCorps 2027 are a skill tree with no points to spend: 19 stats, from Heft to Commerce, that level from 1 to 100 by what you do, and every level is a small permanent buff to something you already do. The screenshot is the Pilot Skills page of a test pilot: six groups side by side, one line for each stat with its level at the right edge and a thin XP bar under its name.

This guide explains how the tree is built, how XP is paid, what the soft cap does, how long a level takes and what a wipe keeps. The reference is the [Pilot Skills wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Pilot-Skills.md). If you like the idea of a game that levels what you use rather than what you choose, the genre has a name: see [Skill tree on Wikipedia](https://en.wikipedia.org/wiki/Skill_tree).

## What are Pilot Skills in SpaceCorps 2027?

A pilot has a set of stats that level up by use. Fight, and your Laser tech and Grit rise; collect from your Skylab, and your Extraction rises. Nothing is spent or chosen: there are no points to place and nothing to respec. The tree belongs to you and not to a ship, so every ship you fly has your levels, a ship you buy tomorrow too, and the levels are kept through every wipe. Per the wiki a new pilot is not at full strength: at level 1 a laser deals all its damage but hits 80 percent of the time, and a rocket is a dud 10 percent of the time, and the first levels of Laser tech and Rocket tech lift them past the item pages' numbers.

The system arrived in the [0.5.4 patch notes](https://play.spacecorps.tech/patchnotes-v0.5.4.html), which also describe the balance patch and the Galaxy Gates it shipped with, and [0.5.6](https://play.spacecorps.tech/patchnotes-v0.5.6.html) turned the page into the compact sheet shown here, added the same sheet as a window in flight and added Shield absorption as the 19th skill.

## What are the 19 stats?

Four attributes, which are the basics of a pilot, and fifteen skills in five groups. Each skill is governed by one attribute, and a high attribute trains its skills faster.

- **Attributes:** Heft (hull, up to plus 20 percent), Grit (damage you take, down to 0.92 times), Reflex (ability cooldown speed, up to 1.1 times) and Instinct (loot chances and collector yield).
- **Weapons:** Laser tech, Rocket tech and Antimatter (Dark Matter from pick-ups).
- **Combat:** Marksmanship, Sabotage, Evasion, Tactics and Shield absorption.
- **Ship control:** Radiation tech, Thruster theory (speed, up to plus 10 percent) and Science.
- **Skylab:** Extraction, Logistics and Fabrication.
- **Trading:** Commerce.

The numbers are at level 100; between level 1 and level 100 each buff grows in a straight line and nothing is capped before the last level. A level-100 Laser tech multiplies laser damage by 1.3 and takes the hit chance from 80 to 89 percent.

## How does a skill pay off in a fight?

Open a stat and the page shows what it changes. In the screenshot below the strip for Laser tech at level 4 says it governs how hard your lasers hit and how often a volley finds its target, and its table lists laser damage times 1.00 at level 1, times 1.01 now and times 1.30 at level 100, and the hit chance as 80.0, 80.3 and 89.0 percent. That is the honest shape of the tree: early levels are small, and the last ones are big.

![The Laser tech strip of the Pilot Skills page opened at level 4: governed by Reflex, an XP bar at 22 of 48 XP, a preview slider and a table of laser damage and hit chance at level 1, now, level 4 and level 100](https://play.spacecorps.tech/img/blog/pilot-skills-2.webp)

## How is XP paid?

The server pays XP for what you do, wherever you fly. The wiki lists the order of the rules:

1. **The anti-farm rule.** Hits from or to a company mate or a groupmate pay nothing, and neither does anything in a safe zone. Heft, low-hull Grit and Thruster theory count only while your ship is alive, outside a shelter, and you have given an order in the last minute: a ship parked in the open earns nothing.
2. **The hourly soft cap.** Most stats pay full XP only up to a cap an hour, counted over the UTC clock hour in the stat's own unit. Above it an event pays 25 percent. Examples: Laser tech counts 1,800 shots an hour, Reflex 600 commands and Rocket tech 130 rockets.
3. **Training speed.** The attribute that governs a skill speeds the skill's XP, by up to 25 percent at level 100.
4. **The attribute's share.** A skill also pays 10 percent of its XP to its attribute.

What pays is mostly obvious: each volley fired and each volley that lands for Laser tech, each 1 percent of hull lost for Grit, each command for Reflex, each cargo box for Instinct, each resource unit your Skylab makes for Extraction, each trade for Commerce. The flight screen also shows the XP you earn in short lines every few seconds, and a banner tells you when a stat levels up.

## How long does a level take?

The curve is the same for every stat. A level costs more than the one before it, so the first levels come quickly and the last take long. From the wiki table: level 2 costs 40 XP, level 10 is reached after 468 XP in all, level 50 after 12,851 and level 100 after 313,258, with the last single level costing 19,157. A buff's share is the same for every pilot: at level 50 you have 49.49 percent of every buff. Only the speed of reaching it depends on what you do.

## Where do I feel the levels?

- **Lasers and rockets:** damage and hit chance, with Laser tech and Rocket tech.
- **Taking hits:** Grit takes a share off every hit, Evasion adds to the 3 percent dodge every ship has, Shield absorption adds points of absorbance, Heft adds hull. The [Combat article](https://play.spacecorps.tech/wiki/03-Mechanics/Combat.md) has the details.
- **Abilities:** Reflex shortens cooldowns and Tactics makes abilities last longer; see [Abilities](https://play.spacecorps.tech/wiki/03-Mechanics/Abilities.md).
- **Speed:** Thruster theory, on top of engines; see [Speed](https://play.spacecorps.tech/wiki/03-Mechanics/Speed.md).
- **At home:** Extraction, Logistics, Fabrication, Science and Commerce change what your [Skylab](https://play.spacecorps.tech/blog/2026-12-05-skylab/) makes and holds, how fast crafts and [Research](https://play.spacecorps.tech/blog/2026-12-05-research-centre/) go, and what the Shop and the [Auction](https://play.spacecorps.tech/blog/2026-12-06-auction/) charge. At level 100 Commerce lowers Shop prices to 0.85 times and an Auction deposit to half.

## Why are the screenshot levels so even?

The capture uses a local test server with XP written into a scratch database, so the levels (Grit 7, Shield absorption 5, Laser tech 4) show how the page looks, not how fast a real pilot climbs. The second strip below shows Shield absorption at level 5 with 24 of 51 XP: it is governed by Grit, and its table moves absorbance from plus 0 points at level 1 to plus 5 at level 100.

![The Shield absorption strip of the Pilot Skills page opened at level 5: governed by Grit, an XP bar at 24 of 51 XP, and a preview table that moves absorbance from plus 0 points at level 1 to plus 5 points at level 100](https://play.spacecorps.tech/img/blog/pilot-skills-3.webp)

## Watch it

For the game in motion, here is the SpaceCorps 2027 gameplay video. It shows general play, not this page alone; the [launch post](https://spacecorps.tech/blog/spacecorps-2027.html) tells the story behind it.

[SpaceCorps 2027 gameplay video, captured in version 0.4.22](https://spacecorps.tech/blog/media/spacecorps-2027.mp4)

## Questions pilots ask

### Can I reset or respec my skills?

There is nothing to respec, because nothing is chosen. Every level is permanent, and the levels are kept through every wipe, including a pilot's XP from the regional servers, which is added when you come home. Deleting the account deletes the levels.

### Can I level a skill by standing still?

No. The wiki says a ship parked in the open earns nothing from Heft, Grit's low-hull seconds or Thruster theory, and hits to or from company mates and groupmates pay nothing.

### Which skill should I train first?

You do not choose, but you steer: fight to train Laser tech and Grit, mine and collect for Instinct, and use your Skylab for Extraction. Each stat's strip on the Pilot Skills page lists what makes it grow.

## See it yourself

SpaceCorps 2027 is a cross-platform space MMORPG in Early Access: Windows, macOS and Linux today, with Android and iOS in testing. Download the game from the [play site](https://play.spacecorps.tech/), open Pilot Skills in the sidebar and tell us on [Discord](https://discord.gg/VjW67tkrTb) which stat climbs fastest for you. The [blog index](https://play.spacecorps.tech/blog/) lists more features, and the [Space3d engine](https://space3d.dev/) draws every screen you see here.

## More from the blog

- [Daily Rewards in SpaceCorps 2027: 29 Gifts, No Streak](https://play.spacecorps.tech/blog/2026-12-06-daily-rewards/)
- [Wipe Timeline: The 30-Day Season Cycle Explained](https://play.spacecorps.tech/blog/2026-12-11-wipe-timeline/)
- [P.E.T. Guide: Cradle, Station, Retriever and Mole](https://play.spacecorps.tech/blog/2026-12-09-pets/)
- [The Recipe Book in SpaceCorps 2027: What Every Item Takes](https://play.spacecorps.tech/blog/2026-12-06-recipe-book/)
- [Containers in SpaceCorps 2027: Published Odds, Never Sold](https://play.spacecorps.tech/blog/2026-12-06-containers/)

Play: https://play.spacecorps.tech/ · Discord: https://discord.gg/VjW67tkrTb
