<!-- wiki-i18n source: ebe3cc8a0d83df4c -->
<!-- wiki-i18n title: Sköldar -->
# Sköldar och försvar {#shields-defense}

Defensiva moduler ger sköldkapacitet, absorberar skada och laddar om ditt försvar.

<!-- item-tree:begin -->
<!-- Generated from server/Data/Seeds/{items,recipes}.json and Resources/Rockets.json by scripts/trees-wiki.sh: don't edit by hand. -->

## Föremålsträd {#item-tree}

Det som Monteringen tillverkar kräver först sin teknologi; håll pekaren över ett föremål för att se hur lång tid forskningen tar. Teknologiträdet, bränslet och boosten: [Forskning](/wiki/03-Mechanics/Research.md).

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

## Sköldkärnor {#shield-cores}

Utrusta sköldkärnor för att skapa aktiva defensiva barriärer, i skeppets generatorplatser eller på dina [drönare](/wiki/03-Mechanics/Drones.md) (en drönarplats räknas som en kärnplats). Observera att tunga sköldar tynger ner din fart. En sköldkärna i en **förmågeplats** ger i stället förmågan **Shield Surge** i kolumnen Specialeffekt, en sköldreparation över tio sekunder, och ger ingen egen sköld (se [Förmågor](/wiki/03-Mechanics/Abilities.md)).

| Namn | Sällsynthet | Kapacitet | Laddningstakt | Absorption | Sköld % | Fart % | Sköldcellsplatser | Specialeffekt | Kostnad |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Light Shield Core** | Skral | 10 000 | 333/s | 45 % | +5 % | −1 % | 1 | Shield Surge I | 20 000 krediter |
| **Basic Shield Core** | Vanlig | 15 000 | 500/s | 50 % | +10 % | −3 % | 2 | Shield Surge II | 2 000 Thulium |
| **Heavy Shield Core** | Sällsynt | 25 000 | 833/s | 55 % | +20 % | −5 % | 3 | Shield Surge III | Kan bara tillverkas |
| **Void Aegis Core** | Evig | 35 000 | 1 166/s | 60 % | +30 % | −5 % | 3 | Shield Surge III | Kan bara tillverkas |

**Heavy Shield Core** tillverkas i [Monteringen](/wiki/06-Items/Overview.md#upgrading-modules) av en Basic Shield Core, med 4 000 Thulium, 30 Cataclysite, 12 Reinforced Hull Plates, 2 Power Cores, 1 Ancient Control Unit och 4 Dark Matter Plates ([Dark Matter och Dark Matter Plates](/wiki/03-Mechanics/Dark-Matter.md)). Den behåller förtrollningsnivån och bonusarna hos den kärna den förbrukar ([Modulupgraderingar](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Ta först av Basic Shield Core från ditt skepp (och ta ut dess celler ur den): en kärna som sitter på ett skepp eller bär celler förbrukas inte.

**Absorption** är den andel av varje träff som dina sköldar tar; skrovet tar resten. En sköld ensam ger **45 till 55 %**, och dess celler lägger till resten: den bästa skölden med de bästa cellerna (en Heavy Shield Core med tre Absorption Shield Cell IV) ger **91 %**, det mest ett skepp har från start. Tre permanenta förstärkningar lägger till det: säsongsbutikens Shield Absorbance Boost (+0,1 punkter per nivå, 100 nivåer, 25 wipepoäng var), Smedjans absorptionsbonusar och Pilot-forskningen Field Theory (+4, +7 eller +10 punkter). Källorna till wipepoäng (upp till 1 105 per wipe, och de börjar om vid varje wipe) räcker i den första wipen till 44 av de 100 nivåerna (+4,4 punkter), vilket med en fullt smidd uppsättning på nivån Uppstigen blir ungefär **106 %**, och ungefär **116 %** med Field Theory III. Värdet är dock inte begränsat till 100 %: en angripares *sköldgenomträngning* dras av från det, så det ett skepp har över 100 % är dess marginal mot genomträngning. Se [Sköldmekanik](/wiki/03-Mechanics/Shields.md#2-shield-absorbance-damage-split-).

---

## Hybridgeneratorer (adaptiva kärnor) {#hybrid-generators-adaptive-cores-}

Adaptiva kärnor fungerar som hybridgeneratorer och kombinerar sköld- och fartförmåga. De tar både styrraketer och sköldceller i sina platser (en modul per plats, av något av slagen). Deras sköld- och fartbonus räknas som en skölds eller en motors (de fyra bästa, gånger platsens andel). De har ingen absorption: de ändrar inte ditt skepps absorption, och celler i dem ger bara kapacitet och laddning. Bara sköldar tar en andel av en träff, så celler i en adaptiv kärna kräver också en sköld på skeppet.

| Namn | Sällsynthet | Sköldbonus % | Fartbonus % | Platser | Specialeffekt | Kostnad |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **Adaptive Core I** | Skral | +4 % | +1,29 % | 1 | — | 100 000 krediter |
| **Adaptive Core II** | Vanlig | +6,4 % | +2,14 % | 2 | — | Kan bara tillverkas |
| **Adaptive Core III** | Sällsynt | +8 % | +2,57 % | 3 | — | Kan bara tillverkas |
| **Adaptive Core IV** | Evig | +9,6 % | +3 % | 3 | — | Kan bara tillverkas |

**Adaptive Core II** tillverkas i [Monteringen](/wiki/06-Items/Overview.md#upgrading-modules) av en Adaptive Core I, med 2 000 Thulium, 60 Ship Fragments, 1 Power Core och 4 Velkonite Reinforced Plates. **Adaptive Core III** tillverkas där av en Adaptive Core II, med 4 000 Thulium, 110 Ship Fragments, 5 Power Cores, 1 Ancient Control Unit och 4 Dark Matter Plates ([Dark Matter och Dark Matter Plates](/wiki/03-Mechanics/Dark-Matter.md)). Var och en behåller förtrollningsnivån och bonusarna hos den kärna den förbrukar ([Modulupgraderingar](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Ta först av kärnan som ska förbrukas från ditt skepp (och ta ut dess styrraketer och celler ur den): en kärna som sitter på ett skepp eller bär moduler förbrukas inte. **Adaptive Core IV** är ett Void-Forged-föremål: Monteringen tillverkar den av en Adaptive Core III, med Void Plates, en Abyssal Core, Dark Matter, 140 000 Thulium och 14 000 000 krediter ([receptet](/wiki/06-Items/Overview.md#upgrading-modules)).

---

## Sköldceller {#shield-cells}

Sköldceller monteras inuti sköldkärnor eller adaptiva kärnor (lika många som kärnans platser) för att förstärka den kärnan. I en sköldkärna höjer de också dess absorption, i punkter, och därmed den andel av varje träff som dina sköldar tar. Det finns två familjer med fem nivåer var: **Capacity Shield Cell** ger mest sköld och laddning, **Absorption Shield Cell** mest absorption (på varje nivå dubbelt så mycket absorption och hälften så mycket sköld och laddning som Capacity på samma nivå). Capacity hjälper ett skepp där skölden avgör striden, Absorption ett skepp där skrovet gör det. En kärna med alla platser fyllda med samma cell: en Light Shield Core (1 plats) ger 48 till 57 %, en Basic Shield Core (2 platser) 56 till 74 % och en Heavy Shield Core (3 platser) 64 till 91 %, från Capacity-celler på nivå I till Absorption-celler på nivå IV. Att ta av kärnan, eller förbruka den som givare i en sammanslagning i [Smedjan](/wiki/06-Items/Forge.md), för tillbaka dess celler till inventariet.

| Namn | Sällsynthet | Kapacitetsökning | Laddningsökning | Absorptionsökning | Kostnad |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Capacity Shield Cell I** | Skral | +4 000 | +250/s | +3 % | 30 000 krediter |
| **Capacity Shield Cell II** | Vanlig | +8 000 | +500/s | +4 % | Kan bara tillverkas |
| **Capacity Shield Cell III** | Sällsynt | +12 000 | +750/s | +5 % | Kan bara tillverkas |
| **Capacity Shield Cell IV** | Episk | +16 000 | +1 000/s | +6 % | Kan bara tillverkas |
| **Capacity Shield Cell V** | Evig | +20 000 | +1 250/s | +7 % | Kan bara tillverkas |
| **Absorption Shield Cell I** | Skral | +2 000 | +125/s | +6 % | 30 000 krediter |
| **Absorption Shield Cell II** | Vanlig | +4 000 | +250/s | +8 % | Kan bara tillverkas |
| **Absorption Shield Cell III** | Sällsynt | +6 000 | +375/s | +10 % | Kan bara tillverkas |
| **Absorption Shield Cell IV** | Episk | +8 000 | +500/s | +12 % | Kan bara tillverkas |
| **Absorption Shield Cell V** | Evig | +10 000 | +625/s | +14 % | Kan bara tillverkas |

Nivå I i varje familj säljs för 30 000 krediter. Nivå II till IV tillverkas i [Monteringen](/wiki/06-Items/Overview.md#upgrading-modules), var och en av cellen i samma familj en nivå under (en Capacity Shield Cell II av en Capacity Shield Cell I, en III av en II, en IV av en III), med Thulium, byte och plåtar: 4 Velkonite Reinforced Plates från din Skylab för nivå II eller III, och 4 Dark Matter Plates och en Ancient Control Unit för nivå IV. En cell byter aldrig familj: du väljer Capacity eller Absorption när du köper nivå I. Den nya cellen behåller förtrollningsnivån och bonusarna hos den cell den förbrukar ([Modulupgraderingar](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Celler passar inte i en [förmågeplats](/wiki/03-Mechanics/Abilities.md); de hör hemma inuti sköldar och adaptiva kärnor.
