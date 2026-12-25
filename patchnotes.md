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
## 0.5.21 · 2026-12-25

[GitHub release](https://github.com/SpaceCorps/play/releases/tag/v0.5.21)

SpaceCorps 2027 0.5.21 opens DV-2 · Event Horizon, a second map in the Deep Void: a small mining map at the edge of a black hole, where asteroids fall all the time. The rocket platform in DS-4 now takes reinforced plates, not ore. The HUD Opacity slider is back. On phones, tabs and the Play button are bigger, the menu can show the names of the pages, and Home has your 3D Skylab. You can upgrade an Organic Scanner I that is in your Loadouts.

### What's new

**DV-2 · Event Horizon** (Deep Void)
- A second map behind DV-1, for mining. It is small and bright: no darkness, no Fear, no aliens, no missions and no stations. Fly in, break what pays, and leave before your hull runs out.
- **The way in.** Complete the mission **The Last Log**, the last one of the Lost Expedition. Then fly to the gate on DV-1, 900 units north of the middle of Last Light. The Void Coordinates open nothing, only the mission counts. Once you have done it, the Galaxy Map shows DV-2 by its name.
- **The way back.** The gate you arrive at takes you back at any time. Return to Base works from anywhere too, but Play then puts your ship back at the same spot in DV-2. If you are destroyed, you wake up at your base.
- **One map for the whole server.** Pilots of Alpha, Beta and Gamma share it. PvP is on everywhere except in the ring of 450 units round the gate. In the ring there is also no pull, no radiation and no asteroid hits, until you fire.
- **The south edge destroys every ship that touches it.** Everything is pulled south: 65 units a second in the far north, 120 at 1,500 units from the edge and 220 at 1,000. A red line on the ground and on the minimap shows your ship's point of no return. A faster ship can go farther south.
- **Radiation burns your hull** everywhere outside the ring, and your shield does not help. A full hull lasts about 7 minutes just outside the ring, 2 minutes at 2,700 units from the edge and 9 seconds at 400.
- **Falling asteroids.** Four fall every second, each for about 37 seconds. Nearly all are grey Cinders, which hold nothing. Four kinds pay: a Quorvium Boulder falls every 30 seconds, a Rich Lode every 40, a Prism Cluster every 50 and an Ancient Husk every 90. Their hull and pay are those of Gamma for everyone.
- With Rivet III rockets, one pilot can break a Quorvium Boulder in time. The other three need a Rocket Launcher or a second pilot.
- An asteroid that hits your ship takes 20% of your maximum hull, from your shield first, and pays nobody. Chunks and crates drift south too and are lost at the edge.

**DS-4: the rocket platform (MLRS)**
- **It takes reinforced plates now, not ore.** Load a rocket with 10 Orvium Reinforced Plates and you get 1 Velkonite Reinforced Plate, or with 10 Velkonite Reinforced Plates and you get 1 Orvium Reinforced Plate. The Forgery in your Skylab makes both. A rocket that hits a ship or misfires loses its plates.
- The price of a salvo, the reload time and the Dark Matter do not change.
- If the platform is busy, your press is tried again before you read "MLRS busy. Try again." A salvo that is refused costs nothing.
- The answer to your press now shows as a message on your screen, also when the chat is closed. What your rockets bring back is told in the chat.
- **Update before you use it.** A 0.5.20 game still says Orvium and Velkonite, but the platform takes the reinforced plates.

**Clan Warden levels**
- A clan officer now picks the Warden's level, 1 to 10, when summoning it (Clan > Operations, from flight). Compare the levels there first. Levels 11 and 12 stay locked.
- **The Warden is hard now, on purpose.** Bring end-game gear: without it even level 1 will likely beat you. Level 1 has about 25 million hull and shield together, level 10 about 265 million, and more with over 15 pilots, up to double with 40.
- Five pilots of your clan must be outside the safe zones on the Warden's map to call it, and again when it arms, or it leaves and that summon is used up. It withdraws 15 minutes after it arms.
- **The pay and the loot of the kill follow the level:** 1 to 3 pay like a Warden I, 4 to 6 like a Warden II, 7 to 10 like a Warden III, whatever your clan's tier. Clan points and the line's own reward do not change. **Update first:** a 0.5.20 game cannot summon the Warden any more.

**Assembly**
- **Organic Scanner II** is now an upgrade of your Organic Scanner I, like the Rocket Launchers and the Laser Optics. You can upgrade a Scanner I that is in your Loadouts: the game asks once, and your Loadouts get the Scanner II when you collect it.
- You make Scanner II one at a time. As with every upgrade, the double craft chance of Fabrication does not count for it.
- **An Auto-craft for Organic Scanner II stops working,** and the game does not tell you. You can remove the rule.
- An item with a padlock no longer counts in a recipe, and the card tells you to take the padlock off. Drones with a padlock are never offered for a Master Drone or an Abyssal Drone.

**HUD Opacity** (Settings > Interface)
- The slider is back, from 0% to 100%. It fades the backgrounds of the flight windows, the map and the overlays, so you see more of space.
- Text, icons and bars never fade. The hotbar, the toolbars, buttons, warnings, menus, Settings, Mission Control and the Season Pass stay solid.
- Below about 35%, a window fills in while your pointer is over it. The chat also fills in while you type.
- It starts at 100%, which looks as before. **If you saved a lower value before 0.5.14, it counts again,** so your windows can be see-through after the update. Set the slider to 100% to make them solid.

**Phones**
- **Bigger to touch:** the tabs of the pages, the switches inside them, Play, Launch and Log In. Tabs and Play share one row at the top, and the open tab is always in view.
- **The menu opens.** A new button at the top of the icon bar shows the list with the names of the pages. A dot on it tells you that something is waiting.
- **Home shows your Skylab in 3D,** with the launch and the way home, and a big Play button. Tap to skip the show.
- **No empty strip beside the camera.** The background runs to the edge of the screen, and in flight so do the rocket warning, the N.U.K.E. flash, radiation and the darkness of the Deep Void. Damage numbers stand on their ships.
- **Android:** at the station, a swipe from the edge of the screen now goes back. When nothing is left to close, the game asks: Log out, Quit or Stay. In flight nothing changes. On an iPhone, Sign out is in the menu.

**US East and Singapore servers**
- A finished Winter mission or Void contract now says **Claim at your station**, with a Return to Base button. Return to base, press Play, choose Helsinki and claim it in Mission Control there. Your reward waits for you.
- The Winter Event ends on 28 December at 12:00 UTC. If you have not claimed a finished Winter mission by then, the game pays it to you.

**Mods**
- Flight displays that hide the top toolbar now have a **Return to Base** button at the top right. It works like the normal one. This is for Ice Vector, Solar Relay, Mint Circuit, Orbit, Pulse, Pink Kitty, Monochrome and Vector, on computers.

**Clearer texts** (no number changes)
- **Absorber T:** the +5.6% on its card is a share of your shields' own absorbance. On a 50% shield it is +2.8 points. The old text did not say that it is a share.
- **Flux Cell and Regen Coil:** the texts now tell you how far several of one kind count together: in full up to 20% of your ship's own base value, and for at most 30%.
- The help card of the Production Queue explains Crafting Queue II and III. The wiki's Dark Matter page now counts Crafting Queue III too: 156 technologies need 6,834 Dark Matter in all.
- The wiki describes DV-2 and the MLRS in all 13 languages.

**Fixed**
- When our staff hide a pilot's name, "Hidden pilot" now also shows in replays, the list of live matches, the Arena lobby, invitations and Arcade rooms.
- A hotbar key with Ctrl, Alt and Shift together stays readable.
- Recipe texts, names in the group list and distances fit their space better, also in languages with wide letters.
- When a Lantern lights up around a creature of the Deep Void, the creature keeps moving out of the light.
- The game's log file on computers now notes how a run ended. That helps us find a crash when you send us the file.

**If you already play**
- Update: server and game change together. No change in this release takes an item from you.
- DV-2 needs this update, on every device you play on.

## All releases

Each line links the full notes of that release as Markdown (patchnotes/v<version>.md); its HTML page is patchnotes-v<version>.html.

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
