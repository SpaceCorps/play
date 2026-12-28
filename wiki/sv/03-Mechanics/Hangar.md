<!-- wiki-i18n source: b26f72571d8cb3c2 -->
<!-- wiki-i18n title: Hangar -->
# Hangaren under flygning {#the-hangar-in-flight}

Du behöver inte återvända till basen för att ändra ditt skepp. Inifrån en säker zon kan du öppna fönstret **Hangar** (knappen med en lagerbyggnad i verktygsfältet uppe till vänster) och ändra vad som är monterat, byta till den andra konfigurationen eller flyga ett annat skepp du äger, utan att lämna spelet. Fönstret är stationens Hangar-sida, med samma platser, värden och inventarie, i ett fönster över spelet. Se [Inventarie och utrustning](/wiki/03-Mechanics/Inventory.md) för hur föremål monteras.

![The Hangar window in flight, opened at the station on its Drones view: the drones, the list of drone formations and the inventory](../../img/wiki-img/shots/hangar-window.jpg)

## När den är öppen {#when-it-is-open}

En ändring tillåts bara så länge allt det här stämmer:

- **En säker zon skyddar dig.** Varje hembas station och varje portal har en skyddsring (se [Strid](/wiki/03-Mechanics/Combat.md)); Mission Control-stationen i en gränssektor har ingen. Innanför den är du skyddad när 5 sekunder har gått sedan du träffades och 15 sedan du sköt.
- **Du har varit utanför strid** några sekunder till: **10** som standard. Det spelar roll när du anländer skyddad direkt, genom en portal, med en strid bakom dig.
- Du är inte kamouflerad, inte inom din egen EMP:s fönster och inte nära det [svarta hålet](/wiki/03-Mechanics/Black-Hole.md), och ingen av dina raketer är fortfarande på väg.

Pågående reparationer hindrar dig inte. Överallt annars öppnas Hangarfönstret ändå, men det är skrivskyddat. Ett bärnstensfärgat fält förklarar varför, och räknar ned sekunderna när det är en väntan (”Du var i strid alldeles nyss. Vänta 6 s för att ändra ditt skepp.”). Servern kräver det också, så ingenting kan ändra ett skepp ute i fältet.

## Vad du kan ändra {#what-you-can-change}

- **Utrusta och ta av vad som helst**, i alla slags platser: lasrar, generatorer (sköldar, motorer, adaptiva kärnor), raketkastare, extrautrustning, förmågeplatser, drönarplatser och pansarplatser, samt förstärkarna, cellerna och styrraketerna som sitter i dem. Dra föremål till platserna, eller klicka på dem, precis som på stationen. Ditt skepp följer med direkt: värden, lasrar, förmågor och snabbfältet.
- **Ta av allt.** Knappen **Ta av allt** längst ner i Hangarens vänstra kolumn (på stationen sitter den med flit långt från **Spela**, så att ett klick på Spela aldrig tömmer ditt skepp) tömmer i ett svep konfigurationen som visas i vyn **Rymdskepp**: lasrar, sköldar, motorer, adaptiva kärnor, raketkastare, extrautrustning och förmågeplatser **och lasrarna och sköldarna i dina drönares platser**, med förstärkarna, cellerna och styrraketerna som sitter i dem. Allt går tillbaka till ditt förråd, allt eller inget. Dina **drönare förblir dina** (en drönare monteras aldrig på ett skepp, så det finns inget att ta av den) och den **drönarformation** du bär sitter kvar. Den andra konfigurationen rörs inte. I flygning gäller reglerna för alla ändringar: från en säker zon, utanför strid. Vyn **Drönare** har en egen knapp som bara tömmer drönarnas platser.
- **Båda konfigurationerna.** Du kan förbereda Konfig 2 medan du flyger med Konfig 1 och sedan byta med tangenten Byt konfig. En knapp **Flyg konfig** i hangaren gör samma byte.
- **Vilket skepp som helst.** Gör ett annat skepp aktivt så flyger du det därifrån du är. Ditt skepps modell byts inför ögonen på alla i närheten.
- **En ny sköld, motor eller adaptiv kärna börjar tom**, som på stationen: konfigurationens sköldladdning är tom tills den har laddats upp.
- **Drönarformationer.** Vyn Drönare listar under dina drönare de formationer du äger. De sätts inte på: under flygning drar du en från Formationslistan i snabbfältet till en plats, och platsens klick eller tangent bär den, med samma väntan på 2 sekunder som överallt, också inne i en säker zon ([Drönarformationer](/wiki/03-Mechanics/Formations.md)).
- **Raketkastare.** Kortet **Raketkastare** i vyn **Rymdskepp** har en plats på alla skepp, två på Protosaur och Ironclads. En raketkastare II till V fungerar bara på en plats: dra den dit eller klicka på den. En tom plats skjuter som den inbyggda RL1, och varje konfiguration har egna platser ([Raketer](/wiki/06-Items/Rockets.md#firing)).
- **Extrautrustning.** De fyra vanliga skeppen, Protos, Kitefin, Ostirion och Nomad (de du börjar med eller köper), har 2 extraplatser per konfiguration; de fyra skepp du tillverkar i Monteringen, Paragon, Ironclad, Wraith och Storm, har 3. Extra Slots CPU i din Skylab lägger till 3, 5 eller 7: 5, 7 eller 9 på de vanliga och 6, 8 eller 10 på de tillverkade ([Extrautrustning](/wiki/06-Items/Extras.md#extra-slots-cpus)). När 0.4.10 kom togs en tredje extrautrustning på ett vanligt skepp av och hamnade i ditt inventarie: inget raderades, och du fick ett chattmeddelande.
- **Skrovpansar.** Alla skepp har [pansarplatser](/wiki/06-Items/Hull-Plating.md#hull-plate-slots) för skrovpansar: Butikens fyra skepp har 3, öppna från start, och skeppen du tillverkar har fler, var och en låst tills du forskar fram den i Skylab. Ett pansar du monterar eller tar av behåller din andel skrov, och det sitter kvar när du byter konfiguration.
- **Utseende.** Avsnittet **Utseende** i vyn Rymdskepp, efter skrovpansaret, och rutan **Drönarnas lackering** i vyn Drönare öppnar **Garderoben**, där du provar skins, auror och avgasspår på ditt roterande skepp innan du bär dem. Där utrustning går att byta går utseendet också att byta ([Kosmetik](/wiki/06-Items/Cosmetics.md)).
- **P.E.T.s.** Vyn **P.E.T.** innehåller Vaggan, där en Cluster Chunk och en Orvium Reinforced Plate blir en P.E.T., P.E.T. Station (dess platser, var den är monterad och om den är PÅ) och korsningen. Under flygning fungerar Vaggan (montera, hämta, korsa och släppa), men att docka och docka av går bara med skeppet landat vid en station ([P.E.T.s](/wiki/03-Mechanics/Pets.md)).

Att sälja ingår inte i fönstret: klubban som öppnar [Auktionen](/wiki/03-Mechanics/Auction.md) hör till stationens Hangar, och Auktionen är själv en sida på stationen.

Sidan **Builds** i Biblioteket kan importera det som är monterat på ett av dina skepp, i vilken som helst av de två konfigurationerna, som en build du kan redigera, räkna på, spara på ditt konto och dela ([Builds](/wiki/01-General/Recipe-Book.md#import)).

## Byta skepp {#changing-ship}

Skeppet du byter till har **det skrov och de sköldar det hade** när du senast flög det, precis som om du hade börjat en flygning med det. Ringen reparerar inte, så att byta skepp läker dig aldrig: skeppet du lämnar behåller sin skada och kommer tillbaka med den. Ett vrakat skepp går inte att flyga förrän du har reparerat det, vilket är gratis och ger det högst 10 000 skrov och ingen sköld, som en återkomst.

Det som är ditt förblir ditt: din ammunition, dina raketer och deras omladdning, dina förmågors återhämtning, dina boosters, din XP och dina Slave Drones. Det som hörde till skeppet upphör: en pågående Shield Surge eller Afterburner, reparationer, din målfixering, ditt anfall och kursen du flög. Utrustning sitter kvar på det skepp den är monterad på.

## Utrustningar {#loadouts}

Fältet **Utrustningar** under skeppsbrädet på Hangar-sidan sparar skeppet du tittar på, med allt som är monterat på det, och sätter tillbaka en sparad i ett steg. I fönstret följer det den här sidans regler: en säker zon och några sekunder utanför strid, och ett blad visar vad som kommer att ändras innan något ändras. Sakerna i en utrustning är låsta ([Utrustningar](/wiki/03-Mechanics/Loadouts.md)). I en [Arena](/wiki/03-Mechanics/Arena.md)-match kopieras din uppsättning när matchen öppnas.

## Wipen och dina skepp {#the-wipe-and-your-ships}

Wipen behåller **varje skepp du äger**, med helt skrov och tomma sköldar. Vilket skepp som behåller det som sitter på det avgör [transportförrådet](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-).

Det ena skepp du låser i förrådet behåller sin utrustning och blir efter wipen ditt aktiva skepp; om inget är låst behåller ditt aktiva skepp sin utrustning. Ett låst skepp märks med ett lås i Hangaren och kan inte utrustas, utrustas av, byggas om eller flygas så länge det är låst; du kan låsa upp det i förrådet före wipen. Från säsongens dag 26 säger varje skeppskort om skeppet behåller sin utrustning vid wipen eller töms.

## Förfrågningar från andra verktyg {#requests-from-other-tools}

Hangaren ändras bara från en säker zon även på servern: att montera, ta av, radera ett föremål, reparera ett skepp eller göra ett skepp aktivt medan du flyger besvaras med ”Du kan bara ändra ditt skepp i en säker zon.” Konfigurationsbytet är undantaget och fungerar var som helst (en gång var 5:e sekund).
