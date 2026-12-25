# The Black Hole

In the exact middle of Danger Sector 4 (`DS-4`, the centre of the PvP zone), a black hole hangs in the dark. It is the same in every world (Alpha, Beta and Gamma), on every day of the season, the Peace Protocol included. It takes what comes too close, and it gives back one thing: [Dark Matter](#dark-matter), for a N.I.K.E. rocket fired into it. For the whole path, from the research to the plate, see [Dark Matter and Dark Matter Plates](/wiki/03-Mechanics/Dark-Matter.md). In the last 72 hours before each season's [Universe Wipe](/wiki/03-Mechanics/Wipe-Timeline.md) it grows to 1.8 times its size ([Growing Before the Wipe](#growing-before-the-wipe)); everything else on this page is its normal size.

During the Winter event the black hole is drawn as a giant snowball. Only its picture changes: the pull, the radiation, the rings, the warnings and the point of no return are the black hole's own, exactly as described on this page.

`DV-2` in the Deep Void has a black hole of its own: the whole south edge of that map is an event horizon. It pulls and burns as this one does, but it does not grow before the wipe and makes no Dark Matter. See [DV-2, Event Horizon](/wiki/03-Mechanics/Deep-Void.md#dv-2-event-horizon).

![A Wraith approaches the black hole from 3,500 units: the radiation and pull rings lie around it like a gravity well](../img/wiki-img/shots/black-hole-approach.jpg)
![Looking down on the black hole from 1,300 units: the shadow, the photon ring and the spiral of the accretion disk, with the starfield bent around it](../img/wiki-img/shots/black-hole-closeup.jpg)

## The Rings

Distances are from the centre of the sector, in map units. The sector is 32,000 by 18,000 units.

| Ring | Distance | What happens |
| :--- | ---: | :--- |
| **Radiation** | 4,000 | Your hull takes damage every second, a share of its maximum hull. The closer, the more. |
| **Pull** | 3,000 | The black hole pulls your ship toward the centre, harder the closer you are. A ship that is not flying is carried. |
| **Point of no return** | about 800 to 2,600 | Where the pull equals your ship's speed. Inside it, even at full power, you are drawn in. It depends on your speed. |
| **Event horizon** | 300 | Any ship that reaches it is destroyed at once, whatever its hull and shield. |

The portals of Danger Sector 4 and the lanes between them all pass well outside the radiation, so you never meet it by accident on the way through (but for the last days of a season, see [Growing Before the Wipe](#growing-before-the-wipe)). From season day 11 the same sector also holds the [Dormant Swamp](/wiki/03-Mechanics/Dormant-Swamp.md), in its top-left corner, far from the hole; the aliens there never come into the hole's rings.

## Growing Before the Wipe

The black hole is not the same size all season. In the last **72 hours** before the [Universe Wipe](/wiki/03-Mechanics/Wipe-Timeline.md) it starts to grow, a little every second, and from **24 hours** before the wipe until it happens it is **1.8 times** its size. That means every length of it: the event horizon, the pull and the radiation are 1.8 times as far from the centre, and so is the ring the server steers you round. The picture, the rings on the maps and the sounds grow with it.

| | Normal | 48 hours before (1.4 times) | From 24 hours before (1.8 times) |
| :--- | ---: | ---: | ---: |
| **Event horizon** | 300 | 420 | 540 |
| **Pull** | 3,000 | 4,200 | 5,400 |
| **Radiation** | 4,000 | 5,600 | 7,200 |
| **Steering ring** | 4,200 | 5,880 | 7,560 |

What does not change is how hard it is at the same share of the way in: a ship 3,600 units from the centre, with the hole at 1.8 times, feels what a ship 2,000 units out feels on a normal day (a pull of 96 units a second and 2 % of its hull a second). The grown hole is not stronger, it is wider, and a ship needs 1.8 times as long to cross it. The point of no return of every ship lies 1.8 times as far out. All the distances on this page are the normal size: multiply them by the hole's size to read the grown hole.

- **How you see it.** For the last 72 hours Home has a card, and the flight view a label over the black hole, that count down to the wipe ("Universe Wipe in 1d 05:12:33") and say how many times its size the hole is now; in the last five minutes the wipe's own countdown takes over. The minimap's tooltip names the rings of the size the hole has now.
- **When.** The size depends only on the season's clock, so it is the same in every world. While an admin holds the season on a day nothing is scheduled and the hole stays at its normal size; when the season day is moved, the hole follows at once; the next season starts with a normal hole.
- **The portals.** The two portals in the corners of `DS-4`, 17,000 units from the centre, and the portal at the top, 8,000 units from the centre, stay outside even the grown radiation (7,200) and steering ring (7,560). The lane from the top portal to a corner portal comes within 5,472 units of the centre and is inside the radiation from about 50 hours before the wipe; the one between the two corner portals (8,000 units at its nearest) stays clear.
- **The rest of the sector.** Aliens never hunt, roam or appear inside the steering ring, so they are driven out ahead of it, and nothing is laid down inside it; at 1.8 times it covers about a third of the sector. A pilot who leaves the game inside the grown radiation, outside the pull, comes back on the nearest free place of the map, outside the ring. An alien that the horizon or the radiation reaches is destroyed, like a ship, except that the radiation's share of an alien is taken of at most 1,000,000 of its hull points, so a boss (the Delta Crystalys, the Tesseract) loses what a ship of 1,000,000 hull points would lose, no more and never nothing (the pull and the horizon take it as they take any alien). A move order that would cross the ring is steered round it; an order that ends inside the ring is flown as given.

## Radiation

The damage is a **percentage of your ship's maximum hull** every second, and it comes **straight out of the hull**: your shield does not soak it. So every ship class lasts exactly as long at a given distance: a Protos and a Wraith at 2,000 units both burn through a full hull in 50 seconds.

| Distance | Damage a second | A full ship lasts |
| ---: | ---: | ---: |
| 4,000 | 0.3 % | 333 s |
| 3,500 | 0.55 % | 182 s |
| 3,000 | 0.8 % | 125 s |
| 2,000 | 2 % | 50 s |
| 1,200 | 5 % | 20 s |
| 700 | 11 % | 9 s |
| 300 | 24 % | 4 s |

Between two rows the damage rises in a straight line. In hull points a second, for the stock builds:

| Ship | Max hull | At 3,500 | At 3,000 | At 2,000 | At 1,200 | At 700 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Protos | 8,000 | 44 | 64 | 160 | 400 | 880 |
| Kitefin | 24,000 | 132 | 192 | 480 | 1,200 | 2,640 |
| Ostirion | 64,000 | 352 | 512 | 1,280 | 3,200 | 7,040 |
| Nomad | 111,000 | 611 | 888 | 2,220 | 5,550 | 12,210 |
| Paragon | 128,000 | 704 | 1,024 | 2,560 | 6,400 | 14,080 |
| Storm | 180,000 | 990 | 1,440 | 3,600 | 9,000 | 19,800 |
| Wraith | 256,000 | 1,408 | 2,048 | 5,120 | 12,800 | 28,160 |
| Ironclad | 500,000 | 2,750 | 4,000 | 10,000 | 25,000 | 55,000 |

- It goes **straight to the hull**: the shield takes none of it, so a ship with no shield loses exactly what a ship with a Heavy Shield Core loses. It is not a hit: the shield's absorbance does not come into it, and it cannot be dodged.
- Radiation counts as **damage taken**: your shield does not recharge, a Repair Drone stops ("Repairs interrupted: radiation.") and cannot be started, and a safe zone would not protect you until 5 seconds after the last dose.
- Boosters and upgrades change how big your hull is, not how long you last: the damage is a share of it.
- Nothing makes a ship immune. Radiation is not a hit, so nothing soaks it up, the shield least of all; but the abilities go on in it: an Emergency Repair keeps healing your hull for its ten seconds (it is not one of the natural repairs the dose stops), and a Shield Surge keeps restoring a shield the radiation never takes. A cloak does not hide the ship from it.
- **Radiation tech**, a pilot skill, lowers the dose: the share of your hull you lose a second falls in a straight line from all of it at level 1 to 0.40 of it at level 100, and the gauge shows the dose you really take.
- The **N.U.K.E.** and the **Gravitational N.U.K.E.** leave radiation zones of their own where they go off, and those burn the hull in the same way: [Rockets](/wiki/06-Items/Rockets.md#the-craft-only-rockets) has them.

## The Pull

Inside 3,000 units the black hole pulls every ship toward the centre, and the pull only grows the closer you are. It starts gently at the edge and is already felt 200 units in:

| Distance | Pull (units a second) | A ship that is not flying is carried |
| ---: | ---: | :--- |
| 3,000 | 0 | nothing yet |
| 2,800 | 25 | 25 units in a second |
| 2,300 | 60 | 60 units in a second |
| 1,800 | 120 | 120 units in a second |
| 1,300 | 220 | 220 units in a second |
| 1,000 | 262 | 262 units in a second, and rising |
| 900 | 289 | 289 units in a second, and rising fast |
| 700 | 496 | to the horizon in about a second |
| 300 | 2,829 | the event horizon |

From 3,000 down to 925 units the pull rises in a straight line between two rows; inside 925 it follows a steeper curve (the last three rows are on it). It is a current: it moves your ship, and your engines fight it.

- **A ship that does not fly cannot be still.** If you stop (you reach the place you clicked, or you never gave an order), the black hole carries your ship toward the centre and your order goes with it, so your ship keeps falling however fast its engines could fly. To hold a place you have to keep flying there: hold the mouse on it, and your ship holds where its speed is above the pull, sagging a little between two orders. Two ships that stop to trade fire inside the pull are both carried in.
- **A ship that flies feels a headwind.** Flying straight away from the centre, your ship's speed is cut by the pull where you are: at speed 155 you make 130 units a second at 2,800, 95 at 2,300 and 35 at 1,800, and at 1,500 (a pull of 180) no headway at all.

Your **point of no return** is the distance where the pull equals your speed. A ship with speed 150 has it at 1,650 units; the faster you are, the deeper it lies:

| Ship (stock build) | Speed | Point of no return |
| :--- | ---: | ---: |
| Ironclad | 113 | 1,861 |
| Protos | 200 | 1,401 |
| Wraith | 227 | 1,247 |
| Kitefin | 236 | 1,187 |
| Nomad | 254 | 1,058 |
| Ostirion | 274 | 922 |
| Paragon | 286 | 904 |
| Storm | 371 | 803 |

A ship design changes the speed of its ship, and its point of no return with it: a DUMA is slower than an Ironclad, a NOTSUM faster than a Storm.

A ship faster than 272 units a second (a runner build, or a stock Wraith with a running Afterburner) has its point of no return where it always was: at speed 300 it is 885, at 432 it is 747.

Build for speed and you can leave from deeper; load up on heavy shields and you cannot (an Ironclad, the slowest ship, with a Heavy Shield Core in all of its 14 slots flies at 42.5, with its point of no return at about 2,550). Only a burst of speed turns a ship back from just inside its point of no return: a running [Afterburner](/wiki/03-Mechanics/Abilities.md) counts, and moves the point of no return deeper for as long as it runs (fifteen seconds with one engine, 22.5 with two, thirty with three; Afterburner III takes a stock Protos's from 1,401 to 913 and a stock Wraith's from 1,247 to 861). Nothing can leave from within about 380 units, even a ship built for speed with every speed stat enchanted to the top and the strongest burst running (an Afterburner IV enchanted to the cap, x1.575); an unenchanted ship built for speed (Engine IVs with three Momentum Thruster Vs and Adaptive Core IVs with three Impulse Thruster Vs each), with an Afterburner IV, leaves from outside 411 at best.

The fall from the point of no return starts slowly: a ship a few units inside it, at full power, is drawn in over twenty seconds or more, then faster and faster. The pull is not flight: it counts for no distance flown.

## The Event Horizon

A ship that reaches 300 units from the centre is destroyed. A ship whose hull runs out under the radiation on the way is destroyed by the radiation instead. Either way:

- It is an ordinary destruction: you choose where to come back (see [Dying and Coming Back](/wiki/01-General/Getting-Started.md)), with at most 10,000 hull and an empty shield (see that page), and it costs what a destruction always costs. The black hole is in Danger Sector 4, where "on the spot" is not offered, so nobody comes back inside the ring: you choose your base or the nearest portal of that sector, which stands outside it.
- **No wreck, no crate, no loot**, and no honor lost.
- Your destruction is credited like a PvP kill to the **last enemy pilot who hit your ship in the 15 seconds before it died**: a pilot of another company (where and when PvP is allowed), however small the hit. It is a kill in their statistics and PvP ranking points by your ship type, nothing else. A single shot is enough, and if nobody of another company hit you in those 15 seconds, nobody gets anything.
- Company mates who hit your ship in those 15 seconds still lose the friendly-fire honor, whatever destroyed it.
- Aliens and company pilots never go near it. If one ends up inside anyway it vanishes without loot, reward or claim.

## What You See and Hear

The view is small (about 1,900 by 1,150 units on screen at the default zoom, 4,400 by 2,650 zoomed all the way out), so the black hole's own picture only shows within about three thousand units of it (3,600 zoomed all the way out). From farther off nothing on the screen points to it (look at the minimap or the Star System map, below); the warning on the interface is for when you are near:

- **From far away.** If you turn the camera down to look across the plane, the black hole is drawn where it lies on the screen, from anywhere in the sector, whenever it is in the frame: a black disc with a ring in a glow of accretion light, scaled to stay easy to see (about 2 % of the view's height from the far corner, which is about 18,000 units away), and it grows into its own picture as you close in. Nothing in it moves by itself. With the black hole out of the view there is no marker on the screen for it.
- **Rings on the flight plane.** A violet band glows up to a crisp edge at the radiation's rim (4,000 units), and a thinner amber one marks the edge of the pull (3,000). Inside the pull a **red line** shows *your own* point of no return. It follows your speed, so it moves as your ship gets faster or slower.
- **The gauge**, above the hotbar, appears within a thousand units of the rim and stays while you burn. It shows the radiation in percent of your ship's maximum hull a second, how long the radiation alone would take to burn through what is left of your hull ("Lethal in 31 s", red under ten), a bar of that hull, the pull where you are against your speed, and the distance still to fly to your point of no return, or a flashing warning once you are past it. Hover a row for what it means; the (i) opens a card.
- **The screen edges** glow violet, turning red as the dose climbs, and pulse once a second.
- **The minimap** draws the black hole with its rings as ellipses (the chart stretches with its window), and its tooltip names the radii. The star chart marks the sector with a small black hole.
- **A radiation counter** clicks faster as the dose rises, over the fight. A two-tone warning sounds as you cross the rim and again at your point of no return, and a low rumble is heard from about 6,500 units, lower the closer you are.
- **The picture:** from **Medium graphics up** (with post-processing on) the hole is drawn by following the light round it, ray by ray: a black shadow with a thin white photon ring round it, and the accretion disk as light would reach you. With the camera high it is a bright ring round the dark; tip the camera low and the far side of the disk bends up over the top of the hole and its underside under it, with the near side crossing in front. The sky behind the hole bends too, moderately: the stars, the nebula, the planets and the asteroids are pushed outward round the shadow and their lines bow round it. Ships are drawn over the hole and are no longer blacked out by it: a hull between you and the hole stays in front of it. Medium follows the light for fewer turns, draws fewer images of the disk and leaves out the brightening of the side that turns toward you, which High and Ultra add. **Low graphics**, and a frame without post-processing, keep the older picture: a black disc with a bright ring and an accretion disk of three counter-rotating layers, with no bend of the sky. A graphics card that cannot build the new picture goes back to the older picture too, with the faint bend of the stars it had. On every tier come streaks of matter falling in along the pull (they fall at the pull's own speed, so a ship that does not fly is carried in step with them, and one flying out against the pull sees them stream past). A ship the pull carries burns no engine flame and leaves no wake; one flying out against it burns for its full speed through the current, and its wake streams toward the hole. The camera's tremor grows with the pull, in shares of your ship's speed, is at its set level at your point of no return, and keeps rising to the horizon. A ship the hole is burning gives off violet sparks; one it swallows is drawn toward the centre and stretched thin. The sector's sky is the dark violet-and-green one of `DS-3`.
- **The debris:** rocks and pieces of wrecked hulls circle the black hole and fall in along spirals, from the edge of its pull to the horizon: slowly at first, then faster and faster, sweeping around it and tumbling quicker the closer they get. They glow orange in the disk's light, are stretched into needles as they are torn apart, and are gone before they reach the horizon. There are a few big rocks among them, and some drift above the flight plane so that ships pass under them. They are scenery only: nothing hits them and they hit nothing, and they show only within about four thousand units of the black hole, fading out toward 6,500. The disk's light also falls on your ship when it is near.
- **When you die** the overlay says why: "Swallowed by the black hole" or "Burnt up by radiation", and the Game Log has the line.

Settings help where the hole is heavy or hard on the eyes: **Reduce Motion** stops the disk and the streaks, holds the debris still, and stops the pulsing of the screen edges, and **Reduce screen shaking** stops the camera's tremor near the hole; **Low graphics** keeps the older picture, without the ray-traced lens, and draws fewer streaks (40, against 100 on Medium and 200 above) and fewer pieces of debris (30, against 80 on Medium and 160 above), burns the ring brighter to make up for it, and draws the far view with one glow fewer. A lower **particle quality** thins the debris the way it thins the rocks in the background.

## Staying Out

- The server steers you: a move order that would take your ship across the ring of radiation (4,200 units from the centre at the normal size, a little wider than the radiation itself) is flown **around** it, along its edge, instead. Orders that end inside the ring are flown as given; going in is your choice. Routes across the sector cost up to a fifth longer, the lanes between the portals nothing.
- The chat's **System** tab warns you as you cross the edge of the radiation, the edge of the pull and your own point of no return, and again when you are clear. These lines are not in **Global** or **Local**.
- If you leave the game in the radiation, outside the pull, you come back on the ring's outer edge, holding position, with the hull you had. If you leave it **inside the pull** (3,000 units), you come back exactly where you left it, with the hull you had, and the fall goes on: logging out is no way out of the black hole.
- An older version of the game does not show the black hole. It still gets the warnings and the steering, and it can still fly into the ring by ordering it.

Drones fly with their ship. Cargo is never laid down inside the ring: a crate that would land there is put on its edge. Dark Matter crates are the one exception.

## Multiple rocket launch system (MLRS) {#mlrs}

Find the **MLRS** platform 4,800 units due south of the DS-4 black hole, 800 units beyond the radiation ring. Look for its blue triangle on the minimap. Click the label above the platform to open the controls. Fly within **600 units** and decloak to operate it.

At the end of a season the hole [grows](#growing-before-the-wipe) and the platform stays where it is. The radiation reaches it about **60 hours** before the wipe and the pull about **36 hours** before, so a ship that stops at the platform loses hull, and in the last day and a half it is pulled toward the hole as well.

**Fire 10 N.I.K.E.** fires one rocket immediately, then another every **150 ms** until all ten are away. The last rocket leaves the platform 1.35 seconds after the first. Each salvo uses **10 rockets, 1 Power Core and half an Ancient Control Unit** and starts the five-second special rocket timer. The first salvo loads a whole control unit. The second uses its remaining half, even if you logged out in between. Any unused half expires at the season wipe.

Use **+** and **−** to choose how many rockets carry each type of reinforced plate. Leave both at zero to fire empty rockets. Each rocket that reaches the horizon produces Dark Matter crates. A loaded rocket also sends one reinforced plate of the opposite material straight to your inventory.

| Payload per rocket | Returned at the horizon |
| --- | --- |
| 10 Orvium Reinforced Plates | 1 Velkonite Reinforced Plate |
| 10 Velkonite Reinforced Plates | 1 Orvium Reinforced Plate |

For example, loading three rockets with Orvium Reinforced Plates and five with Velkonite Reinforced Plates costs 30 and 50 plates respectively. Two rockets fly empty. If all ten reach the hole, you get back 3 Velkonite Reinforced Plates and 5 Orvium Reinforced Plates. A misfire or a rocket that hits a ship loses its payload.

## Farming Dark Matter {#dark-matter}

New to Dark Matter? [Dark Matter and Dark Matter Plates](/wiki/03-Mechanics/Dark-Matter.md) has the whole path, from the research to the plate. This section is the black hole's side of it.

The hole gives back **Dark Matter** for a **N.I.K.E.** rocket that reaches it. A N.I.K.E. is a rocket that deals 67,500 to 75,000 damage to the first ship it may hurt and is spent on it; if nothing is in the way it flies to the hole and is used up when it crosses the event horizon. [Assembly](/wiki/06-Items/Rockets.md) makes N.I.K.E.s once their technology is researched ([Research](/wiki/03-Mechanics/Research.md)), five a craft (100,000 Credits, 1,500 Thulium, 20 Ship Fragment, 4 Reinforced Hull Plate, 40 Cataclysite).

- **Firing.** A N.I.K.E. flies 4,455 units in 4.5 seconds (1,000 a second) straight at where you aimed it: with no target selected, put the cursor on the black hole (or point your ship at it). It reaches the horizon from anywhere between the rim of the radiation (4,000 units) and 4,785 units from the centre. Farther out it falls short and is wasted. Like every rocket it uses the shared timer, and after it you wait 4.6 seconds for the next rocket (no laser needs to be fitted); firing it ends your safe-zone protection and your cloak. **A ship on the line takes it instead**: a rival waiting at the rim, or a pilot of another company collecting crates in the way, is hit for 67,500 to 75,000 and the hole gets nothing. Aliens and company pilots never come inside the ring, so a clear line is yours to keep clear; it flies through your own group and through ships that are safe from you (a pilot of your own company who is not in your group is a ship like any other here, where PvP is on). If you leave the map after the shot, it flies on without hurting anyone and still makes your Dark Matter. A drone formation can change the damage of the hit, but not the wait after a N.I.K.E. (see [Drone formations and rockets](/wiki/06-Items/Rockets.md#drone-formations-and-rockets)).
- **What comes back.** Each N.I.K.E. that reaches the horizon gives **1, 2 or 3 Dark Matter** (2 on average, so about five N.I.K.E.s make ten), in small crates, one for each unit (so one to three crates), that appear on the rim of the hole's zone, **3,050 to 3,950 units from the centre**, near the line your shot came in on. The pull ends at 3,000, so the crates and the ships taking them are not pulled, and the radiation there is 0.3 to 0.8 % of a ship's hull a second: a minute in the middle of the band costs a third of your ship. A full ship lasts three minutes there.
- **Whose.** The crates are yours, and your clan's, for **60 seconds** from the shot. After that anyone on the map may take them, and they drift away after **4 minutes**. The Danger Sector is a PvP sector, so expect company. A pilot who logs out after firing still has its crates.
- **How many.** A map holds at most 52 Dark Matter crates; a new one pushes out the oldest of them, and never another kind of crate. The [Resource Magnet Booster](/wiki/03-Mechanics/Cargo.md) adds nothing to Dark Matter.
- **What you see.** When a N.I.K.E. crosses the horizon it is stretched into the hole, space ripples out from where it went in, and the disk and the photon ring flare for about a second and a half (a third of that, at half the light, under **Reduce Motion**). A moment later the crates come out of the hole and drift to their places on the rim: each is a violet-black orb with a bright rim and sparkles, easy to see from far, and titled **Dark Matter** when you hover it. Yours show the seconds you have left over them, and show on the minimap as a small violet mark, as they do for your clan; other pilots' crates show on the minimap only once their minute is over.
- **What you hear.** The hole makes a soft, low sound when it makes Dark Matter: a breath drawn in, then two cold bell notes as the first crate comes out. You hear it for your own N.I.K.E.s wherever you are on the map, and for another pilot's when its crates come out within 3,200 units of your ship, fainter the farther away they are. However many N.I.K.E.s fly, it sounds once in three seconds at most, and it follows the **Sound Effects** volume.
- **What it is for.** Assembly presses 5 Dark Matter with a Velkonite and an Orvium Reinforced Plate into a **Dark Matter Plate**, and [The Forge](/wiki/06-Items/Forge.md) asks for two of them to raise an item from Resonant to Radiant and again from Radiant to Ascendant: ten Dark Matter a step. The last tier of every upgrade chain asks for 4 plates, 20 Dark Matter a piece, and at least one Ancient Control Unit: the tier IV amps, shield cells and thrusters, the Heavy Shield Core, the Engine III, the Adaptive Core III, the Helios Beam, the Extra Slots CPU III and the Base CPU II. The Skylab's [Research Centre](/wiki/03-Mechanics/Research.md#dark-matter) needs Dark Matter too: 10 for each of the 44 technologies at the top of its tree, 440 in all, added to the Centre before the research starts. The drone formations need it too, 5, 13 or 20 each depending on strength: 189 more, 629 in all. The two Hull Plating researches ask 65 more, and the ship designs and hull plate slots 490 ([Research](/wiki/03-Mechanics/Research.md#ship-technologies)). The module levels of the Skylab's Engine, Defense and Radar modules ask 115 more ([Research](/wiki/03-Mechanics/Research.md#module-technologies)). A Helios Beam with its four tier IV amps holds 100 Dark Matter, and a Wraith carrying only last-tier pieces 1,540 ([Dark Matter and Dark Matter Plates](/wiki/03-Mechanics/Dark-Matter.md#what-the-last-tier-asks-for)).
