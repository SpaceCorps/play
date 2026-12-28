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
## 0.5.23 · 2026-12-28

[GitHub release](https://github.com/SpaceCorps/play/releases/tag/v0.5.23)

SpaceCorps 2027 0.5.23 gives every ship and alien a more detailed model and DV-1 a new look, where the three bosses now come back much sooner. Redshift gets Deep Void waves, you now fit your Rocket Launchers yourself, and faults with laser beams and turned skies are fixed. Skylab2, a test of planet colonies, opens next to Skylab.

### What's new

**New detail on every ship and alien**
- All ships, their skins and all aliens have more detailed models, with raised plates and patterns. Ship colours and stats are the same.
- The Dormant turrets and the giant excavator have more detail too.
- The Deep Void aliens have new icons.

**DV-1: a new look**
- The Breach, Last Light, the landing pad, the camp, the wrecks and the ridges are rebuilt.
- Crystal, wreck steel, outpost panels and alien shell now have textured surfaces. Last Light stands on tiled basalt.
- The Breach, Lanterns, Blooms and storms each have their own light effect.
- Ships and aliens catch a cooler blue light from the side.
- The moving sky over DV-1 is bluer, with finer clouds. Its violet glow is fainter.
- DV-1 and DV-2 have a new, more detailed far background.
- Sight range, hit areas and where you can fly are the same as before.

**You fit your Rocket Launchers yourself**
- Every ship has one Rocket Launcher slot. The Protosaur and the Ironclads have two. Until now your best launchers filled these slots by themselves. Now you fit them in the Hangar.
- A Rocket Launcher II to V works only while it is in a slot. An empty slot fires like a Rocket Launcher I.
- One launcher sits in one slot, on one ship and one configuration. Config 1 and Config 2 each have their own.
- Drag a launcher to the slot or click it. "Unequip all" takes launchers off too.
- A newly built launcher goes to your inventory, so fit it yourself. Take a launcher off before you use it to build the next level.
- With the update your launchers are fitted for you once: first your active ship (both configurations), then the ships the Transport Cache keeps, then your other ships, best launchers first. No copies are made. **Check your other ships and Config 2.**
- Loadouts you saved before the update leave your launchers as they are. Save them again to include launchers.
- At a wipe, a launcher fitted on a ship that keeps its gear stays fitted, and your 3 best other launchers are kept too.

**Deep Void bosses come back sooner**
- **The Leviathan:** 30 minutes after its death, not 5 hours 20 minutes.
- **The Drowned Flagship:** 30 minutes, not 2 hours 40 minutes.
- **The Listener:** 1 hour, not 16 hours.
- These times are now exact. Before, a boss could come back up to 20% sooner or later.
- The "Comes back in" countdown in the Traveler's Guide now gives the return to within a minute. You see it if you have unlocked "Comes back after".
- A boss that is already waiting when the update arrives waits no longer than its new time.

**Deep Void bosses fight harder near the end**
- **The Listener below half strength:** each laser volley or rocket you fire within its hearing adds 2 Noise, not 1.
- **The Drowned Flagship below a third:** its sides fire every 3.75 seconds, not every 5. Each salvo does 75,000 damage, not 100,000, so the damage over time is the same.
- **The Leviathan below 30%:** it charges every 15 seconds, not 25, and dives every 30 seconds, not 45. The warnings are as long as before.

**Redshift: Deep Void waves**
- Redshift, the endless gate on the home server, now has rounds of 17 waves instead of 10. Waves 1 to 10 are as before, with the Harvester at wave 10. Waves 11 to 17 are Deep Void aliens, with no darkness and no Fear.
- Waves 5, 8, 13 and 16 are elite waves.
- With each new round, aliens have double the hull, shields and damage of the round before, and 50 more attack range. This replaces the 18% added every ten waves.
- Deep Void aliens in Redshift give no pay or drops. They do not count for missions, achievements, hunts, season kills or the Traveler's Guide.
- You can dock after wave 10 and after wave 17 of each round.
- The weekly Ultra Core prizes stay at the same wave numbers, so the later ones are now much harder.
- A run you docked before this update can still be resumed.
- Fixed: the Goombahs that the Harvester calls in Redshift were far too strong.

**Skylab2, a test**
- Choose **Skylab2**, marked TEST, next to Skylab in the menu. With the menu folded or on a narrow screen it is a tab between Skylab and Assembly.
- Fly to planets and found colonies. Build mines and refineries, send cargo to your station by rocket and hold off alien raids. Later you can build at a black hole and a pulsar.
- It has its own progress. Your Skylab does not change, and nothing from Skylab2 goes into your inventory or wallet.
- It is an early test, in English only. Expect changes.

**DV-1: a clearer map**
- Walls are coloured by kind: Lantern Walls amber, wrecks blue, breakable walls pale violet, seals purple.
- The Breach has its own mark, a gold ring with a violet dot. Other fixed lights are gold squares. Fixed lights and burning Lanterns show how far they reach.
- Region names stay inside the map and are easier to read.
- Your ship is now a clear arrow, and the full map opens in front of other windows.

**Davidski's speakers**
- Davidski's ship now carries two speakers at the back. They pulse with the bass of the songs.
- With Reduce Motion on they stay still.

**HDR on phones**
- Android and iOS: on a phone with an HDR screen you can now turn on HDR under Settings › Graphics (Post-Processing on) and set its brightness with the calibration strip. iPhones need iOS 16 or later.
- It is off until you turn it on.

**Fixed: lasers**
- Laser beams could end beside the target. They now end on the ship or alien that is shot, or on its shield.
- A dodged volley now passes closer to the target.

**Fixed: skies when you turn the camera**
- Turning or tilting the camera no longer cuts off parts of the sky, squashes planets into ovals or shows blank blocks and smears.
- When you turn the camera, planets now stay round. They look smaller nearer the middle of the screen, and slide out of view when you turn far or look straight down.
- On screens wider than 16:9, hard picture edges at the sides of the sky now fade.

**Fixed**
- On Android, pressing Back and opening the game again right away could make it quit. It now starts again.

**If you already play**
- Restart the game to update: server and game change together.

## All releases

Each line links the full notes of that release as Markdown (patchnotes/v<version>.md); its HTML page is patchnotes-v<version>.html.

- [0.5.23](https://play.spacecorps.tech/patchnotes/v0.5.23.md) · 2026-12-28 · Gives every ship and alien a more detailed model and DV-1 a new look, where the three bosses now come back much sooner.
- [0.5.22](https://play.spacecorps.tech/patchnotes/v0.5.22.md) · 2026-12-26 · Gives all 18 maps a new, moving sky.
- [0.5.21](https://play.spacecorps.tech/patchnotes/v0.5.21.md) · 2026-12-25 · Opens DV-2 · Event Horizon, a second map in the Deep Void: a small mining map at the edge of a black hole…
- [0.5.20](https://play.spacecorps.tech/patchnotes/v0.5.20.md) · 2026-12-23 · SpaceCorps 2027 0.5.20 is about crafting and the black hole.
- [0.5.19](https://play.spacecorps.tech/patchnotes/v0.5.19.md) · 2026-12-22 · Repairs what 0.5.18 broke on screen.
- [0.5.18](https://play.spacecorps.tech/patchnotes/v0.5.18.md) · 2026-12-21 · A patch on top of 0.5.17.
- [0.5.17](https://play.spacecorps.tech/patchnotes/v0.5.17.md) · 2026-12-17 · A patch on top of 0.5.16: every ship kit ability now has an effect you can see, and a round of balance changes and a new top tier of gear…
- [0.5.16](https://play.spacecorps.tech/patchnotes/v0.5.16.md) · 2026-12-12 · A patch on top of 0.5.15: a Winter Event, a PvP Arena and a new way for pilots and ships to grow.
- [0.5.15](https://play.spacecorps.tech/patchnotes/v0.5.15.md) · 2026-12-05 · A patch on top of 0.5.14.
- [0.5.14](https://play.spacecorps.tech/patchnotes/v0.5.14.md) · 2026-12-01 · A patch on top of 0.5.13.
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
