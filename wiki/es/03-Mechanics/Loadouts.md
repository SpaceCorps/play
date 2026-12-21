<!-- wiki-i18n source: 845b8be3ae0b697e -->
<!-- wiki-i18n title: Equipamientos -->
# Equipamientos {#loadouts}

Un **equipamiento** es una nave y **todo lo que lleva instalado**, guardado por objeto: láseres, escudos, motores y Núcleos Adaptativos con sus amplificadores, celdas e impulsores, extras, huecos de habilidad, placas de casco, drones con su formación, la barra rápida y el nivel de forja y los encantamientos de cada pieza. La munición y los cohetes que llevas se guardan por nombre y cantidad. Aplícalo y la nave tiene el mismo equipo y las mismas estadísticas. Puedes guardar **30 equipamientos**, cada uno con un nombre de hasta 40 caracteres.

**En un minuto**

- En la página **Hangar**, la barra **Equipamientos** bajo el tablero de naves guarda la nave que miras y aplica uno guardado.
- Un objeto de un equipamiento está **bloqueado**: no se puede vender, poner en la Subasta, entregar como donante de una fusión de la Forja ni borrar. Lo único que aún puede gastarlo es una **mejora de equipo en Ensamblaje**: pregunta antes y luego los equipamientos reciben la pieza mejorada. Cualquier objeto suelto también puede recibir un **candado**, que también lo impide.
- **Aplicar** muestra primero lo que cambiaría. En una nave solo hay un equipamiento a la vez.
- En una partida de la [Arena](/wiki/03-Mechanics/Arena.md) tu equipo se **copia** cuando se abre la partida, así que nada de él puede perderse.

## Guardar y aplicar {#saving-and-applying}

- **Guardar** conserva la nave tal como está con un nombre que escribes. La **tecla C** conserva sus dos configuraciones: por defecto se guardan **Ambas**, o solo la **Config. 1** o la **Config. 2**. Los objetos siguen siendo tuyos.
- **Aplicar** abre una hoja con lo que **va a la nave**, lo que **sale**, lo que **se queda en el equipamiento**, lo que **sale de otra nave tuya** y lo que **ya no está**, y solo su botón **Aplicar** cambia la nave. En la nave propia del equipamiento cada objeto vuelve a su hueco. En **otro casco** los objetos más fuertes que caben ocupan los huecos y el resto se queda en el equipamiento: cinco láseres en una Protos con dos huecos de láser montan los dos mejores, en una nave mayor los cinco. Las estadísticas entonces difieren de las de la nave original.
- **Un objeto está en una nave a la vez.** Aplicar quita objetos de la nave en la que estaban, y la hoja lo dice.
- Aplicar sigue las reglas propias del Hangar: una **zona segura** y unos segundos fuera de combate ([El Hangar en vuelo](/wiki/03-Mechanics/Hangar.md#when-it-is-open)). El cambio de la tecla C entre las dos configuraciones no lo alteran los equipamientos.
- El **aspecto** que guardaste se vuelve a poner donde es tuyo y encaja en la nave.
- **Renombrar**, **Sobrescribir** (el equipamiento pasa a contener lo que tiene la nave ahora) y **Borrar** preguntan antes. Borrar un equipamiento no vende ni pierde nada: sus objetos se desbloquean, salvo que otro equipamiento o un candado los retenga.

## Objetos bloqueados {#locked-items}

Un objeto está **bloqueado** mientras esté en **cualquier** equipamiento o bajo un **candado**. El mismo objeto puede estar en varios equipamientos, y sigue bloqueado hasta que salga de todos. Una pequeña marca en su casilla dice por qué: **Con candado**, **En un equipamiento** o ambas. El botón del candado aparece al pasar el ratón: ponerlo o quitarlo. La munición, los cohetes y los recursos vienen en pilas y no pueden llevar candado.

El rechazo es el mismo en todas partes: *Ese objeto está bloqueado en un equipamiento o con un candado. Desbloquéalo primero.* Cubre la Subasta, el donante de una fusión de la Forja, el borrado del Hangar y todo uso de una pieza con **candado** (también la mejora de un dron). Subir grado, afinar, recolocar y reparar en la Forja cambian una pieza sin gastarla, así que nunca necesitaron el bloqueo.

El inventario tiene **chips** para filtrar por ello: **Todos**, **Bloqueados**, **En un equipamiento**, **Candado** y **Libres**. También tiene un menú de **rareza**, un menú de **nivel de forja**, **Comparar** (elige dos objetos para verlos lado a lado) y **Filtros**, combinaciones guardadas de estos ([Inventario y equipo](/wiki/03-Mechanics/Inventory.md)).

### Mejorar una pieza que está en un equipamiento {#upgrading-a-piece-in-a-loadout}

Una mejora de equipo en Ensamblaje ([Mejoras de módulos](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly): un Damage Amp III en un Damage Amp IV, un Starfire-III en un Helios Beam) gasta una pieza y crea una nueva. Si la pieza que elegiste está en equipamientos, Ensamblaje **pregunta antes** y los nombra (los cinco primeros, luego «y N más»). Si dices que sí, el trabajo empieza como siempre, con el mismo precio y el mismo tiempo.

- **Cuando la recoges,** cada equipamiento que tenía la pieza antigua pasa a tener la nueva, en la **misma ranura** de la misma configuración y con los **mismos módulos** (un láser conserva los amplificadores guardados con él). La pieza nueva queda bloqueada en ellos desde el momento en que existe.
- **Mientras el trabajo está en marcha,** esos equipamientos no tienen pieza en esa ranura: al aplicar uno, la pieza aparece como «ya no está». Conservan el sitio para la pieza nueva y nada se marca como perdido.
- **Si cancelas el trabajo,** la pieza antigua vuelve y los equipamientos la siguen. Un trabajo que sigue en espera cuando llega el reinicio lo cancela el propio reinicio de la misma manera.
- **Sigue rechazado:** una pieza con **candado**, una pieza **puesta en una nave** (quítala antes: la pieza mejorada vuelve suelta y el equipamiento la pone otra vez cuando lo aplicas) y un láser, escudo, motor o núcleo con módulos **realmente montados**. Un láser cuyos amplificadores solo están guardados en un equipamiento sí se puede mejorar.

## Poder {#power}

Cada equipamiento muestra su **Poder**: lo fuerte que es el equipo en un combate, calculado por el servidor a partir del daño, escudo, casco y velocidad reales con los niveles de forja y los encantamientos. **Tu progresión también cuenta:** tus destrezas de piloto, tu clase, tu copiloto, tus bifurcaciones y los módulos instalados en la cuadrícula del tipo de nave cambian esas cifras, así que el mismo equipo puede caer en una categoría más alta si el piloto ha progresado. El kit de nave, el Flux y las habilidades no cuentan en el Poder. La **categoría** (**Inicial**, **Medio** o **Avanzado**) es el intervalo en que cae. Los torneos pueden limitar la categoría de Poder ([Torneos](/wiki/03-Mechanics/Tournaments.md#gear-rules)); Competitivo no tiene límite de equipo.

## Después de un reinicio {#after-a-wipe}

El equipamiento, su nombre, nave, disposición de huecos, habilidades, drones, formación y barra rápida **sobrevive al reinicio**; sus **objetos siguen las reglas propias del reinicio** ([El reinicio y tus naves](/wiki/03-Mechanics/Hangar.md#the-wipe-and-your-ships)). Lo que ya no está aparece como **«n objetos ya no están»**, y la tarjeta **Para reponer lo que falta** pone precio a la reposición en créditos, Thulium y materiales con tu descuento de la Tienda (los niveles de forja no están incluidos; si también falta la nave, se suma su precio).

## Builds

Una **build** es la forma compartible de un equipo (nombres de objetos); un equipamiento es la forma que posees (objeto por objeto). **Guardar como equipamiento** en la página de Builds conserva lo que posees de una build, **Equipar** la pone en tu nave, y **Exportar como build** en la barra de equipamientos escribe un equipamiento en **Mis builds** ([Builds](/wiki/01-General/Recipe-Book.md)).
