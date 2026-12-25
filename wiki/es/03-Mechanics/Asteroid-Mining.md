<!-- wiki-i18n source: a038c547db7f7f49 -->
<!-- wiki-i18n title: Minería de asteroides -->
# Minería de asteroides {#asteroid-mining}

Los **asteroides** son grandes rocas que están en el plano de vuelo de los sectores de las corporaciones y de los sectores de peligro. Se quedan donde están y nunca disparan. Solo en [`DV-2`](/wiki/03-Mechanics/Deep-Void.md#the-falling-asteroids), en el Deep Void, caen asteroides. Rompe uno con **cohetes** o con **láseres** y estalla en pequeños **fragmentos** de créditos, Thulium y mineral, que recoges como [carga](/wiki/03-Mechanics/Cargo.md). Los cohetes son la herramienta para el trabajo: tus láseres también dañan un asteroide, pero solo con el 5 % de lo que hacen a una nave, y los drones no le hacen nada. Una cosa más rompe asteroides por ti: un P.E.T. **Mole** acoplado ([abajo](#the-mole-pet)).

La minería es un trabajo distinto de la caza, no un sustituto: no da XP, honor ni puntos de clasificación, y los cohetes que disparas cuestan créditos o Thulium. Lo que te da son créditos y Thulium, mineral para la [Forja](/wiki/06-Items/Forge.md) y para fabricar sin combatir, y un trabajo que un [grupo](/wiki/03-Mechanics/Groups.md) puede compartir. Paga bien: según el propio modelo del juego, una hora en los asteroides adecuados con el cohete adecuado rinde entre 2,6 y 6,8 veces la mejor hora de caza de tu nivel, una vez pagados los cohetes. No tiene límite diario: cada fragmento que recoges paga por completo, así que lo que acota tu día son los asteroides que tiene el sector y lo rápido que vuelven a crecer.

![An asteroid of tier 5 selected: the Target window gives its tier, its hull, what it breaks into and the Cluster Chunks (P.E.T. parts) it can leave](../../img/wiki-img/shots/rock-target.jpg)

## Qué es un asteroide {#what-an-asteroid-is}

- **A la altura de las naves.** Un asteroide está en el plano de vuelo, detrás de toda nave, cohete y fragmento que pasa sobre él, y se queda donde está. Es sólido: tu nave no puede entrar en él, los disparos no lo atraviesan y los alienígenas lo rodean (mira el punto siguiente y [Cobertura](#cover)). Cada asteroide se dibuja con sus proporciones reales, así que el Motherlode y el Prism Cluster se alzan altos en lugar de quedar aplastados. Las rocas tenues del fondo del mapa son decorado: no puedes darles y no contienen nada.
- **Sólido.** Los asteroides son sólidos: rómpelos o rodéalos volando. Tu nave no puede entrar en ninguno. Si le ordenas ir a un lugar al otro lado de un asteroide, lo rodea a su propia velocidad, por el lado en que está tu orden; si le ordenas ir a un lugar dentro de uno, vuela hasta allí y se detiene en su borde, de tu lado. El centro de la nave se detiene a un radio de la nave y 4 unidades del borde del asteroide, así que el casco, tal como se dibuja, nunca lo toca, y por un hueco entre dos asteroides solo pasa una nave que cabe. Una nave sobre la que se ha puesto un asteroide sale volando por el camino más corto y no sufre daño por ello. Las cajas y los fragmentos no son naves: flotan donde están.
- **Un tipo y una familia.** Cada asteroide es uno de los tipos de [Los tipos](#the-kinds), y cada tipo pertenece a una familia que dice cómo es. El brillo de un asteroide dice qué hay dentro. Un **anillo sencillo** en el suelo marca un asteroide normal, un **anillo doble** uno blindado y un **anillo discontinuo** uno frágil.
- **En el minimapa.** Cada asteroide del sector es un pequeño hexágono del color de su tipo, hueco hasta que lo golpean y relleno después; los fragmentos son puntos redondos pequeños.
- **La ventana objetivo.** Haz clic en un asteroide para seleccionarlo. El círculo sobre un asteroide seleccionado se queda en él mientras vuelas a su alrededor: un clic en el espacio vacío, o justo al lado del asteroide, solo hace volar tu nave, y Esc o la cruz de la ventana objetivo lo suelta. La ventana muestra su nombre, su familia y su tamaño, su casco, las etiquetas **Blindaje** y **Explosiones**, más o menos cuántos cohetes del que llevas en la mano necesita y más o menos cuántas andanadas de tus láseres, qué deja al romperse en tu mundo y quién ha hecho cuánto del daño. Seleccionar un asteroide no cambia el objetivo de tu nave ni de un alienígena, así que tus láseres conservan su fijación.

## Romper uno {#breaking-one}

1. **Apunta.** Haz clic en el asteroide para seleccionarlo: un cohete guiado (Lancet, Ember) irá entonces hacia él. Sin ningún asteroide seleccionado, un cohete guiado va hacia un asteroide bajo el cursor solo si tampoco tienes seleccionada una nave ni un alienígena, de modo que un cazador que combate junto a un asteroide sigue disparando al alienígena (cuenta un poco más allá de su borde, y también su hexágono en el minimapa). Un cohete recto (Rivet, Scatter) ignora el asteroide que seleccionaste: vuela hacia tu cursor, como hacia cualquier objetivo, y con el cursor sobre el asteroide (su imagen o su anillo en el suelo, sin margen) vuela hacia el centro del asteroide. Un cohete que no tiene un asteroide al que ir es un cohete normal, pero un asteroide en su camino lo detiene igualmente ([Cobertura](#cover)).
2. **Dispara.** Sirve cualquiera de los doce [cohetes](/wiki/06-Items/Rockets.md#the-twelve-rockets) de la tienda, y también el N.U.K.E. Un cohete guiado necesita el asteroide dentro de su alcance de fijación, medido hasta el centro del asteroide, y vuela hacia el centro. Un cohete recto no tiene que comprobar ningún alcance hasta el asteroide: vuela hacia el punto bajo tu cursor y se queda corto, como con cualquier objetivo, si ese punto está más lejos de lo que alcanza su vuelo. Con el cursor sobre el asteroide va hacia el centro, así que da igual en qué punto del asteroide esté el cursor; con el cursor junto al asteroide va hacia ese punto, y solo rompe el asteroide si este se interpone en su camino. El [N.I.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) no puede dañar un asteroide.
3. **Sigue disparando.** Todos los cohetes comparten el mismo temporizador de recarga, y cada cohete cuesta lo que cuesta: el cohete es el precio del trabajo.

- **Un cohete guiado dirigido a un asteroide vuela hacia él.** Pasa junto a todas las naves del camino, y el primer otro asteroide que encuentra lo recibe en su lugar ([Cobertura](#cover)). Un cohete recto es un cohete normal: una nave en su línea recibe el impacto primero, y un asteroide en su línea lo detiene. La explosión de un cohete de área sigue dañando a toda nave a su alcance, como en todas partes; los otros asteroides dentro de ella no sufren nada.
- **Los láseres hacen poco; los drones, nada.** Selecciona el asteroide y haz doble clic en él, o pulsa la tecla de ataque o una ranura de munición: tus láseres le disparan una vez por segundo mientras su centro esté dentro del alcance de tus láseres, y gastan munición como con una nave. Un doble clic siempre dispara al asteroide; la tecla de ataque y las ranuras de munición lo hacen cuando no hay ninguna nave ni alienígena seleccionados. La munición Siphon solo drena escudos, así que no puede dañar un asteroide y esa orden se rechaza.
- **Tu nave se vuelve hacia él.** Mientras tus láseres disparan a un asteroide dentro de su alcance, tu nave se gira hacia él, vuele hacia donde vuele, como hace con un alienígena al que atacas.
- **Daño.** Un cohete resta del casco del asteroide su tirada propia, y la bonificación de cohetes de tu [formación de drones](/wiki/03-Mechanics/Formations.md) cuenta igual que contra una nave (también el +55 % de Ballista); tus láseres, amplificadores, potenciadores y munición no cambian la tirada de un cohete. Una andanada láser quita el 5 % de lo que haría a una nave sin escudo, contando tus amplificadores, potenciadores, munición, golpes críticos y formación. La bonificación va primero: un asteroide **blindado** resta después los puntos de su blindaje en cada impacto, y una explosión de área hace más daño a uno **frágil** de cristal (los números están en Las reglas y Los tipos). Un asteroide no tiene escudo y nunca se cura: una roca que dejaste a medias sigue a medias hasta que alguien la rompe.
- **Cuántos.** Cada tipo está hecho para un cohete, y Los tipos dice más o menos cuántos de él hacen falta para romperlo; la ventana objetivo y la tarjeta que aparece al señalarlo lo dicen para el cohete que llevas en la mano y, a su lado, más o menos cuántas andanadas de tus láseres hacen falta. Un mundo más fuerte significa un casco mayor (Los mundos). Un cohete tuyo en vuelo cuando otro rompe el asteroide sigue como un cohete normal y se pierde.

## Cobertura {#cover}

Un asteroide es cobertura. **El primer asteroide en el camino de un disparo recibe el disparo.** Una andanada láser, un cohete o la explosión de un cohete de área, disparados contra un piloto, un alienígena u otro asteroide, los detiene el primer asteroide en la línea recta del tirador a su objetivo: el objetivo no recibe nada y el asteroide recibe el impacto. Así puedes esconderte detrás de un asteroide, de pilotos y de alienígenas. Una fijación no es un disparo y no se detiene: puedes fijar a un piloto que está detrás de un asteroide, pero tus láseres darán en el asteroide. Una [Energetic Wall](/wiki/06-Items/Extras.md#energetic-wall) detiene los disparos de la misma manera, desde cualquiera de los dos lados.

- **Desde dentro.** Las naves no vuelan hacia el interior de los asteroides: esto solo vale para una nave sobre la que se ha puesto un asteroide, mientras sale volando. Su centro está dentro del asteroide y da a ese asteroide con cada disparo, apunte adonde apunte.
- **Qué se detiene.** Toda andanada láser y todo cohete de un piloto, de un alienígena (las naves de enjambre, los Clan Warden, los Slumbering Void) y de un piloto de corporación, incluido el N.U.K.E. Dos cosas vuelan por encima de los asteroides: el [N.I.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) y los cañones del Dormant Swamp. Habilidades como Venom y el agujero negro no son disparos.
- **Qué recibe el asteroide.** Un cohete le quita lo que quita un cohete; una andanada láser, lo que los láseres quitan a un asteroide: el 5 % de lo que haría a una nave, menos el blindaje del asteroide. Cuenta como daño hecho al asteroide igual que cualquier otro, así que el piloto cuyos disparos lo rompen cobra por ellos ([Quién se queda los fragmentos](#who-gets-the-chunks)). Un alienígena nunca dispara contra un asteroide, y un cohete de alienígena que un asteroide detiene no le quita nada: no hay nadie a quien pagar. La única excepción es la Inert Mass del [Dormant Swamp](/wiki/03-Mechanics/Dormant-Swamp.md): su Dormant Lance daña el asteroide que encuentra con su propio daño, y nadie cobra por ello.
- **La línea.** Un asteroide es el círculo que lo encierra justo tal como se dibuja, y un cohete lo toca unas pocas unidades antes de su borde, como toca a una nave. Un objetivo detrás de un asteroide, o con su centro dentro de uno, queda cubierto; uno justo en su borde, no. Un asteroide al lado de la línea, detrás del objetivo o detrás del tirador no estorba.
- **Se gasta como siempre.** Un disparo que detiene un asteroide cuesta su munición, su cohete y su temporizador, como cualquier disparo.
- **Los alienígenas lo rodean.** Un alienígena nunca vuela contra un asteroide: lo rodea, haga lo que haga, y un alienígena sobre el que se ha puesto un asteroide sale volando de él. Si te escondes detrás de un asteroide, un alienígena que va tras de ti no se queda quieto disparando al asteroide: vuela alrededor hasta un lugar desde el que su línea hacia ti está libre, y dispara desde allí. Mantén el asteroide entre él y tú, y seguirá dando vueltas. El piloto de una compañía hace lo mismo. Tu propia nave rodea el asteroide igual que un alienígena (mira más arriba).

## Qué deja al romperse {#what-a-break-leaves}

No se paga nada cuando un asteroide se rompe. Estalla en escombros y lanza unos cuantos **fragmentos**: pepitas doradas pequeñas para los créditos, cristales lavanda para el Thulium y una piedra áspera para el mineral. Salen a la deriva de los escombros y flotan como cualquier [caja](/wiki/03-Mechanics/Cargo.md): haz clic en una, tu nave vuela hasta ella y la recogida dura su breve canalización, como con cualquier caja ([recoger](/wiki/03-Mechanics/Cargo.md#collecting)). El mineral va a tu inventario del hangar, los créditos y el Thulium a tu cuenta, y un aviso te dice qué has conseguido.

Un asteroide más grande deja más piezas (la columna Fragmentos de dinero de Los tipos: los créditos y el Thulium vienen en tantas piezas, y el mineral en una más). Tras una recogida, tu nave pasa sola al siguiente fragmento de un asteroide cercano que puedas tomar; cualquier orden de movimiento tuya lo detiene.

Una rotura también puede dejar un **Cluster Chunk** entero, en el trozo de mineral del grupo que más daño hizo: un **Regular Cluster Chunk** desde el nivel 1, un **Mythical Cluster Chunk** desde el nivel 3 y un **Legendary Cluster Chunk** desde el nivel 4; la Motherlode los da más a menudo. Las probabilidades están en [Recursos](/wiki/06-Items/Resources.md#regular-cluster-chunk). La suerte no las cambia, tampoco la de un P.E.T. Con una Orvium Reinforced Plate, un chunk se convierte en un [P.E.T.](/wiki/03-Mechanics/Pets.md) en la Cuna del hangar.

## Quién se queda los fragmentos {#who-gets-the-chunks}

Un asteroide es trabajo compartido: cualquier número de pilotos puede golpearlo, con cohetes, con láseres o con los pulsos de un Mole, y los fragmentos van según el daño que hizo cada uno, no según quién dispara primero o último. La línea de daño de la ventana objetivo muestra quién ha hecho cuánto y lo que se hizo antes de que llegaras. Los créditos y el Thulium de una rotura se sortean una vez y se reparten por daño; el mineral se reparte entre los pilotos que más daño hicieron; los hallazgos raros van al que más daño hizo. Un piloto que hizo menos que la parte de Las reglas no recibe nada, y el Registro de juego lo dice. Los fragmentos se colocan para cada piloto pagado. Durante un tiempo solo ese piloto puede tomarlos, no los miembros de su clan; después quedan libres para todos.

## El P.E.T. Mole {#the-mole-pet}

Un **Mole** acoplado (un tipo de [P.E.T.](/wiki/03-Mechanics/Pets.md#the-mole)) trabaja para ti mientras vuelas: cada 3 segundos da un pulso al asteroide más cercano dentro de unas cinco longitudes de nave y media de tu nave, hasta que se rompe, y luego toma el siguiente. Sus pulsos entran en el daño del asteroide a tu nombre, así que una rotura te paga como si la hubieras roto con un cohete: los fragmentos, los hallazgos, la probabilidad de un Cluster Chunk y tu misión de asteroides.

- **Cuánto rompe.** Un Mole en la cima (un Legendary de nivel 20) rompe al menos tantos asteroides por hora como un piloto que les dispara el mejor cohete, Rivet III, y las calidades y niveles inferiores, menos ([la tabla](/wiki/03-Mechanics/Pets.md#how-strong)). No gasta munición ni cohetes. Tus láseres, cohetes, amplificadores, potenciadores, formación y el Daño de tus P.E.T.s no cambian un pulso, y la armadura frena un pulso como frena un cohete.
- **Qué asteroides.** El más cercano a su alcance que ningún otro asteroide ni Energetic Wall cubra. Sirve cualquier asteroide que un cohete podría dañar: también la Motherlode y los restos (Cache Pod, Scrap Hulk, Derelict Hulk, Derelict Cruiser), también un asteroide que otros pilotos han dañado, y los chunks se reparten entonces por daño, como siempre. Los restos que ves flotando al fondo son solo decorado, no asteroides. No trabaja en una zona segura, camuflado, mientras saltas ni mientras tu nave está destruida.
- **Sin límite propio.** Un Mole trabaja cada hora que vuelas, toques las teclas o no (una nave inactiva es un blanco), y ningún límite diario lo detiene, ni propio ni del mundo. Queda lo que acota a todos: los asteroides a su alcance y lo rápido que vuelven a crecer. Sus fragmentos pagan por completo, como los tuyos.
- **Trabajan todos los Moles.** Desde la 0.4.27 trabaja cada Mole de tu Station, cada uno con su dron y su haz, así que más Moles rompen más asteroides mientras haya suficientes a su alcance. Desde la 0.5.0 tus Moles pueden trabajar el mismo asteroide: cada uno toma el más cercano, así que cinco Moles con un solo asteroide a su alcance trabajan todos en él y lo rompen antes. Los pulsos que llegan después del que rompe un asteroide se pierden, así que un asteroide pequeño cuesta algo más de trabajo de Mole de lo que dice su casco.

## Las reglas {#the-rules}

<!-- asteroids-rules:begin -->
<!-- Generated from server/Resources/Asteroids.json (and Rockets.json, Pets.json) by scripts/asteroids-wiki.sh: don't edit by hand. -->

- Un piloto que hizo al menos el 5 % del daño a un asteroide recibe una parte de sus fragmentos, en proporción al daño hecho. Si nadie llega al 5 %, el piloto que más daño hizo se lleva todos.
- Un [grupo](/wiki/03-Mechanics/Groups.md#sharing-kills) cuenta como un solo piloto, y su parte se reparte por nivel entre los compañeros del grupo que están cerca y disparan.
- Durante 30 s, los fragmentos de una rotura solo los puede tomar el piloto para el que se colocaron, no los miembros de su clan. Después, cualquiera en el mapa puede tomarlos. Un fragmento que nadie toma desaparece a los 3 min.
- Un mapa admite como máximo 36 fragmentos, dentro de las 64 cajas que puede tener: los fragmentos nunca expulsan las cajas de los alienígenas, y estas nunca expulsan un fragmento. Cuando el mapa no tiene sitio para un fragmento, se paga de inmediato al piloto para el que era.
- Los créditos y el Thulium se pagan al recoger un fragmento, no al romperse el asteroide. No hay límite diario para lo que se te paga: cada fragmento paga por completo sus créditos y su Thulium, recojas los que recojas en un día.
- La paga es igual para todos: ningún bono Premium, mejora de la tienda de temporada, mejora de clan, Loot Luck ni potenciador cambia los créditos, el Thulium ni los hallazgos. El [Resource Magnet Booster](/wiki/06-Items/Boosters.md) aumenta, al recogerlo, los recursos de un fragmento de mineral, como en cualquier caja.
- El blindaje resta sus puntos de cada impacto, pero al menos el 20 % de un impacto siempre pasa.
- Una explosión de área hace 1,6 veces más daño a un asteroide frágil que a cualquier otro.
- Un asteroide nunca está a menos de 1.550 unidades del borde de un anillo seguro, de 5.000 unidades del centro del agujero negro ni de 600 unidades del borde del mapa, y nunca aparece a menos de 1.200 unidades de un piloto.
- Tras una rotura, un asteroide del mismo tipo vuelve a crecer en otro lugar del mapa pasado el tiempo de la fila del sector, con una variación de ±25 %.
- Motherlode vuelve tras aprox. 1 h, en cualquier sector.

<!-- asteroids-rules:end -->

## Los mundos {#the-worlds}

Cada mundo, Alpha, Beta y Gamma, tiene asteroides propios en los mismos sitios ([Mundos](/wiki/03-Mechanics/Wipe-Timeline.md#worlds-alpha-beta-and-gamma)), así que el asteroide que rompes en tu mundo no está roto en otro. Un mundo mayor significa un casco mayor y una paga mayor.

<!-- asteroids-worlds:begin -->
<!-- Generated from server/Resources/Asteroids.json (and Rockets.json, Pets.json) by scripts/asteroids-wiki.sh: don't edit by hand. -->

| Mundo | Casco | Paga |
| :--- | ---: | ---: |
| **Alpha** | ×1 | ×1 |
| **Beta** | ×1,5 | ×2 |
| **Gamma** | ×2 | ×3 |

Las tablas de abajo dan los números de un asteroide de Alpha. **Casco** es el factor del mundo sobre el casco de cada asteroide y **Paga** su factor sobre los créditos y el Thulium de una rotura; el mineral y los hallazgos raros son iguales en todos los mundos. Los fragmentos pagan por completo: no hay límite diario.

<!-- asteroids-worlds:end -->

## Dónde están {#where-they-are}

Todos los sectores de origen de las tres corporaciones y de los sectores de peligro tienen asteroides, con una mezcla propia: sobre todo los tipos de su anillo, con uno o dos invitados del anillo siguiente o del anterior. Los sectores neutrales, a los que no lleva ningún portal, no tienen ninguno. Los asteroides de los sectores de peligro aparecen desde el día de temporada de la tabla (en Alpha, el día en que se abre el PvP, [Primer Contacto](/wiki/03-Mechanics/Wipe-Timeline.md); en Beta y Gamma, desde el primer día), y los demás desde el primer día. Tras una rotura, un asteroide nuevo del mismo tipo vuelve a crecer pasado el tiempo de la fila del sector. Ningún asteroide queda cerca de un púlsar, que brilla desde el primer día de la temporada; desde el día 11 ninguno queda tampoco cerca de una excavadora gigante ni del centro del Dormant Swamp ([Sectores de peligro](/wiki/01-General/Danger-Sectors.md#where-everything-is)), y una roca que estaba allí cuando empezó el evento 2 desaparece. En Beta y Gamma, el anillo alrededor de una excavadora gigante también se mantiene despejado desde el primer día.

**`DV-2`, en el Deep Void, es distinto.** Allí caen asteroides día y noche desde el norte hacia un agujero negro, y ningún campo se regenera. La mayoría son Cinder grises, que no contienen nada; unos pocos tipos pagan, con el casco y la paga de Gamma para todos. Tu nave no los rodea: uno que la golpea te cuesta casco o escudo y no paga a nadie. Mira [DV-2, Event Horizon](/wiki/03-Mechanics/Deep-Void.md#dv-2-event-horizon).

<!-- asteroids-maps:begin -->
<!-- Generated from server/Resources/Asteroids.json (and Rockets.json, Pets.json) by scripts/asteroids-wiki.sh: don't edit by hand. -->

| Sector | Asteroides | Desde el día | Vuelve | Tipos |
| :--- | ---: | ---: | ---: | :--- |
| `M-1` | 12 | 1 | 2 min | 3 × Pebble, 3 × Cobble, 2 × Glimmer, 2 × Cache Pod, 2 × Ironhide |
| `T-1` | 12 | 1 | 2 min | 3 × Rime, 3 × Cache Pod, 2 × Cobble, 2 × Pebble, 2 × Dark Chondrite |
| `G-1` | 12 | 1 | 2 min | 4 × Glimmer, 2 × Pebble, 2 × Rime, 2 × Cobble, 2 × Nyx Geode |
| `M-2` | 14 | 1 | 3 min | 4 × Ironhide, 3 × Dark Chondrite, 3 × Scrap Hulk, 2 × Vein Rock, 1 × Cobble, 1 × Pebble |
| `T-2` | 14 | 1 | 3 min | 4 × Scrap Hulk, 3 × Dark Chondrite, 3 × Vein Rock, 2 × Nyx Geode, 2 × Rime |
| `G-2` | 14 | 1 | 3 min | 4 × Nyx Geode, 3 × Vein Rock, 3 × Dark Chondrite, 2 × Ironhide, 2 × Glimmer |
| `M-3` | 16 | 1 | 5 min | 3 × Plateback, 3 × Slag Block, 3 × Lode Rock, 3 × Cataclast, 2 × Derelict Hulk, 2 × Cataclysite Mass |
| `T-3` | 16 | 1 | 5 min | 3 × Derelict Hulk, 3 × Slag Block, 3 × Cataclast, 3 × Lode Rock, 2 × Thulium Geode, 2 × Derelict Cruiser |
| `G-3` | 16 | 1 | 5 min | 4 × Cataclast, 3 × Slag Block, 3 × Thulium Geode, 2 × Plateback, 2 × Lode Rock, 2 × Quorvium Boulder |
| `M-4` | 18 | 1 | 5 min | 4 × Anvil, 4 × Cataclysite Mass, 4 × Quorvium Boulder, 2 × Derelict Cruiser, 2 × Vault Rock, 2 × Plateback |
| `T-4` | 18 | 1 | 5 min | 4 × Derelict Cruiser, 4 × Quorvium Boulder, 4 × Cataclysite Mass, 2 × Thulium Cluster, 2 × Vault Rock, 2 × Thulium Geode |
| `G-4` | 18 | 1 | 5 min | 5 × Quorvium Boulder, 3 × Cataclysite Mass, 3 × Anvil, 3 × Lode Rock, 2 × Thulium Cluster, 2 × Vault Rock |
| `DS-1` | 24 | 4 (1 en Beta y Gamma) | 5 min | 8 × Rich Lode, 6 × Prism Cluster, 4 × Ancient Husk, 3 × Star Crystal, 2 × Vault Rock, 1 × Motherlode |
| `DS-2` | 24 | 4 (1 en Beta y Gamma) | 5 min | 7 × Rich Lode, 7 × Ancient Husk, 3 × Star Crystal, 3 × Anvil, 3 × Derelict Cruiser, 1 × Motherlode |
| `DS-3` | 24 | 4 (1 en Beta y Gamma) | 5 min | 9 × Prism Cluster, 5 × Rich Lode, 4 × Star Crystal, 3 × Quorvium Boulder, 2 × Cataclysite Mass, 1 × Motherlode |
| `DS-4` | 24 | 4 (1 en Beta y Gamma) | 5 min | 9 × Rich Lode, 5 × Prism Cluster, 4 × Ancient Husk, 3 × Cataclysite Mass, 2 × Derelict Cruiser, 1 × Motherlode |

<!-- asteroids-maps:end -->

## Los tipos {#the-kinds}

<!-- asteroids-kinds:begin -->
<!-- Generated from server/Resources/Asteroids.json (and Rockets.json, Pets.json) by scripts/asteroids-wiki.sh: don't edit by hand. -->

### Niveles y piezas de P.E.T. {#tiers-and-pet-parts}

El **nivel** de un asteroide es el anillo de sectores al que pertenece su tipo: los niveles 1 a 4 son los sectores x-1 a x-4 de las tres corporaciones y el nivel 5 los sectores de peligro. El nivel sube con el tamaño: cuanto más grande es el asteroide, más alto es su nivel. Aun así, no son lo mismo: la mayoría de los niveles abarcan dos tamaños, que da la tabla. La ventana objetivo y la tarjeta que aparece al señalarlo muestran la familia, el tamaño y el nivel de un asteroide.

El nivel también decide un hallazgo propio: una **pieza de P.E.T.**, un Cluster Chunk que toma la Cuna de [P.E.T.](/wiki/03-Mechanics/Pets.md). La tabla da la probabilidad de que un asteroide roto deje cada calidad (un guion: nunca). Cada calidad se sortea una vez por asteroide roto, el piloto que más daño causó se lleva el chunk entero y la suerte no cambia las probabilidades. La Motherlode tiene probabilidades propias. Selecciona un asteroide y la ventana objetivo enumera las piezas de P.E.T. de su tipo.

| Nivel | Sectores | Tamaño | Tipos | [Regular Cluster Chunk](/wiki/06-Items/Resources.md#regular-cluster-chunk) | [Mythical Cluster Chunk](/wiki/06-Items/Resources.md#mythical-cluster-chunk) | [Legendary Cluster Chunk](/wiki/06-Items/Resources.md#legendary-cluster-chunk) |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: |
| 1 | `x-1` | Diminuto, Pequeño | Pebble, Cobble, Glimmer, Rime, Cache Pod | 0,5 % | – | – |
| 2 | `x-2` | Pequeño, Mediano | Dark Chondrite, Ironhide, Vein Rock, Nyx Geode, Scrap Hulk | 1 % | – | – |
| 3 | `x-3` | Mediano | Slag Block, Plateback, Cataclast, Lode Rock, Derelict Hulk, Thulium Geode | 2,5 % | 0,35 % | – |
| 4 | `x-4` | Mediano, Grande | Quorvium Boulder, Cataclysite Mass, Anvil, Derelict Cruiser, Thulium Cluster, Vault Rock | 5 % | 0,5 % | 0,1 % |
| 5 | Sectores de peligro | Grande | Rich Lode, Prism Cluster, Ancient Husk, Star Crystal | 10 % | 1 % | 0,5 % |
| 5 | Sectores de peligro | Enorme | Motherlode | 20 % | 5 % | 3 % |

Hay 27 tipos de asteroide en 8 familias. **Hecho para** indica el cohete para el que está equilibrado un tipo y más o menos cuántos de él necesita una rotura en Alpha. **Hallazgos** son el mineral y los hallazgos raros que sortea una rotura y que sus fragmentos se reparten: un porcentaje es la probabilidad de esa línea, las demás líneas se encuentran siempre. Los créditos y el Thulium son las cantidades de Alpha de una rotura.

### Piedra {#stone}

Roca normal: sin blindaje y sin punto débil.

| Tipo | Casco | Tamaño | Nivel | Especial | Fragmentos de dinero | Hecho para | Créditos | Thulium | Hallazgos | Se encuentra en |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Pebble** | 11.500 | Diminuto | 1 | – | 1 | Unos 3× [Rivet I](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 9.000–14.850 | 29 %: 3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3 (42 %) | `M-1`, `T-1`, `G-1`, `M-2` |
| **Cobble** | 11.500 | Pequeño | 1 | – | 1 | Unos 3× [Rivet I](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 7.200–12.000 | 28 %: 3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3–6 (87 %) | `M-1`, `T-1`, `G-1`, `M-2` |
| **Dark Chondrite** | 12.000 | Pequeño | 2 | – | 1 | Unos 2× [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 7.050–11.850 | 64 %: 3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3–9 (86 %), [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3 (70 %); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (2 %) | `T-1`, `M-2`, `T-2`, `G-2` |
| **Vein Rock** | 18.000 | Pequeño | 2 | – | 1 | Unos 3× [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 13.350–22.350 | 50 %: 3–9 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3 (83 %), [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3 (34 %); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (2 %) | `M-2`, `T-2`, `G-2` |
| **Slag Block** | 24.000 | Mediano | 3 | – | 2 | Unos 4× [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 18.600–31.050 | 50 %: 3–9 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3 (68 %), [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 3 (89 %); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1,5 %) | `M-3`, `T-3`, `G-3` |
| **Cataclast** | 36.000 | Mediano | 3 | – | 2 | Unos 5× [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 22.350–37.200 | 50 %: 6–15 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 6–12, [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–15; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1,5 %) | `M-3`, `T-3`, `G-3` |
| **Lode Rock** | 52.000 | Mediano | 3 | – | 2 | Unos 7× [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 34.950–58.200 | 50 %: 18–39 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 6–12, [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–18; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1,5 %) | `M-3`, `T-3`, `G-3`, `G-4` |
| **Cataclysite Mass** | 72.000 | Grande | 4 | – | 2 | Unos 7× [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 44.700–74.550 | 50 %: 18–45 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 12–21, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–15 (97 %); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3 %) | `M-3`, `M-4`, `T-4`, `G-4`, `DS-3`, `DS-4` |
| **Rich Lode** | 80.000 | Grande | 5 | – | 3 | Unos 8× [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 61.800–102.900 | 50 %: 39–90 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–18, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–12 (95 %); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (8 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (5 %) | `DS-1`, `DS-2`, `DS-3`, `DS-4` |

### Hielo {#ice}

Roca helada: sin blindaje y sin punto débil.

| Tipo | Casco | Tamaño | Nivel | Especial | Fragmentos de dinero | Hecho para | Créditos | Thulium | Hallazgos | Se encuentra en |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Rime** | 12.000 | Pequeño | 1 | – | 1 | Unos 3× [Rivet I](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 8.250–13.650 | 54 %: 3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3 (97 %) | `T-1`, `G-1`, `T-2` |

### Cristal {#crystal}

Frágil: una explosión de área hace más daño a un asteroide de cristal que un impacto directo.

| Tipo | Casco | Tamaño | Nivel | Especial | Fragmentos de dinero | Hecho para | Créditos | Thulium | Hallazgos | Se encuentra en |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Glimmer** | 12.500 | Diminuto | 1 | Explosiones ×1,6 | 1 | Unos 3× [Rivet I](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 8.550–14.250 | 57 %: 3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3–6 (67 %) | `M-1`, `G-1`, `G-2` |
| **Nyx Geode** | 26.000 | Mediano | 2 | Explosiones ×1,6 | 2 | Unos 4× [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 16.650–27.750 | 50 %: 9–21 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3–15 (89 %), [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3–6 (73 %); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (2 %) | `G-1`, `T-2`, `G-2` |
| **Quorvium Boulder** | 48.000 | Mediano | 4 | Explosiones ×1,6 | 2 | Unos 5× [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 29.850–49.650 | 50 %: 12–30 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–15, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–9 (97 %); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3 %) | `G-3`, `M-4`, `T-4`, `G-4`, `DS-3` |
| **Prism Cluster** | 100.000 | Grande | 5 | Explosiones ×1,6 | 3 | Unos 10× [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 71.550–119.400 | 50 %: 27–60 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 18–33, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 9–15; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (8 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (5 %) | `DS-1`, `DS-3`, `DS-4` |

### Chatarra {#salvage}

Restos y cápsulas: contienen Ship Fragments.

| Tipo | Casco | Tamaño | Nivel | Especial | Fragmentos de dinero | Hecho para | Créditos | Thulium | Hallazgos | Se encuentra en |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Cache Pod** | 14.000 | Diminuto | 1 | – | 1 | Unos 3× [Rivet I](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 9.000–14.850 | 29 %: 3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3 (79 %), [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 3–6 (76 %) | `M-1`, `T-1` |
| **Scrap Hulk** | 20.000 | Pequeño | 2 | – | 1 | Unos 3× [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 12.150–20.400 | 91 %: 3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3–6 (96 %), [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3 (59 %), [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 3–12 (96 %); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (2 %) | `M-2`, `T-2` |
| **Derelict Hulk** | 52.000 | Mediano | 3 | – | 2 | Unos 7× [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 33.150–55.200 | 50 %: 9–18 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3–12 (92 %), [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 6–12, [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 21–39; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1,5 %) | `M-3`, `T-3` |
| **Derelict Cruiser** | 72.000 | Grande | 4 | – | 2 | Unos 7× [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 46.050–76.800 | 50 %: 18–39 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 3–15 (95 %), [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–6 (97 %), [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 15–30; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3 %) | `T-3`, `M-4`, `T-4`, `DS-2`, `DS-4` |

### Hierro {#iron}

Blindado: cada impacto pierde puntos por el blindaje, así que piden cohetes más fuertes de lo que sugiere su casco.

| Tipo | Casco | Tamaño | Nivel | Especial | Fragmentos de dinero | Hecho para | Créditos | Thulium | Hallazgos | Se encuentra en |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Ironhide** | 14.000 | Pequeño | 2 | Blindaje 500 | 1 | Unos 3× [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 13.050–21.750 | 98 %: 3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3 (81 %), [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3 (33 %); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (2 %) | `M-1`, `M-2`, `G-2` |
| **Plateback** | 36.000 | Mediano | 3 | Blindaje 1.500 | 2 | Unos 7× [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 29.700–49.650 | 50 %: 6–18 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3–12 (82 %), [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 3–15 (90 %), [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 18–36; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1,5 %) | `M-3`, `G-3`, `M-4` |
| **Anvil** | 80.000 | Grande | 4 | Blindaje 3.000 | 2 | Unos 11× [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 70.650–117.750 | 50 %: 24–60 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–18, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–12 (89 %), [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 24–48; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3 %) | `M-4`, `G-4`, `DS-2` |

### Tesoro {#treasure}

Los que mejor pagan: cada uno paga más créditos y Thulium que el asteroide medio de su anillo.

| Tipo | Casco | Tamaño | Nivel | Especial | Fragmentos de dinero | Hecho para | Créditos | Thulium | Hallazgos | Se encuentra en |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Thulium Geode** | 66.000 | Mediano | 3 | Explosiones ×1,6 | 2 | Unos 9× [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 42.450–70.800 | 72–168 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3–15 (97 %), [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–15; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1,5 %) | `T-3`, `G-3`, `T-4` |
| **Thulium Cluster** | 100.000 | Grande | 4 | – | 2 | Unos 10× [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 62.100–103.500 | 42–99 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–15, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–12 (81 %); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3 %) | `T-4`, `G-4` |
| **Vault Rock** | 130.000 | Grande | 4 | – | 3 | Unos 13× [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 101.250–168.900 | 50 %: 36–84 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 6–12, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–9 (84 %); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3 %) | `M-4`, `T-4`, `G-4`, `DS-1` |
| **Star Crystal** | 150.000 | Grande | 5 | Explosiones ×1,6 | 3 | Unos 15× [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 109.500–182.550 | 60–141 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 12–24, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 6–12; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (8 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (5 %) | `DS-1`, `DS-2`, `DS-3` |

### Reliquia {#relic}

El caparazón de una nave de enjambre muerta: blindado y rico en hallazgos raros.

| Tipo | Casco | Tamaño | Nivel | Especial | Fragmentos de dinero | Hecho para | Créditos | Thulium | Hallazgos | Se encuentra en |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Ancient Husk** | 120.000 | Grande | 5 | Blindaje 2.000 | 3 | Unos 15× [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 103.950–173.250 | 50 %: 51–117 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 15–30, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 9–15; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (16 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (10 %) | `DS-1`, `DS-2`, `DS-4` |

### Titán {#titan}

El más grande de todos, una roca para un grupo.

| Tipo | Casco | Tamaño | Nivel | Especial | Fragmentos de dinero | Hecho para | Créditos | Thulium | Hallazgos | Se encuentra en |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Motherlode** | 450.000 | Enorme | 5 | – | 3 | Unos 43× [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 348.900–581.400 | 165–381 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 51–96, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 27–48; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (8 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (5 %) | `DS-1`, `DS-2`, `DS-3`, `DS-4` |

<!-- asteroids-kinds:end -->

## Lo que no da {#what-it-does-not-give}

Un asteroide no es una baja. Romperlo no da XP, ni honor, ni recuento de bajas, ni puntos de PvE o PvP, ni clasificación, ni [puntos de reinicio](/wiki/03-Mechanics/Wipe-Timeline.md#earning-wipe-points), ni XP de drones, ni avance en una [misión](/wiki/03-Mechanics/Quests.md), salvo la [misión de asteroides de cada nivel](/wiki/03-Mechanics/Quests.md#levels). Las mejoras de la tienda de temporada tampoco le afectan. Da lo que hay en las tablas: créditos, Thulium y mineral, que la página [Recursos](/wiki/06-Items/Resources.md) lista junto con lo que sueltan los alienígenas.

## Consejos {#tips}

- **Empieza con el cohete para el que está hecho el tipo.** Un cohete más débil también rompe el asteroide, pero hacen falta más cohetes y más del temporizador. Uno más fuerte es más rápido, pero lo que un impacto hace más allá del casco que queda se pierde, y un cohete cuesta lo mismo golpee lo que golpee.
- **Lleva explosiones para el cristal y fuerza para el hierro.** Un Scatter o un Ember es el cohete para un asteroide frágil, y uno blindado pide un cohete más fuerte de lo que sugiere su casco, porque el blindaje resta sus puntos de cada impacto.
- **Deja que tus láseres trabajen entre cohete y cohete.** Disparan una vez por segundo y cuestan munición, no cohetes, pero una andanada hace solo el 5 % de lo que hace a una nave: se suman a los cohetes y no los sustituyen.
- **Ojo a la oferta.** Los fragmentos no tienen límite diario, pero un sector solo tiene cierto número de asteroides y cada uno tarda un rato en volver a crecer; en un sector concurrido cada piloto recibe menos, así que pásate a uno más tranquilo.
- **Rompe los grandes en grupo.** El asteroide Motherlode es una roca para un grupo: un grupo cuenta como un piloto y su parte se reparte por nivel entre los compañeros que están cerca y disparan. Un Mole también lo trabaja, para quien vuela con él.
- **Vigila el sector.** Los asteroides no devuelven los disparos, pero los sectores que los rodean siguen teniendo alienígenas y, en los sectores de peligro, otros pilotos.
- **Aprovéchalos, y ten cuidado.** Un asteroide entre tú y un rival o un alienígena mantiene tus láseres y los suyos lejos unos de otros. Un rival que te dispara por encima del asteroide que estás minando lo daña y cobra por el daño hecho como cualquier otro piloto.
