# Respawn in SpaceCorps: Choose Where You Come Back

2026-12-05 · ui

![The Ship destroyed screen of SpaceCorps 2027 with three respawn choices, At base, At the nearest portal locked with a 2:22 countdown, and On the spot, over a red nebula, a ringed planet and a large white structure with orange stripes](https://play.spacecorps.tech/img/blog/2026-12-05-respawn.webp)

When your ship is destroyed in SpaceCorps 2027, you do not respawn by yourself: a death screen asks where you want to come back, and the choice matters. The screenshot is that screen, with three places to choose from and a lock timer on one of them.

This post explains the three choices, why two of them are locked after use, what protects you for the first seconds, what changes in the Danger Sectors, and what condition your ship comes back in. The reference is the "Dying and Coming Back" section of the [Getting Started wiki article](https://play.spacecorps.tech/wiki/01-General/Getting-Started.md#dying-and-coming-back).

## What happens when my ship is destroyed?

When your hull reaches 0 the ship is destroyed and the death screen asks where you want to come back. You choose with a click or with the keys **1**, **2** and **3**. The choice opens three seconds after the explosion, so a key you were pressing in the fight picks nothing. Since [version 0.4.5](https://play.spacecorps.tech/patchnotes-v0.4.5.html) the ship no longer respawns by itself: you stay on the death screen until you pick a place or dock with Return to Base, and no timer picks for you.

You lose no items. The choice only decides where you appear. Your abilities are ready, you come back uncloaked and out of any EMP window, and you stay in your group.

## What are the three respawn choices?

- **At base**: Key: 1; Where you appear: Your company's base in your world (M-1, T-1 or G-1), inside the station's safe zone, wherever you were destroyed; Locked after use: Never
- **At the nearest portal**: Key: 2; Where you appear: Next to the nearest portal of that sector, 150 to 300 units from it; Locked after use: 3 minutes
- **On the spot**: Key: 3; Where you appear: The place where you were destroyed, in the same sector; Locked after use: 5 minutes

In the screenshot, At base is open ("Your company's base, M-1. Never locked"), the portal choice is greyed out with a padlock and a 2:22 countdown ("Used lately. Locked 3 min after every use"), and On the spot says it is locked for 5 minutes after use. The base is the safe default: it is always open, and it costs nothing.

![A closer look at the Ship destroyed screen of SpaceCorps 2027: At base is open and never locked, At the nearest portal shows a padlock and a 2:30 countdown, and On the spot is locked 5 minutes after use](https://play.spacecorps.tech/img/blog/respawn-2.webp)

## Why are two choices locked?

The lock keeps pilots from using the portal or the spot as a free teleport back into a fight. The details, from the wiki:

- **The lock starts when you respawn with that choice**, not when you die, and it belongs to that choice alone: using the portal does not lock the spot.
- A locked choice is greyed out with a countdown in minutes and seconds, and it opens by itself when the time runs out.
- The locks are kept by the server: logging out and in does not reset them. A new season (the wipe) does.
- A choice the server refuses costs nothing: if it is still locked, or there is no portal in the sector, the lock is not spent and your ship is not moved. You pick again.

The countdown is why the screenshot's portal choice shows 2:22 and the other frames of the same capture show 2:30 to 2:20: it ticks down second by second.

## What protects me when I come back?

Whichever place you pick, your ship cannot be damaged or locked on to for 3 seconds after it comes back, and aliens lose interest in it, so whoever destroyed you cannot destroy you again at once. For the same 3 seconds you cannot attack: a laser or a rocket is refused with a notice, and the HUD shows the seconds left. The text at the bottom of the screen says it: "Every respawn protects you for 3s: nothing can hurt you, and you can't attack."

The protection is the same wherever you appear. It is separate from the safe zone, shown in the screenshot as "Safe zone active" under the Target window, which is the base station's ring where nobody can hurt you.

## What condition does my ship come back in?

Your hull comes back capped: you return with your ship's hull up to 10,000 and an empty shield, whichever place you pick. A Protos, whose hull is 8,000, comes back full. Bigger ships come back with 10,000, from the Kitefin's 24,000 up to the [Ironclad's](https://play.spacecorps.tech/blog/2026-12-05-ironclad/) 500,000. The screen says it at the bottom: "Your ship returns with at most 10,000 hull and no shield." So repair before the next fight, with a Repair Drone or Emergency Repair (see the [Combat](https://play.spacecorps.tech/wiki/03-Mechanics/Combat.md) and [Abilities](https://play.spacecorps.tech/wiki/03-Mechanics/Abilities.md) wiki articles). The shield recharges as usual.

![The upper left of the SpaceCorps 2027 death screen capture: the ship panel, the Target window saying Safe zone active, and the Ship destroyed dialog with its three respawn choices on a red nebula](https://play.spacecorps.tech/img/blog/respawn-3.webp)

## What changes in the Danger Sectors?

If you are destroyed in a Danger Sector (DS-1 to DS-4), in any world, the death screen offers only your base and the nearest portal. On the spot is listed greyed out and says it is not possible there, and asking for it anyway is refused at no cost. That rule arrived in [version 0.5.0](https://play.spacecorps.tech/patchnotes-v0.5.0.html). The portal is that of the Danger Sector you were destroyed in, nearest to where you died. A respawn at the portal is kept outside the hazards too: the black hole's radiation ring, an overheated giant excavator's radiation and the Dormant Swamp's zone are all in Danger Sectors, so none of them can bring you back inside itself. See our [black hole article](https://play.spacecorps.tech/blog/2026-12-04-black-hole/) for the first of those and the [Danger Sectors wiki article](https://play.spacecorps.tech/wiki/01-General/Danger-Sectors.md) for the others.

A note about the screenshot: it is a staged capture of the screen, made with test locks, not a real death. It shows the text "Where you died, in DS-1" on the spot choice while the map behind it is the base sector M-1, and it shows no greying for On the spot. In the game, a death in a Danger Sector greys that choice out, as above.

## How does the galaxy map relate to respawning?

Your choices are tied to the map. The base is the one place that never changes; the portal is the one that is nearest to where you died; and the sector map in the [galaxy map article](https://play.spacecorps.tech/blog/2026-12-05-galaxy-map/) shows which sectors have portals. A sector with one portal uses it, and a sector with no portal, the neutral sectors, greys the portal choice out.

## What if I close the game on the death screen?

"Return to Base" on the death screen brings you back at base, as always, with the same hull. If the game closes before you choose, you revive the ship for free in the [Hangar](https://play.spacecorps.tech/wiki/03-Mechanics/Hangar.md): you are at your base, with the same hull and no shield. A destroyed ship leaves no wreck and no cargo box, since [version 0.4.2](https://play.spacecorps.tech/patchnotes-v0.4.2.html).

Death in a game is a design choice, and games differ in what it costs: some remove the character for good, a mode called [permadeath](https://en.wikipedia.org/wiki/Permadeath), while most let you [respawn](https://en.wikipedia.org/wiki/Spawning_(video_games)). SpaceCorps takes the second road and gives you the choice of where. Standing at a place others know you will respawn invites [spawn camping](https://en.wikipedia.org/wiki/Spawn_camping), which is why the protection and the locks exist.

## Watch it

[SpaceCorps 2027 gameplay video, captured in version 0.4.22](https://spacecorps.tech/blog/media/spacecorps-2027.mp4)

For the game in motion, see the [SpaceCorps 2027 launch post](https://spacecorps.tech/blog/spacecorps-2027.html) and its [short video](https://spacecorps.tech/blog/media/spacecorps-2027.mp4), captured in version 0.4.22. It shows flight, not the death screen.

## Questions pilots ask

### Do I lose items when my ship is destroyed?

No. You lose no items; the choice only decides where you appear. A destroyed ship leaves no wreck and no cargo box.

### Can I respawn on the spot in the middle of the PvP zone?

No. In a Danger Sector the choice is greyed out and refused. Your options there are the base and the nearest portal.

### Does logging out reset the locks?

No. The server keeps the locks through a logout; only the wipe at the end of a season clears them.

## See it yourself

SpaceCorps 2027 is a cross-platform space MMORPG in Early Access: Windows, macOS and Linux today, with Android and iOS in testing. Download the game, learn the keys **1**, **2** and **3**, and see how far you get before you need them. The [blog index](https://play.spacecorps.tech/blog/) lists more features, and the [Space3d engine](https://space3d.dev/) draws the game. Tell us on Discord where you usually come back.

## More from the blog

- [Pilot Skills Guide: The 19-Stat Skill Tree Explained](https://play.spacecorps.tech/blog/2026-12-08-pilot-skills/)
- [The Recipe Book in SpaceCorps 2027: What Every Item Takes](https://play.spacecorps.tech/blog/2026-12-06-recipe-book/)
- [Daily Rewards in SpaceCorps 2027: 29 Gifts, No Streak](https://play.spacecorps.tech/blog/2026-12-06-daily-rewards/)
- [Containers in SpaceCorps 2027: Published Odds, Never Sold](https://play.spacecorps.tech/blog/2026-12-06-containers/)
- [The Auction: How Pilots Trade in SpaceCorps 2027](https://play.spacecorps.tech/blog/2026-12-06-auction/)

Play: https://play.spacecorps.tech/ · Discord: https://discord.gg/VjW67tkrTb
