# SpaceCorps drone formations: 16 shapes, 16 trade-offs

2026-12-20 · drones, combat

![A grey ship with small drones beside it flies over a red nebula next to a large red alien ship wrapped in blue energy rings, with another alien ship above](https://play.spacecorps.tech/img/blog/2026-12-20-formations.webp)

SpaceCorps drone formations are patterns your drones fly around your ship, and each one changes how the ship fights. The screenshot is a live frame of a grey ship in flight with its drones at its sides, next to a red alien ship caught in blue rings over a red nebula. There are 16 formations, and every one pays for its bonuses with a price.

Everything here comes from the [Drone Formations wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Formations.md) and the [patch notes of version 0.5.4](https://play.spacecorps.tech/patchnotes-v0.5.4.html). SpaceCorps 2027 is in Early Access, so numbers can still change.

## What is a drone formation?

A formation is two things at once: a set of bonuses and prices, and a shape your drones take. A bigger shield for weaker lasers, harder rockets for a thinner hull, faster alien kills for a slower ship. You wear one at a time, any of the ones you own, and you can change it every 2 seconds, in a fight and in a safe zone alike.

With no formation worn your drones fly the plain Wingman layout described in the [Drone Mechanics article](https://play.spacecorps.tech/wiki/03-Mechanics/Drones.md). The [drones post](https://play.spacecorps.tech/blog/2026-12-08-drones/) covers levels, slots and the Master Drone, which this page does not repeat.

## How do I get a formation?

Three steps, according to the wiki:

- **Research it.** The Research Centre in your [Skylab](https://play.spacecorps.tech/wiki/03-Mechanics/Skylab.md) has two formation trees: Defence with 6 formations and Strike & Mobility with 10. A research takes 10 hours, 1 day or 2 days and asks 5, 13 or 20 Dark Matter. Some need another formation first.
- **Craft it.** Assembly makes it in the Drones category for Thulium and materials, never Credits, in 5, 10 or 15 minutes. The Shop sells none.
- **Keep a copy.** Nothing is fitted: one copy in your inventory is enough. You need at least one Slave Drone or Master Drone, or no formation works.

The cheapest formation costs 14,000 Thulium and 5 Dark Matter, the dearest 92,000 Thulium and 20 Dark Matter. All sixteen together are 661,000 Thulium and 189 Dark Matter. The [Research wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Research.md) explains the fuel and the boost.

![The grey ship with its drones while a red alien ship takes a hit surrounded by orange rings and sparks](https://play.spacecorps.tech/img/blog/2026-12-20-formations-2.webp)

## How do I wear a formation?

Open the Formations button over the hotbar, drag a formation onto any slot, then click the slot or press its key. The slot of the formation you wear is lit. The list also holds Standard, which is no formation, so you can go back to plain Wingman.

- After a change every other formation slot is dimmed by a dark wedge for 2 seconds. Press too early and the slot flashes red with a note such as "Formation ready in 1.2 s".
- There is no combat lock, and the new numbers work from the very next volley.
- The game remembers your last formation and asks for it again when you launch or respawn.
- Swapping configuration with `C` leaves the formation on.

## What do the drones look like?

Each formation has its own shape, and the drones glide into it in 0.8 seconds, swinging round the hull. Testudo is a roof over the wings, Sanctum a heart ahead of the nose, Culler a pair of wings, Stiletto a sword with your ship as the hilt, Gyre a spinning wheel and Auger a drill-shaped cone. A shape is built for the drones you own, from 1 to 8, and all 8 show the whole shape.

Other pilots see your shape too, and the Target window names the formation of the pilot you select. Settings has Show My Drones and Show Enemy Drones, which only change what you see: the bonuses work as before. Reduce Motion holds the moving shapes still and cuts the glide to 0.2 seconds. The [engine](https://space3d.dev/) draws all of it in flight.

## Which formation should I wear?

Every formation pays for its bonuses, so none is best everywhere. The wiki table in short:

- **Defence:** Testudo +14% shield points for all damage −5%. Sanctum +10% shield and +15% hull for laser damage −9%. Rampart +17% shield absorption for speed −17%. Cordon +95% shield points for slower rockets and weaker lasers.
- **Rockets:** Ballista +55% rocket damage for hull −13%. Bodkin +29% for laser damage −6%. Asterism +24% and 7% evasion for a slower reload.
- **Hunting aliens:** Auger +21% laser damage for speed −9%. Culler +12% damage to aliens and +12% XP for speed −10%.
- **Duels:** Gemini adds 15 points of shield penetration for 22% less shield.
- **Running:** Gyre gives +10% speed for 11% less laser damage.

Because you can change every 2 seconds, the wiki's advice is to carry three or four on the hotbar: open with Gemini to strip a shield, switch to Rampart or Sanctum when you are the one being hit, and take Gyre when you want out. The [speed post](https://play.spacecorps.tech/blog/2026-12-18-speed/) shows what a speed price means for the ship.

## How do formations change shields and lasers?

Formations multiply the final numbers of your ship. A formation that changes your maximum hull changes the hull by the same share, so a swap never heals you and never hurts you. A formation that lowers your maximum shield cuts the current shield down to it, and one that raises it adds nothing.

Adamant and Redoubt give shield back every second, in a fight too, as the [shields post](https://play.spacecorps.tech/blog/2026-12-19-shields/) mentions. Gemini and Stiletto change penetration, which the [lasers post](https://play.spacecorps.tech/blog/2026-12-19-lasers/) and the [Lasers wiki article](https://play.spacecorps.tech/wiki/06-Items/Lasers.md) explain. The [hull plating post](https://play.spacecorps.tech/blog/2026-12-20-hull-plating/) shows the other half of the hull number, since plates are added before the formation multiplies it.

![The grey ship firing a green laser at a red alien ship above it](https://play.spacecorps.tech/img/blog/2026-12-20-formations-3.webp)

## What about rockets?

A formation's rocket bonus multiplies the damage of every rocket. The wiki says all the factors on one rocket together stop at ×1.59, and your Rocket tech comes on top of that limit. With Ballista the wiki gives up to 116,250 damage for a N.I.K.E. and 77,500 for a N.U.K.E. Reload is set when you fire: Asterism makes the 3 seconds 4.05, Redoubt 2.19, but never less than the rocket's flight. See the [rockets post](https://play.spacecorps.tech/blog/2026-12-09-rockets/) and the [Rockets wiki article](https://play.spacecorps.tech/wiki/06-Items/Rockets.md).

## Do formations survive the season wipe?

Yes. Drone formations stay with you through the wipe, like your drones: every formation you own stays, wherever it is, and your hotbar keeps its slots. The research stays too. The [wipe timeline wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Wipe-Timeline.md) has the rest of the rules.

## Watch it

[SpaceCorps 2027 gameplay video, captured in version 0.4.22](https://spacecorps.tech/blog/media/spacecorps-2027.mp4)

The [SpaceCorps 2027 story page](https://spacecorps.tech/blog/spacecorps-2027.html) on the main site tells more about the game.

## Questions pilots ask

### Do I need drones to use a formation?

Yes. With no Slave Drone or Master Drone in your fleet the formation does nothing. One drone is enough for the bonuses: their number, levels and what they carry do not change them.

### Can I change formation in a fight?

Yes, every 2 seconds, with no combat lock. The first change after you launch or respawn goes at once.

### Can I forge or enchant a formation?

No. The wiki says a formation cannot be forged or enchanted, and one copy is as good as many.

## See it yourself

SpaceCorps 2027 is a cross-platform space MMORPG in Early Access: Windows, macOS and Linux today, with Android and iOS in testing. Download the game from the [play site](https://play.spacecorps.tech/), try two formations against the same alien, then tell us on [Discord](https://discord.gg/VjW67tkrTb) which one won. The [blog index](https://play.spacecorps.tech/blog/) lists more features.

## More from the blog

- [SpaceCorps shields: absorbance, recharge, limits](https://play.spacecorps.tech/blog/2026-12-19-shields/)
- [SpaceCorps lasers and ammo: how a shot is built](https://play.spacecorps.tech/blog/2026-12-19-lasers/)
- [SpaceCorps Combat: Damage, Crits and Shields Explained](https://play.spacecorps.tech/blog/2026-12-12-combat/)
- [Swarms in SpaceCorps 2027: Bosses and Followers](https://play.spacecorps.tech/blog/2026-12-10-swarms/)
- [Rockets in SpaceCorps 2027: Types, Tiers, Costs](https://play.spacecorps.tech/blog/2026-12-09-rockets/)

Play: https://play.spacecorps.tech/ · Discord: https://discord.gg/VjW67tkrTb
