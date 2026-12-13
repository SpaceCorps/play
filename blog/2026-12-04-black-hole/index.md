# The SpaceCorps Black Hole: A Ray-Traced Gravity Well

2026-12-04 · graphics, engine, pvp, danger sectors

![The ray-traced black hole in SpaceCorps 2027: a black shadow with a thin white photon ring inside a bent orange accretion disk, with a grey planet and tumbling asteroids pulled around it](https://play.spacecorps.tech/img/blog/2026-12-04-black-hole.webp)

Most space games give you a black hole as a backdrop. In SpaceCorps 2027 it is a place you can fly into, and a very good reason not to. This screenshot is a real frame from the game's own client, rendered by the Space3d engine: a black shadow, a thin white photon ring, and a glowing accretion disk bent over the top of the hole the way light really bends around one.

This post explains what you are looking at, how the black hole behaves, what it costs you to get close, what the interface tells you on the way in, and why pilots fly to it on purpose. The real thing it is modelled on is explained well by [NASA's black hole pages](https://science.nasa.gov/universe/black-holes/) and in the [Wikipedia article on black holes](https://en.wikipedia.org/wiki/Black_hole).

## Where the black hole is

The black hole hangs in the exact middle of Danger Sector 4 (`DS-4`), the centre of the PvP zone. It is the same in every world (Alpha, Beta and Gamma), on every day of the season. It takes what comes too close, and it gives back one thing: Dark Matter, for a N.I.K.E. rocket fired into it. You can read the full numbers in the [in-game wiki article on the black hole](https://play.spacecorps.tech/wiki/03-Mechanics/Black-Hole.md).

The portals of Danger Sector 4 and the lanes between them all pass well outside its reach, so you never meet it by accident on the way through. If you go in, it is your choice.

## The four rings

The black hole is built from four zones, measured from the centre in map units. The sector itself is 32,000 by 18,000 units.

- **Radiation, 4,000 units.** Your ship takes damage every second, a share of its total maximum HP. The closer you are, the more it takes.
- **Pull, 3,000 units.** The black hole drags your ship toward the centre, harder the closer you are. A ship that is not flying is carried in.
- **Point of no return, about 800 to 2,600 units.** The distance where the pull equals your ship's speed. Inside it, even at full power, you are drawn in. It depends on how fast you are.
- **Event horizon, 300 units.** Any ship that reaches it is destroyed at once, whatever its hull and shield.

## Radiation: a share of your ship, not a fixed number

The radiation damage is a percentage of your ship's total maximum HP, hull plus shield, every second. That makes it fair across ship classes: a Protos and a Wraith at 2,000 units both burn through a full ship in 50 seconds. At 3,500 units it is 0.55 percent a second, which is a little over three minutes for a full ship. At 700 units it is 11 percent a second, which is nine seconds.

The shield takes the dose first, then the hull. It cannot be dodged, your shield does not recharge while you burn, and a Repair Drone stops working. The pilot skill Radiation tech lowers the dose, from all of it at level 1 to 40 percent of it at level 100.

## The point of no return

The pull rises the closer you get, and your speed decides how deep you can go and still escape. A stock Ironclad, the slowest ship, reaches its point of no return at about 1,808 units. A stock Storm, the fastest, can turn back from about 793. A running Afterburner moves the point deeper for as long as it burns.

One detail catches pilots out: a ship that stops cannot be still. If you reach the place you clicked and stop giving orders, the black hole carries your ship toward the centre and your order goes with it. To hold a position near the hole you have to keep flying there.

## How the black hole is drawn

From Medium graphics up, the black hole is rendered by following light ray by ray, in real time, inside the game's own Rust engine, [Space3d](https://space3d.dev/). There is no pre-rendered video. What you see:

- A black shadow at the kill radius, with a thin white photon ring around it.
- An accretion disk whose far side arches over the top of the hole and under it when the camera is low.
- A sky that bends: the stars, the nebula, the planets and the asteroids are pushed outward around the shadow, and their lines bow around it.
- Ships drawn in front of the hole, no longer blacked out by it.
- Rocks and pieces of wrecked hulls that fall in along spirals, glow orange in the disk's light, and are stretched into needles before they reach the horizon.

Low graphics keeps an older picture: a black disc, a bright ring and a three-layer disk, with no bend of the sky, and draws fewer streaks (40, against 100 on Medium and 200 above) and fewer pieces of debris (30, against 80 on Medium and 160 above). On the Mac we measured, the lens costs about 0.1 to 0.4 milliseconds a frame while the hole covers up to a quarter of the screen. If the picture is heavy or hard on the eyes, the Reduce Motion and Reduce screen shaking settings calm it down.

## The view from above

With the camera high, the lens picture turns into a ring. This second frame, also straight from the game client, looks down on the hole: the black shadow, the thin white photon ring around it, an orange accretion disk and debris streaks, with a green and purple nebula behind.

![Looking straight down on the SpaceCorps 2027 black hole: a black shadow with a thin white photon ring inside an orange accretion disk, with torn debris streaks, a bright star and a green and purple nebula behind](https://play.spacecorps.tech/img/blog/black-hole-face-on.webp)

The shadow is black and the photon ring is the thin white line at its edge, the in-game version of the [photon sphere](https://en.wikipedia.org/wiki/Photon_sphere). The orange band is light from the [accretion disk](https://en.wikipedia.org/wiki/Accretion_disk), and the way the sky bends around it is [gravitational lensing](https://en.wikipedia.org/wiki/Gravitational_lens): stars, nebula, planets and asteroids are pushed outward around the shadow and their lines bow around it. Tip the camera low and the far side of the disk bends up over the top of the hole while its underside shows beneath it.

## The debris is falling in

The streaks and rocks around the ring are not scattered at random. Rocks and pieces of wrecked hulls circle the black hole and fall in along spirals, from the edge of its pull to the horizon: slowly at first, then faster, tumbling quicker the closer they get. They glow orange in the disk's light, are stretched into needles as they are torn apart, and are gone before they reach the [event horizon](https://en.wikipedia.org/wiki/Event_horizon). They are scenery only: nothing hits them and they hit nothing, and some drift above the flight plane so that ships pass under them.

## What the interface tells you

The view in SpaceCorps is small (about 1,900 by 1,150 units at the default zoom), so the black hole's own picture only shows within about three thousand units of it. Near the hole the interface takes over:

- **Rings on the flight plane:** a violet band marks the radiation rim and a thinner amber one the edge of the pull. Inside the pull a red line shows your own point of no return, and it moves with your speed.
- **The gauge** above the hotbar appears within a thousand units of the rim and shows the dose in percent of your HP a second, how long until it burns through what is left, and the distance to your point of no return.
- **Screen edges and sound:** the edges glow violet and turn red as the dose climbs; a radiation counter clicks faster, and a two-tone warning sounds at the rim and again at your point of no return.
- **The minimap** draws the hole and its rings as ellipses.

The full list is in the [in-game wiki article on the black hole](https://play.spacecorps.tech/wiki/03-Mechanics/Black-Hole.md), and the [Getting Started page](https://play.spacecorps.tech/wiki/01-General/Getting-Started.md) explains how you come back after a death.

## Why pilots fly to it: Dark Matter

The black hole gives back one thing, and it is valuable. Fire a N.I.K.E. rocket so that it crosses the event horizon, and the hole returns 1, 2 or 3 Dark Matter in small crates on the rim of its zone, 3,050 to 3,950 units from the centre. The crates are yours, and your clan's, for 60 seconds. After that anyone on the map can take them, so expect company: this is a PvP sector.

Dark Matter is what the late game asks for. It presses into Dark Matter Plates, it raises items through the [Forge](https://play.spacecorps.tech/wiki/06-Items/Forge.md), and it unlocks the top of the [Research Centre](https://play.spacecorps.tech/wiki/03-Mechanics/Research.md)'s technology tree. The rockets that feed the hole are covered in the [Rockets wiki article](https://play.spacecorps.tech/wiki/06-Items/Rockets.md). The whole path is in the [Dark Matter wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Dark-Matter.md).

## It grows before the wipe

The black hole is not the same size all season. In the last 72 hours before each season's Universe Wipe it starts to grow, and from 24 hours before the wipe it is 1.8 times its size: the event horizon, the pull and the radiation all reach 1.8 times as far. It is not stronger, it is wider, and a ship needs 1.8 times as long to cross it. A countdown card on the Dashboard tells you when the wipe comes.

## Watch it

For the game in motion, here is the SpaceCorps 2027 gameplay video. It shows general play, not this feature alone; the [launch post](https://spacecorps.tech/blog/spacecorps-2027.html) tells the story behind it.

[SpaceCorps 2027 gameplay video, captured in version 0.4.22](https://spacecorps.tech/blog/media/spacecorps-2027.mp4)

## Questions pilots ask

### Can I survive going into the black hole?

No. Reaching the event horizon destroys any ship at once. Before that, you can survive the radiation for a while and still escape if you stay outside your point of no return, which is why speed and Afterburner matter.

### What happens to my cargo if I die in it?

There is no wreck, no crate and no loot, and no honor is lost. You choose where to come back, with at most 10,000 hull and an empty shield.

### Do I need a strong PC to see the ray-traced version?

Medium graphics and up draw it, including integrated GPUs, and you can switch to Low at any time. Medium follows the light for fewer turns than High and Ultra.

## See it yourself

SpaceCorps 2027 is a cross-platform space MMORPG in Early Access: Windows, macOS and Linux today, with Android and iOS in testing. The ray-traced black hole arrived in [version 0.4.9](https://play.spacecorps.tech/patchnotes-v0.4.9.html). Download the game, fly to the middle of Danger Sector 4, and tilt the camera low. Then tell us on Discord how close you dared to go.

## More from the blog

- [SpaceCorps Ranks: 24 Ranks, PvE Points and the Crown](https://play.spacecorps.tech/blog/2026-12-13-ranks/)
- [SpaceCorps Achievements: 50 Goals, Rewards and Titles](https://play.spacecorps.tech/blog/2026-12-13-achievements/)
- [SpaceCorps Combat: Damage, Crits and Shields Explained](https://play.spacecorps.tech/blog/2026-12-12-combat/)
- [Wipe Timeline: The 30-Day Season Cycle Explained](https://play.spacecorps.tech/blog/2026-12-11-wipe-timeline/)
- [Ship Designs in SpaceCorps 2027: 13 Conversions](https://play.spacecorps.tech/blog/2026-12-11-ship-designs/)

Play: https://play.spacecorps.tech/ · Discord: https://discord.gg/VjW67tkrTb
