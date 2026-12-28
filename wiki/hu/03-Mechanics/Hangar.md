<!-- wiki-i18n source: b26f72571d8cb3c2 -->
<!-- wiki-i18n title: Hangár -->
# A hangár repülés közben {#the-hangar-in-flight}

A hajód cseréjéhez nem kell visszatérned a bázisra. Biztonságos zónán belülről megnyithatod a **hangár** ablakot (a bal felső eszköztár raktár ikonú gombja), és megváltoztathatod, mi van felszerelve, átválthatsz a másik konfigurációra, vagy repülhetsz egy másik hajóval, amely a tiéd, a játék elhagyása nélkül. Az ablak az állomás hangár oldala, ugyanazokkal a foglalatokkal, értékekkel és leltárral, egy ablakban a játék fölött. A tárgyak illeszkedéséről lásd: [Leltár és felszerelés](/wiki/03-Mechanics/Inventory.md).

![The Hangar window in flight, opened at the station on its Drones view: the drones, the list of drone formations and the inventory](../../img/wiki-img/shots/hangar-window.jpg)

## Mikor nyitott {#when-it-is-open}

Egy módosítás csak akkor engedélyezett, amíg mindez igaz:

- **Biztonságos zóna véd.** Minden otthoni bázis állomásának és minden portálnak védőgyűrűje van (lásd: [Harc](/wiki/03-Mechanics/Combat.md)); a határszektor Mission Control-állomásának nincs. Ezen belül akkor vagy védett, ha 5 másodperc telt el azóta, hogy eltaláltak, és 15 azóta, hogy lőttél.
- **Harcon kívül voltál** még néhány másodpercig: alapértelmezetten **10**. Ez akkor számít, ha azonnal védetten érkezel, egy portálon át, harccal a hátad mögött.
- Nem vagy álcázva, nem vagy a saját EMP-d ablakában, és nem vagy a [feketelyuk](/wiki/03-Mechanics/Black-Hole.md) közelében, és nincs a levegőben egyetlen saját rakétád sem.

A folyamatban lévő javítások nem akadályoznak. Bárhol máshol a hangár ablak még megnyílik, de csak olvasható. Egy borostyánsárga sáv megmondja, miért, és visszaszámolja a másodperceket, ha várakozásról van szó („Az imént még harcban voltál. Várj 6 másodpercet a hajód módosításához.”). A szerver is érvényesíti, így a harcmezőn semmi sem módosíthat hajót.

## Mit módosíthatsz {#what-you-can-change}

- **Bármit felszerelhetsz és leszerelhetsz**, mindenféle foglalatban: lézerek, generátorok (pajzsok, hajtóművek, adaptív magok), rakétavetők, extrák, képességfoglalatok, drónfoglalatok és páncélzatfoglalatok, és a beléjük szerelt erősítők, cellák és fúvókák. Húzd a tárgyakat a foglalatokra, vagy kattints rájuk, pontosan úgy, mint az állomáson. A hajód azonnal követi: az értékek, a lézerek, a képességek és a gyorssáv.
- **Összes leszerelése.** A hangár bal oszlopának legalján álló **Összes leszerelése** gomb (az állomáson szándékosan messze van a **Játék** gombtól, hogy egy a Játék gombra szánt kattintás soha ne ürítse ki a hajódat) egy lépésben kiüríti az **Űrhajó** nézetben mutatott konfigurációt: a lézereket, pajzsokat, hajtóműveket, adaptív magokat, rakétavetőket, extrákat és képességfoglalatokat **és a drónjaid foglalataiban lévő lézereket és pajzsokat**, a beléjük szerelt erősítőkkel, cellákkal és fúvókákkal együtt. Minden visszakerül a készletedbe, vagy mind, vagy semmi. A **drónjaid a tieid maradnak** (drónt soha nem szerelnek hajóra, így nincs mit róla leszerelni), és a **drónformáció**, amelyet viselsz, rajta marad. A másik konfigurációhoz nem nyúl. Repülés közben minden változtatás szabályai érvényesek: biztonságos zónából, harcon kívül. A **Drónok** nézetnek saját gombja van, amely csak a drónok foglalatait üríti ki.
- **Bármelyik konfiguráció.** Előkészítheted a Konfig 2-t, miközben a Konfig 1-gyel repülsz, aztán átválthatsz a **Konfigváltás** billentyűvel. A hangár **Repülés: Konfig** gombja ugyanezt a váltást végzi.
- **Bármelyik hajó.** Állíts be egy másik hajót aktívnak, és onnan repülsz vele, ahol vagy. A hajód modellje megváltozik a közelben lévők előtt.
- **Egy új pajzs, hajtómű vagy adaptív mag üresen indul**, mint az állomáson: a konfigurációjának pajzstöltése üres, amíg újra nem töltődik.
- **Drónformációk.** A Drónok nézet a drónjaid alatt felsorolja a formációkat, amelyek a tieid. Nem kell őket felszerelni: repülés közben húzol egyet a gyorssáv Formációk listájából egy helyre, és a hely kattintása vagy billentyűje viseli, ugyanazzal a 2 másodperces várakozással, mint bárhol, biztonságos zónában is ([Drónformációk](/wiki/03-Mechanics/Formations.md)).
- **Rakétavetők.** Az **Űrhajó** nézet **Rakétavetők** kártyáján minden hajón egy hely van, a Protosauron és az Ironcladeken kettő. A II–V. Rakétavető csak helyre szerelve működik: húzd a helyre, vagy kattints rá. Az üres hely a beépített RL1-ként lő, és minden konfigurációnak saját helyei vannak ([Rakéták](/wiki/06-Items/Rockets.md#firing)).
- **Extrák.** A négy átlagos hajónak, a Protosnak, a Kitefinnek, az Ostirionnak és a Nomadnak (azoknak, amelyekkel kezdesz vagy amelyeket megveszel) konfigurációnként 2 extrafoglalata van; a négy hajónak, amelyet a Gyártásban készítesz, a Paragonnak, az Ironcladnek, a Wraithnek és a Stormnak, 3. A Skylabod Extra Slots CPU-i 3, 5 vagy 7 foglalatot adnak még hozzá: 5, 7 vagy 9 az átlagos hajóknál és 6, 8 vagy 10 a gyártottaknál ([Extrák](/wiki/06-Items/Extras.md#extra-slots-cpus)). A 0.4.10-zel egy átlagos hajó harmadik extráját leszerelték, és a leltáradba került: semmi sem törlődött, és egy csevegőüzenetet kaptál.
- **Hajótest-páncélzat.** Minden hajónak vannak [páncélzatfoglalatai](/wiki/06-Items/Hull-Plating.md#hull-plate-slots) a hajótest-páncélzatnak: a Bolt négy hajójának 3 van, kezdettől nyitva, a hajóknak pedig, amelyeket készítesz, több, mindegyik zárolva, amíg a Skylabben ki nem kutatod. A páncélzat, amelyet felszerelsz vagy leszerelsz, megtartja a hajótested arányát, és rajta marad, ha konfigurációt váltasz.
- **Kinézet.** Az Űrhajó nézet **Kinézet** szakasza a hajótest-páncélzat után, és a Drónok nézet **Drónok festése** mezője megnyitja a **Ruhatárat**, ahol skineket, aurákat és kipufogókat próbálhatsz fel a forgó hajódra, mielőtt viselnéd őket. Ahol a felszerelés cserélhető, a kinézet is ([Kozmetika](/wiki/06-Items/Cosmetics.md)).
- **P.E.T.-ek.** A **P.E.T.** nézet tartalmazza a Bölcsőt, ahol egy Cluster Chunkból és egy Orvium Reinforced Plate-ből P.E.T. lesz, a P.E.T. Stationt (a helyeit, hová van felszerelve és BE van-e kapcsolva) és a keresztezést. Repülés közben a Bölcső működik (összeszerelés, átvétel, keresztezés és elengedés), a dokkolás és a leválasztás viszont csak egy állomáson leszállt hajóval lehetséges ([P.E.T.-ek](/wiki/03-Mechanics/Pets.md)).

Az eladás nem tartozik az ablakhoz: az [Aukciót](/wiki/03-Mechanics/Auction.md) megnyitó kalapács az állomás Hangárjához tartozik, maga az Aukció pedig az állomás egyik oldala.

A Könyvtár **Buildek** oldala be tudja importálni, ami az egyik hajódon fel van szerelve, a két konfiguráció bármelyikében, olyan buildként, amelyet szerkeszthetsz, kiszámolhatsz, elmenthetsz a fiókodban és megoszthatsz ([Buildek](/wiki/01-General/Recipe-Book.md#import)).

## Hajócsere {#changing-ship}

A hajónak, amelyre váltasz, **ugyanaz a hajóteste és ugyanazok a pajzsai** vannak, **mint amikor** utoljára repültél vele, pontosan úgy, mintha repülést kezdtél volna vele. A gyűrű nem javít, így a hajócsere sosem gyógyít: a hajó, amelyet elhagysz, megtartja a sérülését, és azzal tér vissza. Egy megsemmisült hajóval nem repülhetsz, amíg újra nem éleszted; ez ingyen van, és az újraéledéshez hasonlóan legfeljebb 10 000 hajótesttel és pajzs nélkül hozza vissza.

Ami a tiéd, a tiéd marad: a lőszered, a rakétáid és az időzítőjük, a képességeid töltődései, a boosterid, az XP-d és a Slave Drone-jaid. Ami a hajóhoz tartozott, véget ér: egy futó Shield Surge vagy Afterburner, a javítások, a célzásod, a támadásod és az irány, amelyen repültél. A felszerelések azon a hajón maradnak, amelyre fel vannak szerelve.

## Felszerelések {#loadouts}

A Hangár oldal hajótáblája alatti **Felszerelések** sáv elmenti a hajót, amelyet nézel, mindennel, ami rajta van, és egy lépésben visszateszi az elmentettet. Az ablakban ennek az oldalnak a szabályait követi: biztonságos zóna és néhány másodperc harcon kívül, és egy lap megmutatja, mi fog változni, mielőtt bármi változna. A felszerelés tárgyai zároltak ([Felszerelések](/wiki/03-Mechanics/Loadouts.md)). Egy [Aréna](/wiki/03-Mechanics/Arena.md)-meccsen a felszerelésedet a meccs megnyitásakor lemásolják.

## A wipe és a hajóid {#the-wipe-and-your-ships}

A wipe **minden hajódat** megtartja, teljes hajótesttel és üres pajzzsal. Hogy melyik hajó tartja meg a rászerelt felszerelést, azt a [tranzittároló](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-) dönti el.

Az az egy hajó, amelyet a tárolóban zárolsz, megtartja a felszerelését, és a wipe után az aktív hajód lesz; ha egy sincs zárolva, az aktív hajód tartja meg a felszerelését. A zárolt hajót a Hangár lakattal jelöli, és amíg zárolva van, nem lehet felszerelni, leszerelni, átalakítani vagy repülni vele; a wipe előtt a tranzittárolóban feloldhatod. A szezon 26. napjától minden hajókártya megmondja, hogy a hajó megtartja-e a felszerelését a wipe-nál, vagy lecsupaszítják.

## Más eszközökből érkező kérések {#requests-from-other-tools}

A hangár a szerveren is csak biztonságos zónából változik: egy tárgy felszerelése, leszerelése, törlése, egy hajó újraélesztése vagy az aktív hajó beállítása repülés közben azt a választ kapja: „A hajódat csak biztonságos zónában módosíthatod.” A konfigurációváltás a kivétel, és bárhol működik (5 másodpercenként egyszer).
