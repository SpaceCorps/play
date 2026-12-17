<!-- wiki-i18n source: 7c81a1e9d078c186 -->
<!-- wiki-i18n title: Pilótakészségek -->
# Pilótakészségek {#pilot-skills}

<!-- wiki-search: skills; skill tree; pilot skill tree; pilot skills; skill xp; xp; level up; stats; attributes; heft; grit; reflex; instinct; laser tech; rocket tech; antimatter; marksmanship; sabotage; evasion; tactics; radiation tech; thruster theory; science; extraction; logistics; fabrication; commerce; soft cap; hold; training; day one; pilot button; pilot page; buffs; készségek; pilótakészségek; készségfa; tapasztalat; szintlépés; értékek; attribútumok; tömeg; szívósság; reflexek; ösztön; lézertechnika; rakétatechnika; antianyag; lövészet; szabotázs; kitérés; taktika; sugárzásvédelem; hajtóműelmélet; tudomány; kitermelés; logisztika; gyártás; kereskedelem; óránkénti plafon; raktér; shields tech; shield absorption; pajzstechnika; elágazás; képességelágazások; összegzés -->

A pilótádnak van egy **készségfája**: olyan értékek halmaza, amelyek attól lépnek szintet, amit csinálsz. Harcolj, és nő a Lézertechnikád és a Szívósságod; gyűjts a Skylabodból, és nő a Kitermelésed. Minden szint egy kis, tartós buffot ad valamire, amit amúgy is csinálsz. Nincs elosztandó pont: az egyetlen, amit választasz, egy [képességelágazás](#skill-forks) bizonyos szinteken. Azt fejleszted, amit használsz.

A fa **a tiéd**, nem egy hajóé. Minden hajónak, amelyet vezetsz, megvannak a szintjeid, a holnap vásárolt hajónak is, és a szintek minden wipe-on át megmaradnak ([mi marad meg](#what-is-kept)).

Az új pilóta nem teljes erejű. Az 1. szinten a lézer és a rakéta kevesebb sebzést okoz, mint amit a tárgyoldalak megadnak, a Lézertechnika és a Rakétatechnika pedig szintenként a megadott számok fölé emeli őket. A tárgyoldalak minden száma a tárgy saját értéke, a készségeid előtt.

## Dióhéjban {#at-a-glance}

<!-- skills-glance:begin -->
<!-- Generated from server/Resources/PilotSkills.json by scripts/skills-wiki.sh: don't edit by hand. -->

- **Értékek**: 21 érték: 4 attribútum és 17 készség 5 csoportban
- **Szintek**: 1-től 100-ig. Minden pilóta minden értéket az 1. szinten kezd, és nincs mit elkölteni, sem újraosztani
- **Egy szint ára**: 1. szint → 2. szint: 40 XP; 50. szint → 51. szint: 875 XP; 99. szint → 100. szint: 19 157 XP; összesen 313 258 XP
- **Mit ad egy szint**: A buff egyenesen nő az 1. szinten felvett értékétől a 100. szinten felvett értékéig. Semmi sem korlátozott
- **A lézered az 1. szinten**: A sebzésének 100%-át okozza, és az idő 80%-ában talál, vagyis a tárgyoldalak által megadott sebzés 80%-át
- **A rakétád az 1. szinten**: A sebzésének 100%-át okozza, és az idő 10%-ában hibás gyújtású, vagyis a tárgyoldalak által megadott sebzés 90%-át
- **Kitérés**: Minden pilóta hajója kikerüli a kitérhető találatok 3%-át, mielőtt bármely készség vagy formáció hozzátenne
- **Hajótestszint**: A hajód ritkasága határozza meg, ahogy az alábbi táblázat mutatja. A raktéred mérete és a Tömeg XP-je ezt követi
- **Raktér**: Az egy repülés során felvett erőforrás-egységeket számolja, a hajótestszintje által adott méretig. Ennek 90%-ától tele van, és teli raktérnél a Tömeg fizetése ×1,5. Soha semmit nem utasít el
- **Raktér mérete**: A Tömeg raktérméretet növelő elágazásának minden választása az elágazás arányában nagyobbá teszi a raktért, lefelé kerekítve. A teli raktér bónusza továbbra is ugyanannyi egységnél indul, mint a választás nélkül, és amint a nagyobb raktér is megtelik, ez a bónusz ugyanilyen arányban nő
- **Óránkénti puha plafon**: A legtöbb érték csak óránként egy plafonig fizet teljes XP-t, az érték saját egységében számolva az UTC óra szerinti órára. Fölötte egy esemény az XP-jének 25%-át fizeti
- **Edzés**: Egy készség XP-jének 10%-át a készség az attribútumának is kifizeti. A 100. szintű attribútum 25%-kal gyorsabban edzi a készségeit, mint az 1. szinten
- **Wipe-pont**: Egy érték egyszer fizet wipe-pontot, amikor először eléri a(z) 10 / 25 / 50 / 75 / 100 szintet: 2 / 5 / 10 / 20 / 40, vagyis 77 egy olyan értékért, amely eléri a(z) 100 szintet. Vedd át a Szezon oldalon

| Hajótestszint | A hajó ritkasága | A raktér mérete |
| :--- | :--- | ---: |
| 1 | Silány / Gyakori | 60 |
| 2 | Szokatlan | 120 |
| 3 | Ritka | 250 |
| 4 | Epikus | 500 |
| 5 | Mitikus / Legendás / Örök | 1 000 |

<!-- skills-glance:end -->

## Az értékek {#the-stats}

Az értékek kétfélék. Az **attribútumok** (Tömeg, Szívósság, Reflexek és Ösztön) a pilóta alapjai. A **készségek** öt csoportban vannak, és mindegyiket egy attribútum irányítja, amelyet a táblázatok zárójelben neveznek meg: egy készség XP-je az attribútumát is táplálja, a magas attribútum pedig gyorsabban edzi a készségeit ([hogyan fizet az XP](#how-xp-is-paid)). A nevek a játék Pilótakészségek oldalának nevei. A négy attribútum a Fluxodat is táplálja: a szintjeik átlaga adja meg, mekkora a Flux-készleted, és milyen gyorsan töltődik újra.

A táblázatok minden buffot az 1. és az utolsó szinten adnak meg; közöttük a buff egyenesen nő. A **szorzó** megszoroz egy számot: az 1 fölötti nagyobbá, az 1 alatti kisebbé teszi. A legtöbb buff a hajód egy számát változtatja, és annak a számnak a tooltipjében, amelyet egy készség mozdított, van egy sor, amely megmondja, mennyi jön belőle a készségeidből.

<!-- skills-buffs:begin -->
<!-- Generated from server/Resources/PilotSkills.json by scripts/skills-wiki.sh: don't edit by hand. -->

### Attribútumok {#attributes}

| Érték | Mit változtat | 1. szint | 100. szint |
| :--- | :--- | ---: | ---: |
| **Tömeg** | Hajótest | +0% | +20% |
| **Szívósság** | Elszenvedett sebzés | ×1 | ×0,92 |
|  | Félelem a sötétből (Deep Void) | ×1 | ×0,8 |
| **Reflexek** | A képességek töltődési sebessége | ×1 | ×1,15 |
| **Ösztön** | Minden zsákmánysor esélye | +0 pont | +7,5 pont |
|  | Orvium és Velkonite a gyűjtőkből | ×1 | ×1,5 |

### Fegyverek {#weapons}

| Érték | Mit változtat | 1. szint | 100. szint |
| :--- | :--- | ---: | ---: |
| **Lézertechnika** (Reflexek) | Lézersebzés | ×1 | ×1,3 |
|  | Az esély, hogy egy lézersorozat talál | 80% | 94% |
|  | Félelem a lézersortüzekből (Deep Void) | ×1 | ×0,8 |
| **Rakétatechnika** (Reflexek) | Rakétasebzés | ×1 | ×1,3 |
|  | Az esély, hogy egy rakéta hibás gyújtású | 10% | 1% |
|  | Félelem a rakétákból (Deep Void) | ×1 | ×0,8 |
| **Antianyag** (Ösztön) | Dark Matter a felvételekből | ×1 | ×1,75 |

### Harc {#combat}

| Érték | Mit változtat | 1. szint | 100. szint |
| :--- | :--- | ---: | ---: |
| **Lövészet** (Reflexek) | A Mine dobásának távolsága | ×1 | ×1,15 |
|  | A dobott Mine sebessége | ×1 | ×1,15 |
| **Szabotázs** (Reflexek) | A mérgek és a Mine-ok sebzése | ×1 | ×1,3 |
|  | A mérgek időtartama | ×1 | ×1,2 |
| **Kitérés** (Reflexek) | A találat elől kitérés esélye, a hajó sajátjához adva | 0% | 15% |
| **Taktika** (Reflexek) | A képességek időtartama | ×1 | ×1,2 |
| **Pajzstechnika** (Szívósság) | A pajzsaid elnyelése | +0 pont | +5 pont |
|  | A pajzsod töltődési sebessége | +0% | +50% |
| **Gyógyítás** (Tömeg) | A saját javításaid és gyógyításaid ereje | ×1 | ×1,3 |
|  | A Miyuki gyógyító képességeinek újratöltési ideje | ×1 | ×0,9 |
| **Lopakodás** (Reflexek) | Az álcázás újratöltési ideje | ×1 | ×0,5 |

### Hajóvezetés {#ship-control}

| Érték | Mit változtat | 1. szint | 100. szint |
| :--- | :--- | ---: | ---: |
| **Sugárzásvédelem** (Szívósság) | Sugárzási dózis | ×1 | ×0,4 |
| **Hajtóműelmélet** (Tömeg) | Sebesség | +0% | +5% |
|  | A lassításnak az a része, amelyet a hajód kivéd | +0% | +50% |
|  | Félelem a gyors repülésből (Deep Void) | ×1 | ×0,8 |
| **Tudomány** (Ösztön) | Tudomány az üzemanyag minden egységéből | ×1 | ×1,25 |
|  | Egy kutatás sebessége | ×1 | ×1,25 |

### Skylab

| Érték | Mit változtat | 1. szint | 100. szint |
| :--- | :--- | ---: | ---: |
| **Kitermelés** (Ösztön) | Mit termel a Skylab | ×1 | ×1,3 |
| **Logisztika** (Tömeg) | Mennyit tart az Erőforrás-raktár bankja | ×1 | ×1,4 |
|  | Minden rakéta szállítási korlátja | ×1 | ×2 |
| **Gyártás** (Reflexek) | Egy gyártás ideje | ×1 | ×0,65 |
|  | Egy újrarendezés integritásköltsége | ×1 | ×0,7 |

### Kereskedelem {#trading}

| Érték | Mit változtat | 1. szint | 100. szint |
| :--- | :--- | ---: | ---: |
| **Kereskedelem** (Ösztön) | Árak a Boltban, valamint egy gyártás vagy a Kovácsműhely kreditje és Thuliuma | ×1 | ×0,85 |
|  | Mit fizet a Bolt visszavásárláskor | ×1 | ×1,1 |
|  | Egy aukciós hirdetés letétje | ×1 | ×0,5 |


<!-- skills-buffs:end -->

## Hol érzed {#where-you-feel-it}

- **Lézerek.** A Lézertechnika megváltoztatja minden sorozat sebzését és találati esélyét; a mellémenő sorozat lebegő „Miss” feliratot mutat, és a lőszerét így is elhasználja ([Harc](/wiki/03-Mechanics/Combat.md#laser-tech)). A lézereid hatótávja a hajód sajátja: a Lövészet az egyszerű x1-től eltérő lőszerrel elért találataidtól lép szintet, de csak a Mine-ra hat (lent).
- **Rakéták.** A Rakétatechnika megváltoztatja minden rakéta sebzését és az esélyt, hogy egy rakéta hibás gyújtású lesz ([Rakétatechnika](/wiki/06-Items/Rockets.md#rocket-tech)).
- **Találatok elviselése.** A Szívósság levesz egy részt minden találatból, amelyet kapsz, a Kitérés növeli az esélyt, hogy egy egyenes találat semmit sem tesz, a Pajzstechnika pedig növeli a találatnak azt a részét, amelyet a pajzsaid felfognak, és gyorsabban tölti újra a pajzsodat ([Harc](/wiki/03-Mechanics/Combat.md#grit-and-evasion)). A Tömeg növeli a hajótestedet.
- **Gyógyítás.** A Gyógyítás erősebbé teszi a saját felszerelésed gyógyításait: a Repair Drone javítását, egy Emergency Repairt, valamint az általad használt Heal Podot, Channel Healt és Channel Shieldet ([Képességek](/wiki/03-Mechanics/Abilities.md#pilot-skills)). A Miyukin ez a három képesség ezenkívül kevesebbet vár két használat között. Azzal a hajótesttel edződik, amit a gyógyításaid helyreállítanak; biztonságos zónában lévő hajó gyógyítása nem számít. A Support Rocket minden szinten ugyanazt a fix mennyiséget gyógyítja, és mégis ad Gyógyítás-XP-t.
- **Álcázás.** A Lopakodás lerövidíti a várakozást, miután egy álcázás véget ért, a Cloaking CPU-nál ([Extrák](/wiki/06-Items/Extras.md#cloaking-cpu)) és a Chameleonnál ([Képességek](/wiki/03-Mechanics/Abilities.md)) is. Az álcázva töltött másodpercekből edződik; biztonságos zónában egy sem számít. Minden repülés számít, parancs nélkül is, akkor is, ha valami magával húzza a hajódat; a helyben maradó hajó csak addig számít, amíg parancsokat adsz.
- **Képességek.** A Reflexek rövidítik a képességeid töltődési idejét, a Taktika pedig tovább tartja őket ([Képességek](/wiki/03-Mechanics/Abilities.md#pilot-skills)). A Szabotázs erősíti a mérgeket.
- **Mine.** A Szabotázs növeli a Mine sebzését, a Lövészet pedig gyorsabban és messzebbre dobja ([Extrák](/wiki/06-Items/Extras.md#mine)).
- **Sebesség.** A Hajtóműelmélet hozzátesz a sebességedhez, a hajtóművek és az Afterburner mellett ([Sebesség](/wiki/03-Mechanics/Speed.md)). Mérsékli a lassítást is: egy Freeze Rocket vagy egy Recon Slow képessége kevesebbet vesz el a sebességedből.
- **Felvétel.** Az Ösztön növeli minden zsákmánysor esélyét, ahogy egy Loot Luck Booster is, és a kettő összeadódik; az Antianyag növeli a felvett Dark Mattert ([Rakomány](/wiki/03-Mechanics/Cargo.md), [Dark Matter](/wiki/03-Mechanics/Dark-Matter.md)).
- **Sugárzás.** A Sugárzásvédelem csökkenti a sugárzás dózisát a fekete lyuknál, a N.U.K.E. és a Gravitational N.U.K.E. sugárzási zónáiban, a kotrók köreiben, a pulzároknál és az Unwakened aurájában ([Feketelyuk](/wiki/03-Mechanics/Black-Hole.md)).
- **Otthon.** A Kitermelés és a Logisztika megváltoztatja, mit termel és mennyit tárol a [Skylab](/wiki/03-Mechanics/Skylab.md) (a Logisztika emellett növeli, hányat vihetsz minden [rakétából](/wiki/06-Items/Rockets.md)), az Ösztön növeli a két gyűjtőjét, a Gyártás rövidíti az állomáson zajló gyártásokat, a Tudomány gyorsabban tölti a [Kutatóközpontot](/wiki/03-Mechanics/Research.md) és hamarabb befejezi az általad indított kutatásokat, a Kereskedelem pedig csökkenti a Bolt árait, valamint az állomáson zajló gyártások kredit- és Thulium-költségét, növeli, amennyit a Bolt visszavásárláskor fizet, és csökkenti egy hirdetés letétjét az [Aukción](/wiki/03-Mechanics/Auction.md). A [Kovácsműhelyben](/wiki/06-Items/Forge.md) a Kereskedelem csökkenti egy lépés kreditjét és Thuliumát, valamint egy összevonás kreditjét ([Fokozatemelés](/wiki/06-Items/Forge.md#tier-up)), a Gyártás pedig csökkenti az integritást, amelyet egy újrarendezés elvesz egy darabból ([Integritás és repedések](/wiki/06-Items/Forge.md#integrity-and-fractures)).

## Hogyan fizet az XP {#how-xp-is-paid}

A szerver XP-t fizet azért, amit csinálsz, bárhol repülsz, ebben a sorrendben:

1. **A farmolásellenes szabály.** A vállalati vagy csoporttársnak okozott, vagy tőle kapott találat nem fizet semmit, és semmit sem fizet az sem, ami egy biztonságos zónában vagy újraéledési védelem alatt álló hajóval vagy hajón történik. A Tömeg, a Szívósság alacsony hajótestének és a Hajtóműelmélet másodpercei csak addig számítanak, amíg a hajód él, nem áll védelem alatt, és az utolsó percben adtál parancsot: a szabad ég alatt parkoló hajó semmit sem keres.
2. **Az óránkénti puha plafon.** A plafonnal rendelkező érték addig teljes XP-t fizet, fölötte csak egy részét, az érték saját egységében számolva (a leadott lövések, a kiadott parancsok, a megkeresett XP) az UTC óra szerinti órára. Az új bejelentkezés nem nyitja újra az ablakot, a számok a fenti listában és az alábbi táblázatban vannak.
3. **Edzési sebesség.** A készséget irányító attribútum növeli a készség által keresett XP-t, az attribútum minden szintjével jobban (a plafont ez előtt számolják, így a plafon a tevékenységet korlátozza, nem a sebességet).
4. **Az attribútum része.** A készség kapja az XP-t, az attribútuma pedig egy részét, amelyet soha nem plafonoznak és nem gyorsítanak.

A táblázat felsorolja, mi fizet XP-t, értékenként. Az XP a második oszlopban megnevezett dolog minden egységére jár.

<!-- skills-xp:begin -->
<!-- Generated from server/Resources/PilotSkills.json by scripts/skills-wiki.sh: don't edit by hand. -->

| Érték | Mi fizet XP-t | XP | Óránkénti puha plafon |
| :--- | :--- | ---: | ---: |
| **Tömeg** | Minden 10 mp repülés, ha az utolsó 1 perc alatt adtál parancsot: a hajó hajótestszintje, plusz 0,2 minden beszerelt lemezért, ×1,5 teli raktérnél | 0,8 | Nincs |
| **Szívósság** | A maximális hajótestedből minden 1%, amelyet ellenségnek vagy veszélynek veszítesz | 1 | 300 XP óránként |
|  | Minden 10 mp, amíg a maximális hajótested 25%-a alatt vagy | 5 |  |
| **Reflexek** | Minden parancs, amelyet a játék elfogad: egy képesség, egy extra, egy új célpont, egy felvétel, egy gyártás, egy formációcsere, egy rakéta vagy egy ugrás. Egy új célpont legfeljebb 4 mp alatt egyszer fizet, egy felvétel legfeljebb 1 mp alatt egyszer, egy rakéta legfeljebb 1 mp alatt egyszer | 1 | 600 parancs óránként |
| **Ösztön** | Minden rakománydoboz, amelyet felveszel, kézzel vagy Retrieverrel | 2 | 600 XP óránként |
|  | Minden tárgy egy küldetésjutalomból, amelyet átveszel | 10 |  |
|  | Az első alkalom, amikor Ritka vagy jobb minőségű tárgyat veszel fel (tárgyanként egyszer, örökre) | 25 |  |
| **Lézertechnika** (Reflexek) | Minden sorozat, amelyet leadsz | 0,1 | 1 800 lövés óránként |
|  | Minden sorozat, amely hajót talál el | 0,1 |  |
| **Rakétatechnika** (Reflexek) | Minden rakéta, amelyet kilősz | 0,1875 | 130 rakéta óránként |
|  | Minden rakéta, amely hajót talál el (rakétánként egyszer, akárhány hajót sebez a robbanása) | 0,375 |  |
| **Antianyag** (Ösztön) | Minden Dark Matter egység, amelyet egy felvételnél kapsz | 2,2 | Nincs |
| **Lövészet** (Reflexek) | Minden találat egy olyan sorozatból, amelyet az egyszerű x1-től eltérő lőszerrel lőttek (×1,5 minden lőszerfajta első 10 perc idejére egy óra szerinti órában) | 0,1 | 3 000 találat óránként |
|  | A Mine minden találata és minden másodperc, amelyet egy ellenség az Energetic Wallodban tölt | 0,1 |  |
| **Szabotázs** (Reflexek) | A Mine minden találata és minden másodperc, amelyet egy ellenség az Energetic Wallodban tölt | 0,5 | 1 200 XP óránként |
|  | Minden másodperc, amíg egy méregod hat egy ellenségen | 0,3333 |  |
|  | Minden eldobott Mine (egyszer fizet, amikor a dobást a játék elfogadja) | 5 |  |
| **Kitérés** (Reflexek) | Minden rád irányuló ellenséges támadás, amely célt téveszt, vagy amely elől kitérsz | 1 | 600 XP óránként |
| **Taktika** (Reflexek) | Minden képesség, amelyet lézerhatótávon belüli ellenséggel nyomsz meg | 2 | 600 XP óránként |
| **Pajzstechnika** (Szívósság) | A maximális pajzsodból minden 1%, amelyet az ellenséges találatok elvisznek | 0,2 | 300 XP óránként |
| **Gyógyítás** (Tömeg) | Egy hajó maximális hajótestéből minden 1%, amelyet egy gyógyításod helyreállít | 0,2 | 300 XP óránként |
| **Lopakodás** (Reflexek) | Minden álcázva töltött másodperc, ha az utolsó 1 perc alatt adtál parancsot, vagy amíg a hajód repül, biztonságos zónán kívül | 0,1 | Nincs |
| **Sugárzásvédelem** (Szívósság) | Minden másodperc egy sugárzási sávban | 0,2 | Nincs |
|  | A maximális hajótestedből minden 1%, amelyet a sugárzás elvesz | 1 |  |
| **Hajtóműelmélet** (Tömeg) | Minden másodperc a hajód sebességének 80%-a fölötti repülésből, Afterburner alatt kétszer annyi | 0,1 | Nincs |
| **Tudomány** (Ösztön) | Minden tudományegység, amelyet a Kutatóközpont eléget | 0,05 | Nincs |
|  | Minden technológia, amelyet befejezel | 25 |  |
| **Kitermelés** (Ösztön) | Minden erőforrás-egység, amelyet a Skylabod termel, begyűjtéskor fizetve | 0,1 | Nincs |
| **Logisztika** (Tömeg) | Minden erőforrás-egység, amelyet a Skylab bankjába betéteszel | 0,05 | Nincs |
| **Gyártás** (Reflexek) | Minden másodpercnyi gyártási idő, amelyet befejezel, begyűjtéskor fizetve | 0,1 | Nincs |
| **Kereskedelem** (Ösztön) | Egy kereskedés értékének minden 10 000 Creditje az Aukción vagy a Boltban, kereskedésenként legfeljebb 1 000 000 Creditig számolva (egy Thulium annyit ér, amennyire az Aukció értékeli) | 1 | 600 XP óránként |

<!-- skills-xp:end -->

Repülés közben a repülési képernyő rövid sorokban mutatja a keresett XP-t, néhány másodpercenként összegyűjtve, egy szalagcím pedig megmondja, ha egy érték szintet lép, és mi változott (a Játéknapló egy sort megőriz róla). Az az érték, amely megkapja az első XP-jét, egyszer kerül bejelentésre. A készségek által mozdított számok tooltipjei ezt is megmondják, külön Pilóta sorban, a Hangár Sebzés csempéje pedig kihagyja a készségeket, és ezt ki is írja: akkor érvényesülnek, amikor lősz.

## Szintlépés {#levelling-up}

Egy szint több XP-be kerül, mint az előző, egy rögzített aránnyal, így az első szintek gyorsan jönnek, az utolsók sokáig tartanak. Minden értéknek ugyanez a görbéje. A buff, amelyet egy szinten kapsz, minden pilótának ugyanaz: csak az függ attól, mit csinálsz, milyen gyorsan éred el.

<!-- skills-curve:begin -->
<!-- Generated from server/Resources/PilotSkills.json by scripts/skills-wiki.sh: don't edit by hand. -->

| Szint | A szint XP-je | XP összesen az 1. szinttől | Minden buff hányada |
| :--- | ---: | ---: | ---: |
| 2 | 40 | 40 | 1,01% |
| 10 | 66 | 468 | 9,09% |
| 25 | 170 | 2 174 | 24,24% |
| 50 | 822 | 12 851 | 49,49% |
| 75 | 3 968 | 64 397 | 74,75% |
| 100 | 19 157 | 313 258 | 100% |

<!-- skills-curve:end -->

## Képességelágazások {#skill-forks}

Egyes szinteken egy érték **elágazást** kínál: választást két kis külön bónusz, az A és a B oldal között. A bónusz ahhoz adódik, amit az érték szintjei már adnak, és semmit sem vált le belőle. Az elágazások a tieid, mint a szintek: minden hajóban hatnak, és a wipe nem nyúl hozzájuk.

A **Pilótakészségek** oldalon választhatod ki őket. Nyiss meg egy értéket, és az elágazásai a részleteknél vannak, vagy nyomd meg a **Következő választás** gombot a lap fölötti kártyán. Ugyanez a kártya összeadja a választásaidat, harci és gazdasági összegzésre bontva. Akkor válassz, amikor a hajód dokkolva van: repülés közben a választást és a módosítást elutasítja a játék, a hajó pedig felszálláskor veszi fel az elágazásaidat.

<!-- skills-forks:begin -->
<!-- Generated from server/Resources/Loadout.json and Progression.json by scripts/skills-wiki.sh: don't edit by hand. -->

- **Mérföldkövek**: Elágazás akkor nyílik, amikor egy érték eléri a 25 / 50 / 75 / 100. szintet: értékenként 4 elágazás, összesen 84
- **Választás**: Ingyenes. Az A vagy a B oldalt választod, és a választásod megmarad, amíg meg nem változtatod
- **Választás módosítása**: Az alábbi táblázat kreditjébe vagy Thuliumába kerül, módosításonként egyszer; valódi pénzbe soha
- **Ingyenes módosítás**: Az elágazások megjelenésekor a módosítás 7 napig ingyenes lehet. Amíg az, az oldal jelzi

| Mérföldkő | Kredit | Thulium |
| :--- | ---: | ---: |
| 25. szint | 100 000 | 20 |
| 50. szint | 400 000 | 80 |
| 75. szint | 900 000 | 180 |
| 100. szint | 1 600 000 | 320 |

| Érték | A oldal | B oldal |
| :--- | :--- | :--- |
| **Tömeg** | +2% maximális hajótest | +5% raktér mérete |
| **Szívósság** | -1% kapott sebzés | +1% maximális pajzs |
| **Reflexek** | -2% képességek újratöltési ideje | +3% Flux-visszatöltés |
| **Ösztön** | +0,5 pont zsákmányesély | +2% XP kilövésekből |
| **Lézertechnika** | +2% lézersebzés | +1,5% lézer-találati esély |
| **Rakétatechnika** | +2% rakétasebzés | -3% rakéta-újratöltési idő |
| **Antianyag** | +5% Dark Matter | +1% esély dupla Dark Matterre |
| **Lövészet** | +4% Mine dobótávolság | +2% különleges lőszer |
| **Szabotázs** | +3% méreg- és aknasebzés | +5% méreg időtartama |
| **Kitérés** | +0,75% kitérés | +4% sebesség 2 mp-ig kitérés után |
| **Taktika** | +2% képességek időtartama | -3% Flux-költség |
| **Pajzstechnika** | +0,5 pont pajzselnyelés | +2% pajzstöltődés |
| **Gyógyítás** | +2% javítóerő | +3% gyógyítás más hajókon |
| **Lopakodás** | -4% álcázás újratöltési ideje | +2% Ambush-sebzés |
| **Sugárzásvédelem** | -4% sugárdózis | +2% sebzés sugárzásban |
| **Hajtóműelmélet** | +1% sebesség | +3% Afterburner időtartama |
| **Tudomány** | +3% tudománypont üzemanyagonként | -3% kutatási idő |
| **Kitermelés** | +3% Skylab-termelés | +4% ritka nyersanyag esélye |
| **Logisztika** | +4% banki kapacitás | +3% gyűjtőkapacitás |
| **Gyártás** | -3% gyártási idő | +2% esély dupla gyártásra |
| **Kereskedelem** | -1,5% bolti árak | -2% aukciós díjak |

<!-- skills-forks:end -->

## A Pilótakészségek oldal {#the-pilot-skills-page}

A **Pilótakészségek** oldal az állomás egyik oldala, az oldalsáv **Pilóta** sorának első füle. Az egész fát egyetlen lapon mutatja: az attribútumok és a készségek öt csoportja **kártyák**, egymás mellett (széles képernyőn három, keskenyen kevesebb; ha a lapon négy oszlopnak van hely, a Harc hat készsége két oszlopban áll a kártyáján belül). Egy készség egy sor: bal oldalt egy ikon egy csempén, a neve, a jobb szélen pedig a szintje egy **gyűrűben**, amely az adott szint XP-jével töltődik. A csempe és a gyűrű a készséget irányító attribútum színét viseli (Tömeg zöld, Szívósság kék, Reflexek arany, Ösztön lila), így a fa a színekről leolvasható. Az a készség, amely még nem keresett XP-t, szürke, a szintje helyén kötőjellel, üres gyűrűben (a Lézertechnika és a Rakétatechnika mindig mutatja a sajátját). Tartsd az egérmutatót egy soron, hogy lásd, mit csinál a készség, melyik attribútum irányítja vagy mely készségeket edzi, az XP-jét és mitől nő; eközben kivilágosodik az attribútum, amely irányítja, vagy a készségek, amelyeket edz.

Egy készség részletei ugyanazok a szavak, az XP-sáv és egy csúszka, amellyel bármelyik szintet megnézheted az 1-től az utolsóig, egy kis táblázattal arról, mit változtat a készség az 1. szinten, a mostani szintedén, az előnézett szinten és az utolsón. **Elég széles oldalon** (a részletek két fele ilyenkor egymás mellett áll) a kiválasztott készség részletei mindig az oldal alján állnak: a lap első készségéé, amíg másikra nem kattintasz, aztán azé, amelyre kattintottál. A kattintás kiválaszt, nincs bezárás gomb, és az Esc nem zárja be. **Keskenyebb oldalon és a repülési ablakban** egy sorra kattintva a részletek ehelyett csíkként nyílnak meg a kártyasora alatt, egyszerre egy készségé: kattints újra a sorra, használd a bezárás gombot, vagy nyomd meg az Esc-et az elrakásához. Az oldalsáv sora jelvényt kap, ha egy készség szintet lépett azóta, hogy utoljára megnyitottad az oldalt, és a Boosterek ablak egy kártyája összegzi, mit változtatnak a készségeid.

Repülés közben ugyanez a lap a **Pilótakészségek** ablak. Nyisd meg az eszköztár Pilótakészségek gombjával (széles képernyőn) vagy a billentyűjével, alapesetben a K-val (Beállítások, Irányítás). Olyan ablak, mint a többi: mozgathatod, átméretezheted, és megjegyzi a helyét és azt, hogy nyitva volt-e. Csak a készségeidet mutatja: a szintek akkor lépnek, amikor megérkeznek a repülés XP-sorai, és egy sorra kattintva ugyanezek a részletek nyílnak meg az ablakban.

## Mi marad meg {#what-is-kept}

- **Minden wipe-on át.** A fa a fiókod része: a wipe nem változtat egyetlen szinten és XP-n sem, és a Tranzittárolónak semmi köze hozzá ([Amit megtartasz](/wiki/03-Mechanics/Wipe-Timeline.md#what-you-keep)).
- **Az elágazásaid.** A wipe minden választást megtart, és a később vett hajó is átveszi őket. Regionális szerveren a hajód az otthon meghozott választásaiddal repül. A fiók törlésekor ezek is törlődnek.
- **A regionális szervereken.** Az XP, amelyet a Singaporen vagy az US Easten repülve keresel, hazatértedkor hozzáadódik a készségeidhez, az ott először használt érték is, és az ott felhasznált óránkénti plafon veled jön. Az ott repülő pilóta Pilótakészségek oldala a regionális szerver számait olvassa, azzal az XP-vel, amelyet a hajója az utolsó mentése óta keresett. Hogy mi más működik regionális szerveren, azt a [Szerverek](/wiki/03-Mechanics/Servers.md) írja le.
- **A fiók törléséig.** Egy fiók törlése törli a szintjeit.

A buffoknak nincs más plafonjuk, mint az utolsó szint: aki mindent felfejlesztett, olyan erős, mint ahogy a táblázatok mondják.
