<!-- wiki-i18n source: 2aa05cb06886fabf -->
<!-- wiki-i18n title: Davidski -->
# Davidski

Davidski är en handlare som flyger. Han är ett fredligt NPC-skepp som flyger ut en gång om dagen, vid en tidpunkt som ingen tillkännager, och patrullerar en [farosektor](/wiki/01-General/Danger-Sectors.md) i taget, har den bästa utrustningen i spelet och säljer varje föremål som [auktionen](/wiki/03-Mechanics/Auction.md) listar, med ett lager som aldrig tar slut, till många gånger butikspriset. Han tillhör ingen koncern, finns i ingen ranking och skjuter aldrig först. Du köper av honom på auktionen, och i rymden kan du bekämpa honom.

## Var han finns {#where-he-is}

- **En gång om dagen, utan förvarning**: i varje [värld](/wiki/03-Mechanics/Wipe-Timeline.md#worlds-alpha-beta-and-gamma) flyger han ut en gång per UTC-dygn, vid en tidpunkt någonstans mellan 00:00 och 20:00 UTC som är olika i varje värld och varje dag. Ingen får veta det: inte i chatten, inte i spelloggen, inte genom ett meddelande. Han flyger tills han förstörs eller dygnet tar slut.
- **En farosektor om dagen**: han flyger på `DS-1`, `DS-2` och `DS-3` i tur och ordning, en om dagen, och i varje värld har han ett eget skepp i samma sektor.
- **Så hittar du honom**: genom att titta. Bara piloter i sektorn där han flyger ser honom: hans namn är guldfärgat med en butik framför, och minikartan ritar honom som en guldprick i en ring. Galaxkartan visar honom inte. Detaljerna för en av hans rader på auktionen säger bara om han är ute i dag: **Flyger i dag**, **Inte ute i dag** eller **Förstörd i dag**. Var och när säger de aldrig.
- **Vid dygnets slut** lämnar han sektorn om ingen har träffat honom på en minut. En strid avbryts aldrig av midnatt: efter 15 minuter flyger han vidare vad som än pågår. Nästa dygns Davidski kommer ut vid nästa dygns tidpunkt, i nästa sektor.
- **Efter en wipe** byggs hans skepp om, men hans dygn kommer ihåg: var han ute och inte förstörd är han tillbaka på en gång, och var han förstörd är han borta till nästa dygn.

## Hans skepp {#his-ship}

Ett guldmålat **Ironclad TITANIC** i TITANIC:s egen storlek, med det bästa av varje sorts del, smitt till Uppstigen:

| Vad | Föremål |
|---|---|
| Lasrar | 10 Helios Beam, var och en med en Damage Amp IV, en Crit Amp IV och en Penetration Amp IV |
| Sköldar och motorer | 11 Heavy Shield Core och 4 Adaptive Core, var och en med Capacity och Absorption Shield Cell IV eller Impulse och Momentum Thruster IV |
| Extra | en Repair Drone IV, en Auto-Repair CPU och en Base CPU II |
| Skrov | 15 Hull Plating III |

På Alphas styrka har han **{{guide:vitals.hull@Davidski}} skrov**, **{{guide:vitals.shield@Davidski}} sköld** (laddar {{guide:vitals.shieldRecharge@Davidski}} per sekund efter 15 sekunder utan träff), {{guide:vitals.absorbance@Davidski}} absorbering, hastighet {{guide:vitals.speed@Davidski}}, räckvidd 945 och en salva på **{{guide:vitals.dps@Davidski}} per sekund**. Beta har 1,5 gånger de värdena och Gamma 2 gånger, som varje utomjording.

## Att bekämpa honom {#fighting-him}

- **Han är fredlig.** Han flyger sin rutt och anfaller ingen. En pilot i en skyddsring, eller en som är maskerad, är inget mål för honom.
- **Han skjuter tillbaka.** Den som skadar honom blir hans mål: han flyger mot den första av sina angripare han kan nå, avfyrar sin salva och släpper tio sekunder efter att någon senast träffade honom. Lämnas han ifred en och en halv minut är han hel igen (hans sköld laddas efter 15 sekunder, hans skrov repareras 2 % per sekund från 30 sekunder efter senaste träffen).
- **Skjut på honom med flit.** Ett dubbelklick öppnar inte eld mot honom, som på en koncernpilots skepp: markera honom och använd sedan attacktangenten eller en ammunitionsplats.
- **Koncernpiloterna håller sig utanför**: som varje svärmskepp angår han dem inte.
- **Medan vinterevenemanget pågår är han Santa Davidski.** Hans skepp är rött med vita kanter, och fyra renar flyger med honom. De anfaller ingen förrän han eller en av dem blir träffad; då går alla fyra på piloten som sköt först. De betalar ingenting och tappar ingenting, och Davidskis egen utbetalning och hans gränser ändras inte. En ensam pilot kan inte vinna den här striden: ta med en besättning.

### Förstörd {#destroyed}

Han betalar som en boss, efter skadan varje pilot gjorde (en andel under 5 % av skadan ger ingenting, som hos varje svärmboss) och lägger en [lastlåda](/wiki/03-Mechanics/Cargo.md) åt piloten som gjorde mest skada:

| | Alpha | Beta | Gamma |
|---|---:|---:|---:|
| Krediter | {{guide:spoils.pay.credits@Davidski}} | {{guide:spoils.pay.credits*2@Davidski}} | {{guide:spoils.pay.credits*3@Davidski}} |
| Thulium | {{guide:spoils.pay.thulium@Davidski}} | {{guide:spoils.pay.thulium*2@Davidski}} | {{guide:spoils.pay.thulium*3@Davidski}} |
| Erfarenhet | {{guide:spoils.pay.experience@Davidski}} | {{guide:spoils.pay.experience*2@Davidski}} | {{guide:spoils.pay.experience*3@Davidski}} |
| Heder | {{guide:spoils.pay.honor@Davidski}} | {{guide:spoils.pay.honor*2@Davidski}} | {{guide:spoils.pay.honor*3@Davidski}} |

| Dess låda |
|---|
| {{guide:spoils.box@Davidski}} |

En nedskjutning ger **inga PvE-poäng** i din ranking (han finns i ingen ranking, se nedan); erfarenheten den ger räknas som all annan erfarenhet, och nedskjutningen räknas under namnet Davidski i din nedskjutningsstatistik.

- **Han förstörs högst en gång om dagen.** Efter sin död är han borta till nästa UTC-dygn, då han kommer ut igen vid det dygnets tidpunkt, med full skrovstyrka. Ingen underrättas om att han har fallit; piloterna som slogs mot honom får se sin egen utbetalning.
- **Han betalar en pilot för två nedskjutningar om dagen och en värld för åtta** (UTC). Med en Davidski om dagen i varje värld spelar de gränserna sällan någon roll; utöver dem blir du underrättad, och du får ingenting för nedskjutningen.

## Att köpa av honom {#buying-from-him}

Hans lager finns i auktionens **Marknad**-lista, efter piloternas annonser: en rad för var och en av de 84 sorter som auktionen listar, i krediter och i Thulium (168 rader), med priset för ett parti, med hans namn i guld, ett **NPC**-märke och ett oändlighetstecken för mängden och tiden som är kvar. Marknadens sökning, kategorier och filter för förtrollning och valuta avgränsar hans rader som vilken annons som helst (hans föremål är Standard), och varje sortering av listan ställer dem efter piloternas sista annons (efter pris går de sinsemellan från den billigaste till den dyraste). Välj en för att se detaljerna och **Köp för …**; köpet går till honom, inte till en pilot. Priserna:

- **100 gånger butikspriset i krediter och 40 gånger i Thulium** för föremål som butiken säljer; ett butikspris i den ena valutan räknas i den andra med 200 krediter per Thulium. En Repair Drone I (5 000 krediter i butiken) kostar 500 000 krediter eller 1 000 Thulium, en Quantum Laser I 800 000 krediter eller 1 600 Thulium, raketerna 50 000 till 100 000 krediter styck. De två priserna är inte värda lika mycket: med 200 krediter per Thulium vore 1 000 Thulium bara 200 000 krediter.
- **Utrustning som butiken inte säljer är hans sista utväg: 200 gånger föremålets referensvärde i krediter och 80 gånger i Thulium**, minst 50 gånger vad det billigaste andra sättet att få tag på den kostar (tillverka den själv eller en annan pilots pris). En Quantum Laser III kostar 84 966 000 krediter eller 169 932 Thulium, en Helios Beam 682 192 400 krediter eller 1 364 388 Thulium och en Hull Plating III 1 271 074 400 krediter eller 2 542 152 Thulium. De raderna har ett litet märke **Sista utvägen**, liksom de sällsynta resurserna nedan.
- **De sällsynta resurserna som används i tillverkning kostar ytterligare 1 000 gånger så mycket**, i båda valutorna: de resurser som recept tar som ingredienser (Ship Fragment, Cataclysite, Power Core, Quorvium, Daraxium, Nyxite, Reinforced Hull Plate, Velkonite Reinforced Plate, Orvium Reinforced Plate och Dark Matter) och Experimental Fusion Core. En Power Core kostar 20 000 000 krediter eller 40 000 Thulium, ett parti med tio Quorvium 16 000 000 krediter eller 32 000 Thulium, en Experimental Fusion Core 44 000 000 krediter eller 88 000 Thulium, en Velkonite Reinforced Plate 1 491 000 000 krediter eller 2 982 000 Thulium och en Orvium Reinforced Plate 4 558 200 000 krediter eller 9 118 000 Thulium. Allt annat som butiken säljer (den övriga ammunitionen, raketerna, utrustningen i de första stegen) behåller priserna på första raden. Peka på priset på en sällsynt resurs så förklarar en notis det.
- **Hans lager tar aldrig slut.** Ett köp tar upp till 1 000 partier (25 st av ett föremål som inte staplas), och en raket bärs upp till sin stapel som överallt.
- **Ingen daglig gräns.** Auktionens dagliga köpgräns och gränsen mellan två piloter gäller piloter som köper av piloter; han är ingen, och inget flyttas till någon. Det finns varken skatt eller deposition: det du betalar försvinner ur spelet.
- **Du får ett vanligt föremål**: inte [säljbart](/wiki/03-Mechanics/Auction.md#marketable-items), så det kan inte läggas ut för en annan pilot.
- **Auktionens regler gäller**: nivå 5, pausen, en avstängning och auktionens stängningsdagar. Hans rader är desamma, oavsett om han flyger eller inte, och det finns inget att avbryta eller buda på.

## Ranking {#rankings}

Han finns i **ingen ranking**. **Hedersgalleriet** på sidan Ranking listar bara piloter, i båda listorna (PvE och PvP) i varje värld, och platsen i en pilots profil räknar bara piloter.

- **En nedskjutning av honom ger inga PvE-poäng.** Listan vid PvE-poängen på sidan Ranking visar honom inte, och tabellen över [Grader](/wiki/03-Mechanics/Ranks.md) har ingen rad för honom. Erfarenheten en nedskjutning ger räknas som all annan erfarenhet, så din nivå, och poängen som hör till den, stiger som efter vilken nedskjutning som helst.
- **Han har varken rad eller profil.** Han har inget konto och tar ingen plats från någon pilot: listorna och platserna i profilerna är desamma som om han inte fanns.
- **Han tillhör ingen koncern** och finns därför på ingen koncerns stege av [grader](/wiki/03-Mechanics/Ranks.md) och kan inte bära kronan.
