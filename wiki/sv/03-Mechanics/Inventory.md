<!-- wiki-i18n source: c2190dd82c13f841 -->
<!-- wiki-i18n title: Inventarie -->
# Inventarie och utrustning {#inventory-equipment}

Hangaren låter dig hantera dina skepp och din utrustning. Att utrusta föremål effektivt är nyckeln till överlevnad och dominans. Du kan göra det på stationen, och under flygning inifrån en säker zon: se [Hangaren under flygning](/wiki/03-Mechanics/Hangar.md).

![The Hangar's inventory: the category chips are one glyph each (the name is the tooltip) with the count of what you hold](../../img/wiki-img/shots/inventory-chips.jpg)
![Dragging a rectangle over the empty space of the inventory: every tile it touches is selected and the title row counts them](../../img/wiki-img/shots/inventory-marquee.jpg)

## Utrustningsplatser och värdens effektivitet {#equipment-slots-stat-efficiencies}

Till skillnad från traditionella rymdspel har SpaceCorps utrustningsplatser i dynamiska nivåer som skalar effektiviteten hos monterade moduler.

- **Laserplatser**: För offensiva vapen (lasrar). De arbetar alltid med **100 % skada och räckvidd**.
- **Generatorplatser**: Gemensamma platser för sköldar, motorer och adaptiva kärnor. De är indelade i tre effektivitetsband, och bandet avgör hur mycket av ett föremåls grundvärden som räknas. I hangaren har varje band en (i) bredvid sitt namn som förklarar det:
  - **Kärnplatser**: Föremål som placeras här får **100 %** av sina grundvärden. Alla skepp har dem: sätt dina starkaste sköldar och motorer här.
  - **Stödplatser**: Föremål som placeras här får **75 %** av sina grundvärden (t.ex. 75 % fart eller sköldkapacitet). Alla skepp har dem.
  - **Hjälpplatser**: Föremål som placeras här får **50 %** av sina grundvärden. Varje skepp har minst en (Protos, Kitefin, Ostirion och Nomad har 1, Paragon och Storm 2, Ironclad 3 och Wraith 4). De passar bäst för extra, svagare sköldar och motorer, medan dina starkaste sitter i kärnplatserna.
  - **Drönarplatser**: en sköld på en av dina drönare räknas som en i en kärnplats, **100 %** av sina grundvärden (se [Drönarmekanik](/wiki/03-Mechanics/Drones.md)).
  - **Otilldelade platser/äldre platser**: Föremål som placeras här bidrar inte till värdena.
  - **Staplingen ger också mindre**: sköldar och motorer rangordnas med de starkaste först (efter vad var och en räknas för efter platsens andel), och bandets andel multipliceras sedan med deras rangs: den 1:a till 4:e räknas fullt, den 5:e till 7:e med 85 %, 70 % och 55 %, den 8:e och framåt med 50 % för sköldar och 25 % för motorer. Se [Sköldar](/wiki/03-Mechanics/Shields.md) och [Hastighet](/wiki/03-Mechanics/Speed.md).
- **Extraplatser**: För specialiserad nyttoutrustning, till exempel Repair Drones. Protos, Kitefin, Ostirion och Nomad har två; Paragon, Ironclad, Wraith och Storm, som du tillverkar, har tre. Extra Slots CPU ([Extrautrustning](/wiki/06-Items/Extras.md#extra-slots-cpus)) ger 3, 5 eller 7 till.
- **Pansarplatser**: För [skrovpansar](/wiki/06-Items/Hull-Plating.md#hull-plate-slots), som lägger till skrov. Protos, Kitefin, Ostirion och Nomad har 3, öppna från start. Skeppen du tillverkar har fler (Paragon 5, Storm 8, Ironclad 15, Wraith 10 och Miyuki 5 till 9), var och en låst tills du forskar fram den i Skylab, och de är lika i båda konfigurationerna.

## Inventariets ordning {#inventory-order}

Inventariet listar dina föremål i samma ordning som butiken, oavsett i vilken ordning du köpte, tillverkade eller hittade dem. Slag som hör ihop står tillsammans: lasrar, laserförstärkare och laserammunition; sköldar och sköldceller; motorer och styrraketer; adaptiva kärnor; extrautrustning (Repair Drones); förbrukningsvaror, med dina [specialföremål](/wiki/06-Items/Special-Items.md) sist, en ruta för varje slag du har; drönare och drönarformationer; sedan resurser. Inom ett slag kommer det billigaste först (krediter före Thulium), sedan det som saknar pris: utrustning som bara kan tillverkas och byte, med den svagaste sällsyntheten först (lasrar av en sällsynthet, med den svagaste skadan först). Laserammunition går från den svagaste till den starkaste (x1 till x4, med Antimatter- och Dark Matter-ammunitionen bland dem), sedan Siphon Battery-ammunitionen. Raketer sorteras efter slag (enkelmål före områdesskada, målsökande före raka) och sedan efter nivå, så den episka raketen, som kostar Thulium, kommer sist i sitt slag. Exemplar av ett och samma föremål sorteras efter förtrollningsnivå. Ovanför rutnätet finns en filterknapp per slag i samma ordning, var och en med antalet föremål som sökningen hittar i det slaget. Varje filterknapp slår på eller av sig själv, så du kan dölja ammunition och Repair Drones medan du arbetar med lasrar, sköldar och motorer: klicka på en filterknapp för att visa eller dölja dess slag, Shift-klicka (eller dubbelklicka) för att bara låta det slaget vara på, och klicka på den igen för att få tillbaka resten. **Alla** visar alla slag och **Inga** döljer alla, så att du kan slå på bara dem du vill ha. En överstruken filterknapp är av, en filterknapp med en bockmarkering är på. Sökningen gäller de slag som är på, och ditt val sparas med din pilot. Om allt är dolt säger rutnätet det och erbjuder **Visa alla kategorier**.

## Säljbara föremål {#marketable-items}

Föremål du har förtjänat (byte, uppdragsbelöningar och det som Monteringen och Smedjan tillverkar) har en liten **Säljbart**-etikett på rutan, och föremålskortet säger ”Säljbart” eller, för en hög där bara en del kan säljas, ”Säljbart (3 av 5)”. Knappen **Endast säljbart** vid kategoriknapparna visar bara de föremålen. En **klubba** bredvid papperskorgen på ett märkt föremål öppnar säljbladet i [Auktionen](/wiki/03-Mechanics/Auction.md) (den visas inte i flykt: att sälja är en sida på stationen). Det du har köpt, vunnit eller fått i present har ingen etikett och kan inte säljas igen, och det gäller även allt som en [container](/wiki/06-Items/Containers.md) ger.

## Markera flera föremål {#select-several-items}

Tryck på en tom del av inventariet (marginalen vid rutorna, glappet mellan två rutor eller utrymmet under sista raden) och dra: en genomskinlig rektangel följer pekaren, och varje ruta den rör vid markeras medan du drar. Släpp, så ligger markeringen kvar; titelraden räknar den (”3 markerade”). Håll **Skift**, **Ctrl** eller **Cmd** nedtryckt medan du drar för att lägga till i markeringen: rutor som redan är markerade och som rektangeln rör vid släpps i stället. Ett vanligt drag börjar en ny markering. **Esc**, ett klick på tomt utrymme eller knappen bredvid papperskorgen på titelraden tar bort den; **Esc** mitt i ett drag avbryter draget. Vid övre eller nedre kanten av ett långt inventarie rullar listan av sig själv. Ett tryck på en ruta är fortfarande rutans eget: klicka för att utrusta, dra till en plats. Papperskorgen på titelraden tar bort de markerade föremålen efter en fråga som listar dem (en hög med likadana Extras försvinner hel); den erbjuds inte medan hangaren i flykt är låst. Ett föremål som sitter i Skylab går inte att markera, och bara det som sökningen och kategoriknapparna lämnar kvar i rutnätet går att markera. Ett mjukt tick hörs när rektangeln tar en ruta till (det följer inställningen ”Knappljud”).

**Utrusta hela markeringen.** Dra en av de markerade rutorna, så följer hela markeringen med, som en hög av rutor med ett tal framför pekaren (en ruta som inte är markerad dras ensam, och ett klick på en markerad ruta utrustar fortfarande bara det föremålet). Släpper du på en plats eller ett kort går föremålet under pekaren dit om det passar, och varje annat föremål till sin bästa plats; släpper du på skeppets tomma delar går varje föremål till sin bästa plats; på andra ställen händer ingenting, och **Esc** släpper draget. Pilknappen bredvid papperskorgen på titelraden (dess verktygstips säger att den utrustar de markerade föremålen på deras bästa platser) gör samma sak utan drag; den erbjuds inte i P.E.T.-vyn eller medan hangaren i flykt är låst. Den bästa platsen är den där ett klick skulle lägga föremålet, uträknad för ett föremål i taget: först lasrar, de starkaste först, sedan sköldar, motorer och adaptiva kärnor, extrautrustningen, Repair Drones (på en ledig förmågeplats när extrautrustningen är full), skrovpansaret och sist förstärkarna, cellerna och styrraketerna, som behöver att deras lasrar, sköldar och motorer redan sitter. Det som inte fick plats förblir markerat, och ett meddelande säger hur många som gick in (”Utrustade 7 av 9.”) och varför de andra inte gjorde det. Ett enda mjukt ljud hörs för hela släppet.

## Föremål i föremål (undersockel) {#item-to-item-equipping-sub-sockets-}

Vissa primära föremål kan ”utrusta” sekundära stödföremål (kallas att sätta i undersockel) för att förstärka sina parametrar. För att sätta i undersockel drar du stödföremålet direkt på det primära föremålet i ditt inventarie i hangaren.

### Kompatibilitetstabell {#compatibility-table}

| Primärt föremål | Godkända undersockelföremål | Resulterande effekt |
| :--- | :--- | :--- |
| **Laser** | Laserförstärkare | Höjer grundskadan och värdena för kritiska träffar, eller drar poäng av målets absorption (Penetration Amp) |
| **Sköld** | Sköldcell | Ökar sköldkapaciteten och laddningstakten |
| **Motor** | Styrraket | Ökar motorns fart och multiplikatorer |
| **Hybridgenerator** | Sköldcell ELLER styrraket | Ökar sköldkapaciteten, laddningstakten eller farten |
| **Drönare** | Laser eller sköld, i var och en av dess platser (en Master Drone har två; en Abyssal Drone har en tredje, bara för ett pansar) | En laser lägger sin skada till din salva; en sköld räknas som en i en kärnplats (100 % av sina grundvärden); ett pansar lägger sitt skrov till ditt skepp |

---

## Ammunitionshantering {#ammo-management}

Laserammunition är en förbrukningsresurs.
- Ammunition staplas i ditt inventarie.
- Du kan byta aktiv laserammunition via snabbfältet i din HUD.
- Ammunition av högre kvalitet ger skademultiplikatorer (t.ex. standard x1, Advanced Plasma x2, Ultra Core x3, Experimental Fusion Core x4; Antimatter-, Dark Matter- och Siphon Battery II-ammunitionen från 0.5.0 kan bara tillverkas och står i listan med den övriga ammunitionen). Siphon Battery gör x1 skada bara mot sköldar och ger den till din egen.

## Hänglås och filter {#padlocks-and-filters}

För musen över en enskild sak och tryck på knappen **hänglås** för att låsa den: den kan då inte säljas, läggas ut på Auktionen eller förbrukas förrän du tar bort hänglåset. Sakerna i en [utrustning](/wiki/03-Mechanics/Loadouts.md) är också låsta, och ett märke på rutan säger varför. En utrustningsuppgradering i Monteringen kan ändå förbruka en del som bara finns i utrustningar: den frågar först och uppdaterar sedan utrustningarna ([så går det till](/wiki/03-Mechanics/Loadouts.md#upgrading-a-piece-in-a-loadout)). Ammunition, raketer och resurser kommer i staplar och kan inte få hänglås. Brickorna **Alla**, **Låsta**, **I en utrustning**, **Hänglås** och **Fria**, menyerna för raritet och smidesnivå, **Jämför** och sparade **Filter** avgränsar listan.
