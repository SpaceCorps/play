---
title: "SpaceCorps 2027 · Patch notes"
description: "Every update of SpaceCorps 2027, newest first: what changed for players in each release."
canonical: "https://play.spacecorps.tech/patchnotes.html"
---

# SpaceCorps 2027 · Patch notes

Every update of SpaceCorps 2027, newest first: each release's summary and what is new for players.
The full text of a release (updating, platforms, first launch, known issues, checksums) is on its GitHub release.

- HTML page: [https://play.spacecorps.tech/patchnotes.html](https://play.spacecorps.tech/patchnotes.html)
- Machine-readable: [patchnotes.json](https://play.spacecorps.tech/patchnotes.json) (version, date, GitHub URL, summary and "What's new" in Markdown)
- Download page: [https://play.spacecorps.tech/](https://play.spacecorps.tech/)

---

<!-- patchnotes:list -->
## 0.5.13 · 2026-11-29

[GitHub release](https://github.com/SpaceCorps/play/releases/tag/v0.5.13)

SpaceCorps 2027 0.5.13 is a patch on top of 0.5.12 that mostly answers what pilots reported in the first day of the Deep Void. The Unwakened shoots back and his guns can be popped; a flare's light holds your Fear from growing; Deep Void 1 holds twice as many aliens and every one of them drops twice the Dark Matter, and now ammo and epic rockets too; the waves that come for the Void Gate's frame have 3.5 times the hull and shield; you can talk in chat while you are dead; a boss's ability no longer cancels your auto-attack; the rocket damage cap is gone; ten Pilot Skills changed; clan dungeon kills count for your missions the way every other kill does; and on Windows a press at the top of the window moves it in flight.

### What's new

**Highlights**
- **The Unwakened shoots back.** A pilot who shoots the Unwakened or one of his three guns is shot by the Unwakened for as long as he keeps shooting, one laser volley a second (40,000 in Alpha, 60,000 in Beta, 80,000 in Gamma, rolled between 80 and 100 %) up to 3,000 units away. He answers the one pilot he is fighting, and nobody who has not shot him or a gun. The guns show their hit-point bar only while you have one targeted, and a gun you destroy blows up like an alien and stays gone until the Unwakened comes back. The volleys are the owner's numbers (40 / 60 / 80 thousand); they are untested on real crews.
- **Flares and Fear.** In a flare's light your Fear stops growing and comes down at half the speed of true light (5 a second against 10). Last Light, a lit Lantern and the Breach are still the only true light: a flare still keeps no alien away.
- **Deep Void 1 is twice as crowded and pays twice the Dark Matter.** Twice as many Slumbering Voids, Deep Masses, Lurkers, Anglers, Revenants, Shades and Void Mites, in the same places (854 aliens instead of 427; the three bosses and the Dormant Swarm's visit are one each, as before). Every alien drops twice the Dark Matter it dropped (a Lurker 4 to 6, an Angler 12 to 24, a boss 80 to 160, a Snuffer 2 at 4 times in 10). Lurkers, Shades, Revenants, Anglers and the three bosses also drop laser ammo and epic rockets now, as the Dormant Swamp's aliens do.
- **The Void Gate's waves are tougher.** The waves that come for the frame while it is built (9 Slumbering Voids and 3 Dormant Sentinels for every two hours of build work) have 3.5 times the hull and shield they had, in every world. The Threshold's own guards are unchanged. A crew of three needs about 14 minutes for a wave in Alpha (about 4 before).
- **Chat when you are dead.** On the death screen you can write in every channel and in private messages, with the same rate limit, content rules and mute as in flight.
- **Missions in clan dungeons.** **First Dungeon** counts the Dungeon Goombahs you destroy (its first step is "Destroy Dungeon Goombah x60" now; a pilot already on the step keeps his count). A kill in a dungeon counts for your missions the way every other kill does: for the pilot or group that dealt at least 5 % of the damage and for group mates within 8,000 units who fired in the last 15 seconds. The Goombahs the Warlord calls count too (they still pay and drop nothing). A pilot the stage already paid today still counts the kills for every mission except the Signals, and a pilot who came in less than two minutes ago counts them too (he is paid nothing for them, as before).
- **A boss's ability no longer cancels your auto-attack.** While a boss cannot be hurt for a moment your shots wait and fire again by themselves: no "The target cannot be hurt right now" message, no need to press attack again.
- **Rocket damage has no ceiling.** The bonuses on one rocket (your drone formation, your ship's own rocket bonus such as the Protosaur's +50 %, a formation's damage to aliens, the ship design's factors) were cut together at x1.59. They multiply in full now, with your Rocket tech on top: a Protosaur under a Ballista fires every rocket at x2.325. The same holds against asteroids, Energetic Walls and the swamp's guns, and the asteroid screen shows the full number. Every source's own maximum is unchanged, and so are the shield slot limit (4 slots, 100/85/70/55 %, then 50 %) and the speed tail (25 %). A price: a N.U.K.E. or a N.I.K.E. fired with a stack of bonuses can destroy what a single formation never could (a Goombah, a fresh Paragon in one hit).
- **Ten Pilot Skills changed.** Heft earns 20 % less XP. Reflex recharges your abilities up to 15 % faster at level 100 (10 % before). Laser tech's hit chance runs from 80 % to 94 % (89 %). Rocket tech earns 25 % more XP. Antimatter's Dark Matter yield tops out at x1.75 (x2). **Shield absorption is now Shields Tech**: it earns twice the XP and adds up to +50 % shield recharge speed. Healing earns twice the XP. Thruster theory's speed bonus tops out at +5 % (10 %) and it takes up to 50 % off a Freeze slow (the Freeze Rocket and the Recon's slow). Science earns half the XP and researches finish up to 25 % faster at level 100. Logistics lets you carry up to twice as many of every rocket at level 100 (it multiplies with the Sealed Backdoor).
- **The window (Windows).** In flight, press on an empty spot of the strip at the top of the window and move the mouse a little to drag the window. A click, a double click or a right click there still steers, fires or turns the camera. **The main menu** now starts at the very top of the window: the page title and your credits line sit in the room the title bar left empty, beside the window buttons (a narrow window falls back to the 0.5.12 layout).

**Changed**
- The Unwakened's guns no longer show a hit-point bar all the time, and a destroyed gun pops with a blast and a sound (a game from before 0.5.13 still shows the bars and has no pop).
- **A flare** no longer leaves your Fear alone: see above.
- **Dungeons.md and Quests.md** (the wiki, 13 languages) say how a dungeon kill counts; **Formations.md and Rockets.md** say the rocket cap is gone; **Deep-Void.md** says what the Unwakened, the flares and the population do.

**Fixed**
- **"First goombah in dungeon do not count"** (and the same for the other missions): three causes in the server. A Dungeon Goombah was never a Goombah for the missions; the stage's daily pay filter was applied to every mission that a dungeon kill feeds and not only to the Signals; and a kill in the first two minutes after a pilot came in counted for no mission. The Goombahs the Warlord calls were never counted either.
- **French wiki pages** spaced three marks with plain spaces (Clans.md, Deep-Void.md); they use the non-breaking space now.

**If you already play**
- Update the game; Home, US East and Singapore go live together. Nothing is taken from your bank, your inventory or your ships; no Credits or Thulium move.
- **Pilot Skills:** your level and your XP stay. Shield absorption has a new name and a new line; the rest are the numbers above. A game from before 0.5.13 shows the old name and a raw name for the new bonuses.
- **Rockets:** your formation and your Rocket tech multiply in full from the update on. Check your ship before you fly into a PvP sector.

## All releases

Each line links the full notes of that release as Markdown (patchnotes/v<version>.md); its HTML page is patchnotes-v<version>.html.

- [0.5.13](https://play.spacecorps.tech/patchnotes/v0.5.13.md) · 2026-11-29 · A patch on top of 0.5.12 that mostly answers what pilots reported in the first day of the Deep Void.
- [0.5.12](https://play.spacecorps.tech/patchnotes/v0.5.12.md) · 2026-11-28 · Adds the Deep Void.
- [0.5.11](https://play.spacecorps.tech/patchnotes/v0.5.11.md) · 2026-11-22 · Adds custom pictures (a profile picture and a banner for a pilot, a logo for a clan) and gives every pilot and every clan a free icon…
- [0.5.10](https://play.spacecorps.tech/patchnotes/v0.5.10.md) · 2026-11-20 · Makes Davidski's Nightmare much harder, gives the clan dungeons a third Phantom's Lance illusion and a lower bar for the reward…
- [0.5.9](https://play.spacecorps.tech/patchnotes/v0.5.9.md) · 2026-11-18 · Brings Davidski's Nightmare, a seventh Galaxy Gate with Evil ships and an ANGRY Evil Davidski.
- [0.5.8](https://play.spacecorps.tech/patchnotes/v0.5.8.md) · 2026-11-17 · The alien tiers and Galaxy Gates update.
- [0.5.7](https://play.spacecorps.tech/patchnotes/v0.5.7.md) · 2026-11-15 · The Forge Sockets and Miyuki update.
- [0.5.6](https://play.spacecorps.tech/patchnotes/v0.5.6.md) · 2026-11-12 · The Pilot Skills and Galaxy Gates window update.
- [0.5.5](https://play.spacecorps.tech/patchnotes/v0.5.5.md) · 2026-11-11 · A quick patch for 0.5.4: the five solo Galaxy Gates can be entered now.
- [0.5.4](https://play.spacecorps.tech/patchnotes/v0.5.4.md) · 2026-11-11 · The balance patch and the first release of the Pilot Skill Tree, the six Galaxy Gates and Mines.
- [0.5.3](https://play.spacecorps.tech/patchnotes/v0.5.3.md) · 2026-11-09 · The patch for the regional servers.
- [0.5.2](https://play.spacecorps.tech/patchnotes/v0.5.2.md) · 2026-11-08 · Rebalances the ships: every base ship has new hull, speed and laser numbers, the thirteen designs follow their ships…
- [0.5.1](https://play.spacecorps.tech/patchnotes/v0.5.1.md) · 2026-11-06 · Reworks the Clan Gates: the maze is the whole map under fog, the party starts together from a shut room…
- [0.5.0](https://play.spacecorps.tech/patchnotes/v0.5.0.md) · 2026-11-04 · The PvE update: clans open Gates, mazes with a Warlord at their end, three boss swarms and the Tesseract mothership roam the sectors…
- [0.4.27](https://play.spacecorps.tech/patchnotes/v0.4.27.md) · 2026-10-30 · Puts two repair ships at every company base, lets every docked Mole mine, shows a pilot's title above their name on the map…
- [0.4.26](https://play.spacecorps.tech/patchnotes/v0.4.26.md) · 2026-10-29 · Rebuilds the Universe Wipe and adds what it pays out: the next wipe keeps every ship, your drones, formations, P.E.T.s and P.E.T.
- [0.4.25](https://play.spacecorps.tech/patchnotes/v0.4.25.md) · 2026-10-22 · The release the first Universe Wipe runs under: the wipe keeps every ship you own and takes your items…
- [0.4.24](https://play.spacecorps.tech/patchnotes/v0.4.24.md) · 2026-10-19 · Sets four drone formations to the numbers players asked for (Shrike, Centurion, Gemini and Stiletto)…
- [0.4.23](https://play.spacecorps.tech/patchnotes/v0.4.23.md) · 2026-10-18 · Redraws the station as floating islands, adds 19 Pilot technologies and the Auto-Rocket CPU…
- [0.4.22](https://play.spacecorps.tech/patchnotes/v0.4.22.md) · 2026-10-15 · Adds Turkish as the 13th language, makes the P.E.T.
- [0.4.21](https://play.spacecorps.tech/patchnotes/v0.4.21.md) · 2026-10-13 · The expeditions and companions update: your Skylab flies out on trips across a map of 150 cells…
- [0.4.20](https://play.spacecorps.tech/patchnotes/v0.4.20.md) · 2026-10-10 · The Ore Bay and the longer sign-in update: ore from a giant excavator can finally be moved into your Skylab…
- [0.4.19](https://play.spacecorps.tech/patchnotes/v0.4.19.md) · 2026-10-10 · The gear and economy update: every thruster gives 15% less, the Engine II and the Adaptive Core II are made in Assembly…
- [0.4.18](https://play.spacecorps.tech/patchnotes/v0.4.18.md) · 2026-10-09 · Fixes the Danger Sector update: the pulsars, the giant excavators and the Dormant Swamp now show when you fly into a Danger Sector through…
- [0.4.17](https://play.spacecorps.tech/patchnotes/v0.4.17.md) · 2026-10-09 · The Danger Sector update: when a season reaches day 11 (the Tech Surge), the machines of a lost civilisation wake up.
- [0.4.16](https://play.spacecorps.tech/patchnotes/v0.4.16.md) · 2026-10-09 · The clans and ships update: clans get a page, posts, a daily bonus and wars that end by consent…
- [0.4.15](https://play.spacecorps.tech/patchnotes/v0.4.15.md) · 2026-10-08 · The Skylab update: when your Core reaches level 10 a bridge builds a second Core with six module seats, and two new modules…
- [0.4.14](https://play.spacecorps.tech/patchnotes/v0.4.14.md) · 2026-10-08 · Adds a research queue of five, an asteroid mission at every level from 1 to 8 and a mark for the missions and Challenges you can accept.
- [0.4.13](https://play.spacecorps.tech/patchnotes/v0.4.13.md) · 2026-10-07 · Lets lasers hurt asteroids, shortens every rocket's recharge to 3 seconds and triples what rocks pay.
- [0.4.12](https://play.spacecorps.tech/patchnotes/v0.4.12.md) · 2026-10-07 · Opens the Auction, where pilots of level 5 and up sell what they earned to each other, and asteroid mining…
- [0.4.11](https://play.spacecorps.tech/patchnotes/v0.4.11.md) · 2026-10-06 · Makes ranks per company, draws the drone formations as shapes round your ship, gives the Group window a new layout…
- [0.4.10](https://play.spacecorps.tech/patchnotes/v0.4.10.md) · 2026-10-05 · Rebuilds the Skylab's numbers and adds 16 drone formations in two new research trees, reworked level missions…
- [0.4.9](https://play.spacecorps.tech/patchnotes/v0.4.9.md) · 2026-10-04 · Adds the Research Centre to the Skylab: from Core level 10 you feed it resources and research technologies…
- [0.4.8](https://play.spacecorps.tech/patchnotes/v0.4.8.md) · 2026-10-03 · Puts three swarms of alien bosses on the map.
- [0.4.7](https://play.spacecorps.tech/patchnotes/v0.4.7.md) · 2026-10-02 · Puts ten missions about your Skylab into Mission Control and gives Solar enough power for the whole station.
- [0.4.6](https://play.spacecorps.tech/patchnotes/v0.4.6.md) · 2026-10-01 · Adds the Ironclad, a crafted tank with the most hull of any ship, and reworks the shields: the best set is 80 percent…
- [0.4.5](https://play.spacecorps.tech/patchnotes/v0.4.5.md) · 2026-10-01 · Lets you choose where to come back when your ship is destroyed, adds a kill feed with funny lines to the Global chat…
- [0.4.4](https://play.spacecorps.tech/patchnotes/v0.4.4.md) · 2026-09-30 · Brings groups of up to five pilots from any company with three chat channels, a rework of the rockets with fixed damage…
- [0.4.3](https://play.spacecorps.tech/patchnotes/v0.4.3.md) · 2026-09-30 · Brings rockets, three active abilities, the Cloaking CPU and the EMP, the Forge…
- [0.4.2](https://play.spacecorps.tech/patchnotes/v0.4.2.md) · 2026-09-29 · Rebalances weapons, ships, Repair Drones and aliens (some setups got weaker, and this page says which), draws critical hits differently…
- [0.4.1](https://play.spacecorps.tech/patchnotes/v0.4.1.md) · 2026-09-28 · Stops the flicker on the login screen and in Skylab, and shows each pilot's clan tag next to their company letter.
- [0.4.0](https://play.spacecorps.tech/patchnotes/v0.4.0.md) · 2026-09-27 · A graphics overhaul.
- [0.3.4](https://play.spacecorps.tech/patchnotes/v0.3.4.md) · 2026-09-27 · Gives every item a real 3D model, with its icon rendered from it.
- [0.3.3](https://play.spacecorps.tech/patchnotes/v0.3.3.md) · 2026-09-27 · Gives every mission a face: each company's officers now hand out its quests.
- [0.3.2](https://play.spacecorps.tech/patchnotes/v0.3.2.md) · 2026-09-27 · Makes text easier to read everywhere: every label, number and button now stands out clearly from what is behind it.
- [0.3.1](https://play.spacecorps.tech/patchnotes/v0.3.1.md) · 2026-09-27 · A small maintenance update: the game runs on the latest version of its engine.
- [0.3.0](https://play.spacecorps.tech/patchnotes/v0.3.0.md) · 2026-09-26 · Splits the galaxy into three separate worlds: Alpha, Beta and Gamma.
- [0.2.3](https://play.spacecorps.tech/patchnotes/v0.2.3.md) · 2026-09-26 · Makes shields, shield cells, thrusters and laser amps work the way the item cards say: your absorbance now decides how much of each hit…
- [0.2.2](https://play.spacecorps.tech/patchnotes/v0.2.2.md) · 2026-09-26 · The first version that arrives through the game's own updater.
- [0.2.1](https://play.spacecorps.tech/patchnotes/v0.2.1.md) · 2026-09-26 · Keeps itself up to date, adds an About screen, and fixes the repair drone.
- [0.2.0](https://play.spacecorps.tech/patchnotes/v0.2.0.md) · 2026-09-26 · Brings new graphics, company pilots flying alongside you, cargo to pick up, a new sound system, and the whole game in ten languages.
- [0.1.0](https://play.spacecorps.tech/patchnotes/v0.1.0.md) · 2026-09-25 · The first public build of SpaceCorps 2027: the SpaceCorps space MMO, rebuilt as a native desktop game.
<!-- /patchnotes:list -->
