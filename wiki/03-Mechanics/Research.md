# Research

The **Research Centre** is the laboratory of your [Skylab](/wiki/03-Mechanics/Skylab.md). You feed it resources, it turns them into **science**, and the science researches **technologies**. Every craft in [Assembly](/wiki/06-Items/Overview.md#upgrading-modules) needs its technology first: a ship, a laser, a thruster or a CPU cannot be made until it has been researched.

This page has the whole technology tree with the time each technology takes, the science each resource gives, the Thulium boost, the rule for Dark Matter and the new CPUs. Its numbers are read from the game's own data, so they are always the ones in the game. To see what one item asks for in all, the technology to research first with its time and the technologies it needs, then the materials and the crafting, open the item in the [Recipe Book](/wiki/01-General/Recipe-Book.md).

![The Research view with a technology that needs Dark Matter picked: its Dark Matter row, the Add and Take back buttons, where Dark Matter comes from and the Wiki button](../img/wiki-img/shots/research-dark-matter.jpg)
![The Research view filtered to the Defence tree: the shield and hull formations, each a technology with its Dark Matter](../img/wiki-img/shots/research-formations.jpg)
![The Research view of the Skylab with the pointer on Impulse Thruster III: its kind and tier, what it does, its numbers, the four tiers of its family and what Assembly asks to craft it](../img/wiki-img/shots/research-hover.jpg)
![The Research view with technologies queued behind the running one: the Dark Matter all of them need, what the Research Centre holds and the Add button that gives the rest](../img/wiki-img/shots/research-queue.jpg)

## The Research Centre

<!-- research-centre:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

- **Unlocks at Core level 10.** The Research Centre is a module of your [Skylab](/wiki/03-Mechanics/Skylab.md), built like the others: 25 Ship Fragments from your inventory (with your ship landed), 25,000 Credits and 500 Thulium. Its screen is the **Research** view of the Skylab page.
- **Levels 1 to 10.** A higher level gives a bigger tank and draws more power. It does not make research faster: a technology takes the same time at every level.
- **The tank.** The Centre keeps its science in a tank that holds 12 h of research at level 1 and 25% more with every level (the table below).
- **Fuel into science.** A resource you feed becomes science at once, as the fuel table shows. A research burns 1 science for every second of its research time; with the tank empty it waits, and it goes on when you feed the Centre.
- **A free first hour.** A new Centre starts with 3,600 science in its tank, 1 h of research.
- **One at a time.** The Centre researches one technology at a time, but you can line up to 5 more behind it with the Queue button. Each one starts by itself the moment the one before it finishes, even while you are away. Nothing is paid when you queue: a technology takes its Dark Matter when it starts, and a queued one can be taken out again for free. The waiting ones can be put in another order with the arrows on their rows in the queue card: to the top, one up, one down. The research that is running never moves, and an order that would put a technology ahead of one it needs is refused.
- **While you are away.** A research runs on the server's clock, so it goes on after you log out, until it is finished or the tank is empty. A blackout or an upgrade of the Centre does not stop it.
- **Power.** The Centre draws 25 at level 1 and 15% more with every level, and it cannot be switched off.
- **The wipe keeps all of it:** your technologies, the science in the tank, the Dark Matter plugged in, a research under way and the boost.
- **What you own is yours.** When research came into the game, every pilot received the technology of each item they already held, and the technologies those needed. An item that reaches you later (a gift, a code, a reward) does not unlock its technology, with one exception: an Engine II, an Engine III, an Adaptive Core II or an Adaptive Core III that a code, a quest, an invitation or an administrator gives you unlocks its technology, and the ones it needs, at once.
- **Below Core level 10** you cannot research, so you cannot make anything new in Assembly yet. The Station missions walk you up the Core.

<!-- research-centre:end -->

**Schematics.** A [Schematics](/wiki/06-Items/Special-Items.md#schematics) takes 24 hours off the research that is running now: a research with 24 hours or less left is finished at once, and a longer one loses 24 hours and goes on (220 of the 248 technologies take 24 hours or less, so one finishes them from the start; the other 28 need 2 to 10). What the research cost was paid when it started and is not given back, the science the skipped time would have burned stays in your tank, and when the research is finished the next technology of your queue starts at once.

**The laser amps and the last tier.** The Damage, Crit and Penetration Amps of tiers II to IV are researched crafts like the rest. Pilots who held or had queued amps when the amp families came received the technology of each of those amps and of the tiers below them. Thirteen technologies need a technology of another tree, the Dark Matter Plate's of the Resources tree, because the last tier of every upgrade chain asks for four plates and an Ancient Control Unit: the tier IV Damage, Crit and Penetration Amps, the tier IV Absorption and Capacity Shield Cells, the tier IV Impulse and Momentum Thrusters, the Heavy Shield Core, the Engine III, the Adaptive Core III, the Helios Beam, the Extra Slots CPU III and the Base CPU II. A pilot who researched one of them earlier keeps it, and needs the plate's technology to craft its plates. The tree below draws no arrow for it, but the table lists it and the card in the game names it ([Dark Matter and Dark Matter Plates](/wiki/03-Mechanics/Dark-Matter.md)).

In the **Research** view of your Skylab a technology tells you more than a box of the trees below. Point at one and a card opens with the research time and the science it burns and, under them, what the item **is and does**: its kind and its tier in its family (for example the third of the four Impulse Thrusters), its description, its numbers as the Hangar and the Shop show them (the damage, crit chance and range of a laser, the capacity, recharge and absorbance of a shield, the speed boost and multiplier of a thruster, the damage, blast and range of a rocket, what a drone formation gives and what it costs you), a small table of the tiers of its family, and what Assembly then asks to craft it: the time, the Credits and Thulium and the materials. So you can see what a tier gives before you research it. Click a technology to pick it: the card beside the tree shows the same in full, under the **Start research** button. While a research runs, **Queue** takes the place of the Start button: a queued technology shows its order number on the tree, and a queue card under the research that runs lists them all, each with a cross to take it out. If the next one cannot start (the Dark Matter it needs is not in the Centre, or the tank is empty), the queue waits and says why, until you fix it and press **Start queue**.

### The tank at every level

<!-- research-tank:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| Level | Tank (science) | Holds research for | … with the boost | Power |
| :--- | ---: | ---: | ---: | ---: |
| 1 | 43,200 | 12 h | 6 h | 25 |
| 2 | 54,000 | 15 h | 7.5 h | 28.7 |
| 3 | 67,500 | 18.8 h | 9.4 h | 33.1 |
| 4 | 84,375 | 23.4 h | 11.7 h | 38 |
| 5 | 105,469 | 29.3 h | 14.6 h | 43.7 |
| 6 | 131,836 | 36.6 h | 18.3 h | 50.3 |
| 7 | 164,795 | 45.8 h | 22.9 h | 57.8 |
| 8 | 205,994 | 57.2 h | 28.6 h | 66.5 |
| 9 | 257,492 | 71.5 h | 35.8 h | 76.5 |
| 10 | 321,865 | 89.4 h | 44.7 h | 87.9 |

<!-- research-tank:end -->

## Fuel

You feed the Centre with resources, and each unit becomes science at once. The more work a unit takes to get, the more science it gives: the figures follow how hard a unit is to get, not its rarity label. The ores are the exception: a unit gives more science than the seconds a collector takes to mine it, so an hour of the ore of a collector in the middle of its levels feeds about two hours of research. The ores come from the Resource Storage of your [Skylab](/wiki/03-Mechanics/Skylab.md#resource-storage), and the [Ore Bay](/wiki/03-Mechanics/Skylab.md#ore-bay) moves the Velkonite and the Orvium of your inventory (a giant excavator's boxes) there; every other resource comes from your inventory, and your ship must be landed. The Velkonite Reinforced Plate, the Orvium Reinforced Plate, the Dark Matter Plate, Dark Matter, Credits and Thulium cannot be burnt; the Reinforced Hull Plate can. Under the buttons +1, +10 and Max of every fuel there is a number field: type the exact number of units and press Feed or Enter. The Centre takes at most what you hold, as far as the tank has room, and the field says so when your number is more.

<!-- research-fuel:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| Resource | Rarity | Taken from | Science a unit | Units for 1 hour |
| :--- | :--- | :--- | ---: | ---: |
| [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) | Common | Your inventory | 5 | 720 |
| [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) | Common | Your inventory | 5 | 720 |
| [Daraxium](/wiki/06-Items/Resources.md#daraxium) | Common | Your inventory | 7 | 515 |
| [Nyxite](/wiki/06-Items/Resources.md#nyxite) | Common | Your inventory | 7 | 515 |
| [Quorvium](/wiki/06-Items/Resources.md#quorvium) | Common | Your inventory | 8 | 450 |
| [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) | Common | Your inventory | 33 | 110 |
| [Power Core](/wiki/06-Items/Resources.md#power-core) | Uncommon | Your inventory | 100 | 36 |
| [Velkonite](/wiki/06-Items/Resources.md#velkonite) | Uncommon | Resource Storage | 210 | 18 |
| [Orvium](/wiki/06-Items/Resources.md#orvium) | Rare | Resource Storage | 321 | 12 |
| [Ancient Control Unit](/wiki/06-Items/Resources.md#ancient-control-unit) | Rare | Your inventory | 650 | 6 |

The last column is the number of units that run one hour of research without the boost, rounded up; with the boost it is 2 times as many.

<!-- research-fuel:end -->

Your **Science** skill raises the science of every unit you feed, and the tank counts the science with the same figure. The table above is the figure of a pilot at the first level. Every technology the Centre finishes trains the skill. It also makes every research you start finish sooner, up to a quarter faster at the last level, for the same science in all.

## The Thulium boost

<!-- research-boost:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

- **5,000 Thulium** buys a boost: the Centre researches **2 times faster for 24 hours**.
- It also **burns science 2 times as fast**, so a boost buys time and never fuel: a technology burns the same science, boosted or not.
- A boost starts the moment you buy it and runs on the clock whether the tank has fuel or not, so buy it while a research is running. The Centre refuses one when nothing is being researched.
- Boosts add up: buying one while another runs adds 24 hours to its end, up to 72 hours ahead. A boost belongs to your Research Centre, not to one research.

What a boost does to the time of a research, boosted from its start:

| Research time | With the boost | Boosts for all of it | Thulium |
| :--- | :--- | ---: | ---: |
| 30 min | 15 min | 1 | 5,000 |
| 1 h | 30 min | 1 | 5,000 |
| 2 h | 1 h | 1 | 5,000 |
| 3 h | 1 h 30 min | 1 | 5,000 |
| 4 h | 2 h | 1 | 5,000 |
| 6 h | 3 h | 1 | 5,000 |
| 7 h | 3 h 30 min | 1 | 5,000 |
| 8 h | 4 h | 1 | 5,000 |
| 10 h | 5 h | 1 | 5,000 |
| 11 h | 5 h 30 min | 1 | 5,000 |
| 15 h | 7 h 30 min | 1 | 5,000 |
| 16 h | 8 h | 1 | 5,000 |
| 17 h | 8 h 30 min | 1 | 5,000 |
| 18 h | 9 h | 1 | 5,000 |
| 1 d | 12 h | 1 | 5,000 |
| 2 d | 1 d | 1 | 5,000 |
| 3 d | 1 d 12 h | 2 | 10,000 |
| 4 d | 2 d | 2 | 10,000 |
| 7 d | 3 d 12 h | 4 | 20,000 |
| 10 d | 5 d | 5 | 25,000 |

<!-- research-boost:end -->

## Dark Matter

The technologies at the top of the tree need Dark Matter as well. It comes from the [black hole](/wiki/03-Mechanics/Black-Hole.md#dark-matter), where a N.I.K.E. rocket that reaches it leaves some, and now and then from a Pulse of the [Dormant Swarm](/wiki/05-Swarms/Dormant-Swarm.md).

<!-- research-dark-matter:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

- **10 Dark Matter** for each of the 44 technologies in the table below, on top of the science: plug it into the Research Centre (from your inventory, with your ship landed) before you start, and the research takes it when it starts.
- **The rule:** an item of rarity Epic or higher whose research takes 10 h or more. The N.I.K.E., which is how Dark Matter is made, never needs it.
- **Drone formations** are outside the rule: every formation research asks Dark Matter, 5, 13 or 20 by strength, as the table shows.
- **Hull Plating** is outside the rule too: its two researches ask more, 25 Dark Matter for a day of research and 40 for two days, as the table shows.
- **Cancel a research** and the Dark Matter you plugged in for it comes back to the Centre. The progress and the science already burnt do not.
- **A queue of them.** Nothing is paid when you queue, and each queued technology takes its own Dark Matter when it starts, so plug in the Dark Matter for the whole queue at once. The Add button fills the Research Centre up to what the queued technologies take in all (and the technology you picked, if it is not queued yet), however much the first one needs, and every queued technology shows whether the Dark Matter in the Centre covers it. A queue that stopped for lack of Dark Matter starts by itself the moment you add what was missing.
- All of them together ask 694 Dark Matter.

| Technology | Rarity | Research time | Dark Matter |
| :--- | :--- | :--- | ---: |
| [Impulse Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | Epic | 10 h | 10 |
| [Momentum Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | Epic | 10 h | 10 |
| [Absorption Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | Epic | 10 h | 10 |
| [Capacity Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | Epic | 10 h | 10 |
| [Starfire-III](/wiki/06-Items/Lasers.md#lasers) | Mythical | 1 d | 10 |
| [Helios Beam](/wiki/06-Items/Lasers.md#lasers) | Mythical | 1 d | 10 |
| [Damage Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Epic | 10 h | 10 |
| [Crit Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Epic | 10 h | 10 |
| [Ironclad](/wiki/02-Ships/Ironclad.md) | Epic | 1 d | 10 |
| [Storm](/wiki/02-Ships/Storm.md) | Epic | 1 d | 10 |
| [Wraith](/wiki/02-Ships/Wraith.md) | Mythical | 2 d | 10 |
| [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | Mythical | 1 d | 10 |
| [N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | Legendary | 1 d | 10 |
| [Extra Slots CPU III](/wiki/06-Items/Extras.md#extra-slots-cpus) | Epic | 1 d | 10 |
| [Jump CPU](/wiki/06-Items/Extras.md#jump-cpu) | Epic | 1 d | 10 |
| [Testudo Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epic | 10 h | 5 |
| [Bodkin Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epic | 1 d | 13 |
| [Asterism Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epic | 10 h | 5 |
| [Gemini Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Mythical | 2 d | 20 |
| [Adamant Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epic | 10 h | 5 |
| [Ballista Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epic | 1 d | 13 |
| [Stiletto Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Mythical | 2 d | 20 |
| [Rampart Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Mythical | 2 d | 20 |
| [Sanctum Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epic | 1 d | 13 |
| [Shrike Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epic | 10 h | 5 |
| [Culler Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epic | 1 d | 13 |
| [Redoubt Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epic | 1 d | 13 |
| [Auger Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epic | 1 d | 13 |
| [Cordon Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epic | 1 d | 13 |
| [Centurion Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epic | 10 h | 5 |
| [Gyre Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epic | 1 d | 13 |
| [Penetration Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Epic | 10 h | 10 |
| [Hull Plating II](/wiki/06-Items/Hull-Plating.md#the-three-platings) | Rare | 1 d | 25 |
| [Hull Plating III](/wiki/06-Items/Hull-Plating.md#the-three-platings) | Epic | 2 d | 40 |
| [Gravitational N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | Mythical | 1 d | 10 |
| [Miyuki](/wiki/02-Ships/Miyuki.md) | Rare | 1 d | 10 |
| [Miyuki II](/wiki/02-Ships/Miyuki.md) | Rare | 1 d | 10 |
| [Miyuki III](/wiki/02-Ships/Miyuki.md) | Epic | 1 d | 10 |
| [Miyuki IV](/wiki/02-Ships/Miyuki.md) | Epic | 2 d | 10 |
| [Miyuki V](/wiki/02-Ships/Miyuki.md) | Mythical | 2 d | 10 |
| [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | Mythical | 1 d | 10 |
| [Void Plate](/wiki/06-Items/Resources.md#void-plate) | Mythical | 1 d | 10 |
| [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core) | Mythical | 1 d | 10 |
| [Abyssal Lance](/wiki/06-Items/Lasers.md#lasers) | Eternal | 2 d | 10 |
| [Damage Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Eternal | 1 d | 10 |
| [Crit Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Eternal | 1 d | 10 |
| [Penetration Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Eternal | 1 d | 10 |
| [Void Aegis Core](/wiki/06-Items/Shields.md#shield-cores) | Eternal | 2 d | 10 |
| [Capacity Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | Eternal | 1 d | 10 |
| [Absorption Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | Eternal | 1 d | 10 |
| [Hull Plating IV](/wiki/06-Items/Hull-Plating.md#the-three-platings) | Eternal | 2 d | 10 |
| [Repair Drone V](/wiki/06-Items/Extras.md#repair-drones) | Eternal | 1 d | 10 |
| [Laser Optics VI](/wiki/06-Items/Extras.md#laser-optics) | Eternal | 3 d | 10 |
| [Engine IV](/wiki/06-Items/Propulsion.md#engines) | Eternal | 2 d | 10 |
| [Impulse Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | Eternal | 1 d | 10 |
| [Momentum Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | Eternal | 1 d | 10 |
| [Adaptive Core IV](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | Eternal | 1 d | 10 |
| [Abyssal Drone](/wiki/06-Items/Drones.md#available-drones) | Eternal | 3 d | 10 |
| [Rivet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | Eternal | 10 h | 10 |
| [Lancet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | Eternal | 10 h | 10 |
| [Ember IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | Eternal | 10 h | 10 |
| [Scatter IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | Eternal | 10 h | 10 |

<!-- research-dark-matter:end -->

## The technology tree

Each box is a technology: the item it lets you make, with its research time under the name (the clock) and, where it needs Dark Matter, the Dark Matter badge. An arrow leads from a technology to the one that needs it, which you research first; a box with no arrow can be researched at once. Point at a box to see the research time, the science it burns and what Assembly then asks for the item, and click it to open the item's page. The trees are drawn from the game's own data. Two of the trees, **Defence** and **Strike & Mobility**, hold the sixteen [drone formations](/wiki/03-Mechanics/Formations.md).

<!-- research-tree:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

### Propulsion & Speed {#tree-propulsion}

```tree research
Impulse Thruster II | thruster, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Impulse Thruster I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster III | thruster, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Impulse Thruster II, 80 Ship Fragment, 4 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster IV | thruster, epic | craft 4000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Impulse Thruster III, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster II | thruster, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Momentum Thruster I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster III | thruster, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Momentum Thruster II, 80 Ship Fragment, 4 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster IV | thruster, epic | craft 4000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Momentum Thruster III, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#thrusters
Engine III | engine, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Engine II, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#engines
Engine II | engine, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Engine I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#engines
Adaptive Core II | hybrid-generator, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Adaptive Core I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Adaptive Core III | hybrid-generator, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Adaptive Core II, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-

Impulse Thruster II => Impulse Thruster III => Impulse Thruster IV
Momentum Thruster II => Momentum Thruster III => Momentum Thruster IV
Engine II => Engine III
Adaptive Core II => Adaptive Core III
```

### Shields & Defense {#tree-shields}

```tree research
Absorption Shield Cell II | shield-cell, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Absorption Shield Cell I, 50 Ship Fragment, 8 Reinforced Hull Plate, 20 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell III | shield-cell, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Absorption Shield Cell II, 50 Ship Fragment, 10 Reinforced Hull Plate, 2 Power Core, 25 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell IV | shield-cell, epic | craft 5000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Absorption Shield Cell III, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell II | shield-cell, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Capacity Shield Cell I, 50 Ship Fragment, 8 Reinforced Hull Plate, 20 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell III | shield-cell, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Capacity Shield Cell II, 50 Ship Fragment, 10 Reinforced Hull Plate, 2 Power Core, 25 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell IV | shield-cell, epic | craft 5000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Capacity Shield Cell III, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cells
Heavy Shield Core | shield, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Basic Shield Core, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cores

Absorption Shield Cell II => Absorption Shield Cell III => Absorption Shield Cell IV
Capacity Shield Cell II => Capacity Shield Cell III => Capacity Shield Cell IV
```

### Lasers & Ammo {#tree-lasers}

```tree research
Quantum Laser III | laser, rare | craft 1500 Thulium, 60 s | research 10800 s, 10800 science | 1 Quantum Laser II, 10 Ship Fragment, 3 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#lasers
Starfire-III | laser, mythical | craft 100000 Credits, 1500 Thulium, 60 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Quantum Laser III, 15 Ship Fragment, 1 Reinforced Hull Plate, 8 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#lasers
Helios Beam | laser, mythical | craft 2000 Thulium, 180 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Starfire-III, 4 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 50 Cataclysite, 18 Orvium Reinforced Plate, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#lasers
Damage Amp IV | laser-amp, epic | craft 2400 Thulium, 60 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Damage Amp III, 1 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp IV | laser-amp, epic | craft 2400 Thulium, 60 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Crit Amp III, 1 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Damage Amp II | laser-amp, uncommon | craft 500 Thulium, 60 s | research 1800 s, 1800 science | 1 Damage Amp I, 50 Ship Fragment, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Damage Amp III | laser-amp, rare | craft 2000 Thulium, 60 s | research 10800 s, 10800 science | 1 Damage Amp II, 50 Ship Fragment, 2 Power Core, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp II | laser-amp, uncommon | craft 500 Thulium, 60 s | research 1800 s, 1800 science | 1 Crit Amp I, 50 Ship Fragment, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp III | laser-amp, rare | craft 2000 Thulium, 60 s | research 10800 s, 10800 science | 1 Crit Amp II, 50 Ship Fragment, 2 Power Core, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp II | laser-amp, uncommon | craft 500 Thulium, 60 s | research 1800 s, 1800 science | 1 Penetration Amp I, 50 Ship Fragment, 20 Daraxium, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp III | laser-amp, rare | craft 2000 Thulium, 60 s | research 10800 s, 10800 science | 1 Penetration Amp II, 50 Ship Fragment, 2 Power Core, 30 Nyxite, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp IV | laser-amp, epic | craft 2400 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Penetration Amp III, 1 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 40 Quorvium, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Laser Optics I | extra, uncommon | craft 8000 Thulium, 300 s | research 10800 s, 10800 science | 40 Ship Fragment, 2 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics
Laser Optics II | extra, uncommon | craft 15000 Thulium, 450 s | research 21600 s, 21600 science | 1 Laser Optics I, 80 Ship Fragment, 8 Reinforced Hull Plate, 4 Power Core, 6 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics
Laser Optics III | extra, rare | craft 30000 Thulium, 600 s | research 36000 s, 36000 science | 1 Laser Optics II, 120 Ship Fragment, 10 Reinforced Hull Plate, 6 Power Core, 12 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics
Laser Optics IV | extra, rare | craft 50000 Thulium, 750 s | research 57600 s, 57600 science | 1 Laser Optics III, 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 2 Ancient Control Unit, 14 Velkonite Reinforced Plate, 6 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics
Laser Optics V | extra, rare | craft 75000 Thulium, 900 s | research 86400 s, 86400 science | 1 Laser Optics IV, 240 Ship Fragment, 25 Reinforced Hull Plate, 12 Power Core, 3 Ancient Control Unit, 15 Velkonite Reinforced Plate, 10 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics

Quantum Laser III => Starfire-III => Helios Beam
Damage Amp II => Damage Amp III => Damage Amp IV
Crit Amp II => Crit Amp III => Crit Amp IV
Penetration Amp II => Penetration Amp III => Penetration Amp IV
Laser Optics I => Laser Optics II => Laser Optics III => Laser Optics IV => Laser Optics V
```

### Boosters {#tree-boosters}

```tree research
Laser Damage Booster II | booster, rare | craft 20000 Thulium, 60 s | research 10800 s, 10800 science | 5 Ship Fragment | /wiki/06-Items/Boosters.md#active-boosters
Shield Wall Booster II | booster, rare | craft 15000 Thulium, 60 s | research 10800 s, 10800 science | 5 Ship Fragment | /wiki/06-Items/Boosters.md#active-boosters
Hull Plating Booster II | booster, rare | craft 15000 Thulium, 60 s | research 10800 s, 10800 science | 5 Ship Fragment | /wiki/06-Items/Boosters.md#active-boosters
```

### Drones {#tree-drones}

```tree research
Master Drone | drone, rare | craft 1000000 Credits, 50000 Thulium, 60 s | research 36000 s, 36000 science | 1 Slave Drone, 250 Ship Fragment, 2 Ancient Control Unit, 5 Velkonite Reinforced Plate, 5 Orvium Reinforced Plate, 10 Dark Matter Plate | /wiki/06-Items/Drones.md#available-drones
```

### Ships {#tree-ships}

```tree research
Paragon | ship, rare | craft 1500 Thulium, 900 s | research 21600 s, 21600 science | 120 Ship Fragment, 20 Reinforced Hull Plate, 5 Power Core | /wiki/02-Ships/Paragon.md
Ironclad | ship, epic | craft 10500 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 500 Ship Fragment, 200 Reinforced Hull Plate, 10 Power Core, 3 Ancient Control Unit | /wiki/02-Ships/Ironclad.md
Storm | ship, epic | craft 15000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 200 Ship Fragment, 35 Reinforced Hull Plate, 20 Power Core, 3 Ancient Control Unit | /wiki/02-Ships/Storm.md
Wraith | ship, mythical | craft 20000 Thulium, 900 s | research 172800 s, 172800 science, 10 Dark Matter | 500 Ship Fragment, 200 Reinforced Hull Plate, 20 Power Core, 3 Ancient Control Unit | /wiki/02-Ships/Wraith.md
Miyuki | ship, rare | craft 6000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 160 Ship Fragment, 25 Reinforced Hull Plate, 10 Power Core, 1 Ancient Control Unit | /wiki/02-Ships/Miyuki.md
Miyuki II | ship, rare | craft 20000 Thulium, 600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Miyuki, 80 Ship Fragment, 8 Reinforced Hull Plate, 4 Power Core, 8 Dark Matter Plate | /wiki/02-Ships/Miyuki.md
Miyuki III | ship, epic | craft 35000 Thulium, 600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Miyuki II, 120 Ship Fragment, 10 Reinforced Hull Plate, 6 Power Core, 1 Ancient Control Unit, 8 Dark Matter Plate | /wiki/02-Ships/Miyuki.md
Miyuki IV | ship, epic | craft 50000 Thulium, 900 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Miyuki III, 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 2 Ancient Control Unit, 8 Dark Matter Plate | /wiki/02-Ships/Miyuki.md
Miyuki V | ship, mythical | craft 75000 Thulium, 900 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Miyuki IV, 240 Ship Fragment, 25 Reinforced Hull Plate, 12 Power Core, 3 Ancient Control Unit, 8 Dark Matter Plate | /wiki/02-Ships/Miyuki.md

Paragon => Ironclad
Paragon => Storm
Paragon => Wraith
Paragon => Miyuki => Miyuki II => Miyuki III => Miyuki IV => Miyuki V
```

### Resources {#tree-resources}

```tree research
Dark Matter Plate | resource, mythical | craft 250 Thulium, 120 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Velkonite Reinforced Plate, 1 Orvium Reinforced Plate, 5 Dark Matter | /wiki/06-Items/Resources.md#dark-matter-plate
```

### Rockets {#tree-rockets}

```tree research
N.I.K.E. | rocket, mythical | craft 100000 Credits, 1500 Thulium, 300 s, x5 | research 10800 s, 10800 science | 20 Ship Fragment, 4 Reinforced Hull Plate, 40 Cataclysite | /wiki/06-Items/Rockets.md#the-craft-only-rockets
N.U.K.E. | rocket, legendary | craft 150000 Credits, 3000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 6 Scatter III, 40 Ship Fragment, 10 Reinforced Hull Plate, 4 Power Core, 80 Cataclysite | /wiki/06-Items/Rockets.md#the-craft-only-rockets
Lancet II | rocket, rare | craft 50000 Credits, 200 Thulium, 120 s, x100 | research 1800 s, 1800 science | 100 Lancet I, 5 Ship Fragment, 10 Nyxite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Lancet III | rocket, epic | craft 150000 Credits, 800 Thulium, 300 s, x100 | research 10800 s, 10800 science | 100 Lancet II, 15 Ship Fragment, 2 Reinforced Hull Plate, 20 Nyxite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Rivet II | rocket, rare | craft 50000 Credits, 200 Thulium, 120 s, x100 | research 1800 s, 1800 science | 100 Rivet I, 5 Ship Fragment, 10 Daraxium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Rivet III | rocket, epic | craft 150000 Credits, 800 Thulium, 300 s, x100 | research 10800 s, 10800 science | 100 Rivet II, 15 Ship Fragment, 2 Reinforced Hull Plate, 20 Daraxium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Ember II | rocket, rare | craft 50000 Credits, 200 Thulium, 120 s, x100 | research 1800 s, 1800 science | 100 Ember I, 5 Ship Fragment, 10 Cataclysite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Ember III | rocket, epic | craft 150000 Credits, 800 Thulium, 300 s, x100 | research 10800 s, 10800 science | 100 Ember II, 15 Ship Fragment, 2 Reinforced Hull Plate, 20 Cataclysite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Scatter II | rocket, rare | craft 50000 Credits, 200 Thulium, 120 s, x100 | research 1800 s, 1800 science | 100 Scatter I, 5 Ship Fragment, 10 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Scatter III | rocket, epic | craft 150000 Credits, 800 Thulium, 300 s, x100 | research 10800 s, 10800 science | 100 Scatter II, 15 Ship Fragment, 2 Reinforced Hull Plate, 20 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Freeze Rocket | rocket, epic | craft 50000 Credits, 1000 Thulium, 300 s, x5 | research 14400 s, 14400 science | 10 Ship Fragment, 1 Power Core, 30 Cataclysite | /wiki/06-Items/Rockets.md#the-twelve-rockets
EMP Rocket | rocket, epic | craft 60000 Credits, 1200 Thulium, 300 s, x5 | research 14400 s, 14400 science | 10 Ship Fragment, 2 Power Core, 20 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Shield Breaker | rocket, epic | craft 80000 Credits, 1500 Thulium, 300 s, x5 | research 21600 s, 21600 science | 15 Ship Fragment, 3 Reinforced Hull Plate, 40 Cataclysite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Toxic Rocket | rocket, epic | craft 60000 Credits, 1000 Thulium, 300 s, x5 | research 14400 s, 14400 science | 10 Ship Fragment, 30 Nyxite, 10 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Marking Rocket | rocket, epic | craft 50000 Credits, 800 Thulium, 300 s, x5 | research 14400 s, 14400 science | 10 Ship Fragment, 30 Daraxium, 10 Nyxite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Cooldown Rocket | rocket, legendary | craft 100000 Credits, 2500 Thulium, 600 s, x3 | research 28800 s, 28800 science | 20 Ship Fragment, 3 Power Core, 1 Ancient Control Unit, 40 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Gravitational N.U.K.E. | rocket, mythical | craft 150000 Credits, 3000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 1 N.U.K.E., 4 Power Core, 2 Ancient Control Unit, 40 Quorvium | /wiki/06-Items/Rockets.md#the-craft-only-rockets
Support Rocket | rocket, epic | craft 90000 Credits, 2000 Thulium, 600 s, x3 | research 21600 s, 21600 science | 20 Ship Fragment, 2 Power Core, 40 Nyxite, 20 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Rocket Launcher II | extra, rare | craft 150000 Thulium, 28800 s | research 172800 s, 172800 science | 300 Ship Fragment, 50 Reinforced Hull Plate, 30 Power Core, 5 Ancient Control Unit | /wiki/06-Items/Extras.md
Rocket Launcher III | extra, rare | craft 400000 Thulium, 43200 s | research 345600 s, 345600 science | 1 Rocket Launcher II, 800 Ship Fragment, 120 Reinforced Hull Plate, 80 Power Core, 15 Ancient Control Unit | /wiki/06-Items/Extras.md
Rocket Launcher IV | extra, rare | craft 900000 Thulium, 57600 s | research 604800 s, 604800 science | 1 Rocket Launcher III, 1800 Ship Fragment, 250 Reinforced Hull Plate, 160 Power Core, 30 Ancient Control Unit | /wiki/06-Items/Extras.md
Rocket Launcher V | extra, rare | craft 2000000 Thulium, 86400 s | research 864000 s, 864000 science | 1 Rocket Launcher IV, 4000 Ship Fragment, 500 Reinforced Hull Plate, 300 Power Core, 60 Ancient Control Unit | /wiki/06-Items/Extras.md

Lancet II => Lancet III
Lancet III => Freeze Rocket
Lancet III => EMP Rocket
Lancet III => Toxic Rocket
Lancet III => Marking Rocket
Lancet III => Cooldown Rocket
Rivet II => Rivet III => Shield Breaker
Ember II => Ember III
Scatter II => Scatter III
Scatter III => N.U.K.E. => Gravitational N.U.K.E.
Scatter III => Support Rocket
Rocket Launcher II => Rocket Launcher III => Rocket Launcher IV => Rocket Launcher V
```

### CPUs {#tree-cpus}

```tree research
Extra Slots CPU I | extra, uncommon | craft 12000 Thulium, 300 s | research 1800 s, 1800 science | 60 Ship Fragment, 3 Power Core, 6 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#extra-slots-cpus
Extra Slots CPU II | extra, rare | craft 30000 Thulium, 600 s | research 36000 s, 36000 science | 120 Ship Fragment, 10 Reinforced Hull Plate, 6 Power Core, 12 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#extra-slots-cpus
Extra Slots CPU III | extra, epic | craft 75000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 240 Ship Fragment, 25 Reinforced Hull Plate, 12 Power Core, 2 Ancient Control Unit, 6 Orvium Reinforced Plate, 4 Dark Matter Plate | /wiki/06-Items/Extras.md#extra-slots-cpus
Base CPU I | extra, uncommon | craft 8000 Thulium, 300 s | research 10800 s, 10800 science | 40 Ship Fragment, 2 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#base-cpus
Base CPU II | extra, rare | craft 20000 Thulium, 600 s | research 36000 s, 36000 science | 100 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 2 Orvium Reinforced Plate, 4 Dark Matter Plate | /wiki/06-Items/Extras.md#base-cpus
Jump CPU | extra, epic | craft 40000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 200 Ship Fragment, 20 Reinforced Hull Plate, 10 Power Core, 3 Ancient Control Unit, 15 Velkonite Reinforced Plate, 10 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#jump-cpu
Auto-Repair CPU | extra, rare | craft 15000 Thulium, 600 s | research 21600 s, 21600 science | 80 Ship Fragment, 8 Reinforced Hull Plate, 4 Power Core, 6 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#auto-repair-cpu
Energetic Wall II | consumable, rare | craft 600 Thulium, 120 s | research 21600 s, 21600 science | 5 Ship Fragment, 1 Power Core | /wiki/06-Items/Extras.md#energetic-wall
Auto-Rocket CPU | extra, rare | craft 20000 Thulium, 900 s | research 36000 s, 36000 science | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 1 Ancient Control Unit, 8 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#auto-rocket-cpu
Mine II | consumable, rare | craft 200 Thulium, 120 s | research 10800 s, 10800 science | 2 Mine I, 3 Ship Fragment, 1 Power Core | /wiki/06-Items/Extras.md#mine
Mine III | consumable, epic | craft 400 Thulium, 300 s | research 21600 s, 21600 science | 2 Mine II, 8 Ship Fragment, 1 Reinforced Hull Plate, 2 Power Core | /wiki/06-Items/Extras.md#mine
Organic Scanner I | extra, rare | craft 20000 Credits, 10000 Thulium, 600 s | research 1800 s, 1800 science | 60 Ship Fragment, 2 Power Core, 1 Ancient Control Unit, 5 Orvium Reinforced Plate | /wiki/06-Items/Extras.md
Organic Scanner II | extra, epic | craft 50000 Credits, 20000 Thulium, 900 s | research 7200 s, 7200 science | 1 Organic Scanner I, 2 Lurker Fang, 2 Angler Lure, 1 Leviathan Scale | /wiki/06-Items/Extras.md

Extra Slots CPU I => Extra Slots CPU II => Extra Slots CPU III
Base CPU I => Base CPU II => Jump CPU
Mine II => Mine III
Organic Scanner I => Organic Scanner II
```

### Defence {#tree-defence}

```tree research
Testudo Formation | formation, epic | craft 15000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Adamant Formation | formation, epic | craft 18000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Rampart Formation | formation, mythical | craft 77000 Thulium, 900 s | research 172800 s, 172800 science, 20 Dark Matter | 260 Ship Fragment, 26 Reinforced Hull Plate, 13 Power Core, 2 Ancient Control Unit, 14 Velkonite Reinforced Plate, 30 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Sanctum Formation | formation, epic | craft 40000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Redoubt Formation | formation, epic | craft 42000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Cordon Formation | formation, epic | craft 43000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations

Testudo Formation => Sanctum Formation => Rampart Formation
Adamant Formation => Redoubt Formation => Cordon Formation
```

### Strike & Mobility {#tree-strike-mobility}

```tree research
Bodkin Formation | formation, epic | craft 42000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Asterism Formation | formation, epic | craft 14000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Gemini Formation | formation, mythical | craft 76000 Thulium, 900 s | research 172800 s, 172800 science, 20 Dark Matter | 260 Ship Fragment, 26 Reinforced Hull Plate, 13 Power Core, 2 Ancient Control Unit, 14 Velkonite Reinforced Plate, 30 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Ballista Formation | formation, epic | craft 48000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Stiletto Formation | formation, mythical | craft 92000 Thulium, 900 s | research 172800 s, 172800 science, 20 Dark Matter | 260 Ship Fragment, 26 Reinforced Hull Plate, 13 Power Core, 2 Ancient Control Unit, 14 Velkonite Reinforced Plate, 30 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Shrike Formation | formation, epic | craft 17000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Culler Formation | formation, epic | craft 40000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Auger Formation | formation, epic | craft 41000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Centurion Formation | formation, epic | craft 16000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Gyre Formation | formation, epic | craft 40000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations

Asterism Formation => Bodkin Formation => Ballista Formation
Gemini Formation => Stiletto Formation
Centurion Formation => Shrike Formation => Culler Formation
Gyre Formation => Auger Formation
```

### Hull Plating {#tree-hull-plating}

```tree research
Hull Plating II | hull-plating, rare | craft 2500 Thulium, 300 s | research 86400 s, 86400 science, 25 Dark Matter | 1 Hull Plating I, 150 Ship Fragment, 20 Reinforced Hull Plate, 6 Power Core, 5 Dark Matter Plate | /wiki/06-Items/Hull-Plating.md#the-three-platings
Hull Plating III | hull-plating, epic | craft 4000 Thulium, 600 s | research 172800 s, 172800 science, 40 Dark Matter | 1 Hull Plating II, 300 Ship Fragment, 40 Reinforced Hull Plate, 12 Power Core, 1 Ancient Control Unit, 8 Dark Matter Plate | /wiki/06-Items/Hull-Plating.md#the-three-platings

Hull Plating II => Hull Plating III
```

### P.E.T. {#tree-p-e-t}

```tree research
P.E.T. Station I | extra, common | craft 100000 Credits, 2000 Thulium, 300 s | research 10800 s, 10800 science | 25 Ship Fragment, 2 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md
P.E.T. Station II | extra, uncommon | craft 300000 Credits, 4000 Thulium, 600 s | research 36000 s, 36000 science | 1 P.E.T. Station I, 35 Ship Fragment, 6 Reinforced Hull Plate, 2 Power Core, 4 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate | /wiki/06-Items/Extras.md
P.E.T. Station III | extra, rare | craft 1100000 Credits, 12000 Thulium, 900 s | research 86400 s, 86400 science | 1 P.E.T. Station II, 60 Ship Fragment, 6 Reinforced Hull Plate, 4 Power Core, 2 Ancient Control Unit, 4 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate | /wiki/06-Items/Extras.md

P.E.T. Station I => P.E.T. Station II => P.E.T. Station III
```

### Laser Ammo {#tree-laser-ammo}

```tree research
Ultra Core | ammo, rare | buy 1 Thulium | craft 320 Credits, 687 Thulium, 600 s, x1000 | research 1800 s, 1800 science | 120 Cataclysite, 90 Quorvium, 4 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-ammunition
Experimental Fusion Core | ammo, epic | craft 9058 Credits, 1315 Thulium, 900 s, x1000 | research 14400 s, 14400 science | 140 Cataclysite, 105 Quorvium, 8 Velkonite Reinforced Plate, 1 Orvium Reinforced Plate | /wiki/06-Items/Lasers.md#laser-ammunition
Siphon Battery II | ammo, rare | craft 250 Thulium, 300 s, x1000 | research 3600 s, 3600 science | 1000 Siphon Battery | /wiki/06-Items/Lasers.md#siphon-battery
Antimatter Battery I | ammo, rare | craft 100 Thulium, 600 s, x1000 | research 10800 s, 10800 science | 1000 Siphon Battery II | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo
Antimatter Battery II | ammo, epic | craft 4740 Credits, 75 Thulium, 900 s, x1000 | research 28800 s, 28800 science | 1000 Antimatter Battery I, 3 Dark Matter | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo
Dark Matter Ammo I | ammo, rare | craft 4873 Credits, 987 Thulium, 300 s, x1000 | research 3600 s, 3600 science | 120 Cataclysite, 90 Quorvium, 1 Dark Matter | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo
Dark Matter Ammo II | ammo, epic | craft 200 Thulium, 900 s, x1000 | research 21600 s, 21600 science | 1000 Dark Matter Ammo I, 4 Dark Matter | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo

Ultra Core => Experimental Fusion Core
Siphon Battery II => Antimatter Battery I => Antimatter Battery II
Dark Matter Ammo I => Dark Matter Ammo II
```

### Modules {#tree-modules}

```tree research
Plating Bar | module, epic | craft 125000 Credits, 750 Thulium, 6000 s | research 54000 s, 20000 science | /wiki/03-Mechanics/Research.md
Shield Block | module, epic | craft 125000 Credits, 750 Thulium, 6000 s | research 54000 s, 20000 science | /wiki/03-Mechanics/Research.md
Absorber T | module, epic | craft 140000 Credits, 840 Thulium, 6720 s | research 61200 s, 22400 science | /wiki/03-Mechanics/Research.md
Shield Pip | module, rare | craft 25000 Credits, 150 Thulium, 1200 s | research 10800 s, 4000 science | /wiki/03-Mechanics/Research.md
Focus Lens | module, epic | craft 135000 Credits, 810 Thulium, 6480 s | research 57600 s, 21600 science | /wiki/03-Mechanics/Research.md
Crit Coil | module, epic | craft 150000 Credits, 900 Thulium, 7200 s | research 64800 s, 24000 science | /wiki/03-Mechanics/Research.md
Penetrator | module, rare | craft 86250 Credits, 518 Thulium, 4140 s | research 36000 s, 13800 science | /wiki/03-Mechanics/Research.md
Drive Line | module, rare | craft 86250 Credits, 518 Thulium, 4140 s | research 36000 s, 13800 science | /wiki/03-Mechanics/Research.md
Loop Engine | module, epic | craft 140000 Credits, 840 Thulium, 6720 s | research 61200 s, 22400 science | /wiki/03-Mechanics/Research.md
Evasion Fin | module, rare | craft 90000 Credits, 540 Thulium, 4320 s | research 39600 s, 14400 science | /wiki/03-Mechanics/Research.md
Flux Cell | module, epic | craft 125000 Credits, 750 Thulium, 6000 s | research 54000 s, 20000 science | /wiki/03-Mechanics/Research.md
Mender | module, epic | craft 150000 Credits, 900 Thulium, 7200 s | research 64800 s, 24000 science | /wiki/03-Mechanics/Research.md
Regen Coil | module, rare | craft 55000 Credits, 330 Thulium, 2640 s | research 25200 s, 8800 science | /wiki/03-Mechanics/Research.md
Aura Bar | module, epic | craft 125000 Credits, 750 Thulium, 6000 s | research 54000 s, 20000 science | /wiki/03-Mechanics/Research.md
```

### Void Forging {#tree-void-forging}

```tree research
Void Alloy | resource, mythical | craft 40000 Credits, 400 Thulium, 300 s | research 86400 s, 86400 science, 10 Dark Matter | 20 Ship Fragment, 7 Reinforced Hull Plate, 2 Velkonite Reinforced Plate, 10 Dark Matter, 3 Revenant Ash | /wiki/06-Items/Resources.md#void-alloy
Void Plate | resource, mythical | craft 100000 Credits, 1000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 14 Reinforced Hull Plate, 4 Power Core, 17 Orvium Reinforced Plate, 3 Dark Matter Plate, 2 Mite Swarm Core, 4 Void Alloy | /wiki/06-Items/Resources.md#void-plate
Abyssal Core | resource, mythical | craft 250000 Credits, 2500 Thulium, 1800 s | research 86400 s, 86400 science, 10 Dark Matter | 10 Power Core, 1 Ancient Control Unit, 2 Lurker Fang, 1 Leviathan Scale, 2 Shade Mask | /wiki/06-Items/Resources.md#abyssal-core
Abyssal Lance | laser, eternal | craft 14000000 Credits, 140000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Helios Beam, 400 Ship Fragment, 112 Reinforced Hull Plate, 40 Power Core, 200 Cataclysite, 40 Dark Matter, 3 Listener Shard, 8 Void Plate, 2 Abyssal Core | /wiki/06-Items/Lasers.md#lasers
Damage Amp V | laser-amp, eternal | craft 7000000 Credits, 70000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Damage Amp IV, 100 Ship Fragment, 28 Reinforced Hull Plate, 100 Cataclysite, 15 Dark Matter, 2 Angler Lure, 3 Void Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp V | laser-amp, eternal | craft 7000000 Credits, 70000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Crit Amp IV, 100 Ship Fragment, 28 Reinforced Hull Plate, 100 Cataclysite, 15 Dark Matter, 2 Angler Lure, 3 Void Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp V | laser-amp, eternal | craft 7000000 Credits, 70000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Penetration Amp IV, 100 Ship Fragment, 28 Reinforced Hull Plate, 60 Cataclysite, 100 Quorvium, 15 Dark Matter, 2 Angler Lure, 3 Void Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Void Aegis Core | shield, eternal | craft 18000000 Credits, 180000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Heavy Shield Core, 300 Ship Fragment, 84 Reinforced Hull Plate, 20 Power Core, 100 Cataclysite, 30 Dark Matter, 5 Revenant Ash, 6 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cores
Capacity Shield Cell V | shield-cell, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Capacity Shield Cell IV, 150 Ship Fragment, 56 Reinforced Hull Plate, 12 Power Core, 80 Cataclysite, 20 Dark Matter, 4 Revenant Ash, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell V | shield-cell, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Absorption Shield Cell IV, 150 Ship Fragment, 56 Reinforced Hull Plate, 12 Power Core, 80 Cataclysite, 20 Dark Matter, 4 Revenant Ash, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cells
Hull Plating IV | hull-plating, eternal | craft 9000000 Credits, 90000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Hull Plating III, 400 Ship Fragment, 140 Reinforced Hull Plate, 30 Power Core, 20 Dark Matter, 2 Leviathan Scale, 5 Void Plate, 1 Abyssal Core | /wiki/06-Items/Hull-Plating.md#the-three-platings
Repair Drone V | extra, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Repair Drone IV, 150 Ship Fragment, 42 Reinforced Hull Plate, 10 Power Core, 10 Dark Matter, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Extras.md#repair-drones
Laser Optics VI | extra, eternal | craft 350000000 Credits, 3500000 Thulium, 14400 s | research 259200 s, 259200 science, 10 Dark Matter | 1 Laser Optics V, 1000 Ship Fragment, 210 Reinforced Hull Plate, 120 Power Core, 56 Orvium Reinforced Plate, 100 Dark Matter, 3 Listener Shard, 20 Void Plate, 3 Abyssal Core | /wiki/06-Items/Extras.md#laser-optics
Engine IV | engine, eternal | craft 18000000 Credits, 180000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Engine III, 300 Ship Fragment, 56 Reinforced Hull Plate, 30 Power Core, 30 Dark Matter, 3 Lurker Fang, 6 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#engines
Impulse Thruster V | thruster, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Impulse Thruster IV, 200 Ship Fragment, 28 Reinforced Hull Plate, 16 Power Core, 15 Dark Matter, 2 Shade Mask, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster V | thruster, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Momentum Thruster IV, 200 Ship Fragment, 28 Reinforced Hull Plate, 16 Power Core, 15 Dark Matter, 2 Shade Mask, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#thrusters
Adaptive Core IV | hybrid-generator, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Adaptive Core III, 200 Ship Fragment, 42 Reinforced Hull Plate, 20 Power Core, 20 Dark Matter, 2 Shade Mask, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Abyssal Drone | drone, eternal | craft 230000000 Credits, 2300000 Thulium, 14400 s | research 259200 s, 259200 science, 10 Dark Matter | 1 Master Drone, 1000 Ship Fragment, 280 Reinforced Hull Plate, 100 Power Core, 100 Dark Matter, 1 Flagship Log, 2 Listener Shard, 15 Void Plate, 4 Abyssal Core | /wiki/06-Items/Drones.md#available-drones
Rivet IV | rocket, eternal | craft 900000 Credits, 9000 Thulium, 600 s, x100 | research 36000 s, 36000 science, 10 Dark Matter | 100 Rivet III, 20 Ship Fragment, 7 Reinforced Hull Plate, 5 Dark Matter, 2 Void Alloy | /wiki/06-Items/Rockets.md#the-twelve-rockets
Lancet IV | rocket, eternal | craft 900000 Credits, 9000 Thulium, 600 s, x100 | research 36000 s, 36000 science, 10 Dark Matter | 100 Lancet III, 20 Ship Fragment, 7 Reinforced Hull Plate, 5 Dark Matter, 2 Void Alloy | /wiki/06-Items/Rockets.md#the-twelve-rockets
Ember IV | rocket, eternal | craft 900000 Credits, 9000 Thulium, 600 s, x100 | research 36000 s, 36000 science, 10 Dark Matter | 100 Ember III, 20 Ship Fragment, 7 Reinforced Hull Plate, 5 Dark Matter, 2 Void Alloy | /wiki/06-Items/Rockets.md#the-twelve-rockets
Scatter IV | rocket, eternal | craft 900000 Credits, 9000 Thulium, 600 s, x100 | research 36000 s, 36000 science, 10 Dark Matter | 100 Scatter III, 20 Ship Fragment, 7 Reinforced Hull Plate, 5 Dark Matter, 2 Void Alloy | /wiki/06-Items/Rockets.md#the-twelve-rockets

Void Alloy => Void Plate
Void Alloy => Abyssal Core
Void Alloy => Rivet IV
Void Alloy => Lancet IV
Void Alloy => Ember IV
Void Alloy => Scatter IV
Void Plate => Abyssal Lance
Void Plate => Damage Amp V
Void Plate => Crit Amp V
Void Plate => Penetration Amp V
Void Plate => Void Aegis Core
Void Plate => Capacity Shield Cell V
Void Plate => Absorption Shield Cell V
Void Plate => Hull Plating IV
Void Plate => Repair Drone V
Void Plate => Laser Optics VI
Void Plate => Engine IV
Void Plate => Impulse Thruster V
Void Plate => Momentum Thruster V
Void Plate => Adaptive Core IV
Void Plate => Abyssal Drone
Abyssal Core => Abyssal Lance
Abyssal Core => Void Aegis Core
Abyssal Core => Capacity Shield Cell V
Abyssal Core => Absorption Shield Cell V
Abyssal Core => Hull Plating IV
Abyssal Core => Repair Drone V
Abyssal Core => Laser Optics VI
Abyssal Core => Engine IV
Abyssal Core => Impulse Thruster V
Abyssal Core => Momentum Thruster V
Abyssal Core => Adaptive Core IV
Abyssal Core => Abyssal Drone
```


<!-- research-tree:end -->

## Ship designs and hull plate slots {#ship-technologies}

The Ships family of the Research view in your Skylab holds two kinds of technology that are not crafts. The tree above leaves them out, because what they open is a slot or a conversion, not an item.

- **Hull plate slots.** One technology for each [hull plate slot](/wiki/06-Items/Hull-Plating.md#hull-plate-slots) of the four ships you craft. Each comes after the one before it, the first after the ship's own technology. In the game a ship's slots are one card with a pip for each.
- **Ship designs.** One technology for each [design](/wiki/03-Mechanics/Ship-Designs.md). Each needs the technology of its ship and the one of the Dark Matter Plate.

Their times, their Dark Matter and the totals are on the [Ship Designs](/wiki/03-Mechanics/Ship-Designs.md#the-technologies) page.

## Skylab modules {#module-technologies}

The Skylab family of the Research view holds one more kind of technology that is not a craft: the levels of the **Engine Module**, the **Defense Module** and the **Radar Module**, which Core level fifteen unlocks. Each level has a technology of its own and is built only after it; the first level of each module asks no Dark Matter and the later ones ask more with every level. The tree above leaves them out, because what they open is a level of a module, not an item. Their Dark Matter is on top of the totals above, and [Dark Matter](/wiki/03-Mechanics/Dark-Matter.md) adds it up. Their times and what each module does are in the [Skylab](/wiki/03-Mechanics/Skylab.md) article.

## Pilot {#pilot-technologies}

The Pilot family of the Research view holds technologies that are not crafts: they make nothing in Assembly. Most of them are **permanent buffs** for you. The tree above leaves them out, because what they open is a buff, not an item.

- **What they cost.** Besides the science and the Dark Matter, a buff asks **credits and Thulium**. The Centre takes all of it when the research starts, and gives all of it back if you cancel before it finishes.
- **They stay.** Like the rest of your research, these technologies stay through the wipe, and so do their buffs.
- **In series.** Every level needs the level before it, and a higher level replaces the lower one: the table shows the total each level gives, not what it adds.
- **Efficient Snacks** (Kabob, Pelmeni, Burger) add hull to every ship you own, in both configurations.
- **Sealed Backdoor** raises the carry limit of every rocket, wherever you buy, make or trade it.
- **Excavator Mining** gives a [giant excavator](/wiki/03-Mechanics/Giant-Excavator.md) that you start a share that it keeps until it rests: every box it lays holds that much more, Thulium and ore alike, whoever starts its later runs, fuels it or picks the boxes up. The excavator keeps the highest share it was given: a pilot with a higher level raises it, and a lower level never lowers it. The excavator's panel shows the share, who gave it and whose run it is.
- **Field Theory** raises the share of every hit that your shields take. A ship with no shield gets nothing.
- **Dormant Knowledge** pays Wipe Points for each level when its research finishes in the Centre, and again after every wipe ([Earning Wipe Points](/wiki/03-Mechanics/Wipe-Timeline.md#earning-wipe-points)). Besides the level before it, it needs a share of the other technologies researched (the Pilot ones count, the five Dormant Knowledge do not), whichever way you got them; the table shows each share, and how many technologies it is.

<!-- research-pilot:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| Technology | What it gives | Needs first | Research time | Dark Matter | Credits | Thulium |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| Efficient Snacks: Kabob | +5,000 hull to all your ships | – | 10 h | 10 | 250,000 | 2,500 |
| Efficient Snacks: Pelmeni | +10,000 hull to all your ships | Efficient Snacks: Kabob | 1 d | 20 | 1,000,000 | 10,000 |
| Efficient Snacks: Burger | +15,000 hull to all your ships | Efficient Snacks: Pelmeni | 2 d | 30 | 3,500,000 | 35,000 |
| Sealed Backdoor I | +25% rocket carry limit | – | 6 h | 5 | 100,000 | 1,000 |
| Sealed Backdoor II | +50% rocket carry limit | Sealed Backdoor I | 10 h | 10 | 300,000 | 3,000 |
| Sealed Backdoor III | +100% rocket carry limit | Sealed Backdoor II | 1 d | 15 | 750,000 | 7,500 |
| Sealed Backdoor IV | +150% rocket carry limit | Sealed Backdoor III | 2 d | 25 | 1,750,000 | 17,500 |
| Sealed Backdoor V | +200% rocket carry limit | Sealed Backdoor IV | 3 d | 40 | 3,500,000 | 35,000 |
| Excavator Mining I | +20% excavator output | – | 1 d | 10 | 500,000 | 5,000 |
| Excavator Mining II | +30% excavator output | Excavator Mining I | 2 d | 20 | 1,500,000 | 15,000 |
| Excavator Mining III | +40% excavator output | Excavator Mining II | 3 d | 30 | 4,000,000 | 40,000 |
| Field Theory I | +4% shield absorption | – | 1 d | 20 | 500,000 | 5,000 |
| Field Theory II | +7% shield absorption | Field Theory I | 2 d | 40 | 1,500,000 | 15,000 |
| Field Theory III | +10% shield absorption | Field Theory II | 3 d | 60 | 5,000,000 | 50,000 |
| Dormant Knowledge I | +50 Wipe Points | 20% of the other technologies (30 of 146) | 1 h | – | – | – |
| Dormant Knowledge II | +50 Wipe Points | Dormant Knowledge I; 40% of the other technologies (59 of 146) | 1 h | – | – | – |
| Dormant Knowledge III | +50 Wipe Points | Dormant Knowledge II; 60% of the other technologies (88 of 146) | 1 h | – | – | – |
| Dormant Knowledge IV | +50 Wipe Points | Dormant Knowledge III; 80% of the other technologies (117 of 146) | 1 h | – | – | – |
| Dormant Knowledge V | +50 Wipe Points | Dormant Knowledge IV; 100% of the other technologies (146 of 146) | 1 h | – | – | – |

<!-- research-pilot:end -->

## All the technologies

<!-- research-technologies:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| Technology | Needs first | Class | Research time | Science | Dark Matter |
| :--- | :--- | :--- | ---: | ---: | ---: |
| [Impulse Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | – | A | 30 min | 1,800 | – |
| [Impulse Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | [Impulse Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | B | 3 h | 10,800 | – |
| [Impulse Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Impulse Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | C | 10 h | 36,000 | 10 |
| [Momentum Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | – | A | 30 min | 1,800 | – |
| [Momentum Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | [Momentum Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | B | 3 h | 10,800 | – |
| [Momentum Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Momentum Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | C | 10 h | 36,000 | 10 |
| [Engine III](/wiki/06-Items/Propulsion.md#engines) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Engine II](/wiki/06-Items/Propulsion.md#engines) | B | 3 h | 10,800 | – |
| [Absorption Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | – | A | 30 min | 1,800 | – |
| [Absorption Shield Cell III](/wiki/06-Items/Shields.md#shield-cells) | [Absorption Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | B | 3 h | 10,800 | – |
| [Absorption Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | [Absorption Shield Cell III](/wiki/06-Items/Shields.md#shield-cells), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10 h | 36,000 | 10 |
| [Capacity Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | – | A | 30 min | 1,800 | – |
| [Capacity Shield Cell III](/wiki/06-Items/Shields.md#shield-cells) | [Capacity Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | B | 3 h | 10,800 | – |
| [Capacity Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | [Capacity Shield Cell III](/wiki/06-Items/Shields.md#shield-cells), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10 h | 36,000 | 10 |
| [Heavy Shield Core](/wiki/06-Items/Shields.md#shield-cores) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | B | 3 h | 10,800 | – |
| [Quantum Laser III](/wiki/06-Items/Lasers.md#lasers) | – | B | 3 h | 10,800 | – |
| [Starfire-III](/wiki/06-Items/Lasers.md#lasers) | [Quantum Laser III](/wiki/06-Items/Lasers.md#lasers) | D | 1 d | 86,400 | 10 |
| [Helios Beam](/wiki/06-Items/Lasers.md#lasers) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Starfire-III](/wiki/06-Items/Lasers.md#lasers) | D | 1 d | 86,400 | 10 |
| [Damage Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Damage Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | C | 10 h | 36,000 | 10 |
| [Crit Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Crit Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | C | 10 h | 36,000 | 10 |
| [Laser Damage Booster II](/wiki/06-Items/Boosters.md#active-boosters) | – | B | 3 h | 10,800 | – |
| [Shield Wall Booster II](/wiki/06-Items/Boosters.md#active-boosters) | – | B | 3 h | 10,800 | – |
| [Hull Plating Booster II](/wiki/06-Items/Boosters.md#active-boosters) | – | B | 3 h | 10,800 | – |
| [Master Drone](/wiki/06-Items/Drones.md#available-drones) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10 h | 36,000 | – |
| [Paragon](/wiki/02-Ships/Paragon.md) | – | B | 6 h | 21,600 | – |
| [Ironclad](/wiki/02-Ships/Ironclad.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 1 d | 86,400 | 10 |
| [Storm](/wiki/02-Ships/Storm.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 1 d | 86,400 | 10 |
| [Wraith](/wiki/02-Ships/Wraith.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 2 d | 172,800 | 10 |
| [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | – | D | 1 d | 86,400 | 10 |
| [N.I.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | – | B | 3 h | 10,800 | – |
| [N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | D | 1 d | 86,400 | 10 |
| [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | – | A | 30 min | 1,800 | – |
| [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | C | 10 h | 36,000 | – |
| [Extra Slots CPU III](/wiki/06-Items/Extras.md#extra-slots-cpus) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | D | 1 d | 86,400 | 10 |
| [Base CPU I](/wiki/06-Items/Extras.md#base-cpus) | – | B | 3 h | 10,800 | – |
| [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | [Base CPU I](/wiki/06-Items/Extras.md#base-cpus), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10 h | 36,000 | – |
| [Jump CPU](/wiki/06-Items/Extras.md#jump-cpu) | [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | D | 1 d | 86,400 | 10 |
| [Auto-Repair CPU](/wiki/06-Items/Extras.md#auto-repair-cpu) | – | B | 6 h | 21,600 | – |
| [Testudo Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10 h | 36,000 | 5 |
| [Bodkin Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Asterism Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 d | 86,400 | 13 |
| [Asterism Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10 h | 36,000 | 5 |
| [Gemini Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | D | 2 d | 172,800 | 20 |
| [Adamant Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10 h | 36,000 | 5 |
| [Ballista Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Bodkin Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 d | 86,400 | 13 |
| [Stiletto Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Gemini Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 2 d | 172,800 | 20 |
| [Rampart Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Sanctum Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 2 d | 172,800 | 20 |
| [Sanctum Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Testudo Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 d | 86,400 | 13 |
| [Shrike Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Centurion Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | C | 10 h | 36,000 | 5 |
| [Culler Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Shrike Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 d | 86,400 | 13 |
| [Redoubt Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Adamant Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 d | 86,400 | 13 |
| [Auger Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Gyre Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 d | 86,400 | 13 |
| [Cordon Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Redoubt Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 d | 86,400 | 13 |
| [Centurion Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10 h | 36,000 | 5 |
| [Gyre Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | D | 1 d | 86,400 | 13 |
| [Damage Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | – | A | 30 min | 1,800 | – |
| [Damage Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Damage Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | B | 3 h | 10,800 | – |
| [Crit Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | – | A | 30 min | 1,800 | – |
| [Crit Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Crit Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | B | 3 h | 10,800 | – |
| [Penetration Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | – | A | 30 min | 1,800 | – |
| [Penetration Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Penetration Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | B | 3 h | 10,800 | – |
| [Penetration Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Penetration Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | C | 10 h | 36,000 | 10 |
| [Hull Plating II](/wiki/06-Items/Hull-Plating.md#the-three-platings) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | D | 1 d | 86,400 | 25 |
| [Hull Plating III](/wiki/06-Items/Hull-Plating.md#the-three-platings) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Hull Plating II](/wiki/06-Items/Hull-Plating.md#the-three-platings) | D | 2 d | 172,800 | 40 |
| [Engine II](/wiki/06-Items/Propulsion.md#engines) | – | A | 30 min | 1,800 | – |
| [Adaptive Core II](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | – | A | 30 min | 1,800 | – |
| [Adaptive Core III](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | [Adaptive Core II](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | B | 3 h | 10,800 | – |
| [Energetic Wall II](/wiki/06-Items/Extras.md#energetic-wall) | – | B | 6 h | 21,600 | – |
| [P.E.T. Station I](/wiki/06-Items/Extras.md) | – | B | 3 h | 10,800 | – |
| [P.E.T. Station II](/wiki/06-Items/Extras.md) | [P.E.T. Station I](/wiki/06-Items/Extras.md) | C | 10 h | 36,000 | – |
| [P.E.T. Station III](/wiki/06-Items/Extras.md) | [P.E.T. Station II](/wiki/06-Items/Extras.md) | D | 1 d | 86,400 | – |
| [Auto-Rocket CPU](/wiki/06-Items/Extras.md#auto-rocket-cpu) | – | C | 10 h | 36,000 | – |
| [Ultra Core](/wiki/06-Items/Lasers.md#laser-ammunition) | – | A | 30 min | 1,800 | – |
| [Experimental Fusion Core](/wiki/06-Items/Lasers.md#laser-ammunition) | [Ultra Core](/wiki/06-Items/Lasers.md#laser-ammunition) | B | 4 h | 14,400 | – |
| [Siphon Battery II](/wiki/06-Items/Lasers.md#siphon-battery) | – | A | 1 h | 3,600 | – |
| [Antimatter Battery I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | [Siphon Battery II](/wiki/06-Items/Lasers.md#siphon-battery) | B | 3 h | 10,800 | – |
| [Antimatter Battery II](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | [Antimatter Battery I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | C | 8 h | 28,800 | – |
| [Dark Matter Ammo I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | – | A | 1 h | 3,600 | – |
| [Dark Matter Ammo II](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | [Dark Matter Ammo I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | B | 6 h | 21,600 | – |
| [Lancet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30 min | 1,800 | – |
| [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3 h | 10,800 | – |
| [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30 min | 1,800 | – |
| [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3 h | 10,800 | – |
| [Ember II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30 min | 1,800 | – |
| [Ember III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Ember II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3 h | 10,800 | – |
| [Scatter II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30 min | 1,800 | – |
| [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Scatter II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3 h | 10,800 | – |
| [Freeze Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4 h | 14,400 | – |
| [EMP Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4 h | 14,400 | – |
| [Shield Breaker](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 6 h | 21,600 | – |
| [Toxic Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4 h | 14,400 | – |
| [Marking Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4 h | 14,400 | – |
| [Cooldown Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | C | 8 h | 28,800 | – |
| [Gravitational N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | [N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | D | 1 d | 86,400 | 10 |
| [Support Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 6 h | 21,600 | – |
| [Rocket Launcher II](/wiki/06-Items/Extras.md) | – | D | 2 d | 172,800 | – |
| [Rocket Launcher III](/wiki/06-Items/Extras.md) | [Rocket Launcher II](/wiki/06-Items/Extras.md) | D | 4 d | 345,600 | – |
| [Rocket Launcher IV](/wiki/06-Items/Extras.md) | [Rocket Launcher III](/wiki/06-Items/Extras.md) | D | 7 d | 604,800 | – |
| [Rocket Launcher V](/wiki/06-Items/Extras.md) | [Rocket Launcher IV](/wiki/06-Items/Extras.md) | D | 10 d | 864,000 | – |
| [Mine II](/wiki/06-Items/Extras.md#mine) | – | B | 3 h | 10,800 | – |
| [Mine III](/wiki/06-Items/Extras.md#mine) | [Mine II](/wiki/06-Items/Extras.md#mine) | B | 6 h | 21,600 | – |
| [Laser Optics I](/wiki/06-Items/Extras.md#laser-optics) | – | B | 3 h | 10,800 | – |
| [Laser Optics II](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics I](/wiki/06-Items/Extras.md#laser-optics) | B | 6 h | 21,600 | – |
| [Laser Optics III](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics II](/wiki/06-Items/Extras.md#laser-optics) | C | 10 h | 36,000 | – |
| [Laser Optics IV](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics III](/wiki/06-Items/Extras.md#laser-optics) | D | 16 h | 57,600 | – |
| [Laser Optics V](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics IV](/wiki/06-Items/Extras.md#laser-optics) | D | 1 d | 86,400 | – |
| [Miyuki](/wiki/02-Ships/Miyuki.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 1 d | 86,400 | 10 |
| [Miyuki II](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki](/wiki/02-Ships/Miyuki.md) | D | 1 d | 86,400 | 10 |
| [Miyuki III](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki II](/wiki/02-Ships/Miyuki.md) | D | 1 d | 86,400 | 10 |
| [Miyuki IV](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki III](/wiki/02-Ships/Miyuki.md) | D | 2 d | 172,800 | 10 |
| [Miyuki V](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki IV](/wiki/02-Ships/Miyuki.md) | D | 2 d | 172,800 | 10 |
| [Organic Scanner I](/wiki/06-Items/Extras.md) | – | A | 30 min | 1,800 | – |
| [Organic Scanner II](/wiki/06-Items/Extras.md) | [Organic Scanner I](/wiki/06-Items/Extras.md) | B | 2 h | 7,200 | – |
| [Plating Bar](/wiki/03-Mechanics/Research.md) | – | D | 15 h | 20,000 | – |
| [Shield Block](/wiki/03-Mechanics/Research.md) | – | D | 15 h | 20,000 | – |
| [Absorber T](/wiki/03-Mechanics/Research.md) | – | D | 17 h | 22,400 | – |
| [Shield Pip](/wiki/03-Mechanics/Research.md) | – | B | 3 h | 4,000 | – |
| [Focus Lens](/wiki/03-Mechanics/Research.md) | – | D | 16 h | 21,600 | – |
| [Crit Coil](/wiki/03-Mechanics/Research.md) | – | D | 18 h | 24,000 | – |
| [Penetrator](/wiki/03-Mechanics/Research.md) | – | C | 10 h | 13,800 | – |
| [Drive Line](/wiki/03-Mechanics/Research.md) | – | C | 10 h | 13,800 | – |
| [Loop Engine](/wiki/03-Mechanics/Research.md) | – | D | 17 h | 22,400 | – |
| [Evasion Fin](/wiki/03-Mechanics/Research.md) | – | D | 11 h | 14,400 | – |
| [Flux Cell](/wiki/03-Mechanics/Research.md) | – | D | 15 h | 20,000 | – |
| [Mender](/wiki/03-Mechanics/Research.md) | – | D | 18 h | 24,000 | – |
| [Regen Coil](/wiki/03-Mechanics/Research.md) | – | C | 7 h | 8,800 | – |
| [Aura Bar](/wiki/03-Mechanics/Research.md) | – | D | 15 h | 20,000 | – |
| [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | – | D | 1 d | 86,400 | 10 |
| [Void Plate](/wiki/06-Items/Resources.md#void-plate) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | D | 1 d | 86,400 | 10 |
| [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core) | [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | D | 1 d | 86,400 | 10 |
| [Abyssal Lance](/wiki/06-Items/Lasers.md#lasers) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Helios Beam](/wiki/06-Items/Lasers.md#lasers), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2 d | 172,800 | 10 |
| [Damage Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Damage Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 d | 86,400 | 10 |
| [Crit Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Crit Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 d | 86,400 | 10 |
| [Penetration Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Penetration Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 d | 86,400 | 10 |
| [Void Aegis Core](/wiki/06-Items/Shields.md#shield-cores) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Heavy Shield Core](/wiki/06-Items/Shields.md#shield-cores), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2 d | 172,800 | 10 |
| [Capacity Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Capacity Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 d | 86,400 | 10 |
| [Absorption Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | [Absorption Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells), [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 d | 86,400 | 10 |
| [Hull Plating IV](/wiki/06-Items/Hull-Plating.md#the-three-platings) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Hull Plating III](/wiki/06-Items/Hull-Plating.md#the-three-platings), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2 d | 172,800 | 10 |
| [Repair Drone V](/wiki/06-Items/Extras.md#repair-drones) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 d | 86,400 | 10 |
| [Laser Optics VI](/wiki/06-Items/Extras.md#laser-optics) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Laser Optics V](/wiki/06-Items/Extras.md#laser-optics), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 3 d | 259,200 | 10 |
| [Engine IV](/wiki/06-Items/Propulsion.md#engines) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Engine III](/wiki/06-Items/Propulsion.md#engines), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2 d | 172,800 | 10 |
| [Impulse Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Impulse Thruster IV](/wiki/06-Items/Propulsion.md#thrusters), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 d | 86,400 | 10 |
| [Momentum Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Momentum Thruster IV](/wiki/06-Items/Propulsion.md#thrusters), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 d | 86,400 | 10 |
| [Adaptive Core IV](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Adaptive Core III](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 d | 86,400 | 10 |
| [Abyssal Drone](/wiki/06-Items/Drones.md#available-drones) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Master Drone](/wiki/06-Items/Drones.md#available-drones), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 3 d | 259,200 | 10 |
| [Rivet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10 h | 36,000 | 10 |
| [Lancet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10 h | 36,000 | 10 |
| [Ember IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Ember III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10 h | 36,000 | 10 |
| [Scatter IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10 h | 36,000 | 10 |

The classes, by research time:

| Class | Research time | Technologies | One after another | Science | Dark Matter |
| :--- | :--- | ---: | ---: | ---: | ---: |
| A | 30 min to 1 h | 18 | 10 h | 36,000 | 0 |
| B | 2 h to 6 h | 39 | 6 d 1 h | 515,200 | 0 |
| C | 7 h to 10 h | 27 | 10 d 23 h | 886,000 | 135 |
| D | 11 h to 10 d | 63 | 93 d 5 h | 7,696,800 | 559 |
| All |  | 147 | 110 d 15 h | 9,134,000 | 694 |

Researched one after another, the whole tree takes 110 d 15 h. With the boost on all the time it takes 55 d 7 h 30 min, which is 56 boosts and 280,000 Thulium; the science is the same.

<!-- research-technologies:end -->

## The CPUs

The new CPUs are researched here too, then made in Assembly. The same table and notes are on the [Extras](/wiki/06-Items/Extras.md#research-cpus) page.

<!-- research-cpus:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| CPU | Research time | Needs first | Thulium to craft | Crafting time |
| :--- | :--- | :--- | ---: | ---: |
| [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | 30 min | – | 12,000 | 5 min |
| [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | 10 h | [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | 30,000 | 10 min |
| [Extra Slots CPU III](/wiki/06-Items/Extras.md#extra-slots-cpus) | 1 d | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | 75,000 | 15 min |
| [Base CPU I](/wiki/06-Items/Extras.md#base-cpus) | 3 h | – | 8,000 | 5 min |
| [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | 10 h | [Base CPU I](/wiki/06-Items/Extras.md#base-cpus), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | 20,000 | 10 min |
| [Jump CPU](/wiki/06-Items/Extras.md#jump-cpu) | 1 d | [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | 40,000 | 15 min |
| [Auto-Repair CPU](/wiki/06-Items/Extras.md#auto-repair-cpu) | 6 h | – | 15,000 | 10 min |
| [Energetic Wall II](/wiki/06-Items/Extras.md#energetic-wall) | 6 h | – | 600 | 2 min |
| [Auto-Rocket CPU](/wiki/06-Items/Extras.md#auto-rocket-cpu) | 10 h | – | 20,000 | 15 min |
| [Mine II](/wiki/06-Items/Extras.md#mine) | 3 h | – | 200 | 2 min |
| [Mine III](/wiki/06-Items/Extras.md#mine) | 6 h | [Mine II](/wiki/06-Items/Extras.md#mine) | 400 | 5 min |
| [Organic Scanner I](/wiki/06-Items/Extras.md) | 30 min | – | 10,000 | 10 min |
| [Organic Scanner II](/wiki/06-Items/Extras.md) | 2 h | [Organic Scanner I](/wiki/06-Items/Extras.md) | 20,000 | 15 min |

None of them is sold in the Shop: research the technology, then make the CPU in Assembly. Point at a CPU in its tree to see what Assembly asks for it.

### Extra Slots CPUs

- **What they do.** Extra Slots CPU I, II and III give every ship 3, 5 and 7 more extra slots, so 6, 8 and 10 in all on a ship that has 3 of its own, and 5, 7 and 9 on one that has 2. A higher CPU replaces the one before it: II does not add to I.
- **Installed, not carried.** An Extra Slots CPU is not an item: when you collect it in Assembly it installs itself in your Skylab, for every ship in both configurations, and it takes no slot. It stays through the wipe.
- **In order.** Craft them one after the other: II only when I is installed, III only when II is installed; until then Assembly tells you which one to install first. The three cost 117,000 Thulium in all: 12,000, 30,000 and 75,000.

### Jump CPU

- **What it does.** It jumps your ship to any company sector of your world, your own company's and the other companies' alike, their home sectors included (`M`, `T` and `G`, sectors 1 to 4), for **500 Thulium** a jump. It has no limit on uses: you only pay the Thulium. It never goes to a Danger Sector (`DS`) or a neutral sector (`N`).
- **The jump.** Press the JMP slot, pick the sector on the Star System map and confirm: the ship charges for 5 seconds, then arrives at a gate of that sector, protected as after any gate jump. The CPU cools down for 30 seconds after you arrive.
- **Not in a fight.** It cannot start within 10 seconds of firing or being hit, and a shot or a hit while it charges cancels the jump; nothing is paid then. You cannot jump while cloaked.
- **Not from a neutral sector:** a pilot in a neutral sector, or with no company, cannot use it.
- It may leave a Danger Sector when you are not in a fight.

### Base CPUs

- **What they do.** They teleport your ship to the base of your company, into the safe zone around its station (`M-1`, `T-1` or `G-1`, the sector with Mission Control), free of Thulium. You start them from the BSE slot of the hotbar.
- **Not in a fight.** A charge of 10 seconds, the same for both. It cannot start within 10 seconds of firing or being hit, while you are cloaked or when you are already inside the safe zone of your base, and a shot or a hit while it charges cancels it.

| CPU | Uses | Cooldown |
| :--- | ---: | ---: |
| [Base CPU I](/wiki/06-Items/Extras.md#base-cpus) | 10 | 10 min |
| [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | 25 | 5 min |

- **Used up, not recharged.** Each use takes one of the CPU's uses, and a CPU with none left is gone: craft a new one. With both fitted, the better one (II) is used first.

### Auto-Repair CPU

- **What it does.** It sends out the Repair Drone fitted in your extra slots by itself, whenever you could have sent it out by hand: your hull is not full, the drone is not already out and 10 seconds have passed since the last hit. There is no hull level to set.
- It takes an extra slot of its own and does nothing without a Repair Drone in an extra slot of the same configuration. It never sends out a Repair Drone in an ability slot (that one is the Emergency Repair button).
- **If you stop the drone by hand,** the CPU leaves it alone until your hull is full again, or until you send the drone out yourself.

### Auto-Rocket CPU

- **What it does.** While it is switched ON and you are in a fight (your lasers are on an alien, an enemy pilot or an asteroid), it fires your armed rocket, the one you fired last, at that target by itself, whenever a press of the Fire Rocket key would work: the rockets' timer is ready and you have one left. The server checks each launch as it checks yours. It spends rockets on an asteroid as it does on a ship, so switch it OFF while you only mine.
- **The switch.** Fit it in an Extras slot and press its ARL slot to switch it ON or OFF. It starts OFF and stays as you left it, also when you sign in again. The slot says ON or OFF and glows when the CPU fires.
- **What it never does.** It never picks a target, never fires from a safe zone or while you are cloaked, and never fires a N.U.K.E. or a N.I.K.E. A rocket you fire yourself always works. With no key, click or mouse move for 3 minutes it waits until you do something.
- **No rockets left.** It tells you once and fires again as soon as you have more.


<!-- research-cpus:end -->
