<!-- wiki-i18n source: ac0b49af3a6d25a4 -->
<!-- wiki-i18n title: Pajzsok -->
# Pajzsmechanika {#shield-mechanics}

A pajzsok elnyelik a beérkező sebzés nagy részét, és megvédik a hajód hajótestét a közvetlen sebzéstől.

## Pajzsszámítások {#shield-calculations}

A hajód végső pajzsparaméterei a következőképpen alakulnak:

\[\text{Végső pajzskapacitás} = \text{Összes alapkapacitás} \times (1,0 + \text{Összes pajzsbónusz-százalék})\]
\[\text{Végső töltődési sebesség} = \text{Összes alaptöltődés} \times (1,0 + \text{Összes pajzsbónusz-százalék})\]

### 1. Foglalathatékonyság és csökkenő hozadék {#1-slot-efficiency-diminishing-returns}

A hajtóművekhez hasonlóan a felszerelt pajzsok (és hibridgenerátorok) a legjobbtól kezdve vannak sorba rendezve, és rájuk a foglalathatékonyság (magfoglalat: 100%, támogató foglalat: 75%, segédfoglalat: 50%, a drón foglalata: 100%, mint egy magfoglalat), valamint a sorrendjükön alapuló csökkenő hozadék görbéje vonatkozik. Egy pajzsot az alapján rangsorolnak, hogy mi számít belőle: a kapacitása szorozva a foglalata részesedésével. A töltődésnek saját sorrendje van (az értéke szorozva a foglalat részesedésével), és a **négy legjobb** pajzsbónusz számít. A [drónjaid](/wiki/03-Mechanics/Drones.md) egyikén lévő pajzs a hajó saját pajzsaival együtt kerül sorba:

- **1–4. pajzs**: **100%** (1,0) határhatékonyság.
- **5. pajzs**: **85%** (0,85) határhatékonyság.
- **6. pajzs**: **70%** (0,70) határhatékonyság.
- **7. pajzs**: **55%** (0,55) határhatékonyság.
- **8. és a további**: **50%** (0,50) határhatékonyság. (A 0.4.7-es verzióig ez 25% volt, mint a hajtóműveknél; a hajtóművek továbbra is 25%-ot kapnak, lásd: [Sebesség](/wiki/03-Mechanics/Speed.md).)

**A több felszerelés sosem csökkenti a pajzsodat.** Egy pajzs vagy pajzscella hozzáadása sosem csökkenti a pajzskapacitásodat vagy a töltődésedet: minden szám a legjobbtól kezdve van sorba rendezve aszerint, hogy mi számít, így az új darab azt a helyet foglalja el, amelyet megérdemel. Az elnyelés a pajzsaid átlaga, ezért azt egy új, az átlagodnál gyengébb pajzs csökkenti; egy cella soha.

**A hangár megmutatja.** Az a pajzs, hajtómű vagy adaptív mag, amely nem a teljes erejével számít, kis százalékot visel a foglalatán (például `64%`: az 5. pajzs 85%-kal, támogató foglalatban, 75%-kal), és ráhúzva a kurzort megjelenik a részletezés. Ha a harci statisztikák Pajzsok és Sebesség csempéire viszed a kurzort, rang szerint látod a tárgyaidat, és azt, hogy egy újabb mennyit számítana. A repülés közbeni Hajó ablak ugyanezeket a listákat mutatja, ha a pajzssávjára és a sebességére viszed a kurzort.

### 2. Pajzselnyelés (a sebzés megosztása) {#2-shield-absorbance-damage-split-}

Az elnyelés az a rész, amelyet a pajzsaid minden találatból felfognak; a többi közvetlenül az életerőre (HP) megy.
- **Pajzsonként**: egy pajzs elnyelése plusz a beleszerelt pajzscellák elnyelése. Egy pajzs önmagában **45–55%** (Light 45%, Basic 50%, Heavy 55%); a cellák darabonként 3–12 pontot adnak (Capacity Shield Cell I–IV +3%, +4%, +5%, +6%; Absorption Shield Cell I–IV +6%, +8%, +10%, +12%).
- **Átlagos elnyelés**: a hajód elnyelése a mag-, támogató és segédfoglalatokban és a drónjaidon lévő pajzsok egyszerű átlaga. Az adaptív magoknak nincs saját elnyelésük, és nem számítanak bele az átlagba (az adaptív magba tett cellák csak kapacitást és töltődést adnak). Felszerelt pajzs nélkül az elnyelésed 0%: a hajótest minden találatot elvisel, és az adaptív magban lévő cellák pajzspontjai kihasználatlanok maradnak, ezért szerelj mellé egy pajzsot.
- **Alapból legfeljebb 91% érhető el**: a legjobb pajzs a legjobb cellákkal, vagyis mindegyik foglalatban egy Heavy Shield Core három Absorption Shield Cell IV-gyel. A gyengébb pajzsok bekeverése lehúzza az átlagot. Ebbe a számba sem a Szezonbolt buffjai, sem a Kovácsműhely buffjai nem számítanak bele.
- **Példa**: egy Basic Shield Core (50%) két Absorption Shield Cell I-gyel 62%; ha mellé veszel egy Light Shield Core-t (45%), az átlag 53,5%.
- **Az érték nincs 100%-ra korlátozva.** Ez az a rész, amelyet a pajzsok egy találatból felfognának, mielőtt levonják a támadó *pajzsáthatolását*, így egy hajó akár egy teljes találatnál is többet bírhat: a 112% még egy legfeljebb 12% áthatolású támadó teljes találatát is felfogja.

#### Pajzsáthatolás {#shield-penetration}

Egyes támadásoknak van **pajzsáthatolásuk**: annyi pontot vonnak le az elnyelésedből az adott találatnál. Az a rész, amelyet a pajzsaid felfognak:

\[\text{Pajzsarány} = \text{korlátozás}(\text{Elnyelés} - \text{Áthatolás};\ 0;\ 100\%)\]

- A pajzsok legfeljebb `round(damage x share)` sebzést vesznek fel a találatból; a többit a hajótest kapja. Ha egy pajzs túl alacsony az arányához, a különbséget az életerőre engedi át, és ha a pajzsok 0-n állnak, az egész sebzés közvetlenül az életerőt éri.
- **Honnan jön az áthatolás**: az egycélpontos rakéták *pajzsáthatolásából* (Lancet I 10%, Lancet II 25%, Lancet III 35%, Rivet I 5%, Rivet II 25%, Rivet III 35%, N.I.K.E. 35%; a területi robbanásoknak nincs, lásd [Rakéták](/wiki/06-Items/Rockets.md)) és a lézerlőszerből (Ultra Core 5%, Experimental Fusion Core 10%; lásd [Lézerek és lőszer](/wiki/06-Items/Lasers.md)). Az idegeneknek nincs, és az x1 és x2 lőszernek sincs. Egy lézertalálat levonja a lövő lézereinek Penetration Amp-jeit is (+5,6% és +24% között foglalatonként, az I–V. szinten, a lézerei átlaga) és egy drónformáció áthatolását (Gemini +12%; a Stiletto +25%-ot csak egy közvetlen rakétának ad); egy közvetlen rakéta a formációét a sajátjához adja. **Semmi sem korlátozza az összeget**: a pajzsok az elnyelésből mindezt levonva veszik át a találatot, akár egészen semmiig ([hogyan adódik össze egy lézertalálat](/wiki/06-Items/Lasers.md#shield-penetration-of-a-laser-hit)).
- **Példák**: 91% elnyelés egy Lancet III (35%) ellen: a pajzsok a találat 56%-át fogják fel, a hajótest az 44%-át. 100% elnyelés ellene: 65% és 35%. 112% 12% áthatolás ellen: a teljes találat. 45% (egy Light Shield Core önmagában) 35% ellen: 10% a pajzsra, a többi a hajótestre. Egy rakéta önmagában egyetlen magot sem hatol át teljesen, de egy Lancet III Stiletto-val (35% + 25% = 60%) a találatból semmit sem hagy egy Light Shield Core-nak önmagában (45%), és a legjobb lézer (82%) sem: e lézer ellen a legjobb pajzs (91%) a találat 9%-át, a hajótest 91%-át kapja.
- Az idegeneknek nincs elnyelés értékük: minden találatot 85% / 15% arányban osztanak meg, a találat áthatolását levonva. A Deep Void lényei kivételek: ők minden találatot 95% / 5% arányban osztanak meg.
- A Siphon Battery sebzése kizárólag a pajzsból jön: az elnyelés és az áthatolás nem játszik szerepet.

**Hol nem kapnak semmit a pajzsok.** Az elnyeléssel egyenlő vagy annál nagyobb áthatolás semmit sem hagy a találatból a pajzsoknak: a hajótest viseli az egészet. A táblázat azt mutatja, mennyit kapnak a pajzsok a legjobb lézer (82%; ha az Experimental Fusion Core helyén egy Antimatter Battery áll, az 92%, x3 sebzéssel) és a legjobb egycélpontos rakéta (egy Stiletto-val párosított Lancet III vagy Rivet III, 60%) egyetlen találatából:

| Pajzs | Elnyelés | A pajzsok része, legjobb lézer (82%) | A pajzsok része, legjobb egycélpontos rakéta (60%) |
| :--- | ---: | ---: | ---: |
| Light Shield Core | 45% | 0% | 0% |
| Basic Shield Core | 50% | 0% | 0% |
| Heavy Shield Core | 55% | 0% | 0% |
| A legjobb pajzs gyárilag | 91% | 9% | 31% |
| Egy 100%-os pajzs | 100% | 18% | 40% |
| Egy 120%-os pajzs | 120% | 38% | 60% |

#### A 100% elérése és túllépése {#reaching-and-passing-100-}

- **Alapból**: legfeljebb 91% (fent).
- **Shield Absorbance Boost**: egy állandó Szezonbolt-buff, amelyet wipe-pontokkal vásárolsz, **szintenként +0,1 pont, legfeljebb +10 pont** (100 szint, egyenként 25 WP). Fix pontokat ad a hajód elnyeléséhez, bármely pajzzsal rendelkező hajón ugyanannyit: a 91% 4 szinttel (100 WP) 91,4%-ra nő, egy Light Shield Core 45%-a pedig 12 szinttel (300 WP) 46,2%-ra. A pajzs nélküli hajó 0%-on marad. A 100 szint 2 500 WP-ba kerül, ami több wipe-ra szóló cél: a wipe-pontok forrásai (a kilövési mérföldkövek, a küldetések és az öt Dormant Knowledge kutatás) wipe-onként legfeljebb 1 105 WP-t fizetnek, és minden wipe-nál újra indulnak, a rangod a wipe-nál 5-től 400-ig ad hozzá, az 1 105 pedig 44 szintet ér, vagyis +4,4 pontot. Lásd: [Szezon és wipe-pontok](/wiki/03-Mechanics/Wipe-Timeline.md#cross-season-progression-permanent-buffs-).
- **Kovácsműhely**: a pajzsok és a pajzscellák kaphatnak **Elnyelésnövelés** buffot, amely megszorozza az értéket: egy 55%-os pajzson a +5% +2,75 pont. Egy teljesen kovácsolt, Felemelkedett ritkaságú legjobb szett (mag és három cella, minden buff a maximumon, +15%) legfeljebb 13,65 pontot ad, átlagosan körülbelül 11-et (lásd [A Kovácsműhely](/wiki/06-Items/Forge.md)).
- **Absorber T**: a [Modultér](/wiki/03-Mechanics/Module-Bay.md) modulja, amely megszorozza a pajzsok elnyelését, mielőtt a fix pontok hozzáadódnának: egy 50%-os pajzson a +5,6% +2,8 pont. Több példánya +20%-ig teljes értékkel számít, és együtt legfeljebb +30%-ot ad. Az **Együtt** számaiban nincs benne.
- **Field Theory**: a Pilóta-kutatás Field Theory I, II és III ([Kutatás](/wiki/03-Mechanics/Research.md#pilot-technologies)) **+4, +7 és +10 pontot** ad az összes hajód elnyeléséhez, összesen, és nem minden szint az előző tetejére, kreditért, Thuliumért és Dark Matterért. Mint a Szezonbolt buffja, ez is fix pont bármely pajzzsal rendelkező hajón, és a wipe-on át megmarad.
- **Pajzstechnika**: a [pilótakészség](/wiki/03-Mechanics/Pilot-Skills.md#the-stats) a 100. szinten legfeljebb **+5 pontot** ad ahhoz az elnyeléshez, amelyet a hajód a fentiek mindegyikétől kap, az összegnek nincs felső határa: egy 119%-os hajó 124%-ot ér el, a pajzs nélküli hajó pedig 0%-on marad. Az **Együtt** számaiban nincs benne.
- **Együtt**: alapból 91%, +4,4 pont buff (egy wipe 1 105 wipe-pontja), legfeljebb +13,65 pont Kovácsműhely-buff és +10 pont Field Theory III együtt egy wipe után legfeljebb **119,05%**-ot tesz ki egy sima hajón, vagyis [dizájn](/wiki/03-Mechanics/Ship-Designs.md) és [formáció](/wiki/03-Mechanics/Formations.md) nélkül; a buff mind a 100 szintjével (+10 pont, 2 500 WP) ez 124,65% lenne. A +10% pajzselnyelést adó dizájn (a Paragon BUCKY, a Wraith ATARAXIS) vagy a +15% pajzselnyelést adó dizájn (az Ironclad DUMA) és a Rampart formáció (+17%) szorzóként hat a pajzsok elnyelésére, mielőtt a buff és a Field Theory fix pontjai hozzáadódnának; ugyanez a hajó a DUMA-val és a Ramparttal egy wipe után **155,21%**-ot ér el (160,81% mind a 100 szinttel), egy +10%-os dizájnnal pedig 149,1%-ot (154,7%). A három közül mindegyik önmagában átlépi a 100%-ot: a buff a határán és a Field Theory III 101%-ot ad, egy Felemelkedett ritkaságú szett csupa legjobb dobással 104,65%-ot; egy Felemelkedett ritkaságú szett a Field Theory III-mal együtt 109–115%-ot ér el, és a buff szintjei még ráadásul jönnek. Mindezek az értékek csak a wipe-pontok forrásait számolják, nem azt az 5–400 wipe-pontot, amelyet a rangod fizet a wipe-kor, és amely a buff további szintjeit veszi meg.

### Pajzsboostok: kapacitás, elnyelés, töltődés {#shield-boosts-capacity-absorbance-recharge}

Minden pajzsboost a három érték egyikét növeli, és a Boosterek ablakban a saját fajtája alatt szerepel:

- **Kapacitás** (a pajzspontok maximuma): a Shield Wall Booster I és II, valamint az állandó Shield Capacity Boost.
- **Elnyelés** (a találatnak az a része, amelyet a pajzsaid felfognak): az állandó Shield Absorbance Boost (szintenként +0,1 pont, legfeljebb +10 pont) és a Pajzstechnika pilótakészség (legfeljebb +5 pont).
- **Töltődés** (a másodpercenként visszatöltődő pajzspontok): a Shield Regen Booster és a Pajzstechnika pilótakészség (a 100. szinten legfeljebb +50%).

A számokat lásd: [Boosterek](/wiki/06-Items/Boosters.md).

---

## Passzív pajzsregeneráció {#shield-passive-regeneration}

A pajzsok idővel passzívan regenerálódnak, hogy harcra készen tartsanak.

- **Regenerációs ütem**: ha a pajzsok a maximális kapacitás alatt vannak, másodpercenként a töltődési sebességednek megfelelő pajzspontot állítanak vissza.
- **Megszakítás harcban (15 mp késleltetés)**: a regeneráció leáll, ha sebzést kapsz, és csak **15 másodpercnyi** sebzésmentesség után indul újra. Az Adamant és a Redoubt drónformáció ([Drónformációk](/wiki/03-Mechanics/Formations.md)) kivétel: másodpercenként pajzsot ad vissza, harcban is.
