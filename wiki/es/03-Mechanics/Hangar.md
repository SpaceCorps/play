<!-- wiki-i18n source: b26f72571d8cb3c2 -->
<!-- wiki-i18n title: Hangar -->
# El hangar en vuelo {#the-hangar-in-flight}

No tienes que volver a la base para cambiar de nave. Desde dentro de una zona segura puedes abrir la ventana **Hangar** (el botón del almacén en la barra de herramientas de arriba a la izquierda) y cambiar lo que llevas equipado, pasar a la otra configuración o pilotar otra nave que tengas, sin salir del juego. La ventana es la página Hangar de la estación, con las mismas ranuras, estadísticas e inventario, en una ventana sobre el juego. Consulta [Inventario y equipamiento](/wiki/03-Mechanics/Inventory.md) para saber cómo se instalan los objetos.

![The Hangar window in flight, opened at the station on its Drones view: the drones, the list of drone formations and the inventory](../../img/wiki-img/shots/hangar-window.jpg)

## Cuándo está abierto {#when-it-is-open}

Solo se permite un cambio mientras se cumplan todas estas condiciones:

- **Te protege una zona segura.** La estación de cada base de origen y cada portal tienen un anillo protector (consulta [Combate](/wiki/03-Mechanics/Combat.md)); la estación de Mission Control de un sector fronterizo no tiene ninguno. Dentro de él te protege cuando han pasado 5 segundos desde que te impactaron y 15 desde que disparaste.
- **Llevas fuera de combate unos segundos más**: **10** por defecto. Importa cuando llegas protegido de inmediato, por un portal, con un combate a tus espaldas.
- No estás camuflado, ni dentro de la ventana de tu propio EMP, ni cerca del [agujero negro](/wiki/03-Mechanics/Black-Hole.md), y no tienes ningún cohete tuyo todavía en el aire.

Las reparaciones en curso no te lo impiden. En cualquier otro lugar la ventana Hangar se abre igualmente, pero es de solo lectura. Un cartel ámbar explica el motivo y cuenta los segundos hacia atrás cuando se trata de una espera («Estabas en combate hace un momento. Espera 6 s para cambiar tu nave.»). El servidor también lo hace cumplir, así que nada puede cambiar una nave fuera de una zona segura.

## Qué puedes cambiar {#what-you-can-change}

- **Equipar y desequipar cualquier cosa**, en todos los tipos de ranura: láseres, generadores (escudos, motores, núcleos adaptativos), lanzacohetes, extras, ranuras de habilidad, ranuras de dron y ranuras de blindaje, y los amplificadores, células y propulsores instalados en ellos. Arrastra los objetos a las ranuras o haz clic en ellos, igual que en la estación. Tu nave se actualiza al instante: estadísticas, láseres, habilidades y barra rápida.
- **Desequipar todo.** El botón **Desequipar todo**, al final de la columna izquierda del Hangar (en la estación está lejos de **Jugar** a propósito, para que un clic dirigido a Jugar nunca vacíe tu nave), vacía de una vez la configuración que muestra la vista **Nave**: los láseres, escudos, motores, núcleos adaptativos, lanzacohetes, extras y ranuras de habilidad **y los láseres y escudos en las ranuras de tus drones**, con los amplificadores, células y propulsores instalados en ellos. Todo vuelve a tu inventario, entero o nada. Tus **drones siguen siendo tuyos** (un dron nunca se instala en una nave, así que no hay nada que quitarle) y la **formación de drones** que llevas sigue puesta. La otra configuración no se toca. En vuelo rigen las reglas de cualquier cambio: desde una zona segura, fuera de combate. La vista **Drones** tiene un botón propio que vacía solo las ranuras de los drones.
- **Cualquiera de las dos configuraciones.** Puedes preparar la Config. 2 mientras vuelas con la Config. 1 y después cambiar con la tecla Cambiar config. Un botón **Volar con config.** del hangar hace el mismo cambio.
- **Cualquier nave.** Activa otra nave y la pilotas desde donde estás. El modelo de tu nave cambia delante de todos los que están cerca.
- **Un escudo, un motor o un núcleo adaptativo nuevo empieza vacío**, como en la estación: la carga de escudo de su configuración está vacía hasta que se recarga.
- **Formaciones de drones.** La vista Drones lista bajo tus drones las formaciones que tienes. No se equipan: en vuelo arrastras una desde la lista de Formaciones de la barra rápida a una ranura, y el clic o la tecla de esa ranura la lleva, con la misma espera de 2 segundos que en cualquier sitio, también dentro de una zona segura ([Formaciones de drones](/wiki/03-Mechanics/Formations.md)).
- **Lanzacohetes.** La tarjeta **Lanzacohetes** de la vista **Nave** tiene una ranura en todas las naves y dos en la Protosaur y las Ironclad. Un lanzacohetes II a V solo funciona mientras está en ella: arrástralo a la ranura o haz clic en él. Una ranura vacía dispara como el RL1 integrado, y cada configuración tiene sus propias ranuras ([Cohetes](/wiki/06-Items/Rockets.md#firing)).
- **Extras.** Las cuatro naves normales, la Protos, la Kitefin, la Ostirion y la Nomad (con las que empiezas o que compras), tienen 2 ranuras de extra en cada configuración; las cuatro naves que fabricas en Ensamblaje, la Paragon, la Ironclad, la Wraith y la Storm, tienen 3. Las Extra Slots CPU de tu Skylab suman 3, 5 o 7 más: 5, 7 o 9 en las normales y 6, 8 o 10 en las fabricadas ([Extras](/wiki/06-Items/Extras.md#extra-slots-cpus)). Con la 0.4.10, un tercer extra en una nave normal se desequipó y pasó a tu inventario: no se borró nada y recibiste un mensaje en el chat.
- **Blindaje de casco.** Todas las naves tienen [ranuras de blindaje](/wiki/06-Items/Hull-Plating.md#hull-plate-slots) para el blindaje de casco: las cuatro naves de la Tienda tienen 3, abiertas desde el principio, y las naves que fabricas tienen más, cada una bloqueada hasta que la investigas en el Skylab. Un blindaje que pones o quitas conserva tu proporción de casco, y sigue puesto cuando cambias de configuración.
- **Aspecto.** La sección **Aspecto** de la vista Nave, después del blindaje de casco, y el cuadro **Pintura de los drones** de la vista Drones abren el **Guardarropa**, donde pruebas skins, auras y estelas en tu nave mientras gira antes de ponértelos. Donde se puede cambiar el equipo, también se puede cambiar el aspecto ([Cosméticos](/wiki/06-Items/Cosmetics.md)).
- **P.E.T.s.** La vista **P.E.T.** contiene la Cuna, donde un Cluster Chunk y una Orvium Reinforced Plate se convierten en un P.E.T., la P.E.T. Station (sus plazas, dónde está equipada y si está en ON) y el cruce. En vuelo la Cuna funciona (ensamblar, recoger, cruzar y liberar), pero acoplar y desacoplar solo se puede con la nave posada en una estación ([P.E.T.s](/wiki/03-Mechanics/Pets.md)).

Vender no forma parte de la ventana: el martillo que abre la [Subasta](/wiki/03-Mechanics/Auction.md) pertenece al Hangar de la estación, y la propia Subasta es una página de la estación.

La página **Builds** de la Biblioteca puede importar lo que está equipado en una de tus naves, en cualquiera de las dos configuraciones, como un build que puedes editar, calcular, guardar en tu cuenta y compartir ([Builds](/wiki/01-General/Recipe-Book.md#import)).

## Cambiar de nave {#changing-ship}

La nave a la que cambias tiene **el casco y los escudos que tenía** la última vez que la pilotaste, exactamente como si hubieras iniciado un vuelo con ella. El anillo no repara, así que cambiar de nave nunca te cura: la nave que dejas conserva el daño que tiene y vuelve con él. Una nave destruida no se puede pilotar hasta que la repares, lo cual es gratis y la devuelve con un máximo de 10.000 de casco y sin escudo, como una reaparición.

Lo que es tuyo sigue siendo tuyo: tu munición, tus cohetes y su temporizador, las recargas de tus habilidades, tus potenciadores, tu XP y tus Slave Drones. Lo que pertenecía a la nave termina: un Shield Surge o un Afterburner en marcha, las reparaciones, tu fijación de objetivo, tu ataque y el rumbo que seguías. Lo instalado se queda en la nave en la que está instalado.

## Equipamientos {#loadouts}

La barra **Equipamientos** bajo el tablero de naves de la página Hangar guarda la nave que miras, con todo lo que lleva instalado, y devuelve uno guardado en un solo paso. En la ventana sigue las reglas de esta página: una zona segura y unos segundos fuera de combate, y una hoja muestra lo que va a cambiar antes de que cambie nada. Los objetos de un equipamiento están bloqueados ([Equipamientos](/wiki/03-Mechanics/Loadouts.md)). En una partida de la [Arena](/wiki/03-Mechanics/Arena.md) tu equipo se copia cuando se abre la partida.

## El reinicio y tus naves {#the-wipe-and-your-ships}

El reinicio conserva **todas las naves que tienes**, con el casco entero y los escudos vacíos. Qué nave conserva lo que lleva montado lo decide el [Alijo de Transporte](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-).

La única nave que bloqueas en el Alijo conserva su equipo y, tras el reinicio, pasa a ser tu nave activa; si no hay ninguna bloqueada, tu nave activa conserva su equipo. Una nave bloqueada se marca con un candado en el Hangar y no se puede equipar, desequipar, convertir ni volar mientras esté bloqueada; puedes desbloquearla en el Alijo de Transporte antes del reinicio. Desde el día 26 de la temporada, cada tarjeta de nave dice si la nave conserva su equipo en el reinicio o se queda sin él.

## Peticiones desde otras herramientas {#requests-from-other-tools}

El servidor también permite cambiar el hangar solo desde una zona segura: equipar, desequipar, eliminar un objeto, reparar una nave o activar otra mientras vuelas responde «Solo puedes cambiar tu nave dentro de una zona segura.» El cambio de configuración es la excepción y funciona en cualquier sitio (una vez cada 5 segundos).
