<!-- wiki-i18n source: 2fd2ae37d0a1a10c -->
<!-- wiki-i18n title: Modultér -->
# Modultér {#module-bay}

Minden hajótípusnak van egy **modulrácsa**. A cellákat a hajószint nyitja meg, és ezekbe szerelsz be **modulokat**. A modul olyan tárgy, amely addig ad bónuszt a hajódnak, amíg a rácsban áll. Nyisd meg az állomáson a [Hangárt](/wiki/03-Mechanics/Hangar.md), és válaszd a **Modulok** nézetet. A nézet akkor jelenik meg, ha a szervereden van Modultér, a repülés közbeni Hangár-ablakban pedig nincs: modult csak dokkolva lehet cserélni.

<!-- wiki-search: modul; modulok; modultér; modulrács; rács; cella; cellák; hajószint; hajó-xp; pecsét; csoportpecsét; klánpecsét; játékstílus; plating bar; flux cell; heartshard -->

## Egy rács minden hajótípusnak {#one-grid-for-each-hull}

A kilenc hajótípus mindegyikének van egy rácsa. Egy típus minden hajója ezen osztozik, bármilyen kivitelű is: a Wraith RAPTOR a Wraith rácsát használja, a Protosaur a Protosét, a Miyuki minden szintje pedig a Miyukiét. Egy hajó mindkét konfigurációja ugyanazt a rácsot használja.

A rács közepén néhány nyitott cellával indul. A többi zárva van, a sziklákba pedig sosem fér semmi. Néhány cellán [pecsét](#seals) van.

| Hajótípus | Kezdőcellák | Legmagasabb hajószint | Mindegyik ára együtt | Sziklák | Csoportpecsétek | Klánpecsétek |
| :--- | ---: | ---: | :--- | ---: | ---: | ---: |
| Protos | 4 | 11 | 81 000 Thulium | 1 | 1 | 0 |
| Kitefin | 4 | 22 | 198 000 Thulium, 6 Heartshard | 1 | 1 | 1 |
| Ostirion | 5 | 26 | 246 000 Thulium, 9 Heartshard | 2 | 1 | 1 |
| Nomad | 5 | 35 | 351 000 Thulium, 16 Heartshard | 3 | 2 | 2 |
| Paragon | 6 | 42 | 474 000 Thulium, 25 Heartshard | 4 | 2 | 2 |
| Storm | 6 | 38 | 408 000 Thulium, 18 Heartshard | 2 | 1 | 2 |
| Miyuki | 8 | 38 | 405 000 Thulium, 20 Heartshard | 4 | 2 | 2 |
| Ironclad | 8 | 50 | 579 000 Thulium, 28 Heartshard | 4 | 2 | 2 |
| Wraith | 8 | 42 | 498 000 Thulium, 28 Heartshard | 6 | 2 | 2 |

## Hajószint és hajó-XP {#ship-level}

Minden hajótípusnak saját **hajószintje** van. A **hajó-XP** növeli: ha egy típus hajójával repülve XP-t kapsz, az a típus ugyanannyi hajó-XP-t kap. Az idegenek kilövése, a teljesített kazamaták, a [szólókapuk](/wiki/03-Mechanics/Solo-Gates.md) jutalma és egy Lámpás első meggyújtása a [Deep Void](/wiki/03-Mechanics/Deep-Void.md) térképein mind számít. A küldetések jutalma, az expedíció és a csoport közös kasszája nem ad hajó-XP-t.

## Cellák megnyitása {#opening-cells}

Minden hajószint **egy** zárt cellát enged megnyitni. Te választod ki, de oldalával érintkeznie kell egy nyitott cellával. Nyomd meg a **Cellák nyitása** gombot, válassz egy kivilágított cellát, és erősítsd meg. A megnyitott cella nyitva marad: nem lehet bezárni, és az ára nem jár vissza.

Minél messzebb van egy cella a kezdőcelláktól, annál drágább:

| Lépések a kezdőcelláktól | Ár |
| ---: | :--- |
| 1 | 6 000 Thulium |
| 2 | 9 000 Thulium |
| 3 | 12 000 Thulium és 1 Heartshard |
| 4 | 15 000 Thulium és 1 Heartshard |
| 5 | 18 000 Thulium és 1 Heartshard |
| 6 | 21 000 Thulium és 1 Heartshard |

Heartshard többek között a [kazamatákból](/wiki/03-Mechanics/Dungeons.md) és a [szólókapukból](/wiki/03-Mechanics/Solo-Gates.md) szerezhető. Ha nem tudsz fizetni, semmit sem vonnak le.

## Modulok szerzése {#getting-modules}

A modul úgy készül, mint a többi felszerelés:

1. Kutasd ki a [Kutatóközpontban](/wiki/03-Mechanics/Research.md).
2. Gyártsd le a Gyártásban. Credits, Thulium és idő kell hozzá, nyersanyag nem.
3. Ha akarod, erősítsd meg a [Kovácsműhelyben](/wiki/06-Items/Forge.md). A kovácsolt modul legfeljebb 15 %-kal ér többet.

A Modultérben egy modul **Kutatás**, **Gyártás** és **Kovácsolás** gombja odavisz. A modul sosem kopik el. Nem halmozható, nem adható el az Aukción, és konténerből sem esik.

## Modulok beszerelése {#fitting-modules}

A szabad moduljaid a rács mellett sorakoznak.

- **Egérrel:** húzz egy modult a rácsra, vagy kattints rá, majd egy cellára. Az **R** (alapértelmezés szerint) vagy a jobb kattintás forgatja, az **M** (alapértelmezés szerint) tükrözi, az **Esc** leteszi. Mindkét billentyűt megváltoztathatod a **Beállítások › Irányítás** alatt.
- **Ujjal:** érints meg egy modult, érints meg egy cellát, hogy lásd, hová kerülne, majd érintsd meg újra az elhelyezéshez.

A modul csak olyan nyitott cellákra fér, amelyeket más modul nem fed le. A játék pirossal mutatja, hol nem állhat. Egy beszerelt modulra kattintva a **Áthelyezés** vagy a **Kivétel** gombot használhatod.

Egy modul egyszerre csak egy rácsban állhat. Ha másik hajótípuson használnád, előbb vedd ki. Egy modulból annyi példányt szerelhetsz be, amennyi van és amennyi elfér, de ha egy modul példányai együtt +20 % fölé mennek, minden további kevesebbet számít (lásd: [Egy modul sok példánya](#many-copies)). A tranzittárolóban lévő modul nem szerelhető be. A Hangár leltárában a rácsban álló modul rácsjelet visel. Amíg ott áll, nem dobható el, nem használható fel a Kovácsműhelyben végzett összevonáshoz, és nem tehető a tranzittárolóba.

## A tizennégy modul {#the-fourteen-modules}

Négyféle modul van: **Hajótest**, **Fegyver**, **Hajtómű** és **Relé**. Minden modulnak alakja van. A bónusza a cellánkénti bónusz, szorozva a cellák számával és az alak szorzójával. A nehezen illeszthető alakokat nehezebb elhelyezni, és nagyobb a szorzójuk.

| Modul | Fajta | Alak (cellák) | Alakszorzó | Bónusz cellánként |
| :--- | :--- | :--- | ---: | :--- |
| Plating Bar | Hajótest | I (4) | 1,25 | +2 % legnagyobb hajótest |
| Shield Block | Hajótest | O (4) | 1,25 | +2 % pajzskapacitás |
| Absorber T | Hajótest | T (4) | 1,4 | a pajzsok saját elnyelésének +1 %-a |
| Shield Pip | Hajótest | Egyes (1) | 1,0 | +2 % pajzskapacitás |
| Focus Lens | Fegyver | L (4) | 1,35 | +1,5 % lézersebzés |
| Crit Coil | Fegyver | S (4) | 1,5 | +1 % kritikus esély |
| Penetrator | Fegyver | Vonal (3) | 1,15 | +1,5 % pajzsáthatolás |
| Drive Line | Hajtómű | Vonal (3) | 1,15 | +2 % sebesség |
| Loop Engine | Hajtómű | T (4) | 1,4 | -2 % képességek újratöltési ideje |
| Evasion Fin | Hajtómű | Sarok (3) | 1,2 | +0,8 % kitérés |
| Flux Cell | Relé | O (4) | 1,25 | +8 legnagyobb Flux |
| Mender | Relé | S (4) | 1,5 | +4 % nyújtott gyógyítás |
| Regen Coil | Relé | Dominó (2) | 1,1 | +0,3 Flux másodpercenként |
| Aura Bar | Relé | I (4) | 1,25 | a csoportod 800 egységen belüli hajói másodpercenként 0,25 % pajzsot töltenek vissza |

Egy Plating Bar például 2 % x 4 x 1,25 = 10 % legnagyobb hajótestet ad. A rács melletti **Hatások** lista mindent összead, ami be van szerelve.

Az **Aura Bar** csoportmodul. A csoportod minden hajója, amely 800 egységen belül van a te hajódtól (a tiéd is), másodpercenként visszatölti saját legnagyobb pajzsának ennyi részét, harc közben is. Egy hajó Aura Barjai összeadódnak, a különböző pilóták aurái viszont nem: egy hajó csak a hatósugarában lévő legerősebb aurát kapja, így tíz Aura Barral rendelkező pilóta egy csoportnak egy aurát ad, nem tízet. Minden további Aura Bar is ad még hozzá, de egyre kevesebbet: az első másodpercenkénti 2,5 % teljes egészében számít, abból, ami másodpercenként 2,5 % és 5 % között van, 50 % számít, abból pedig, ami másodpercenként 5 % felett van, 25 %. A teli sor bónusza ez előtt számít bele, így a teli sor továbbra is megéri. Ugyanez igaz az Arena- és Ranked-meccsekben, ahol a csapatában egyedül álló hajó is megkapja a saját auráját.

## Egy modul sok példánya {#many-copies}

Egy modul példányai **+20 %**-ig teljes értékkel számítanak (kritikus esélynél és kitérésnél 20 pont). Ez az összes példány összege a cellák, az alakszorzó, a teli sorok és a Kovácsműhely után. +20 % fölött minden további példány egyre kevesebbet ad, és az összeg legfeljebb **+30 %**. A csökkentés ugyanígy, a nagysága szerint számít: a Loop Engine újratöltési idő csökkentése soha nem megy -30 % alá.

Például négy Plating Bar összesen +40 % legnagyobb hajótestet ad, a hajód viszont +28,6 %-ot kap. Akárhányat szerelsz be, az összeg soha nem lépi túl a +30 %-ot.

- A rács melletti **Hatások** lista azt a számot mutatja, amit a hajód valóban kap. Egy sor végén „(korlátozott)” áll, ha mögötte egy modul példányai +20 % fölött vannak.
- A különböző modulok továbbra is összeadódnak. A pajzskapacitás az egyetlen bónusz, amelyet két modul ad (Shield Block és Shield Pip), így együtt majdnem +60 %-ot érhetnek el.
- A Flux Cell és a Regen Coil Flux-mennyiséget ad, ezért a hajó saját alapjához mérjük: a Flux Cellnél 100 Flux plusz a hajótípus bónusza (egy Wraith-nél 125), a Regen Coilnál másodpercenként 2 Flux. Az alap +20 %-áig az összeg teljes értékkel számít, és legfeljebb az alap +30 %-át éri el; amit a pilótád attribútumai adnak, az ezen felül jön. Egyetlen Flux Cell egy Wraithen (+40 Flux) is már csak +33,7 Fluxnak számít.
- Az Aura Bar saját sebességet ad, és erre a szabályra nem vonatkozik.

## Teli sorok {#full-rows}

Egy sor akkor **teli**, ha a sziklákat leszámítva minden celláját modul fedi. A sorban lévő zárt pecsét miatt a sor nem lehet teli.

- A teli sor minden benne lévő modulnak **+10 %** bónuszt ad.
- Ha a teli sor minden modulja egyfajta, helyette **+20 %** bónuszt ad.
- A sziklát tartalmazó teli sor ennek csak a **felét** adja: **+5 %** bónuszt, vagy **+10 %** bónuszt, ha minden modulja egyfajta. Egy szikla vagy több, ugyanaz a fele.
- A több teli sorban fekvő modul ezek közül a legjobbat kapja, egyszer.

A fenti Plating Bar egy hajótestmodulokból álló, sziklamentes teli sorban 12 % legnagyobb hajótestet ad. Sziklát tartalmazó teli sorban 11 %-ot.

## Játékstílus {#play-style}

A rács a rajta lévő modulfajták alapján nevezi el a hajód játékstílusát. A legtöbb cellát fedő fajta számít. Egy második fajta is számít, ha legalább feleannyit fed. Ez csak név, számot nem változtat.

| Fajták | Játékstílus |
| :--- | :--- |
| Hajótest | Bástya |
| Fegyver | Támadó |
| Hajtómű | Felderítő |
| Relé | Szanitéc |
| Hajótest és Fegyver | Élcsapat |
| Hajótest és Hajtómű | Faltörő |
| Hajótest és Relé | Őrző |
| Fegyver és Hajtómű | Fosztogató |
| Fegyver és Relé | Üteg |
| Hajtómű és Relé | Mentőkötél |

## Pecsétek {#seals}

A lepecsételt cella hajószinttel nem nyitható meg. A pecsét csak annak a hajótípusnak nyílik meg, amellyel repültél, amikor kiérdemelted, tehát minden típusnak saját menet kell.

- A **csoportpecsétek** akkor nyílnak meg, ha egy [kazamata](/03-Mechanics/Dungeons.md) 3. fokozatát időkorláton (165 perc) belül teljesíted, és [fizetést kapsz érte](/03-Mechanics/Dungeons.md#who-is-paid). Az a teljesítés, amely nem fizet semmit, például egy második 3. fokozat ugyanazon az UTC-napon, nem nyit meg semmit. A pecsétek arra a hajótípusra nyílnak meg, amellyel a kazamata menetében a legtöbbet repültél, és annak a hajótípusnak az összes csoportpecsétje egyszerre nyílik.
- A **klánpecsétek** akkor nyílnak meg, ha elpusztul egy [klánőrző](/wiki/03-Mechanics/Clans.md#clan-wardens), és te a sebzés legalább 0,1 %-át okoztad. A hajótípus összes klánpecsétje egyszerre nyílik.

A megnyitott pecsétcella ugyanúgy használható, mint bármely nyitott cella. Akkor is nyitva marad, ha elhagyod a klánodat.

## A wipe {#the-wipe}

A [wipe](/wiki/03-Mechanics/Wipe-Timeline.md) megtartja a hajó-XP-det, a megnyitott cellákat, a pecséteidet és minden modult, akár a rácsban, akár a leltárban van.
