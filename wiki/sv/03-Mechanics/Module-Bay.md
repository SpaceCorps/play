<!-- wiki-i18n source: 2fd2ae37d0a1a10c -->
<!-- wiki-i18n title: Modulutrymmet -->
# Modulutrymmet {#module-bay}

Varje skeppstyp har ett **modulrutnät**. Skeppsnivån öppnar dess celler, och i dem monterar du **moduler**. En modul är ett föremål som ger ditt skepp en bonus så länge den står i rutnätet. Öppna [Hangaren](/wiki/03-Mechanics/Hangar.md) på stationen och välj vyn **Moduler**. Vyn visas när din server har modulutrymmet, och Hangar-fönstret under flygning har den inte: moduler byts när du är dockad.

<!-- wiki-search: modul; moduler; modulutrymme; modulrutnät; rutnät; cell; celler; skeppsnivå; skepps-xp; sigill; gruppsigill; klansigill; spelstil; plating bar; flux cell; heartshard -->

## Ett rutnät för varje skeppstyp {#one-grid-for-each-hull}

Det finns ett rutnät för var och en av de nio skeppstyperna. Alla skepp av en typ delar det, oavsett design: en Wraith RAPTOR använder Wraiths rutnät, Protosaur använder Protos och varje Miyuki-nivå använder Miyukis. Ett skepps båda konfigurationer använder samma rutnät.

Ett rutnät börjar med några öppna celler i mitten. Resten är stängda, utom stenarna, där det aldrig får plats något. Några celler bär ett [sigill](#seals).

| Skeppstyp | Startceller | Högsta skeppsnivå | Alla kostar tillsammans | Stenar | Gruppsigill | Klansigill |
| :--- | ---: | ---: | :--- | ---: | ---: | ---: |
| Protos | 4 | 11 | 81 000 Thulium | 1 | 1 | 0 |
| Kitefin | 4 | 22 | 198 000 Thulium, 6 Heartshards | 1 | 1 | 1 |
| Ostirion | 5 | 26 | 246 000 Thulium, 9 Heartshards | 2 | 1 | 1 |
| Nomad | 5 | 35 | 351 000 Thulium, 16 Heartshards | 3 | 2 | 2 |
| Paragon | 6 | 42 | 474 000 Thulium, 25 Heartshards | 4 | 2 | 2 |
| Storm | 6 | 38 | 408 000 Thulium, 18 Heartshards | 2 | 1 | 2 |
| Miyuki | 8 | 38 | 405 000 Thulium, 20 Heartshards | 4 | 2 | 2 |
| Ironclad | 8 | 50 | 579 000 Thulium, 28 Heartshards | 4 | 2 | 2 |
| Wraith | 8 | 42 | 498 000 Thulium, 28 Heartshards | 6 | 2 | 2 |

## Skeppsnivå och skepps-XP {#ship-level}

Varje skeppstyp har sin egen **skeppsnivå**. Den växer av **skepps-XP**: när du får XP medan du flyger ett skepp av en typ får den typen lika mycket skepps-XP. Nedskjutna aliens, klarade dungeons, belöningar från [soloportar](/wiki/03-Mechanics/Solo-Gates.md) och det första ljuset i en Lykta i [Deep Void](/wiki/03-Mechanics/Deep-Void.md) räknas alla. Uppdragsbelöningar, expeditionen och en grupps pott ger ingen skepps-XP.

## Öppna celler {#opening-cells}

Varje skeppsnivå låter dig öppna **en** stängd cell. Du väljer vilken, men den måste gränsa med en sida till en öppen cell. Tryck på **Öppna celler**, välj en tänd cell och bekräfta. En öppnad cell förblir öppen: den kan inte stängas eller återbetalas.

En cell kostar mer ju längre den ligger från startcellerna:

| Steg från startcellerna | Pris |
| ---: | :--- |
| 1 | 6 000 Thulium |
| 2 | 9 000 Thulium |
| 3 | 12 000 Thulium och 1 Heartshard |
| 4 | 15 000 Thulium och 1 Heartshard |
| 5 | 18 000 Thulium och 1 Heartshard |
| 6 | 21 000 Thulium och 1 Heartshard |

Heartshards kommer bland annat från [dungeons](/wiki/03-Mechanics/Dungeons.md) och [soloportar](/wiki/03-Mechanics/Solo-Gates.md). Kan du inte betala dras ingenting.

## Skaffa moduler {#getting-modules}

En modul tillverkas som annan utrustning:

1. Forska fram den i [Forskningscentrum](/wiki/03-Mechanics/Research.md).
2. Tillverka den i Montering. Den kräver Credits, Thulium och tid, inga material.
3. Om du vill kan du stärka den i [Smedjan](/wiki/06-Items/Forge.md). En smidd modul är värd upp till 15 % mer.

Knapparna **Forska**, **Tillverka** och **Smid** på en modul i modulutrymmet tar dig dit. En modul slits aldrig ut. Den staplas inte, kan inte säljas på Auktionen och faller inte ur containrar.

## Montera moduler {#fitting-modules}

Dina lediga moduler listas bredvid rutnätet.

- **Med mus:** dra en modul till rutnätet, eller klicka på den och sedan på en cell. **R** (som standard) eller ett högerklick vrider den, **M** (som standard) speglar den och **Esc** lägger ner den. Du kan ändra båda tangenterna under **Inställningar › Styrning**.
- **Med fingret:** tryck på en modul, tryck på en cell för att se var den skulle stå och tryck igen för att placera den.

En modul får bara plats på öppna celler som ingen annan modul täcker. Spelet visar i rött var den inte kan stå. Klicka på en monterad modul för att välja **Flytta** eller **Ta ur**.

En modul står i ett rutnät åt gången. Vill du använda den på en annan skeppstyp, ta först ur den. Du kan montera så många exemplar av en modul som du äger och får plats med, men när exemplaren av en modul tillsammans ger mer än +20 % räknas varje extra exemplar för mindre (se [Många exemplar av en modul](#many-copies)). En modul i transportförrådet kan inte monteras. I Hangarens förråd bär en modul som står i ett rutnät ett rutnätsmärke. Så länge den står där kan den inte kastas bort, förbrukas vid en sammanslagning i Smedjan eller läggas i transportförrådet.

## De fjorton modulerna {#the-fourteen-modules}

Det finns fyra slags moduler: **Skrov**, **Vapen**, **Drivkraft** och **Relä**. Varje modul har en form. Dess bonus är bonusen per cell, gånger antalet celler, gånger formens faktor. Besvärliga former är svårare att få in och har en högre faktor.

| Modul | Slag | Form (celler) | Formfaktor | Bonus per cell |
| :--- | :--- | :--- | ---: | :--- |
| Plating Bar | Skrov | I (4) | 1,25 | +2 % maximalt skrov |
| Shield Block | Skrov | O (4) | 1,25 | +2 % sköldkapacitet |
| Absorber T | Skrov | T (4) | 1,4 | +1 % av sköldarnas egen absorption |
| Shield Pip | Skrov | Enkel (1) | 1,0 | +2 % sköldkapacitet |
| Focus Lens | Vapen | L (4) | 1,35 | +1,5 % laserskada |
| Crit Coil | Vapen | S (4) | 1,5 | +1 % chans till kritisk träff |
| Penetrator | Vapen | Linje (3) | 1,15 | +1,5 % sköldpenetration |
| Drive Line | Drivkraft | Linje (3) | 1,15 | +2 % hastighet |
| Loop Engine | Drivkraft | T (4) | 1,4 | −2 % nedkylning för förmågor |
| Evasion Fin | Drivkraft | Hörn (3) | 1,2 | +0,8 % undvikande |
| Flux Cell | Relä | O (4) | 1,25 | +8 max Flux |
| Mender | Relä | S (4) | 1,5 | +4 % utförd läkning |
| Regen Coil | Relä | Domino (2) | 1,1 | +0,3 Flux per sekund |
| Aura Bar | Relä | I (4) | 1,25 | skeppen i din grupp inom 800 enheter återfår 0,25 % sköld per sekund |

En Plating Bar ger till exempel 2 % x 4 x 1,25 = 10 % maximalt skrov. Listan **Effekter** bredvid rutnätet summerar allt som är monterat.

**Aura Bar** är en gruppmodul. Varje skepp i din grupp inom 800 enheter från ditt skepp, ditt eget också, återfår varje sekund den delen av sin egen maximala sköld, även i strid. Aura Bars på ett och samma skepp läggs ihop, men olika piloters auror gör det inte: ett skepp får bara den starkaste auran inom räckvidd, så tio piloter med Aura Bars ger en grupp en aura, inte tio. Varje extra Aura Bar ger fortfarande något, men mindre och mindre: de första 2,5 % per sekund räknas fullt ut, av det som ligger mellan 2,5 % och 5 % per sekund räknas 50 %, och av det som ligger över 5 % per sekund räknas 25 %. Bonusen för en full rad räknas in före detta, så en full rad är fortfarande värd att ha. Detsamma gäller i matcher i Arena och Ranked, där ett skepp som är ensamt i sitt lag får sin egen aura.

## Många exemplar av en modul {#many-copies}

Exemplaren av en modul räknas fullt upp till **+20 %** (20 poäng för chans till kritisk träff och undvikande). Det är summan av alla exemplar, efter celler, formfaktor, fulla rader och Smedjan. Över +20 % ger varje extra exemplar allt mindre, och summan blir högst **+30 %**. En sänkning räknas på samma sätt efter sin storlek: Loop Engines sänkning av nedkylningen går aldrig över −30 %.

Till exempel blir fyra Plating Bar tillsammans +40 % maximalt skrov, och ditt skepp får +28,6 %. Hur många du än monterar går summan aldrig över +30 %.

- Listan **Effekter** bredvid rutnätet visar det värde som ditt skepp verkligen får. En rad slutar med ”(begränsat)” när exemplaren av en modul bakom den ligger över +20 %.
- Olika moduler räknas fortfarande ihop. Sköldkapacitet är den enda bonus som två moduler ger (Shield Block och Shield Pip), så tillsammans kan de nå nästan +60 %.
- Flux Cell och Regen Coil ger en mängd Flux och räknas därför mot skeppets egen bas: 100 Flux plus en bonus för skeppstypen (en Wraith har 125) för Flux Cell, 2 Flux per sekund för Regen Coil. Upp till +20 % av basen räknas fullt, och summan blir högst +30 % av den; det som pilotens attribut ger kommer ovanpå. En enda Flux Cell på en Wraith (+40 Flux) räknas redan som +33,7 Flux.
- Aura Bar ger en egen takt, och den här regeln rör den inte.

## Fulla rader {#full-rows}

En rad är **full** när varje cell i den, stenar undantagna, täcks av en modul. Ett stängt sigill i raden hindrar den från att bli full.

- En full rad ger varje modul i den **+10 %**.
- Om alla moduler i den fulla raden är av samma slag ger den **+20 %** i stället.
- En full rad med en sten i ger bara **hälften** av det: **+5 %**, eller **+10 %** när alla dess moduler är av samma slag. En sten eller flera, det är samma hälft.
- En modul som ligger i flera fulla rader får den bästa av dem, en gång.

Plating Bar ovan ger i en full rad med skrovmoduler utan sten 12 % maximalt skrov. I en full rad med en sten ger den 11 %.

## Spelstil {#play-style}

Rutnätet namnger ditt skepps spelstil efter vilka slags moduler det bär. Det slag som täcker flest celler räknas. Ett andra slag räknas också om det täcker minst hälften så många. Det är bara ett namn och ändrar inga siffror.

| Slag | Spelstil |
| :--- | :--- |
| Skrov | Bålverk |
| Vapen | Angripare |
| Drivkraft | Stigfinnare |
| Relä | Sjukvårdare |
| Skrov och Vapen | Förtrupp |
| Skrov och Drivkraft | Murbräcka |
| Skrov och Relä | Väktare |
| Vapen och Drivkraft | Plundrare |
| Vapen och Relä | Batteri |
| Drivkraft och Relä | Livlina |

## Sigill {#seals}

En förseglad cell kan inte öppnas med en skeppsnivå. Ett sigill öppnas bara för den skeppstyp du flög när du förtjänade det, så varje typ behöver sin egen runda.

- **Gruppsigill** öppnas när du klarar steg 3 i en [dungeon](/03-Mechanics/Dungeons.md) inom tidsgränsen (165 minuter) och [får betalt för den](/03-Mechanics/Dungeons.md#who-is-paid). En avklarning som inte ger dig något betalt, till exempel ett andra steg 3 samma UTC-dag, öppnar inget. Sigillen öppnas på den skeppstyp du flög längst under dungeonomgången, och alla gruppsigill för den skeppstypen öppnas samtidigt.
- **Klansigill** öppnas när en [klanväktare](/wiki/03-Mechanics/Clans.md#clan-wardens) förstörs och du har gjort minst 0,1 % av skadan. Skeppstypens alla klansigill öppnas samtidigt.

En öppnad sigillcell används som vilken öppen cell som helst. Den förblir öppen om du lämnar klanen.

## Wipen {#the-wipe}

[Wipen](/wiki/03-Mechanics/Wipe-Timeline.md) behåller din skepps-XP, cellerna du öppnat, dina sigill och varje modul, i rutnätet eller i förrådet.
