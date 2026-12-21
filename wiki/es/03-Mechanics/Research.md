<!-- wiki-i18n source: 333893c071e1675e -->
<!-- wiki-i18n title: Investigación -->
# Investigación {#research}

El **Centro de investigación** es el laboratorio de tu [Skylab](/wiki/03-Mechanics/Skylab.md). Le das recursos, los convierte en **ciencia**, y la ciencia investiga **tecnologías**. Toda fabricación en [Ensamblaje](/wiki/06-Items/Overview.md#upgrading-modules) necesita antes su tecnología: una nave, un láser, un propulsor o una CPU no se pueden fabricar hasta que se hayan investigado.

Esta página reúne el árbol de tecnologías completo con el tiempo de cada una, la ciencia que da cada recurso, el impulso de Thulium, la regla del Dark Matter y las CPU nuevas. Sus números se leen de los propios datos del juego, así que siempre son los que hay en el juego. Para ver lo que pide un objeto en total, con la tecnología que hay que investigar primero, su tiempo y las tecnologías que necesita, y después los materiales y la fabricación, abre el objeto en el [Libro de recetas](/wiki/01-General/Recipe-Book.md).

![The Research view with a technology that needs Dark Matter picked: its Dark Matter row, the Add and Take back buttons, where Dark Matter comes from and the Wiki button](../../img/wiki-img/shots/research-dark-matter.jpg)
![The Research view filtered to the Defence tree: the shield and hull formations, each a technology with its Dark Matter](../../img/wiki-img/shots/research-formations.jpg)
![The Research view of the Skylab with the pointer on Impulse Thruster III: its kind and tier, what it does, its numbers, the four tiers of its family and what Assembly asks to craft it](../../img/wiki-img/shots/research-hover.jpg)
![The Research view with technologies queued behind the running one: the Dark Matter all of them need, what the Research Centre holds and the Add button that gives the rest](../../img/wiki-img/shots/research-queue.jpg)

## El Centro de investigación {#the-research-centre}

<!-- research-centre:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

- **Se desbloquea con el Núcleo de nivel 10.** El Centro de investigación es un módulo de tu [Skylab](/wiki/03-Mechanics/Skylab.md), que se construye como los demás: 25 Ship Fragments de tu inventario (con la nave aterrizada), 25.000 créditos y 500 Thulium. Su pantalla es la vista **Investigación** de la página del Skylab.
- **Niveles 1 a 10.** Un nivel más alto da un depósito mayor y consume más energía. No acelera la investigación: una tecnología tarda lo mismo en cada nivel.
- **El depósito.** El Centro guarda su ciencia en un depósito que en el nivel 1 aguanta 12 h de investigación y 25 % más con cada nivel (la tabla de abajo).
- **Del combustible a la ciencia.** Un recurso que introduces se convierte en ciencia al instante, como muestra la tabla de combustible. Una investigación quema 1 de ciencia por cada segundo de su tiempo de investigación; con el depósito vacío espera, y sigue cuando vuelves a alimentar el Centro.
- **Una primera hora gratis.** Un Centro nuevo empieza con 3.600 de ciencia en el depósito, es decir, 1 h de investigación.
- **Una a la vez.** El Centro investiga una sola tecnología a la vez, pero con el botón Poner en cola puedes dejar hasta 5 más detrás de ella. Cada una empieza sola en cuanto termina la anterior, aunque no estés. Ponerla en cola no cuesta nada: una tecnología toma su Dark Matter cuando empieza, y una que está en cola se puede quitar de nuevo gratis. Puedes cambiar el orden de las que esperan con las flechas de sus filas en la tarjeta de la cola: al primer puesto, un puesto arriba, un puesto abajo. La investigación en curso nunca se mueve, y se rechaza un orden que pondría una tecnología antes de otra que necesita.
- **Mientras estás fuera.** Una investigación corre con el reloj del servidor, así que sigue después de que te desconectes, hasta que termina o se vacía el depósito. Un déficit de energía o una mejora del Centro no la detienen.
- **Energía.** El Centro consume 25 en el nivel 1 y 15 % más con cada nivel, y no se puede apagar.
- **El reinicio lo conserva todo:** tus tecnologías, la ciencia del depósito, el Dark Matter introducido, una investigación en curso y el impulso.
- **Lo que tienes es tuyo.** Cuando la investigación llegó al juego, cada piloto recibió la tecnología de cada objeto que ya poseía y las tecnologías que estas requerían. Un objeto que te llega después (un regalo, un código, una recompensa) no desbloquea su tecnología, con una excepción: un Engine II, un Engine III, un Adaptive Core II o un Adaptive Core III que te dé un código, una misión, una invitación o un administrador desbloquea de inmediato su tecnología y las que esta requiere.
- **Por debajo del Núcleo de nivel 10** no puedes investigar, así que todavía no puedes fabricar nada nuevo en Ensamblaje. Las misiones de la estación te guían para subir el Núcleo.

<!-- research-centre:end -->

**Schematics.** Un [Schematics](/wiki/06-Items/Special-Items.md#schematics) quita 24 horas a la investigación que está en marcha: si quedan 24 horas o menos, se termina al instante, y una más larga pierde 24 horas y sigue (220 de las 248 tecnologías tardan 24 horas o menos, así que uno las termina desde el principio; las otras 28 necesitan de 2 a 10). Lo que costó la investigación se pagó al empezar y no se devuelve, la ciencia que habría quemado el tiempo saltado se queda en tu depósito y, cuando la investigación termina, la siguiente tecnología de tu cola empieza al instante.

**Los amplificadores láser y el último nivel.** Los Damage, Crit y Penetration Amps de los niveles II a IV se investigan como el resto de fabricaciones. Los pilotos que tenían o habían puesto en cola amps al llegar las líneas de amps recibieron la tecnología de cada uno de ellos y la de los niveles inferiores. Trece tecnologías necesitan una tecnología de otro árbol, la de la Dark Matter Plate, del árbol Recursos, porque el último nivel de cada cadena de mejora pide cuatro plates y una Ancient Control Unit: los Damage, Crit y Penetration Amps del nivel IV, las Absorption y Capacity Shield Cells del nivel IV, los Impulse y Momentum Thrusters del nivel IV, el Heavy Shield Core, el Engine III, el Adaptive Core III, el Helios Beam, el Extra Slots CPU III y el Base CPU II. Un piloto que investigó una de ellas antes la conserva, y necesita la tecnología de la plate para fabricar sus plates. El árbol de abajo no dibuja ninguna flecha para ella, pero la tabla la lista y la tarjeta del juego la nombra ([Dark Matter y Dark Matter Plates](/wiki/03-Mechanics/Dark-Matter.md)).

En la vista **Investigación** de tu Skylab, una tecnología te dice más que un recuadro de los árboles de abajo. Pasa el cursor por una tecnología y se abre una tarjeta con el tiempo de investigación y la ciencia que quema y, debajo, qué **es y qué hace** el objeto: su tipo y su grado en la familia (por ejemplo, el tercero de los cuatro Impulse Thruster), su descripción, sus números como los muestran el hangar y la tienda (el daño, la probabilidad de crítico y el alcance de un láser, la capacidad, la recarga y la absorción de un escudo, el aumento de velocidad y el multiplicador de un propulsor, el daño, la explosión y el alcance de un cohete, lo que da una formación de drones y lo que te cuesta), una pequeña tabla de los grados de su familia y lo que Ensamblaje pide después para fabricarlo: el tiempo, los créditos y el Thulium y los materiales. Así ves lo que da un grado antes de investigarlo. Haz clic en una tecnología para elegirla: la tarjeta junto al árbol muestra lo mismo completo, bajo el botón **Iniciar investigación**. Mientras corre una investigación, **Poner en cola** ocupa el lugar del botón de iniciar: una tecnología en cola muestra su número de orden en el árbol, y una tarjeta de cola bajo la investigación en curso las enumera todas, cada una con una cruz para quitarla. Si la siguiente no puede empezar (el Dark Matter que necesita no está en el Centro, o el depósito está vacío), la cola espera y dice por qué, hasta que lo arregles y pulses **Iniciar cola**.

### El depósito en cada nivel {#the-tank-at-every-level}

<!-- research-tank:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| Nivel | Depósito (ciencia) | Aguanta investigación para | … con el impulso | Energía |
| :--- | ---: | ---: | ---: | ---: |
| 1 | 43.200 | 12 h | 6 h | 25 |
| 2 | 54.000 | 15 h | 7,5 h | 28,7 |
| 3 | 67.500 | 18,8 h | 9,4 h | 33,1 |
| 4 | 84.375 | 23,4 h | 11,7 h | 38 |
| 5 | 105.469 | 29,3 h | 14,6 h | 43,7 |
| 6 | 131.836 | 36,6 h | 18,3 h | 50,3 |
| 7 | 164.795 | 45,8 h | 22,9 h | 57,8 |
| 8 | 205.994 | 57,2 h | 28,6 h | 66,5 |
| 9 | 257.492 | 71,5 h | 35,8 h | 76,5 |
| 10 | 321.865 | 89,4 h | 44,7 h | 87,9 |

<!-- research-tank:end -->

## Combustible {#fuel}

Alimentas el Centro con recursos y cada unidad se convierte en ciencia al instante. Cuanto más trabajo cuesta conseguir una unidad, más ciencia da: las cifras siguen lo difícil que es conseguirla, no su etiqueta de rareza. Los minerales son la excepción: una unidad da más ciencia que los segundos que un colector tarda en extraerla, así que una hora del mineral de un colector a mitad de sus niveles alimenta alrededor de dos horas de investigación. Los minerales salen del Almacén de recursos de tu [Skylab](/wiki/03-Mechanics/Skylab.md#resource-storage); cualquier otro recurso sale de tu inventario, y tu nave debe estar aterrizada. La Velkonite Reinforced Plate, la Orvium Reinforced Plate, la Dark Matter Plate, el Dark Matter, los créditos y el Thulium no se pueden quemar; la Reinforced Hull Plate sí. El Velkonite y el Orvium que las cajas de una excavadora dejan en tu inventario llegan al Almacén de recursos por la [Bahía de mineral](/wiki/03-Mechanics/Skylab.md#ore-bay). Bajo los botones +1, +10 y Máx. de cada combustible hay un campo numérico: escribe el número exacto de unidades y pulsa Añadir o Intro. El Centro toma como máximo lo que tienes, mientras quepa en el depósito, y el campo te lo dice si tu número es mayor.

<!-- research-fuel:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| Recurso | Rareza | Se toma de | Ciencia por unidad | Unidades para 1 hora |
| :--- | :--- | :--- | ---: | ---: |
| [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) | Común | Tu inventario | 5 | 720 |
| [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) | Común | Tu inventario | 5 | 720 |
| [Daraxium](/wiki/06-Items/Resources.md#daraxium) | Común | Tu inventario | 7 | 515 |
| [Nyxite](/wiki/06-Items/Resources.md#nyxite) | Común | Tu inventario | 7 | 515 |
| [Quorvium](/wiki/06-Items/Resources.md#quorvium) | Común | Tu inventario | 8 | 450 |
| [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) | Común | Tu inventario | 33 | 110 |
| [Power Core](/wiki/06-Items/Resources.md#power-core) | Poco común | Tu inventario | 100 | 36 |
| [Velkonite](/wiki/06-Items/Resources.md#velkonite) | Poco común | Almacén de recursos | 210 | 18 |
| [Orvium](/wiki/06-Items/Resources.md#orvium) | Raro | Almacén de recursos | 321 | 12 |
| [Ancient Control Unit](/wiki/06-Items/Resources.md#ancient-control-unit) | Raro | Tu inventario | 650 | 6 |

La última columna es el número de unidades que sostienen una hora de investigación sin el impulso, redondeado hacia arriba; con el impulso son 2 veces más.

<!-- research-fuel:end -->

Tu habilidad **Science** aumenta la ciencia de cada unidad que introduces, y el depósito cuenta la ciencia con la misma cifra. La tabla de arriba muestra la cifra de un piloto del primer nivel. Cada tecnología que termina el Centro entrena la habilidad. También hace que cada investigación que inicias termine antes, hasta un cuarto más rápido en el último nivel, con el mismo gasto total de ciencia.

## El impulso de Thulium {#the-thulium-boost}

<!-- research-boost:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

- **5.000 Thulium** compran un impulso: el Centro investiga **2 veces más rápido durante 24 horas**.
- También **quema la ciencia 2 veces más rápido**, así que un impulso compra tiempo y nunca combustible: una tecnología quema la misma ciencia, con impulso o sin él.
- Un impulso empieza en el momento en que lo compras y corre con el reloj tenga combustible el depósito o no, así que cómpralo mientras corre una investigación. El Centro lo rechaza cuando no se investiga nada.
- Los impulsos se suman: comprar uno mientras otro corre añade 24 horas a su final, hasta 72 horas por adelantado. Un impulso pertenece a tu Centro de investigación, no a una investigación concreta.

Lo que hace un impulso con el tiempo de una investigación, con impulso desde su inicio:

| Tiempo de investigación | Con el impulso | Impulsos para toda ella | Thulium |
| :--- | :--- | ---: | ---: |
| 30 min | 15 min | 1 | 5.000 |
| 1 h | 30 min | 1 | 5.000 |
| 2 h | 1 h | 1 | 5.000 |
| 3 h | 1 h 30 min | 1 | 5.000 |
| 4 h | 2 h | 1 | 5.000 |
| 6 h | 3 h | 1 | 5.000 |
| 7 h | 3 h 30 min | 1 | 5.000 |
| 8 h | 4 h | 1 | 5.000 |
| 10 h | 5 h | 1 | 5.000 |
| 11 h | 5 h 30 min | 1 | 5.000 |
| 15 h | 7 h 30 min | 1 | 5.000 |
| 16 h | 8 h | 1 | 5.000 |
| 17 h | 8 h 30 min | 1 | 5.000 |
| 18 h | 9 h | 1 | 5.000 |
| 1 d | 12 h | 1 | 5.000 |
| 2 d | 1 d | 1 | 5.000 |
| 3 d | 1 d 12 h | 2 | 10.000 |
| 4 d | 2 d | 2 | 10.000 |
| 7 d | 3 d 12 h | 4 | 20.000 |
| 10 d | 5 d | 5 | 25.000 |

<!-- research-boost:end -->

## Dark Matter

Las tecnologías de lo más alto del árbol necesitan además Dark Matter. Sale del [agujero negro](/wiki/03-Mechanics/Black-Hole.md#dark-matter), donde deja algo un cohete N.I.K.E. que llega a él, y de vez en cuando de un Dormant Pulse del [Enjambre Dormant](/wiki/05-Swarms/Dormant-Swarm.md).

<!-- research-dark-matter:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

- **10 Dark Matter** por cada una de las 44 tecnologías de la tabla de abajo, además de la ciencia: introdúcelo en el Centro de investigación (desde tu inventario, con la nave aterrizada) antes de empezar, y la investigación lo toma al empezar.
- **La regla:** un objeto de rareza Épico o superior cuya investigación tarda 10 h o más. El N.I.K.E., con el que se obtiene el Dark Matter, nunca lo necesita.
- **Las formaciones de drones** quedan fuera de la regla: cada investigación de formación pide Dark Matter, 5, 13 o 20 según su fuerza, como muestra la tabla.
- **El blindaje de casco** también queda fuera de la regla: sus dos investigaciones piden más, 25 de Dark Matter por un día de investigación y 40 por dos días, como muestra la tabla.
- **Si cancelas una investigación,** el Dark Matter que introdujiste para ella vuelve al Centro. El progreso y la ciencia ya quemada, no.
- **Una cola entera.** Ponerla en cola no cuesta nada, y cada tecnología en cola toma su Dark Matter cuando empieza; por eso conviene meter de una vez el Dark Matter de toda la cola. El botón Añadir llena el Centro hasta lo que las tecnologías en cola toman en total (y la tecnología elegida, si aún no está en cola), por mucho que necesite la primera, y cada tecnología en cola muestra si el Dark Matter del Centro la cubre. Una cola que se detuvo por falta de Dark Matter empieza sola en cuanto añades lo que faltaba.
- Todas juntas piden 694 Dark Matter.

| Tecnología | Rareza | Tiempo de investigación | Dark Matter |
| :--- | :--- | :--- | ---: |
| [Impulse Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | Épico | 10 h | 10 |
| [Momentum Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | Épico | 10 h | 10 |
| [Absorption Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | Épico | 10 h | 10 |
| [Capacity Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | Épico | 10 h | 10 |
| [Starfire-III](/wiki/06-Items/Lasers.md#lasers) | Mítico | 1 d | 10 |
| [Helios Beam](/wiki/06-Items/Lasers.md#lasers) | Mítico | 1 d | 10 |
| [Damage Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Épico | 10 h | 10 |
| [Crit Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Épico | 10 h | 10 |
| [Ironclad](/wiki/02-Ships/Ironclad.md) | Épico | 1 d | 10 |
| [Storm](/wiki/02-Ships/Storm.md) | Épico | 1 d | 10 |
| [Wraith](/wiki/02-Ships/Wraith.md) | Mítico | 2 d | 10 |
| [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | Mítico | 1 d | 10 |
| [N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | Legendario | 1 d | 10 |
| [Extra Slots CPU III](/wiki/06-Items/Extras.md#extra-slots-cpus) | Épico | 1 d | 10 |
| [Jump CPU](/wiki/06-Items/Extras.md#jump-cpu) | Épico | 1 d | 10 |
| [Testudo Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Épico | 10 h | 5 |
| [Bodkin Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Épico | 1 d | 13 |
| [Asterism Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Épico | 10 h | 5 |
| [Gemini Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Mítico | 2 d | 20 |
| [Adamant Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Épico | 10 h | 5 |
| [Ballista Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Épico | 1 d | 13 |
| [Stiletto Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Mítico | 2 d | 20 |
| [Rampart Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Mítico | 2 d | 20 |
| [Sanctum Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Épico | 1 d | 13 |
| [Shrike Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Épico | 10 h | 5 |
| [Culler Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Épico | 1 d | 13 |
| [Redoubt Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Épico | 1 d | 13 |
| [Auger Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Épico | 1 d | 13 |
| [Cordon Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Épico | 1 d | 13 |
| [Centurion Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Épico | 10 h | 5 |
| [Gyre Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Épico | 1 d | 13 |
| [Penetration Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Épico | 10 h | 10 |
| [Hull Plating II](/wiki/06-Items/Hull-Plating.md#the-three-platings) | Raro | 1 d | 25 |
| [Hull Plating III](/wiki/06-Items/Hull-Plating.md#the-three-platings) | Épico | 2 d | 40 |
| [Gravitational N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | Mítico | 1 d | 10 |
| [Miyuki](/wiki/02-Ships/Miyuki.md) | Raro | 1 d | 10 |
| [Miyuki II](/wiki/02-Ships/Miyuki.md) | Raro | 1 d | 10 |
| [Miyuki III](/wiki/02-Ships/Miyuki.md) | Épico | 1 d | 10 |
| [Miyuki IV](/wiki/02-Ships/Miyuki.md) | Épico | 2 d | 10 |
| [Miyuki V](/wiki/02-Ships/Miyuki.md) | Mítico | 2 d | 10 |
| [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | Mítico | 1 d | 10 |
| [Void Plate](/wiki/06-Items/Resources.md#void-plate) | Mítico | 1 d | 10 |
| [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core) | Mítico | 1 d | 10 |
| [Abyssal Lance](/wiki/06-Items/Lasers.md#lasers) | Eterno | 2 d | 10 |
| [Damage Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Eterno | 1 d | 10 |
| [Crit Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Eterno | 1 d | 10 |
| [Penetration Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Eterno | 1 d | 10 |
| [Void Aegis Core](/wiki/06-Items/Shields.md#shield-cores) | Eterno | 2 d | 10 |
| [Capacity Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | Eterno | 1 d | 10 |
| [Absorption Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | Eterno | 1 d | 10 |
| [Hull Plating IV](/wiki/06-Items/Hull-Plating.md#the-three-platings) | Eterno | 2 d | 10 |
| [Repair Drone V](/wiki/06-Items/Extras.md#repair-drones) | Eterno | 1 d | 10 |
| [Laser Optics VI](/wiki/06-Items/Extras.md#laser-optics) | Eterno | 3 d | 10 |
| [Engine IV](/wiki/06-Items/Propulsion.md#engines) | Eterno | 2 d | 10 |
| [Impulse Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | Eterno | 1 d | 10 |
| [Momentum Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | Eterno | 1 d | 10 |
| [Adaptive Core IV](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | Eterno | 1 d | 10 |
| [Abyssal Drone](/wiki/06-Items/Drones.md#available-drones) | Eterno | 3 d | 10 |
| [Rivet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | Eterno | 10 h | 10 |
| [Lancet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | Eterno | 10 h | 10 |
| [Ember IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | Eterno | 10 h | 10 |
| [Scatter IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | Eterno | 10 h | 10 |

<!-- research-dark-matter:end -->

## El árbol de tecnologías {#the-technology-tree}

Cada recuadro es una tecnología: el objeto que te permite fabricar, con su tiempo de investigación bajo el nombre (el reloj) y, donde necesita Dark Matter, la insignia de Dark Matter. Una flecha va de una tecnología a la que la necesita, que investigas primero; un recuadro sin flecha se puede investigar enseguida. Pasa el cursor por un recuadro para ver el tiempo de investigación, la ciencia que quema y lo que Ensamblaje pide después por el objeto, y haz clic para abrir la página del objeto. Los árboles se dibujan a partir de los propios datos del juego. Dos de los árboles, **Defensa** y **Ataque y movilidad**, contienen las dieciséis [formaciones de drones](/wiki/03-Mechanics/Formations.md).

<!-- research-tree:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

### Propulsión y velocidad {#tree-propulsion}

```tree research
Impulse Thruster II | thruster, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Impulse Thruster I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster III | thruster, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Impulse Thruster II, 80 Ship Fragment, 4 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster IV | thruster, epic | craft 4000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Impulse Thruster III, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster II | thruster, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Momentum Thruster I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster III | thruster, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Momentum Thruster II, 80 Ship Fragment, 4 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster IV | thruster, epic | craft 4000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Momentum Thruster III, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#thrusters
Engine III | engine, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Engine II, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#engines
Engine II | engine, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Engine I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#engines
Adaptive Core II | hybrid-generator, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Adaptive Core I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Adaptive Core III | hybrid-generator, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Adaptive Core II, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-

Impulse Thruster II => Impulse Thruster III => Impulse Thruster IV
Momentum Thruster II => Momentum Thruster III => Momentum Thruster IV
Engine II => Engine III
Adaptive Core II => Adaptive Core III
```

### Escudos y defensa {#tree-shields}

```tree research
Absorption Shield Cell II | shield-cell, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Absorption Shield Cell I, 50 Ship Fragment, 8 Reinforced Hull Plate, 20 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell III | shield-cell, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Absorption Shield Cell II, 50 Ship Fragment, 10 Reinforced Hull Plate, 2 Power Core, 25 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell IV | shield-cell, epic | craft 5000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Absorption Shield Cell III, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell II | shield-cell, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Capacity Shield Cell I, 50 Ship Fragment, 8 Reinforced Hull Plate, 20 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell III | shield-cell, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Capacity Shield Cell II, 50 Ship Fragment, 10 Reinforced Hull Plate, 2 Power Core, 25 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell IV | shield-cell, epic | craft 5000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Capacity Shield Cell III, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cells
Heavy Shield Core | shield, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Basic Shield Core, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cores

Absorption Shield Cell II => Absorption Shield Cell III => Absorption Shield Cell IV
Capacity Shield Cell II => Capacity Shield Cell III => Capacity Shield Cell IV
```

### Láseres y munición {#tree-lasers}

```tree research
Quantum Laser III | laser, rare | craft 1500 Thulium, 60 s | research 10800 s, 10800 science | 1 Quantum Laser II, 10 Ship Fragment, 3 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#lasers
Starfire-III | laser, mythical | craft 100000 Credits, 1500 Thulium, 60 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Quantum Laser III, 15 Ship Fragment, 1 Reinforced Hull Plate, 8 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#lasers
Helios Beam | laser, mythical | craft 2000 Thulium, 180 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Starfire-III, 4 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 50 Cataclysite, 18 Orvium Reinforced Plate, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#lasers
Damage Amp IV | laser-amp, epic | craft 2400 Thulium, 60 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Damage Amp III, 1 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp IV | laser-amp, epic | craft 2400 Thulium, 60 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Crit Amp III, 1 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Damage Amp II | laser-amp, uncommon | craft 500 Thulium, 60 s | research 1800 s, 1800 science | 1 Damage Amp I, 50 Ship Fragment, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Damage Amp III | laser-amp, rare | craft 2000 Thulium, 60 s | research 10800 s, 10800 science | 1 Damage Amp II, 50 Ship Fragment, 2 Power Core, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp II | laser-amp, uncommon | craft 500 Thulium, 60 s | research 1800 s, 1800 science | 1 Crit Amp I, 50 Ship Fragment, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp III | laser-amp, rare | craft 2000 Thulium, 60 s | research 10800 s, 10800 science | 1 Crit Amp II, 50 Ship Fragment, 2 Power Core, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp II | laser-amp, uncommon | craft 500 Thulium, 60 s | research 1800 s, 1800 science | 1 Penetration Amp I, 50 Ship Fragment, 20 Daraxium, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp III | laser-amp, rare | craft 2000 Thulium, 60 s | research 10800 s, 10800 science | 1 Penetration Amp II, 50 Ship Fragment, 2 Power Core, 30 Nyxite, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp IV | laser-amp, epic | craft 2400 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Penetration Amp III, 1 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 40 Quorvium, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Laser Optics I | extra, uncommon | craft 8000 Thulium, 300 s | research 10800 s, 10800 science | 40 Ship Fragment, 2 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics
Laser Optics II | extra, uncommon | craft 15000 Thulium, 450 s | research 21600 s, 21600 science | 1 Laser Optics I, 80 Ship Fragment, 8 Reinforced Hull Plate, 4 Power Core, 6 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics
Laser Optics III | extra, rare | craft 30000 Thulium, 600 s | research 36000 s, 36000 science | 1 Laser Optics II, 120 Ship Fragment, 10 Reinforced Hull Plate, 6 Power Core, 12 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics
Laser Optics IV | extra, rare | craft 50000 Thulium, 750 s | research 57600 s, 57600 science | 1 Laser Optics III, 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 2 Ancient Control Unit, 14 Velkonite Reinforced Plate, 6 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics
Laser Optics V | extra, rare | craft 75000 Thulium, 900 s | research 86400 s, 86400 science | 1 Laser Optics IV, 240 Ship Fragment, 25 Reinforced Hull Plate, 12 Power Core, 3 Ancient Control Unit, 15 Velkonite Reinforced Plate, 10 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics

Quantum Laser III => Starfire-III => Helios Beam
Damage Amp II => Damage Amp III => Damage Amp IV
Crit Amp II => Crit Amp III => Crit Amp IV
Penetration Amp II => Penetration Amp III => Penetration Amp IV
Laser Optics I => Laser Optics II => Laser Optics III => Laser Optics IV => Laser Optics V
```

### Potenciadores {#tree-boosters}

```tree research
Laser Damage Booster II | booster, rare | craft 20000 Thulium, 60 s | research 10800 s, 10800 science | 5 Ship Fragment | /wiki/06-Items/Boosters.md#active-boosters
Shield Wall Booster II | booster, rare | craft 15000 Thulium, 60 s | research 10800 s, 10800 science | 5 Ship Fragment | /wiki/06-Items/Boosters.md#active-boosters
Hull Plating Booster II | booster, rare | craft 15000 Thulium, 60 s | research 10800 s, 10800 science | 5 Ship Fragment | /wiki/06-Items/Boosters.md#active-boosters
```

### Drones {#tree-drones}

```tree research
Master Drone | drone, rare | craft 1000000 Credits, 50000 Thulium, 60 s | research 36000 s, 36000 science | 1 Slave Drone, 250 Ship Fragment, 2 Ancient Control Unit, 5 Velkonite Reinforced Plate, 5 Orvium Reinforced Plate, 10 Dark Matter Plate | /wiki/06-Items/Drones.md#available-drones
```

### Naves {#tree-ships}

```tree research
Paragon | ship, rare | craft 1500 Thulium, 900 s | research 21600 s, 21600 science | 120 Ship Fragment, 20 Reinforced Hull Plate, 5 Power Core | /wiki/02-Ships/Paragon.md
Ironclad | ship, epic | craft 10500 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 500 Ship Fragment, 200 Reinforced Hull Plate, 10 Power Core, 3 Ancient Control Unit | /wiki/02-Ships/Ironclad.md
Storm | ship, epic | craft 15000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 200 Ship Fragment, 35 Reinforced Hull Plate, 20 Power Core, 3 Ancient Control Unit | /wiki/02-Ships/Storm.md
Wraith | ship, mythical | craft 20000 Thulium, 900 s | research 172800 s, 172800 science, 10 Dark Matter | 500 Ship Fragment, 200 Reinforced Hull Plate, 20 Power Core, 3 Ancient Control Unit | /wiki/02-Ships/Wraith.md
Miyuki | ship, rare | craft 6000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 160 Ship Fragment, 25 Reinforced Hull Plate, 10 Power Core, 1 Ancient Control Unit | /wiki/02-Ships/Miyuki.md
Miyuki II | ship, rare | craft 20000 Thulium, 600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Miyuki, 80 Ship Fragment, 8 Reinforced Hull Plate, 4 Power Core, 8 Dark Matter Plate | /wiki/02-Ships/Miyuki.md
Miyuki III | ship, epic | craft 35000 Thulium, 600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Miyuki II, 120 Ship Fragment, 10 Reinforced Hull Plate, 6 Power Core, 1 Ancient Control Unit, 8 Dark Matter Plate | /wiki/02-Ships/Miyuki.md
Miyuki IV | ship, epic | craft 50000 Thulium, 900 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Miyuki III, 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 2 Ancient Control Unit, 8 Dark Matter Plate | /wiki/02-Ships/Miyuki.md
Miyuki V | ship, mythical | craft 75000 Thulium, 900 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Miyuki IV, 240 Ship Fragment, 25 Reinforced Hull Plate, 12 Power Core, 3 Ancient Control Unit, 8 Dark Matter Plate | /wiki/02-Ships/Miyuki.md

Paragon => Ironclad
Paragon => Storm
Paragon => Wraith
Paragon => Miyuki => Miyuki II => Miyuki III => Miyuki IV => Miyuki V
```

### Recursos {#tree-resources}

```tree research
Dark Matter Plate | resource, mythical | craft 250 Thulium, 120 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Velkonite Reinforced Plate, 1 Orvium Reinforced Plate, 5 Dark Matter | /wiki/06-Items/Resources.md#dark-matter-plate
```

### Cohetes {#tree-rockets}

```tree research
N.I.K.E. | rocket, mythical | craft 100000 Credits, 1500 Thulium, 300 s, x5 | research 10800 s, 10800 science | 20 Ship Fragment, 4 Reinforced Hull Plate, 40 Cataclysite | /wiki/06-Items/Rockets.md#the-craft-only-rockets
N.U.K.E. | rocket, legendary | craft 150000 Credits, 3000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 6 Scatter III, 40 Ship Fragment, 10 Reinforced Hull Plate, 4 Power Core, 80 Cataclysite | /wiki/06-Items/Rockets.md#the-craft-only-rockets
Lancet II | rocket, rare | craft 50000 Credits, 200 Thulium, 120 s, x100 | research 1800 s, 1800 science | 100 Lancet I, 5 Ship Fragment, 10 Nyxite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Lancet III | rocket, epic | craft 150000 Credits, 800 Thulium, 300 s, x100 | research 10800 s, 10800 science | 100 Lancet II, 15 Ship Fragment, 2 Reinforced Hull Plate, 20 Nyxite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Rivet II | rocket, rare | craft 50000 Credits, 200 Thulium, 120 s, x100 | research 1800 s, 1800 science | 100 Rivet I, 5 Ship Fragment, 10 Daraxium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Rivet III | rocket, epic | craft 150000 Credits, 800 Thulium, 300 s, x100 | research 10800 s, 10800 science | 100 Rivet II, 15 Ship Fragment, 2 Reinforced Hull Plate, 20 Daraxium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Ember II | rocket, rare | craft 50000 Credits, 200 Thulium, 120 s, x100 | research 1800 s, 1800 science | 100 Ember I, 5 Ship Fragment, 10 Cataclysite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Ember III | rocket, epic | craft 150000 Credits, 800 Thulium, 300 s, x100 | research 10800 s, 10800 science | 100 Ember II, 15 Ship Fragment, 2 Reinforced Hull Plate, 20 Cataclysite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Scatter II | rocket, rare | craft 50000 Credits, 200 Thulium, 120 s, x100 | research 1800 s, 1800 science | 100 Scatter I, 5 Ship Fragment, 10 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Scatter III | rocket, epic | craft 150000 Credits, 800 Thulium, 300 s, x100 | research 10800 s, 10800 science | 100 Scatter II, 15 Ship Fragment, 2 Reinforced Hull Plate, 20 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Freeze Rocket | rocket, epic | craft 50000 Credits, 1000 Thulium, 300 s, x5 | research 14400 s, 14400 science | 10 Ship Fragment, 1 Power Core, 30 Cataclysite | /wiki/06-Items/Rockets.md#the-twelve-rockets
EMP Rocket | rocket, epic | craft 60000 Credits, 1200 Thulium, 300 s, x5 | research 14400 s, 14400 science | 10 Ship Fragment, 2 Power Core, 20 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Shield Breaker | rocket, epic | craft 80000 Credits, 1500 Thulium, 300 s, x5 | research 21600 s, 21600 science | 15 Ship Fragment, 3 Reinforced Hull Plate, 40 Cataclysite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Toxic Rocket | rocket, epic | craft 60000 Credits, 1000 Thulium, 300 s, x5 | research 14400 s, 14400 science | 10 Ship Fragment, 30 Nyxite, 10 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Marking Rocket | rocket, epic | craft 50000 Credits, 800 Thulium, 300 s, x5 | research 14400 s, 14400 science | 10 Ship Fragment, 30 Daraxium, 10 Nyxite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Cooldown Rocket | rocket, legendary | craft 100000 Credits, 2500 Thulium, 600 s, x3 | research 28800 s, 28800 science | 20 Ship Fragment, 3 Power Core, 1 Ancient Control Unit, 40 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Gravitational N.U.K.E. | rocket, mythical | craft 150000 Credits, 3000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 1 N.U.K.E., 4 Power Core, 2 Ancient Control Unit, 40 Quorvium | /wiki/06-Items/Rockets.md#the-craft-only-rockets
Support Rocket | rocket, epic | craft 90000 Credits, 2000 Thulium, 600 s, x3 | research 21600 s, 21600 science | 20 Ship Fragment, 2 Power Core, 40 Nyxite, 20 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Rocket Launcher II | extra, rare | craft 150000 Thulium, 28800 s | research 172800 s, 172800 science | 300 Ship Fragment, 50 Reinforced Hull Plate, 30 Power Core, 5 Ancient Control Unit | /wiki/06-Items/Extras.md
Rocket Launcher III | extra, rare | craft 400000 Thulium, 43200 s | research 345600 s, 345600 science | 1 Rocket Launcher II, 800 Ship Fragment, 120 Reinforced Hull Plate, 80 Power Core, 15 Ancient Control Unit | /wiki/06-Items/Extras.md
Rocket Launcher IV | extra, rare | craft 900000 Thulium, 57600 s | research 604800 s, 604800 science | 1 Rocket Launcher III, 1800 Ship Fragment, 250 Reinforced Hull Plate, 160 Power Core, 30 Ancient Control Unit | /wiki/06-Items/Extras.md
Rocket Launcher V | extra, rare | craft 2000000 Thulium, 86400 s | research 864000 s, 864000 science | 1 Rocket Launcher IV, 4000 Ship Fragment, 500 Reinforced Hull Plate, 300 Power Core, 60 Ancient Control Unit | /wiki/06-Items/Extras.md

Lancet II => Lancet III
Lancet III => Freeze Rocket
Lancet III => EMP Rocket
Lancet III => Toxic Rocket
Lancet III => Marking Rocket
Lancet III => Cooldown Rocket
Rivet II => Rivet III => Shield Breaker
Ember II => Ember III
Scatter II => Scatter III
Scatter III => N.U.K.E. => Gravitational N.U.K.E.
Scatter III => Support Rocket
Rocket Launcher II => Rocket Launcher III => Rocket Launcher IV => Rocket Launcher V
```

### CPU {#tree-cpus}

```tree research
Extra Slots CPU I | extra, uncommon | craft 12000 Thulium, 300 s | research 1800 s, 1800 science | 60 Ship Fragment, 3 Power Core, 6 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#extra-slots-cpus
Extra Slots CPU II | extra, rare | craft 30000 Thulium, 600 s | research 36000 s, 36000 science | 120 Ship Fragment, 10 Reinforced Hull Plate, 6 Power Core, 12 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#extra-slots-cpus
Extra Slots CPU III | extra, epic | craft 75000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 240 Ship Fragment, 25 Reinforced Hull Plate, 12 Power Core, 2 Ancient Control Unit, 6 Orvium Reinforced Plate, 4 Dark Matter Plate | /wiki/06-Items/Extras.md#extra-slots-cpus
Base CPU I | extra, uncommon | craft 8000 Thulium, 300 s | research 10800 s, 10800 science | 40 Ship Fragment, 2 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#base-cpus
Base CPU II | extra, rare | craft 20000 Thulium, 600 s | research 36000 s, 36000 science | 100 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 2 Orvium Reinforced Plate, 4 Dark Matter Plate | /wiki/06-Items/Extras.md#base-cpus
Jump CPU | extra, epic | craft 40000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 200 Ship Fragment, 20 Reinforced Hull Plate, 10 Power Core, 3 Ancient Control Unit, 15 Velkonite Reinforced Plate, 10 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#jump-cpu
Auto-Repair CPU | extra, rare | craft 15000 Thulium, 600 s | research 21600 s, 21600 science | 80 Ship Fragment, 8 Reinforced Hull Plate, 4 Power Core, 6 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#auto-repair-cpu
Energetic Wall II | consumable, rare | craft 600 Thulium, 120 s | research 21600 s, 21600 science | 5 Ship Fragment, 1 Power Core | /wiki/06-Items/Extras.md#energetic-wall
Auto-Rocket CPU | extra, rare | craft 20000 Thulium, 900 s | research 36000 s, 36000 science | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 1 Ancient Control Unit, 8 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#auto-rocket-cpu
Mine II | consumable, rare | craft 200 Thulium, 120 s | research 10800 s, 10800 science | 2 Mine I, 3 Ship Fragment, 1 Power Core | /wiki/06-Items/Extras.md#mine
Mine III | consumable, epic | craft 400 Thulium, 300 s | research 21600 s, 21600 science | 2 Mine II, 8 Ship Fragment, 1 Reinforced Hull Plate, 2 Power Core | /wiki/06-Items/Extras.md#mine
Organic Scanner I | extra, rare | craft 20000 Credits, 10000 Thulium, 600 s | research 1800 s, 1800 science | 60 Ship Fragment, 2 Power Core, 1 Ancient Control Unit, 5 Orvium Reinforced Plate | /wiki/06-Items/Extras.md
Organic Scanner II | extra, epic | craft 50000 Credits, 20000 Thulium, 900 s | research 7200 s, 7200 science | 1 Organic Scanner I, 2 Lurker Fang, 2 Angler Lure, 1 Leviathan Scale | /wiki/06-Items/Extras.md

Extra Slots CPU I => Extra Slots CPU II => Extra Slots CPU III
Base CPU I => Base CPU II => Jump CPU
Mine II => Mine III
Organic Scanner I => Organic Scanner II
```

### Defensa {#tree-defence}

```tree research
Testudo Formation | formation, epic | craft 15000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Adamant Formation | formation, epic | craft 18000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Rampart Formation | formation, mythical | craft 77000 Thulium, 900 s | research 172800 s, 172800 science, 20 Dark Matter | 260 Ship Fragment, 26 Reinforced Hull Plate, 13 Power Core, 2 Ancient Control Unit, 14 Velkonite Reinforced Plate, 30 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Sanctum Formation | formation, epic | craft 40000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Redoubt Formation | formation, epic | craft 42000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Cordon Formation | formation, epic | craft 43000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations

Testudo Formation => Sanctum Formation => Rampart Formation
Adamant Formation => Redoubt Formation => Cordon Formation
```

### Ataque y movilidad {#tree-strike-mobility}

```tree research
Bodkin Formation | formation, epic | craft 42000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Asterism Formation | formation, epic | craft 14000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Gemini Formation | formation, mythical | craft 76000 Thulium, 900 s | research 172800 s, 172800 science, 20 Dark Matter | 260 Ship Fragment, 26 Reinforced Hull Plate, 13 Power Core, 2 Ancient Control Unit, 14 Velkonite Reinforced Plate, 30 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Ballista Formation | formation, epic | craft 48000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Stiletto Formation | formation, mythical | craft 92000 Thulium, 900 s | research 172800 s, 172800 science, 20 Dark Matter | 260 Ship Fragment, 26 Reinforced Hull Plate, 13 Power Core, 2 Ancient Control Unit, 14 Velkonite Reinforced Plate, 30 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Shrike Formation | formation, epic | craft 17000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Culler Formation | formation, epic | craft 40000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Auger Formation | formation, epic | craft 41000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Centurion Formation | formation, epic | craft 16000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Gyre Formation | formation, epic | craft 40000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations

Asterism Formation => Bodkin Formation => Ballista Formation
Gemini Formation => Stiletto Formation
Centurion Formation => Shrike Formation => Culler Formation
Gyre Formation => Auger Formation
```

### Blindaje de casco {#tree-hull-plating}

```tree research
Hull Plating II | hull-plating, rare | craft 2500 Thulium, 300 s | research 86400 s, 86400 science, 25 Dark Matter | 1 Hull Plating I, 150 Ship Fragment, 20 Reinforced Hull Plate, 6 Power Core, 5 Dark Matter Plate | /wiki/06-Items/Hull-Plating.md#the-three-platings
Hull Plating III | hull-plating, epic | craft 4000 Thulium, 600 s | research 172800 s, 172800 science, 40 Dark Matter | 1 Hull Plating II, 300 Ship Fragment, 40 Reinforced Hull Plate, 12 Power Core, 1 Ancient Control Unit, 8 Dark Matter Plate | /wiki/06-Items/Hull-Plating.md#the-three-platings

Hull Plating II => Hull Plating III
```

### P.E.T. {#tree-p-e-t}

```tree research
P.E.T. Station I | extra, common | craft 100000 Credits, 2000 Thulium, 300 s | research 10800 s, 10800 science | 25 Ship Fragment, 2 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md
P.E.T. Station II | extra, uncommon | craft 300000 Credits, 4000 Thulium, 600 s | research 36000 s, 36000 science | 1 P.E.T. Station I, 35 Ship Fragment, 6 Reinforced Hull Plate, 2 Power Core, 4 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate | /wiki/06-Items/Extras.md
P.E.T. Station III | extra, rare | craft 1100000 Credits, 12000 Thulium, 900 s | research 86400 s, 86400 science | 1 P.E.T. Station II, 60 Ship Fragment, 6 Reinforced Hull Plate, 4 Power Core, 2 Ancient Control Unit, 4 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate | /wiki/06-Items/Extras.md

P.E.T. Station I => P.E.T. Station II => P.E.T. Station III
```

### Munición láser {#tree-laser-ammo}

```tree research
Ultra Core | ammo, rare | buy 1 Thulium | craft 320 Credits, 687 Thulium, 600 s, x1000 | research 1800 s, 1800 science | 120 Cataclysite, 90 Quorvium, 4 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-ammunition
Experimental Fusion Core | ammo, epic | craft 9058 Credits, 1315 Thulium, 900 s, x1000 | research 14400 s, 14400 science | 140 Cataclysite, 105 Quorvium, 8 Velkonite Reinforced Plate, 1 Orvium Reinforced Plate | /wiki/06-Items/Lasers.md#laser-ammunition
Siphon Battery II | ammo, rare | craft 250 Thulium, 300 s, x1000 | research 3600 s, 3600 science | 1000 Siphon Battery | /wiki/06-Items/Lasers.md#siphon-battery
Antimatter Battery I | ammo, rare | craft 100 Thulium, 600 s, x1000 | research 10800 s, 10800 science | 1000 Siphon Battery II | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo
Antimatter Battery II | ammo, epic | craft 4740 Credits, 75 Thulium, 900 s, x1000 | research 28800 s, 28800 science | 1000 Antimatter Battery I, 3 Dark Matter | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo
Dark Matter Ammo I | ammo, rare | craft 4873 Credits, 987 Thulium, 300 s, x1000 | research 3600 s, 3600 science | 120 Cataclysite, 90 Quorvium, 1 Dark Matter | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo
Dark Matter Ammo II | ammo, epic | craft 200 Thulium, 900 s, x1000 | research 21600 s, 21600 science | 1000 Dark Matter Ammo I, 4 Dark Matter | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo

Ultra Core => Experimental Fusion Core
Siphon Battery II => Antimatter Battery I => Antimatter Battery II
Dark Matter Ammo I => Dark Matter Ammo II
```

### Módulos {#tree-modules}

```tree research
Plating Bar | module, epic | craft 125000 Credits, 750 Thulium, 6000 s | research 54000 s, 20000 science | /wiki/03-Mechanics/Research.md
Shield Block | module, epic | craft 125000 Credits, 750 Thulium, 6000 s | research 54000 s, 20000 science | /wiki/03-Mechanics/Research.md
Absorber T | module, epic | craft 140000 Credits, 840 Thulium, 6720 s | research 61200 s, 22400 science | /wiki/03-Mechanics/Research.md
Shield Pip | module, rare | craft 25000 Credits, 150 Thulium, 1200 s | research 10800 s, 4000 science | /wiki/03-Mechanics/Research.md
Focus Lens | module, epic | craft 135000 Credits, 810 Thulium, 6480 s | research 57600 s, 21600 science | /wiki/03-Mechanics/Research.md
Crit Coil | module, epic | craft 150000 Credits, 900 Thulium, 7200 s | research 64800 s, 24000 science | /wiki/03-Mechanics/Research.md
Penetrator | module, rare | craft 86250 Credits, 518 Thulium, 4140 s | research 36000 s, 13800 science | /wiki/03-Mechanics/Research.md
Drive Line | module, rare | craft 86250 Credits, 518 Thulium, 4140 s | research 36000 s, 13800 science | /wiki/03-Mechanics/Research.md
Loop Engine | module, epic | craft 140000 Credits, 840 Thulium, 6720 s | research 61200 s, 22400 science | /wiki/03-Mechanics/Research.md
Evasion Fin | module, rare | craft 90000 Credits, 540 Thulium, 4320 s | research 39600 s, 14400 science | /wiki/03-Mechanics/Research.md
Flux Cell | module, epic | craft 125000 Credits, 750 Thulium, 6000 s | research 54000 s, 20000 science | /wiki/03-Mechanics/Research.md
Mender | module, epic | craft 150000 Credits, 900 Thulium, 7200 s | research 64800 s, 24000 science | /wiki/03-Mechanics/Research.md
Regen Coil | module, rare | craft 55000 Credits, 330 Thulium, 2640 s | research 25200 s, 8800 science | /wiki/03-Mechanics/Research.md
Aura Bar | module, epic | craft 125000 Credits, 750 Thulium, 6000 s | research 54000 s, 20000 science | /wiki/03-Mechanics/Research.md
```

### Void Forging {#tree-void-forging}

```tree research
Void Alloy | resource, mythical | craft 40000 Credits, 400 Thulium, 300 s | research 86400 s, 86400 science, 10 Dark Matter | 20 Ship Fragment, 7 Reinforced Hull Plate, 2 Velkonite Reinforced Plate, 10 Dark Matter, 3 Revenant Ash | /wiki/06-Items/Resources.md#void-alloy
Void Plate | resource, mythical | craft 100000 Credits, 1000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 14 Reinforced Hull Plate, 4 Power Core, 17 Orvium Reinforced Plate, 3 Dark Matter Plate, 2 Mite Swarm Core, 4 Void Alloy | /wiki/06-Items/Resources.md#void-plate
Abyssal Core | resource, mythical | craft 250000 Credits, 2500 Thulium, 1800 s | research 86400 s, 86400 science, 10 Dark Matter | 10 Power Core, 1 Ancient Control Unit, 2 Lurker Fang, 1 Leviathan Scale, 2 Shade Mask | /wiki/06-Items/Resources.md#abyssal-core
Abyssal Lance | laser, eternal | craft 14000000 Credits, 140000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Helios Beam, 400 Ship Fragment, 112 Reinforced Hull Plate, 40 Power Core, 200 Cataclysite, 40 Dark Matter, 3 Listener Shard, 8 Void Plate, 2 Abyssal Core | /wiki/06-Items/Lasers.md#lasers
Damage Amp V | laser-amp, eternal | craft 7000000 Credits, 70000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Damage Amp IV, 100 Ship Fragment, 28 Reinforced Hull Plate, 100 Cataclysite, 15 Dark Matter, 2 Angler Lure, 3 Void Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp V | laser-amp, eternal | craft 7000000 Credits, 70000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Crit Amp IV, 100 Ship Fragment, 28 Reinforced Hull Plate, 100 Cataclysite, 15 Dark Matter, 2 Angler Lure, 3 Void Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp V | laser-amp, eternal | craft 7000000 Credits, 70000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Penetration Amp IV, 100 Ship Fragment, 28 Reinforced Hull Plate, 60 Cataclysite, 100 Quorvium, 15 Dark Matter, 2 Angler Lure, 3 Void Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Void Aegis Core | shield, eternal | craft 18000000 Credits, 180000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Heavy Shield Core, 300 Ship Fragment, 84 Reinforced Hull Plate, 20 Power Core, 100 Cataclysite, 30 Dark Matter, 5 Revenant Ash, 6 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cores
Capacity Shield Cell V | shield-cell, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Capacity Shield Cell IV, 150 Ship Fragment, 56 Reinforced Hull Plate, 12 Power Core, 80 Cataclysite, 20 Dark Matter, 4 Revenant Ash, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell V | shield-cell, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Absorption Shield Cell IV, 150 Ship Fragment, 56 Reinforced Hull Plate, 12 Power Core, 80 Cataclysite, 20 Dark Matter, 4 Revenant Ash, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cells
Hull Plating IV | hull-plating, eternal | craft 9000000 Credits, 90000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Hull Plating III, 400 Ship Fragment, 140 Reinforced Hull Plate, 30 Power Core, 20 Dark Matter, 2 Leviathan Scale, 5 Void Plate, 1 Abyssal Core | /wiki/06-Items/Hull-Plating.md#the-three-platings
Repair Drone V | extra, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Repair Drone IV, 150 Ship Fragment, 42 Reinforced Hull Plate, 10 Power Core, 10 Dark Matter, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Extras.md#repair-drones
Laser Optics VI | extra, eternal | craft 350000000 Credits, 3500000 Thulium, 14400 s | research 259200 s, 259200 science, 10 Dark Matter | 1 Laser Optics V, 1000 Ship Fragment, 210 Reinforced Hull Plate, 120 Power Core, 56 Orvium Reinforced Plate, 100 Dark Matter, 3 Listener Shard, 20 Void Plate, 3 Abyssal Core | /wiki/06-Items/Extras.md#laser-optics
Engine IV | engine, eternal | craft 18000000 Credits, 180000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Engine III, 300 Ship Fragment, 56 Reinforced Hull Plate, 30 Power Core, 30 Dark Matter, 3 Lurker Fang, 6 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#engines
Impulse Thruster V | thruster, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Impulse Thruster IV, 200 Ship Fragment, 28 Reinforced Hull Plate, 16 Power Core, 15 Dark Matter, 2 Shade Mask, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster V | thruster, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Momentum Thruster IV, 200 Ship Fragment, 28 Reinforced Hull Plate, 16 Power Core, 15 Dark Matter, 2 Shade Mask, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#thrusters
Adaptive Core IV | hybrid-generator, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Adaptive Core III, 200 Ship Fragment, 42 Reinforced Hull Plate, 20 Power Core, 20 Dark Matter, 2 Shade Mask, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Abyssal Drone | drone, eternal | craft 230000000 Credits, 2300000 Thulium, 14400 s | research 259200 s, 259200 science, 10 Dark Matter | 1 Master Drone, 1000 Ship Fragment, 280 Reinforced Hull Plate, 100 Power Core, 100 Dark Matter, 1 Flagship Log, 2 Listener Shard, 15 Void Plate, 4 Abyssal Core | /wiki/06-Items/Drones.md#available-drones
Rivet IV | rocket, eternal | craft 900000 Credits, 9000 Thulium, 600 s, x100 | research 36000 s, 36000 science, 10 Dark Matter | 100 Rivet III, 20 Ship Fragment, 7 Reinforced Hull Plate, 5 Dark Matter, 2 Void Alloy | /wiki/06-Items/Rockets.md#the-twelve-rockets
Lancet IV | rocket, eternal | craft 900000 Credits, 9000 Thulium, 600 s, x100 | research 36000 s, 36000 science, 10 Dark Matter | 100 Lancet III, 20 Ship Fragment, 7 Reinforced Hull Plate, 5 Dark Matter, 2 Void Alloy | /wiki/06-Items/Rockets.md#the-twelve-rockets
Ember IV | rocket, eternal | craft 900000 Credits, 9000 Thulium, 600 s, x100 | research 36000 s, 36000 science, 10 Dark Matter | 100 Ember III, 20 Ship Fragment, 7 Reinforced Hull Plate, 5 Dark Matter, 2 Void Alloy | /wiki/06-Items/Rockets.md#the-twelve-rockets
Scatter IV | rocket, eternal | craft 900000 Credits, 9000 Thulium, 600 s, x100 | research 36000 s, 36000 science, 10 Dark Matter | 100 Scatter III, 20 Ship Fragment, 7 Reinforced Hull Plate, 5 Dark Matter, 2 Void Alloy | /wiki/06-Items/Rockets.md#the-twelve-rockets

Void Alloy => Void Plate
Void Alloy => Abyssal Core
Void Alloy => Rivet IV
Void Alloy => Lancet IV
Void Alloy => Ember IV
Void Alloy => Scatter IV
Void Plate => Abyssal Lance
Void Plate => Damage Amp V
Void Plate => Crit Amp V
Void Plate => Penetration Amp V
Void Plate => Void Aegis Core
Void Plate => Capacity Shield Cell V
Void Plate => Absorption Shield Cell V
Void Plate => Hull Plating IV
Void Plate => Repair Drone V
Void Plate => Laser Optics VI
Void Plate => Engine IV
Void Plate => Impulse Thruster V
Void Plate => Momentum Thruster V
Void Plate => Adaptive Core IV
Void Plate => Abyssal Drone
Abyssal Core => Abyssal Lance
Abyssal Core => Void Aegis Core
Abyssal Core => Capacity Shield Cell V
Abyssal Core => Absorption Shield Cell V
Abyssal Core => Hull Plating IV
Abyssal Core => Repair Drone V
Abyssal Core => Laser Optics VI
Abyssal Core => Engine IV
Abyssal Core => Impulse Thruster V
Abyssal Core => Momentum Thruster V
Abyssal Core => Adaptive Core IV
Abyssal Core => Abyssal Drone
```


<!-- research-tree:end -->

## Diseños de naves y ranuras de blindaje {#ship-technologies}

La familia de Naves de la vista de investigación de tu Skylab tiene dos clases de tecnología que no son fabricaciones. El árbol de arriba las deja fuera, porque lo que abren es una ranura o una conversión, no un objeto.

- **Ranuras de blindaje.** Una tecnología por cada [ranura de blindaje](/wiki/06-Items/Hull-Plating.md#hull-plate-slots) de las cuatro naves que fabricas. Cada una va después de la anterior, la primera tras la tecnología de la propia nave. En el juego, las ranuras de una nave son una sola tarjeta con un punto por ranura.
- **Diseños de naves.** Una tecnología por cada [diseño](/wiki/03-Mechanics/Ship-Designs.md). Cada una necesita la tecnología de su nave y la de la Dark Matter Plate.

Sus tiempos, su Dark Matter y los totales están en la página [Diseños de naves](/wiki/03-Mechanics/Ship-Designs.md#the-technologies).

## Módulos del Skylab {#module-technologies}

La familia Skylab de la vista de investigación tiene otra clase de tecnología que no es una fabricación: los niveles del **Módulo de motores**, del **Módulo de defensa** y del **Módulo de radar**, que desbloquea el nivel quince del Core. Cada nivel tiene su propia tecnología y solo se construye después de ella; el primer nivel de cada módulo no pide Dark Matter y los siguientes piden más con cada nivel. El árbol de arriba los deja fuera, porque lo que abren es un nivel de módulo y no un objeto. Su Dark Matter se suma a los totales de arriba, y [Dark Matter](/wiki/03-Mechanics/Dark-Matter.md) lo cuenta. Sus tiempos y lo que hace cada módulo están en el artículo [Skylab](/wiki/03-Mechanics/Skylab.md).

## Piloto {#pilot-technologies}

La familia Piloto de la vista de investigación tiene tecnologías que no son una fabricación: no hacen nada en el Ensamblaje. La mayoría son **mejoras permanentes** para ti. El árbol de arriba las deja fuera, porque lo que abren es una mejora y no un objeto.

- **Lo que cuestan.** Además de la ciencia y el Dark Matter, una mejora pide **créditos y Thulium**. El Centro lo toma todo cuando empieza la investigación y lo devuelve todo si la cancelas antes de que termine.
- **Se quedan.** Como el resto de tu investigación, estas tecnologías se conservan tras el reinicio, y sus mejoras con ellas.
- **En serie.** Cada nivel necesita el anterior, y un nivel superior sustituye al inferior: la tabla muestra el total que da cada nivel, no lo que añade.
- **Tentempiés eficientes** (Kebab, Pelmeni, Hamburguesa) añaden casco a todas las naves que tienes, en las dos configuraciones.
- **Puerta trasera sellada** sube el límite de carga de todos los cohetes, los compres, los fabriques o los intercambies donde sea.
- **Minería con excavadora** da a una [excavadora gigante](/wiki/03-Mechanics/Giant-Excavator.md) que pones en marcha un porcentaje que conserva hasta que descansa: cada caja que deja contiene más en esa proporción, tanto de Thulium como de mineral, sin importar quién inicie sus siguientes tandas, la reposte o recoja las cajas. La excavadora conserva el porcentaje más alto que se le dio: un piloto con un nivel superior lo sube y un nivel inferior nunca lo baja. El panel de control de la excavadora muestra el porcentaje, quién lo dio y de quién es la tanda.
- **Teoría de campos** sube la parte de cada impacto que absorben tus escudos. Una nave sin escudo no recibe nada.
- **Conocimiento latente** paga puntos de reinicio por cada nivel cuando su investigación termina en el Centro, y otra vez después de cada reinicio ([Cómo ganar puntos de reinicio](/wiki/03-Mechanics/Wipe-Timeline.md#earning-wipe-points)). Además del nivel anterior, pide una parte de las demás tecnologías investigadas (cuentan las del Piloto, no las cinco de Conocimiento latente), las hayas conseguido como las hayas conseguido; la tabla muestra cada parte y cuántas tecnologías son.

<!-- research-pilot:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| Tecnología | Qué da | Necesita antes | Tiempo de investigación | Dark Matter | Créditos | Thulium |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| Tentempiés eficientes: Kebab | +5.000 de casco en todas tus naves | – | 10 h | 10 | 250.000 | 2.500 |
| Tentempiés eficientes: Pelmeni | +10.000 de casco en todas tus naves | Tentempiés eficientes: Kebab | 1 d | 20 | 1.000.000 | 10.000 |
| Tentempiés eficientes: Hamburguesa | +15.000 de casco en todas tus naves | Tentempiés eficientes: Pelmeni | 2 d | 30 | 3.500.000 | 35.000 |
| Puerta trasera sellada I | +25% de límite de carga de cohetes | – | 6 h | 5 | 100.000 | 1.000 |
| Puerta trasera sellada II | +50% de límite de carga de cohetes | Puerta trasera sellada I | 10 h | 10 | 300.000 | 3.000 |
| Puerta trasera sellada III | +100% de límite de carga de cohetes | Puerta trasera sellada II | 1 d | 15 | 750.000 | 7.500 |
| Puerta trasera sellada IV | +150% de límite de carga de cohetes | Puerta trasera sellada III | 2 d | 25 | 1.750.000 | 17.500 |
| Puerta trasera sellada V | +200% de límite de carga de cohetes | Puerta trasera sellada IV | 3 d | 40 | 3.500.000 | 35.000 |
| Minería con excavadora I | +20% de producción de excavadora | – | 1 d | 10 | 500.000 | 5.000 |
| Minería con excavadora II | +30% de producción de excavadora | Minería con excavadora I | 2 d | 20 | 1.500.000 | 15.000 |
| Minería con excavadora III | +40% de producción de excavadora | Minería con excavadora II | 3 d | 30 | 4.000.000 | 40.000 |
| Teoría de campos I | +4% de absorción de escudo | – | 1 d | 20 | 500.000 | 5.000 |
| Teoría de campos II | +7% de absorción de escudo | Teoría de campos I | 2 d | 40 | 1.500.000 | 15.000 |
| Teoría de campos III | +10% de absorción de escudo | Teoría de campos II | 3 d | 60 | 5.000.000 | 50.000 |
| Conocimiento latente I | +50 puntos de reinicio | 20 % de las demás tecnologías (30 de 146) | 1 h | – | – | – |
| Conocimiento latente II | +50 puntos de reinicio | Conocimiento latente I; 40 % de las demás tecnologías (59 de 146) | 1 h | – | – | – |
| Conocimiento latente III | +50 puntos de reinicio | Conocimiento latente II; 60 % de las demás tecnologías (88 de 146) | 1 h | – | – | – |
| Conocimiento latente IV | +50 puntos de reinicio | Conocimiento latente III; 80 % de las demás tecnologías (117 de 146) | 1 h | – | – | – |
| Conocimiento latente V | +50 puntos de reinicio | Conocimiento latente IV; 100 % de las demás tecnologías (146 de 146) | 1 h | – | – | – |

<!-- research-pilot:end -->

## Todas las tecnologías {#all-the-technologies}

<!-- research-technologies:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| Tecnología | Necesita antes | Clase | Tiempo de investigación | Ciencia | Dark Matter |
| :--- | :--- | :--- | ---: | ---: | ---: |
| [Impulse Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | – | A | 30 min | 1.800 | – |
| [Impulse Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | [Impulse Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | B | 3 h | 10.800 | – |
| [Impulse Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Impulse Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | C | 10 h | 36.000 | 10 |
| [Momentum Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | – | A | 30 min | 1.800 | – |
| [Momentum Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | [Momentum Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | B | 3 h | 10.800 | – |
| [Momentum Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Momentum Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | C | 10 h | 36.000 | 10 |
| [Engine III](/wiki/06-Items/Propulsion.md#engines) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Engine II](/wiki/06-Items/Propulsion.md#engines) | B | 3 h | 10.800 | – |
| [Absorption Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | – | A | 30 min | 1.800 | – |
| [Absorption Shield Cell III](/wiki/06-Items/Shields.md#shield-cells) | [Absorption Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | B | 3 h | 10.800 | – |
| [Absorption Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | [Absorption Shield Cell III](/wiki/06-Items/Shields.md#shield-cells), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10 h | 36.000 | 10 |
| [Capacity Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | – | A | 30 min | 1.800 | – |
| [Capacity Shield Cell III](/wiki/06-Items/Shields.md#shield-cells) | [Capacity Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | B | 3 h | 10.800 | – |
| [Capacity Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | [Capacity Shield Cell III](/wiki/06-Items/Shields.md#shield-cells), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10 h | 36.000 | 10 |
| [Heavy Shield Core](/wiki/06-Items/Shields.md#shield-cores) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | B | 3 h | 10.800 | – |
| [Quantum Laser III](/wiki/06-Items/Lasers.md#lasers) | – | B | 3 h | 10.800 | – |
| [Starfire-III](/wiki/06-Items/Lasers.md#lasers) | [Quantum Laser III](/wiki/06-Items/Lasers.md#lasers) | D | 1 d | 86.400 | 10 |
| [Helios Beam](/wiki/06-Items/Lasers.md#lasers) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Starfire-III](/wiki/06-Items/Lasers.md#lasers) | D | 1 d | 86.400 | 10 |
| [Damage Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Damage Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | C | 10 h | 36.000 | 10 |
| [Crit Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Crit Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | C | 10 h | 36.000 | 10 |
| [Laser Damage Booster II](/wiki/06-Items/Boosters.md#active-boosters) | – | B | 3 h | 10.800 | – |
| [Shield Wall Booster II](/wiki/06-Items/Boosters.md#active-boosters) | – | B | 3 h | 10.800 | – |
| [Hull Plating Booster II](/wiki/06-Items/Boosters.md#active-boosters) | – | B | 3 h | 10.800 | – |
| [Master Drone](/wiki/06-Items/Drones.md#available-drones) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10 h | 36.000 | – |
| [Paragon](/wiki/02-Ships/Paragon.md) | – | B | 6 h | 21.600 | – |
| [Ironclad](/wiki/02-Ships/Ironclad.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 1 d | 86.400 | 10 |
| [Storm](/wiki/02-Ships/Storm.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 1 d | 86.400 | 10 |
| [Wraith](/wiki/02-Ships/Wraith.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 2 d | 172.800 | 10 |
| [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | – | D | 1 d | 86.400 | 10 |
| [N.I.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | – | B | 3 h | 10.800 | – |
| [N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | D | 1 d | 86.400 | 10 |
| [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | – | A | 30 min | 1.800 | – |
| [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | C | 10 h | 36.000 | – |
| [Extra Slots CPU III](/wiki/06-Items/Extras.md#extra-slots-cpus) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | D | 1 d | 86.400 | 10 |
| [Base CPU I](/wiki/06-Items/Extras.md#base-cpus) | – | B | 3 h | 10.800 | – |
| [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | [Base CPU I](/wiki/06-Items/Extras.md#base-cpus), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10 h | 36.000 | – |
| [Jump CPU](/wiki/06-Items/Extras.md#jump-cpu) | [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | D | 1 d | 86.400 | 10 |
| [Auto-Repair CPU](/wiki/06-Items/Extras.md#auto-repair-cpu) | – | B | 6 h | 21.600 | – |
| [Testudo Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10 h | 36.000 | 5 |
| [Bodkin Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Asterism Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 d | 86.400 | 13 |
| [Asterism Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10 h | 36.000 | 5 |
| [Gemini Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | D | 2 d | 172.800 | 20 |
| [Adamant Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10 h | 36.000 | 5 |
| [Ballista Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Bodkin Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 d | 86.400 | 13 |
| [Stiletto Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Gemini Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 2 d | 172.800 | 20 |
| [Rampart Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Sanctum Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 2 d | 172.800 | 20 |
| [Sanctum Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Testudo Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 d | 86.400 | 13 |
| [Shrike Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Centurion Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | C | 10 h | 36.000 | 5 |
| [Culler Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Shrike Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 d | 86.400 | 13 |
| [Redoubt Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Adamant Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 d | 86.400 | 13 |
| [Auger Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Gyre Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 d | 86.400 | 13 |
| [Cordon Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Redoubt Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 d | 86.400 | 13 |
| [Centurion Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10 h | 36.000 | 5 |
| [Gyre Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | D | 1 d | 86.400 | 13 |
| [Damage Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | – | A | 30 min | 1.800 | – |
| [Damage Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Damage Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | B | 3 h | 10.800 | – |
| [Crit Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | – | A | 30 min | 1.800 | – |
| [Crit Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Crit Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | B | 3 h | 10.800 | – |
| [Penetration Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | – | A | 30 min | 1.800 | – |
| [Penetration Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Penetration Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | B | 3 h | 10.800 | – |
| [Penetration Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Penetration Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | C | 10 h | 36.000 | 10 |
| [Hull Plating II](/wiki/06-Items/Hull-Plating.md#the-three-platings) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | D | 1 d | 86.400 | 25 |
| [Hull Plating III](/wiki/06-Items/Hull-Plating.md#the-three-platings) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Hull Plating II](/wiki/06-Items/Hull-Plating.md#the-three-platings) | D | 2 d | 172.800 | 40 |
| [Engine II](/wiki/06-Items/Propulsion.md#engines) | – | A | 30 min | 1.800 | – |
| [Adaptive Core II](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | – | A | 30 min | 1.800 | – |
| [Adaptive Core III](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | [Adaptive Core II](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | B | 3 h | 10.800 | – |
| [Energetic Wall II](/wiki/06-Items/Extras.md#energetic-wall) | – | B | 6 h | 21.600 | – |
| [P.E.T. Station I](/wiki/06-Items/Extras.md) | – | B | 3 h | 10.800 | – |
| [P.E.T. Station II](/wiki/06-Items/Extras.md) | [P.E.T. Station I](/wiki/06-Items/Extras.md) | C | 10 h | 36.000 | – |
| [P.E.T. Station III](/wiki/06-Items/Extras.md) | [P.E.T. Station II](/wiki/06-Items/Extras.md) | D | 1 d | 86.400 | – |
| [Auto-Rocket CPU](/wiki/06-Items/Extras.md#auto-rocket-cpu) | – | C | 10 h | 36.000 | – |
| [Ultra Core](/wiki/06-Items/Lasers.md#laser-ammunition) | – | A | 30 min | 1.800 | – |
| [Experimental Fusion Core](/wiki/06-Items/Lasers.md#laser-ammunition) | [Ultra Core](/wiki/06-Items/Lasers.md#laser-ammunition) | B | 4 h | 14.400 | – |
| [Siphon Battery II](/wiki/06-Items/Lasers.md#siphon-battery) | – | A | 1 h | 3.600 | – |
| [Antimatter Battery I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | [Siphon Battery II](/wiki/06-Items/Lasers.md#siphon-battery) | B | 3 h | 10.800 | – |
| [Antimatter Battery II](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | [Antimatter Battery I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | C | 8 h | 28.800 | – |
| [Dark Matter Ammo I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | – | A | 1 h | 3.600 | – |
| [Dark Matter Ammo II](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | [Dark Matter Ammo I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | B | 6 h | 21.600 | – |
| [Lancet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30 min | 1.800 | – |
| [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3 h | 10.800 | – |
| [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30 min | 1.800 | – |
| [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3 h | 10.800 | – |
| [Ember II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30 min | 1.800 | – |
| [Ember III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Ember II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3 h | 10.800 | – |
| [Scatter II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30 min | 1.800 | – |
| [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Scatter II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3 h | 10.800 | – |
| [Freeze Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4 h | 14.400 | – |
| [EMP Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4 h | 14.400 | – |
| [Shield Breaker](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 6 h | 21.600 | – |
| [Toxic Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4 h | 14.400 | – |
| [Marking Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4 h | 14.400 | – |
| [Cooldown Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | C | 8 h | 28.800 | – |
| [Gravitational N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | [N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | D | 1 d | 86.400 | 10 |
| [Support Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 6 h | 21.600 | – |
| [Rocket Launcher II](/wiki/06-Items/Extras.md) | – | D | 2 d | 172.800 | – |
| [Rocket Launcher III](/wiki/06-Items/Extras.md) | [Rocket Launcher II](/wiki/06-Items/Extras.md) | D | 4 d | 345.600 | – |
| [Rocket Launcher IV](/wiki/06-Items/Extras.md) | [Rocket Launcher III](/wiki/06-Items/Extras.md) | D | 7 d | 604.800 | – |
| [Rocket Launcher V](/wiki/06-Items/Extras.md) | [Rocket Launcher IV](/wiki/06-Items/Extras.md) | D | 10 d | 864.000 | – |
| [Mine II](/wiki/06-Items/Extras.md#mine) | – | B | 3 h | 10.800 | – |
| [Mine III](/wiki/06-Items/Extras.md#mine) | [Mine II](/wiki/06-Items/Extras.md#mine) | B | 6 h | 21.600 | – |
| [Laser Optics I](/wiki/06-Items/Extras.md#laser-optics) | – | B | 3 h | 10.800 | – |
| [Laser Optics II](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics I](/wiki/06-Items/Extras.md#laser-optics) | B | 6 h | 21.600 | – |
| [Laser Optics III](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics II](/wiki/06-Items/Extras.md#laser-optics) | C | 10 h | 36.000 | – |
| [Laser Optics IV](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics III](/wiki/06-Items/Extras.md#laser-optics) | D | 16 h | 57.600 | – |
| [Laser Optics V](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics IV](/wiki/06-Items/Extras.md#laser-optics) | D | 1 d | 86.400 | – |
| [Miyuki](/wiki/02-Ships/Miyuki.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 1 d | 86.400 | 10 |
| [Miyuki II](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki](/wiki/02-Ships/Miyuki.md) | D | 1 d | 86.400 | 10 |
| [Miyuki III](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki II](/wiki/02-Ships/Miyuki.md) | D | 1 d | 86.400 | 10 |
| [Miyuki IV](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki III](/wiki/02-Ships/Miyuki.md) | D | 2 d | 172.800 | 10 |
| [Miyuki V](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki IV](/wiki/02-Ships/Miyuki.md) | D | 2 d | 172.800 | 10 |
| [Organic Scanner I](/wiki/06-Items/Extras.md) | – | A | 30 min | 1.800 | – |
| [Organic Scanner II](/wiki/06-Items/Extras.md) | [Organic Scanner I](/wiki/06-Items/Extras.md) | B | 2 h | 7.200 | – |
| [Plating Bar](/wiki/03-Mechanics/Research.md) | – | D | 15 h | 20.000 | – |
| [Shield Block](/wiki/03-Mechanics/Research.md) | – | D | 15 h | 20.000 | – |
| [Absorber T](/wiki/03-Mechanics/Research.md) | – | D | 17 h | 22.400 | – |
| [Shield Pip](/wiki/03-Mechanics/Research.md) | – | B | 3 h | 4.000 | – |
| [Focus Lens](/wiki/03-Mechanics/Research.md) | – | D | 16 h | 21.600 | – |
| [Crit Coil](/wiki/03-Mechanics/Research.md) | – | D | 18 h | 24.000 | – |
| [Penetrator](/wiki/03-Mechanics/Research.md) | – | C | 10 h | 13.800 | – |
| [Drive Line](/wiki/03-Mechanics/Research.md) | – | C | 10 h | 13.800 | – |
| [Loop Engine](/wiki/03-Mechanics/Research.md) | – | D | 17 h | 22.400 | – |
| [Evasion Fin](/wiki/03-Mechanics/Research.md) | – | D | 11 h | 14.400 | – |
| [Flux Cell](/wiki/03-Mechanics/Research.md) | – | D | 15 h | 20.000 | – |
| [Mender](/wiki/03-Mechanics/Research.md) | – | D | 18 h | 24.000 | – |
| [Regen Coil](/wiki/03-Mechanics/Research.md) | – | C | 7 h | 8.800 | – |
| [Aura Bar](/wiki/03-Mechanics/Research.md) | – | D | 15 h | 20.000 | – |
| [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | – | D | 1 d | 86.400 | 10 |
| [Void Plate](/wiki/06-Items/Resources.md#void-plate) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | D | 1 d | 86.400 | 10 |
| [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core) | [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | D | 1 d | 86.400 | 10 |
| [Abyssal Lance](/wiki/06-Items/Lasers.md#lasers) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Helios Beam](/wiki/06-Items/Lasers.md#lasers), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2 d | 172.800 | 10 |
| [Damage Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Damage Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 d | 86.400 | 10 |
| [Crit Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Crit Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 d | 86.400 | 10 |
| [Penetration Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Penetration Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 d | 86.400 | 10 |
| [Void Aegis Core](/wiki/06-Items/Shields.md#shield-cores) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Heavy Shield Core](/wiki/06-Items/Shields.md#shield-cores), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2 d | 172.800 | 10 |
| [Capacity Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Capacity Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 d | 86.400 | 10 |
| [Absorption Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | [Absorption Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells), [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 d | 86.400 | 10 |
| [Hull Plating IV](/wiki/06-Items/Hull-Plating.md#the-three-platings) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Hull Plating III](/wiki/06-Items/Hull-Plating.md#the-three-platings), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2 d | 172.800 | 10 |
| [Repair Drone V](/wiki/06-Items/Extras.md#repair-drones) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 d | 86.400 | 10 |
| [Laser Optics VI](/wiki/06-Items/Extras.md#laser-optics) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Laser Optics V](/wiki/06-Items/Extras.md#laser-optics), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 3 d | 259.200 | 10 |
| [Engine IV](/wiki/06-Items/Propulsion.md#engines) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Engine III](/wiki/06-Items/Propulsion.md#engines), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2 d | 172.800 | 10 |
| [Impulse Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Impulse Thruster IV](/wiki/06-Items/Propulsion.md#thrusters), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 d | 86.400 | 10 |
| [Momentum Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Momentum Thruster IV](/wiki/06-Items/Propulsion.md#thrusters), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 d | 86.400 | 10 |
| [Adaptive Core IV](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Adaptive Core III](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 d | 86.400 | 10 |
| [Abyssal Drone](/wiki/06-Items/Drones.md#available-drones) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Master Drone](/wiki/06-Items/Drones.md#available-drones), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 3 d | 259.200 | 10 |
| [Rivet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10 h | 36.000 | 10 |
| [Lancet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10 h | 36.000 | 10 |
| [Ember IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Ember III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10 h | 36.000 | 10 |
| [Scatter IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10 h | 36.000 | 10 |

Las clases, por tiempo de investigación:

| Clase | Tiempo de investigación | Tecnologías | Una tras otra | Ciencia | Dark Matter |
| :--- | :--- | ---: | ---: | ---: | ---: |
| A | 30 min a 1 h | 18 | 10 h | 36.000 | 0 |
| B | 2 h a 6 h | 39 | 6 d 1 h | 515.200 | 0 |
| C | 7 h a 10 h | 27 | 10 d 23 h | 886.000 | 135 |
| D | 11 h a 10 d | 63 | 93 d 5 h | 7.696.800 | 559 |
| Todas |  | 147 | 110 d 15 h | 9.134.000 | 694 |

Investigado una tecnología tras otra, el árbol entero tarda 110 d 15 h. Con el impulso activo todo el tiempo tarda 55 d 7 h 30 min, que son 56 impulsos y 280.000 Thulium; la ciencia es la misma.

<!-- research-technologies:end -->

## Las CPU {#the-cpus}

Las CPU nuevas también se investigan aquí y luego se fabrican en Ensamblaje. La misma tabla y las mismas notas están en la página de [Extras](/wiki/06-Items/Extras.md#research-cpus).

<!-- research-cpus:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| CPU | Tiempo de investigación | Necesita antes | Thulium para fabricar | Tiempo de fabricación |
| :--- | :--- | :--- | ---: | ---: |
| [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | 30 min | – | 12.000 | 5 min |
| [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | 10 h | [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | 30.000 | 10 min |
| [Extra Slots CPU III](/wiki/06-Items/Extras.md#extra-slots-cpus) | 1 d | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | 75.000 | 15 min |
| [Base CPU I](/wiki/06-Items/Extras.md#base-cpus) | 3 h | – | 8.000 | 5 min |
| [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | 10 h | [Base CPU I](/wiki/06-Items/Extras.md#base-cpus), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | 20.000 | 10 min |
| [Jump CPU](/wiki/06-Items/Extras.md#jump-cpu) | 1 d | [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | 40.000 | 15 min |
| [Auto-Repair CPU](/wiki/06-Items/Extras.md#auto-repair-cpu) | 6 h | – | 15.000 | 10 min |
| [Energetic Wall II](/wiki/06-Items/Extras.md#energetic-wall) | 6 h | – | 600 | 2 min |
| [Auto-Rocket CPU](/wiki/06-Items/Extras.md#auto-rocket-cpu) | 10 h | – | 20.000 | 15 min |
| [Mine II](/wiki/06-Items/Extras.md#mine) | 3 h | – | 200 | 2 min |
| [Mine III](/wiki/06-Items/Extras.md#mine) | 6 h | [Mine II](/wiki/06-Items/Extras.md#mine) | 400 | 5 min |
| [Organic Scanner I](/wiki/06-Items/Extras.md) | 30 min | – | 10.000 | 10 min |
| [Organic Scanner II](/wiki/06-Items/Extras.md) | 2 h | [Organic Scanner I](/wiki/06-Items/Extras.md) | 20.000 | 15 min |

Ninguna se vende en la tienda: investiga la tecnología y luego fabrica la CPU en Ensamblaje. Pasa el cursor por una CPU en su árbol para ver qué pide Ensamblaje para fabricarla.

### Extra Slots CPUs

- **Qué hacen.** La Extra Slots CPU I, II y III dan a cada nave 3, 5 y 7 ranuras de extra más, es decir, 6, 8 y 10 en total en una nave que tiene 3 propias, y 5, 7 y 9 en una que tiene 2. Una CPU superior sustituye a la anterior: la II no se suma a la I.
- **Se instala, no se lleva.** Una Extra Slots CPU no es un objeto: cuando la recoges en Ensamblaje se instala sola en tu Skylab, para todas las naves en las dos configuraciones, y no ocupa ninguna ranura. Se conserva tras el reinicio.
- **En orden.** Fabrícalas una tras otra: la II solo cuando la I está instalada, la III solo cuando la II está instalada; hasta entonces Ensamblaje te dice cuál instalar primero. Las tres cuestan 117.000 Thulium en total: 12.000, 30.000 y 75.000.

### Jump CPU

- **Qué hace.** Salta con tu nave a cualquier sector de corporación de tu mundo, tanto de tu propia corporación como de las demás, con sus sectores base incluidos (`M`, `T` y `G`, sectores 1 a 4), por **500 Thulium** cada salto. No tiene límite de usos: solo pagas el Thulium. Nunca lleva a un sector de peligro (`DS`) ni a un sector neutral (`N`).
- **El salto.** Pulsa la ranura JMP, elige el sector en el mapa del Sistema estelar y confirma: la nave se carga durante 5 segundos y luego llega a una puerta de ese sector, protegida como tras cualquier salto de puerta. La CPU se enfría durante 30 segundos tras tu llegada.
- **No en combate.** No puede empezar dentro de los 10 segundos posteriores a disparar o recibir un golpe, y un disparo o un golpe mientras se carga cancela el salto; entonces no se paga nada. No puedes saltar camuflado.
- **No desde un sector neutral:** un piloto que esté en un sector neutral o no tenga corporación no puede usarla.
- Puede salir de un sector de peligro cuando no estás en combate.

### Base CPUs

- **Qué hacen.** Teletransportan tu nave a la base de tu corporación, a la zona segura que rodea su estación (`M-1`, `T-1` o `G-1`, el sector con Mission Control), sin coste de Thulium. Las inicias desde la ranura BSE de la barra rápida.
- **No en combate.** Una carga de 10 segundos, la misma para ambas. No puede empezar dentro de los 10 segundos posteriores a disparar o recibir un golpe, ni estando camuflado ni cuando ya estás dentro de la zona segura de tu base, y un disparo o un golpe mientras se carga la cancela.

| CPU | Usos | Enfriamiento |
| :--- | ---: | ---: |
| [Base CPU I](/wiki/06-Items/Extras.md#base-cpus) | 10 | 10 min |
| [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | 25 | 5 min |

- **Se gasta, no se recarga.** Cada uso consume uno de los usos de la CPU, y una CPU sin usos restantes desaparece: fabrica otra. Si llevas las dos puestas, se usa primero la mejor (II).

### Auto-Repair CPU

- **Qué hace.** Lanza por sí sola el Repair Drone que llevas en las ranuras de extra, siempre que pudieras haberlo lanzado a mano: tu casco no está lleno, el dron no está ya fuera y han pasado 10 segundos desde el último golpe. No hay ningún nivel de casco que configurar.
- Ocupa una ranura de extra propia y no hace nada sin un Repair Drone en una ranura de extra de la misma configuración. Nunca lanza un Repair Drone de una ranura de habilidad (ese es el botón Emergency Repair).
- **Si detienes el dron a mano,** la CPU lo deja en paz hasta que tu casco vuelva a estar lleno o hasta que lo lances tú.

### Auto-Rocket CPU

- **Qué hace.** Mientras esté en ON y estés en un combate (tus láseres apuntan a un alienígena, a un piloto enemigo o a un asteroide), lanza por sí sola tu cohete activo, el último que lanzaste, contra ese objetivo, siempre que una pulsación de la tecla Disparar cohete funcionaría: el temporizador de los cohetes está listo y te queda uno. El servidor comprueba cada lanzamiento como comprueba los tuyos. Contra un asteroide gasta cohetes igual que contra una nave, así que ponla en OFF mientras solo mines.
- **El interruptor.** Equípala en una ranura de Extras y pulsa su ranura ARL para ponerla en ON u OFF. Empieza en OFF y se queda como la dejaste, también cuando vuelves a iniciar sesión. La ranura dice ON u OFF y brilla cuando la CPU lanza.
- **Lo que nunca hace.** Nunca elige un objetivo, nunca lanza desde una zona segura ni mientras estás camuflado, y nunca lanza una N.U.K.E. ni una N.I.K.E. Un cohete que lances tú siempre funciona. Si pasan 3 minutos sin pulsar una tecla, hacer clic ni mover el ratón, espera a que hagas algo.
- **Sin cohetes.** Te avisa una vez y vuelve a lanzar en cuanto tengas más.


<!-- research-cpus:end -->
