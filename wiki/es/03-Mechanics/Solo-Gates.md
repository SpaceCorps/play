<!-- wiki-i18n source: 74bb4fdfd85c5479 -->
<!-- wiki-i18n title: Puertas en solitario -->
# Puertas en solitario {#solo-gates}

<!-- wiki-search: solo gates; solo gate; gate; gates; galaxy gates; rift; rifts; alpha rift; beta breach; gamma foundry; delta siege; omega vault; chrono gate; chrono-gate; materializer; energy materializer; scan; spin; gate part; gate parts; guarantee; pity; consolation; wave; waves; nuke wave; skip; boss; lives; resume; abandon; speedrun; no death; challenge; achievement; thulium cap; davidski's nightmare; nightmare; evil davidski; angry davidski; evil ships; golden ships; puertas en solitario; puerta en solitario; puertas galácticas; pieza; piezas; materializador de energía; giro; garantía; oleada; oleadas; vidas; reanudar; abandonar; sin morir; desafío; logro; límite de thulium; naves evil; naves doradas; davidski furioso -->

Las **puertas en solitario** son cinco puertas de las Puertas Galácticas que pilotas solo: **Alpha Rift**, **Beta Breach**, **Gamma Foundry**, **Delta Siege** y **Omega Vault**. Cada una es una arena vacía propia donde oleadas de alienígenas llegan una tras otra y un jefe espera al final. **Davidski's Nightmare** es una sexta puerta, aparte de esas cinco: sus oleadas no son de alienígenas sino de **naves Evil**, naves del juego que vuelan contra ti, y es la puerta más cara de construir. Construyes una puerta con sus **piezas**, que encuentras girando el Materializador de Energía con Thulium, y una victoria paga Credits, Thulium, experiencia, honor, mineral, placas y munición.

Una puerta en solitario no es una [mazmorra de clan](/wiki/03-Mechanics/Dungeons.md). Una mazmorra es un laberinto que un clan abre para un grupo, con un Señor de la guerra al final; una puerta en solitario es una arena en la que solo estás tú, y nadie más puede entrar contigo. Las dos tienen reglas, pagos y límites separados. La página de las Puertas Galácticas también tiene el **Chrono-Gate**, que no es un lugar al que volar sino la puerta que abre tu [Alijo de Transporte](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-) para el reinicio: sus piezas se encuentran con los mismos giros.

## De un vistazo {#at-a-glance}

<!-- solo-glance:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

- **Puertas**: 7: el Chrono-Gate y 6 puertas en solitario, Alpha Rift, Beta Breach, Gamma Foundry, Delta Siege, Omega Vault y Davidski's Nightmare
- **Giro**: 100 Thulium por giro, y 1, 5, 10, 100 o 1.000 giros a la vez
- **Probabilidad de una pieza**: 13 % por giro, en la categoría que gires. La pieza pertenece a una de las puertas de esa categoría, todas igual de probables: el Chrono-Gate solo se lleva todo, Alpha Rift, Beta Breach y Gamma Foundry se llevan el 4,33 % cada una, y Delta Siege y Omega Vault se llevan el 6,5 % cada una. Cuando el Chrono-Gate está completo, ya no queda nada que girar en su categoría
- **Garantía**: Tras 24 giros seguidos sin pieza la probabilidad sube con cada giro, y tras 47 el siguiente giro encuentra una siempre. Una pieza de cualquier puerta reinicia la cuenta
- **Vidas**: 3 por intento; cada muerte cuesta una
- **Cuenta atrás**: 5 s antes de cada oleada, también la primera y la del jefe. Una oleada no tiene temporizador, ni la partida tampoco
- **Arena**: Espacio abierto de 8.000 × 6.000 unidades sin rocas, y estás solo en él. Un mundo tiene 16 de ellos, y cuando todos están ocupados no puedes entrar
- **Alienígenas a la vez**: Como mucho 60 de una oleada están vivos a la vez, y 250 en una oleada opcional. El resto espera hueco
- **Jefes**: Un jefe no puede ser herido durante 3 s cuando cambia de fase
- **Límite de Thulium**: Una puerta devuelve como máximo el 50 % del Thulium que gastaste en giros. El resto se recorta, y el resultado dice cuánto

<!-- solo-glance:end -->

## Encontrar piezas de puerta {#finding-gate-parts}

Abre la página de las **Puertas Galácticas** y gira el Materializador de Energía. Cada giro se paga en Thulium y encuentra como mucho una pieza. Elige primero una **categoría**: el **Chrono-Gate**, **Alpha–Gamma** (Alpha Rift, Beta Breach y Gamma Foundry), **Delta–Omega** (Delta Siege y Omega Vault) o **Davidski's Nightmare**, que tiene una categoría propia. La probabilidad de una pieza es la misma en todas las categorías, y la pieza pertenece a una de las puertas de la categoría elegida, todas igual de probables. Necesitas un número de piezas de una puerta para construirla, y las piezas son tuyas hasta que las usas. Un giro que no encuentra pieza no se pierde: paga un premio ([más abajo](#a-spin-without-a-part)). Cada giro se cobra. Cuando el Chrono-Gate está completo su entrada queda cerrada, porque ya no queda nada por encontrar en él, y las otras dos categorías mantienen su probabilidad, así que una pieza de una puerta en solitario cuesta lo mismo con él o sin él.

La tabla da el coste de cada puerta en piezas y lo que cuestan de media **con la garantía** cuando giras la categoría en la que está la puerta (un giro es una lotería, así que un piloto afortunado paga menos y uno desafortunado más, hasta la racha de giros más larga que permite la garantía).

<!-- solo-parts:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Puerta | Piezas para completarla | Probabilidad de una pieza por giro | Giros de media | Thulium de media |
| :--- | ---: | ---: | ---: | ---: |
| **Chrono-Gate** | 13 | 13 % | 99 | 9.851 |
| **Alpha Rift** | 14 | 4,33 % | 318 | 31.825 |
| **Beta Breach** | 33 | 4,33 % | 750 | 75.016 |
| **Gamma Foundry** | 68 | 4,33 % | 1.546 | 154.579 |
| **Delta Siege** | 96 | 6,5 % | 1.455 | 145.486 |
| **Omega Vault** | 119 | 6,5 % | 1.803 | 180.343 |
| **Davidski's Nightmare** | 238 | 13 % | 1.803 | 180.343 |

<!-- solo-parts:end -->

Las piezas del Chrono-Gate vuelven a cero en el reinicio, y las encuentras de nuevo cada temporada. **Las piezas de las puertas en solitario se quedan**, y también la cuenta de la garantía y el registro de lo que gastaste en giros y de lo que las puertas devolvieron; el reinicio no se lleva nada de eso ([Puertas y el reinicio](#gates-and-the-wipe)).

### Un giro sin pieza {#a-spin-without-a-part}

La mayoría de los giros no encuentran pieza. Cada uno de ellos paga un premio, elegido según las probabilidades de abajo: munición láser del segundo multiplicador o mejor, un lote de cohetes del segundo o tercer nivel y, de vez en cuando, un [objeto especial](/wiki/06-Items/Special-Items.md) o un [contenedor](/wiki/06-Items/Containers.md). Un premio que no se puede dar (por ejemplo, porque los objetos especiales o los contenedores están desactivados) se convierte en un lote de munición o de cohetes con la misma tirada, así que un giro nunca paga menos que su tabla. El premio vale claramente menos de lo que cuesta el giro: las puertas son un sumidero de Thulium.

<!-- solo-prizes:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Premio | Probabilidad por giro |
| :--- | ---: |
| Un contenedor: Chroma Archive | 0,01 % |
| Un objeto especial: Magic Hammer | 0,2 % |
| Un objeto especial: Schematics | 0,2 % |
| Un objeto especial: Philosopher's Stone | 0,2 % |
| Un objeto especial: Forger's Seal | 0,2 % |
| Un objeto especial: Workforce Contract | 0,2 % |
| Un objeto especial: Tinkerer's Badge | 0,1 % |
| Munición láser: Advanced Plasma ×75 | 12,88 % |
| Munición láser: Antimatter Battery I ×62 | 8,59 % |
| Munición láser: Ultra Core ×40 | 8,59 % |
| Munición láser: Antimatter Battery II ×29 | 4,29 % |
| Munición láser: Dark Matter Ammo I ×31 | 4,29 % |
| Munición láser: Experimental Fusion Core ×17 | 2,15 % |
| Munición láser: Dark Matter Ammo II ×17 | 2,15 % |
| Cohetes: Lancet II ×4 | 8,59 % |
| Cohetes: Rivet II ×4 | 8,59 % |
| Cohetes: Ember II ×4 | 8,59 % |
| Cohetes: Scatter II ×4 | 8,59 % |
| Cohetes: Lancet III ×1 | 2,15 % |
| Cohetes: Rivet III ×1 | 2,15 % |
| Cohetes: Ember III ×1 | 2,15 % |
| Cohetes: Scatter III ×1 | 2,15 % |

<!-- solo-prizes:end -->

## Entrar {#going-in}

**Construyes** una puerta en la página de las Puertas Galácticas y **saltas** dentro por su portal. Construir se hace desde la estación, con la nave atracada, y también en vuelo: la **ventana de las Puertas Galácticas**, que abre el botón de las puertas de la barra de herramientas, gira, construye y elige el destino como la página. Hace falta:

- las piezas de la puerta: se toman **una sola vez, al construirla**, y una construcción rechazada no quita nada;
- la puerta misma sin construir todavía: puedes tener **todas** las puertas construidas a la vez, con un portal para cada una, y juegas una a la vez; una puerta ya construida se vuelve a entrar por su portal o se abandona antes de que la construyas de nuevo;
- el servidor principal (una puerta se construye solo en el servidor principal: en un servidor regional vuelves primero a la base).

La puerta construida está en tu **sector base** (`M-1`, `T-1` o `G-1`, según tu corporación) como un portal con su nombre, y la página de las Puertas Galácticas dice dónde está. **Pulsa Jugar, vuela hasta el portal y salta** por él como por cualquier portal. Tiene que haber una grieta libre en tu mundo cuando entres: cada mundo tiene un número de ellas, y cuando todas están ocupadas esperas. Solo ves **tus propias** puertas: los portales de las puertas de otros pilotos en el mismo sector no se te muestran. Puedes tener **las cinco puertas construidas a la vez**, cada una con su propio portal, y juegas una a la vez: **mientras estás en una arena no hay ninguno de tus portales**, y vuelven cuando sales.

**En los servidores regionales (Singapore, US East).** Una puerta construida también se juega allí. Su portal está en tu sector base en un servidor regional igual que en el servidor principal, y se te avisa al llegar. **Salta por él y entras en una arena de ese servidor**, con su latencia en lugar de la del servidor principal. Un servidor regional tiene solo **dos arenas en cada mundo**, frente a muchas más en el servidor principal: cuando ambas están ocupadas esperas, como esperas una grieta libre en el servidor principal. El servidor principal sigue siendo el único lugar que guarda tu partida, tus piezas y tu pago: el pago llega a tu cartera cuando el servidor principal ha contado la partida, unos segundos después de que termine, y la **cartera de tu ventana de vuelo se pone al día cuando atracas**. No entras en tu siguiente partida hasta que la última se haya contado. Una partida que dejas en la arena se retoma por el portal; si quieres abandonarla, lo haces en la arena o en la estación. Si la arena de un servidor regional está desactivada, su portal te lleva de vuelta al servidor principal, donde entras en tu puerta como se explica arriba. Qué más funciona en un servidor regional está en [Servidores](/wiki/03-Mechanics/Servers.md).

Aterrizas en medio de una arena vacía, solo. Nadie puede atacarte en ella, y la Jump CPU y la Base CPU no funcionan.

## Cómo transcurre una partida {#how-a-run-goes}

1. **Antes de cada oleada hay una cuenta atrás**, también antes de la primera y antes de la del jefe. Una oleada no tiene temporizador, ni la partida tampoco: dura lo que necesites.
2. **Una oleada** aparece en un anillo a tu alrededor y vuela hacia ti, al ritmo de la puerta. Solo viven a la vez tantos de ella, y el resto espera hueco. Termina cuando muere su último alienígena.
3. **Tu progreso se guarda después de cada oleada.** Si te vas, una oleada que estaba en curso empieza de nuevo entera cuando vuelves.
4. **Una oleada opcional** es una oleada enorme de Seeker, y Delta Siege y Omega Vault tienen una cada una. Durante su cuenta atrás puedes saltarla: entonces cuenta como hecha y **no paga nada**. Si la combates, sus bajas pagan como las de cualquier oleada.
5. **La última oleada es el jefe.** Cambia de fase a medida que cae su casco, y no se le puede herir un instante en cada cambio. Cuando el jefe muere, la partida está ganada y la victoria se paga al instante.

**Vidas.** Una muerte cuesta una vida y te envía a tu base como cualquier otra muerte; la partida te espera, sin reloj en marcha. Mientras la partida está abierta y estás fuera de la arena, **el portal de cada puerta que construiste está en tu sector base**, y un salto por uno de ellos te devuelve a la oleada guardada con las vidas que te quedan, como **Reanudar**; no pide piezas nuevas. Cuando se acaba tu última vida, el intento termina pero la partida sigue abierta en la última oleada superada, y volver a entrar te devuelve las vidas. **Salir**, cerrar la sesión o cambiar de mundo pausa la partida sin costar una vida. Un reinicio del servidor también mantiene tu partida abierta. **Abandonar** deja la partida: sus piezas se pierden, y los alienígenas que mataste se pagan tal como están. **Reanudar** solo funciona desde una nave en vuelo: tras una muerte, su botón en la pantalla de resultados espera, con una línea que dice por qué, hasta que hayas reaparecido. Una nave que reaparece vuelve con el casco limitado, así que cuando tu casco está por debajo de la mitad la pantalla de resultados te avisa; **Reanudar** te devuelve igualmente tal como estás. Las naves reparadoras de tu base te reparan dentro de su aura.

Todos los mundos combaten la misma puerta: la fuerza y el pago de los alienígenas no dependen del mundo en el que vueles.

### Las oleadas {#the-waves}

Los alienígenas son los del juego (Seeker, Phantasm, Bulwark, Goombah y Crystalys), hechos más duros o más blandos por la puerta. Las oleadas de **Davidski's Nightmare** son en cambio de **naves Evil**: una por cada casco que un piloto puede pilotar, con la librea del Enjambre Dormant. Los cascos pequeños vienen primero, y cada oleada trae más de ellos y más grandes, hasta la última oleada antes del jefe. Una nave Evil lleva lo que lleva la nave de un piloto: láseres, un **cohete** que te dispara cada pocos segundos y un **dron de reparación** que repara su casco mientras nada la golpea, de modo que una nave que dejas en paz se cura. El tiempo previsto es lo que la puerta está construida para durar con un piloto en el nivel inicial de Tecnología láser ([Destrezas de piloto](/wiki/03-Mechanics/Pilot-Skills.md)); un piloto que ha subido su Tecnología láser termina antes.

Algunas oleadas traen un **enjambre**: un NPC jefe del juego (un Boss Seeker, Boss Phantasm, Boss Goombah o Boss Crystalys) con sus guardias, que atacan como un solo grupo. Cada nave de un enjambre forma parte de su oleada, y la oleada termina cuando muere la última de ellas. Pagan como las demás naves de la oleada, con las cifras de [la tabla de los alienígenas](#the-aliens). **Un NPC jefe suelta su botín como en los sectores del juego**: mineral, placas, munición y cohetes (lo que suelta cada uno está en [las páginas de los enjambres](/wiki/05-Swarms/Swarms.md)). En una puerta no hay caja que recoger: el botín llega con el pago, directo a tu inventario, y una sola vez por partida, como el pago. Sus guardias no sueltan nada, en la puerta como en los sectores, y ni curan a su jefe ni vuelven. La tabla de abajo dice qué oleadas de cada puerta traen un enjambre.

<!-- solo-waves:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Puerta | Oleadas, la del jefe incluida | Alienígenas en las oleadas | Jefes NPC y enjambres | Jefe | Tiempo previsto |
| :--- | ---: | :--- | :--- | :--- | :--- |
| **Alpha Rift** | 10 | 44 Seeker, 140 Phantasm | oleada 5: 1 Seeker Swarm, 1 Phantasm Swarm | Enhanced Phantasm | 10 a 15 min |
| **Beta Breach** | 14 | 64 Seeker, 158 Phantasm, 80 Bulwark, 20 Goombah | oleada 4: 2 Seeker Swarm; oleada 9: 1 Phantasm Swarm | Enhanced Bulwark | 15 a 25 min |
| **Gamma Foundry** | 18 | 78 Phantasm, 117 Bulwark, 91 Goombah, 8 Crystalys | oleada 4: 1 Phantasm Swarm; oleada 9: 1 Goombah Swarm; oleada 14: 1 Goombah Swarm | Elite Crystalys | 25 a 35 min |
| **Delta Siege** | 22 | 250 Seeker, 200 Phantasm, 141 Bulwark, 130 Goombah, 12 Crystalys | oleada 5: 2 Phantasm Swarm; oleada 10: 2 Goombah Swarm; oleada 15: 1 Goombah Swarm; oleada 20: 1 Crystalys Swarm | Siege Construct | 35 a 45 min |
| **Omega Vault** | 26 | 250 Seeker, 236 Phantasm, 170 Bulwark, 174 Goombah, 25 Crystalys | oleada 6: 1 Goombah Swarm; oleada 11: 2 Goombah Swarm; oleada 16: 1 Crystalys Swarm; oleada 22: 1 Phantasm Swarm | Omega Guardian | 50 a 60 min |
| **Davidski's Nightmare** | 13 | 50 Evil Protos, 66 Evil Kitefin, 31 Evil Ostirion, 19 Evil Nomad, 22 Evil Paragon, 7 Evil Storm, 8 Evil Wraith, 2 Evil Ironclad |  | Evil Davidski | 45 a 60 min |

- **Delta Siege**: la oleada 18 (250 Seeker) es opcional: puedes saltarla mientras corre su cuenta atrás, y no paga nada
- **Omega Vault**: la oleada 17 (250 Seeker) es opcional: puedes saltarla mientras corre su cuenta atrás, y no paga nada; las oleadas 22 a 24 son de élite, con ×1,5 de casco, escudo y daño

<!-- solo-waves:end -->

### Los jefes {#the-bosses}

Un jefe es la nave de un alienígena agrandada, con un casco, un escudo y una ráfaga propios, que ningún ajuste de la puerta ni del mundo cambia. Una fase empieza cuando el casco del jefe baja hasta la cifra de la tabla: su escudo puede volver a ajustarse, su ráfaga o todo su daño cambian, y puede iniciar un movimiento. Cada movimiento se anuncia: un círculo, un anillo o una marca en tu nave lo muestra un instante antes de que caiga. Los alienígenas que llama un jefe no pagan ni sueltan nada. Un movimiento que ya ha empezado cuando el jefe cambia de fase no se cancela: cae tal como se anunció. Un círculo, un anillo o un meteoro te hace daño también bajo un camuflaje y en la ventana de tu EMP, y el camuflaje termina con el impacto; solo la protección de una reaparición te libra.

**Evil Davidski**, el jefe de Davidski's Nightmare, pilota el Ironclad del propio Davidski en un dorado más oscuro. Dispara Dormant Lance, cohetes guiados que te siguen a lo largo de una gran distancia, y combate con meteoros, un anillo y naves Evil que llama. Con un tercio del casco se convierte en **DAVIDSKI FURIOSO**: suena su melodía, golpea más fuerte y aparece a su alrededor una **nave dorada de cada nave del juego**. Mientras viva cualquiera de las naves doradas no se le puede dañar en absoluto: tus láseres y cohetes no pueden fijarlo como blanco y nada de lo que hagas toca su casco ni su escudo, así que primero te abres paso entre ellas. Cuando cae la última, la protección desaparece para siempre. Se burla de ti desde su propia ventana al inicio de cada oleada. Matarlo cuenta como una muerte de Davidski para las misiones que piden una, en una puerta igual que en los Sectores de peligro. Un juego que no está actualizado no muestra la puerta.

<!-- solo-bosses:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Jefe | Puerta | Casco | Escudo | Ráfaga láser |
| :--- | :--- | ---: | ---: | ---: |
| **Enhanced Phantasm** | Alpha Rift | {{guide:vitals.hull@Enhanced Phantasm}} | {{guide:vitals.shield@Enhanced Phantasm}} | {{guide:vitals.dps*0.9007633587786259~1.099236641221374@Enhanced Phantasm}} |
| **Enhanced Bulwark** | Beta Breach | {{guide:vitals.hull@Enhanced Bulwark}} | {{guide:vitals.shield@Enhanced Bulwark}} | {{guide:vitals.dps*0.9019607843137255~1.0980392156862746@Enhanced Bulwark}} |
| **Elite Crystalys** | Gamma Foundry | {{guide:vitals.hull@Elite Crystalys}} | {{guide:vitals.shield@Elite Crystalys}} | {{guide:vitals.dps*0.896551724137931~1.103448275862069@Elite Crystalys}} |
| **Siege Construct** | Delta Siege | {{guide:vitals.hull@Siege Construct}} | {{guide:vitals.shield@Siege Construct}} | {{guide:vitals.dps*0.8974358974358975~1.1025641025641026@Siege Construct}} |
| **Omega Guardian** | Omega Vault | {{guide:vitals.hull@Omega Guardian}} | {{guide:vitals.shield@Omega Guardian}} | {{guide:vitals.dps*0.896551724137931~1.103448275862069@Omega Guardian}} |
| **Evil Davidski** | Davidski's Nightmare | {{guide:vitals.hull@Evil Davidski}} | {{guide:vitals.shield@Evil Davidski}} | {{guide:vitals.dps*0.896551724137931~1.103448275862069@Evil Davidski}} |

| Jefe | Fase | Casco restante | Lo que hace |
| :--- | :--- | :--- | :--- |
| **Enhanced Phantasm** | Enhanced Phantasm | 100 % a 66 % | Solo dispara. |
|  | Reinforced | 66 % a 33 % | Su escudo se fija en ×1 del propio del jefe. Cada 10 min llama a 4 Phantasm, con 4 vivos como máximo; no pagan ni sueltan nada. |
|  | Second attack | 33 % a 0 % | Su ráfaga es ×1,3. Cada 30 s una explosión de {{guide:behaviour.ability:phases.ringBlast@Enhanced Phantasm}} alcanza todo lo que esté a menos de 500 unidades del jefe; el anillo se muestra 2 s antes de caer. |
| **Enhanced Bulwark** | Shielded | 100 % a 66 % | Su escudo se fija en ×4 del propio del jefe. |
|  | Rocket barrage | 66 % a 33 % | Te dispara 4 cohetes Dormant Lance, de {{guide:behaviour.ability:phases.rocketBarrage@Enhanced Bulwark}} cada uno, uno cada 0,5 s, en una andanada cada 30 s. |
|  | Second attack | 33 % a 0 % | Su ráfaga es ×1,3. Cada 10 min llama a 4 Phantasm, con 4 vivos como máximo; no pagan ni sueltan nada. |
| **Elite Crystalys** | Elite | 100 % a 66 % | Solo dispara. |
|  | Renewed shield | 66 % a 33 % | Su escudo se fija en ×1 del propio del jefe. |
|  | Reinforced | 33 % a 0 % | Su escudo se fija en ×2 del propio del jefe. Cada 10 min llama a 10 Goombah, con 10 vivos como máximo; no pagan ni sueltan nada. |
| **Siege Construct** | Siege Construct | 100 % a 66 % | Cada 1 min suelta 3 lluvias de 8 meteoros, de {{guide:behaviour.ability:phases.meteors@Siege Construct}} cada uno sobre todo lo que esté a menos de 420 unidades de donde cae, 50 % de ellos apuntados a ti; cada círculo se muestra 3 s antes de caer. |
|  | Rocket barrage | 66 % a 33 % | Cada 1 min suelta 3 lluvias de 8 meteoros, de {{guide:behaviour.ability:phases.meteors2@Siege Construct}} cada uno sobre todo lo que esté a menos de 420 unidades de donde cae, 50 % de ellos apuntados a ti; cada círculo se muestra 3 s antes de caer. Te dispara 6 cohetes Dormant Lance, de {{guide:behaviour.ability:phases.rocketBarrage@Siege Construct}} cada uno, uno cada 0,5 s, en una andanada cada 1 min. |
|  | Frenzy | 33 % a 0 % | Cada 30 s suelta 3 lluvias de 8 meteoros, de {{guide:behaviour.ability:phases.meteors3@Siege Construct}} cada uno sobre todo lo que esté a menos de 420 unidades de donde cae, 50 % de ellos apuntados a ti; cada círculo se muestra 3 s antes de caer. Te dispara 6 cohetes Dormant Lance, de {{guide:behaviour.ability:phases.rocketBarrage2@Siege Construct}} cada uno, uno cada 0,5 s, en una andanada cada 30 s. |
| **Omega Guardian** | Shield Fortress | 100 % a 66 % | Su escudo se fija en ×1,5 del propio del jefe. Cada 40 s llama a 6 Bulwark, con 12 vivos como máximo; no pagan ni sueltan nada. |
|  | Swarm Protocol | 66 % a 33 % | Cada 25 s llama a 12 Phantasm, con 24 vivos como máximo; no pagan ni sueltan nada. Cada 30 s una explosión de {{guide:behaviour.ability:phases.ringBlast@Omega Guardian}} alcanza todo lo que esté a menos de 700 unidades del jefe; el anillo se muestra 2 s antes de caer. |
|  | Overload | 33 % a 0 % | Su escudo se fija en ×0,1 del propio del jefe. Todo su daño es ×2,5. Tras 2 min en la fase, todo su daño es ×2 más. Cada 25 s una explosión de {{guide:behaviour.ability:phases.ringBlast2@Omega Guardian}} alcanza todo lo que esté a menos de 700 unidades del jefe; el anillo se muestra 2 s antes de caer. |
| **Evil Davidski** | Evil Davidski | 100 % a 66 % | Solo dispara. |
|  | Davidski attacks | 66 % a 33 % | Te dispara 6 cohetes Dormant Lance, de {{guide:behaviour.ability:phases.rocketBarrage@Evil Davidski}} cada uno, uno cada 0,5 s, en una andanada cada 30 s. Cada 1 min suelta 2 lluvias de 8 meteoros, de {{guide:behaviour.ability:phases.meteors@Evil Davidski}} cada uno sobre todo lo que esté a menos de 400 unidades de donde cae, 50 % de ellos apuntados a ti; cada círculo se muestra 3 s antes de caer. Cada 40 s llama a 5 Evil Protos, con 10 vivos como máximo; no pagan ni sueltan nada. |
|  | Angry | 33 % a 0 % | Su escudo se fija en ×0,5 del propio del jefe. Todo su daño es ×1,5. Tras 8 min en la fase, todo su daño es ×2 más. Te dispara 6 cohetes Dormant Lance, de {{guide:behaviour.ability:phases.rocketBarrage2@Evil Davidski}} cada uno, uno cada 0,4 s, en una andanada cada 30 s. Cada 1 min suelta 3 lluvias de 8 meteoros, de {{guide:behaviour.ability:phases.meteors2@Evil Davidski}} cada uno sobre todo lo que esté a menos de 420 unidades de donde cae, 50 % de ellos apuntados a ti; cada círculo se muestra 3 s antes de caer. Cada 45 s una explosión de {{guide:behaviour.ability:phases.ringBlast@Evil Davidski}} alcanza todo lo que esté a menos de 700 unidades del jefe; el anillo se muestra 2 s antes de caer. Cada 40 s llama a 3 Evil Kitefin, con 6 vivos como máximo; no pagan ni sueltan nada. |

<!-- solo-bosses:end -->

## Lo que paga una victoria {#what-a-clear-pays}

Una victoria paga su tabla **una vez**, de golpe, en el momento en que muere el jefe: los Credits, el Thulium, la experiencia y el honor, el mineral, las placas y los Power Cores, y la munición. La experiencia y el honor cuentan para tus puntos PvE, como los de una mazmorra.

<!-- solo-pay:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Puerta | Créditos | Thulium | XP | Honor |
| :--- | ---: | ---: | ---: | ---: |
| **Alpha Rift** | 450.000 | 5.000 | 70.000 | 1.000 |
| **Beta Breach** | 1.500.000 | 12.000 | 180.000 | 2.500 |
| **Gamma Foundry** | 4.000.000 | 25.000 | 400.000 | 5.500 |
| **Delta Siege** | 8.000.000 | 40.000 | 800.000 | 10.000 |
| **Omega Vault** | 15.000.000 | 60.000 | 1.500.000 | 20.000 |
| **Davidski's Nightmare** | 15.000.000 | 60.000 | 1.500.000 | 20.000 |

- **Alpha Rift**: Ship Fragment ×300, Nyxite ×300, Daraxium ×400, Echo Shard ×4, Lattice Shard ×6; munición: Advanced Plasma ×15.000, Ultra Core ×3.750, Experimental Fusion Core ×15.000
- **Beta Breach**: Ship Fragment ×700, Nyxite ×750, Daraxium ×800, Cataclysite ×400, Quorvium ×100, Echo Shard ×9, Lattice Shard ×13; munición: Advanced Plasma ×37.500, Ultra Core ×15.000, Experimental Fusion Core ×22.500
- **Gamma Foundry**: Ship Fragment ×1.150, Nyxite ×1.000, Cataclysite ×900, Quorvium ×400, Power Core ×15, Echo Shard ×18, Lattice Shard ×27; munición: Advanced Plasma ×22.500, Ultra Core ×45.000, Experimental Fusion Core ×37.500
- **Delta Siege**: Ship Fragment ×2.000, Nyxite ×1.750, Cataclysite ×1.500, Quorvium ×1.000, Reinforced Hull Plate ×70, Power Core ×40, Ancient Control Unit ×3, Echo Shard ×29, Lattice Shard ×44; munición: Advanced Plasma ×30.000, Ultra Core ×67.500, Experimental Fusion Core ×56.250
- **Omega Vault**: Ship Fragment ×3.250, Nyxite ×2.750, Cataclysite ×2.250, Quorvium ×1.600, Reinforced Hull Plate ×150, Power Core ×80, Ancient Control Unit ×10, Echo Shard ×34, Lattice Shard ×54; munición: Advanced Plasma ×37.500, Ultra Core ×75.000, Experimental Fusion Core ×75.000
- **Davidski's Nightmare**: Ship Fragment ×3.250, Nyxite ×2.750, Cataclysite ×2.250, Quorvium ×1.600, Reinforced Hull Plate ×150, Power Core ×80, Ancient Control Unit ×10, Echo Shard ×34, Lattice Shard ×54; munición: Advanced Plasma ×37.500, Ultra Core ×75.000, Experimental Fusion Core ×75.000
- **Heartshards**: 1 la primera vez que completas cada puerta en una temporada, y un 5 % de probabilidad de 1 más cada vez que completas una.

<!-- solo-pay:end -->

**El Thulium se recorta a un límite.** Las puertas no pueden devolver más que una parte del Thulium que gastaste en giros, contada sobre todas tus puertas y todos tus giros (la parte está en la lista del principio). Lo que una victoria y sus alienígenas pagarían por encima se recorta, y la pantalla de resultados dice cuánto. Los Credits, la experiencia, el honor, el mineral, las placas y la munición nunca se recortan.

### Los alienígenas {#the-aliens}

Cada alienígena que matas en una puerta paga con las cifras que tiene en Alpha, en el mundo que sea en el que vueles: ningún multiplicador de mundo, ningún booster ni ninguna bonificación Premium las cambia. Una oleada paga por sus alienígenas **una vez** por partida, por muchas veces que salgas y vuelvas. El pago llega con el final de cada tramo de la partida: cuando sales, mueres, te quedas sin vidas, abandonas o la ganas. Las bajas de un tramo solo quedan sin pagar en el reinicio de temporada y en un reinicio del servidor mientras estás dentro (tu partida sigue abierta, pero las bajas de ese tramo se pierden). Las bajas de una puerta cuentan para las [misiones](/wiki/03-Mechanics/Quests.md#where-it-counts) que no nombran ningún sector (por ejemplo, las grandes cacerías de la línea de Desafíos), en cuanto ocurren (una oleada cuenta para ellas **una vez** por partida, igual que paga una sola vez). Los cinco alienígenas que tienen [hitos de puntos de reinicio](/wiki/03-Mechanics/Wipe-Timeline.md#earning-wipe-points) (Seeker, Phantasm, Bulwark, Goombah y Crystalys) cuentan también para los puntos de reinicio, igual que las mismas bajas en un mapa, una oleada **una vez** por partida: un Boss Seeker, un Seeker Slave y el último jefe de una puerta no son ninguno de los cinco, como en un mapa. Las bajas de una puerta no cuentan para los contadores de los logros, el registro de bajas ni la experiencia de tus drones y P.E.T.s. Sí cuentan para tus estadísticas de bajas y para tus puntos PvE: cada alienígena se cuenta con su propio nombre (también un Boss Seeker y un Seeker Slave) cuando llega su pago, con los mismos puntos que el mismo alienígena en un mapa, una oleada **una vez** por partida. La experiencia y el honor que pagan cuentan también para los puntos, como los de una victoria. Las naves Evil de Davidski's Nightmare y el último jefe de una puerta no dan puntos por baja. El botín de los alienígenas llega con el pago, directo a tu inventario.

<!-- solo-kills:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Alienígena | Créditos | Thulium | XP | Honor |
| :--- | ---: | ---: | ---: | ---: |
| **Seeker** | {{guide:spoils.pay.credits@Seeker#1}} | {{guide:spoils.pay.thulium@Seeker#1}} | {{guide:spoils.pay.experience@Seeker#1}} | {{guide:spoils.pay.honor@Seeker#1}} |
| **Phantasm** | {{guide:spoils.pay.credits@Phantasm#1}} | {{guide:spoils.pay.thulium@Phantasm#1}} | {{guide:spoils.pay.experience@Phantasm#1}} | {{guide:spoils.pay.honor@Phantasm#1}} |
| **Bulwark** | {{guide:spoils.pay.credits@Bulwark#1}} | {{guide:spoils.pay.thulium@Bulwark#1}} | {{guide:spoils.pay.experience@Bulwark#1}} | {{guide:spoils.pay.honor@Bulwark#1}} |
| **Goombah** | {{guide:spoils.pay.credits@Goombah#1}} | {{guide:spoils.pay.thulium@Goombah#1}} | {{guide:spoils.pay.experience@Goombah#1}} | {{guide:spoils.pay.honor@Goombah#1}} |
| **Crystalys** | {{guide:spoils.pay.credits@Crystalys#1}} | {{guide:spoils.pay.thulium@Crystalys#1}} | {{guide:spoils.pay.experience@Crystalys#1}} | {{guide:spoils.pay.honor@Crystalys#1}} |
| **Boss Seeker** | {{guide:spoils.pay.credits@Boss Seeker#1}} | {{guide:spoils.pay.thulium@Boss Seeker#1}} | {{guide:spoils.pay.experience@Boss Seeker#1}} | {{guide:spoils.pay.honor@Boss Seeker#1}} |
| **Seeker Slave** | {{guide:spoils.pay.credits@Seeker Slave#1}} | {{guide:spoils.pay.thulium@Seeker Slave#1}} | {{guide:spoils.pay.experience@Seeker Slave#1}} | {{guide:spoils.pay.honor@Seeker Slave#1}} |
| **Boss Phantasm** | {{guide:spoils.pay.credits@Boss Phantasm#1}} | {{guide:spoils.pay.thulium@Boss Phantasm#1}} | {{guide:spoils.pay.experience@Boss Phantasm#1}} | {{guide:spoils.pay.honor@Boss Phantasm#1}} |
| **Phantasm Guard** | {{guide:spoils.pay.credits@Phantasm Guard#1}} | {{guide:spoils.pay.thulium@Phantasm Guard#1}} | {{guide:spoils.pay.experience@Phantasm Guard#1}} | {{guide:spoils.pay.honor@Phantasm Guard#1}} |
| **Boss Goombah** | {{guide:spoils.pay.credits@Boss Goombah#1}} | {{guide:spoils.pay.thulium@Boss Goombah#1}} | {{guide:spoils.pay.experience@Boss Goombah#1}} | {{guide:spoils.pay.honor@Boss Goombah#1}} |
| **Goombah Guard** | {{guide:spoils.pay.credits@Goombah Guard#1}} | {{guide:spoils.pay.thulium@Goombah Guard#1}} | {{guide:spoils.pay.experience@Goombah Guard#1}} | {{guide:spoils.pay.honor@Goombah Guard#1}} |
| **Boss Crystalys** | {{guide:spoils.pay.credits@Boss Crystalys#1}} | {{guide:spoils.pay.thulium@Boss Crystalys#1}} | {{guide:spoils.pay.experience@Boss Crystalys#1}} | {{guide:spoils.pay.honor@Boss Crystalys#1}} |
| **Crystalys Guard** | {{guide:spoils.pay.credits@Crystalys Guard#1}} | {{guide:spoils.pay.thulium@Crystalys Guard#1}} | {{guide:spoils.pay.experience@Crystalys Guard#1}} | {{guide:spoils.pay.honor@Crystalys Guard#1}} |
| **Evil Protos** | {{guide:spoils.pay.credits@Evil Protos}} | {{guide:spoils.pay.thulium@Evil Protos}} | {{guide:spoils.pay.experience@Evil Protos}} | {{guide:spoils.pay.honor@Evil Protos}} |
| **Evil Kitefin** | {{guide:spoils.pay.credits@Evil Kitefin}} | {{guide:spoils.pay.thulium@Evil Kitefin}} | {{guide:spoils.pay.experience@Evil Kitefin}} | {{guide:spoils.pay.honor@Evil Kitefin}} |
| **Evil Ostirion** | {{guide:spoils.pay.credits@Evil Ostirion}} | {{guide:spoils.pay.thulium@Evil Ostirion}} | {{guide:spoils.pay.experience@Evil Ostirion}} | {{guide:spoils.pay.honor@Evil Ostirion}} |
| **Evil Nomad** | {{guide:spoils.pay.credits@Evil Nomad}} | {{guide:spoils.pay.thulium@Evil Nomad}} | {{guide:spoils.pay.experience@Evil Nomad}} | {{guide:spoils.pay.honor@Evil Nomad}} |
| **Evil Paragon** | {{guide:spoils.pay.credits@Evil Paragon}} | {{guide:spoils.pay.thulium@Evil Paragon}} | {{guide:spoils.pay.experience@Evil Paragon}} | {{guide:spoils.pay.honor@Evil Paragon}} |
| **Evil Storm** | {{guide:spoils.pay.credits@Evil Storm}} | {{guide:spoils.pay.thulium@Evil Storm}} | {{guide:spoils.pay.experience@Evil Storm}} | {{guide:spoils.pay.honor@Evil Storm}} |
| **Evil Wraith** | {{guide:spoils.pay.credits@Evil Wraith}} | {{guide:spoils.pay.thulium@Evil Wraith}} | {{guide:spoils.pay.experience@Evil Wraith}} | {{guide:spoils.pay.honor@Evil Wraith}} |
| **Evil Ironclad** | {{guide:spoils.pay.credits@Evil Ironclad}} | {{guide:spoils.pay.thulium@Evil Ironclad}} | {{guide:spoils.pay.experience@Evil Ironclad}} | {{guide:spoils.pay.honor@Evil Ironclad}} |

| Puerta | Créditos | Thulium | XP | Honor |
| :--- | ---: | ---: | ---: | ---: |
| **Alpha Rift** | 514.000 | 2.099 | 55.296 | 1.018 |
| **Beta Breach** | 1.298.500 | 5.939 | 187.744 | 2.470 |
| **Gamma Foundry** | 3.064.500 | 13.693 | 541.944 | 4.696 |
| **Delta Siege** | 5.239.625 | 22.338 | 882.676 | 7.850 |
| **Omega Vault** | 7.088.125 | 29.196 | 1.196.828 | 10.022 |
| **Davidski's Nightmare** | 7.081.950 | 29.124 | 1.196.445 | 9.968 |

<!-- solo-kills:end -->

## Desafíos y logros {#challenges-and-achievements}

Se pueden ganar dos desafíos opcionales con cualquier victoria, y cada uno paga un logro y **ningún Thulium**. Una victoria **sin morir** es una sin ninguna muerte en toda la partida, sumando todas las veces que entraste. Un **speedrun** es una victoria dentro del tiempo previsto más corto de la puerta, contado por el tiempo que pasas dentro de la arena. Los otros seis logros son por superar cada puerta, y las cinco:

<!-- solo-achievements:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

- **Grieta cerrada** (Común): Completa la Alpha Rift en solitario.
- **Brecha sellada** (Poco común): Completa la Beta Breach en solitario.
- **Fundición clausurada** (Raro): Completa la Gamma Foundry en solitario.
- **Asedio roto** (Raro): Rompe el Delta Siege en solitario.
- **Cámara acorazada abierta** (Épico): Abre la Omega Vault en solitario.
- **Guardián de las puertas** (Legendario): Completa las cinco puertas en solitario: Alpha, Beta, Gamma, Delta y Omega.
- **Intocable** (Raro): Completa una puerta en solitario sin perder una vida.
- **Contra el reloj** (Raro): Completa una puerta en solitario en su tiempo más corto o menos: 10, 15, 25, 35 o 50 minutos, de Alpha a Omega.

<!-- solo-achievements:end -->

## Objetos de una puerta {#items-from-a-gate}

Lo que te da una puerta es **comerciable**: el mineral, las placas, los Power Cores, la munición y el botín de los alienígenas se pueden poner a la venta en la [Subasta](/wiki/03-Mechanics/Auction.md) como un botín o la recompensa de una misión, con las mismas excepciones que cualquier objeto. Los premios de un giro sin pieza no lo son: vienen de un giro, no de una puerta.

## Puertas y el reinicio {#gates-and-the-wipe}

- **El reinicio termina cualquier partida abierta** y te devuelve sus piezas. Una partida no continúa en la temporada siguiente.
- **Se conservan en el reinicio:** las piezas de las cinco puertas en solitario, la cuenta de la garantía y el registro de lo que gastaste en giros y de lo que las puertas devolvieron, así que el límite del Thulium continúa de una temporada a otra. Los logros son tuyos para siempre.
- **Se pierden en el reinicio:** las piezas del Chrono-Gate, como antes. Tus giros las compran de nuevo.
- **Eliminar una cuenta** elimina las piezas, la cuenta y el registro.
