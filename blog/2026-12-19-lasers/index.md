# SpaceCorps lasers and ammo: how a shot is built

2026-12-19 · combat, items

![A grey Paragon ship seen from above firing blue and green laser beams at a blue alien ship with an orange explosion, with a red alien ship in the foreground](https://play.spacecorps.tech/img/blog/2026-12-19-lasers.webp)

SpaceCorps lasers are the main way to deal damage, and a single shot is built from four choices: the laser, the amps in its slots, the ammo and your pilot skill. The screenshot is a live frame in flight: a Paragon firing blue and green laser beams at a blue alien ship that is bursting into flames, while a red alien ship passes close in the foreground.

The numbers below come from the [Lasers and Ammo wiki article](https://play.spacecorps.tech/wiki/06-Items/Lasers.md) and the [patch notes of version 0.5.6](https://play.spacecorps.tech/patchnotes-v0.5.6.html). SpaceCorps 2027 is in Early Access, so balance can still move.

## Which lasers are there?

Five, in a chain. Equip them on the ship's weapon slots or inside drones. The wiki lists base damage, critical chance, range and amp slots:

- Quantum Laser I: 60 damage, 1% critical, range 600, 1 amp slot, 8,000 Credits.
- Quantum Laser II: 70 damage, 1% critical, range 700, 2 amp slots, 80,000 Credits.
- Quantum Laser III: 85 damage, 10% critical, range 800, 3 amp slots, craftable only.
- Starfire-III: 140 damage, 15% critical, range 850, 3 amp slots, craftable only.
- Helios Beam: 160 damage, 20% critical, range 900, 4 amp slots, craftable only.

These are the laser's own figures, before your skills. The [combat post](https://play.spacecorps.tech/blog/2026-12-12-combat/) shows how a volley is rolled against a target, and the [Combat wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Combat.md) has the rest.

## What range does my ship fire at?

The average of its lasers. The wiki's example: a Starfire-III beside two Quantum Laser IIs gives a ship range of 750, not 850. Lasers in your drones count in the average, and every laser fires once the target is inside that distance. Fit lasers that are alike and nothing changes. With no laser, the Hangar shows no range and the lasers cannot fire, but [rockets](https://play.spacecorps.tech/wiki/06-Items/Rockets.md) still can, each with its own range.

Lasers also hurt asteroids, but only at 5% of what a volley does to a ship. The [Asteroid Mining article](https://play.spacecorps.tech/wiki/03-Mechanics/Asteroid-Mining.md) says rockets are the tool for breaking them.

![A Paragon firing a green laser at a blue alien ship wrapped in a blue ring](https://play.spacecorps.tech/img/blog/2026-12-19-lasers-2.webp)

## How do I get the top three lasers?

You make them in Assembly, each out of the laser below it. A Quantum Laser II from the Shop becomes a Quantum Laser III, which becomes a Starfire-III, which becomes a Helios Beam. The Quantum Laser III is no longer sold, though a pilot who already owns one keeps it.

- Quantum Laser III: 1 minute, 1 Quantum Laser II, 10 Ship Fragments, 3 Velkonite Reinforced Plates and 1,500 Thulium.
- Starfire-III: 1 minute, 1 Quantum Laser III, 15 Ship Fragments, 8 Velkonite Reinforced Plates, 1 Reinforced Hull Plate, 1,500 Thulium and 100,000 Credits.
- Helios Beam: 3 minutes, a Starfire-III, 50 Cataclysite, 2 Power Cores, 18 Orvium Reinforced Plates, 4 Dark Matter Plates, 1 Ancient Control Unit, 4 Reinforced Hull Plates and 2,000 Thulium.

The plates come from your [Skylab](https://play.spacecorps.tech/wiki/03-Mechanics/Skylab.md) Forgery and the ore from its collectors, and the Dark Matter Plates are explained in the [Dark Matter article](https://play.spacecorps.tech/wiki/03-Mechanics/Dark-Matter.md). The Helios Beam is the long one: the wiki puts its 18 Orvium plates at about 4 days of mining from a level 5 Orvium Collector. Each upgrade keeps the enchant tier and the buffs of the laser it uses up, so a Godly Quantum Laser II makes a Godly Quantum Laser III. See the [Skylab post](https://play.spacecorps.tech/blog/2026-12-05-skylab/) for the station itself.

## What do amps do?

Amps fit into a laser's slots and come in three families of four tiers:

- **Damage Amp**: adds flat damage. Tier I gives +10, tier IV +38.
- **Crit Amp**: adds critical chance and flat critical damage, plus a little flat damage. Tier I gives +15% critical chance, tier IV +30%.
- **Penetration Amp**: adds no damage but takes points off your target's absorbance. +5% at tier I up to +20% at tier IV.

Only the first tier of each family is sold in the Shop. The others are made in Assembly out of the tier below, once you have researched them in the [Research Centre](https://play.spacecorps.tech/wiki/03-Mechanics/Research.md). A laser's critical chance stops at 100%, so three Crit Amp IV on a Helios Beam waste ten points. From tier II up, the wiki says a Crit Amp beats a Damage Amp in every slot.

## What does ammo change?

Ammo multiplies the damage of each volley. The wiki's table:

- Standard Battery: x1.0, 5 Credits a unit.
- Advanced Plasma: x2.0, 0.5 Thulium.
- Ultra Core: x3.0, 5% shield penetration.
- Experimental Fusion Core: x4.0, 10% shield penetration, craftable only.
- Antimatter Battery I and II: x2.0 and x3.0, both with 20% penetration.

There are also special kinds. The Siphon Battery does x1 damage to the target's shield alone and adds the same amount to yours, and it can never destroy anything. Dark Matter Ammo I draws a random multiplier of 1.5x to 5x for every volley, 3.25x on average, and Dark Matter Ammo II is x6.0 with a volley every 1.5 seconds. Choose ammo on the hotbar's ammo picker.

![An explosion on a blue alien ship as green plasma bolts fly between it and the Paragon](https://play.spacecorps.tech/img/blog/2026-12-19-lasers-3.webp)

## How do lasers meet shields?

Penetration is what decides it. The share your target's shields take is its absorbance less your penetration, and the hull takes the rest. The [shields post](https://play.spacecorps.tech/blog/2026-12-19-shields/) explains the defender's side, and the [Shield Mechanics article](https://play.spacecorps.tech/wiki/03-Mechanics/Shields.md) has the formula. The wiki's example: against a ship at 91% absorbance, the x4 ammo's 10% leaves the shields 81% of the hit and the hull 19%, and the Antimatter ammo's 20% leaves them 71% and 29%.

Aliens have no absorbance stat to speak of: their shields take 80% of a hit, and penetration comes off that too. Penetration matters most against ships whose hull is small next to their shield.

## What else raises my damage?

Three things sit around the laser:

- **Pilot skill.** Laser tech raises damage with every level. At level 1 a laser does less than the item pages list, so the figures above are the item's own. The [pilot skills post](https://play.spacecorps.tech/blog/2026-12-08-pilot-skills/) covers training.
- **Boosters.** The Laser Damage Booster I and II are timed boosters, +10% laser damage for 10 hours, with nothing to fit. See [Boosters](https://play.spacecorps.tech/wiki/06-Items/Boosters.md).
- **Laser Optics.** New in 0.5.6, five craftable Extras that add 2 to 10 points to your laser hit chance. Only the best one fitted counts, and it costs an [Extras](https://play.spacecorps.tech/wiki/06-Items/Extras.md) slot.

The [Forge](https://play.spacecorps.tech/blog/2026-12-05-forge/) can also roll buffs on lasers and amps, for example range, which counts on its own laser before the average is taken. The word laser itself is short for [light amplification by stimulated emission of radiation](https://en.wikipedia.org/wiki/Laser). The game's weapons are closer to the [directed-energy weapons](https://en.wikipedia.org/wiki/Directed-energy_weapon) of science fiction, and the [Space3d engine](https://space3d.dev/) draws the beams.

## Watch it

[SpaceCorps 2027 gameplay video, captured in version 0.4.22](https://spacecorps.tech/blog/media/spacecorps-2027.mp4)

The [SpaceCorps 2027 story page](https://spacecorps.tech/blog/spacecorps-2027.html) on the main site tells more about the game.

## Questions pilots ask

### Which laser should I buy first?

The Shop sells the Quantum Laser I (8,000 Credits) and II (80,000 Credits). The II has 70 damage and two amp slots, and it is also the starting point of the whole crafting chain.

### Which amp family is best?

It depends on the target. The wiki says a Crit Amp beats a Damage Amp from tier II up, on every laser. A Penetration Amp adds no damage, so it pays when the target's shields would otherwise take most of your hit.

### Do lasers need ammo?

Yes. Every volley spends one battery per laser. The Standard Battery is the cheapest at 5 Credits a unit, and better ammo multiplies the damage.

## See it yourself

SpaceCorps 2027 is a cross-platform space MMORPG in Early Access: Windows, macOS and Linux today, with Android and iOS in testing. Download the game from the [play site](https://play.spacecorps.tech/), open the Hangar and compare two laser fits, then tell us on [Discord](https://discord.gg/VjW67tkrTb) what you found. The [blog index](https://play.spacecorps.tech/blog/) lists more features.

## More from the blog

- [SpaceCorps hull plating: armour that adds hull](https://play.spacecorps.tech/blog/2026-12-20-hull-plating/)
- [SpaceCorps drone formations: 16 shapes, 16 trade-offs](https://play.spacecorps.tech/blog/2026-12-20-formations/)
- [SpaceCorps shields: absorbance, recharge, limits](https://play.spacecorps.tech/blog/2026-12-19-shields/)
- [SpaceCorps Hangar inventory and equipment slots](https://play.spacecorps.tech/blog/2026-12-18-inventory/)
- [SpaceCorps Combat: Damage, Crits and Shields Explained](https://play.spacecorps.tech/blog/2026-12-12-combat/)

Play: https://play.spacecorps.tech/ · Discord: https://discord.gg/VjW67tkrTb
