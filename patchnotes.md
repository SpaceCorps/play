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
## 0.5.20 · 2026-12-23

[GitHub release](https://github.com/SpaceCorps/play/releases/tag/v0.5.20)

SpaceCorps 2027 0.5.20 is about crafting and the black hole. You can run up to three crafting jobs at once, save Auto-crafts that start a batch when an item runs low, also while you are away, and use a rocket platform in DS-4 that turns Orvium into Velkonite and back. The Arena, Mods, the in-flight settings and the Shop's ship designs have new screens, each Galaxy Gate has its own 3D frame, Arena matches can be browsed and watched again, and you can sell five times as much a day at the Auction.

### What's new

**Crafting queues** (Skylab > Research > Resources)
- **Crafting Queue II** costs 250,000 Thulium and lets two jobs run at once. **Crafting Queue III** needs Queue II, costs 500,000 Thulium and 5,000 Dark Matter, and lets three run. Each takes 1 hour of research at base speed and 3,600 science.
- All queues share one waiting list. The next job starts in the first free queue, also while you are offline. If the research of a queue ends while you are away, that queue opens when you next open Assembly or Research. The limits stay: 100 jobs in all, 25 copies in a batch.
- With two or three queues, a **Forger's Seal** moves every running job forward, by up to 30 minutes.
- Both technologies stay through a wipe.

**Auto-crafts** (Assembly > Auto-crafts)
- Save a rule: when an item falls below a number, craft a batch of 1 to 25 copies, and keep at least so much of each material, Credits and Thulium. A rule costs nothing, each batch costs its normal price. It works with one queue too. One rule per recipe.
- The server checks every 30 seconds, also while you are offline. A rule waits if you lack the research, a place in the queue or the supplies, if the batch is more than you can carry (rockets, mines and Energetic Walls have a limit), or if the same item is already in the queue or waiting for Collect. Then nothing is paid.
- Only loose stock counts, not what is fitted or in the Transport Cache. Boosters are never in stock, because they add hours, so a rule for a booster starts a new batch after every Collect.
- You collect the finished batch yourself. Until you do, the rule makes no new one. Rules do not run while you fly on the US East or Singapore server.
- Ships, Extra Slots CPUs and upgrades cannot be automated.
- **Set the Keep numbers.** They start at 0, and then a rule may spend all you have of what the recipe asks for. Rules also stay after a wipe. Pause or Remove stops them.

**DS-4: the rocket platform (MLRS)**
- A fixed platform stands 4,800 units south of the black hole in DS-4, with a blue triangle on the minimap. Fly within 600 units, not cloaked, and click its label.
- One press fires **ten N.I.K.E. rockets** at the black hole in 1.35 seconds. It costs 10 N.I.K.E. rockets, 1 Power Core and half an Ancient Control Unit. The other half stays loaded for your next salvo until the wipe. You can fire again after 5 seconds.
- Each rocket that reaches the hole makes 1 to 3 Dark Matter as before, so about 20 for a full salvo. It still lies in crates near the hole. DS-4 holds 52 of these crates at most and a new one removes the oldest, so collect before your third salvo.
- **Ore conversion.** Load a rocket with 10 Orvium and you get 1 Velkonite, or with 10 Velkonite and you get 1 Orvium. You choose how many of the ten carry which ore, and the result goes straight to your inventory. A rocket that hits a ship or misfires loses its ore.
- DS-4 is a PvP sector. A ship between the platform and the hole is hit like by any N.I.K.E., 67,500 to 75,000 a rocket before bonuses.
- In the last days before a wipe the black hole grows. Its radiation reaches the platform about 60 hours before the wipe, and its pull about 36 hours before.

**Galaxy Gates**
- Chrono, Alpha, Beta, Gamma, Delta, Omega and Nightmare each have their own 3D frame and light. In the Materializer it starts as a dim blueprint and lights up part by part as you collect.
- The finished frame stands around your solo gate's portal on your home map. Parts, prices, chances and rewards do not change.

**Arena** (in the computer game)
- **Replays.** Arena > History now lists **My matches** and **Public matches**, 20 a page, by mode, with the replay code and Watch. A tournament has a Replays button with all its games, or only yours. You watch at the station, not in flight.
- **New Overview.** Training and Competitive stand side by side on a wide window. Training shows the team size, the opponents and the map before you start.
- **Arcade** has its own tab, and on a wide window a picture of the teams for each mode.
- While you search for a ranked match, the other Arena tabs show how long you have searched, with a Cancel search button.
- **In a match:** when two teams fight, the clock stands in the middle between the two scores, each in a box of its team's colour, and it changes colour in the last 5 seconds. In the list of pilots, a bar under each team's name shows how many are ready or alive. The result marks each round won, lost or drawn.

**Mods** (Settings > Mods)
- Mods have their own tab, at the station and in flight. They were inside Interface before.
- Mods are picture cards now. Click one for its full description, its pictures and Subscribe, without leaving the game.
- **Two new free themes:** Pink Kitty, with a hand-drawn kitten, and Monochrome, in greys. Each brings its own Home page and flight display. Each also tints the menus, the minimap and the names over ships, so red, green and blue marks lose their colours there. Ships and space keep their colours. On a phone only the tint applies.
- **The seven older SpaceCorps mods are rebuilt.** Ice Vector, Solar Relay and Mint Circuit used to add small meters. Now they replace the flight display. The hotbar stays, but the top toolbar is gone, and Return to Base with it: press Default UI to get it back. Layouts apply on computers only, as in 0.5.19, so on a phone these three now change nothing.
- **To go back:** Default UI at the bottom right, or Ctrl+Shift+F12. Both last until you restart the game or sign in again. Unsubscribe turns a mod off for good, and on a phone it is the only way.

**In-flight settings**
- The window is wider, with its pages in a list on the left, or in a menu at the top on a small screen. Keyboard and Controller are separate pages.
- **Controller:** a drawing of a controller shows what each button does. Click a button or its action, then the new button, on the drawing or on your controller. The two actions swap. It also works with the mouse alone. 14 buttons can be changed.
- Resetting the keyboard here no longer resets the controller. Your own keys and buttons are kept.

**Season timeline** (Season > Multiverse)
- Your seasons are one line, joined by black holes. Click a black hole, or use the arrow buttons, the mouse wheel or a swipe, to glide to another season. Each past season shows the world you played in.

**Market**
- **Ship designs are ship cards.** All 14 designs have their own card in the Shop, right after their base ship, with the model, the abilities, the hull, the speed and the laser slots. The Designs button is gone.
- Click a design to see its base ship, its price in Thulium, the abilities it gains and loses, and its hull, speed and slots before and after. Designs are still made in Assembly, and their prices do not change.
- **Auction: sell five times as much.** The 24-hour selling limit is five times the old one, for listings and for filling buy orders. One listing can be worth up to the new limit too. The limits for buying do not change.

| Level | Sell in 24 h, Credits | Before | Sell in 24 h, Thulium | Before |
|---|---|---|---|---|
| 5 | 90,000,000 | 18,000,000 | 450,000 | 90,000 |
| 6 | 120,000,000 | 24,000,000 | 600,000 | 120,000 |
| 7 | 150,000,000 | 30,000,000 | 750,000 | 150,000 |
| 8 | 170,000,000 | 34,000,000 | 850,000 | 170,000 |
| 9 | 200,000,000 | 40,000,000 | 1,000,000 | 200,000 |
| 10 to 12 | 300,000,000 | 60,000,000 | 1,500,000 | 300,000 |
| 13 and up | 400,000,000 | 80,000,000 | 2,000,000 | 400,000 |

- One buyer can still pay one seller at most 32,000,000 Credits and 160,000 Thulium in 24 hours, so you need several buyers to use the whole limit. Slots, deposit and the 5% tax stay the same.
- **Laser Optics** I to VI each have their own picture.

**Winter Snowmen**
- Snowmen have their own model that moves in a fight, and they are tougher. They still leave you alone until you shoot, but **one hit brings the whole swarm**. A full swarm destroys a starter ship at once, so bring a strong ship or a group.
- They always drop cargo now, and the cargo is the same in every world. The other values are before each world's multiplier:

| Alien | Hull and shield together | Credits | Thulium | XP | Honor | Cargo |
|---|---|---|---|---|---|---|
| Snowman | 12,800 | 3,000 | 12 | 300 | 6 | 8 to 16 Advanced Plasma, 25% chance of 1 or 2 Daraxium |
| Great Snowman | 128,000 | 60,000 | 300 | 12,000 | 96 | 2 to 4 Ship Fragments, 6 to 12 Daraxium, 100 to 200 Advanced Plasma, 10 to 20 Ultra Cores |

**Shields in your aura's colour**
- If you wear an aura, your ship's shield takes its colour and pattern, in flight, in the Hangar and in the Wardrobe. This is only a look. A low shield still turns violet, and an absorbance above 100% still has a gold edge.

**Fixed**
- **Traveler's Guide:** opening the Tesseract or Boss Crystalys while you were in the Deep Void disconnected you.
- **Phones:** the Nearest button is on again by default. You can turn it off in the settings. Attack with nothing selected no longer picks a Snowman.

**If you already play**
- Update: server and game change together. No change in this release takes an item from you.
- **Update before you research a crafting queue.** A 0.5.19 game does not show its price in Thulium.
- **Public matches:** every finished Competitive, Arcade and tournament match can now be found by every signed-in pilot, with the pilots' names, also those played before this update. Until now a pilot needed the replay code, except for tournament games, which the bracket already opened. Training matches are never listed for others.
- **Archivist** asks for 250 technologies (248 before), because the two crafting queues count.

## All releases

Each line links the full notes of that release as Markdown (patchnotes/v<version>.md); its HTML page is patchnotes-v<version>.html.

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
