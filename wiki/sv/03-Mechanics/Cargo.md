<!-- wiki-i18n source: a480afbd1ad53c7f -->
<!-- wiki-i18n title: Last -->
# Lastlådor {#cargo-boxes}

Förintade utomjordingar lämnar sitt byte i rymden som glödande lastlådor. Flyg dit och plocka upp dem innan någon annan gör det.

![Picking up a cargo box: the channel bar fills while the ship stays near](../../img/wiki-img/shots/cargo-pickup.jpg)

## Vad som tappas {#what-drops}

- **Utomjordingar** tappar sitt byte som en låda där de sprängdes: resurserna och delarna som listas under varje utomjordings *Byte* (se artiklarna om [utomjordingar](/wiki/04-Aliens/Phantasm.md)). Krediter, Thulium, XP och heder betalas ändå ut i samma stund som du skjuter ner den. En utomjording vars byte slumpas till ingenting (en Seeker fyra gånger av fem) lämnar ingen låda. Piloterna i en grupp som har förtjänat en andel får i stället var sin egen låda ([personliga lådor](#personal-crates)).
- **Koncernpiloter** lämnar ingen låda när de förstörs, vem eller vad som än förstör dem. Se [Koncernpiloter](/wiki/03-Mechanics/Company-Pilots.md).
- **Spelarskepp** lämnar inget vrak och ingen låda när de förstörs, vem eller vad som än förstör dem, och ingenting tas från pilotens inventarie.
- **Det svarta hålet** lägger ut lådor med **Dark Matter** vid randen av sin zon för en N.I.K.E.-raket som avfyras in i det (se [Det svarta hålet](/wiki/03-Mechanics/Black-Hole.md)). De är den enda sortens låda som ligger innanför hålets ring.
- **[Svärmarnas](/wiki/05-Swarms/Swarms.md) ledare (utom Tesseract) och Dormant Pulses** tappar en egen låda, med ammunition, raketer och resurser. Den är reserverad för piloten som gjorde mest skada på skeppet (och dennes klan), inte för den som träffade det först. Har pilotens [grupp](/wiki/03-Mechanics/Groups.md) två eller fler piloter som förtjänat en andel delas den i stället upp i [personliga lådor](#personal-crates).
- **En [Clan Warden](/wiki/03-Mechanics/Clans.md#warden-pay-and-loot)** tappar ingen sådan låda: varje sida som gjort 5 % av skadan eller mer (en grupp eller en ensam pilot) får sin del av bytet i [privata lådor](#private-boxes), en till var och en av sina piloter som [förtjänat en andel](#personal-crates).
- **[Tesseract](/wiki/05-Swarms/Tesseract-Swarm.md)** lämnar heller ingen låda vid vraket: varje sida som dess nedskjutning betalar får sin del av Hull Plates, Reinforced Plates, Power Cores, Ancient Control Units och Dark Matter i [privata lådor](#private-boxes), en till var och en av sina piloter som förtjänat en andel.
- **[Asteroider](/wiki/03-Mechanics/Asteroid-Mining.md)** lämnar **bitar** i stället för en låda: små klimpar och kristaller med krediter och Thulium, och en sten med malm. Krediterna och Thulium betalas ut när en bit plockas upp, inte när asteroiden spricker. En bit plockas upp som en låda, och den är reserverad för piloten som den lades ut åt: i 30 sekunder kan bara den piloten ta den, inte dennes klankamrater, och sedan är den fri, som en låda.

En utomjording som en koncernpilot gör slut på tappar sitt byte åt den pilot som nedskjutningen räknas för (den som har paxet på den, annars en pilot i samma koncern som slåss mot den); en som en koncernpilot bekämpade ensam tappar ingenting, eftersom koncernpiloter aldrig plockar upp något.

Lådans lampor får färgen hos det sällsyntaste föremålet i den: blågrönt för vanligt byte, därefter grönt, blått, lila, rosa, guld och orangerött från ovanlig till evig.

## Plocka upp {#collecting}

- **Vänsterklicka** på en låda: ditt skepp flyger dit och tar den så fort den är inom räckhåll (200 enheter). Ett klick på en låda räknas aldrig som en förflyttningsorder; varje annan förflyttningsorder (ett klick i rymden, minikartan) avbryter upplockningen. När ett skepp eller en utomjording också ligger precis under pekaren går klicket till det som är närmast pekaren, så en strid som passerar över en låda behåller sina mål.
- **Upplockningen tar en halv sekund.** När ditt skepp är inom räckhåll och får ta lådan startar upplockningen: ett fält över ditt snabbfält (”Plockar upp…”) fylls och en stråle skannar lådan. Ditt skepp fortsätter att flyga, och lådan är din när fältet är fullt. Flyg utom räckhåll, eller förlora lådan till en annan pilot, så avbryts upplockningen. Att bli attackerad avbryter den inte, någonstans.
- Du gör en sak i taget: du kan inte plocka upp medan du [hoppar](/wiki/01-General/Spacemap%20Travel.md), och att starta ett hopp ger upp upplockningen. Att be om en låda du redan plockar upp igen ändrar ingenting.
- Håll pekaren över en låda för att se vad som finns i den, vem den är reserverad för och, under sista minuten, hur lång tid den har kvar.
- När en låda plockas upp spelas ett kort upplockningsljud där den låg; du hör även andra piloters upplockningar i närheten, men svagare.
- Det du plockar upp går direkt till ditt inventarie i hangaren, till din lösa hög av det föremålet (aldrig till utrustning eller något i transportförrådet). Ett litet meddelande berättar vad du fick; lådor som plockas upp efter varandra summeras i samma meddelande.
- Det du plockar upp är **säljbart**: du kan sälja det i [Auktionen](/wiki/03-Mechanics/Auction.md#marketable-items).
- När en bit av en [asteroid](/wiki/03-Mechanics/Asteroid-Mining.md) är din går ditt skepp på egen hand vidare till nästa bit inom räckhåll som du får ta; varje flyttkommando från dig stoppar det.
- **En Retriever plockar upp åt dig.** En dockad P.E.T. av typen [Retriever](/wiki/03-Mechanics/Pets.md#the-retriever) tar lådor utan klick, inom en egen räckvidd (från 255 enheter för den svagaste till 880 för en Legendary på nivå 20, mot de 200 för din egen upplockning), den närmaste först och **en i taget, en halv sekund var**: aldrig snabbare än en hand. Den tar bara det du själv får ta: en låda som är reserverad åt en annan pilot väntar tills tiden är slut, och en annan pilots [privata låda](#private-boxes) rör den aldrig. Den arbetar medan du flyger utanför en säker zon, aktiv eller inte, men inte medan du är kamouflerad eller hoppar, så den avslutar aldrig ett kamouflage. Den är ingen kanal: ingen stapel fylls, den blockerar aldrig dina egna upplockningar eller hopp, och en låda som du plockar upp för hand lämnar den åt dig. Når din hand och din Retriever samma låda samtidigt får bara en den. En Retrievers upplockning spelar ett eget litet pip i stället för upplockningsljudet.

## Vem som får den {#who-gets-it}

- Piloten som får betalt för nedskjutningen, och medlemmarna i den pilotens **klan**, har lådan för sig själva i **30 sekunder**. För en utomjording är det piloten som har paxet på den, den som träffade den först (se [Strid](/wiki/03-Mechanics/Combat.md)), oavsett vem som gjorde slut på den. Andra piloter ser den nedtonad och kan inte ta den än; ett skepp som skickats till den väntar i närheten tills tiden är ute. Bitarna från en [asteroid](/wiki/03-Mechanics/Asteroid-Mining.md#the-rules) är undantaget: under de 30 sekunderna kan bara piloten de lades ut åt ta dem, inte dennes klankamrater. De i en grupp som gjorde skada får i stället var sin egen låda ([personliga lådor](#personal-crates)).
- Därefter får **vem som helst** på kartan ta den.
- Bara ett skepp på lådans karta kan ta den: om du förstörs, hoppar eller loggar ut på vägen (eller under den halva sekund upplockningen tar), blir lådan kvar åt de andra.
- Om två piloter plockar upp samma låda samtidigt får den vars upplockning blir klar först den, exakt en gång; den andra får veta att den är borta.
- En låda som ingen tar driver bort efter **3 minuter** (den blinkar de sista 10 sekunderna). En karta rymmer högst 64 lådor; när en ny skulle gå över det försvinner den äldsta. Asteroidbitar har en egen pool inom de 64: de trycker inte bort någon annan låda, och ingen annan låda trycker bort en bit ([reglerna](/wiki/03-Mechanics/Asteroid-Mining.md#the-rules)). Lådor med Dark Matter varar i 4 minuter, och är bara dina den första minuten. Lådorna från en [jättegrävmaskin](/wiki/03-Mechanics/Giant-Excavator.md) är fria för vem som helst från det ögonblick de ligger, ligger kvar längre än en vanlig låda och har en egen pool, så de trycker aldrig ut en annan låda.

## Personliga lådor {#personal-crates}

När två eller fler piloter i en [grupp](/wiki/03-Mechanics/Groups.md) har förtjänat en andel av en utomjording eller en svärmledare och gruppen har rätt till bytet, slumpas bytet en gång som alltid och **delas sedan lika i en låda till var och en**: med tre piloter får var och en ungefär en tredjedel av varje mängd, oavsett vem som gjorde mest skada.

- **Vem som förtjänar en andel.** En pilot som gjort minst **3 %** av all skada på målet. I en grupp där någon gjort det, även en kamrat som **tagit emot minst 3 %** av skadan det gjorde på piloter (tanken), eller som **återställt minst 3 %** av det skrov och den sköld som gavs tillbaka till piloterna som stred mot det (stödet: en Heal Pod, en kanaliserad läkning, en grupphelning, en återupplivning). Tanken och stödet måste dessutom själva ha gjort minst **0,5 %** av all skada på målet: att bara ta emot skada eller läka ger ingenting. En förstärkning som inte återställer något räknas inte. En pilot som förstörts i striden behåller andelen så länge hen är inloggad. En pilot som flög till en annan karta före nedskjutningen, utan att ha förstörts, förtjänar ingen andel. Om ingen på en sida som får betalt har förtjänat en andel, tar den pilot som får betalt ändå sidans del av bytet.
- **Varje låda är bara sin pilots i 30 sekunder**, inte hans klans och inte hans grupps: de andra ser den nedtonad, med hans namn. Efter 30 sekunder kan vem som helst på kartan ta den, som vilken låda som helst, och den försvinner efter 3 minuter.
- **Det som delas kopieras aldrig.** Det som inte går att dela jämnt (en plåt på tre piloter, en unik del) går till en av dem, lottad med lika chans: en plåt som slumpats en gång är en enda plåt totalt. En pilot vars del blir tom får ingen låda. De namngivna delarna i [Deep Void](/wiki/03-Mechanics/Deep-Void.md#group-loot) är undantaget.
- **En ensam pilot**, eller den enda i sin grupp som förtjänat en andel, får som alltid den enda lådan för sig och sin klan. Krediter, Thulium, XP och Honor betalas ut som förut.
- **De ligger i en ring** runt vraket, så att du känner igen din. Personliga lådor har en egen pool vid sidan av kartans 64 (högst 128), så en grupps nedskjutning trycker aldrig ut någon annan låda.

## Privata lådor {#private-boxes}

Bytet från en [Clan Warden](/wiki/03-Mechanics/Clans.md#warden-pay-and-loot) är inte en låda åt en enda pilot: **varje sida som gjort minst 5 % av skadan får sin del i privata lådor** ([detaljerna](/wiki/03-Mechanics/Clans.md#warden-pay-and-loot)): en sida är en grupp eller en ensam pilot, dess del av bytet följer dess skada, och en grupp delar sin del lika mellan de kamrater som förtjänat en andel. Bytet från [Tesseract](/wiki/05-Swarms/Tesseract-Swarm.md) fungerar likadant. Nedskjutningens byte slumpas fram en gång och delas mellan piloterna, så inget föremål ligger någonsin i två lådor (se [personliga lådor](#personal-crates)). De namngivna delarna i [Deep Void](/wiki/03-Mechanics/Deep-Void.md#group-loot) får varje pilot som förtjänat en andel i sin helhet, även de i privata lådor; bara den som ensam förtjänat en andel kan i stället finna dem i utomjordingens vanliga låda.

- **Bara du ser den och bara du kan ta den.** Din klan och din grupp ser den inte och kan inte ta den; för alla andra finns den helt enkelt inte. På din skärm har den en tunn ring under sig.
- **Den ligger kvar i 10 minuter** från nedskjutningen, och hela tiden är den din: det finns ingen väntan på 30 sekunder. Sedan driver den iväg som vilken låda som helst. Spelloggen berättar din del av bytet när väktaren eller Tesseract faller.
- **Den knuffar inte ut andra lådor.** Privata lådor har en egen pool vid sidan av kartans 64 (högst 32), så en väktares nedskjutning tar aldrig platsen från en annan låda, och en full karta kostar dig aldrig din låda.
- Att plocka upp den fungerar som med vilken låda som helst ([ovan](#collecting)): ditt skepp flyger till den, och upplockningen tar en halv sekund. Din Retriever tar också dina privata lådor, och ingen annans.

## Boosters

- **Loot Luck Booster** (och den permanenta buffen Luck Boost, och turen hos dina dockade [P.E.T.s](/wiki/03-Mechanics/Pets.md)) höjer chansen för varje bytespost när piloten gör nedskjutningen. Din färdighet [Instinkt](/wiki/03-Mechanics/Pilot-Skills.md#the-stats) lägger också till den chansen, utöver boosterns.
- **Resource Magnet Booster** lägger till **25 %** på resurserna i varje låda du plockar upp, för hand eller med en Retriever, vem som än gjorde nedskjutningen. Dark Matter är undantaget: Magneten lägger inget till den. Bara din egen färdighet Antimatter lägger till Dark Matter (upp till +75 % på nivå 100); utan den blir fem N.I.K.E.-raketer tio Dark Matter.
