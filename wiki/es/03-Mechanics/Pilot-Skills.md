<!-- wiki-i18n source: 7c81a1e9d078c186 -->
<!-- wiki-i18n title: Destrezas de piloto -->
# Destrezas de piloto {#pilot-skills}

<!-- wiki-search: skills; skill tree; pilot skill tree; pilot skills; skill xp; xp; level up; stats; attributes; heft; grit; reflex; instinct; laser tech; rocket tech; antimatter; marksmanship; sabotage; evasion; tactics; radiation tech; thruster theory; science; extraction; logistics; fabrication; commerce; soft cap; hold; training; day one; pilot button; pilot page; buffs; destrezas; destrezas de piloto; árbol de destrezas; experiencia; subir de nivel; estadísticas; atributos; masa; temple; reflejos; instinto; tecnología láser; tecnología de cohetes; antimateria; puntería; sabotaje; evasión; táctica; tecnología de radiación; teoría de propulsores; ciencia; extracción; logística; fabricación; comercio; límite por hora; bodega; shields tech; shield absorption; tecnología de escudos; bifurcación; bifurcaciones de destreza; totales -->

Tu piloto tiene un **árbol de destrezas**: un conjunto de estadísticas que suben de nivel según lo que haces. Combate, y suben tu Tecnología láser y tu Temple; recoge de tu Skylab, y sube tu Extracción. Cada nivel da un pequeño bonificador permanente a algo que ya haces. No hay puntos que repartir: lo único que eliges es una [bifurcación de destreza](#skill-forks) en ciertos niveles. Subes de nivel lo que usas.

El árbol es **tuyo**, no de una nave. Cada nave que pilotas tiene tus niveles, también la que compres mañana, y los niveles se conservan en todos los reinicios ([qué se conserva](#what-is-kept)).

Un piloto nuevo no tiene toda su fuerza. En el nivel 1 un láser y un cohete hacen menos daño del que indican las páginas de objetos, y la Tecnología láser y la Tecnología de cohetes lo llevan más allá de las cifras indicadas a medida que suben. Cada cifra de las páginas de objetos es la del propio objeto, antes de tus destrezas.

## De un vistazo {#at-a-glance}

<!-- skills-glance:begin -->
<!-- Generated from server/Resources/PilotSkills.json by scripts/skills-wiki.sh: don't edit by hand. -->

- **Estadísticas**: 21 estadísticas: 4 atributos y 17 destrezas en 5 grupos
- **Niveles**: De 1 a 100. Todo piloto empieza cada estadística en el nivel 1, y no hay nada que gastar ni que reasignar
- **Coste de un nivel**: 40 XP del nivel 1 al 2, 875 XP del nivel 50 al 51, 19.157 XP del nivel 99 al 100; 313.258 XP en total
- **Lo que da un nivel**: Un bonificador crece en línea recta desde su valor en el nivel 1 hasta su valor en el nivel 100. Nada tiene límite
- **Tu láser en el nivel 1**: Hace el 100 % de su daño y acierta el 80 % de las veces, es decir, el 80 % del daño que indican las páginas de objetos
- **Tu cohete en el nivel 1**: Hace el 100 % de su daño y falla al encenderse el 10 % de las veces, es decir, el 90 % del daño que indican las páginas de objetos
- **Esquiva**: La nave de todo piloto esquiva el 3 % de los impactos que se pueden esquivar, antes de que ninguna destreza o formación sume
- **Nivel de casco**: La rareza de tu nave lo fija, como muestra la tabla de abajo. El tamaño de tu bodega y la XP de la Masa lo siguen
- **Bodega**: Cuenta las unidades de recursos que recoges durante un vuelo, hasta el tamaño que le da su nivel de casco. Está llena desde el 90 % de eso, y una bodega llena hace que la Masa pague ×1,5. Nunca se rechaza nada
- **Tamaño de la bodega**: Cada elección de la bifurcación de la Masa que añade tamaño de la bodega agranda la bodega en la proporción de la bifurcación, redondeada hacia abajo. La bonificación por bodega llena sigue empezando con el mismo número de unidades que sin la elección y, cuando la bodega más grande también está llena, esa bonificación crece en la misma proporción
- **Límite blando por hora**: La mayoría de las estadísticas pagan la XP completa solo hasta un límite por hora, contado en la unidad propia de la estadística durante la hora del reloj UTC. Por encima, un evento paga el 25 % de su XP
- **Entrenamiento**: La XP de una destreza también paga el 10 % de sí misma a su atributo. Un atributo en el nivel 100 entrena sus destrezas un 25 % más rápido que en el nivel 1
- **Puntos de reinicio**: Una estadística paga puntos de reinicio una sola vez, la primera vez que alcanza el nivel 10 / 25 / 50 / 75 / 100: 2 / 5 / 10 / 20 / 40, es decir, 77 por una estadística que llega al nivel 100. Reclámalos en la página de Temporada

| Nivel de casco | Rareza de la nave | Tamaño de la bodega |
| :--- | :--- | ---: |
| 1 | Deficiente / Común | 60 |
| 2 | Poco común | 120 |
| 3 | Raro | 250 |
| 4 | Épico | 500 |
| 5 | Mítico / Legendario / Eterno | 1.000 |

<!-- skills-glance:end -->

## Las estadísticas {#the-stats}

Las estadísticas son de dos tipos. Los **atributos** (Masa, Temple, Reflejos e Instinto) son lo básico de un piloto. Las **destrezas** están en cinco grupos, y cada una está regida por un atributo, que las tablas nombran entre paréntesis: la XP de una destreza también alimenta a su atributo, y un atributo alto entrena más rápido a sus destrezas ([cómo se paga la XP](#how-xp-is-paid)). Los nombres son los de la página Destrezas de piloto del juego. Los cuatro atributos también alimentan tu Flux: el promedio de sus niveles fija lo grande que es tu reserva de Flux y lo rápido que se recarga.

Las tablas dan cada bonificador en el nivel 1 y en el último nivel; entre ambos crece en línea recta. Un **factor** multiplica una cifra: uno por encima de 1 la hace mayor, uno por debajo de 1 menor. La mayoría de los bonificadores cambian una cifra de tu nave, y la descripción emergente de una cifra que una destreza ha movido tiene una línea que dice cuánto viene de tus destrezas.

<!-- skills-buffs:begin -->
<!-- Generated from server/Resources/PilotSkills.json by scripts/skills-wiki.sh: don't edit by hand. -->

### Atributos {#attributes}

| Estadística | Qué cambia | Nivel 1 | Nivel 100 |
| :--- | :--- | ---: | ---: |
| **Masa** | Casco | +0 % | +20 % |
| **Temple** | Daño recibido | ×1 | ×0,92 |
|  | Miedo por la oscuridad (Deep Void) | ×1 | ×0,8 |
| **Reflejos** | Velocidad de recarga de habilidades | ×1 | ×1,15 |
| **Instinto** | Probabilidad de cada línea de botín | +0 puntos | +7,5 puntos |
|  | Orvium y Velkonite de los colectores | ×1 | ×1,5 |

### Armas {#weapons}

| Estadística | Qué cambia | Nivel 1 | Nivel 100 |
| :--- | :--- | ---: | ---: |
| **Tecnología láser** (Reflejos) | Daño láser | ×1 | ×1,3 |
|  | Probabilidad de que una ráfaga láser acierte | 80 % | 94 % |
|  | Miedo por las ráfagas láser (Deep Void) | ×1 | ×0,8 |
| **Tecnología de cohetes** (Reflejos) | Daño de cohete | ×1 | ×1,3 |
|  | Probabilidad de que un cohete falle al encenderse | 10 % | 1 % |
|  | Miedo por los cohetes (Deep Void) | ×1 | ×0,8 |
| **Antimateria** (Instinto) | Dark Matter de las recogidas | ×1 | ×1,75 |

### Combate {#combat}

| Estadística | Qué cambia | Nivel 1 | Nivel 100 |
| :--- | :--- | ---: | ---: |
| **Puntería** (Reflejos) | Alcance del lanzamiento de una Mine | ×1 | ×1,15 |
|  | Velocidad de una Mine lanzada | ×1 | ×1,15 |
| **Sabotaje** (Reflejos) | Daño de venenos y Mines | ×1 | ×1,3 |
|  | Duración de los venenos | ×1 | ×1,2 |
| **Evasión** (Reflejos) | Probabilidad de esquivar un golpe, sumada a la propia de la nave | 0 % | 15 % |
| **Táctica** (Reflejos) | Duración de las habilidades | ×1 | ×1,2 |
| **Tecnología de escudos** (Temple) | Absorción de tus escudos | +0 puntos | +5 puntos |
|  | Velocidad de recarga de tu escudo | +0 % | +50 % |
| **Curación** (Masa) | Fuerza de tus propias reparaciones y curaciones | ×1 | ×1,3 |
|  | Tiempo de recarga de las habilidades de curación del Miyuki | ×1 | ×0,9 |
| **Sigilo** (Reflejos) | Tiempo de recarga del camuflaje | ×1 | ×0,5 |

### Control de la nave {#ship-control}

| Estadística | Qué cambia | Nivel 1 | Nivel 100 |
| :--- | :--- | ---: | ---: |
| **Tecnología de radiación** (Temple) | Dosis de radiación | ×1 | ×0,4 |
| **Teoría de propulsores** (Masa) | Velocidad | +0 % | +5 % |
|  | Parte de una ralentización que tu nave ignora | +0 % | +50 % |
|  | Miedo por volar rápido (Deep Void) | ×1 | ×0,8 |
| **Ciencia** (Instinto) | Ciencia por cada unidad de combustible | ×1 | ×1,25 |
|  | Velocidad de una investigación | ×1 | ×1,25 |

### Skylab

| Estadística | Qué cambia | Nivel 1 | Nivel 100 |
| :--- | :--- | ---: | ---: |
| **Extracción** (Instinto) | Lo que produce el Skylab | ×1 | ×1,3 |
| **Logística** (Masa) | Lo que guarda el banco del Almacén de recursos | ×1 | ×1,4 |
|  | Límite de carga de cada cohete | ×1 | ×2 |
| **Fabricación** (Reflejos) | Tiempo de una fabricación | ×1 | ×0,65 |
|  | Coste de integridad de una recolocación | ×1 | ×0,7 |

### Comercio {#trading}

| Estadística | Qué cambia | Nivel 1 | Nivel 100 |
| :--- | :--- | ---: | ---: |
| **Comercio** (Instinto) | Precios de la tienda, y créditos y Thulium de una fabricación o de la Forja | ×1 | ×0,85 |
|  | Lo que paga la tienda al recomprar | ×1 | ×1,1 |
|  | Tarifa de un anuncio de la Subasta | ×1 | ×0,5 |


<!-- skills-buffs:end -->

## Dónde lo notas {#where-you-feel-it}

- **Láseres.** La Tecnología láser cambia el daño de cada ráfaga y la probabilidad de que acierte; una ráfaga que se desvía muestra un «Miss» flotante y gasta igualmente su munición ([Combate](/wiki/03-Mechanics/Combat.md#laser-tech)). El alcance de tus láseres es el de tu nave: la Puntería sube con tus impactos con munición distinta de la simple x1, pero solo actúa sobre las Mines (abajo).
- **Cohetes.** La Tecnología de cohetes cambia el daño de cada cohete y la probabilidad de que uno falle al encenderse ([Tecnología de cohetes](/wiki/06-Items/Rockets.md#rocket-tech)).
- **Recibir golpes.** El Temple quita una parte de cada golpe que recibes, la Evasión aumenta la probabilidad de que un impacto directo no haga nada y la Tecnología de escudos aumenta la parte de un impacto que se llevan tus escudos y hace que tu escudo se recargue más rápido ([Combate](/wiki/03-Mechanics/Combat.md#grit-and-evasion)). La Masa aumenta tu casco.
- **Curación.** La Curación hace más fuertes las curaciones de tu propio equipo: la reparación de tu Repair Drone, una Emergency Repair y el Heal Pod, el Channel Heal y el Channel Shield que usas ([Habilidades](/wiki/03-Mechanics/Abilities.md#pilot-skills)). En el Miyuki, esas tres habilidades también esperan menos entre usos. Se entrena con el casco que restauran tus curaciones; curar una nave dentro de una zona segura no cuenta. El Support Rocket siempre cura la misma cantidad fija, a cualquier nivel, y aun así da XP de Curación.
- **Camuflaje.** Sigilo acorta la espera cuando termina un camuflaje, tanto con una Cloaking CPU ([Extras](/wiki/06-Items/Extras.md#cloaking-cpu)) como con el Chameleon ([Habilidades](/wiki/03-Mechanics/Abilities.md)). Se entrena con los segundos que pasas camuflado; no cuenta ninguno dentro de una zona segura. Cuenta cualquier vuelo, sin necesidad de órdenes, incluso mientras algo arrastra tu nave; una nave que se queda donde está cuenta solo mientras des órdenes.
- **Habilidades.** Los Reflejos acortan el enfriamiento de tus habilidades y la Táctica hace que duren más ([Habilidades](/wiki/03-Mechanics/Abilities.md#pilot-skills)). El Sabotaje refuerza los venenos.
- **Mines.** El Sabotaje aumenta el daño de una Mine, y la Puntería la lanza más rápido y más lejos ([Extras](/wiki/06-Items/Extras.md#mine)).
- **Velocidad.** La Teoría de propulsores suma a tu velocidad, además de los motores y un Afterburner ([Velocidad](/wiki/03-Mechanics/Speed.md)). También suaviza una ralentización: un Freeze Rocket o el Slow de un Recon te quita menos velocidad.
- **Recogidas.** El Instinto aumenta la probabilidad de cada línea de botín, igual que un Loot Luck Booster, y los dos se suman; la Antimateria aumenta la Dark Matter que recoges ([Carga](/wiki/03-Mechanics/Cargo.md), [Dark Matter](/wiki/03-Mechanics/Dark-Matter.md)).
- **Radiación.** La Tecnología de radiación reduce la dosis del agujero negro, de las zonas de radiación de la N.U.K.E. y la Gravitational N.U.K.E., de los círculos de los excavadores, de los púlsares y del aura de los Unwakened ([Agujero negro](/wiki/03-Mechanics/Black-Hole.md)).
- **En casa.** La Extracción y la Logística cambian lo que el [Skylab](/wiki/03-Mechanics/Skylab.md) produce y guarda (la Logística además sube cuántos de cada [cohete](/wiki/06-Items/Rockets.md) puedes llevar), el Instinto aumenta sus dos colectores, la Fabricación acorta las fabricaciones del Ensamblaje, la Ciencia llena más rápido el Centro de [Investigación](/wiki/03-Mechanics/Research.md) y termina antes las investigaciones que inicias, y el Comercio baja los precios de la tienda y los créditos y el Thulium de las fabricaciones del Ensamblaje, sube lo que paga la tienda al recomprar y baja la tarifa de un anuncio de la [Subasta](/wiki/03-Mechanics/Auction.md). En la [Forja](/wiki/06-Items/Forge.md), el Comercio baja los créditos y el Thulium de un paso y los créditos de una combinación ([Subir grado](/wiki/06-Items/Forge.md#tier-up)), y la Fabricación baja la integridad que una recolocación le quita a una pieza ([Integridad y fracturas](/wiki/06-Items/Forge.md#integrity-and-fractures)).

## Cómo se paga la XP {#how-xp-is-paid}

El servidor paga XP por lo que haces, vueles donde vueles, en este orden:

1. **La regla antifarmeo.** Un impacto de o hacia un compañero de corporación o de grupo no paga nada, ni tampoco nada hecho a una nave en una zona segura o bajo el refugio de una reaparición, ni por ella. Los segundos de Masa, del casco bajo del Temple y de la Teoría de propulsores cuentan solo mientras tu nave está viva, fuera de un refugio y has dado una orden en el último minuto: una nave aparcada al aire libre no gana nada.
2. **El límite blando por hora.** Una estadística con límite paga la XP completa hasta él y una parte por encima, contada en la unidad propia de la estadística (los disparos que haces, las órdenes que das, la XP que ganó) durante la hora del reloj UTC. Un nuevo inicio de sesión no reabre la ventana, y las cifras están en la lista de arriba y en la tabla de abajo.
3. **Velocidad de entrenamiento.** El atributo que rige una destreza aumenta la XP que gana la destreza, más con cada nivel del atributo (el límite se cuenta antes de esto, así que limita la actividad y no la velocidad).
4. **La parte del atributo.** La destreza recibe la XP, y su atributo recibe una parte de ella, que nunca se limita ni se acelera.

La tabla indica qué paga XP, estadística por estadística. La XP es por cada unidad de lo que se nombra en la segunda columna.

<!-- skills-xp:begin -->
<!-- Generated from server/Resources/PilotSkills.json by scripts/skills-wiki.sh: don't edit by hand. -->

| Estadística | Qué paga XP | XP | Límite blando por hora |
| :--- | :--- | ---: | ---: |
| **Masa** | Cada 10 s de vuelo con una orden dada en los últimos 1 min: el nivel de casco de la nave, más 0,2 por cada placa instalada, ×1,5 con la bodega llena | 0,8 | Ninguno |
| **Temple** | Cada 1 % de tu casco máximo perdido ante un enemigo o un peligro | 1 | 300 XP por hora |
|  | Cada 10 s por debajo del 25 % de tu casco máximo | 5 |  |
| **Reflejos** | Cada orden que acepta el juego: una habilidad, un extra, un objetivo nuevo, una recogida, una fabricación, un cambio de formación, un cohete o un salto. Un objetivo nuevo paga como mucho una vez cada 4 s, una recogida como mucho una vez cada 1 s y un cohete como mucho una vez cada 1 s | 1 | 600 órdenes por hora |
| **Instinto** | Cada caja de carga que recoges, a mano o con un Retriever | 2 | 600 XP por hora |
|  | Cada objeto de una recompensa de misión que reclamas | 10 |  |
|  | La primera vez que recoges un objeto de calidad Raro o mejor (una vez por objeto, para siempre) | 25 |  |
| **Tecnología láser** (Reflejos) | Cada ráfaga que disparas | 0,1 | 1.800 disparos por hora |
|  | Cada ráfaga que alcanza a una nave | 0,1 |  |
| **Tecnología de cohetes** (Reflejos) | Cada cohete que lanzas | 0,1875 | 130 cohetes por hora |
|  | Cada cohete que alcanza a una nave (una vez por cohete, a cuantas naves hiera su explosión) | 0,375 |  |
| **Antimateria** (Instinto) | Cada unidad de Dark Matter que recibes al recoger | 2,2 | Ninguno |
| **Puntería** (Reflejos) | Cada impacto de una ráfaga disparada con munición distinta de la simple x1 (×1,5 durante los primeros 10 min de cada tipo de munición en una hora del reloj) | 0,1 | 3.000 impactos por hora |
|  | Cada impacto de una Mine y cada segundo que un enemigo pasa en tu Energetic Wall | 0,1 |  |
| **Sabotaje** (Reflejos) | Cada impacto de una Mine y cada segundo que un enemigo pasa en tu Energetic Wall | 0,5 | 1.200 XP por hora |
|  | Cada segundo que un veneno tuyo actúa sobre un enemigo | 0,3333 |  |
|  | Cada Mine que lanzas (se paga una vez, cuando se acepta el lanzamiento) | 5 |  |
| **Evasión** (Reflejos) | Cada ataque hostil contra ti que falla o es esquivado | 1 | 600 XP por hora |
| **Táctica** (Reflejos) | Cada habilidad que pulsas con un hostil al alcance del láser | 2 | 600 XP por hora |
| **Tecnología de escudos** (Temple) | Cada 1 % de tu escudo máximo que absorben los impactos enemigos | 0,2 | 300 XP por hora |
| **Curación** (Masa) | Cada 1 % del casco máximo de una nave que restaura una curación tuya | 0,2 | 300 XP por hora |
| **Sigilo** (Reflejos) | Cada segundo que pasas camuflado con una orden dada en los últimos 1 min o mientras tu nave vuela, fuera de las zonas seguras | 0,1 | Ninguno |
| **Tecnología de radiación** (Temple) | Cada segundo dentro de una banda de radiación | 0,2 | Ninguno |
|  | Cada 1 % de tu casco máximo que quita la radiación | 1 |  |
| **Teoría de propulsores** (Masa) | Cada segundo volado por encima del 80 % de la velocidad de tu nave, el doble con un Afterburner | 0,1 | Ninguno |
| **Ciencia** (Instinto) | Cada unidad de ciencia que quema el Centro de investigación | 0,05 | Ninguno |
|  | Cada tecnología que terminas | 25 |  |
| **Extracción** (Instinto) | Cada unidad de recurso que produce tu Skylab, pagada al recoger | 0,1 | Ninguno |
| **Logística** (Masa) | Cada unidad de recurso que depositas en el banco del Skylab | 0,05 | Ninguno |
| **Fabricación** (Reflejos) | Cada segundo de tiempo de fabricación que completas, pagado al recoger | 0,1 | Ninguno |
| **Comercio** (Instinto) | Cada 10.000 Credits de valor de una operación en la Subasta o la tienda, contando como máximo 1.000.000 Credits por operación (un Thulium vale lo que la Subasta lo valora) | 1 | 600 XP por hora |

<!-- skills-xp:end -->

Mientras vuelas, la pantalla de vuelo muestra la XP que ganas en líneas cortas, reunidas cada pocos segundos, y un cartel te avisa cuando una estadística sube de nivel y qué cambió (el Registro de juego guarda una línea). Una estadística que gana su primera XP se anuncia una vez. Las descripciones emergentes de las cifras que movieron las destrezas también lo dicen, en una línea de piloto propia, y el recuadro de Daño del hangar deja fuera las destrezas y lo indica: se aplican cuando disparas.

## Subir de nivel {#levelling-up}

Un nivel cuesta más XP que el anterior, en una proporción fija, así que los primeros niveles llegan rápido y los últimos tardan. Todas las estadísticas tienen la misma curva. El bonificador que tienes en un nivel es el mismo para todos los pilotos: solo la velocidad a la que lo alcanzas depende de lo que hagas.

<!-- skills-curve:begin -->
<!-- Generated from server/Resources/PilotSkills.json by scripts/skills-wiki.sh: don't edit by hand. -->

| Nivel | XP del nivel | XP en total desde el nivel 1 | Parte de cada bonificador |
| :--- | ---: | ---: | ---: |
| 2 | 40 | 40 | 1,01 % |
| 10 | 66 | 468 | 9,09 % |
| 25 | 170 | 2.174 | 24,24 % |
| 50 | 822 | 12.851 | 49,49 % |
| 75 | 3.968 | 64.397 | 74,75 % |
| 100 | 19.157 | 313.258 | 100 % |

<!-- skills-curve:end -->

## Bifurcaciones de destreza {#skill-forks}

En algunos niveles una estadística ofrece una **bifurcación**: la elección entre dos pequeñas bonificaciones extra, el lado A y el lado B. La bonificación se suma a lo que ya dan los niveles de la estadística y no sustituye nada. Las bifurcaciones son tuyas, como los niveles: funcionan en todas las naves y un wipe no las toca.

Se eligen en la página **Destrezas de piloto**. Abre una estadística y sus bifurcaciones están en los detalles, o pulsa **Siguiente por elegir** en la tarjeta sobre la hoja. La misma tarjeta suma tus elecciones, separadas en totales de combate y de economía. Elige con la nave atracada: en vuelo se rechaza una elección o un cambio, y una nave toma tus bifurcaciones al despegar.

<!-- skills-forks:begin -->
<!-- Generated from server/Resources/Loadout.json and Progression.json by scripts/skills-wiki.sh: don't edit by hand. -->

- **Hitos**: Una bifurcación se abre cuando una estadística llega al nivel 25 / 50 / 75 / 100: 4 bifurcaciones por estadística, 84 en total
- **Elegir**: Gratis. Eliges el lado A o el lado B, y tu elección se mantiene hasta que la cambies
- **Cambiar una elección**: Cuesta los créditos o el Thulium de la tabla de abajo, una vez por cada cambio; nunca dinero real
- **Cambios gratis**: Cuando las bifurcaciones se estrenen, un cambio puede ser gratis durante 7 días. La página lo dice mientras lo sea

| Hito | Créditos | Thulium |
| :--- | ---: | ---: |
| Nivel 25 | 100.000 | 20 |
| Nivel 50 | 400.000 | 80 |
| Nivel 75 | 900.000 | 180 |
| Nivel 100 | 1.600.000 | 320 |

| Estadística | Lado A | Lado B |
| :--- | :--- | :--- |
| **Masa** | +2 % de casco máximo | +5 % de tamaño de la bodega |
| **Temple** | -1 % de daño recibido | +1 % de escudo máximo |
| **Reflejos** | -2 % de enfriamiento de habilidades | +3 % de regeneración de Flux |
| **Instinto** | +0,5 pts de probabilidad de botín | +2 % de XP por bajas |
| **Tecnología láser** | +2 % de daño láser | +1,5 % de probabilidad de impacto láser |
| **Tecnología de cohetes** | +2 % de daño de cohete | -3 % de tiempo de recarga de cohetes |
| **Antimateria** | +5 % de Dark Matter | +1 % de probabilidad de Dark Matter doble |
| **Puntería** | +4 % de alcance de lanzamiento de Mine | +2 % de munición especial |
| **Sabotaje** | +3 % de daño de veneno y minas | +5 % de duración del veneno |
| **Evasión** | +0,75 % de esquiva | +4 % de velocidad durante 2 s tras esquivar |
| **Táctica** | +2 % de duración de habilidades | -3 % de coste de Flux |
| **Tecnología de escudos** | +0,5 pts de absorción de escudo | +2 % de recarga del escudo |
| **Curación** | +2 % de potencia de reparación | +3 % de curación a otras naves |
| **Sigilo** | -4 % de recarga del camuflaje | +2 % de daño de Ambush |
| **Tecnología de radiación** | -4 % de dosis de radiación | +2 % de daño dentro de la radiación |
| **Teoría de propulsores** | +1 % de velocidad | +3 % de duración de Afterburner |
| **Ciencia** | +3 % de ciencia por combustible | -3 % de tiempo de investigación |
| **Extracción** | +3 % de producción del Skylab | +4 % de probabilidad de recursos raros |
| **Logística** | +4 % de capacidad del banco | +3 % de capacidad de los colectores |
| **Fabricación** | -3 % de tiempo de fabricación | +2 % de probabilidad de fabricación doble |
| **Comercio** | -1,5 % en precios de la Tienda | -2 % en tarifas de la Subasta |

<!-- skills-forks:end -->

## La página Destrezas de piloto {#the-pilot-skills-page}

La página **Destrezas de piloto** es una página de la estación, la primera pestaña de la fila **Piloto** en la barra lateral. Es una hoja de todo el árbol: los atributos y los cinco grupos de destrezas son **tarjetas** colocadas una junto a otra (tres en una pantalla ancha, menos en una estrecha; cuando la hoja tiene sitio para cuatro columnas, las seis destrezas de Combate se colocan en dos columnas dentro de su tarjeta). Una destreza es una línea con un icono sobre una ficha a la izquierda, su nombre y su nivel en un **anillo** en el borde derecho que se llena a medida que crece el XP del nivel. La ficha y el anillo llevan el color del atributo que rige la destreza (Masa verde, Temple azul, Reflejos dorado, Instinto violeta), así que el árbol se lee por los colores. Una destreza que aún no ha ganado XP aparece en gris, con un guion como nivel en un anillo vacío (Tecnología láser y Tecnología de cohetes muestran siempre el suyo). Deja el puntero sobre una línea para ver qué hace la destreza, qué atributo la rige o qué destrezas entrena, su XP y qué la hace crecer; el atributo que la rige, o las destrezas que entrena, se iluminan mientras tanto.

Los detalles de una destreza son las mismas palabras, la barra de XP y un control deslizante para previsualizar cualquier nivel del 1 al último, con una pequeña tabla de lo que la destreza cambia en el nivel 1, en tu nivel actual, en el nivel que previsualizas y en el último nivel. **En una página lo bastante ancha** (las dos mitades de los detalles quedan entonces una al lado de la otra), los detalles de la destreza seleccionada están siempre al pie de la página: la primera destreza de la hoja hasta que haces clic en otra, y luego la que pulsaste. Un clic selecciona, no hay botón de cerrar y Esc no los cierra. **En una página más estrecha y en la ventana de vuelo**, un clic en una línea abre los detalles como una tira bajo su fila de tarjetas, de una destreza cada vez: haz clic otra vez en la línea, usa el botón de cerrar o pulsa Esc para guardarla. La fila de la barra lateral lleva una insignia cuando una destreza ha subido de nivel desde la última vez que abriste la página, y una tarjeta de la ventana de Potenciadores resume lo que cambian tus destrezas.

En vuelo, la misma hoja es la ventana **Destrezas de piloto**. Ábrela con el botón Destrezas de piloto de la barra de herramientas (en una pantalla ancha) o con su tecla, K por defecto (Configuración, Controles). Es una ventana como las demás: muévela, cambia su tamaño, y recuerda su lugar y si estaba abierta. Solo muestra tus destrezas: los niveles avanzan a medida que llegan las líneas de XP del vuelo, y un clic en una línea abre los mismos detalles dentro de la ventana.

## Qué se conserva {#what-is-kept}

- **En todos los reinicios.** El árbol es parte de tu cuenta: un reinicio no cambia ningún nivel ni nada de XP, y el Alijo de Transporte no tiene nada que ver con ello ([Lo que conservas](/wiki/03-Mechanics/Wipe-Timeline.md#what-you-keep)).
- **Tus bifurcaciones.** Un wipe conserva cada elección, y una nave que compres después también las toma. En un servidor regional tu nave vuela con las elecciones que hiciste en casa. Al borrar una cuenta se borran.
- **En los servidores regionales.** La XP que ganas volando en Singapore o US East se suma a tus destrezas cuando vuelves a casa, incluida una estadística que usaste allí por primera vez, y el límite por hora que gastaste allí te acompaña. La página Destrezas de piloto de un piloto que vuela allí lee las cifras del servidor regional, con la XP que su nave ha ganado desde su último guardado. Qué más funciona en un servidor regional está en [Servidores](/wiki/03-Mechanics/Servers.md).
- **Hasta que se elimine la cuenta.** Eliminar una cuenta elimina sus niveles.

Los bonificadores no tienen más techo que el último nivel: un piloto que lo ha subido todo es tan fuerte como dicen las tablas.
