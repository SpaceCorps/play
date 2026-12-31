# SpaceCorps cargo boxes: how alien loot works

2026-12-31 · loot, gameplay

![SpaceCorps cargo boxes in grey, green, yellow, blue, teal, pink and orange around a ship in sector M-4, with a hover card listing what one box holds](https://play.spacecorps.tech/img/blog/2026-12-31-cargo-boxes.webp)

SpaceCorps cargo boxes are the glowing crates that hold an alien's loot after you destroy it. The screenshot shows a whole set of them around one ship in sector M-4, each lit in a different colour, with the hover card open on one: a Cataclysite, two Power Cores, three Ancient Control Units and a timer.

One note about the picture first. These crates were laid out by a test switch so that every colour would show at once; in play, a crate appears where an alien blew up. The frame comes from an earlier build (the corner reads v0.5.6) on a local test server. The rules below follow the current [Cargo Boxes wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Cargo.md). SpaceCorps 2027 is in Early Access, so check the [latest patch notes](https://play.spacecorps.tech/patchnotes-v0.5.25.html) too.

## What goes into SpaceCorps cargo boxes?

An alien leaves its materials and parts in one crate. Its money does not wait in there: Credits, Thulium, experience and Honor are paid the moment you make the kill.

Not every kill leaves something behind. If the loot roll comes up empty there is no crate at all, and a [Seeker](https://play.spacecorps.tech/blog/2026-12-26-seeker/) leaves nothing four times in five. Tougher targets such as the [Bulwark](https://play.spacecorps.tech/blog/2026-12-26-bulwark/) or the [Crystalys](https://play.spacecorps.tech/blog/2026-12-24-crystalys/) are where the materials come from. The [Resources article](https://play.spacecorps.tech/wiki/06-Items/Resources.md) lists what each material is for.

Some things never drop crates. A destroyed player ship leaves no wreck, and nothing is taken from that pilot's inventory. [Company pilots](https://play.spacecorps.tech/wiki/03-Mechanics/Company-Pilots.md) leave nothing either.

## What do the crate colours mean?

The lights take the colour of the rarest item inside, so you can judge a crate from across the screen:

- Teal means common loot.
- Green, blue and purple climb from uncommon upwards.
- Pink, gold and orange-red are the rarest steps, up to eternal.

Hovering a crate shows what is inside and who it is reserved for. In its last minute the card also shows how long it has left.

![SpaceCorps cargo boxes around a ship under fire, the hover card listing the contents of one crate](https://play.spacecorps.tech/img/blog/2026-12-31-cargo-boxes-2.webp)

## How do you collect a crate?

Left-click it. Your ship flies over and takes it once it is within 200 units. That click is never read as a move order, but any other move order, in space or on the minimap, calls the pickup off.

The pickup itself takes half a second. A bar fills over your hotbar while a beam scans the crate, and your ship may keep moving. Being attacked does not interrupt it. Flying out of reach does, and so does another pilot taking the crate first. You also cannot collect while you jump through a [portal](https://play.spacecorps.tech/wiki/01-General/Spacemap%20Travel.md).

What you pick up goes straight to your Hangar inventory, onto your loose stack of that item. The [inventory post](https://play.spacecorps.tech/blog/2026-12-18-inventory/) shows that screen. Loot you collected is also marketable, so you can sell it on the [Auction](https://play.spacecorps.tech/blog/2026-12-06-auction/).

## Who is allowed to take it?

The pilot paid for the kill has the crate for 30 seconds, along with that pilot's clan. For an alien, that is whoever hit it first, even if someone else finished it off. The [Combat article](https://play.spacecorps.tech/wiki/03-Mechanics/Combat.md) explains the claim.

Other pilots see the crate dimmed. After the 30 seconds anyone on the map may take it, and if two try at once, only the one who finishes first gets it. A crate that nobody collects drifts away after 3 minutes and blinks during its last ten seconds.

So the practical advice is short. Finish your fight, then pick up before the window closes. If you are in a busy sector, clear the crate before you chase the next target.

## How does a group split the loot?

When two or more pilots of a [group](https://play.spacecorps.tech/wiki/03-Mechanics/Groups.md) damage an alien and the group holds the kill, the loot is rolled once and then cut into personal crates by damage dealt. Do 60% of the damage and you get about 60% of each amount.

Each personal crate belongs to its pilot alone for 30 seconds, and they lie in a ring around the wreck. Nothing is copied: a single item that cannot be divided goes to one pilot by chance, weighted by damage. A group mate who never fired gets no crate. The [groups post](https://play.spacecorps.tech/blog/2026-12-05-groups/) covers how to form up.

Bigger bosses work differently. A Clan Warden and the Tesseract give every qualifying pilot a private box that only that pilot can see, and it stays for 10 minutes. [Swarm leaders](https://play.spacecorps.tech/wiki/05-Swarms/Swarms.md) drop a box of their own with ammunition, rockets and resources.

## Can anything collect for you?

Yes. A docked Retriever [P.E.T.](https://play.spacecorps.tech/wiki/03-Mechanics/Pets.md) takes crates without a click, one at a time and never faster than your own hand. It only takes what you could take yourself, so a crate reserved for someone else stays put.

Two boosters change what you find. The Loot Luck Booster raises the chance of each loot entry, and the Resource Magnet Booster adds 25% to the resources in every crate you collect. Dark Matter is left out of the magnet's bonus. The [Boosters article](https://play.spacecorps.tech/wiki/06-Items/Boosters.md) has the details, and the [boosters post](https://play.spacecorps.tech/blog/2026-12-23-boosters/) shows the Shop.

![A ship in combat beside loot crates, with a red Goombah closing in](https://play.spacecorps.tech/img/blog/2026-12-31-cargo-boxes-3.webp)

Asteroids are the odd one out. Instead of one crate they break into chunks holding Credits, Thulium and ore, and your ship moves on to the next chunk in reach by itself. See the [asteroid mining post](https://play.spacecorps.tech/blog/2026-12-25-asteroid-mining/).

## Questions pilots ask

### Do I lose my cargo when my ship is destroyed?

No. A player ship leaves no crate and nothing is taken from your inventory.

### Why did my kill leave no crate?

The loot roll was empty. You were still paid Credits, Thulium, experience and Honor at the kill.

### Can someone steal my loot?

Not during the first 30 seconds, apart from your own clan mates, who share that window. After it, the crate is open to everyone on the map.

## Watch it

[SpaceCorps 2027 Trailer | Free Space MMO (Early Alpha)](https://www.youtube.com/watch?v=Mbr-jYsxyNI)

For a look at what debris does in real space, Wikimedia Commons has a [recap of NASA's DART asteroid impact](https://commons.wikimedia.org/wiki/File:DART_Recap_Video.webm). The idea of loot itself is older than space games; Wikipedia has a short history of [loot in video games](https://en.wikipedia.org/wiki/Loot_(video_games%29).

## See it yourself

SpaceCorps 2027 is a space MMORPG in Early Access for Windows, macOS and Linux, with Android and iOS in testing. Download it from the [play site](https://play.spacecorps.tech/), break something open and watch the colour of the lights. The [Space3d engine](https://space3d.dev/) draws it all, and you can tell us what you found on [Discord](https://discord.gg/VjW67tkrTb).

## More from the blog

- [SpaceCorps safe zones: where you cannot be hit](https://play.spacecorps.tech/blog/2026-12-26-safe-zones/)
- [SpaceCorps missions: how Mission Control works](https://play.spacecorps.tech/blog/2026-12-26-quests/)
- [Solo Gates: spin for parts, fly alone](https://play.spacecorps.tech/blog/2026-12-15-solo-gates/)
- [Company pilots: your allies and the Company page](https://play.spacecorps.tech/blog/2026-12-15-company-pilots/)
- [SpaceCorps Achievements: 50 Goals, Rewards and Titles](https://play.spacecorps.tech/blog/2026-12-13-achievements/)

Play: https://play.spacecorps.tech/ · Discord: https://discord.gg/VjW67tkrTb
