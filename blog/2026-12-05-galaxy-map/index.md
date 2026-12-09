# Galaxy Map: How to Travel Between SpaceCorps Sectors

2026-12-05 · ui, world

![The Galaxy Map window of SpaceCorps 2027: boxes for the sectors M-1 to M-4, T-1 to T-4, G-1 to G-4 and DS-1 to DS-4 joined by blue company routes, gold PvP gates and red PvP routes, with M-4 marked as the pilot's position](https://play.spacecorps.tech/img/blog/2026-12-05-galaxy-map.webp)

The galaxy map in SpaceCorps 2027 is a chart of the whole universe in one window: 16 sectors, the gates that join them and the colours that tell you where you can be attacked. The screenshot is the Galaxy Map open in flight, with the pin on sector M-4, the border of the Mars company, and the black hole's sector DS-4 in the middle.

This post explains how to read the map, how jump gates work, what the company ring is, where the Danger Sectors fit in, and the one item that lets you skip the gates. The reference is the [Spacemap Travel wiki article](https://play.spacecorps.tech/wiki/01-General/Spacemap%20Travel.md); the numbers below are from it.

## How do I read the galaxy map?

Each box is a sector, named by its company letter and number: **M** for Mars, **T** for Terra, **G** for Galactic, and **DS** for the Danger Sectors. The legend at the foot of the window gives the three line colours:

- **Blue, company route:** the routes between a company's own sectors.
- **Gold, PvP gate:** the gates that lead into PvP sectors.
- **Red, PvP sector:** the Danger Sectors, where the companies meet and pilots may fight each other in every world.

The map colours the sectors by your world's rule, and in the game the same chart is called the Star System window. A small pin marks where you are, here M-4. At the bottom right the window gives the instruction: fly to a portal and press **J** to jump. The size label in each box reads 16k or 32k; the Danger Sectors show 32k, which matches the 32,000 by 18,000 units the wiki gives for them. We read the 16k of the others as the same kind of number, but the wiki does not say it.

## How are the sectors arranged?

Three company sectors (Mars, Terra, Galactic) and a central PvP zone make up the universe. Each company has four sectors, numbered 1 to 4:

- **x-1, the home base.** The starting map of each company (M-1, T-1, G-1), and the safest zone. It has the only station, where Mission Control opens, with a safe zone of 1,600 units around it.
- **x-2 and x-3.** Expansion zones with progressively tougher aliens.
- **x-4, the border.** The gateway to the PvP sector, and to another company's x-3.

In the picture the Mars chain runs M-1, M-2, M-3 along the top, with M-4 below them as the border. The chain is not a straight line: the connections flow as 1 to 2 to 3, with 2 to 4 and 3 to 4 as well, which forms a loop, and x-1 is a tail that is connected only to x-2. That is why your starting map has just one portal.

![The top of the SpaceCorps 2027 galaxy map: the Mars sectors M-1, M-2 and M-3 joined by blue company routes, with M-4 below them joined by gold gates and marked with a pilot pin](https://play.spacecorps.tech/img/blog/galaxy-map-2.webp)

## How do I jump between sectors?

You use a jump gate, also called a portal.

1. Find a portal, usually at the corner or edge of a map.
2. Fly your ship within 500 units of it.
3. Press **J** to start the jump.
4. Stay within 500 units for the 3 seconds the jump takes. A bar over the hotbar ("Jumping...") fills, and the portal glows brighter as it charges.
5. You arrive at the matching portal in the target map.

If you fly out of range the jump is called off ("Portal too far to jump."). Closing the game or returning to base in the middle of a jump cancels it. You cannot collect a cargo crate while you jump, and starting a jump gives up a pickup you had begun. See the [Cargo wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Cargo.md) for crates.

## What is the company ring?

Since [version 0.4.10](https://play.spacecorps.tech/patchnotes-v0.4.10.html), each company's border sector has a second gate to the x-3 of the next company, and every x-3 has the gate back. The three links make a ring around the Danger Sectors:

- M-4 connects to Terra's T-3
- T-4 connects to Galactic's G-3
- G-4 connects to Mars' M-3

You can see them in the screenshot as the long gold lines that run from M-4 to T-3, from T-4 to G-3 and from M-3 to G-4. The ring is open to every pilot, whatever company they fly for, and it is a second way to travel between the companies' maps that does not cross the PvP zone. A Mars pilot reaches T-3 in three jumps from the base: M-1, M-2, M-4, then T-3. Where you may be attacked on the other side depends on your world: in Alpha T-3 is not a PvP sector but T-4 is, in Beta both are, and in Gamma every sector is. The rules of the three worlds are in the [Wipe Timeline wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Wipe-Timeline.md).

## What are the Danger Sectors on the map?

DS-1 to DS-4 are the four sectors in the middle, shown in red. Each company's border sector connects to its own Danger Sector: M-4 to DS-1, T-4 to DS-2 and G-4 to DS-3. DS-1, DS-2 and DS-3 connect to each other and each connects to the centre, DS-4, which is the most dangerous and most rewarding PvP zone in the universe.

In DS-4 you can see a ringed dot on the map. It marks the black hole that hangs in the exact middle of the sector, covered in our [black hole article](https://play.spacecorps.tech/blog/2026-12-04-black-hole/). The Danger Sectors have no station: the only safe zones are the 660-unit rings around the jump gates. In them you cannot jump out while you are being attacked: if a pilot or alien has hit your ship in the last 10 seconds the jump will not start. See the [Danger Sectors wiki article](https://play.spacecorps.tech/wiki/01-General/Danger-Sectors.md) for the pulsars, giant excavators and the Dormant Swamp that appear from season day 11.

![The Danger Sectors on the SpaceCorps 2027 galaxy map: DS-1, DS-2, DS-3 and DS-4 joined by red lines, with a ringed black hole mark on DS-4 and the Galactic border sector G-4 beside DS-3](https://play.spacecorps.tech/img/blog/galaxy-map-3.webp)

## Can I travel without a gate?

Yes, with a Jump CPU. It takes your ship to any company sector of your world without a gate, for 500 Thulium a jump, enemy home sectors included. It never goes to a Danger Sector and does not start in a fight. You research it first in the Skylab's Research Centre: see our [Research Centre article](https://play.spacecorps.tech/blog/2026-12-05-research-centre/) and the [Extras wiki article](https://play.spacecorps.tech/wiki/06-Items/Extras.md). With one fitted, pressing its hotbar slot (JMP) opens the Star System window in picking mode: the sectors it can reach are lit, you point at one to read the price and click it. The CPU's warp charges for 5 seconds, and a Base CPU, which takes you to your company's base, for 10. A shot you fire or a hit you take cancels the warp, and nothing is paid.

A related idea at a larger scale is the Skylab's own universe map, a layer of 150 hexagonal cells that is separate from these sectors: see the [Skylab article](https://play.spacecorps.tech/blog/2026-12-05-skylab/).

## Why does the map matter for PvP?

Because it shows where you can be hit. In Alpha, pilots may fight only in x-4 and the Danger Sectors, in Beta everywhere except x-1, and in Gamma everywhere. The map colours the sectors by your world's rule, so a glance tells you what you are about to enter. In a group you stay safe from your mates whatever company they fly for: see the [Groups article](https://play.spacecorps.tech/blog/2026-12-05-groups/). The ship you take matters too: the slow, heavy [Ironclad](https://play.spacecorps.tech/blog/2026-12-05-ironclad/) and the fast [Storm](https://play.spacecorps.tech/blog/2026-12-05-storm/) are made for very different trips.

Real navigators use [star charts](https://en.wikipedia.org/wiki/Star_chart) for the same reason: a map is a decision aid. The jump gates are fiction; the idea of a [wormhole](https://en.wikipedia.org/wiki/Wormhole) as a shortcut between two places is a theoretical one from physics.

## Watch it

[SpaceCorps 2027 gameplay video, captured in version 0.4.22](https://spacecorps.tech/blog/media/spacecorps-2027.mp4)

For the game in motion, see the [SpaceCorps 2027 launch post](https://spacecorps.tech/blog/spacecorps-2027.html) and its [short video](https://spacecorps.tech/blog/media/spacecorps-2027.mp4), captured in version 0.4.22. It shows flight in the sectors rather than the map window.

## Questions pilots ask

### Which key opens the galaxy map?

The wiki does not name a key for the window. The toolbar has a map button, and the Star System window is the chart the wiki describes. The key you press at a gate is **J**.

### Can I jump away if someone is shooting me?

Outside the Danger Sectors being attacked does not interrupt your jump: it completes. In DS-1 to DS-4 a hit in the last 10 seconds stops the jump from starting, and a hit while jumping cancels it. Black hole radiation is not an attack.

### Is there a shortcut around the PvP zone?

Yes, the ring. Each x-4 sector has a gate to the next company's x-3, so you can reach another company's space without crossing the Danger Sectors.

## See it yourself

SpaceCorps 2027 is a cross-platform space MMORPG in Early Access: Windows, macOS and Linux today, with Android and iOS in testing. Download the game, find a portal and press J, and open the galaxy map to plan the next jump. The [blog index](https://play.spacecorps.tech/blog/) lists more features, and the [Space3d engine](https://space3d.dev/) draws the game. Tell us on Discord which route you take.

## More from the blog

- [Pilot Skills Guide: The 19-Stat Skill Tree Explained](https://play.spacecorps.tech/blog/2026-12-08-pilot-skills/)
- [The Recipe Book in SpaceCorps 2027: What Every Item Takes](https://play.spacecorps.tech/blog/2026-12-06-recipe-book/)
- [Daily Rewards in SpaceCorps 2027: 29 Gifts, No Streak](https://play.spacecorps.tech/blog/2026-12-06-daily-rewards/)
- [Containers in SpaceCorps 2027: Published Odds, Never Sold](https://play.spacecorps.tech/blog/2026-12-06-containers/)
- [The Auction: How Pilots Trade in SpaceCorps 2027](https://play.spacecorps.tech/blog/2026-12-06-auction/)

Play: https://play.spacecorps.tech/ · Discord: https://discord.gg/VjW67tkrTb
