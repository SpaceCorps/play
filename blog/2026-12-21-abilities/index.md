# SpaceCorps ship abilities: Surge, Afterburner, Repair

2026-12-21 · ships, combat

![A teal and grey ship seen from behind with glowing blue engines and a green shield glow, with round green energy orbs and a red laser in front of it, over a red nebula](https://play.spacecorps.tech/img/blog/2026-12-21-abilities.webp)

SpaceCorps ship abilities are the buttons you press in the heat of a fight: a shield that comes back, a burst of speed, a repair when the hull is nearly gone. The screenshot is a live frame of a Kitefin seen from behind in a red nebula, wrapped in a green glow, with green orbs and a red laser in front of it. Each ability is a short, strong effect that then rests for a long time, so the skill is choosing the moment.

This page follows the [Active Ship Abilities wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Abilities.md), and the Afterburner numbers were last rebalanced in the [patch notes of version 0.5.0](https://play.spacecorps.tech/patchnotes-v0.5.0.html). SpaceCorps 2027 is in Early Access, so numbers can still change.

## Where do abilities come from?

From the item you fit in an Ability Slot. The slot takes a Shield Core, an Engine or a Repair Drone, and each makes its own ability. The better the item, the better the ability. An item in an ability slot gives nothing else: no shield capacity, no speed, no repair by itself. The same Heavy Shield Core either sits in a generator slot for its shield at every moment, or in an ability slot for its Surge. You choose.

- Protos and Kitefin: 1 ability slot.
- Ostirion and Nomad: 2 slots.
- Paragon, Storm, Ironclad and Wraith: 3 slots.

Each configuration has its own slots, and the [Kitefin post](https://play.spacecorps.tech/blog/2026-12-06-kitefin/) covers the ship in the picture. A new pilot already has one: the Repair Drone I of the starter kit sits in the Protos' ability slot, so the Emergency Repair button (`E`) works from the first minute.

## What does Shield Surge do?

On key `Q`, for 10 seconds, it puts shield back. It restores a share of your maximum shield evenly and never goes over the maximum. It is not a barrier and does not change how hits are split. It also does not stop when you are hit, while the ordinary recharge waits 15 seconds after a hit.

Rank I, II and III come from the Light, Basic and Heavy Shield Core and restore 18%, 36% and 60% of your max shield, with cooldowns of 120, 105 and 90 seconds. It is refused in a safe zone and on a ship with no shield. Press it when the shield is going: a full shield gets little from it. The [shields post](https://play.spacecorps.tech/blog/2026-12-19-shields/) and the [Shields wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Shields.md) explain the numbers it adds to.

![The ship with a white flash behind it and a blue-white burst on the alien ahead](https://play.spacecorps.tech/img/blog/2026-12-21-abilities-2.webp)

## What does the Afterburner do?

On key `W` your final speed is multiplied by the rank's bonus: +20%, +30% or +40% for Engine I, II and III, always for 15 seconds, with cooldowns of 120, 105 and 90 seconds. It changes nothing about turning, targeting or damage taken. It turns time into distance, which is why it is for leaving a fight, reaching a station or gate ring, or catching a target that runs. It works anywhere, safe zones included.

The [speed post](https://play.spacecorps.tech/blog/2026-12-18-speed/) shows where the base speed comes from. The idea is borrowed from real jets: an [afterburner](https://en.wikipedia.org/wiki/Afterburner) burns extra fuel for a short burst of thrust. Here the price is the cooldown.

## What does Emergency Repair do?

On key `E` it heals a share of your maximum hull evenly over 10 seconds. Hits do not interrupt it, and it works under fire, in the black hole's radiation, under a cloak and inside an EMP window. It ends when the time is up or the ship is destroyed. It does not touch your shield, is refused at full hull, and leaves the slow REP repair as it was.

- Repair Drone I to IV heal 12%, 15%, 19.2% and 24% of your max hull.
- The cooldown is 120, 105, 90 and 75 seconds.
- A Repair Drone in an ability slot makes only this ability. The slow drone needs one in an extra slot, as the [extras post](https://play.spacecorps.tech/blog/2026-12-21-extras/) explains.

## What happens with several modules of one kind?

You can fit several shields, engines or Repair Drones in the ability slots of one configuration. They are still one ability, one button and one cooldown, but stronger. The worst-ranked module sets the strength and the cooldown, and every other one adds 50% of it, added up, not multiplied.

- Engines make the Afterburner last longer: 15 seconds, 22.5 with two engines and 30 with three. Speed and cooldown do not change.
- Shields and Repair Drones restore or heal more in the same 10 seconds: 100%, 150% and 200% for one, two and three modules.
- The extra modules cost slots. A Protos or a Kitefin has one slot and cannot stack.

A better second module only buys the bonus, never a shorter cooldown. The cooldown starts when you press and includes the duration, so three Afterburners are up at most 33% of the time.

## How do cooldowns and limits work?

Each ability has its own cooldown, and using one does not lock the others. Cooldowns belong to you, not to the item: swapping configuration, changing the item, jumping to another sector and logging out do not reset them. A ship that is destroyed starts the next flight with every ability ready. A running effect keeps the numbers it started with. Other pilots see your ability timers on the map, so a spent Surge tells them the next minutes are open.

An EMP that goes off near you jams the button for 5 seconds: a press is refused and no cooldown starts. For what the EMP is, see the [rockets post](https://play.spacecorps.tech/blog/2026-12-09-rockets/).

![The ship under a green shield arc with orange sparks and a red laser ahead of it](https://play.spacecorps.tech/img/blog/2026-12-21-abilities-3.webp)

## What are ship design abilities?

Nine of the thirteen [ship designs](https://play.spacecorps.tech/wiki/03-Mechanics/Ship-Designs.md) come with an ability of their own. It takes no ability slot, needs nothing fitted and has its own button, the fourth in the hotbar's column, with key `F`. Examples from the wiki:

- **Blink** (Storm NOTSUM, Ironclad TITANIC): speed 2,500 toward your move order for 1 second, cooldown 120 seconds.
- **Focus Fire** (Ironclad DUMA): enemies within 1,000 units are forced to attack you for 5 seconds.
- **Diminisher** (Wraith BILLY): you take 75% less damage and deal 25% less for 10 seconds.
- **Venom** (Wraith RAPTOR): 125,000 damage straight to a target's hull over 30 seconds.

The [Ironclad post](https://play.spacecorps.tech/blog/2026-12-05-ironclad/) and [Wraith post](https://play.spacecorps.tech/blog/2026-12-06-wraith/) cover the ships. The wiki lists the other design abilities and their rules.

## Questions pilots ask

### Do abilities stop me being hit?

No. Shield Surge and Emergency Repair put shield or hull back, and the Afterburner moves you. None blocks damage. The Diminisher of one Wraith design is the exception, as a design ability.

### Can I use an ability in a safe zone?

Shield Surge is refused inside a safe zone's protection, so a misclick does not burn it. The Afterburner works there.

### How do I get a higher rank?

The Engine II and the rank III shields and engines are not sold: you make them in Assembly. The wiki lists the plates, and the [Dark Matter wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Dark-Matter.md) explains the last tier.

## Watch it

[SpaceCorps 2027 Trailer | Free Space MMO (Early Alpha)](https://www.youtube.com/watch?v=Mbr-jYsxyNI)

The [SpaceCorps 2027 story page](https://spacecorps.tech/blog/spacecorps-2027.html) on the main site tells more about the game. The [Space3d engine](https://space3d.dev/) draws the flight scene you see here.

## See it yourself

SpaceCorps 2027 is a cross-platform space MMORPG in Early Access: Windows, macOS and Linux today, with Android and iOS in testing. Download the game from the [play site](https://play.spacecorps.tech/), fit an Engine in your ability slot and try the Afterburner against a fast alien, then tell us on [Discord](https://discord.gg/VjW67tkrTb) how long it lasted. The [blog index](https://play.spacecorps.tech/blog/) lists more features.

## More from the blog

- [SpaceCorps shields: absorbance, recharge, limits](https://play.spacecorps.tech/blog/2026-12-19-shields/)
- [Drones in SpaceCorps 2027: Levels, Slots, Master Drone](https://play.spacecorps.tech/blog/2026-12-08-drones/)
- [SpaceCorps extra slots: cloaks, repair and CPUs](https://play.spacecorps.tech/blog/2026-12-21-extras/)
- [SpaceCorps hull plating: armour that adds hull](https://play.spacecorps.tech/blog/2026-12-20-hull-plating/)
- [SpaceCorps drone formations: 16 shapes, 16 trade-offs](https://play.spacecorps.tech/blog/2026-12-20-formations/)

Play: https://play.spacecorps.tech/ · Discord: https://discord.gg/VjW67tkrTb
