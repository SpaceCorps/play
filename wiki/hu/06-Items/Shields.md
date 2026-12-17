<!-- wiki-i18n source: ebe3cc8a0d83df4c -->
<!-- wiki-i18n title: Pajzsok -->
# Pajzsok és védelem {#shields-defense}

A védelmi modulok pajzskapacitást adnak, elnyelik a sebzést, és újratöltik a védelmedet.

<!-- item-tree:begin -->
<!-- Generated from server/Data/Seeds/{items,recipes}.json and Resources/Rockets.json by scripts/trees-wiki.sh: don't edit by hand. -->

## Tárgyfa {#item-tree}

Amit a Gyártás elkészít, ahhoz előbb a technológiája kell; vidd az egeret egy tárgy fölé, hogy lásd, mennyi ideig tart a kutatása. A technológiafa, az üzemanyag és a boost: [Kutatás](/wiki/03-Mechanics/Research.md).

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

## Pajzsmagok {#shield-cores}

Szereld fel a pajzsmagokat aktív védőgátak létrehozásához, a hajód generátorfoglalataiba vagy a [drónjaidra](/wiki/03-Mechanics/Drones.md) (a drón foglalata magfoglalatnak számít). Vedd figyelembe, hogy a nehéz pajzsok lassítják a hajódat. A **képességfoglalatba** tett pajzsmag ehelyett a Különleges hatás oszlopban szereplő **Shield Surge** képességet adja, tíz másodperc alatt lezajló pajzsjavítást, és saját pajzsot nem ad hozzá (lásd: [Képességek](/wiki/03-Mechanics/Abilities.md)).

| Név | Ritkaság | Kapacitás | Töltődési sebesség | Elnyelés | Pajzs % | Sebesség % | Cellafoglalatok | Különleges hatás | Ár |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Light Shield Core** | Silány | 10 000 | 333/mp | 45% | +5% | -1% | 1 | Shield Surge I | 20 000 kredit |
| **Basic Shield Core** | Gyakori | 15 000 | 500/mp | 50% | +10% | -3% | 2 | Shield Surge II | 2 000 Thulium |
| **Heavy Shield Core** | Ritka | 25 000 | 833/mp | 55% | +20% | -5% | 3 | Shield Surge III | Csak gyártható |
| **Void Aegis Core** | Örök | 35 000 | 1 166/mp | 60% | +30% | -5% | 3 | Shield Surge III | Csak gyártható |

A **Heavy Shield Core** a [Gyártásban](/wiki/06-Items/Overview.md#upgrading-modules) készül egy Basic Shield Core-ból, 4 000 Thuliummal, 30 Cataclysite-tal, 12 Reinforced Hull Plate-tel, 2 Power Core-ral, 1 Ancient Control Unittal és 4 Dark Matter Plate-tel ([Dark Matter és Dark Matter Plate-ek](/wiki/03-Mechanics/Dark-Matter.md)). Megtartja az elhasznált mag bűvölési fokozatát és bónuszait ([Modulfejlesztések a Gyártásban](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Előbb vedd le a Basic Shield Core-t a hajóról (és a celláit is vedd ki belőle): az a mag, amely fel van szerelve, vagy cellákat hordoz, nem használódik el.

Az **elnyelés** a találatoknak az a része, amelyet a pajzsaid felfognak; a többit a hajótest kapja. Egy pajzs önmagában **45–55%**, a többit a cellái adják: a legjobb pajzs a legjobb cellákkal (egy Heavy Shield Core három Absorption Shield Cell IV-gyel) **91%**, ennyi a legtöbb, amit egy hajó külön boostok nélkül elér. Ezt három állandó boost növeli tovább: a Szezonbolt Shield Absorbance Boost buffja (szintenként +0,1 pont, 100 szint, szintenként 25 wipe-pont), a Kovácsműhely elnyelési bónuszai és a Pilóta-kutatás Field Theory (+4, +7 vagy +10 pont). A wipe-pontok forrásai (wipe-onként legfeljebb 1 105, és minden wipe-nál újra indulnak) az első wipe-ban a 100 szintből 44-at vesznek meg (+4,4 pont), ami egy teljesen kikovácsolt Felemelkedett fokozatú összeállítással körülbelül **106%**, a Field Theory III-mal pedig körülbelül **116%**. A jellemzőnek azonban nincs 100%-nál felső határa: a támadó *pajzsáthatolását* levonják belőle, ezért ami egy hajónál 100% fölött van, az a tartaléka az áthatolással szemben. Lásd: [Pajzsmechanika](/wiki/03-Mechanics/Shields.md#2-shield-absorbance-damage-split-).

---

## Hibridgenerátorok (adaptív magok) {#hybrid-generators-adaptive-cores-}

Az adaptív magok hibridgenerátorként működnek, a pajzs és a sebesség képességeit egyesítik. Foglalataikba fúvókákat és pajzscellákat is fogadnak (foglalatonként egy modul, bármelyik fajtából). A Pajzsbónuszuk és a Sebességbónuszuk úgy számít, mint egy pajzsé vagy egy hajtóműé (a négy legjobb, a foglalat arányával szorozva). Nincs elnyelésük: nem változtatják a hajód elnyelését, és a bennük lévő cellák csak kapacitást és töltődést adnak. A találatokból csak a pajzsok fognak fel részt, ezért az adaptív magban lévő celláknak a hajón pajzs is kell.

| Név | Ritkaság | Pajzsbónusz % | Sebességbónusz % | Foglalatok | Különleges hatás | Ár |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **Adaptive Core I** | Silány | +4% | +1,29% | 1 | — | 100 000 kredit |
| **Adaptive Core II** | Gyakori | +6,4% | +2,14% | 2 | — | Csak gyártható |
| **Adaptive Core III** | Ritka | +8% | +2,57% | 3 | — | Csak gyártható |
| **Adaptive Core IV** | Örök | +9,6% | +3% | 3 | — | Csak gyártható |

Az **Adaptive Core II** a [Gyártásban](/wiki/06-Items/Overview.md#upgrading-modules) készül egy Adaptive Core I-ből, 2 000 Thuliummal, 60 Ship Fragmenttel, 1 Power Core-ral és 4 Velkonite Reinforced Plate-tel. Az **Adaptive Core III** ott készül egy Adaptive Core II-ből, 4 000 Thuliummal, 110 Ship Fragmenttel, 5 Power Core-ral, 1 Ancient Control Unittal és 4 Dark Matter Plate-tel ([Dark Matter és Dark Matter Plate-ek](/wiki/03-Mechanics/Dark-Matter.md)). Mindkettő megtartja az elhasznált mag bűvölési fokozatát és bónuszait ([Modulfejlesztések a Gyártásban](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Előbb vedd le a hajóról az elhasználandó magot (és a fúvókáit és celláit is vedd ki belőle): az a mag, amely fel van szerelve, vagy modulokat hordoz, nem használódik el. Az **Adaptive Core IV** Void-Forged tárgy: a Gyártás egy Adaptive Core III-ból készíti, Void Plate-ekből, egy Abyssal Core-ból, Dark Matterből, 140 000 Thuliumból és 14 000 000 kreditből ([a recept](/wiki/06-Items/Overview.md#upgrading-modules)).

---

## Pajzscellák {#shield-cells}

A pajzscellákat pajzsmagokba vagy adaptív magokba szereled (annyit, ahány foglalata a magnak van), hogy erősítsék az adott magot. Egy pajzsmagban az elnyelését is növelik, pontokban, és vele azt a részt, amelyet a pajzsaid fognak fel minden találatból. Két család van, mindkettő öt szintből áll: a **Capacity** cellák adják a legtöbb pajzsot és töltődést, az **Absorption** cellák a legtöbb elnyelést (minden szinten kétszer annyi elnyelést és feleannyi pajzsot és töltődést, mint az azonos szintű Capacity). A Capacity azoknak a hajóknak segít, amelyeknél a pajzs dönti el a harcot, az Absorption azoknak, amelyeknél a hajótest. Egy mag, amelynek minden foglalatát ugyanolyan cella tölti ki: egy Light Shield Core (1 foglalat) 48–57%, egy Basic Shield Core (2 foglalat) 56–74%, egy Heavy Shield Core (3 foglalat) 64–91%, az I. szintű Capacity celláktól a IV. szintű Absorption cellákig. Ha leszereled a magot, vagy a [Kovácsműhely](/wiki/06-Items/Forge.md) összevonásánál donorként elhasználod, a cellái visszakerülnek a leltárba.

| Név | Ritkaság | Kapacitásnövelés | Töltődésnövelés | Elnyelésnövelés | Ár |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Capacity Shield Cell I** | Silány | +4 000 | +250/mp | +3% | 30 000 kredit |
| **Capacity Shield Cell II** | Gyakori | +8 000 | +500/mp | +4% | Csak gyártható |
| **Capacity Shield Cell III** | Ritka | +12 000 | +750/mp | +5% | Csak gyártható |
| **Capacity Shield Cell IV** | Epikus | +16 000 | +1 000/mp | +6% | Csak gyártható |
| **Capacity Shield Cell V** | Örök | +20 000 | +1 250/mp | +7% | Csak gyártható |
| **Absorption Shield Cell I** | Silány | +2 000 | +125/mp | +6% | 30 000 kredit |
| **Absorption Shield Cell II** | Gyakori | +4 000 | +250/mp | +8% | Csak gyártható |
| **Absorption Shield Cell III** | Ritka | +6 000 | +375/mp | +10% | Csak gyártható |
| **Absorption Shield Cell IV** | Epikus | +8 000 | +500/mp | +12% | Csak gyártható |
| **Absorption Shield Cell V** | Örök | +10 000 | +625/mp | +14% | Csak gyártható |

Az egyes családok I. szintjét 30 000 kreditért árulják. A II–IV. szintet a [Gyártásban](/wiki/06-Items/Overview.md#upgrading-modules) készíted el, mindegyiket az azonos család eggyel alacsonyabb szintű cellájából (egy Capacity Shield Cell II-t egy Capacity Shield Cell I-ből, a III-at a II-ből, a IV-et a III-ból), Thuliumból, zsákmányból és lemezekből: a II. vagy a III. szinthez 4 Velkonite Reinforced Plate a Skylabodból, a IV. szinthez 4 Dark Matter Plate és egy Ancient Control Unit. Egy cella soha nem vált családot: a Capacity és az Absorption között az I. szint megvásárlásakor döntesz. Az új cella megtartja az elhasznált cella bűvölési fokozatát és bónuszait ([Modulfejlesztések a Gyártásban](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). A cellák nem illenek [képességfoglalatba](/wiki/03-Mechanics/Abilities.md); pajzsokba és adaptív magokba valók.
