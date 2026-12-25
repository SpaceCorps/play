<!-- wiki-i18n source: e47ac2bfd2c3b6af -->
<!-- wiki-i18n title: Viajes por el mapa espacial -->
# Viajes por el mapa espacial {#spacemap-travel}

El mapa espacial es tu interfaz de navegación para recorrer el universo de SpaceCorps. Cada corporación controla un sector del espacio, dispuesto según una topología concreta que permite tanto la exploración segura como los peligrosos enfrentamientos PvP.

![Galaxy Gates](../../img/wiki-img/shots/gates.jpg)
![Sector DS-1 as the game draws it](../../img/wiki-img/shots/sector-DS-1.jpg)
![Sector DS-2 as the game draws it](../../img/wiki-img/shots/sector-DS-2.jpg)
![Sector DS-3 as the game draws it](../../img/wiki-img/shots/sector-DS-3.jpg)
![Sector DS-4 as the game draws it](../../img/wiki-img/shots/sector-DS-4.jpg)
![Sector G-1 as the game draws it](../../img/wiki-img/shots/sector-G-1.jpg)
![Sector G-2 as the game draws it](../../img/wiki-img/shots/sector-G-2.jpg)
![Sector G-3 as the game draws it](../../img/wiki-img/shots/sector-G-3.jpg)
![Sector G-4 as the game draws it](../../img/wiki-img/shots/sector-G-4.jpg)
![Sector M-1 as the game draws it](../../img/wiki-img/shots/sector-M-1.jpg)
![Sector M-2 as the game draws it](../../img/wiki-img/shots/sector-M-2.jpg)
![Sector M-3 as the game draws it](../../img/wiki-img/shots/sector-M-3.jpg)
![Sector M-4 as the game draws it](../../img/wiki-img/shots/sector-M-4.jpg)
![Sector T-1 as the game draws it](../../img/wiki-img/shots/sector-T-1.jpg)
![Sector T-2 as the game draws it](../../img/wiki-img/shots/sector-T-2.jpg)
![Sector T-3 as the game draws it](../../img/wiki-img/shots/sector-T-3.jpg)
![Sector T-4 as the game draws it](../../img/wiki-img/shots/sector-T-4.jpg)
![The Star System map: the sectors, the PvP sectors, the gates and the company routes, with the portal ring that joins each company's x-4 sector to the next company's x-3 sector](../../img/wiki-img/shots/star-system.jpg)

## La estructura del universo {#the-universe-structure}

El universo consta de tres grandes sectores de corporación (Mars, Terra, Galactic) y una zona PvP central.

- **x-1 (base de origen)**: El mapa inicial de cada corporación (M-1, T-1, G-1). La zona más segura.
- **x-2 -> x-3**: Zonas de expansión con alienígenas cada vez más duros.
- **x-4 (frontera)**: La puerta de entrada al sector PvP y al `x-3` de otra corporación (el Anillo, más abajo). Tiene una estación de Mission Control en su centro.
- **DS-x (sectores de peligro)**: La zona PvP central que conecta todas las corporaciones: de DS-1 a DS-4. Contiene un púlsar en cada uno de DS-1 a DS-3 desde el primer día de la temporada y, desde el día 11, una excavadora gigante junto a cada uno y el Dormant Swamp ([Sectores de peligro](/wiki/01-General/Danger-Sectors.md)). En Beta y Gamma, las excavadoras gigantes están desde el primer día de la temporada.

Solo las bases de origen (`x-1`) y las fronteras (`x-4`) tienen una estación. Es donde se abre **Mission Control** y donde aceptas y reclamas misiones, a menos de 1.600 unidades de ella. La estación de una base de origen tiene una zona segura de ese radio. La de una frontera, en el centro del sector, **no tiene ninguna**: es solo un punto de Mission Control, y allí te pueden atacar. Es un puesto pequeño, una sola casilla de la ciudad de la base de origen: una cubierta hexagonal con la torre de control, las cúpulas de radar, una plataforma de aterrizaje y un mástil de comunicaciones. Los sectores de peligro no tienen estación, ni siquiera `DS-1`: las únicas zonas seguras allí son los anillos de 660 unidades alrededor de los portales de salto, y Mission Control no puede abrirse allí; vuela de vuelta a una estación para tus misiones.

Cada [mundo](/wiki/03-Mechanics/Wipe-Timeline.md#worlds-alpha-beta-and-gamma) (Alpha, Beta, Gamma) tiene su propia copia de todo este mapa, y dónde pueden combatir los pilotos entre sí depende de él: en Alpha, solo en `x-4` y `DS-x`; en Beta, en todas partes excepto en `x-1`; en Gamma, en todas partes. El mapa galáctico colorea los sectores según la regla de tu mundo.

## Visualización {#visualization}

El mapa galáctico de abajo muestra en tiempo real la disposición del universo conocido. En el juego, ese mismo mapa es la ventana **Sistema estelar**.

```spacemap

```

Con una [Jump CPU](/wiki/06-Items/Extras.md#jump-cpu) instalada, el mapa también sirve para elegir destino: pulsa la ranura de la CPU en la barra rápida (**JMP**) y la ventana Sistema estelar se abre en modo de selección. Los sectores a los que la CPU puede llevarte se iluminan; tu propio sector y los sectores de peligro, no. Apunta a un sector iluminado para leer el precio, haz clic en él y confirma el salto cuando el mapa te lo pida (500 Thulium).

**Deep Void.** Un interruptor en la parte superior de la ventana del Sistema Estelar muestra los mapas **normales** o los del **Deep Void**. `DV-1` muestra `???` hasta que hayas estado allí, con una pista sobre cómo entrar: las Señales, el Void Gate de tu mundo en `DS-4` y, una vez que lo hayas volado, cuánto has explorado. Ningún portal de este mapa lleva allí: la única entrada es un Void Gate ([Deep Void](/wiki/03-Mechanics/Deep-Void.md)). `DV-2` muestra `???` hasta que hayas completado *El último registro*, el último paso de la Expedición Perdida; su portal está en `DV-1`.

## Cómo viajar {#how-to-travel}

Los viajes por el mapa espacial se hacen a través de **portales de salto**, o simplemente portales. La [Jump CPU](/wiki/06-Items/Extras.md#jump-cpu) es la otra vía: no necesita portal (consulta el final de esta página).

1. **Localiza un portal**: Los portales suelen estar en las esquinas o en los bordes de un mapa.
2. **Navegación**: Acerca tu nave a la estructura del portal.
3. **Activación**: Pulsa **'J'** (por defecto) a menos de 500 unidades del portal para iniciar el salto, o haz clic en el **icono de salto** que cuelga sobre el portal. Al alcance, el icono inicia el salto igual que la tecla; fuera del alcance aparece atenuado, y un clic hace volar tu nave hasta el portal e inicia el salto cuando llegas (cualquier otra orden tuya lo cancela).
4. **Espera**: El salto **dura 3 segundos**. Mientras tanto se llena una barra sobre tu barra rápida («Saltando…»), y el portal brilla cada vez más a medida que se carga; los demás pilotos ven esa misma carga en el portal cuando saltas. Tu nave sigue volando, pero tienes que quedarte a menos de 500 unidades del portal hasta que se acabe el tiempo: si sales del alcance, el salto se cancela («El portal está demasiado lejos para saltar.», y la barra se vuelve roja). Volver a pulsar **'J'** mientras saltas no hace nada, salvo avisarte de ello.
5. **Destino**: Llegarás al portal correspondiente del mapa de destino.

### Saltar bajo fuego enemigo {#jumping-under-fire}

- **Fuera de los sectores de peligro**, que te ataquen, ya sean alienígenas u otros pilotos, **no** interrumpe tu salto: se completa.
- **En los sectores de peligro (`DS-1` a `DS-4`)** no puedes salir saltando mientras te atacan. Si un piloto o un alienígena ha alcanzado tu nave (sus escudos o su casco) en los últimos **10 segundos**, el salto no empieza («Estás bajo ataque: no puedes saltar fuera de un sector de peligro.»), y un impacto mientras saltas cancela el salto (la barra se vuelve roja y el juego te dice por qué). El daño que recibes de la radiación del agujero negro no es un ataque, y tampoco lo es un disparo que haya detenido una zona segura. Un impacto que recibiste en el mapa del que saltaste no te sigue a través del portal: llegas con el historial limpio.
- Haces una sola cosa a la vez: no puedes recoger una [caja de carga](/wiki/03-Mechanics/Cargo.md) mientras saltas, e iniciar un salto anula una recogida que hubieras empezado.
- Cerrar el juego o volver a la base en mitad de un salto lo cancela: no llegas.
- **El teletransporte de una CPU se carga como un salto por portal.** Una Jump CPU se carga durante 5 segundos y una Base CPU durante 10, con una barra sobre la barra rápida. Un disparo tuyo o un impacto que recibas, en cualquier sector, lo cancela (no se paga ni se gasta nada), y ninguna de las dos CPU arranca dentro de los 10 segundos posteriores a un disparo o un impacto. Vuelve a pulsar la ranura de la CPU para cancelarlo tú.

### Conexiones de salto {#jump-links}

- **El circuito de cada corporación**: Mars, Terra y Galactic tienen la misma disposición. Las conexiones son `1 <-> 2 <-> 3`, `2 <-> 4` y `3 <-> 4`. Así se forma un circuito entre los mapas secundarios (`x-2` y `x-3`) y el mapa fronterizo (`x-4`), con `x-1` como un ramal de entrada seguro conectado solo a `x-2`: tu mapa inicial tiene un único portal.
- **Portales de acceso a los sectores de peligro**: El mapa fronterizo de cada corporación (`x-4`) conecta directamente con su propio sector de peligro:
  - `M-4` conecta con `DS-1`
  - `T-4` conecta con `DS-2`
  - `G-4` conecta con `DS-3`
- **El Anillo**: El mapa fronterizo de cada corporación (`x-4`) tiene un portal más, hacia el `x-3` de la **siguiente corporación**, y cada `x-3` tiene el portal de vuelta. Los tres enlaces forman un anillo alrededor de los sectores de peligro, de modo que cada corporación tiene una salida y una entrada:
  - `M-4` conecta con el `T-3` de Terra
  - `T-4` conecta con el `G-3` de Galactic
  - `G-4` conecta con el `M-3` de Mars

  El Anillo está abierto a todos los pilotos, sea cual sea la corporación por la que vuelen: es una segunda forma de viajar entre los mapas de las corporaciones que no cruza la zona PvP. Un portal del Anillo está en una esquina propia, lejos de los demás portales de su mapa, con la zona segura habitual de 660 unidades a su alrededor, y el salto funciona como en cualquier portal. Dónde pueden atacarte al otro lado depende de tu mundo, como en todas partes: en Alpha `T-3` no es un sector PvP pero `T-4` sí, en Beta lo son ambos, en Gamma todos los sectores.
- **Rutas de invasión (viajes entre corporaciones)**: Hay dos formas de entrar por los portales en territorio de otra corporación. La corta es el Anillo: un piloto de Mars vuela de `M-4` al `T-3` de Terra por el portal del Anillo (tres saltos desde la base de Mars, `M-1` → `M-2` → `M-4` → `T-3`) y sigue hacia `T-4` o `T-2`; el `G-4` de Galactic lleva al `M-3` de Mars, y el `T-4` de Terra al `G-3` de Galactic, del mismo modo. La larga cruza la zona PvP: de `M-4` al sector de peligro `DS-1`, por el portal de salto hacia `DS-2` y al espacio de Terra por `T-4`; para llegar a Galactic, se cruza el portal de salto hacia `DS-3` y se entra por `G-4`.
- **El triángulo de los sectores de peligro**: `DS-1`, `DS-2` y `DS-3` están conectados entre sí. Cada uno tiene el portal de una corporación (Mars en `DS-1`, Terra en `DS-2`, Galactic en `DS-3`); `DS-4` no tiene ninguno.
- **El núcleo central**: Los tres sectores de peligro exteriores (`DS-1`, `DS-2` y `DS-3`) conectan directamente con el mapa central, **`DS-4`**, la zona PvP más peligrosa y lucrativa del universo. En su centro exacto flota un **agujero negro**: los portales y las rutas entre ellos quedan bien lejos de él, pero una nave que se adentra sufre primero su radiación, luego su atracción, y es destruida en su horizonte de sucesos. Consulta [El agujero negro](/wiki/03-Mechanics/Black-Hole.md). Desde el día 11 de la temporada la esquina superior izquierda de `DS-4` contiene el [Dormant Swamp](/wiki/03-Mechanics/Dormant-Swamp.md), cuyos cañones disparan a toda nave que ven.

### La Jump CPU {#the-jump-cpu}

La [Jump CPU](/wiki/06-Items/Extras.md#jump-cpu) lleva tu nave a cualquier sector de corporación de tu mundo sin usar un portal, por 500 Thulium cada salto, incluidos los sectores de origen de los enemigos. Nunca va a un sector de peligro, no se activa en combate y primero la investigas en el Centro de investigación del Skylab ([Investigación](/wiki/03-Mechanics/Research.md)). Las [Base CPU](/wiki/06-Items/Extras.md#base-cpus) te llevan a casa de la misma manera. Una CPU de warp, es decir, la Jump CPU o una Base CPU, se rechaza mientras llevas un objeto de misión («No puedes usar un CPU de warp mientras llevas un objeto de misión.»): vuelve a casa por los portales ([Objetos de misión](/wiki/03-Mechanics/Quests.md#quest-items)).
