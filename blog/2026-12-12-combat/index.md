# SpaceCorps Combat: Damage, Crits and Shields Explained

2026-12-12 · combat, gameplay

![A pilot's ship firing red lasers at the Boss Goombah, a purple alien with a red and blue shield ring, with the Target window, a damage number and the hotbar around it](https://play.spacecorps.tech/img/blog/2026-12-12-combat.webp)

SpaceCorps combat is a short chain of rules: your lasers roll a damage number, a critical hit can raise it, the target's shields take a share and the hull takes the rest. The screenshot shows it live: a pilot's ship is firing at the Boss Goombah in sector M-3 of the Alpha world, the Target window shows its hull and shield bars, and a damage number floats off the hit.

This guide follows one volley from your guns to the target, and then back the other way, when an alien fires at you. The reference is the [Combat Mechanics wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Combat.md), and every rule and number below comes from it. SpaceCorps 2027 is in Early Access, so details can still change from patch to patch. The big picture is the usual one for an online role-playing game: [hit points](https://en.wikipedia.org/wiki/Hit_points) go down, and you decide whom to shoot and when to back off.

## How is laser damage calculated in SpaceCorps?

The server adds up the base damage of every laser you carry, including the lasers on your drones, and the laser amplifiers slotted into them. It then rolls a number between 80% and 100% of that total. So two volleys from the same ship are never quite the same, and the number over the target moves around inside a narrow band.

Three things multiply the result after the roll:

- **Ammunition.** The ammo you load has a multiplier of x1 to x4. The [Lasers and Ammo article](https://play.spacecorps.tech/wiki/06-Items/Lasers.md) lists each type.
- **Boosters.** A Laser Damage Booster, for example, adds 10%.
- **Drone formation.** A worn [drone formation](https://play.spacecorps.tech/wiki/03-Mechanics/Formations.md) can multiply the volley once more, and some give a bonus against aliens only.

The volley fires once a second while the target is inside your range. The range is the average of the ranges of all your lasers, one number for the whole ship, so a single long-range laser beside short ones does not stretch your reach.

## What does a critical hit do?

Each volley has a chance to be a critical hit. The chance is the average critical chance of your lasers plus whatever your laser amplifiers add. A critical volley is multiplied by 1.5, and any flat critical damage from amplifiers is added after that.

You can read a critical at a glance. Its number is larger, ends in an exclamation mark and, against an alien or an enemy pilot, is drawn in ice cyan. In the screenshot a cyan "2,349!" sits on the ship: that is a critical volley. The gold or red number beside it, "2,709", is an ordinary hit.

![The same fight from a wider angle: the ship in the middle of the boss's shield ring, an orange explosion and a damage number of 2,794](https://play.spacecorps.tech/img/blog/combat-2.webp)

## Why do I sometimes see "Miss"?

A "Miss" is a direct hit that did no damage, and it has two causes. Your own volley can go wide: the chance of a hit depends on your Laser tech, a [pilot skill](https://play.spacecorps.tech/wiki/03-Mechanics/Pilot-Skills.md), and a missed volley still uses its ammo. Or the target dodged it, through a formation's evasion or the pilot's Evasion skill. Our [pilot skills post](https://play.spacecorps.tech/blog/2026-12-08-pilot-skills/) explains how those skills are trained, and the [Extras article](https://play.spacecorps.tech/wiki/06-Items/Extras.md#laser-optics) describes the Laser Optics that add 2 to 10 points to the chance of hitting.

Other rules shape the numbers you see on screen. Your own numbers always show. The ship under your lock-on circle also shows every hit and heal it receives from any source, so when other pilots shoot your target, you see their damage too, a little smaller and fainter. Hits that land together are added into one number with a count after it.

## How do shields and the hull share a hit?

When a ship takes a hit, its shields take a share and its hull takes the rest. The share is the ship's average absorbance, less the attacker's shield penetration. A shield core with 62% absorbance means that, in a plain hit, 62% goes to the shield and 38% to the hull. If the shield runs too low for its share, the difference passes to the hull, and with the shield empty, all the damage hits the hull.

Aliens have no absorbance stat: their shields take 80% of each hit and their hull the rest. Rockets and the x3 and x4 laser ammo have shield penetration, which comes off the target's absorbance. The [Rockets post](https://play.spacecorps.tech/blog/2026-12-09-rockets/) and the [Shields article](https://play.spacecorps.tech/wiki/03-Mechanics/Shields.md) go into the details.

Two pilot skills sit on your side of the table. Grit takes a share off every hit you take, before the shield and hull divide it. Shield absorption, added in version 0.5.6, adds points to your absorbance. The [patch notes for 0.5.6](https://play.spacecorps.tech/patchnotes-v0.5.6.html) list it.

![A ship firing a green laser at a Goombah Guard, with a Miss and damage numbers over the target and an achievement banner on screen](https://play.spacecorps.tech/img/blog/combat-3.webp)

## How do aliens fight back?

The Goombah and the Seeker never start a fight. A Goombah turns on a pilot who hits it, and lets go 10 seconds after anybody last hit it. The target in the screenshot is a Boss Goombah, and the wiki gives the Goombah an attack range of 800. Our [Goombah post](https://play.spacecorps.tech/blog/2026-12-09-goombah/) covers the alien itself.

An alien keeps fighting the first pilot who shot it, as long as that pilot has hit it in the last 10 seconds and is not in a safe zone, cloaked or dead. That lets one pilot hold an alien while others shoot it. If the first pilot drops out, the alien turns on the next pilot in the order they first shot it. A swarm's boss is paid by the damage each pilot dealt, not by who shot first, which the [Swarms article](https://play.spacecorps.tech/wiki/05-Swarms/Swarms.md) explains.

## Who gets the kill reward?

The pilot whose shot damaged the alien first claims it, and every hit renews the claim. Stop hitting for 10 seconds and the claim lapses, so the next pilot to hit it takes over. When the alien dies, the claim holder gets Credits, Thulium, XP, Honor, the quest kill and the cargo crate. Finishing an alien someone else claimed pays nothing. Pilots in a [group](https://play.spacecorps.tech/wiki/03-Mechanics/Groups.md) share what a claim pays with the group mates who are close and shooting.

## How do I recover after a fight?

Shields regenerate on their own, but only after 15 seconds without taking damage. A Repair Drone mends the hull after 10 quiet seconds: Repair Drone I restores 2% of your maximum hull a second and Repair Drone IV 5%. Only the best one fitted counts. In an ability slot, a Repair Drone becomes the Emergency Repair button, which heals even under fire. A [drone formation](https://play.spacecorps.tech/blog/2026-12-08-drones/) can also give shield back in a fight.

Safe zones are the other way out. A ring around every station and portal makes you immune, once 5 seconds have passed since you were hit and 15 since you fired. Shooting an enemy removes that immunity at once, even if you are standing inside the ring.

## Watch it

The gameplay video below shows general play from an earlier build, not this boss fight.

[SpaceCorps 2027 gameplay video, captured in version 0.4.22](https://spacecorps.tech/blog/media/spacecorps-2027.mp4)

For a real-world cousin of the laser, the US Navy's [solid-state laser test aboard the USS Portland](https://commons.wikimedia.org/wiki/File:USS_Portland_Successful_Solid_State_Laser_Test.webm) is a short video on Wikimedia Commons. The game does not claim to model it.

## Questions pilots ask

### Do my shots cost ammo when they miss?

Yes. A volley that goes wide shows "Miss", does no damage and still uses its ammo.

### Can I take someone else's alien by shooting it?

Not while its claim holds. The first pilot to damage an alien claims the reward, and the claim lapses only after 10 seconds without a hit from that pilot.

### Does the range change with the laser I fit?

Yes, but as an average. The range is the average of all your lasers, so a long-range laser beside short ones does not stretch your reach: a Starfire-III (850) and two Quantum Laser II (700) make 750.

## See it yourself

SpaceCorps 2027 is a cross-platform space MMORPG in Early Access: Windows, macOS and Linux today, with Android and iOS in testing. Download the game from the [play site](https://play.spacecorps.tech/), find a Goombah in a sector near your home base, and watch the numbers over your target as you fire. Tell us on [Discord](https://discord.gg/VjW67tkrTb) what your best volley was. The [blog index](https://play.spacecorps.tech/blog/) lists more features, and the [Space3d engine](https://space3d.dev/) draws every shot.

## More from the blog

- [SpaceCorps Achievements: 50 Goals, Rewards and Titles](https://play.spacecorps.tech/blog/2026-12-13-achievements/)
- [Swarms in SpaceCorps 2027: Bosses and Followers](https://play.spacecorps.tech/blog/2026-12-10-swarms/)
- [Rockets in SpaceCorps 2027: Types, Tiers, Costs](https://play.spacecorps.tech/blog/2026-12-09-rockets/)
- [Goombah Alien Guide: Stats, Behaviour, Loot, Rewards](https://play.spacecorps.tech/blog/2026-12-09-goombah/)
- [Drones in SpaceCorps 2027: Levels, Slots, Master Drone](https://play.spacecorps.tech/blog/2026-12-08-drones/)

Play: https://play.spacecorps.tech/ · Discord: https://discord.gg/VjW67tkrTb
