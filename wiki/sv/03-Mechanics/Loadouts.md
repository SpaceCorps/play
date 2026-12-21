<!-- wiki-i18n source: 845b8be3ae0b697e -->
<!-- wiki-i18n title: Utrustningar -->
# Utrustningar {#loadouts}

En **utrustning** är ett skepp och **allt som är monterat på det**, sparat per sak: lasrar, sköldar, motorer och Adaptiva kärnor med sina förstärkare, celler och thrusters, extrasaker, förmågeplatser, skrovplattor, drönare med sin formation, snabbfältet och smidesnivån och förtrollningarna på varje del. Ammunitionen och raketerna du bär sparas med namn och antal. Tillämpa den så har skeppet samma utrustning och samma värden. Du kan spara **30 utrustningar**, var och en med ett namn på upp till 40 tecken.

**På en minut**

- På sidan **Hangar** sparar fältet **Utrustningar** under skeppsbrädet skeppet du tittar på och tillämpar en sparad.
- En sak i en utrustning är **låst**: den kan inte säljas, läggas ut på Auktionen, ges bort som donator i en sammanslagning i Smidet eller raderas. Det enda som fortfarande får förbruka den är en **utrustningsuppgradering i Monteringen**: den frågar först, och utrustningarna får sedan den uppgraderade delen. Varje enskild sak kan också få ett **hänglås**, som nekar även det.
- **Tillämpa** visar först vad som skulle ändras. Bara en utrustning sitter på ett skepp åt gången.
- I en [Arena](/wiki/03-Mechanics/Arena.md)-match **kopieras** din uppsättning när matchen öppnas, så att inget av den kan förloras.

## Att spara och tillämpa {#saving-and-applying}

- **Spara** behåller skeppet som det är under ett namn du skriver. **C-tangenten** behåller dess två konfigurationer: som standard sparas **Båda**, eller bara **Konfig. 1** eller **Konfig. 2**. Sakerna förblir dina.
- **Tillämpa** öppnar ett blad med det som **sätts på skeppet**, det som **tas av**, det som **stannar i utrustningen**, det som **lämnar ett annat skepp av dina** och det som **saknas**, och bara dess knapp **Tillämpa** ändrar skeppet. På utrustningens eget skepp går varje sak tillbaka till sin plats. På **ett annat skrov** tar de starkaste sakerna som passar platserna och resten stannar i utrustningen: fem lasrar på en Protos med två laserplatser monterar de två bästa, på ett större skepp alla fem. Värdena skiljer sig då från det ursprungliga skeppets.
- **En sak sitter på ett skepp åt gången.** Att tillämpa tar saker från skeppet de satt på, och bladet säger det.
- Att tillämpa följer Hangarens egna regler: en **säker zon** och några sekunder utanför strid ([Hangaren i flykten](/wiki/03-Mechanics/Hangar.md#when-it-is-open)). C-tangentens växling mellan de två konfigurationerna ändras inte av utrustningar.
- **Utseendet** du sparade sätts på igen där det är ditt och passar skeppet.
- **Byt namn**, **Skriv över** (utrustningen innehåller då det skeppet har nu) och **Radera** frågar först. Att radera en utrustning säljer och förlorar ingenting: dess saker låses upp, om inte en annan utrustning eller ett hänglås håller dem.

## Låsta saker {#locked-items}

En sak är **låst** så länge den finns i **någon** utrustning eller sitter under ett **hänglås**. Samma sak kan finnas i flera utrustningar, och den förblir låst tills den lämnat alla. Ett litet märke på dess ruta säger varför: **Hänglås**, **I en utrustning** eller båda. Hänglåsets knapp visas när du för musen över: sätt på eller ta bort. Ammunition, raketer och resurser kommer i staplar och kan inte få hänglås.

Avvisningen är densamma överallt: *Den saken är låst i en utrustning eller med ett hänglås. Lås upp den först.* Den gäller Auktionen, donatorn i en sammanslagning i Smidet, raderingen i Hangaren och varje användning av en del med **hänglås** (en drönares uppgradering inräknad). Nivå upp, trimning, omläggning och reparation i Smidet ändrar en del utan att förbruka den, så de behövde aldrig låset.

Inventariet har **brickor** för att filtrera efter det: **Alla**, **Låsta**, **I en utrustning**, **Hänglås** och **Fria**. Det har också en meny för **raritet**, en meny för **smidesnivå**, **Jämför** (välj två saker för att se dem sida vid sida) och **Filter**, sparade kombinationer av dessa ([Inventarium och utrustning](/wiki/03-Mechanics/Inventory.md)).

### Uppgradera en del som ligger i en utrustning {#upgrading-a-piece-in-a-loadout}

En utrustningsuppgradering i Monteringen ([Modulupgraderingar](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly): en Damage Amp III till en Damage Amp IV, en Starfire-III till en Helios Beam) förbrukar en del och gör en ny. När den valda delen finns i utrustningar **frågar** Monteringen **först** och nämner dem (de fem första, sedan ”och N till”). Säger du ja startar jobbet som vanligt, till samma pris och med samma tid.

- **När du hämtar den** har varje utrustning som höll den gamla delen den nya i stället, på **samma plats** i samma konfiguration, med **samma moduler** (en laser behåller de förstärkare som sparades med den). Den nya delen är låst i dem från det ögonblick den finns.
- **Medan jobbet pågår** har de utrustningarna ingen del på den platsen: när du tillämpar en visas delen som borta. De behåller platsen åt den nya delen, och inget markeras som förlorat.
- **Om du avbryter jobbet** kommer den gamla delen tillbaka och utrustningarna följer den. Ett jobb som fortfarande väntar när wipen kommer avbryts av den på samma sätt.
- **Nekas fortfarande:** en del med **hänglås**, en del som **bärs på ett skepp** (ta av den först: den uppgraderade delen kommer tillbaka lös, och utrustningen sätter på den igen när du tillämpar den) och en laser, sköld, motor eller kärna med moduler som **verkligen är monterade** i den. En laser vars förstärkare bara är sparade i en utrustning kan uppgraderas.

## Styrka {#power}

Varje utrustning visar sin **Styrka**: hur stark uppsättningen är i en strid, beräknad av servern utifrån verklig skada, sköld, skrov och fart med smidesnivåer och förtrollningar. **Din progression räknas också:** pilotfärdigheter, klass, andrepilot, grenar och modulerna i skeppstypens rutnät ändrar de här talen, så samma föremål kan hamna i ett högre intervall hos en pilot som har kommit längre. Skeppssatsen, Flux och förmågor räknas inte med i Styrkan. **Intervallet** (**Tidig**, **Mellan** eller **Sen**) är spannet den hamnar i. Turneringar kan begränsa Styrkeintervallet ([Turneringar](/wiki/03-Mechanics/Tournaments.md#gear-rules)); Tävling har ingen utrustningsgräns.

## Efter en wipe {#after-a-wipe}

Utrustningen, dess namn, skepp, platsupplägg, förmågor, drönare, formation och snabbfält **överlever wipen**; dess **saker följer wipens egna regler** ([Wipen och dina skepp](/wiki/03-Mechanics/Hangar.md#the-wipe-and-your-ships)). Det som saknas visas som **”n saker saknas”**, och kortet **För att ersätta det som saknas** sätter pris på ersättningen i krediter, Thulium och material med din Butiksrabatt (smidesnivåer ingår inte; saknas också skeppet läggs dess pris till).

## Builds

Ett **build** är den delbara formen av en uppsättning (sakernas namn); en utrustning är formen du äger (sak för sak). **Spara som utrustning** på Build-sidan behåller det du äger av ett build, **Utrusta** sätter det på ditt skepp, och **Exportera som build** i utrustningsfältet skriver en utrustning till **Mina builds** ([Builds](/wiki/01-General/Recipe-Book.md)).
