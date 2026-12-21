<!-- wiki-i18n source: 5bf7ac6d78c58f5a -->
<!-- wiki-i18n title: Drones -->
# Mecánicas de los drones {#drone-mechanics}

Los drones son unidades de apoyo autónomas que vuelan junto a tu nave. Aportan ranuras de equipo adicionales y contribuyen directamente al rendimiento en combate de tu nave. Un Slave Drone además crece: gana experiencia cada vez que destruyes un alienígena y sube por **ocho niveles**, desde una pequeña esfera blindada hasta una cañonera con alas en forma de media luna. En Ensamblaje, un Slave Drone se puede mejorar a **Master Drone**, que vuelve a empezar sus niveles (consulta Master Drone, más abajo). Los drones también te permiten llevar una **formación de drones**: solo funciona si tienes al menos un dron en tu flota (consulta [Formaciones de drones](/wiki/03-Mechanics/Formations.md)). Un Master Drone, a su vez, puede mejorarse a **Abyssal Drone**, que tiene una ranura más y no pierde nada (ver Abyssal Drone más abajo).

![Emergency Repair: repair drones beam the hull](../../img/wiki-img/shots/emergency-repair.jpg)

## Conseguir drones {#getting-drones}

Cada dron que tienes, sea un **Slave Drone**, un Master Drone o un Abyssal Drone, abre sus ranuras de dron (una en un Slave Drone, dos en un Master Drone, tres en un Abyssal Drone), hasta **8** drones. La tienda vende Slave Drones por créditos y, a partir del cuarto, también por Thulium. Cada uno cuesta más que el anterior: los precios están en [Drones](/wiki/06-Items/Drones.md).

## Disposición de vuelo y movimiento {#formation-movement}

Sin ninguna [formación de drones](/wiki/03-Mechanics/Formations.md) puesta, tus drones vuelan en la disposición estándar **«Compañero de ala» (2-2-4)**, la disposición **Estándar**:

- **2 drones** junto a la nave, uno en cada flanco.
- **2 drones** a los lados y justo detrás.
- **4 drones** en cola, detrás.

Usan un algoritmo de seguimiento suave que ajusta su posición según la velocidad y la rotación de tu nave, y cierran la disposición en las maniobras bruscas. En esta disposición, ninguno vuela por delante de ti.

Los drones son pequeños y se mantienen cerca: un dron de nivel 8 mide unas 19,5 unidades de ancho (una Protos, 50) y uno de nivel 1 es una bola de unas 8, así que toda la disposición cabe en unas 135 unidades a cada lado de tu nave y detrás de ella. El dron que compraste primero es el que tiene más experiencia y vuela en esta disposición en tu flanco izquierdo, el segundo en el derecho, y los más nuevos van detrás.

Si llevas una [formación de drones](/wiki/03-Mechanics/Formations.md), los drones abandonan esta disposición: **cada una de las 16 formaciones tiene su propia forma**, un tejado sobre las alas, un rombo, un corazón, alas, una espada, un taladro y más, y los drones se deslizan hasta ella en menos de un segundo. La forma se hace para los drones que tienes, hasta 8, y gira con tu nave. Los demás pilotos también la ven. [Cómo vuelan](/wiki/03-Mechanics/Formations.md#how-they-fly) muestra las dieciséis. Lleva **Estándar**, la entrada de la lista de Formaciones que no es ninguna formación, y los drones vuelven a volar la disposición «Compañero de ala».

Puedes apagar los drones en Configuración › Interfaz: **Mostrar mis drones** para los tuyos y **Mostrar drones enemigos** para los de otros pilotos. Los drones también llevan una **pintura**: la eliges en la vista Drones del hangar, y **Mostrar el aspecto de otros pilotos** decide si ves la pintura de los drones de otros pilotos ([Cosméticos](/wiki/06-Items/Cosmetics.md#drone-liveries)).

## Equipo y estadísticas {#equipment-stats}

Los drones funcionan como bastidores de equipo que amplían tu nave.

- Un Slave Drone tiene **1 ranura**, un Master Drone **2** y un Abyssal Drone **3** (la tercera solo admite un blindaje), hasta **8 drones**.
- En estas ranuras puedes equipar **láseres** y **escudos**, en cualquiera de las dos ranuras de un Master Drone y en las dos primeras de un Abyssal Drone. La tercera ranura de un Abyssal Drone solo admite un **blindaje** y nada más. En ningún sitio cabe otra cosa: ni motores ni núcleos adaptativos.
- **Los láseres cuentan por completo.** Un láser en un dron dispara cuando tú disparas, suma su daño a tu andanada y gasta munición como cualquier otro láser (cada láser consume una unidad de munición por andanada). Los dos láseres de un Master Drone son dos láseres.
- **Los escudos también cuentan por completo.** Un escudo en un dron cuenta como uno en una ranura principal, en cualquiera de las dos ranuras: su capacidad y su recarga con sus células, su absorción en la media de tu nave, su bono de escudo y su penalización de velocidad. Se ordena junto con los escudos de la propia nave según lo que cuenta tras la parte de la ranura (la ranura de un dron cuenta el 100 %; los cuatro mejores cuentan por completo, del quinto en adelante cuentan menos; consulta [Mecánicas de los escudos](/wiki/03-Mechanics/Shields.md)), y las bonificaciones de la Forja, las mejoras de la Tienda de temporada y la penetración de escudo de un atacante actúan sobre él como sobre cualquier escudo. El nivel del dron mejora solo su láser, nunca su escudo. Mientras se mejora un dron, sus ranuras están desconectadas, tanto la del escudo como la del láser. Antes de la 0.4.7, un escudo en un dron no sumaba nada.
- **¿Un láser o un escudo?** Cada una de estas ranuras admite una cosa u otra: un láser suma un láser a tu andanada, un escudo suma sus puntos de escudo. En una nave pequeña con buenos escudos, los puntos extra suman poco, porque su casco se agota antes; en un casco grande permiten aguantar mucho más.
- **Las formaciones necesitan un dron, no una ranura.** Una [formación de drones](/wiki/03-Mechanics/Formations.md) funciona mientras tengas al menos un dron. No ocupa ninguna ranura de dron, y el número de drones, sus niveles y lo que llevan no la cambian.

## Niveles {#levels}

Todo Slave Drone empieza en el nivel 1 y gana experiencia (XP) cada vez que destruyes un alienígena. Un Master Drone también empieza en el nivel 1, sin XP, y sube de nivel de la misma forma. Cada nivel pide más que el anterior, y el aspecto cambia con él, así que puedes ver lo lejos que ha llegado un dron. La tabla da, para cada nivel, la XP necesaria para subir a él desde el nivel anterior y cuántos derribos de un solo tipo de alienígena supone eso (en el mundo Alpha: Beta necesita más o menos la mitad, Gamma alrededor de un tercio):

<!-- drones:begin -->
<!-- Generated from server/Resources/drone-levels.json by scripts/drones-wiki.sh: don't edit by hand. -->

- **Nivel 1, Semilla:** una pequeña esfera blindada con una lente cian.
- **Nivel 2, Halo:** la esfera dentro de un anillo flotante.
- **Nivel 3, Disco:** un disco plano bajo una cúpula de cristal.
- **Nivel 4, Platillo:** un platillo con placas de blindaje y tomas de aire.
- **Nivel 5, Cañonera:** al platillo se le suman una proa y dos cañones.
- **Nivel 6, Brotes alares:** cañones y cuchillas alares cortas sobre pilones.
- **Nivel 7, Medias alas:** cuchillas alares más largas con puntas doradas.
- **Nivel 8, Creciente:** la cañonera terminada: alas en media luna completas con tiras de luz cian.

| Nivel | XP para alcanzarlo | XP del nivel | Daño de láser | Derribos de Seeker | Derribos de Bulwark | Derribos de Goombah |
| --: | --: | --: | --: | --: | --: | --: |
| 1 | 0 | – | – | – | – | – |
| 2 | 350 | 350 | – | 350 | 44 | 15 |
| 3 | 900 | 550 | +1 % | 550 | 69 | 23 |
| 4 | 2.000 | 1.100 | +2 % | 1.100 | 138 | 46 |
| 5 | 3.700 | 1.700 | +3 % | 1.700 | 213 | 71 |
| 6 | 6.000 | 2.300 | +4 % | 2.300 | 288 | 96 |
| 7 | 9.500 | 3.500 | +5 % | 3.500 | 438 | 146 |
| 8 | 14.000 | 4.500 | +7 % | 4.500 | 563 | 188 |

| Alienígena | XP por cada dron |
| :--- | --: |
| Seeker | 1 |
| Phantasm | 2 |
| Bulwark | 8 |
| Goombah | 24 |
| Crystalys | 72 |

<!-- drones:end -->

### Cómo ganan XP los drones {#how-drones-earn-xp}

- **Todos tus drones ganan la misma XP** por cada derribo de alienígena por el que cobras: los 8 primeros drones, lleven o no un láser. Un dron que compras más tarde empieza en el nivel 1 sin XP, así que tus primeros drones siempre son los de nivel más alto.
- **Los alienígenas más duros valen más.** La XP que da cada alienígena está en la segunda tabla de arriba (el Crystalys vale lo que 72 Seekers). Cualquier otro alienígena da 1.
- **Los mundos pagan más.** Beta duplica la XP y Gamma la triplica (los alienígenas de allí también tienen más vida). Los potenciadores y Premium no la cambian.
- **Los derribos cuentan cuando te pagan.** Un alienígena que rematas mientras otro piloto tiene su reclamación no da nada a tus drones, igual que no te da nada a ti. Los derribos de jugadores, las misiones y los derribos propios de los pilotos de corporación no dan XP a los drones.
- **El nivel 8 es el último.** La XP sigue sumándose después.

### Qué da cada nivel {#what-a-level-gives}

El **láser instalado en la ranura de un dron** inflige más daño base a medida que su dron sube de nivel: nada en los niveles 1 y 2, luego +1 % en el nivel 3 y así hasta **+7 % en el nivel 8**. La bonificación multiplica el daño propio de ese láser (después de su encantamiento); los amplificadores instalados en él se suman encima y no se multiplican. El hangar muestra el nivel de cada dron, su barra de XP y los derribos que pide el siguiente nivel, y sus cifras de daño ya incluyen la bonificación. Cuando un dron sube de nivel, el Registro de juego lo indica («El dron 2 alcanzó el nivel 4.») y el dron destella con un anillo de luz.

### Cuánto se tarda {#how-long-it-takes}

La curva está pensada para que un dron nuevo llegue al nivel 2 en más o menos una hora de juego normal (cazando Bulwarks y Goombahs), y al nivel 8 en unas 27 horas de juego. Esas horas son para un piloto que compra el primer dron hacia las misiones de nivel 7; con peor equipo se tarda más (hasta unas 4 horas para el nivel 2 y 150 horas para el nivel 8). Cazar un solo tipo de alienígena es, como mucho, alrededor de un 50 % más rápido que una mezcla normal. Los drones se conservan tras el reinicio de temporada con sus niveles y su experiencia, así que esas horas se invierten una sola vez, a lo largo de tantas temporadas como haga falta: un piloto que juega media hora al día lo consigue en un par de temporadas.

### Master Drone

Un Slave Drone se convierte en **Master Drone** cuando lo mejoras en Ensamblaje, una vez investigada la tecnología del Master Drone ([Investigación](/wiki/03-Mechanics/Research.md)). La receta cuesta 1.000.000 de créditos, 50.000 de Thulium, 250 Ship Fragments, 10 Dark Matter Plates, 5 Orvium Reinforced Plates, 5 Velkonite Reinforced Plates y 2 Ancient Control Units, tarda 60 segundos y no gasta ningún dron: **eliges qué Slave Drone es** (el selector muestra el nivel y la XP de cada uno), y ese mismo dron, con su número, su ranura de dron y todo lo que lleva instalado, se convierte en Master Drone cuando termina el trabajo, con una segunda ranura vacía. Nada va a tu inventario y no hay nada que recoger: el Registro de juego te avisa cuando termina, también si la mejora terminó mientras estabas fuera.

**Su nivel y su XP se restablecen a 0 cuando termina la mejora.** Un Master Drone vuelve a empezar en el nivel 1, sin XP, y sube de nivel igual que un Slave Drone (la tabla de arriba); la bonificación láser del nivel que tenía desaparece con él. El Ensamblaje lo avisa antes de empezar y, si el dron tiene algo de XP, te pide confirmación nombrándolo. La opción por defecto es el dron con menos XP.

Mientras dura la mejora, el dron está bloqueado: no puedes volver a mejorarlo ni eliminarlo, y su ranura está **desconectada**, así que el láser que lleva no dispara hasta que termina el trabajo (hasta entonces sigue siendo un Slave Drone con una ranura). Se pone en cola detrás de tus otros trabajos, como cualquier fabricación.

Un Master Drone es uno de tus 8 drones: cuenta para el límite de drones y para el precio del siguiente Slave Drone, así que mejorar no cambia ninguna de las dos cosas, y se conserva tras el reinicio de temporada con su nivel y su XP. En vuelo es la cañonera terminada, en dorado. Un Master Drone tiene **dos ranuras de equipo** donde un Slave Drone tiene una: cada una admite un láser o un escudo, y la bonificación de nivel se aplica al láser de cualquiera de las dos. Por lo demás es un Slave Drone: los mismos ocho niveles y la misma bonificación láser. Los Master Drones que fabricaste antes de que tuvieran la segunda ranura ya la tienen, con lo que llevaban en el mismo sitio. Los Master Drones fabricados antes de que existieran las mejoras sobre el propio dron son objetos normales de tu inventario y no vuelan.

### Abyssal Drone

Un Master Drone se convierte en **Abyssal Drone**, el dron Void-Forged, cuando lo mejoras en Ensamblaje, una vez investigada la tecnología del Abyssal Drone ([Investigación](/wiki/03-Mechanics/Research.md)). La receta cuesta 230.000.000 de créditos, 2.300.000 de Thulium, 15 Void Plates, 4 Abyssal Cores, 1 Flagship Log, 2 Listener Shards, 100 Dark Matter, 1.000 Ship Fragments, 280 Reinforced Hull Plates y 100 Power Cores y tarda 4 horas (los objetos Void proceden del [Deep Void](/wiki/03-Mechanics/Deep-Void.md)). Igual que la mejora del Master Drone, no gasta ningún dron: **eliges qué Master Drone es** (el selector muestra el nivel y la XP de cada uno), y ese mismo dron, con su número y todo lo que lleva instalado, se convierte en Abyssal Drone cuando termina el trabajo. Nada va a tu inventario y no hay nada que recoger: el Registro de juego te avisa cuando termina, también si la mejora terminó mientras estabas fuera.

**No se reinicia nada:** un Abyssal Drone conserva el nivel y la XP de su Master Drone, y lo que llevaba sigue donde estaba. El único cambio es **una ranura más**: una tercera, donde un Master Drone tiene dos. Las dos primeras siguen como antes y admiten un láser o un escudo cada una, y la bonificación de nivel se aplica al láser de cualquiera de ellas. La tercera admite un [blindaje](/wiki/06-Items/Hull-Plating.md#hull-plate-slots) y nada más, y esa es la historia del Abyssal Drone: por efecto túnel cuántico, cada dron suma a tu nave el casco de su blindaje. El blindaje sube el casco máximo de la nave allí donde vueles, además de los blindajes propios de la nave, y también funciona en una nave sin ranuras de blindaje propias. La ranura no requiere investigación, y ocho Abyssal Drones llevan ocho blindajes. Poner o quitar el blindaje conserva tu proporción de casco, así que nunca te cura ni te daña. La cañonera dorada, el daño, el casco, la velocidad, las habilidades y el peso son los del Master Drone. Mientras dura el trabajo, el dron está bloqueado y sus ranuras están desconectadas, como en cualquier mejora, y el trabajo se pone en cola detrás de tus otros trabajos. Un Abyssal Drone cuenta como uno de tus 8 drones y como uno para el precio del siguiente Slave Drone, y se conserva tras el reinicio de temporada con su nivel, su XP y lo que lleva.

## Comportamiento en combate {#combat-behavior}

- **Láseres**: los drones disparan sus láseres equipados contra tu objetivo fijado.
- **Daño**: los drones pueden recibir daño (si existe una lógica de entidad propia; por ahora comparten casi siempre la reserva de la nave, aunque se vean como algo aparte). _Nota: por ahora, los drones son extensiones indestructibles de la nave._
- **Repair Drones**: los objetos Repair Drone (I a IV) son [extras](/wiki/06-Items/Extras.md#repair-drones), no drones de tu flota. Mientras uno repara tu casco, pequeños drones de reparación salen de la nave, la rodean y la alcanzan con sus rayos, y los pilotos cercanos los ven.
