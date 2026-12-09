# The Forge: How to Tier Up and Merge Gear in SpaceCorps

2026-12-05 · ui, items

![The Forge tab of the Assembly page in SpaceCorps 2027, open on Tier up with a Quantum Laser III selected: the five tiers Standard to Eternal, its buff slots and the cost of 10,000 Credits, 5 Ship Fragments and 15 Daraxium](https://play.spacecorps.tech/img/blog/2026-12-05-forge.webp)

The Forge is the second tab of the Assembly page in SpaceCorps 2027, and it is where your equipment gets better: it raises an item one tier for Credits and alien drops, and it merges two copies of an item into one that keeps the best of both. The screenshot shows the Forge open on Tier up with a Quantum Laser III selected, the five tiers on a line and what the first step costs.

This post covers what the Forge can work on, how every tier-up step is priced, what can go wrong, how big the buffs are, where the materials drop and how a merge works. The reference is the [Forge wiki article](https://play.spacecorps.tech/wiki/06-Items/Forge.md).

## What can the Forge work on?

Lasers, Laser Amps, Shield Cores, Shield Cells, Engines, Thrusters, Adaptive Cores, Repair Drones and [Hull Plating](https://play.spacecorps.tech/wiki/06-Items/Hull-Plating.md): any single piece of equipment that can carry enchant buffs. It can be in your inventory, on a ship (it stays there and works with its new tier at once) or fitted into another item. Drones, ships, ammo, resources and boosters cannot be forged, and neither can anything in the Transport Cache or fitted in your Skylab's Engine or Defense module: take it out first.

In the screenshot the left panel lists 13 pieces of equipment, among them Quantum Lasers (QL1, QL3), Starfire lasers (SF-3), a Heavy Shield Core (HSC), an Engine (E-3), an Adaptive Core (AC-III) and Repair Drones (RD1). A switch beside the tier and type filters shows All, Equipped or In inventory, and a Ship drop-down narrows the list to the pieces on one ship.

![The equipment list of the SpaceCorps 2027 Forge: thirteen pieces such as Quantum Laser, Starfire, Heavy Shield Core, Engine, Adaptive Core and Repair Drone tiles, with the Quantum Laser III highlighted](https://play.spacecorps.tech/img/blog/forge-3.webp)

## How does tier up work?

Pick an item and the panel shows its tier, the tier it would reach, what that changes and the price with what you have of each part: green when you have enough, red when you do not and how many you are short. When you have everything, **Tier up** raises the item by exactly one tier. There is no jump: to reach Eternal an item goes through Tainted, Godly and Rupturing, each with its own price. A tier-up is instant.

- **Standard to Tainted**: Success: 100%; Credits: 10,000; Thulium: none; Materials: 5 Ship Fragment, 15 Daraxium
- **Tainted to Godly**: Success: 90%; Credits: 50,000; Thulium: none; Materials: 30 Ship Fragment, 45 Nyxite
- **Godly to Rupturing**: Success: 75%; Credits: 200,000; Thulium: none; Materials: 20 Reinforced Hull Plate, 120 Cataclysite, 2 Dark Matter Plate
- **Rupturing to Eternal**: Success: 60%; Credits: 500,000; Thulium: 2,000; Materials: 8 Power Core, 240 Quorvium, 2 Dark Matter Plate

The panel in the screenshot is the first step: Standard to Tainted for a Quantum Laser III, which "always works" and asks for 10,000 Credits, 5 Ship Fragments and 15 Daraxium. The account in the capture has the Credits but none of the materials, so the panel shows them in red as short and the button reads "Missing resources". The same prices were in [version 0.4.3](https://play.spacecorps.tech/patchnotes-v0.4.3.html), the release that brought the Forge, apart from the Dark Matter Plates that were added to the last two steps afterwards.

![The tier-up panel of the SpaceCorps 2027 Forge for a Quantum Laser III: five tiers from Standard to Eternal, buff slots going from 0 to up to 1 of 3, a buff size of 2 to 5 percent and the cost list in red for missing materials](https://play.spacecorps.tech/img/blog/forge-2.webp)

## What happens when a step fails?

A step can fail from Godly up. The item stays exactly as it was, the Credits are gone, and half of the materials and half of the Thulium come back, rounded down (of two Dark Matter Plates, one). The panel tells you the chance and this before you press. The last step asks you to confirm.

If you would rather not gamble, a **Tinkerer's Badge**, a special item, raises a piece one tier with no roll, no Credits, no Thulium and no materials; the piece must already be Tainted or better. It is one of the [special items](https://play.spacecorps.tech/wiki/06-Items/Special-Items.md).

## How big are the buffs at each tier?

A tier-up rolls every buff the item has again in the new tier's range and keeps the better value. The first buff is always given; each other slot the tier opens is filled with a 50 percent chance on its own roll, and a slot that misses can fill at a later tier-up.

- **Tainted**: Buffs held at most: 1; Size of each buff: +2% to +5%
- **Godly**: Buffs held at most: 2; Size of each buff: +4% to +8%
- **Rupturing**: Buffs held at most: 3; Size of each buff: +6% to +11%
- **Eternal**: Buffs held at most: 4; Size of each buff: +9% to +15%

An item cannot hold more buffs than it has stats: a Shield Core has four, a laser three, an engine or Adaptive Core two, and a Hull Plating one (its hull). That is why the panel in the screenshot says "0 to up to 1 of 3" for the first step of a laser: it has three stats, and Tainted holds one buff at most. Range buffs never pass +5 percent. The [Lasers & Ammo](https://play.spacecorps.tech/wiki/06-Items/Lasers.md) and [Shields](https://play.spacecorps.tech/wiki/03-Mechanics/Shields.md) articles explain what those stats do.

Note that the effect depends on the stat: a shield's Absorbance buff multiplies the stat, so +5 percent on a Heavy Shield Core's 55 percent is +2.75 points, while engines and thrusters move very little with a percentage. The wiki's advice is to forge them if you want the tier, not for the stats.

## What are Dark Matter Plates, and why does the Forge need them?

The last two steps each ask for 2 Dark Matter Plates on top of everything else. A plate is pressed in Assembly from 5 Dark Matter, 1 Velkonite Reinforced Plate and 1 Orvium Reinforced Plate (250 Thulium, 2 minutes), so one step takes 10 Dark Matter. Dark Matter comes from the black hole: about five N.I.K.E. rockets make ten, as our [black hole article](https://play.spacecorps.tech/blog/2026-12-04-black-hole/) describes, and the [Dark Matter wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Dark-Matter.md) shows the whole path. The plates themselves are researched like everything else in the [Research Centre](https://play.spacecorps.tech/blog/2026-12-05-research-centre/), and the [Skylab](https://play.spacecorps.tech/blog/2026-12-05-skylab/) Forgery makes the Velkonite and Orvium plates from ore.

## Where do the Forge materials drop?

- **Ship Fragment:** every alien.
- **Daraxium:** Seeker and Phantasm.
- **Nyxite:** Phantasm and Bulwark.
- **Reinforced Hull Plate:** Bulwark and Goombah.
- **Cataclysite:** Bulwark, Goombah and Crystalys.
- **Power Core and Quorvium:** Goombah and Crystalys.

The crystals follow the tiers by colour: Daraxium is blue like Tainted, Nyxite yellow like Godly, Cataclysite orange like Rupturing and Quorvium violet like Eternal. Every source, with chances and amounts, is on the [Resources wiki article](https://play.spacecorps.tech/wiki/06-Items/Resources.md), and the [Seeker wiki article](https://play.spacecorps.tech/wiki/04-Aliens/Seeker.md) shows an easy first source. A [group](https://play.spacecorps.tech/blog/2026-12-05-groups/) shares kill rewards, which helps when you need a lot of one material, and a [N.U.K.E.](https://play.spacecorps.tech/blog/2026-12-05-nuke/) wipes out a crowd of the aliens that carry the first two. Note that the cargo crate with the loot stays the killer's alone, as the Groups article says.

## How does merge work?

Two copies of the same item become one. Switch to **Merge**, click the item you want to keep (the base), then a second copy (the donor). The panel shows the result before you confirm, and a merge never rolls anything.

- The base is kept, and may be on a ship. The donor is used up and must be loose.
- The result has the higher of the two tiers and, for each stat, the better of the two values.
- It never holds more buffs than its tier allows: the best are kept and the rest dropped.
- It costs Credits by the tier it makes: 5,000 for Tainted, 25,000 for Godly, 100,000 for Rupturing and 250,000 for Eternal, and no materials.

A merge does not multiply an item, but it fills the slots a tier-up missed: two Godly Shield Cores merged are worth about three and a half points of buffs more than one, on average. The merged piece can be sold at the Auction only if both pieces could (see the [Auction wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Auction.md)).

## What did the Forge replace?

The old Fusion Chamber, which needed five identical items and left the result to a 25 percent roll. [Version 0.4.3](https://play.spacecorps.tech/patchnotes-v0.4.3.html) swapped it for the Forge: gear made before keeps the buffs it has, and a tier-up can fail. The idea of making metal stronger by working it is old: see Wikipedia on the [forge](https://en.wikipedia.org/wiki/Forge) and the [blacksmith](https://en.wikipedia.org/wiki/Blacksmith) who uses it.

## Watch it

[SpaceCorps 2027 gameplay video, captured in version 0.4.22](https://spacecorps.tech/blog/media/spacecorps-2027.mp4)

For the game itself in motion, see the [SpaceCorps 2027 launch post](https://spacecorps.tech/blog/spacecorps-2027.html) and its [short video](https://spacecorps.tech/blog/media/spacecorps-2027.mp4), captured in version 0.4.22. It shows flight, not the Forge page.

## Questions pilots ask

### Can a tier-up destroy my item?

No. When a step fails the item stays exactly as it was. You lose the Credits and half of the materials and Thulium.

### Do I have to take an item off my ship to forge it?

No. A piece on a ship stays there and works with its new tier at once. Only items in the Transport Cache or fitted in your Skylab's Engine or Defense module must come out first.

### Is it worth forging an engine?

Only if you want the tier. An Engine II adds 10 speed, so a +12 percent buff is 1.2 points. Forge lasers, shield cores and amps first.

## See it yourself

SpaceCorps 2027 is a cross-platform space MMORPG in Early Access: Windows, macOS and Linux today, with Android and iOS in testing. Download the game, open Assembly, switch to the Forge and raise a laser one tier. The [blog index](https://play.spacecorps.tech/blog/) lists more features, and the [Space3d engine](https://space3d.dev/) draws the game. Tell us on Discord what your first Eternal piece was.

## More from the blog

- [Pilot Skills Guide: The 19-Stat Skill Tree Explained](https://play.spacecorps.tech/blog/2026-12-08-pilot-skills/)
- [The Recipe Book in SpaceCorps 2027: What Every Item Takes](https://play.spacecorps.tech/blog/2026-12-06-recipe-book/)
- [Daily Rewards in SpaceCorps 2027: 29 Gifts, No Streak](https://play.spacecorps.tech/blog/2026-12-06-daily-rewards/)
- [Containers in SpaceCorps 2027: Published Odds, Never Sold](https://play.spacecorps.tech/blog/2026-12-06-containers/)
- [The Auction: How Pilots Trade in SpaceCorps 2027](https://play.spacecorps.tech/blog/2026-12-06-auction/)

Play: https://play.spacecorps.tech/ · Discord: https://discord.gg/VjW67tkrTb
