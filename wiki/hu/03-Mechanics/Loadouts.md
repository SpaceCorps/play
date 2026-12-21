<!-- wiki-i18n source: 845b8be3ae0b697e -->
<!-- wiki-i18n title: Felszerelések -->
# Felszerelések {#loadouts}

A **felszerelés** egy hajó és **minden, ami rá van szerelve**, tárgyanként elmentve: lézerek, pajzsok, hajtóművek és Adaptív Magok az erősítőikkel, celláikkal és tolómoduljaikkal, extrák, képességhelyek, törzslemezek, drónok a felállásukkal, a gyorssáv, és minden darab kovácsolási szintje és varázslatai. A magadnál tartott lőszert és rakétákat név és darabszám szerint őrzi. Alkalmazd, és a hajónak ugyanaz a felszerelése és ugyanazok az értékei lesznek. **30 felszerelést** tarthatsz meg, mindegyiknek legfeljebb 40 karakteres nevet adhatsz.

**Egy percben**

- A **Hangár** oldalon a hajótábla alatti **Felszerelések** sáv elmenti a hajót, amelyet nézel, és alkalmaz egy elmentettet.
- A felszerelésben lévő tárgy **zárolt**: nem adható el, nem hirdethető meg az Árverésen, nem adható fel donorként egy Kovácsműhely-összeolvasztásban, és nem törölhető. Egyedül a **Gyártás felszerelésfejlesztése** használhatja fel: előbb rákérdez, majd a felszerelések megkapják a fejlesztett darabot. Bármelyik tárgyra külön is tehetsz **lakatot**, és az ezt is megtiltja.
- Az **Alkalmazás** először megmutatja, mi változna. Egy hajón egyszerre csak egy felszerelés van.
- Egy [Aréna](/wiki/03-Mechanics/Arena.md)-meccsen a felszerelésedet a meccs megnyitásakor **lemásolják**, így semmi sem veszhet el belőle.

## Mentés és alkalmazás {#saving-and-applying}

- A **Mentés** megőrzi a hajót, ahogy éppen áll, egy beírt név alatt. A **C billentyű** két konfigurációját őrzi: alapból **Mindkettő** mentődik, vagy csak az **1. konfig.** vagy a **2. konfig.** A tárgyak a tieid maradnak.
- Az **Alkalmazás** megnyit egy lapot azzal, ami **felkerül a hajóra**, ami **lekerül**, ami **a felszerelésben marad**, ami **egy másik hajódról jön** és ami **elveszett**, és csak az **Alkalmaz** gombja változtatja meg a hajót. A felszerelés saját hajóján minden tárgy a saját helyére tér vissza. **Másik törzsön** a legerősebb, ide illő tárgyak foglalják el a helyeket, a többi a felszerelésben marad: öt lézer egy két lézerhelyes Protoson a két legjobbat szereli fel, egy nagyobb hajón mind az ötöt. Az értékek ilyenkor eltérnek az eredeti hajóétól.
- **Egy tárgy egyszerre egy hajón van.** Az alkalmazás leveszi a tárgyakat arról a hajóról, amelyiken voltak, és a lap ezt közli.
- Az alkalmazás a Hangár saját szabályait követi: **biztonságos zóna** és néhány másodperc harcon kívül ([A Hangár repülésben](/wiki/03-Mechanics/Hangar.md#when-it-is-open)). A C billentyű váltását a két konfiguráció között a felszerelések nem változtatják meg.
- A mentett **kinézet** visszakerül, ahol a tiéd, és illik a hajóhoz.
- Az **Átnevezés**, a **Felülírás** (a felszerelés ekkor azt tartalmazza, amije a hajónak most van) és a **Törlés** előbb rákérdez. Egy felszerelés törlése nem ad el és nem veszít el semmit: a tárgyai feloldódnak, hacsak egy másik felszerelés vagy egy lakat nem tartja őket.

## Zárolt tárgyak {#locked-items}

Egy tárgy **zárolt**, amíg **bármelyik** felszerelésben van, vagy **lakat** alatt áll. Ugyanaz a tárgy több felszerelésben is lehet, és zárolt marad, amíg mindből ki nem kerül. A csempéjén egy kis jelzés megmondja, miért: **Lakattal zárva**, **Egy felszerelésben van** vagy mindkettő. A lakat gombja rávitt egérnél jelenik meg: feltenni vagy levenni. A lőszer, a rakéták és az erőforrások halmokban jönnek, és nem lakatolhatók.

Az elutasítás mindenhol ugyanaz: *Ez a tárgy egy felszerelésben vagy lakattal zárolt. Előbb oldd fel.* Érvényes az Árverésre, egy Kovácsműhely-összeolvasztás donorára, a Hangár törlésére és a **lakattal** zárt darabok minden felhasználására (a drón fejlesztését is beleértve). A Kovácsműhely fokozatemelése, hangolása, újrarendezése és javítása úgy változtat egy darabon, hogy nem használja fel, ezért sosem kellett hozzájuk a zárolás feloldása.

A leltárban **szűrőgombok** vannak ehhez: **Mind**, **Zárolt**, **Felszerelésben**, **Lakat** és **Szabad**. Van **ritkaság** menü, **kovácsolási szint** menü, **Összevetés** (válassz két tárgyat, hogy egymás mellett lásd őket) és **Szűrők**, ezek elmentett kombinációi ([Leltár és felszerelés](/wiki/03-Mechanics/Inventory.md)).

### Felszerelésben lévő darab fejlesztése {#upgrading-a-piece-in-a-loadout}

A Gyártás felszerelésfejlesztése ([Modulfejlesztések](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly): Damage Amp III-ból Damage Amp IV, Starfire-III-ból Helios Beam) elhasznál egy darabot, és újat készít. Ha a választott darab felszerelésekben van, a Gyártás **előbb rákérdez**, és megnevezi őket (az első ötöt, utána „és még N”). Ha igent mondasz, a munka a szokott módon indul, ugyanazzal az árral és idővel.

- **Amikor átveszed,** minden felszerelés, amely a régi darabot tartotta, helyette az újat tartalmazza, ugyanannak a konfigurációnak **ugyanazon a helyén**, **ugyanazokkal a modulokkal** (a lézer megtartja a vele elmentett erősítőket). Az új darab attól a pillanattól zárolt bennük, hogy létrejön.
- **Amíg a munka fut,** ezekben a felszerelésekben nincs darab azon a helyen: alkalmazáskor elveszettként szerepel. A hely megmarad az új darabnak, és semmi sem lesz elveszettnek jelölve.
- **Ha megszakítod a munkát,** a régi darab visszakerül, és a felszerelések követik. A wipe-kor még várakozó munkát a wipe ugyanígy megszakítja.
- **Továbbra is elutasított:** a **lakattal** zárt darab, a **hajón viselt** darab (előbb vedd le: a fejlesztett darab szabadon kerül vissza, és a felszerelés akkor teszi fel újra, amikor alkalmazod), valamint az a lézer, pajzs, hajtómű vagy mag, amelyben **ténylegesen modulok vannak**. Az a lézer, amelynek erősítői csak egy felszerelésben vannak elmentve, fejleszthető.

## Erő {#power}

Minden felszerelés mutatja az **Erejét**: mennyire erős a felszerelés egy harcban, a szerver számolja a tényleges sebzésből, pajzsból, törzsből és sebességből a kovácsolási szintekkel és varázslatokkal. **A fejlődésed is beleszámít:** a pilótakészségeid, az osztályod, a másodpilótád, az elágazásaid és a hajótípus rácsában lévő modulok megváltoztatják ezeket az értékeket, így ugyanazok a tárgyak magasabb sávba kerülhetnek egy fejlődött pilótánál. A hajókészlet, a Flux és a képességek nem számítanak bele az Erőbe. A **sáv** (**Kezdő**, **Középső** vagy **Késői**) az a tartomány, amelybe esik. A tornák korlátozhatják az Erő-sávot ([Tornák](/wiki/03-Mechanics/Tournaments.md#gear-rules)); a Versenymódnak nincs felszerelési korlátja.

## Wipe után {#after-a-wipe}

A felszerelés, a neve, a hajója, a helyek elrendezése, a képességek, a drónok, a felállás és a gyorssáv **átvészeli a wipe-ot**; a **tárgyai a wipe saját szabályait követik** ([A wipe és a hajóid](/wiki/03-Mechanics/Hangar.md#the-wipe-and-your-ships)). Ami elveszett, az **„n tárgy elveszett”** felirattal látszik, és az **Az elveszettek pótlása** kártya a pótlás árát kreditben, Thuliumban és anyagokban adja meg a Bolt-kedvezményeddel (a kovácsolási szintek nincsenek benne; ha a hajó is elveszett, az ára hozzáadódik).

## Buildek {#builds}

A **build** egy felszerelés megosztható formája (tárgynevek); a felszerelés az a forma, amelyet birtokolsz (tárgyról tárgyra). A Buildek oldal **Mentés felszerelésként** gombja megőrzi, amid egy buildből megvan, a **Felszerelés** felteszi a hajódra, a felszerelés-sáv **Exportálás buildként** gombja pedig egy felszerelést a **Saját buildek** közé ír ([Buildek](/wiki/01-General/Recipe-Book.md)).
