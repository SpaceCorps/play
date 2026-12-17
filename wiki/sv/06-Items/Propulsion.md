<!-- wiki-i18n source: 9ead3d31bf4cc109 -->
<!-- wiki-i18n title: Framdrivning -->
# Framdrivning och fart {#propulsion-speed}

Framdrivningssystem avgör ditt skepps hastighet och manövrerbarhet.

## På en minut {#in-one-minute}

- **Motorer ger fart, styrraketer sitter inuti dem och höjer den.** En motor rymmer en till tre styrraketer (en Engine I en, en Engine II två, en Engine III och en Engine IV tre), och det gör en adaptiv kärna också (dess nivå säger hur många).
- **Två familjer med fem nivåer var.** Impulse Thruster ger mest fast fart. Momentum Thruster ger mindre fast fart och multiplicerar farten mer. I båda familjerna är varje nivå bättre än den under, i båda talen.
- **Vilken var.** Som tumregel sätter du Momentum i en full Engine III eller IV (tre styrraketer) och Impulse i en adaptiv kärna; i de mindre motorerna ligger de två nära varandra på nivå I och II, och från nivå III leder Impulse. [Tabellen nedan](#which-thruster-where) har siffrorna. Den snabbaste motorn, en Engine IV med tre Momentum Thruster V, ger 63,3.
- **Så får du dem.** Nivå I i varje familj kostar 20 000 krediter. Nivå II till V tillverkas i Monteringen, var och en av nivån under, och en styrraket byter aldrig familj.

<!-- item-tree:begin -->
<!-- Generated from server/Data/Seeds/{items,recipes}.json and Resources/Rockets.json by scripts/trees-wiki.sh: don't edit by hand. -->

## Föremålsträd {#item-tree}

Det som Monteringen tillverkar kräver först sin teknologi; håll pekaren över ett föremål för att se hur lång tid forskningen tar. Teknologiträdet, bränslet och boosten: [Forskning](/wiki/03-Mechanics/Research.md).

```tree
Engine I | engine, shoddy | buy 20000 Credits | /wiki/06-Items/Propulsion.md#engines
Engine II | engine, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Engine I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#engines
Engine III | engine, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Engine II, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#engines
Engine IV | engine, eternal | craft 18000000 Credits, 180000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Engine III, 300 Ship Fragment, 56 Reinforced Hull Plate, 30 Power Core, 30 Dark Matter, 3 Lurker Fang, 6 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#engines
Impulse Thruster I | thruster, shoddy | buy 20000 Credits | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster I | thruster, shoddy | buy 20000 Credits | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster II | thruster, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Impulse Thruster I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster II | thruster, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Momentum Thruster I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster III | thruster, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Impulse Thruster II, 80 Ship Fragment, 4 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster III | thruster, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Momentum Thruster II, 80 Ship Fragment, 4 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster IV | thruster, epic | craft 4000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Impulse Thruster III, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster IV | thruster, epic | craft 4000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Momentum Thruster III, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster V | thruster, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Impulse Thruster IV, 200 Ship Fragment, 28 Reinforced Hull Plate, 16 Power Core, 15 Dark Matter, 2 Shade Mask, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster V | thruster, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Momentum Thruster IV, 200 Ship Fragment, 28 Reinforced Hull Plate, 16 Power Core, 15 Dark Matter, 2 Shade Mask, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#thrusters

Engine I => Engine II => Engine III => Engine IV
Impulse Thruster I => Impulse Thruster II => Impulse Thruster III => Impulse Thruster IV => Impulse Thruster V
Momentum Thruster I => Momentum Thruster II => Momentum Thruster III => Momentum Thruster IV => Momentum Thruster V
```
<!-- item-tree:end -->

## Motorer {#engines}

Motorer är skeppets främsta källa till framdrivning. En motor i en **förmågeplats** ger i stället förmågan **Afterburner** i kolumnen Specialeffekt, en fartstöt i femton sekunder (längre med fler motorer), och ger ingen egen framdrivning (se [Förmågor](/wiki/03-Mechanics/Abilities.md)).

| Namn | Sällsynthet | Grundhastighet | Fartbonus % | Sköldbonus % | Platser | Specialeffekt | Kostnad |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **Engine I** | Skral | +3,75 | +1,6 % | −2 % | 1 | Afterburner I | 20 000 krediter |
| **Engine II** | Vanlig | +7,5 | +2,4 % | −8 % | 2 | Afterburner II | Kan bara tillverkas |
| **Engine III** | Sällsynt | +11,25 | +3,2 % | −15 % | 3 | Afterburner III | Kan bara tillverkas |
| **Engine IV** | Evig | +15 | +4 % | −15 % | 3 | Afterburner IV | Kan bara tillverkas |

**Engine II** tillverkas i [Monteringen](/wiki/06-Items/Overview.md#upgrading-modules) av en Engine I, med 2 000 Thulium, 60 Ship Fragments, 1 Power Core och 4 Velkonite Reinforced Plates. **Engine III** tillverkas där av en Engine II, med 4 000 Thulium, 110 Ship Fragments, 5 Power Cores, 1 Ancient Control Unit och 4 Dark Matter Plates ([Dark Matter och Dark Matter Plates](/wiki/03-Mechanics/Dark-Matter.md)). Var och en behåller förtrollningsnivån och bonusarna hos den motor den förbrukar ([Modulupgraderingar](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Ta först av motorn som ska förbrukas från ditt skepp (och ta ut dess styrraketer ur den): en motor som sitter på ett skepp eller bär styrraketer förbrukas inte. **Engine IV** är ett Void-Forged-föremål: Monteringen tillverkar den av en Engine III, med Void Plates, en Abyssal Core, Dark Matter, 180 000 Thulium och 18 000 000 krediter ([receptet](/wiki/06-Items/Overview.md#upgrading-modules)).

Motorernas sköldbonus finns i föremålsdatan, men spelet har aldrig tillämpat den: motorer försvagar inte dina sköldar, och föremålskorten utelämnar den.

---

## Styrraketer {#thrusters}

Styrraketer sätts inuti motorer eller adaptiva kärnor för att höja farten de ger. Det finns två familjer med fem nivåer var: **Impulse Thruster** ger mest fast fart och multiplicerar farten hos motorn de sitter i lite, **Momentum Thruster** ger mindre fast fart, men multiplicerar den mer. I båda familjerna är varje nivå bättre än den under, både i fast fart och i multiplikator. En motor (eller adaptiv kärna) med styrraketer ger **sin egen grundhastighet plus styrraketernas fasta fartökningar, alltihop gånger styrraketernas fartmultiplikatorer multiplicerade med varandra** ([så beräknas hastigheten](/wiki/03-Mechanics/Speed.md)): en Engine IV med tre Momentum Thruster V ger (15 + 3 x 11,135) x 1,0935 x 1,0935 x 1,0935 = 63,3, med tre Impulse Thruster V (15 + 3 x 14,025) x 1,02975 x 1,02975 x 1,02975 = 62,3, och en Adaptive Core II med två Impulse Thruster IV ger (0 + 2 x 12,856) x 1,02603 x 1,02603 = 27,1 (24,8 med två Momentum Thruster IV).

| Namn | Sällsynthet | Fast fartökning | Fartmultiplikator | Kostnad |
| :--- | :--- | :---: | :---: | :--- |
| **Impulse Thruster I** | Skral | +3,896 | ×1,01488 | 20 000 krediter |
| **Impulse Thruster II** | Vanlig | +7,792 | ×1,01859 | Kan bara tillverkas |
| **Impulse Thruster III** | Sällsynt | +11,688 | ×1,02231 | Kan bara tillverkas |
| **Impulse Thruster IV** | Episk | +12,856 | ×1,02603 | Kan bara tillverkas |
| **Impulse Thruster V** | Evig | +14,025 | ×1,02975 | Kan bara tillverkas |
| **Momentum Thruster I** | Skral | +3,657 | ×1,04315 | 20 000 krediter |
| **Momentum Thruster II** | Vanlig | +7,315 | ×1,05035 | Kan bara tillverkas |
| **Momentum Thruster III** | Sällsynt | +10,16 | ×1,06473 | Kan bara tillverkas |
| **Momentum Thruster IV** | Episk | +10,647 | ×1,07912 | Kan bara tillverkas |
| **Momentum Thruster V** | Evig | +11,135 | ×1,0935 | Kan bara tillverkas |

### Vilken styrraket var {#which-thruster-where}

Impulse ger mer fast fart, Momentum multiplicerar mer, så vilken familj som är snabbast beror på vad motorn redan ger. Fast fart räknas mest där det finns lite fart att multiplicera: i en adaptiv kärna (den har ingen egen fart) och i en motor med en eller två styrraketer. En multiplikator räknas mest i en full Engine III eller IV, där det finns mycket fart att multiplicera, och där vinner Momentum på varje nivå. Farten som var och en ger med styrraketer på nivå IV i alla platser:

| Var styrraketerna sitter | Med Impulse Thruster IV | Med Momentum Thruster IV | Snabbast |
| :--- | :---: | :---: | :--- |
| Engine I, 1 styrraket | 17,0 | 15,5 | Impulse |
| Engine II, 2 styrraketer | 35,0 | 33,5 | Impulse |
| Engine III, 1 styrraket | 24,7 | 23,6 | Impulse |
| Engine III, 2 styrraketer | 38,9 | 37,9 | Impulse |
| Engine III, 3 styrraketer | 53,8 | 54,3 | Momentum |
| Adaptive Core II, 2 styrraketer | 27,1 | 24,8 | Impulse |

- **Lägre nivåer.** Från nivå III leder Impulse överallt utom i en full Engine III eller IV, med 0,1 till 3,1. På nivå I och II skiljer familjerna högst en punkt utanför en full Engine III eller IV: Impulse ligger före eller jämnt i en Engine I och i en Adaptive Core I eller II, Momentum ligger före eller jämnt i en Engine III eller IV med en eller två styrraketer, i en Engine II med två och i en Adaptive Core III. Undantaget är en full Engine III eller IV: där leder Momentum på varje nivå, med 0,2 till 2,2.
- **Den snabbaste motorn.** En Engine IV med tre Momentum Thruster V: 63,3, lite över en Impulse och två Momentum Thruster V (63,2) eller tre Impulse (62,3).

En bonus på en styrrakets fartmultiplikator från [Smedjan](/wiki/06-Items/Forge.md) ökar delen över 1 (en bonus på +15 % på ×1,0935 ger ×1,1075), och Smedjan slumpar ingen bonus på en multiplikator på ×1,04 eller lägre: på en Impulse Thrusters ×1,01488 till ×1,02975 skulle den ge under 0,005 (+15 % på ×1,02975 ger ×1,034). En Impulse Thruster rymmer en bonus (sin fasta fart), en Momentum Thruster två.

Nivå I i varje familj säljs för 20 000 krediter. Nivå II till V tillverkas i [Monteringen](/wiki/06-Items/Overview.md#upgrading-modules), var och en av styrraketen i samma familj en nivå under (en Impulse Thruster II av en Impulse Thruster I, en III av en II, en IV av en III), med Thulium, byte och plåtar: 4 Velkonite Reinforced Plates från din Skylab för nivå II eller III, och 4 Dark Matter Plates och en Ancient Control Unit för nivå IV. En styrraket byter aldrig familj: du väljer Impulse eller Momentum när du köper nivå I. Var och en behåller förtrollningsnivån och bonusarna hos den styrraket den förbrukar ([Modulupgraderingar](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Styrraketer passar inte i en [förmågeplats](/wiki/03-Mechanics/Abilities.md); de hör hemma inuti motorer och adaptiva kärnor. Nivå V är Void-Forged: Monteringen tillverkar den av styrraketen på nivå IV i samma familj, med Void Plates, en Abyssal Core, Dark Matter, 90 000 Thulium och 9 000 000 krediter.

### Köra ifrån utomjordingar {#outrunning-aliens}

Utomjordingarnas fart är 120 (Seeker), 160 (Phantasm), 175 (Bulwark), 180 (Goombah) och 230 (Crystalys). En Ostirion (grundfart 260) med en Engine II och två styrraketer når fart 282,4 med Impulse Thruster I, 290,8 med II, 299,3 med III, 302,0 med IV och 304,8 med V: varje nivå kör ifrån Crystalys, till och med Impulse Thruster I som går att köpa. Momentum Thruster flyger inom tre punkter från det på det skeppet (282,7 med en Momentum Thruster I; sedan 291,2, 298,5, 300,6 och 302,7 med II till V): varje nivå i båda familjerna ligger över en Crystalys, med minst 52,4.
