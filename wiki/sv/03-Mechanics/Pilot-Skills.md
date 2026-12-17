<!-- wiki-i18n source: 7c81a1e9d078c186 -->
<!-- wiki-i18n title: Pilotfärdigheter -->
# Pilotfärdigheter {#pilot-skills}

<!-- wiki-search: skills; skill tree; pilot skill tree; pilot skills; skill xp; xp; level up; stats; attributes; heft; grit; reflex; instinct; laser tech; rocket tech; antimatter; marksmanship; sabotage; evasion; tactics; radiation tech; thruster theory; science; extraction; logistics; fabrication; commerce; soft cap; hold; training; day one; pilot button; pilot page; buffs; färdigheter; pilotfärdigheter; färdighetsträd; erfarenhet; nivåhöjning; värden; attribut; tyngd; seghet; reflexer; instinkt; laserteknik; raketteknik; antimateria; skytte; undanmanöver; taktik; strålningsteknik; thrusterteori; vetenskap; utvinning; logistik; tillverkning; handel; mjuk gräns; lastrum; shields tech; shield absorption; sköldteknik; förgrening; färdighetsförgreningar; summor -->

Din pilot har ett **färdighetsträd**: en uppsättning värden som stiger i nivå av det du gör. Strid, och din Laserteknik och din Seghet stiger; samla in från din Skylab, och din Utvinning stiger. Varje nivå ger en liten permanent buff på något du redan gör. Det finns inga poäng att fördela: det enda du väljer är en [färdighetsförgrening](#skill-forks) på vissa nivåer. Du höjer det du använder.

Trädet tillhör **dig**, inte ett skepp. Varje skepp du flyger har dina nivåer, ett skepp du köper i morgon också, och nivåerna behålls genom varje wipe ([vad som behålls](#what-is-kept)).

En ny pilot är inte på full styrka. På nivå 1 gör en laser och en raket mindre skada än föremålssidorna anger, och Laserteknik och Raketteknik lyfter dem förbi de angivna talen allteftersom de stiger. Varje tal på föremålssidorna är föremålets eget, före dina färdigheter.

## I korthet {#at-a-glance}

<!-- skills-glance:begin -->
<!-- Generated from server/Resources/PilotSkills.json by scripts/skills-wiki.sh: don't edit by hand. -->

- **Värden**: 21 värden: 4 attribut och 17 färdigheter i 5 grupper
- **Nivåer**: 1 till 100. Varje pilot startar varje värde på nivå 1, och det finns inget att spendera och inget att nollställa
- **Kostnad för en nivå**: 40 XP från nivå 1 till 2, 875 XP från nivå 50 till 51, 19 157 XP från nivå 99 till 100; 313 258 XP totalt
- **Vad en nivå ger**: En buff växer i rät linje från sitt värde på nivå 1 till sitt värde på nivå 100. Inget har tak
- **Din laser på nivå 1**: Den gör 100 % av sin skada och träffar 80 % av gångerna, alltså 80 % av den skada föremålssidorna anger
- **Din raket på nivå 1**: Den gör 100 % av sin skada och är en blindgångare 10 % av gångerna, alltså 90 % av den skada föremålssidorna anger
- **Undanmanöver**: Varje pilots skepp viker undan för 3 % av de träffar som går att väja för, innan någon färdighet eller formation lägger till
- **Skrovnivå**: Skeppets sällsynthet avgör den, som tabellen nedan visar. Lastrummets storlek och Tyngds XP följer den
- **Lastrum**: Det räknar de resursenheter du plockar upp under en flygning, upp till den storlek som dess skrovnivå ger det. Det är fullt från 90 % av det, och ett fullt lastrum gör att Tyngd betalar ×1,5. Inget nekas någonsin
- **Lastrummets storlek**: Varje val av Tyngds förgrening som ökar lastrummets storlek gör lastrummet större med förgreningens andel, avrundat nedåt. Bonusen för fullt lastrum börjar fortfarande vid samma antal enheter som utan valet, och när även det större lastrummet är fullt växer den bonusen med samma andel
- **Mjuk timgräns**: De flesta värden betalar full XP bara upp till en gräns per timme, räknad i värdets egen enhet över UTC-klockans timme. Över den betalar en händelse 25 % av sin XP
- **Träning**: En färdighets XP betalar också 10 % av sig själv till sitt attribut. Ett attribut på nivå 100 tränar sina färdigheter 25 % snabbare än på nivå 1
- **Wipepoäng**: Ett värde betalar wipepoäng en enda gång, första gången det når nivå 10 / 25 / 50 / 75 / 100: 2 / 5 / 10 / 20 / 40, alltså 77 för ett värde som når nivå 100. Hämta dem på sidan Säsong

| Skrovnivå | Skeppets sällsynthet | Lastrummets storlek |
| :--- | :--- | ---: |
| 1 | Skral / Vanlig | 60 |
| 2 | Ovanlig | 120 |
| 3 | Sällsynt | 250 |
| 4 | Episk | 500 |
| 5 | Mytisk / Legendarisk / Evig | 1 000 |

<!-- skills-glance:end -->

## Värdena {#the-stats}

Värdena är av två slag. **Attributen** (Tyngd, Seghet, Reflexer och Instinkt) är en pilots grunder. **Färdigheterna** finns i fem grupper, och varje färdighet styrs av ett attribut, som tabellerna nämner inom parentes: en färdighets XP matar också dess attribut, och ett högt attribut tränar sina färdigheter snabbare ([hur XP betalas](#how-xp-is-paid)). Namnen är de på sidan Pilotfärdigheter i spelet. De fyra attributen matar också din Flux: medelvärdet av deras nivåer avgör hur stor din Flux-reserv är och hur snabbt den fylls på.

Tabellerna anger varje buff på nivå 1 och på sista nivån; däremellan växer en buff i rät linje. En **faktor** multiplicerar ett tal: en över 1 gör det större, en under 1 mindre. De flesta buffar ändrar ett tal på ditt skepp, och verktygstipset för ett tal som en färdighet har flyttat har en rad som säger hur mycket av det som kommer från dina färdigheter.

<!-- skills-buffs:begin -->
<!-- Generated from server/Resources/PilotSkills.json by scripts/skills-wiki.sh: don't edit by hand. -->

### Attribut {#attributes}

| Värde | Vad det ändrar | Nivå 1 | Nivå 100 |
| :--- | :--- | ---: | ---: |
| **Tyngd** | Skrov | +0 % | +20 % |
| **Seghet** | Skada du tar | ×1 | ×0,92 |
|  | Rädsla från mörkret (Deep Void) | ×1 | ×0,8 |
| **Reflexer** | Uppladdningsfart för förmågor | ×1 | ×1,15 |
| **Instinkt** | Chans för varje bytesrad | +0 punkter | +7,5 punkter |
|  | Orvium och Velkonite från samlarna | ×1 | ×1,5 |

### Vapen {#weapons}

| Värde | Vad det ändrar | Nivå 1 | Nivå 100 |
| :--- | :--- | ---: | ---: |
| **Laserteknik** (Reflexer) | Laserskada | ×1 | ×1,3 |
|  | Chans att en lasersalva träffar | 80 % | 94 % |
|  | Rädsla från laserskurar (Deep Void) | ×1 | ×0,8 |
| **Raketteknik** (Reflexer) | Raketskada | ×1 | ×1,3 |
|  | Chans att en raket blir en blindgångare | 10 % | 1 % |
|  | Rädsla från raketer (Deep Void) | ×1 | ×0,8 |
| **Antimateria** (Instinkt) | Dark Matter från plock | ×1 | ×1,75 |

### Strid {#combat}

| Värde | Vad det ändrar | Nivå 1 | Nivå 100 |
| :--- | :--- | ---: | ---: |
| **Skytte** (Reflexer) | Hur långt en Mine kastas | ×1 | ×1,15 |
|  | Hastighet på en kastad Mine | ×1 | ×1,15 |
| **Sabotage** (Reflexer) | Skada från gifter och Minor | ×1 | ×1,3 |
|  | Giftens varaktighet | ×1 | ×1,2 |
| **Undanmanöver** (Reflexer) | Chans att väja för en träff, lagd till skeppets egen | 0 % | 15 % |
| **Taktik** (Reflexer) | Förmågornas varaktighet | ×1 | ×1,2 |
| **Sköldteknik** (Seghet) | Absorption hos dina sköldar | +0 punkter | +5 punkter |
|  | Din skölds uppladdningshastighet | +0 % | +50 % |
| **Läkning** (Tyngd) | Styrka hos dina egna reparationer och läkningar | ×1 | ×1,3 |
|  | Uppladdningstid för Miyukis läkande förmågor | ×1 | ×0,9 |
| **Smygande** (Reflexer) | Kamouflagets uppladdningstid | ×1 | ×0,5 |

### Skeppsstyrning {#ship-control}

| Värde | Vad det ändrar | Nivå 1 | Nivå 100 |
| :--- | :--- | ---: | ---: |
| **Strålningsteknik** (Seghet) | Strålningsdos | ×1 | ×0,4 |
| **Thrusterteori** (Tyngd) | Hastighet | +0 % | +5 % |
|  | Den del av en nedbromsning som ditt skepp skakar av sig | +0 % | +50 % |
|  | Rädsla från snabb flygning (Deep Void) | ×1 | ×0,8 |
| **Vetenskap** (Instinkt) | Vetenskap från varje enhet bränsle | ×1 | ×1,25 |
|  | Hastighet för en forskning | ×1 | ×1,25 |

### Skylab

| Värde | Vad det ändrar | Nivå 1 | Nivå 100 |
| :--- | :--- | ---: | ---: |
| **Utvinning** (Instinkt) | Vad Skylab tillverkar | ×1 | ×1,3 |
| **Logistik** (Tyngd) | Vad Resurslagrets bank rymmer | ×1 | ×1,4 |
|  | Bärgräns för varje raket | ×1 | ×2 |
| **Tillverkning** (Reflexer) | Tid för en tillverkning | ×1 | ×0,65 |
|  | Integritetskostnad för en omläggning | ×1 | ×0,7 |

### Handel {#trading}

| Värde | Vad det ändrar | Nivå 1 | Nivå 100 |
| :--- | :--- | ---: | ---: |
| **Handel** (Instinkt) | Priser i butiken samt krediter och Thulium för en tillverkning eller i Smedjan | ×1 | ×0,85 |
|  | Vad butiken betalar vid återköp | ×1 | ×1,1 |
|  | Deposition för en annons på Auktionen | ×1 | ×0,5 |


<!-- skills-buffs:end -->

## Var du märker det {#where-you-feel-it}

- **Lasrar.** Laserteknik ändrar skadan i varje salva och chansen att den träffar; en salva som går fel visar ett svävande ”Miss” och förbrukar ändå sin ammunition ([Strid](/wiki/03-Mechanics/Combat.md#laser-tech)). Räckvidden på dina lasrar är skeppets egen: Skytte stiger av dina träffar med annan ammunition än vanlig x1, men verkar bara på Mine (nedan).
- **Raketer.** Raketteknik ändrar skadan i varje raket och chansen att en blir en blindgångare ([Raketteknik](/wiki/06-Items/Rockets.md#rocket-tech)).
- **Att ta träffar.** Seghet tar en andel av varje träff du får, Undanmanöver ökar chansen att en direktträff inte gör något, och Sköldteknik ökar den andel av en träff som dina sköldar tar och får din sköld att laddas upp snabbare ([Strid](/wiki/03-Mechanics/Combat.md#grit-and-evasion)). Tyngd ökar ditt skrov.
- **Läkning.** Läkning gör läkningen från din egen utrustning starkare: reparationen från din Repair Drone, en Emergency Repair samt den Heal Pod, Channel Heal och Channel Shield du använder ([Förmågor](/wiki/03-Mechanics/Abilities.md#pilot-skills)). På Miyuki väntar de tre förmågorna också kortare mellan två användningar. Den tränas av skrovet som dina läkningar återställer; att läka ett skepp i en säker zon räknas inte. Support Rocket läker alltid samma fasta mängd, på alla nivåer, och ger ändå XP för Läkning.
- **Kamouflage.** Smygande förkortar väntan när ett kamouflage tar slut, både för en Cloaking CPU ([Extrautrustning](/wiki/06-Items/Extras.md#cloaking-cpu)) och för Chameleon ([Förmågor](/wiki/03-Mechanics/Abilities.md)). Den tränas av de sekunder du är kamouflerad; ingen räknas i en säker zon. All flygning räknas, utan att du behöver ge order, också medan något drar med ditt skepp; ett skepp som står kvar räknas bara medan du ger order.
- **Förmågor.** Reflexer förkortar nedkylningen av dina förmågor och Taktik får dem att vara längre ([Förmågor](/wiki/03-Mechanics/Abilities.md#pilot-skills)). Sabotage förstärker gifterna.
- **Mine.** Sabotage ökar skadan av en Mine, och Skytte kastar den snabbare och längre ([Extrautrustning](/wiki/06-Items/Extras.md#mine)).
- **Hastighet.** Thrusterteori lägger till din hastighet, utöver motorerna och en Afterburner ([Hastighet](/wiki/03-Mechanics/Speed.md)). Den dämpar också en nedbromsning: en Freeze Rocket eller en Recons Slow tar mindre av din hastighet.
- **Plock.** Instinkt ökar chansen för varje bytesrad, som en Loot Luck Booster gör, och de två läggs ihop; Antimateria ökar den Dark Matter du plockar upp ([Last](/wiki/03-Mechanics/Cargo.md), [Dark Matter](/wiki/03-Mechanics/Dark-Matter.md)).
- **Strålning.** Strålningsteknik sänker dosen från det svarta hålet, strålningszonerna efter N.U.K.E. och Gravitational N.U.K.E., grävmaskinernas cirklar, pulsarerna och Unwakened-auran ([Svart hål](/wiki/03-Mechanics/Black-Hole.md)).
- **Hemma.** Utvinning och Logistik ändrar vad [Skylab](/wiki/03-Mechanics/Skylab.md) tillverkar och rymmer (Logistik höjer också hur många av varje [raket](/wiki/06-Items/Rockets.md) du får bära), Instinkt ökar dess två samlare, Tillverkning förkortar tillverkningarna i Montering, Vetenskap fyller [Forskningscentrum](/wiki/03-Mechanics/Research.md) snabbare och gör forskningar du startar klara tidigare, och Handel sänker priserna i butiken och krediterna och Thulium för tillverkningarna i Montering, höjer vad butiken betalar vid återköp och sänker depositionen för en annons på [Auktionen](/wiki/03-Mechanics/Auction.md). I [Smedjan](/wiki/06-Items/Forge.md) sänker Handel krediterna och Thulium för ett steg och krediterna för en sammanslagning ([Nivå upp](/wiki/06-Items/Forge.md#tier-up)), och Tillverkning sänker den integritet som en omläggning tar från en del ([Integritet och sprickor](/wiki/06-Items/Forge.md#integrity-and-fractures)).

## Hur XP betalas {#how-xp-is-paid}

Servern betalar XP för det du gör, var du än flyger, i den här ordningen:

1. **Anti-farm-regeln.** En träff från eller mot en koncernkamrat eller gruppkamrat betalar ingenting, och ingenting heller för det som görs mot eller av ett skepp i en säker zon eller under skydd av en återuppståndelse. Sekunderna för Tyngd, för Seghetens låga skrov och för Thrusterteori räknas bara medan ditt skepp lever, är utanför ett skydd och du har gett en order den senaste minuten: ett skepp som står parkerat i det fria tjänar ingenting.
2. **Den mjuka timgränsen.** Ett värde med en gräns betalar full XP upp till den och en andel över den, räknat i värdets egen enhet (skotten du skjuter, kommandona du ger, den XP det tjänade) över UTC-klockans timme. En ny inloggning öppnar inte fönstret igen, och talen finns i listan ovan och i tabellen nedan.
3. **Träningstakt.** Attributet som styr en färdighet höjer den XP färdigheten tjänar, mer för varje nivå av attributet (gränsen räknas före detta, så gränsen begränsar aktiviteten och inte takten).
4. **Attributets andel.** Färdigheten får XP:n, och dess attribut får en andel av den, som aldrig begränsas eller skyndas på.

Tabellen listar vad som betalar XP, värde för värde. XP:n gäller för varje enhet av det som nämns i andra kolumnen.

<!-- skills-xp:begin -->
<!-- Generated from server/Resources/PilotSkills.json by scripts/skills-wiki.sh: don't edit by hand. -->

| Värde | Vad som betalar XP | XP | Mjuk timgräns |
| :--- | :--- | ---: | ---: |
| **Tyngd** | Var 10 s flygning med en order given de senaste 1 min: skeppets skrovnivå, plus 0,2 för varje monterad plåt, ×1,5 med fullt lastrum | 0,8 | Ingen |
| **Seghet** | Varje 1 % av ditt maximala skrov som går förlorat till en fiende eller en fara | 1 | 300 XP i timmen |
|  | Var 10 s under 25 % av ditt maximala skrov | 5 |  |
| **Reflexer** | Varje kommando som spelet tar emot: en förmåga, ett extra, ett nytt mål, ett plock, en tillverkning, ett formationsbyte, en raket eller ett hopp. Ett nytt mål betalar högst en gång per 4 s, ett plock högst en gång per 1 s och en raket högst en gång per 1 s | 1 | 600 kommandon i timmen |
| **Instinkt** | Varje lastlåda du plockar upp, för hand eller med en Retriever | 2 | 600 XP i timmen |
|  | Varje föremål i en uppdragsbelöning som du hämtar | 10 |  |
|  | Första gången du plockar upp ett föremål av kvaliteten Sällsynt eller bättre (en gång för varje föremål, för alltid) | 25 |  |
| **Laserteknik** (Reflexer) | Varje salva du avfyrar | 0,1 | 1 800 skott i timmen |
|  | Varje salva som träffar ett skepp | 0,1 |  |
| **Raketteknik** (Reflexer) | Varje raket du skjuter upp | 0,1875 | 130 raketer i timmen |
|  | Varje raket som träffar ett skepp (en gång för varje raket, hur många skepp dess explosion än skadar) | 0,375 |  |
| **Antimateria** (Instinkt) | Varje enhet Dark Matter du får vid ett plock | 2,2 | Ingen |
| **Skytte** (Reflexer) | Varje träff av en salva avfyrad med annan ammunition än vanlig x1 (×1,5 under de första 10 min av varje ammunitionstyp i en klocktimme) | 0,1 | 3 000 träffar i timmen |
|  | Varje träff av en Mine, och varje sekund en fiende tillbringar i din Energetic Wall | 0,1 |  |
| **Sabotage** (Reflexer) | Varje träff av en Mine, och varje sekund en fiende tillbringar i din Energetic Wall | 0,5 | 1 200 XP i timmen |
|  | Varje sekund ett gift från dig verkar på en fiende | 0,3333 |  |
|  | Varje Mine du kastar (betalas en gång, när kastet tas emot) | 5 |  |
| **Undanmanöver** (Reflexer) | Varje fientlig attack mot dig som missar eller väjs för | 1 | 600 XP i timmen |
| **Taktik** (Reflexer) | Varje förmåga du trycker på med en fiende inom laserräckvidd | 2 | 600 XP i timmen |
| **Sköldteknik** (Seghet) | Varje 1 % av din maximala sköld som fiendens träffar tar | 0,2 | 300 XP i timmen |
| **Läkning** (Tyngd) | Varje 1 % av ett skepps maximala skrov som en läkning av dig återställer | 0,2 | 300 XP i timmen |
| **Smygande** (Reflexer) | Varje sekund du är kamouflerad med en order given de senaste 1 min eller medan ditt skepp flyger, utanför säkra zoner | 0,1 | Ingen |
| **Strålningsteknik** (Seghet) | Varje sekund inne i ett strålningsband | 0,2 | Ingen |
|  | Varje 1 % av ditt maximala skrov som strålningen tar | 1 |  |
| **Thrusterteori** (Tyngd) | Varje sekund flugen över 80 % av ditt skepps hastighet, dubbelt så mycket under en Afterburner | 0,1 | Ingen |
| **Vetenskap** (Instinkt) | Varje enhet vetenskap som Forskningscentrum bränner | 0,05 | Ingen |
|  | Varje teknologi du slutför | 25 |  |
| **Utvinning** (Instinkt) | Varje resursenhet din Skylab tillverkar, betald när du samlar in | 0,1 | Ingen |
| **Logistik** (Tyngd) | Varje resursenhet du sätter in i Skylab-banken | 0,05 | Ingen |
| **Tillverkning** (Reflexer) | Varje sekund tillverkningstid du slutför, betald när du samlar in | 0,1 | Ingen |
| **Handel** (Instinkt) | Varje 10 000 krediter av värdet på en affär på Auktionen eller i butiken, och högst 1 000 000 krediter räknas för en affär (ett Thulium är värt vad Auktionen värderar det till) | 1 | 600 XP i timmen |

<!-- skills-xp:end -->

Medan du flyger visar flygskärmen den XP du tjänar i korta rader, samlade med några sekunders mellanrum, och en banderoll berättar när ett värde stiger i nivå och vad som ändrades (Spelloggen behåller en rad om det). Ett värde som tjänar sin första XP kungörs en gång. Verktygstipsen för talen som färdigheter har flyttat säger det också, i en egen Pilot-rad, och Skada-rutan i hangaren lämnar färdigheterna utanför och säger det: de gäller när du skjuter.

## Nivåhöjning {#levelling-up}

En nivå kostar mer XP än den förra, med en fast andel, så de första nivåerna kommer snabbt och de sista tar lång tid. Varje värde har samma kurva. Buffen du har på en nivå är densamma för varje pilot: bara takten du når den i beror på vad du gör.

<!-- skills-curve:begin -->
<!-- Generated from server/Resources/PilotSkills.json by scripts/skills-wiki.sh: don't edit by hand. -->

| Nivå | XP för nivån | XP totalt från nivå 1 | Andel av varje buff |
| :--- | ---: | ---: | ---: |
| 2 | 40 | 40 | 1,01 % |
| 10 | 66 | 468 | 9,09 % |
| 25 | 170 | 2 174 | 24,24 % |
| 50 | 822 | 12 851 | 49,49 % |
| 75 | 3 968 | 64 397 | 74,75 % |
| 100 | 19 157 | 313 258 | 100 % |

<!-- skills-curve:end -->

## Färdighetsförgreningar {#skill-forks}

På vissa nivåer erbjuder ett värde en **förgrening**: ett val mellan två små extrabonusar, sida A och sida B. Bonusen läggs till det som värdets nivåer redan ger och ersätter inget av det. Förgreningarna är dina liksom nivåerna: de gäller i alla skepp, och en wipe rör dem inte.

Du väljer dem på sidan **Pilotfärdigheter**. Öppna ett värde så står dess förgreningar bland detaljerna, eller tryck på **Nästa att välja** på kortet ovanför bladet. Samma kort lägger ihop dina val, uppdelade i stridssummor och ekonomisummor. Välj medan skeppet är dockat: ett val eller en ändring nekas under flygning, och ett skepp tar dina förgreningar när det lyfter.

<!-- skills-forks:begin -->
<!-- Generated from server/Resources/Loadout.json and Progression.json by scripts/skills-wiki.sh: don't edit by hand. -->

- **Milstolpar**: En förgrening öppnas när ett värde når nivå 25 / 50 / 75 / 100: 4 förgreningar per värde, 84 totalt
- **Att välja**: Gratis. Du väljer sida A eller sida B, och ditt val gäller tills du ändrar det
- **Att ändra ett val**: Kostar krediterna eller Thulium i tabellen nedan, en gång per ändring; aldrig riktiga pengar
- **Gratis ändringar**: När förgreningarna är nya kan en ändring vara gratis i 7 dagar. Sidan säger det så länge det gäller

| Milstolpe | Krediter | Thulium |
| :--- | ---: | ---: |
| Nivå 25 | 100 000 | 20 |
| Nivå 50 | 400 000 | 80 |
| Nivå 75 | 900 000 | 180 |
| Nivå 100 | 1 600 000 | 320 |

| Värde | Sida A | Sida B |
| :--- | :--- | :--- |
| **Tyngd** | +2 % maximalt skrov | +5 % lastrummets storlek |
| **Seghet** | −1 % skada du tar | +1 % maximal sköld |
| **Reflexer** | −2 % förmågornas nedkylningstid | +3 % Flux-återhämtning |
| **Instinkt** | +0,5 p bytessannolikhet | +2 % XP från nedskjutningar |
| **Laserteknik** | +2 % laserskada | +1,5 % laserträffchans |
| **Raketteknik** | +2 % raketskada | −3 % laddningstid för raketer |
| **Antimateria** | +5 % Dark Matter | +1 % chans till dubbel Dark Matter |
| **Skytte** | +4 % kastlängd för Mine | +2 % specialammunition |
| **Sabotage** | +3 % gift- och minskada | +5 % giftets varaktighet |
| **Undanmanöver** | +0,75 % undanmanöver | +4 % fart i 2 s efter en undanmanöver |
| **Taktik** | +2 % förmågornas varaktighet | −3 % Flux-kostnad |
| **Sköldteknik** | +0,5 p sköldabsorption | +2 % sköldåterladdning |
| **Läkning** | +2 % reparationsstyrka | +3 % läkning på andra skepp |
| **Smygande** | −4 % kamouflagets uppladdningstid | +2 % Ambush-skada |
| **Strålningsteknik** | −4 % stråldos | +2 % skada inne i strålning |
| **Thrusterteori** | +1 % fart | +3 % varaktighet för Afterburner |
| **Vetenskap** | +3 % forskningspoäng per bränsle | −3 % forskningstid |
| **Utvinning** | +3 % Skylab-produktion | +4 % chans till sällsynta resurser |
| **Logistik** | +4 % bankens kapacitet | +3 % samlarnas kapacitet |
| **Tillverkning** | −3 % tillverkningstid | +2 % chans till dubbel tillverkning |
| **Handel** | −1,5 % priser i Butiken | −2 % avgifter på Auktionen |

<!-- skills-forks:end -->

## Sidan Pilotfärdigheter {#the-pilot-skills-page}

Sidan **Pilotfärdigheter** är en sida i stationen, den första fliken på raden **Pilot** i sidofältet. Den är ett blad över hela trädet: attributen och de fem grupperna av färdigheter är **kort** som ligger bredvid varandra (tre på en bred skärm, färre på en smal; när bladet har plats för fyra kolumner står Strids sex färdigheter i två kolumner inne i sitt kort). En färdighet är en rad med en symbol på en bricka till vänster, dess namn och dess nivå i en **ring** vid högra kanten som fylls på i takt med att nivåns XP växer. Brickan och ringen har färgen hos det attribut som styr färdigheten (Tyngd grön, Seghet blå, Reflexer guld, Instinkt violett), så trädet går att läsa av på färgerna. En färdighet som ännu inte har tjänat någon XP är grå, med ett streck som nivå i en tom ring (Laserteknik och Raketteknik visar alltid sin nivå). Håll pekaren över en rad för att se vad färdigheten gör, vilket attribut som styr den eller vilka färdigheter den tränar, dess XP och vad som får den att växa; under tiden lyser det attribut som styr den, eller de färdigheter den tränar, upp.

Detaljerna för en färdighet är samma ord, XP-fältet och ett reglage för att förhandsvisa vilken nivå som helst från 1 till den sista, med en liten tabell över vad färdigheten ändrar på nivå 1, på din nivå nu, på nivån du förhandsvisar och på den sista nivån. **På en tillräckligt bred sida** (detaljernas två halvor står då sida vid sida) står detaljerna för den valda färdigheten alltid längst ner på sidan: bladets första färdighet tills du klickar på en annan, sedan den du klickade på. Ett klick väljer, det finns ingen stängknapp och Esc stänger dem inte. **På en smalare sida och i flygfönstret** öppnar ett klick på en rad i stället detaljerna som en remsa under dess rad av kort, för en färdighet i taget: klicka på raden igen, använd stängknappen eller tryck på Esc för att lägga undan den. Raden i sidofältet får ett märke när en färdighet har stigit i nivå sedan du senast öppnade sidan, och ett kort i Boosters-fönstret sammanfattar vad dina färdigheter ändrar.

I flykten är samma blad fönstret **Pilotfärdigheter**. Öppna det med knappen Pilotfärdigheter i verktygsfältet (på en bred skärm) eller med dess tangent, som standard K (Inställningar, Styrning). Det är ett fönster som de andra: flytta det, ändra dess storlek, och det kommer ihåg sin plats och om det var öppet. Det visar bara dina färdigheter: nivåerna ändras när flygningens XP-rader kommer in, och ett klick på en rad öppnar samma detaljer i fönstret.

## Vad som behålls {#what-is-kept}

- **Genom varje wipe.** Trädet är en del av ditt konto: en wipe ändrar ingen nivå och ingen XP, och Transportförrådet har inget med det att göra ([Vad du behåller](/wiki/03-Mechanics/Wipe-Timeline.md#what-you-keep)).
- **Dina förgreningar.** En wipe behåller varje val, och ett skepp du köper senare får dem också. På en regional server flyger ditt skepp med valen du gjorde hemma. Raderas ett konto raderas de.
- **På de regionala servrarna.** Den XP du tjänar när du flyger på Singapore eller US East läggs till dina färdigheter när du kommer hem, ett värde du använde där för första gången inräknat, och den timgräns du förbrukade där följer med dig. Sidan Pilotfärdigheter för en pilot som flyger där läser den regionala serverns tal, med den XP skeppet har tjänat sedan sin senaste sparning. Vad som mer fungerar på en regional server står i [Servrar](/wiki/03-Mechanics/Servers.md).
- **Tills kontot raderas.** Att radera ett konto raderar dess nivåer.

Buffarna har inget annat tak än den sista nivån: en pilot som har höjt allt är så stark som tabellerna säger.
