<!-- wiki-i18n source: a8d52b32f64bc29e -->
<!-- wiki-i18n title: Contenedores -->
# Contenedores {#containers}

<!-- wiki-search: contenedor; contenedores; caja; cajas; lootbox; caja de botín; probabilidades; porcentajes; garantía; pity; ruleta; apertura; bóveda; crisol; archivo; cilindro; gradilla; container; case; crate; odds; drop rate; vault; crucible; archive; canister; rack -->

Un **contenedor** es un hallazgo sellado de Mission Control. Cuando abres uno, el servidor saca un premio de una tabla, y la probabilidad de cada premio de esa tabla está impresa en esta página. La página Contenedores del juego muestra la misma tabla.

**Cuenta tu nivel al abrir el contenedor.** Las tablas muestran las recompensas básicas. Al subir de nivel recibes más créditos, Thulium y suministros. Algunos alijos también dan materiales del Deep Void y algunas piezas de nivel IV pasan a nivel V. Consulta tus recompensas actuales en la página de contenedores. Las probabilidades y las garantías no cambian. Cada potenciador dura hasta 4 veces el tiempo indicado según tu nivel. A partir del nivel dieciséis, los premios de Dark Matter de grado raro de la Bóveda de especímenes y del Cilindro de sondeo incluyen 1 Void Alloy adicional.

> [!NOTE]
> **Los contenedores son recompensas aleatorias, y las probabilidades se publican aquí.** Se ganan en el juego, y ningún contenedor se vende por separado. La única excepción es el Archivo cromático, que solo contiene aspectos: Premium trae 5 de ellos con cada mes. Los días de Premium que llegan como recompensa no traen ninguno. Ningún contenedor se puede intercambiar ni regalar.

## Qué es un contenedor {#what-a-container-is}

- **Ganado.** Los contenedores se ganan en el juego. No hay precio ni llave: la tienda no los vende. La única otra vía son los 5 archivos cromáticos que Premium trae con cada mes (los días de Premium que llegan como recompensa no traen ninguno).
- **Solo tuyo.** Un contenedor está ligado a tu cuenta. No puedes intercambiarlo, dárselo a un amigo ni ponerlo en la [Subasta](/wiki/03-Mechanics/Auction.md), y nada de lo que da un contenedor se puede poner allí tampoco.
- **Igual para todos los pilotos.** Premium no da aperturas extra ni mejores probabilidades. Lo que trae Premium con cada mes son 5 archivos cromáticos, y solo contienen aspectos.
- **Se conserva tras el reinicio.** Un contenedor que no has abierto sigue en tu cuenta cuando llega el [reinicio](/wiki/03-Mechanics/Wipe-Timeline.md). Lo que el reinicio hace con los premios está en [El reinicio](#the-wipe).
- **Se abre en la estación.** Abres un contenedor atracado, en la página Contenedores. El servidor saca el premio cuando pulsas Abrir, y pulsar en sí no cambia nada. Lo que sí cuenta está en [Cómo se elige un premio](#how-a-prize-is-chosen).

## De dónde vienen los contenedores {#where-containers-come-from}

<!-- containers-sources:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

Los contenedores te llegan de estas formas:

- De los administradores del juego
- Como recompensa por tu rango en el reinicio
- En el calendario de inicio de sesión
- Por logros
- En eventos
- Con cada 30 días de Premium: 5 archivos cromáticos, que solo contienen aspectos

<!-- containers-sources:end -->

Los Chroma Archives también llegan con el [Pase de temporada](/wiki/03-Mechanics/Season-Pass.md).

## Los cinco contenedores {#the-five-containers}

<!-- containers-glance:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Contenedor | Qué contiene | Apto para | Se cierra en el reinicio | Garantía | Premio más raro |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Bóveda de especímenes (Specimen Vault)** | Un poco de todo: créditos, Thulium, munición, cohetes, equipo, placas, Dark Matter, potenciadores y colores | Cualquier piloto | Desde el día 30 de la temporada | Un premio de categoría Raro o mejor en un máximo de 10 aperturas | 30 Day Premium Voucher: 0,020 % |
| **Crisol de la fundición (Foundry Crucible)** | Munición, cohetes, láseres, amplificadores, células de escudo, propulsores, equipo, Void Alloy y 5 naves | Nivel 5 o superior | Desde el día 30 de la temporada | Un premio de categoría Raro o mejor en un máximo de 8 aperturas | nave: Wraith; Rocket Launcher II; 20 × Void Alloy: 0,020 % cada uno |
| **Archivo cromático (Chroma Archive)** | Solo aspectos: skins, colores, efectos de estela y auras | Cualquier piloto | Sigue abierto | Un premio de categoría Épico o mejor en un máximo de 12 aperturas | Crystal Ice; Comet; Halo; Event Horizon; Accretion; Gravity Well; Singularity: 0,286 % cada uno |
| **Cilindro de sondeo (Survey Canister)** | Mineral del Skylab, placas, Dark Matter, materiales del Deep Void, Cluster Chunks y Thulium | Núcleo 10 del Skylab o superior | Desde el día 30 de la temporada | Un premio de categoría Raro o mejor en un máximo de 8 aperturas | 6 × Void Plate: 0,020 % |
| **Gradilla de reactivos (Reagent Rack)** | Potenciadores, EMP Charges, Energetic Walls y munición | Nivel 4 o superior | Desde el día 30 de la temporada | Un premio de categoría Raro o mejor en un máximo de 10 aperturas | 30 Day Premium Voucher: 0,020 % |

<!-- containers-glance:end -->

**Apto** es solo un consejo: el juego te deja abrir cualquier contenedor a cualquier nivel.

## Categorías {#grades}

Cada premio tiene una **categoría**, una de las palabras de rareza del juego. La categoría es lo primero que decide el sorteo. En la ruleta es el marco de la casilla del premio, con un color y una forma, para que el color nunca sea la única señal.

| Categoría | Color | Forma |
| :--- | :--- | :--- |
| Común | Gris | Círculo |
| Poco común | Verde | Cuadrado |
| Raro | Azul | Rombo |
| Épico | Morado | Hexágono |
| Mítico | Rosa | Estrella |
| Legendario | Dorado | Diadema |

Cada contenedor tiene su propia probabilidad para cada categoría, expuesta más abajo. Lo que tienes nunca cambia la probabilidad de una categoría.

## Bóveda de especímenes (Specimen Vault) {#specimen-vault}

*Los xenoarchivistas de Mission Control sellan en una bóveda numerada todo hallazgo que no pueden archivar en un solo campo y lo envían sin abrir. Nadie en la estación sabe qué guarda una bóveda hasta que un piloto rompe el sello.*

### Probabilidades de las categorías {#specimen-vault-grades}

<!-- containers-specimen-vault-grades:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Categoría | Probabilidad | Premios que incluye |
| :--- | ---: | ---: |
| Común | 38,000 % | 10 |
| Poco común | 38,000 % | 10 |
| Raro | 17,000 % | 8 |
| Épico | 5,500 % | 7 |
| Mítico | 1,300 % | 5 |
| Legendario | 0,200 % | 3 |

<!-- containers-specimen-vault-grades:end -->

### Todos los premios {#specimen-vault-prizes}

<!-- containers-specimen-vault-prizes:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Categoría | Premio | Probabilidad |
| :--- | :--- | ---: |
| Común | 50.000 créditos | 4,868 % |
| Común | 250 de Thulium | 3,895 % |
| Común | 10.000 × Standard Battery | 3,895 % |
| Común | 500 × Advanced Plasma | 3,895 % |
| Común | 250 × Ultra Core | 2,921 % |
| Común | **Lote de cohetes I**: 100 de uno de 4, misma probabilidad: Ember I, Lancet I, Rivet I, Scatter I | 5,842 % |
| Común | **Polvo de forja**: 1.500 × Daraxium + 1.500 × Nyxite | 2,921 % |
| Común | 4.000 × Ship Fragment | 2,921 % |
| Común | 1 h Experience Booster | 5,842 % |
| Común | 10 × Echo Shard | 1,000 % |
| Poco común | 150.000 créditos | 5,763 % |
| Poco común | 750 de Thulium | 5,763 % |
| Poco común | 750 × Ultra Core | 4,323 % |
| Poco común | 340 × Experimental Fusion Core | 3,842 % |
| Poco común | **Lote de cohetes II**: 190 de uno de 4, misma probabilidad: Ember II, Lancet II, Rivet II, Scatter II | 5,763 % |
| Poco común | 10 × Velkonite Reinforced Plate | 3,842 % |
| Poco común | 1 h Laser Damage Booster I | 3,842 % |
| Poco común | **Muestra de color**: uno de 11, misma probabilidad: Cobalt, Indigo, Violet, Magenta, Crimson, Ember, Sunset, Gold, Emerald, Jade, Teal | 3,362 % |
| Poco común | 25 × Echo Shard | 1,000 % |
| Poco común | 20 × Lattice Shard | 0,500 % |
| Raro | 400.000 créditos | 2,500 % |
| Raro | 2.000 de Thulium | 2,500 % |
| Raro | 10 × Dark Matter | 1,500 % |
| Raro | **Lote de cohetes III**: 400 de uno de 4, misma probabilidad: Ember III, Lancet III, Rivet III, Scatter III | 2,000 % |
| Raro | 1.000 × Experimental Fusion Core | 1,500 % |
| Raro | 9 × Orvium Reinforced Plate | 1,500 % |
| Raro | 4 h Laser Damage Booster I | 1,500 % |
| Raro | **Una pieza de nivel II**: uno de 4, misma probabilidad: Absorption Shield Cell II, Capacity Shield Cell II, Impulse Thruster II, Momentum Thruster II | 4,000 % |
| Épico | 1.200.000 créditos | 1,123 % |
| Épico | 6.000 de Thulium | 1,124 % |
| Épico | 30 × Dark Matter | 0,843 % |
| Épico | 26 × Orvium Reinforced Plate | 0,843 % |
| Épico | **Una pieza de nivel III**: uno de 5, misma probabilidad: Absorption Shield Cell III, Capacity Shield Cell III, Impulse Thruster III, Momentum Thruster III, Starfire-III | 1,217 % |
| Épico | Heartshard | 0,100 % |
| Épico | 1 Day Premium Voucher | 0,250 % |
| Mítico | 18.000 de Thulium | 0,382 % |
| Mítico | 12 × Dark Matter Plate | 0,286 % |
| Mítico | Helios Beam | 0,286 % |
| Mítico | **Un amplificador de nivel IV**: uno de 3, misma probabilidad: Damage Amp IV, Crit Amp IV, Penetration Amp IV | 0,286 % |
| Mítico | 7 Day Premium Voucher | 0,060 % |
| Legendario | 60.000 de Thulium | 0,090 % |
| Legendario | 12.000.000 créditos | 0,090 % |
| Legendario | 30 Day Premium Voucher | 0,020 % |

<!-- containers-specimen-vault-prizes:end -->

La **Muestra de color** da un color que aún no tienes. Si ya tienes todos los colores de la muestra, paga Thulium de reciclaje en su lugar ([Duplicados y reciclaje](#duplicates-and-salvage)).

### La garantía {#specimen-vault-guarantee}

<!-- containers-specimen-vault-guarantee:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

- **Garantía**: un premio de categoría Raro o mejor al menos una vez cada 10 aperturas
- **Probabilidad de un premio de categoría Raro o mejor sin ella**: 24,000 %
- **Con la garantía, en muchas aperturas**: 25,649 %
- **Aperturas que fuerza la garantía**: 2,170 %
- **Aperturas entre dos premios así, de media**: 3,899

<!-- containers-specimen-vault-guarantee:end -->

## Crisol de la fundición (Foundry Crucible) {#foundry-crucible}

*Las fundiciones de los Dormant se enfriaron con su última colada todavía en el crisol: munición, equipo ya montado y, en las más profundas, un casco que nunca se terminó. Los ingenieros de Mission Control cortaron los crisoles de entre las ruinas y los entregan a los pilotos aún sellados, porque nadie puede decir cuál guarda un casco.*

### Probabilidades de las categorías {#foundry-crucible-grades}

<!-- containers-foundry-crucible-grades:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Categoría | Probabilidad | Premios que incluye |
| :--- | ---: | ---: |
| Común | 45,000 % | 6 |
| Poco común | 30,000 % | 7 |
| Raro | 16,000 % | 6 |
| Épico | 6,500 % | 7 |
| Mítico | 2,200 % | 8 |
| Legendario | 0,300 % | 4 |

<!-- containers-foundry-crucible-grades:end -->

### Todos los premios {#foundry-crucible-prizes}

<!-- containers-foundry-crucible-prizes:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Categoría | Premio | Probabilidad |
| :--- | :--- | ---: |
| Común | 30.000 × Standard Battery | 7,000 % |
| Común | 1.500 × Advanced Plasma | 7,000 % |
| Común | 750 × Ultra Core | 7,000 % |
| Común | 340 × Experimental Fusion Core | 5,000 % |
| Común | **Lote de cohetes I**: 300 de uno de 4, misma probabilidad: Ember I, Lancet I, Rivet I, Scatter I | 11,000 % |
| Común | **Kit láser**: Quantum Laser II + Damage Amp I + Crit Amp I + Penetration Amp I | 8,000 % |
| Poco común | 2.250 × Ultra Core | 4,500 % |
| Poco común | 1.020 × Experimental Fusion Core | 4,500 % |
| Poco común | **Lote de cohetes II**: 560 de uno de 4, misma probabilidad: Ember II, Lancet II, Rivet II, Scatter II | 8,500 % |
| Poco común | Basic Shield Core | 4,500 % |
| Poco común | **Trío de amplificadores de nivel II**: Damage Amp II + Crit Amp II + Penetration Amp II | 4,000 % |
| Poco común | Repair Drone IV | 3,900 % |
| Poco común | nave: Nomad | 0,100 % |
| Raro | 1.800 × Experimental Fusion Core | 2,500 % |
| Raro | **Lote de cohetes III**: 500 de uno de 4, misma probabilidad: Ember III, Lancet III, Rivet III, Scatter III | 3,000 % |
| Raro | Quantum Laser III | 2,400 % |
| Raro | **Una pieza de nivel II**: uno de 4, misma probabilidad: Absorption Shield Cell II, Capacity Shield Cell II, Impulse Thruster II, Momentum Thruster II | 4,500 % |
| Raro | **Un amplificador de nivel III**: uno de 3, misma probabilidad: Damage Amp III, Crit Amp III, Penetration Amp III | 3,500 % |
| Raro | nave: Paragon | 0,100 % |
| Épico | **Una célula o propulsor de nivel III**: uno de 4, misma probabilidad: Absorption Shield Cell III, Capacity Shield Cell III, Impulse Thruster III, Momentum Thruster III | 2,813 % |
| Épico | Starfire-III | 1,125 % |
| Épico | Heavy Shield Core | 1,125 % |
| Épico | Cloaking CPU M | 0,937 % |
| Épico | nave: Storm | 0,050 % |
| Épico | nave: Ironclad | 0,050 % |
| Épico | Laser Optics I | 0,400 % |
| Mítico | Helios Beam | 0,476 % |
| Mítico | **Una célula o propulsor de nivel IV**: uno de 4, misma probabilidad: Absorption Shield Cell IV, Capacity Shield Cell IV, Impulse Thruster IV, Momentum Thruster IV | 0,556 % |
| Mítico | **Un amplificador de nivel IV**: uno de 3, misma probabilidad: Damage Amp IV, Crit Amp IV, Penetration Amp IV | 0,381 % |
| Mítico | Cloaking CPU L | 0,317 % |
| Mítico | nave: Wraith | 0,020 % |
| Mítico | Laser Optics II | 0,150 % |
| Mítico | Auto-Rocket CPU | 0,150 % |
| Mítico | 6 × Void Alloy | 0,150 % |
| Legendario | **Arsenal Helios**: Helios Beam + Damage Amp IV + Crit Amp IV + Penetration Amp IV | 0,130 % |
| Legendario | 50.000 de Thulium | 0,130 % |
| Legendario | Rocket Launcher II | 0,020 % |
| Legendario | 20 × Void Alloy | 0,020 % |

<!-- containers-foundry-crucible-prizes:end -->

Las naves aparecen con sus probabilidades base. Una nave que ya tienes nunca sale, así que tus probabilidades pueden diferir un poco de esta tabla: mira [Las naves](#the-ships).

### La garantía {#foundry-crucible-guarantee}

<!-- containers-foundry-crucible-guarantee:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

- **Garantía**: un premio de categoría Raro o mejor al menos una vez cada 8 aperturas
- **Probabilidad de un premio de categoría Raro o mejor sin ella**: 25,000 %
- **Con la garantía, en muchas aperturas**: 27,781 %
- **Aperturas que fuerza la garantía**: 3,708 %
- **Aperturas entre dos premios así, de media**: 3,600

<!-- containers-foundry-crucible-guarantee:end -->

## Archivo cromático (Chroma Archive) {#chroma-archive}

*Los Dormant construían con cristal negro violáceo de vetas violetas, y sus archivistas guardaban el color en finas placas de vidrio que vuelven a pintar todo aquello sobre lo que se presionan. Cada Archivo cromático es una pila sellada de esas placas, catalogada por los coloristas de Mission Control y leída por nadie hasta que un piloto la abre.*

El Archivo cromático saca primero la categoría y luego un aspecto de esa categoría que aún no tengas, cada aspecto con la misma probabilidad. Una colección es un solo premio: te da una skin de ella, para un modelo de nave: la de tu nave activa si te falta; si no, la de otra nave que tengas; si no, la primera que te falte. Para qué nave es lo decide una regla, no un sorteo, así que no se tira nada más. La probabilidad de la tabla es la de un piloto que no tiene ninguno de los aspectos de la categoría. Sube a medida que coleccionas, porque quedan menos aspectos en el sorteo. Los aspectos en sí están en [Cosméticos](/wiki/06-Items/Cosmetics.md).

### Probabilidades de las categorías {#chroma-archive-grades}

<!-- containers-chroma-archive-grades:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Categoría | Probabilidad | Aspectos que incluye |
| :--- | ---: | ---: |
| Común | 6,000 % | 1 |
| Poco común | 50,000 % | 14 |
| Raro | 30,000 % | 8 |
| Épico | 12,000 % | 12 |
| Mítico | 2,000 % | 7 |
| Legendario | 0,000 % | – |

<!-- containers-chroma-archive-grades:end -->

### Todos los premios {#chroma-archive-prizes}

<!-- containers-chroma-archive-prizes:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Categoría | Aspecto | Probabilidad si no tienes ninguno de su categoría |
| :--- | :--- | ---: |
| Común | Glow (aura) | 6,000 % |
| Poco común | Company Supporter (colección) | 3,571 % |
| Poco común | Cobalt (color) | 3,571 % |
| Poco común | Indigo (color) | 3,571 % |
| Poco común | Violet (color) | 3,571 % |
| Poco común | Magenta (color) | 3,571 % |
| Poco común | Crimson (color) | 3,571 % |
| Poco común | Ember (color) | 3,571 % |
| Poco común | Sunset (color) | 3,571 % |
| Poco común | Gold (color) | 3,571 % |
| Poco común | Emerald (color) | 3,571 % |
| Poco común | Jade (color) | 3,571 % |
| Poco común | Teal (color) | 3,571 % |
| Poco común | Twin (efecto de estela) | 3,571 % |
| Poco común | Breath (aura) | 3,571 % |
| Raro | Nature White (colección) | 3,750 % |
| Raro | Sunrise Orbit (colección) | 3,750 % |
| Raro | Seeker Burnt (color) | 3,750 % |
| Raro | Pirate Brick (color) | 3,750 % |
| Raro | Pulse (efecto de estela) | 3,750 % |
| Raro | Helix (efecto de estela) | 3,750 % |
| Raro | Motes (aura) | 3,750 % |
| Raro | Shimmer (aura) | 3,750 % |
| Épico | Midnight Gala (colección) | 1,000 % |
| Épico | Blue Marble (colección) | 1,000 % |
| Épico | Mimosa (colección) | 1,000 % |
| Épico | Olive Branch (colección) | 1,000 % |
| Épico | Steady Pulse (colección) | 1,000 % |
| Épico | Hollow Night (colección) | 1,000 % |
| Épico | Dormant Void (color) | 1,000 % |
| Épico | Ancient Amethyst (color) | 1,000 % |
| Épico | Embers (efecto de estela) | 1,000 % |
| Épico | Gradient (efecto de estela) | 1,000 % |
| Épico | Sparkle (aura) | 1,000 % |
| Épico | Wreath (aura) | 1,000 % |
| Mítico | Crystal Ice (color) | 0,286 % |
| Mítico | Comet (efecto de estela) | 0,286 % |
| Mítico | Halo (aura) | 0,286 % |
| Mítico | Event Horizon (aura) | 0,286 % |
| Mítico | Accretion (aura) | 0,286 % |
| Mítico | Gravity Well (aura) | 0,286 % |
| Mítico | Singularity (aura) | 0,286 % |

<!-- containers-chroma-archive-prizes:end -->

### La garantía {#chroma-archive-guarantee}

<!-- containers-chroma-archive-guarantee:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

- **Garantía**: un premio de categoría Épico o mejor al menos una vez cada 12 aperturas
- **Probabilidad de un premio de categoría Épico o mejor sin ella**: 14,000 %
- **Con la garantía, en muchas aperturas**: 16,740 %
- **Aperturas que fuerza la garantía**: 3,186 %
- **Aperturas entre dos premios así, de media**: 5,974

<!-- containers-chroma-archive-guarantee:end -->

## Cilindro de sondeo (Survey Canister) {#survey-canister}

*Las sondas de prospección salen de los Skylabs hacia la niebla del mapa del universo, y cada una vuelve convertida en un cilindro sellado de muestras de núcleo. Mineral de un filón que nadie ha cartografiado, anomalías y, de vez en cuando, un trozo de algo más antiguo que el mapa: Mission Control archiva el cilindro por celda y deja la lectura al dueño del Skylab.*

### Probabilidades de las categorías {#survey-canister-grades}

<!-- containers-survey-canister-grades:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Categoría | Probabilidad | Premios que incluye |
| :--- | ---: | ---: |
| Común | 45,000 % | 8 |
| Poco común | 30,000 % | 7 |
| Raro | 16,000 % | 6 |
| Épico | 6,500 % | 7 |
| Mítico | 2,200 % | 4 |
| Legendario | 0,300 % | 3 |

<!-- containers-survey-canister-grades:end -->

### Todos los premios {#survey-canister-prizes}

<!-- containers-survey-canister-prizes:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Categoría | Premio | Probabilidad |
| :--- | :--- | ---: |
| Común | 240 × Velkonite (al Skylab) | 7,000 % |
| Común | 160 × Orvium (al Skylab) | 7,000 % |
| Común | 100 × Reinforced Hull Plate | 5,000 % |
| Común | 1.000 × Ship Fragment | 6,000 % |
| Común | **Cristales de forja**: 4.000 × Cataclysite + 3.000 × Quorvium | 5,000 % |
| Común | 20 × Power Core | 5,000 % |
| Común | 450 de Thulium | 5,000 % |
| Común | 2 × Regular Cluster Chunk | 5,000 % |
| Poco común | 780 × Velkonite (al Skylab) | 5,000 % |
| Poco común | 510 × Orvium (al Skylab) | 5,000 % |
| Poco común | 19 × Velkonite Reinforced Plate | 4,000 % |
| Poco común | 7 × Dark Matter | 5,000 % |
| Poco común | 8 × Ancient Control Unit | 3,000 % |
| Poco común | 1.450 de Thulium | 4,000 % |
| Poco común | 3 × Mythical Cluster Chunk | 4,000 % |
| Raro | 17 × Dark Matter | 3,500 % |
| Raro | 15 × Orvium Reinforced Plate | 3,000 % |
| Raro | 1.900 × Velkonite (al Skylab) | 2,500 % |
| Raro | 1.230 × Orvium (al Skylab) | 2,500 % |
| Raro | 2 × Legendary Cluster Chunk | 1,500 % |
| Raro | 3.500 de Thulium | 3,000 % |
| Épico | 45 × Dark Matter | 1,454 % |
| Épico | 39 × Orvium Reinforced Plate | 1,163 % |
| Épico | **Caja de placas mixtas**: 60 × Velkonite Reinforced Plate + 20 × Orvium Reinforced Plate | 1,163 % |
| Épico | 9.000 de Thulium | 1,454 % |
| Épico | 6 × Dark Matter Plate | 1,066 % |
| Épico | 20 × Revenant Ash | 0,120 % |
| Épico | 4 × Mite Swarm Core | 0,080 % |
| Mítico | 13 × Dark Matter Plate | 0,839 % |
| Mítico | 20.000 de Thulium | 0,745 % |
| Mítico | 100 × Dark Matter | 0,466 % |
| Mítico | Void Plate | 0,150 % |
| Legendario | 32 × Dark Matter Plate | 0,140 % |
| Legendario | 50.000 de Thulium | 0,140 % |
| Legendario | 6 × Void Plate | 0,020 % |

<!-- containers-survey-canister-prizes:end -->

El mineral marcado *(al Skylab)* va al banco de mineral de tu Skylab, tanto como permita el espacio de tu Almacén de recursos. El resto llega como el mismo mineral a tu inventario. Mira [Skylab](/wiki/03-Mechanics/Skylab.md).

### La garantía {#survey-canister-guarantee}

<!-- containers-survey-canister-guarantee:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

- **Garantía**: un premio de categoría Raro o mejor al menos una vez cada 8 aperturas
- **Probabilidad de un premio de categoría Raro o mejor sin ella**: 25,000 %
- **Con la garantía, en muchas aperturas**: 27,781 %
- **Aperturas que fuerza la garantía**: 3,708 %
- **Aperturas entre dos premios así, de media**: 3,600

<!-- containers-survey-canister-guarantee:end -->

## Gradilla de reactivos (Reagent Rack) {#reagent-rack}

*El Centro de investigación del Skylab destila los potenciadores con los que vuelas a partir de ampollas de reactivo, y una gradilla es lo que queda cuando se corta un lote: una dosis medida de cada reactivo en su propia ampolla sellada. Las dosis solo envejecen mientras una nave vuela, así que una gradilla se conserva en el estante todo el tiempo que quieras.*

### Probabilidades de las categorías {#reagent-rack-grades}

<!-- containers-reagent-rack-grades:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Categoría | Probabilidad | Premios que incluye |
| :--- | ---: | ---: |
| Común | 45,000 % | 6 |
| Poco común | 33,000 % | 10 |
| Raro | 15,000 % | 10 |
| Épico | 5,500 % | 8 |
| Mítico | 1,300 % | 4 |
| Legendario | 0,200 % | 3 |

<!-- containers-reagent-rack-grades:end -->

### Todos los premios {#reagent-rack-prizes}

<!-- containers-reagent-rack-prizes:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Categoría | Premio | Probabilidad |
| :--- | :--- | ---: |
| Común | 1 h Experience Booster | 10,634 % |
| Común | 1 h Honor Booster | 10,633 % |
| Común | 1 h Shield Regen Booster | 8,700 % |
| Común | Energetic Wall I | 7,733 % |
| Común | 500 × Advanced Plasma | 5,800 % |
| Común | 10 × Echo Shard | 1,500 % |
| Poco común | 1 h Laser Damage Booster I | 4,758 % |
| Poco común | 1 h Shield Wall Booster I | 4,758 % |
| Poco común | 1 h Hull Plating Booster I | 4,758 % |
| Poco común | 1 h Resource Magnet Booster | 3,330 % |
| Poco común | 2 h Experience Booster | 4,282 % |
| Poco común | 2 h Honor Booster | 3,330 % |
| Poco común | EMP Charge | 3,330 % |
| Poco común | 3 × Energetic Wall I | 2,854 % |
| Poco común | 30 × Echo Shard | 1,000 % |
| Poco común | 10 × Lattice Shard | 0,600 % |
| Raro | 2 h Laser Damage Booster I | 2,333 % |
| Raro | 2 h Shield Wall Booster I | 1,867 % |
| Raro | 2 h Hull Plating Booster I | 1,867 % |
| Raro | 4 h Experience Booster | 1,867 % |
| Raro | 4 h Honor Booster | 1,867 % |
| Raro | 2 h Loot Luck Booster | 1,400 % |
| Raro | 3 × EMP Charge | 1,866 % |
| Raro | 2 h Resource Magnet Booster | 0,933 % |
| Raro | 75 × Echo Shard | 0,600 % |
| Raro | 30 × Lattice Shard | 0,400 % |
| Épico | 4 h Laser Damage Booster I | 1,102 % |
| Épico | 4 h Shield Wall Booster I | 0,918 % |
| Épico | 4 h Hull Plating Booster I | 0,918 % |
| Épico | 4 h Resource Magnet Booster | 0,643 % |
| Épico | 4 h Loot Luck Booster | 0,826 % |
| Épico | 8 × EMP Charge | 0,643 % |
| Épico | Heartshard | 0,200 % |
| Épico | 1 Day Premium Voucher | 0,250 % |
| Mítico | **Gradilla de combate**: 4 h Laser Damage Booster I + 4 h Shield Wall Booster I + 4 h Hull Plating Booster I | 0,641 % |
| Mítico | **Gradilla del erudito**: 4 h Experience Booster + 4 h Honor Booster + 4 h Resource Magnet Booster + 4 h Loot Luck Booster | 0,549 % |
| Mítico | 3 × Heartshard | 0,050 % |
| Mítico | 7 Day Premium Voucher | 0,060 % |
| Legendario | **Espectro completo**: 4 h Laser Damage Booster I + 4 h Shield Wall Booster I + 4 h Hull Plating Booster I + 4 h Shield Regen Booster + 4 h Experience Booster + 4 h Honor Booster + 4 h Resource Magnet Booster + 4 h Loot Luck Booster | 0,090 % |
| Legendario | Cloaking CPU L | 0,090 % |
| Legendario | 30 Day Premium Voucher | 0,020 % |

<!-- containers-reagent-rack-prizes:end -->

El tiempo de potenciador se suma al mismo potenciador si ya está activo, y solo corre mientras vuelas. Mira [Potenciadores](/wiki/06-Items/Boosters.md).

### La garantía {#reagent-rack-guarantee}

<!-- containers-reagent-rack-guarantee:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

- **Garantía**: un premio de categoría Raro o mejor al menos una vez cada 10 aperturas
- **Probabilidad de un premio de categoría Raro o mejor sin ella**: 22,000 %
- **Con la garantía, en muchas aperturas**: 24,001 %
- **Aperturas que fuerza la garantía**: 2,565 %
- **Aperturas entre dos premios así, de media**: 4,167

<!-- containers-reagent-rack-guarantee:end -->

## Cómo se elige un premio {#how-a-prize-is-chosen}

El servidor elige cuando abres un contenedor, en tres pasos:

1. **La categoría.** Un número aleatorio se compara con las probabilidades de las categorías.
2. **El premio.** Un segundo número se compara con las probabilidades de los premios de esa categoría. Una nave que ya tienes no está entre ellos (mira [Las naves](#the-ships)).
3. **La elección entre iguales.** Un premio que dice *uno de* varios da uno de ellos, cada uno con la misma probabilidad.

Los números salen del generador aleatorio del sistema operativo del servidor, y se sacan después de que se haya tomado tu contenedor. Nada de lo que envíes puede cambiarlos: ni el botón, ni la hora.

Dos cosas de antes sí cuentan. El contador de la garantía pasa de una apertura a la siguiente; la garantía de cada contenedor lo describe más arriba. Y lo que ya tienes, incluido lo que ganaste en aperturas anteriores, cambia qué premios quedan en el sorteo: una nave que tienes no está entre ellos, y un aspecto que tienes no sale mientras su categoría todavía tenga uno que no tienes (consulta [Duplicados y reciclaje](#duplicates-and-salvage) y [Las naves](#the-ships)). Lo que tienes nunca cambia las probabilidades de las categorías.

<!-- containers-draw:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

- Cada probabilidad es un número entero de partes sobre 100.000. Una parte es 0,001 %.

<!-- containers-draw:end -->

**Cada apertura queda registrada** con su semilla (el número aleatorio que usó el servidor), los números que sacó, el hash de la tabla de la que sacó y los premios que tu inventario retiró del sorteo. Puedes leerlos en **Detalles** dentro de **Historial** en la página Contenedores. Si un premio de un evento en marcha estaba en el sorteo (los aspectos del Evento de Invierno en el Archivo cromático), el hash registrado va seguido de `@` y del id del evento; un hash sin `@` corresponde a un sorteo sin premios de evento. Un premio que queda fuera del sorteo solo porque su evento no está en marcha no cuenta entre los que retiró tu inventario.

**Puedes comprobar una tú mismo.** La herramienta `scripts/containers-verify.py` del código fuente del juego lee la tabla y los detalles de una apertura y dice si la categoría, el premio y la elección se deducen de la semilla. El método es corto:

```text
stream(seed, id): value i, for i = 0, 1, 2, ...
  = the first 8 bytes (big endian) of HMAC-SHA256(
      key     = seed,
      message = "sc-container-v1|" + id + "|" + i )
  where i is written as 4 bytes, big endian
below(n): take values until one is under 2^64 - (2^64 mod n),
  then use it modulo n (no modulo bias)
grade:    roll = below(total of the grades in play);
  the grade is the first whose running sum is above the roll
prize:    sub = below(total of the prizes left in that grade);
  the prize is the first whose running sum is above sub
choice:   a prize that is "one of N" gives the alternative
  number below(N)
event:    a prize that belongs to an event is among the prizes left
  only if the hash saved with the opening has "@" and that event's
  id after it (for example @winter-2026; several events are
  separated by commas). A hash with no "@" had no event prizes
  in its draw.
seed = the 32 bytes shown under Details; id = the container's id.
When the guarantee forces an opening, only the guaranteed grade
and better are in play.
```

## Duplicados y reciclaje {#duplicates-and-salvage}

- Un **aspecto** que tienes no sale mientras la categoría todavía tenga un aspecto que no tienes. Una colección cuenta como tuya cuando tienes todas sus skins. Hasta entonces puede volver a salir, cada vez con una skin que te falte.
- Cuando tienes todos los aspectos de la categoría, el premio paga **reciclaje** en su lugar: Thulium, según la categoría. Cuenta como un premio de esa categoría para la garantía.
- Los **objetos** nunca se convierten en Thulium: se apilan o llegan tal cual.
- Las **naves** nunca se dan dos veces ni se pagan como reciclaje (mira [Las naves](#the-ships)).

<!-- containers-salvage:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Categoría | Thulium |
| :--- | ---: |
| Común | 25 |
| Poco común | 100 |
| Raro | 400 |
| Épico | 1.200 |
| Mítico | 4.000 |

<!-- containers-salvage:end -->

## Las naves {#the-ships}

El Crisol de la fundición puede contener una nave. La tabla enumera las naves con sus **probabilidades base**, las de un piloto que no tiene ninguna. Esas son las probabilidades publicadas.

Una nave que ya tienes no puede salir nunca. Se retira del sorteo, y su parte pasa a los demás premios de la misma categoría, en proporción a sus propias probabilidades. Así, lo que tienes cambia tus probabilidades: algo más altas en los demás premios de esa categoría. Las probabilidades de las categorías no cambian nunca, ni la garantía. Un diseño hecho a partir de una nave cuenta como tenerla: un Paragon THUNDER cuenta como tener el Paragon.

<!-- containers-ships:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Nave | Categoría | Probabilidad |
| :--- | :--- | ---: |
| Nomad | Poco común | 0,100 % |
| Paragon | Raro | 0,100 % |
| Storm | Épico | 0,050 % |
| Ironclad | Épico | 0,050 % |
| Wraith | Mítico | 0,020 % |
| **Las 5** | | **0,320 %** |

Ejemplo: tienes la nave Nomad. La categoría Poco común conserva su probabilidad, pero las 100 partes de la nave Nomad de sus 30.000 se retiran del sorteo, así que cada otro premio de la categoría Poco común es 30.000 / 29.900 = 1,0033 veces más probable de lo que dice la tabla.

La tabla siguiente vale si tienes todas las naves de la categoría. Si solo tienes algunas, solo se retiran del sorteo sus partes, así que el factor es menor.

| Categoría | Partes de la categoría | Partes de todas sus naves | Cada otro premio de la categoría es tantas veces más probable |
| :--- | ---: | ---: | ---: |
| Poco común | 30.000 | 100 | ×1,0033 |
| Raro | 16.000 | 100 | ×1,0063 |
| Épico | 6.500 | 100 | ×1,0156 |
| Mítico | 2.200 | 20 | ×1,0092 |

Ejemplo: la categoría Épico tiene 2 naves. Si solo tienes la nave Storm, solo se retiran del sorteo sus 50 partes de las 6.500, así que cada otro premio de la categoría Épico es 6.500 / 6.450 = 1,0078 veces más probable, no 1,0156 veces.

<!-- containers-ships:end -->

La página Contenedores del juego muestra tus probabilidades junto a las publicadas cuando difieren. Una nave que tienes sigue en la lista, atenuada, con la línea «Ya tienes esta nave, así que no puede salir de un contenedor.»

## El reinicio {#the-wipe}

- **Los contenedores sin abrir se conservan.** Siguen en tu cuenta tras el reinicio.
- **Los objetos de un contenedor son objetos normales.** En el reinicio se pierden si no los llevas en el Alijo de Transporte ([Cronología del reinicio](/wiki/03-Mechanics/Wipe-Timeline.md)).
- **Los aspectos y las naves se quedan contigo**, como cualquier aspecto y cualquier nave. Los créditos, el Thulium y el tiempo que queda de los potenciadores siguen sus propias reglas en el reinicio.
- **Nada de un contenedor se puede poner en la Subasta.**

<!-- containers-wipe:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

- **Cerrados desde el día 30 de la temporada**: Bóveda de especímenes, Crisol de la fundición, Cilindro de sondeo, Gradilla de reactivos. Lo que contienen se perdería en el reinicio, así que no se pueden abrir hasta que termine.
- **Aviso**: la página Contenedores te avisa desde el día 28 de la temporada.
- **Sigue abierto**: Archivo cromático. Solo contiene aspectos, y el reinicio conserva los aspectos.

<!-- containers-wipe:end -->

## Versión de la tabla {#version-of-the-table}

Cada probabilidad de esta página es la tabla del servidor del juego. Cuando cambia una probabilidad o una cantidad, la tabla recibe una versión nueva y un hash nuevo, y cada apertura registra el hash de la tabla de la que se sacó.

<!-- containers-version:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

- **Versión de la tabla**: 5
- **Hash de la tabla (primeros 12 caracteres)**: `cded91de37fe`

Qué cambió:

- Versión 5: Materiales del Deep Void en dos contenedores. Cilindro de sondeo: Revenant Ash (20 por 120 partes) y Mite Swarm Core (4 por 80 partes) se suman al grado Épico, un Void Plate (150 partes) al grado Mítico y un tesoro de 6 Void Plate (20 partes) al grado Legendario. Crisol de la fundición: Void Alloy se suma al grado Mítico (6 por 150 partes) y al grado Legendario (20 por 20 partes). Las partes son sobre 100.000. Las demás filas de esos grados cedieron, en proporción, las partes que ocupan las filas nuevas (las naves, Laser Optics I y II, la Auto-Rocket CPU y el Rocket Launcher II conservaron las suyas), así que no cambió ninguna probabilidad de grado ni de nave, y lo que un contenedor paga de media se queda a menos de medio por ciento de lo que pagaba antes. Las tablas de esta página son el sorteo de esta versión sin ningún evento activo.
- Versión 4: Archivo cromático: siete aspectos de invierno (las colecciones Santa y Evergreen, los colores Frost, Holly y Pine, el efecto de estela Candy y el aura Flurry) solo pueden salir mientras el evento de invierno está activo; sin ningún evento activo el sorteo es exactamente el de la versión 3, y todas las tablas de esta página son ese sorteo. Mientras el evento está activo, el grado Poco común tiene 17 aspectos en lugar de 14, el grado Raro 10 en lugar de 8 y el grado Épico 14 en lugar de 12, así que cada uno es algo menos probable; la probabilidad de cada grado no cambia. Los Archivos cromáticos de las misiones del evento son los mismos contenedores que cualquier otro: vengan de donde vengan, los aspectos de invierno están dentro mientras el evento está activo.
- Versión 3: Premios nuevos. Crisol de la fundición: Laser Optics I (400 partes), Laser Optics II (150), Auto-Rocket CPU (150) y Rocket Launcher II (20). Bóveda de especímenes y Gradilla de reactivos: filas de Echo Shard, Lattice Shard y Heartshard, y los objetos 1 Day Premium Voucher, 7 Day Premium Voucher y 30 Day Premium Voucher (250, 60 y 20 partes en cada uno). Archivo cromático: las cuatro auras de agujero negro se suman a los aspectos míticos. Las partes son sobre 100.000. Las demás filas de una categoría cedieron, en proporción, las partes que ocupan las filas nuevas, así que no cambió ninguna probabilidad de categoría ni de nave.
- Versión 2: Cilindro de sondeo: las cuatro pilas comunes son más pequeñas. Reinforced Hull Plate de 1.300 a 100, Ship Fragment de 9.000 a 1.000, Power Core de 450 a 20, Regular Cluster Chunk de 4 a 2. No ha cambiado la probabilidad de ningún premio ni de ninguna categoría.
- Versión 1: La primera tabla publicada.

<!-- containers-version:end -->
