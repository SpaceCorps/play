# Shields & Defense

Defensive modules provide shield capacity, absorb damage, and recharge your defenses.

<!-- item-tree:begin -->
<!-- Generated from server/Data/Seeds/{items,recipes}.json and Resources/Rockets.json by scripts/trees-wiki.sh: don't edit by hand. -->

## Item tree

What Assembly makes needs its technology first; point at an item to see how long it takes to research. The technology tree, the fuel and the boost: [Research](/wiki/03-Mechanics/Research.md).

```tree
Light Shield Core | shield, shoddy | buy 20000 Credits | /wiki/06-Items/Shields.md#shield-cores
Basic Shield Core | shield, common | buy 2000 Thulium | /wiki/06-Items/Shields.md#shield-cores
Heavy Shield Core | shield, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Basic Shield Core, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cores
Void Aegis Core | shield, eternal | craft 18000000 Credits, 180000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Heavy Shield Core, 300 Ship Fragment, 84 Reinforced Hull Plate, 20 Power Core, 100 Cataclysite, 30 Dark Matter, 5 Revenant Ash, 6 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cores
Adaptive Core I | hybrid-generator, shoddy | buy 100000 Credits | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Adaptive Core II | hybrid-generator, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Adaptive Core I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Adaptive Core III | hybrid-generator, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Adaptive Core II, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Adaptive Core IV | hybrid-generator, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Adaptive Core III, 200 Ship Fragment, 42 Reinforced Hull Plate, 20 Power Core, 20 Dark Matter, 2 Shade Mask, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Absorption Shield Cell I | shield-cell, shoddy | buy 30000 Credits | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell I | shield-cell, shoddy | buy 30000 Credits | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell II | shield-cell, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Absorption Shield Cell I, 50 Ship Fragment, 8 Reinforced Hull Plate, 20 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell II | shield-cell, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Capacity Shield Cell I, 50 Ship Fragment, 8 Reinforced Hull Plate, 20 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell III | shield-cell, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Absorption Shield Cell II, 50 Ship Fragment, 10 Reinforced Hull Plate, 2 Power Core, 25 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell III | shield-cell, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Capacity Shield Cell II, 50 Ship Fragment, 10 Reinforced Hull Plate, 2 Power Core, 25 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell IV | shield-cell, epic | craft 5000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Absorption Shield Cell III, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell IV | shield-cell, epic | craft 5000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Capacity Shield Cell III, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell V | shield-cell, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Capacity Shield Cell IV, 150 Ship Fragment, 56 Reinforced Hull Plate, 12 Power Core, 80 Cataclysite, 20 Dark Matter, 4 Revenant Ash, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell V | shield-cell, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Absorption Shield Cell IV, 150 Ship Fragment, 56 Reinforced Hull Plate, 12 Power Core, 80 Cataclysite, 20 Dark Matter, 4 Revenant Ash, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cells

Light Shield Core -> Basic Shield Core => Heavy Shield Core => Void Aegis Core
Adaptive Core I => Adaptive Core II => Adaptive Core III => Adaptive Core IV
Absorption Shield Cell I => Absorption Shield Cell II => Absorption Shield Cell III => Absorption Shield Cell IV => Absorption Shield Cell V
Capacity Shield Cell I => Capacity Shield Cell II => Capacity Shield Cell III => Capacity Shield Cell IV => Capacity Shield Cell V
```
<!-- item-tree:end -->

## Shield Cores

Equip shield cores to generate active defensive barriers, in your ship's generator slots or on your [drones](/wiki/03-Mechanics/Drones.md) (a drone's slot counts as a core slot). Note that heavy shields weigh down your speed. A shield core in an **ability slot** instead gives you the **Shield Surge** in the Special Effect column, a shield repair over ten seconds, and adds no shield of its own (see [Abilities](/wiki/03-Mechanics/Abilities.md)).

| Name | Rarity | Capacity | Recharge Rate | Absorbance | Shield % | Speed % | Cell Slots | Special Effect | Cost |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Light Shield Core** | Shoddy | 10,000 | 333/s | 45% | +5% | -1% | 1 | Shield Surge I | 20,000 Credits |
| **Basic Shield Core** | Common | 15,000 | 500/s | 50% | +10% | -3% | 2 | Shield Surge II | 2,000 Thulium |
| **Heavy Shield Core** | Rare | 25,000 | 833/s | 55% | +20% | -5% | 3 | Shield Surge III | Craftable Only |
| **Void Aegis Core** | Eternal | 35,000 | 1,166/s | 60% | +30% | -5% | 3 | Shield Surge III | Craftable Only |

The **Heavy Shield Core** is made in [Assembly](/wiki/06-Items/Overview.md#upgrading-modules) from a Basic Shield Core, with 4,000 Thulium, 30 Cataclysite, 12 Reinforced Hull Plates, 2 Power Cores, 1 Ancient Control Unit and 4 Dark Matter Plates ([Dark Matter and Dark Matter Plates](/wiki/03-Mechanics/Dark-Matter.md)). It keeps the enchant tier and the buffs of the core it uses up ([Module upgrades](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Take the Basic Shield Core off your ship (and its cells out of it) first: a core that is fitted or holds cells is not used up.

**Absorbance** is the share of each hit your shields take; the hull takes the rest. A shield alone is **45 to 55%**, and its cells add the rest: the best shield with the best cells (a Heavy Shield Core with three Absorption Shield Cell IVs) is **91%**, the most a ship has out of the box. Three permanent boosts add to that: the Shield Absorbance Boost of the Season Store (+0.1 points a level, 100 levels, 25 Wipe Points each), the Forge's absorbance buffs and the Pilot research Field Theory (+4, +7 or +10 points). The sources of Wipe Points (up to 1,105 in a wipe, and they start again at every wipe) buy 44 of those 100 levels (+4.4 points) in the first wipe, which with a fully forged Ascendant set is about **106%**, and about **116%** with Field Theory III. The stat is not capped at 100%, though: an attacker's *shield penetration* is taken off it, so what a ship has over 100% is its margin against penetration. See [Shield Mechanics](/wiki/03-Mechanics/Shields.md#2-shield-absorbance-damage-split-).

---

## Hybrid Generators (Adaptive Cores)

Adaptive cores act as hybrid generators, combining shield and speed capabilities. They accept both Thrusters and Shield Cells in their slots (one module per slot, of either kind). Their Shield and Speed Bonus count like a shield's or an engine's (the four best, times the slot's share). They have no absorbance: they don't change your ship's absorbance, and cells in them add capacity and recharge only. Only shields take a share of a hit, so cells in an Adaptive Core need a shield on the ship too.

| Name | Rarity | Shield Bonus % | Speed Bonus % | Slots | Special Effect | Cost |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **Adaptive Core I** | Shoddy | +4% | +1.29% | 1 | — | 100,000 Credits |
| **Adaptive Core II** | Common | +6.4% | +2.14% | 2 | — | Craftable Only |
| **Adaptive Core III** | Rare | +8% | +2.57% | 3 | — | Craftable Only |
| **Adaptive Core IV** | Eternal | +9.6% | +3% | 3 | — | Craftable Only |

The **Adaptive Core II** is made in [Assembly](/wiki/06-Items/Overview.md#upgrading-modules) from an Adaptive Core I, with 2,000 Thulium, 60 Ship Fragments, 1 Power Core and 4 Velkonite Reinforced Plates. The **Adaptive Core III** is made there from an Adaptive Core II, with 4,000 Thulium, 110 Ship Fragments, 5 Power Cores, 1 Ancient Control Unit and 4 Dark Matter Plates ([Dark Matter and Dark Matter Plates](/wiki/03-Mechanics/Dark-Matter.md)). Each keeps the enchant tier and the buffs of the core it uses up ([Module upgrades](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Take the core you use up off your ship (and its thrusters and cells out of it) first: a core that is fitted or holds modules is not used up. The **Adaptive Core IV** is a Void-Forged item: Assembly makes it from an Adaptive Core III, with Void Plates, an Abyssal Core, Dark Matter, 140,000 Thulium and 14,000,000 Credits ([the recipe](/wiki/06-Items/Overview.md#upgrading-modules)).

---

## Shield Cells

Shield Cells are fitted inside Shield Cores or Adaptive Cores (as many as the core's slots) to boost that core. In a Shield Core they raise its absorbance too, in points, and with it the share of each hit your shields take. There are two families of five tiers each: the **Capacity Shield Cells** add the most shield and recharge, the **Absorption Shield Cells** the most absorbance (at every tier twice the absorbance and half the shield and recharge of the Capacity cell of that tier). Capacity helps a ship whose shield ends the fight, Absorption a ship whose hull ends it. A core with all its slots full of one cell: a Light Shield Core (1 slot) is 48 to 57%, a Basic Shield Core (2 slots) 56 to 74% and a Heavy Shield Core (3 slots) 64 to 91%, from tier I Capacity cells to tier IV Absorption cells. Unequipping the core, or using it up as the donor of a [Forge](/wiki/06-Items/Forge.md) merge, returns its cells to the inventory.

| Name | Rarity | Capacity Boost | Recharge Boost | Absorbance Boost | Cost |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Capacity Shield Cell I** | Shoddy | +4,000 | +250/s | +3% | 30,000 Credits |
| **Capacity Shield Cell II** | Common | +8,000 | +500/s | +4% | Craftable Only |
| **Capacity Shield Cell III** | Rare | +12,000 | +750/s | +5% | Craftable Only |
| **Capacity Shield Cell IV** | Epic | +16,000 | +1,000/s | +6% | Craftable Only |
| **Capacity Shield Cell V** | Eternal | +20,000 | +1,250/s | +7% | Craftable Only |
| **Absorption Shield Cell I** | Shoddy | +2,000 | +125/s | +6% | 30,000 Credits |
| **Absorption Shield Cell II** | Common | +4,000 | +250/s | +8% | Craftable Only |
| **Absorption Shield Cell III** | Rare | +6,000 | +375/s | +10% | Craftable Only |
| **Absorption Shield Cell IV** | Epic | +8,000 | +500/s | +12% | Craftable Only |
| **Absorption Shield Cell V** | Eternal | +10,000 | +625/s | +14% | Craftable Only |

Tier I of each family is sold for 30,000 Credits. Tiers II to IV are made in [Assembly](/wiki/06-Items/Overview.md#upgrading-modules), each from the cell of the same family one tier below (a Capacity Shield Cell II from a Capacity Shield Cell I, a III from a II, a IV from a III), with Thulium, drops and plates: 4 Velkonite Reinforced Plates from your Skylab for tier II or III, and 4 Dark Matter Plates and an Ancient Control Unit for tier IV. A cell never changes family: you choose Capacity or Absorption when you buy tier I. The new cell keeps the enchant tier and the buffs of the cell it uses up ([Module upgrades](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Cells don't fit an [ability slot](/wiki/03-Mechanics/Abilities.md); they belong inside shields and Adaptive Cores.
