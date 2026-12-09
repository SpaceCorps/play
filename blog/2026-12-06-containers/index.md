# Containers in SpaceCorps 2027: Published Odds, Never Sold

2026-12-06 · economy, ui

![The Containers page of SpaceCorps 2027 with the Specimen Vault selected: a list of five containers on the left, an Open button and a guarantee line in the middle and a bar of grade chances above a list of prizes](https://play.spacecorps.tech/img/blog/2026-12-06-containers.webp)

Containers in SpaceCorps 2027 are sealed finds from Mission Control that you earn in the game, never buy, and open on a page that prints the exact chance of every prize. The screenshot shows the Containers page with the Specimen Vault selected: the five containers on the left, the Open button, the guarantee line, a bar of the six grades and the list of prizes with their percentages.

This post explains where containers come from, what the five kinds hold, how a prize is chosen, what the guarantee does, how you can check an opening yourself and what the wipe does to them. The full tables are in the [Containers wiki article](https://play.spacecorps.tech/wiki/06-Items/Containers.md), and the containers arrived in [version 0.4.26](https://play.spacecorps.tech/patchnotes-v0.4.26.html).

## What is a container in SpaceCorps 2027?

A container is a sealed find from Mission Control. When you open one at the station, the server draws one prize from a table, and the table and every chance in it are printed in the wiki and on the page in the game. The wiki's note is blunt: containers are random rewards earned in the game, they are never sold and the odds are published. No container can be bought, traded or given away.

- **Earned.** There is no price and no key, and the Shop does not sell them.
- **Yours alone.** A container is bound to your account, and nothing a container gives can be listed on the [Auction](https://play.spacecorps.tech/blog/2026-12-06-auction/).
- **The same for every pilot.** Premium gives no extra openings and no better chances.
- **Opened at the station.** The server draws the prize when you press Open.

## Where do containers come from?

The wiki lists four ways: from the game's administrators, as a reward for your rank at the wipe, in the login calendar and for achievements. The calendar is covered in our [Daily Rewards post](https://play.spacecorps.tech/blog/2026-12-06-daily-rewards/): each of its four chests holds a Specimen Vault. The rank reward is in the [Seasons and Rewards article](https://play.spacecorps.tech/wiki/03-Mechanics/Seasons-and-Rewards.md).

## What are the five containers?

- **Specimen Vault** holds a little of everything: Credits, Thulium, ammunition, rockets, gear, plates, Dark Matter, boosters and colours. It suits any pilot, and a prize of grade Rare or better is guaranteed within 10 openings.
- **Foundry Crucible** holds ammunition, rockets, lasers, amps, shield cells, thrusters and gear, and 5 ships. The page suggests level 5 and up, and the guarantee is within 8 openings.
- **Chroma Archive** holds looks only: skins, colours, exhaust effects and auras. It guarantees Epic or better within 12 openings.
- **Survey Canister** holds Skylab ore, plates, Dark Matter, Cluster Chunks and Thulium, and suits a Skylab Core of level 10 and up.
- **Reagent Rack** holds boosters, EMP Charges, Energetic Walls and ammunition, and suits level 4 and up.

The "suits" lines are advice only: the game lets you open any container at any level.

## How are the grades and chances set?

Every prize has a grade, one of the game's rarity words, and the frame of its tile shows it by colour and by shape so colour is never the only sign: Common is grey and a circle, Uncommon green and a square, Rare blue and a diamond, Epic purple and a hexagon, Mythical pink and a star, Legendary gold and a crown.

For the Specimen Vault the grade chances are 38.0 percent Common, 38.0 percent Uncommon, 17.0 percent Rare, 5.5 percent Epic, 1.3 percent Mythical and 0.2 percent Legendary. What you own never changes the chance of a grade. The rarest prizes of the vault, 60,000 Thulium and 12,000,000 Credits, have 0.100 percent each.

![A close view of the Specimen Vault on the Containers page of SpaceCorps 2027: its description, the guarantee of a Rare prize within 10 openings, the Open button and the six grade chances from Common 38.0 percent to Legendary 0.2 percent](https://play.spacecorps.tech/img/blog/containers-2.webp)

![The prize list of the Specimen Vault in SpaceCorps 2027 with the chance of each Common prize, from 50,000 Credits at 5.0 percent to a 1 hour Experience Booster at 6.0 percent](https://play.spacecorps.tech/img/blog/containers-3.webp)

## What does the guarantee do?

Each container carries a counter that survives from one opening to the next. The Specimen Vault guarantees a prize of Rare or better at least once in every 10 openings. Without the guarantee the chance of Rare or better is 24 percent; with it, over many openings, the wiki computes 25.649 percent, and the guarantee forces 2.170 percent of openings, with 3.899 openings between two such prizes on average. The wiki prints these numbers for every container, so the maths is in the open.

This design is called a pity timer elsewhere, and the loot-box format as a whole is described on [Wikipedia](https://en.wikipedia.org/wiki/Loot_box).

## Can I check an opening myself?

Yes, and this is the unusual part. Every opening is recorded with its seed, the numbers drawn, the hash of the table it drew from and the prizes your ownership took out of the draw, and you can read them under Details in History on the Containers page. The wiki gives the method: the random values come from an [HMAC](https://en.wikipedia.org/wiki/HMAC) of the seed with [SHA-256](https://en.wikipedia.org/wiki/SHA-2), and the tool `scripts/containers-verify.py` in the game's source says whether the grade, the prize and the choice follow from the seed. The numbers are drawn after your container has been taken, so nothing you send, not the button and not the time, can change them.

## What happens with duplicates and ships?

A look you own is not drawn while its grade still has a look you do not own. When you own every look of a grade, the prize pays salvage in Thulium instead: 25 for Common, 100 for Uncommon, 400 for Rare, 1,200 for Epic and 4,000 for Mythical. Items stack and are never turned into Thulium.

The Foundry Crucible can hold five ships: the Nomad (Uncommon, 0.100 percent), Paragon (Rare, 0.100), Storm (Epic, 0.050), Ironclad (Epic, 0.050) and Wraith (Mythical, 0.020). A ship you already own, or a design of it, can never drop, and its share goes to the other prizes of that grade. See our posts on the [Nomad](https://play.spacecorps.tech/blog/2026-12-06-nomad/), [Wraith](https://play.spacecorps.tech/blog/2026-12-06-wraith/) and [Storm](https://play.spacecorps.tech/blog/2026-12-05-storm/).

## What does the wipe do to containers?

Unopened containers are kept through the wipe. Items you got from a container are ordinary items, so they are lost at the wipe unless you carry them in the Transport Cache; looks and ships stay with you. From season day 30 the Specimen Vault, Foundry Crucible, Survey Canister and Reagent Rack cannot be opened until the wipe is over, because what they hold would be lost; the page warns you from day 28. The Chroma Archive stays open, since it holds looks only. See the [Wipe Timeline](https://play.spacecorps.tech/wiki/03-Mechanics/Wipe-Timeline.md) and the [Cosmetics article](https://play.spacecorps.tech/wiki/06-Items/Cosmetics.md).

## Watch it

[SpaceCorps 2027 gameplay video, captured in version 0.4.22](https://spacecorps.tech/blog/media/spacecorps-2027.mp4)

Footage of the real game is in the [SpaceCorps 2027 launch post](https://spacecorps.tech/blog/spacecorps-2027.html), with a short video of the game in flight. It was captured in version 0.4.22, before containers existed.

## Questions pilots ask

### Can I buy a container or a key?

No. The wiki says there is no price and no key, and no container can be bought, traded or given away.

### Does Premium improve my chances?

No. Premium changes nothing: no extra openings and no better chances.

### Do my openings affect the chance of a grade?

No. What you own changes which prizes are left in a grade, because a ship or a look you own is taken out of the draw, but the chances of the grades never change.

## See it yourself

SpaceCorps 2027 is a cross-platform space MMORPG in Early Access: Windows, macOS and Linux today, with Android and iOS in testing. Download the game from the [play site](https://play.spacecorps.tech/), collect your calendar chest and open it, then tell us on [Discord](https://discord.gg/VjW67tkrTb) what came out. The [blog index](https://play.spacecorps.tech/blog/) lists more features, and the [Space3d engine](https://space3d.dev/) draws every screen you see here.

## More from the blog

- [The Auction: How Pilots Trade in SpaceCorps 2027](https://play.spacecorps.tech/blog/2026-12-06-auction/)
- [Pilot Skills Guide: The 19-Stat Skill Tree Explained](https://play.spacecorps.tech/blog/2026-12-08-pilot-skills/)
- [The Recipe Book in SpaceCorps 2027: What Every Item Takes](https://play.spacecorps.tech/blog/2026-12-06-recipe-book/)
- [Daily Rewards in SpaceCorps 2027: 29 Gifts, No Streak](https://play.spacecorps.tech/blog/2026-12-06-daily-rewards/)
- [Respawn in SpaceCorps: Choose Where You Come Back](https://play.spacecorps.tech/blog/2026-12-05-respawn/)

Play: https://play.spacecorps.tech/ · Discord: https://discord.gg/VjW67tkrTb
