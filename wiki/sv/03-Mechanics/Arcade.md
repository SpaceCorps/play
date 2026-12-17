<!-- wiki-i18n source: 25fb5a83c21182df -->
<!-- wiki-i18n title: Arkad -->
# Arkaden {#the-arcade}

**Arkaden** rymmer [Arenan](/wiki/03-Mechanics/Arena.md)s spellägen: matcher med egna regler, spelade för nöjes skull. Ett läge består av **data**, en lista med regler med en gräns för varje tal, så att personalen kan lägga till lägen utan en ny spelversion. Arkaden är **aldrig rankad och betalar inget**, varje match spelas in ([Repriser](/wiki/03-Mechanics/Replays.md)) och kan ses, och den spelas på din **hemserver**.

**På en minut**

- Öppna kortet **Arkad** på Arena-sidan. Lägena listas efter **Mest gillade**, **Nyaste** eller **Mest spelade**; en ruta öppnar ett läge med dess **kod** (3 till 8 bokstäver och siffror).
- **Spela** eller **Gå med**: du flyger ditt eget skepp, en kopia, med din **pilots progression**, som i varje Arena-match. Andra piloter har **en halv minut** på sig att gå med, och bottar tar alla platser som blir över.
- Spelets egna lägen är **Lagdödsmatch**, **Alla mot alla** och **Last Ship Flying**.
- Personalen publicerar lägen först; att piloter på nivå 8 och uppåt publicerar är en strömbrytare som är av.

## Lobbyn {#the-lobby}

Ett läge med väntande piloter visar **Gå med** i stället för Spela. **Väntrummet** listar vem som är med, hur många platser matchen har och tiden som återstår. Matchen startar **30 sekunder** efter att rummet öppnades, **direkt när varje plats har en pilot**, eller när piloten som väntat längst trycker på **Starta nu**. **Lämna** ger upp din plats. Botarnas svårighet (Lätt, Normal eller Svår) och kartan bestäms av den som öppnade. I ett lagläge tar piloterna i tur och ordning en plats i varje lag, så två vänner spelar på **motsatta** sidor; du kan inte välja sida. Din match öppnas från vilken sida som helst på stationen, och även från flykten ([Att gå in från flykten](/wiki/03-Mechanics/Arena.md#entering-from-flight)).

Du kan **gilla** ett läge (och ta tillbaka gillandet) eller **rapportera** det som **Det fungerar inte**, **Stötande namn eller text**, **Orättvisa regler** eller **Något annat**. Spelets egna lägen kan varken gillas eller rapporteras.

## Spelets lägen {#the-games-modes}

| Läge | Form | Seger |
| :--- | :--- | :--- |
| Lagdödsmatch | 2 lag med upp till 3 | första laget till 25 nedgörningar, eller flest efter 5 minuter |
| Alla mot alla | 2 till 8 piloter | första till 15 nedgörningar, eller flest efter 5 minuter |
| Last Ship Flying | 16 piloter, var och en ensam | sista piloten som flyger, eller större andel skrov och sköld efter 10 minuter |

I de två första kommer du tillbaka efter några sekunder (3 som standard), så striden gäller nedgörningar; de spelar ditt eget skepp på någon av de två små kartorna. Ett läges kort berättar allt i ord: gränserna, liven, multiplikatorerna för skrov, sköld, skada och fart, vilka skepp som är tillåtna, om **Smygande** och **EMP** är avstängda och om en Miyuki kan återuppliva en lagkamrat.

## Last Ship Flying

Sexton piloter landar vid kanten av en stor karta, **Vidderna**, och slåss tills en återstår. **Alla flyger samma standardskepp**, en Protos med en svag Quantum Laser I och utan sköld, så ditt eget skepp och din utrustning stannar kvar (din pilots progression räknas ändå, utom skeppssatsen). Talen nedan är startvärden och kan ändras.

- **Landning.** Cirka 60 sekunder, med **vapnen säkrade** tills ringens första steg har stängts.
- **Containrar.** Ungefär 120 ligger på kartan: **Vanliga**, **Sällsynta** och **Episka**, med bättre saker i de bättre. Flyg nära en och **ta** den (eller tryck på dess tangent): varje sak i den **monteras direkt** på en ledig plats, eller i stället för en svagare sak av samma slag, och lådan säger vad som ändrades. Det som inte passar någonstans stannar i lådan.
- **Vrak och nedsläpp.** Ett förstört skepp lämnar ett **vrak** med sina bästa monterade saker (upp till fyra). Ett **förnödenhetsnedsläpp** med toppsaker faller ungefär var 75:e sekund, aviserat en minut i förväg.
- **Ringen.** En cirkel stänger sig i **fem steg** och bränner skrovet på varje skepp utanför, även kamouflerade, med 1 % till 12 % av skrovet i sekunden, stigande för varje steg. Den stoppar Reparationsdronen. Skärmen visar steget, tiden till stängning och en varning.
- **Slutet.** Den sista piloten som flyger vinner. Vid 10 minuter vinner den större andelen skrov och sköld. Placeringarna går efter vem som fortfarande flyger, sedan de fallna, den sist fallne först. Smygande fungerar, men ringen bränner ändå.

Inget från en Last Ship Flying-match når ditt inventarium, din last, dina uppdrag, din lön eller din statistik: en låda innehåller saksdefinitioner, inte dina saker.

## Last Ship Flying-cuper {#last-ship-flying-cups}

En **Last Ship Flying-cup** är en [turnering](/wiki/03-Mechanics/Tournaments.md) som inte är ett träd utan en **poängtabell över flera Last Ship Flying-matcher** (3 som standard, 1 till 5). Piloter anmäler sig och checkar in ensamma, fördelas på bord om upp till 16 (jämna i styrka) och trycker på **Redo** för varje match; **bottar** fyller de övriga platserna och poängar aldrig. Alla flyger lägets standardskepp.

- **Poäng som standard:** 15, 12, 10, 8, 6, 4, 4, 4, 2, 2, 2 och 2 för platserna 1 till 12 och inget därefter, plus **2 för varje nedgörning**. En död i ringen krediterar ingen.
- Tabellen ordnar piloterna efter poäng, sedan **bästa enskilda placering**, sedan **nedgörningar**, sedan **tidigare anmälan**.
- Före varje följande match delas borden om **efter ställningen**, så att ledarna möts. En pilot som inte var redo flyger inte den matchen och får 0 för den.
- Priserna går efter slutplaceringen i tabellen. Samma Arena-regler gäller för alla, och ingen ranking rör sig.
