<!-- wiki-i18n source: bc2ee37a4b3a8b2f -->
<!-- wiki-i18n title: Dormant Swamp -->
# Dormant Swamp

<!-- wiki-search: swamp; dormant swamp; base; turret; turrets; nike turret; laser turret; inert mass; unwakened; the unwakened; slumbering void; void; dormant lance; ds-4; träsk; torn; kanon; kanoner -->

För länge sedan levde en avancerad civilisation mitt i galaxen. Den byggde i lila-svart kristall med lysande violetta ådror, och av ett skäl som ingen känner till föll den samman. **Dormant Swamp** är dess utpost, i det övre vänstra hörnet av `DS-4`. Från säsongsdag 11 rör det på sig: kanoner i mitten skjuter på varje skepp de ser, **Inert Masses** vaktar det, och allra längst in i mitten sover **Unwakened**. Kamouflerad kan du flyga ända fram till Unwakened. Sedan [Deep Void](/wiki/03-Mechanics/Deep-Void.md) öppnades kan kanonerna och Unwakened förstöras, och säsongens första död för Unwakened öppnar i varje värld den världens Threshold. Själva basen kan inte beträdas, bordas eller handlas med.

Träsket är också dit [Dormant-svärmen](/wiki/05-Swarms/Dormant-Swarm.md) kommer från dag 11, och **Slumbering Voids** patrullerar runt det. Samma Voids kommer i vågor till [jättegrävmaskinerna](/wiki/03-Mechanics/Giant-Excavator.md#the-slumbering-voids). Sektorerna finns i [Farosektorer](/wiki/01-General/Danger-Sectors.md).

![Flying in towards the Dormant Swamp: the amber notice ring and, inside it, the red ring of the zone the guns reach](../../img/wiki-img/shots/swamp-rings.jpg)

## I korthet {#at-a-glance}

<!-- swamp-glance:begin -->
<!-- Generated from server/Resources/Excavator.json and DormantSwamp.json (and Rockets.json, Values/ranking-config.json) by scripts/dormant-wiki.sh: don't edit by hand. -->

- **Var**: Det övre vänstra hörnet av `DS-4`: mitten ligger vid 5 000 / 5 000
- **Dyker upp**: Från säsongsdag 11 till wipen
- **Zonen**: 4 300 enheter runt mitten: så långt kanonerna når
- **Varningen**: Ett skepp som korsar ringen 4 800 enheter från mitten får en systemrad
- **Kamouflage**: Ingen kanon ser någonsin ett kamouflerat skepp, eller ett inne i en EMP:s fönster
- **Utomjordingarna**: 5 Inert Masses håller sig inom 2 400 enheter från mitten. Unwakened sover i mitten. 2 Slumbering Voids patrullerar mellan 4 600 och 6 500 enheter från mitten.
- **Dormant-svärmen**: Den dyker upp vid 9 417 / 6 606, 4 700 enheter från mitten och utanför zonen
- **Stenar**: Ingen asteroid ligger inom 4 900 enheter från mitten

<!-- swamp-glance:end -->

## Kanonerna {#the-guns}

Träskets torn skjuter på det **närmaste skepp de kan se** inom sin räckvidd, och på inget annat: zonen är den cirkel som den av dem som når längst når. De är inga skepp, men sedan Deep Void öppnades har vart och ett av dem träffpoäng: klicka på ett torn för att skjuta på det med dina lasrar, och en raket som spricker nära det skadar det också. Ett torns träffpoängsmätare visas bara medan du har det som mål, som en utomjordings. Ett förstört torn exploderar som en utomjording och försvinner från kartan tills Unwakened kommer tillbaka. Deras skott är verkliga, och världen skalar deras skada som den skalar varje utomjordings vapen.

<!-- swamp-guns:begin -->
<!-- Generated from server/Resources/Excavator.json and DormantSwamp.json (and Rockets.json, Values/ranking-config.json) by scripts/dormant-wiki.sh: don't edit by hand. -->

Skada per skott, i varje värld:

| Kanon | Plats | Skjuter var | Räckvidd (enheter) | Alpha | Beta | Gamma |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| [N.I.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets)-torn | 5 000 / 4 400 | 2 s | 3 640 | 75 000 | 112 500 | 150 000 |
| [N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets)-torn | 5 000 / 4 400 | 5 s | 1 080 | 50 000 | 75 000 | 100 000 |
| Laserkanon × 2 | 3 600 / 5 200; 6 400 / 5 200 | 1 s | 2 500 | 45 000–55 000 | 67 500–82 500 | 90 000–110 000 |

- En raket avfyras från 82 % av den räckvidd som samma raket har i en pilots händer, så att den når fram; ett lasertorn skjuter en gång i sekunden, och dess skada slumpas inom det visade intervallet.
- En N.I.K.E. har 35 % sköldgenomträngning, som dras av från en sköldabsorption.
- Tornets N.I.K.E. flyger 25 % snabbare och 2× så långt som din: 1 250 enheter i sekunden, 8 910 enheter totalt, så ett skepp som flyr från den förföljs långt.
- En N.U.K.E. exploderar över en radie på 1 013 enheter, hårdast i mitten.
- Tornets N.U.K.E. flyger 25 % snabbare och 2× så långt som din: 375 enheter i sekunden, 2 640 enheter totalt, så ett skepp som flyr från den förföljs långt.

<!-- swamp-guns:end -->

- **Utanför zonen skjuter ingenting,** och inne i den förstörs ett skepp på sekunder: ju närmare mitten det kommer, desto fler kanoner tillkommer, och inte ens den bäst skyddade Wraith håller. En raket som redan är i luften flyger däremot vidare, och tornets raketer flyger snabbare och längre än dina: att fly rakt ifrån en skakar inte av den.
- **Kamouflage tar dig in.** Inget torn ser någonsin ett kamouflerat skepp, eller ett inne i en EMP:s fönster, på något avstånd. En explosion riktad mot ett synligt skepp som brister bredvid ett kamouflerat skadar det ändå och avslutar dess kamouflage.
- **De skjuter bara på piloter,** aldrig på utomjordingar, koncernpiloter eller svärmen, och skyddet hos ett skepp som nyss kommit tillbaka efter en förstörelse gäller också mot dem.
- **Varningsringen.** Ett skepp som korsar ringen utanför zonen får en systemrad: tornen skjuter på varje skepp de ser, och något sover i mitten. Det varnas igen först när det har lämnat ringen och kommit tillbaka.
- **Att ta sig ut.** Om du förstörs där kan du inte återvända på platsen (en farosektor erbjuder bara basen och närmaste portal), och loggar du in inne i zonen placeras du utanför. En kurs du klickar böjs runt zonen, och ett meddelande varnar när platsen du klickar på ligger innanför.

## Utomjordingarna {#the-aliens}

Tre utomjordingar från den försvunna civilisationen lever här, var och en med egna siffror. De betalas som en svärms boss: **efter den skada som gjorts**, till varje pilot som gjort minst den andel som anges i [Svärmar](/wiki/05-Swarms/Swarms.md#the-rules-of-every-swarm), och lådan går till piloten som gjorde mest skada. Deras nedskjutningar räknas till dina PvE-poäng för grad som en svärmskepps, i proportion till betalningen ([Grader](/wiki/03-Mechanics/Ranks.md#how-you-earn-pve-points)). Var och ens sköld tar upp {{guide:vitals.absorbance@Slumbering Void;Inert Mass;The Unwakened}} av varje träff så länge den håller ([Sköldar](/wiki/03-Mechanics/Shields.md)).

- **Slumbering Void.** Den smäckra jägaren, den snabbaste utomjordingen i spelet (snabbare än en Storm med Afterburner III). Några patrullerar alltid träskets omgivning, och andra kommer i vågor till grävmaskinerna. Den är aggressiv, jagar den närmaste pilot den kan se och ser aldrig ett kamouflerat skepp.
- **Inert Mass.** Ett dött vrak med violetta sprickor, stort som en liten station. De håller sig inom ett fast avstånd från träskets mitt och lämnar det inte just nu. Den skjuter **Dormant Lances**: styrda raketer med mycket lång räckvidd som följer ett skepp tills det kamouflerar sig, öppnar ett EMP-fönster, går in i en säker ring, hoppar eller dör. Den är snabbare än varje skepp, så bara de avbrotten hjälper. En asteroid i vägen för en Dormant Lance stoppar den, och Lance skadar asteroiden med sin egen skada (ingen får betalt för det); en sten ger alltså bara skydd mot en Inert Mass i några träffar.
- **Unwakened.** En monolit som sover i träskets mitt, det största på någon karta, så långsam att den aldrig hinner ikapp ett skepp. Varje skepp inom dess aura brinner, **kamouflerat eller inte**, och den **skjuter tillbaka**: en pilot som har skjutit på den eller på en av dess kanoner får en lasersalva i sekunden (var och en slumpad mellan 80 och 100 % av dess salva: Alpha {{guide:vitals.dps@The Unwakened}}, Beta {{guide:vitals.dps*1.5@The Unwakened}}, Gamma {{guide:vitals.dps*2@The Unwakened}}) så länge han är inom {{guide:vitals.aggro@The Unwakened}} enheter, till tio sekunder efter sitt sista skott. Den skjuter inte på någon annan, och aldrig på ett kamouflerat skepp. Sedan [Deep Void](/wiki/03-Mechanics/Deep-Void.md) öppnades kan den förstöras: den betalar efter skadan man gjort, kommer tillbaka cirka en dag efter sin död, och säsongens första döda i varje värld öppnar den världens Threshold. En pilots **Strålningsteknik** sänker bränningen till 0,40 av den på nivå 100.

<!-- swamp-members:begin -->
<!-- Generated from server/Resources/Excavator.json and DormantSwamp.json (and Rockets.json, Values/ranking-config.json) by scripts/dormant-wiki.sh: don't edit by hand. -->

### Slumbering Void

2 Slumbering Voids patrullerar mellan 4 600 och 6 500 enheter från träskets mitt; en som förstörs kommer tillbaka {{guide:vitals.respawn@Slumbering Void}} senare. En grävmaskins vågor för med sig fler av samma utomjording.

| | Alpha | Beta | Gamma |
| :--- | ---: | ---: | ---: |
| Skrov | {{guide:vitals.hull@Slumbering Void}} | {{guide:vitals.hull*1.5@Slumbering Void}} | {{guide:vitals.hull*2@Slumbering Void}} |
| Sköld | {{guide:vitals.shield@Slumbering Void}} | {{guide:vitals.shield*1.5@Slumbering Void}} | {{guide:vitals.shield*2@Slumbering Void}} |
| Sköldabsorption | {{guide:vitals.absorbance@Slumbering Void}} | {{guide:vitals.absorbance@Slumbering Void}} | {{guide:vitals.absorbance@Slumbering Void}} |
| Laserskada (en salva per sekund) | {{guide:vitals.dps@Slumbering Void}} | {{guide:vitals.dps*1.5@Slumbering Void}} | {{guide:vitals.dps*2@Slumbering Void}} |
| Hastighet | {{guide:vitals.speed@Slumbering Void}} | {{guide:vitals.speed@Slumbering Void}} | {{guide:vitals.speed@Slumbering Void}} |
| Laserräckvidd | 800 | 800 | 800 |
| Aggroradie | {{guide:vitals.aggro@Slumbering Void}} | {{guide:vitals.aggro@Slumbering Void}} | {{guide:vitals.aggro@Slumbering Void}} |
| Krediter | {{guide:spoils.pay.credits@Slumbering Void}} | {{guide:spoils.pay.credits*2@Slumbering Void}} | {{guide:spoils.pay.credits*3@Slumbering Void}} |
| Thulium | {{guide:spoils.pay.thulium@Slumbering Void}} | {{guide:spoils.pay.thulium*2@Slumbering Void}} | {{guide:spoils.pay.thulium*3@Slumbering Void}} |
| Erfarenhet (XP) | {{guide:spoils.pay.experience@Slumbering Void}} | {{guide:spoils.pay.experience*2@Slumbering Void}} | {{guide:spoils.pay.experience*3@Slumbering Void}} |
| Heder | {{guide:spoils.pay.honor@Slumbering Void}} | {{guide:spoils.pay.honor*2@Slumbering Void}} | {{guide:spoils.pay.honor*3@Slumbering Void}} |
| PvE-poäng per nedskjutning | 10 | 10 | 10 |

**Byte**: en låda, för piloten som gjorde mest skada.

| Föremål |
| :--- |
| {{guide:spoils.box@Slumbering Void}} |

### Inert Mass

5 Inert Masses står inom 2 400 enheter från mitten; en som förstörs kommer tillbaka {{guide:vitals.respawn@Inert Mass}} senare. Skjuter var 6 s en styrd [Dormant Lance](/wiki/06-Items/Rockets.md#the-craft-only-rockets) mot det närmaste skepp den kan se: hastighet 750, flygsträcka 5 250 enheter, 40 % penetration.

| | Alpha | Beta | Gamma |
| :--- | ---: | ---: | ---: |
| Skrov | {{guide:vitals.hull@Inert Mass}} | {{guide:vitals.hull*1.5@Inert Mass}} | {{guide:vitals.hull*2@Inert Mass}} |
| Sköld | {{guide:vitals.shield@Inert Mass}} | {{guide:vitals.shield*1.5@Inert Mass}} | {{guide:vitals.shield*2@Inert Mass}} |
| Sköldabsorption | {{guide:vitals.absorbance@Inert Mass}} | {{guide:vitals.absorbance@Inert Mass}} | {{guide:vitals.absorbance@Inert Mass}} |
| Skada per Dormant Lance | {{guide:behaviour.ability:rocket.damageMin@Inert Mass}}–{{guide:behaviour.ability:rocket.damage@Inert Mass}} | {{guide:behaviour.ability:rocket.damageMin*1.5@Inert Mass}}–{{guide:behaviour.ability:rocket.damage*1.5@Inert Mass}} | {{guide:behaviour.ability:rocket.damageMin*2@Inert Mass}}–{{guide:behaviour.ability:rocket.damage*2@Inert Mass}} |
| Hastighet | {{guide:vitals.speed@Inert Mass}} | {{guide:vitals.speed@Inert Mass}} | {{guide:vitals.speed@Inert Mass}} |
| Raketräckvidd | 5 000 | 5 000 | 5 000 |
| Aggroradie | {{guide:vitals.aggro@Inert Mass}} | {{guide:vitals.aggro@Inert Mass}} | {{guide:vitals.aggro@Inert Mass}} |
| Krediter | {{guide:spoils.pay.credits@Inert Mass}} | {{guide:spoils.pay.credits*2@Inert Mass}} | {{guide:spoils.pay.credits*3@Inert Mass}} |
| Thulium | {{guide:spoils.pay.thulium@Inert Mass}} | {{guide:spoils.pay.thulium*2@Inert Mass}} | {{guide:spoils.pay.thulium*3@Inert Mass}} |
| Erfarenhet (XP) | {{guide:spoils.pay.experience@Inert Mass}} | {{guide:spoils.pay.experience*2@Inert Mass}} | {{guide:spoils.pay.experience*3@Inert Mass}} |
| Heder | {{guide:spoils.pay.honor@Inert Mass}} | {{guide:spoils.pay.honor*2@Inert Mass}} | {{guide:spoils.pay.honor*3@Inert Mass}} |
| PvE-poäng per nedskjutning | 15 | 15 | 15 |

**Byte**: en låda, för piloten som gjorde mest skada.

| Föremål |
| :--- |
| {{guide:spoils.box@Inert Mass}} |

### The Unwakened

Det finns en, i träskets mitt och ingen annanstans; den kommer tillbaka {{guide:vitals.respawn@The Unwakened}} efter att den förstörts. Sedan Deep Void öppnades kan den förstöras, och den betalar efter skadan man gjort, som de andra utomjordingarna här.

| | Alpha | Beta | Gamma |
| :--- | ---: | ---: | ---: |
| Skrov | {{guide:vitals.hull@The Unwakened}} | {{guide:vitals.hull*1.5@The Unwakened}} | {{guide:vitals.hull*2@The Unwakened}} |
| Sköld | {{guide:vitals.shield@The Unwakened}} | {{guide:vitals.shield*1.5@The Unwakened}} | {{guide:vitals.shield*2@The Unwakened}} |
| Sköldabsorption | {{guide:vitals.absorbance@The Unwakened}} | {{guide:vitals.absorbance@The Unwakened}} | {{guide:vitals.absorbance@The Unwakened}} |
| Auraskada per sekund, på varje skepp inuti | {{guide:behaviour.ability:aura.damagePerSecond@The Unwakened}} | {{guide:behaviour.ability:aura.damagePerSecond*1.5@The Unwakened}} | {{guide:behaviour.ability:aura.damagePerSecond*2@The Unwakened}} |
| Auraradie | 700 | 700 | 700 |
| Hastighet | {{guide:vitals.speed@The Unwakened}} | {{guide:vitals.speed@The Unwakened}} | {{guide:vitals.speed@The Unwakened}} |
| Aggroradie | {{guide:vitals.aggro@The Unwakened}} | {{guide:vitals.aggro@The Unwakened}} | {{guide:vitals.aggro@The Unwakened}} |
| Krediter | {{guide:spoils.pay.credits@The Unwakened}} | {{guide:spoils.pay.credits*2@The Unwakened}} | {{guide:spoils.pay.credits*3@The Unwakened}} |
| Thulium | {{guide:spoils.pay.thulium@The Unwakened}} | {{guide:spoils.pay.thulium*2@The Unwakened}} | {{guide:spoils.pay.thulium*3@The Unwakened}} |
| Erfarenhet (XP) | {{guide:spoils.pay.experience@The Unwakened}} | {{guide:spoils.pay.experience*2@The Unwakened}} | {{guide:spoils.pay.experience*3@The Unwakened}} |
| Heder | {{guide:spoils.pay.honor@The Unwakened}} | {{guide:spoils.pay.honor*2@The Unwakened}} | {{guide:spoils.pay.honor*3@The Unwakened}} |
| PvE-poäng per nedskjutning | 112 | 112 | 112 |

**Byte**: en låda, för piloten som gjorde mest skada.

| Föremål |
| :--- |
| {{guide:spoils.box@The Unwakened}} |

<!-- swamp-members:end -->

## Med Deep Void {#with-the-deep-void}

Vad Deep Void ändrade här, i korthet:

- **Unwakened kan förstöras.** Den är inte längre osårbar: den betalar efter skadan man gjort, som de andra utomjordingarna här, och kommer tillbaka cirka en dag efter sin död. Den skjuter tillbaka på en pilot som skjuter på den eller på en av dess kanoner.
- **Kanonerna kan förstöras.** Var och en av de tre kanonerna (raketkanonen, som skjuter både N.I.K.E. och N.U.K.E., och de två laserkanonerna) har träffpoäng nu, och lasrar och raketer skadar dem. En kanons träffpoängsmätare visas bara medan du har den som mål; en förstörd kanon exploderar och förblir förstörd tills Unwakened kommer tillbaka.
- **Första döda öppnar Threshold.** I varje värld öppnar säsongens första döda av Unwakened den världens Threshold i det motsatta hörnet av `DS-4`, där [Deep Void](/wiki/03-Mechanics/Deep-Void.md) börjar.

## Vad du kan göra här {#what-to-do-here}

- **Första döda öppnar vägen.** Säsongens första död för Unwakened öppnar världens Threshold och med den vägen in i [Deep Void](/wiki/03-Mechanics/Deep-Void.md); inne i zonen förstör kanonerna ett skepp på några sekunder. Utanför zonen är de patrullerande Voids, i en ring runt zonen, träskets första linje och platsen där en grupp kan slåss utan kanonerna.
- **Bekämpa Voids med penetration.** En Voids stora sköld tar upp {{guide:vitals.absorbance@Slumbering Void;Inert Mass;The Unwakened}} av en träff och betyder nästan ingenting: skrovet bakom är litet. Ju mer sköldpenetration dina lasrar har, desto förr faller den ([Lasrar och ammunition](/wiki/06-Items/Lasers.md)).
- **Håll dig undan Lances.** En Inert Mass ser långt och en Lance går inte att köra ifrån: bryt dess grepp med kamouflage, en EMP, en säker ring eller ett hopp, eller lämna dess räckvidd. En Mass är en lång strid även för en stor grupp av de starkaste skeppen.
- **Dormant-svärmen** dyker nu upp strax utanför zonen, så en grupp kan vänta på den utan kanonerna. Se [Dormant-svärm](/wiki/05-Swarms/Dormant-Swarm.md).

## Läs mer {#where-to-read-more}

- [Farosektorer](/wiki/01-General/Danger-Sectors.md): vad som förändrades på dag 11.
- [Jättegrävmaskin](/wiki/03-Mechanics/Giant-Excavator.md): vågorna av Slumbering Voids och det de vaktar.
- [Svärmar](/wiki/05-Swarms/Swarms.md) och [Dormant-svärm](/wiki/05-Swarms/Dormant-Swarm.md): så betalar en bossnedskjutning.
- [Raketer](/wiki/06-Items/Rockets.md#the-craft-only-rockets): N.I.K.E. och N.U.K.E. som tornet skjuter.
- [Svart hål](/wiki/03-Mechanics/Black-Hole.md): `DS-4`:s andra fara.
- [Last](/wiki/03-Mechanics/Cargo.md): lådorna som utomjordingarna tappar.
