<!-- wiki-i18n source: ed99d1dbe4a69ab2 -->
<!-- wiki-i18n title: Ranked -->
# Ranked: tävlingskön {#ranked-the-competitive-queue}

**Tävling** är den rankade kön i [Arenan](/wiki/03-Mechanics/Arena.md): matcher mot piloter av din styrka, en ranking som rör sig med varje match, en rank uppkallad efter en malm och ett pris vid säsongens slut. Det är den **enda PvP-rankingen**: det gamla Hedersgalleriet med nedgörningspoäng är nu ett arkiv ([Rankingbytet](#the-ranking-switch)).

**På en minut**

- Du behöver **pilotnivå 8**, skrivbordsspelet och en plats att stå på: inte i en match, inte utestängd från Arenan. Från flykten tas du först ur flykten ([Att gå in från flykten](/wiki/03-Mechanics/Arena.md#entering-from-flight)).
- Två köer, **1v1** och **3v3**, var och en med sin egen ranking. Dina första tio matcher i en kö är **placeringsmatcher**.
- En match är **bäst av tre ronder**, ett liv per rond. Allt du äger får flygas: det finns inga utrustningsgränser.
- En match flyttar din ranking med högst 45 poäng. Inget betalas per match: priserna kommer vid slutet av en säsong.

## Sökningen {#searching}

Öppna kortet **Tävling** på Arena-sidan, välj kön och **regionen** (Europa, Nordamerika eller Asien, var och en med din fördröjning dit) och tryck på **Hitta match**. Sökningen visar hur länge du har väntat och hur många piloter som söker med dig.

- **1v1** är du ensam. **3v3** tar dig ensam (du läggs i lag med andra sökande piloter) eller en **grupp på exakt tre** vars ledare trycker på Hitta match: hela gruppen ställer sig i kön och spelar som ett lag. Medlemmarnas rankingar får skilja högst 600 poäng, och gruppen söks med sin högsta ranking.
- Sökningen tittar inom **75 rankingpoäng** från din och vidgas med 25 var tionde sekund. Den föredrar en annan motståndare än din senaste.
- Matcher bildas **inom din region**. Efter 60 sekunder utan match kan sökningen också titta i den närmaste andra regionen, och **erbjudandet** nämner då servern och din fördröjning innan du accepterar.
- Din utrustning **fryses när sökningen startar**: skeppet som det är är det du flyger. För att ändra det, avbryt och sök igen.

När en match hittas, **acceptera** inom **11 sekunder**. Om någon avböjer eller inte svarar går de andra tillbaka till sökning med den tid de redan väntat, och den som avböjde väntar **30 sekunder** innan han kan söka igen.

## Matchen {#the-match}

Ronderna varar 3 minuter i 1v1 och 4 i 3v3; när tiden är slut vinner den större andelen kvarvarande skrov och sköld ronden. Smygande, kamouflage och EMP är tillåtna, och i 3v3 kan en **Miyuki** återuppliva en fallen lagkamrat inom 30 sekunder. Progressionen räknas: Flux, klass, andrepilot, grenar, moduler och skeppssats gäller alla. **Att lämna räknas som en förlust** (efter återanslutningsfönstret på 20 sekunder), också före första ronden. En match där alla tappar anslutningen är ogiltig och ändrar ingenting. Resten är som i varje match: [Matchen](/wiki/03-Mechanics/Arena.md#the-match).

## Din ranking {#your-rating}

Rankingen är ett **Glicko-2**-tal. Du börjar på **1500** med hög osäkerhet, så de första matcherna rör den mest; spelet säger **”Rankingen håller fortfarande på att sätta sig.”** tills den har satt sig.

- En match ändrar rankingen med **högst 45 poäng**, åt vilket håll som helst. I 3v3 avgör lagens genomsnittliga rankingar vad som förväntades, och varje medlem rör sig efter sin egen osäkerhet. Själva rankingen har inget tak och **faller aldrig under 600**.
- **Placering:** de första tio matcherna i en kö visar **”Placeringsmatcher: n av 10”**. Du har ingen rank förrän de är klara, och du står inte på topplistan.
- **Upprepade motståndare** inom 24 timmar räknas som 100 %, 50 %, 25 % och sedan 0 % av en vanlig ändring, så att vinna mot samma vän om och om igen är värt mindre; en match som räknas som 0 % är ingen placeringsmatch.
- En lång paus vidgar osäkerheten (”preliminär”) men **tar ingenting av** din ranking.

## Ranker {#the-ranks}

Åtta nivåer uppkallade efter malmer, var och en med tre divisioner på 100 poäng (Leviathan har inga). Namnen översätts inte.

| Nivå | Från ranking |
| :--- | ---: |
| Velkonite | 600 |
| Daraxium | 900 |
| Nyxite | 1200 |
| Cataclysite | 1500 |
| Quorvium | 1800 |
| Orvium | 2100 |
| Dark Matter | 2400 |
| Leviathan | 2700 |

Division 1 är ingången till en nivå och 3 är toppen. En **befordran gäller direkt**; du faller till divisionen under först när din ranking är **25 poäng under** början av din. Fliken **Topplista** listar de bästa 100 i en kö (piloter som avslutat sina placeringsmatcher), och fliken **Historik** listar varje match med din ranking före och efter. Din ställning finns också på din pilotprofil och i resultatet av varje rankad match.

## Säsonger och priser {#seasons-and-prizes}

En rankad säsong är **spelets säsong** och slutar med [wipen](/wiki/03-Mechanics/Wipe-Timeline.md). Fram till den första wipen efter att Arenan öppnades körs Tävling som en **försäsong**: dess rankingar arkiveras och nollställs vid den wipen, så att den första riktiga säsongen startar alla på 1500 med 10 placeringsmatcher, och försäsongen betalar inget. Ungefär 20 minuter före en wipe startar ingen ny rankad match, och de som pågår spelas klart.

Vid slutet av en säsong, i ett enda steg:

1. varje pilot som spelade **arkiveras** med sin ranking, placering och rank;
2. varje pilot som avslutat sina placeringsmatcher får **ett pris, efter den bästa rank han har i någon av köerna**: krediter som växer med nivån, en bytescontainer från Cataclysite och Quorvium och för Leviathan en titel. Beloppen sätts av personalen och varje slag har ett tak per säsong. En pilot som är avstängd eller utestängd från Arenan får ingenting;
3. varje ranking **går halvvägs tillbaka mot 1500**, osäkerheten höjs, och en pilot som hade avslutat sina placeringsmatcher spelar **5** nya.

Vad säsongen gav dig står i din Säsongsrapport ([Säsonger och belöningar](/wiki/03-Mechanics/Seasons-and-Rewards.md#arena-seasons)). Dina utrustningar överlever wipen, din ranking gör det inte ([Utrustningar](/wiki/03-Mechanics/Loadouts.md#after-a-wipe)).

## Rankingbytet {#the-ranking-switch}

När bytet är på är **Arena-rankingen den enda PvP-rankingen.**

- **Hedersgalleriet blir ett arkiv.** Den sista tavlan med nedgörningspoäng bevaras som den stod, märkt **PvP-poäng (arkiv)** på Rankingsidan, din profil och Statistiksidan. Poängen ändras inte längre.
- **PvP-nedgörningar i den öppna världen ger inga rankingpoäng.** En nedgörning räknas fortfarande i din nedgörningsstatistik och dina prestationer, och reglerna för upprepade nedgörningar gäller fortfarande, men den lägger inte till något i någon ranking.
- **En klans PvP-poäng är dess turneringspoäng**, beräknad enbart från klanevent ([Klaner](/wiki/03-Mechanics/Clans.md#clan-score-from-tournaments)).
- **Veteraner.** Piloterna bland de 100 främsta på en världs arkiverade tavla får titeln **Veteran**, en gång.
- **Arena-rankingar sås inte från gamla nedgörningspoäng**: de mäter farmande, inte skicklighet.

Tre prestationer hör till Arenan: **Arenadebut** (vinn en första match), **Rankningsklättrare** (vinn 10 Tävlingsmatcher) och **De fyra bästa** (sluta bland de fyra främsta platserna i en turnering med fler än fyra deltagare) ([Prestationer](/wiki/03-Mechanics/Achievements.md)).
