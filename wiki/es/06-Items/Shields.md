<!-- wiki-i18n source: ebe3cc8a0d83df4c -->
<!-- wiki-i18n title: Escudos -->
# Escudos y defensa {#shields-defense}

Los módulos defensivos aportan capacidad de escudo, absorben daño y recargan tus defensas.

<!-- item-tree:begin -->
<!-- Generated from server/Data/Seeds/{items,recipes}.json and Resources/Rockets.json by scripts/trees-wiki.sh: don't edit by hand. -->

## Árbol de objetos {#item-tree}

Lo que fabrica Ensamblaje necesita antes su tecnología; pasa el cursor por un objeto para ver cuánto tarda en investigarse. El árbol de tecnologías, el combustible y el impulso: [Investigación](/wiki/03-Mechanics/Research.md).

```tree
Light Shield Core | shield, shoddy | buy 20000 Credits | /wiki/06-Items/Shields.md#shield-cores
Basic Shield Core | shield, common | buy 2000 Thulium | /wiki/06-Items/Shields.md#shield-cores
Heavy Shield Core | shield, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Basic Shield Core, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cores
Void Aegis Core | shield, eternal | craft 18000000 Credits, 180000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Heavy Shield Core, 300 Ship Fragment, 84 Reinforced Hull Plate, 20 Power Core, 100 Cataclysite, 30 Dark Matter, 5 Revenant Ash, 6 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cores
Adaptive Core I | hybrid-generator, shoddy | buy 100000 Credits | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Adaptive Core II | hybrid-generator, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Adaptive Core I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Adaptive Core III | hybrid-generator, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Adaptive Core II, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Adaptive Core IV | hybrid-generator, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Adaptive Core III, 200 Ship Fragment, 42 Reinforced Hull Plate, 20 Power Core, 20 Dark Matter, 2 Shade Mask, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Absorption Shield Cell I | shield-cell, shoddy | buy 30000 Credits | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell I | shield-cell, shoddy | buy 30000 Credits | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell II | shield-cell, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Absorption Shield Cell I, 50 Ship Fragment, 8 Reinforced Hull Plate, 20 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell II | shield-cell, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Capacity Shield Cell I, 50 Ship Fragment, 8 Reinforced Hull Plate, 20 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell III | shield-cell, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Absorption Shield Cell II, 50 Ship Fragment, 10 Reinforced Hull Plate, 2 Power Core, 25 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell III | shield-cell, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Capacity Shield Cell II, 50 Ship Fragment, 10 Reinforced Hull Plate, 2 Power Core, 25 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell IV | shield-cell, epic | craft 5000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Absorption Shield Cell III, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell IV | shield-cell, epic | craft 5000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Capacity Shield Cell III, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell V | shield-cell, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Capacity Shield Cell IV, 150 Ship Fragment, 56 Reinforced Hull Plate, 12 Power Core, 80 Cataclysite, 20 Dark Matter, 4 Revenant Ash, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell V | shield-cell, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Absorption Shield Cell IV, 150 Ship Fragment, 56 Reinforced Hull Plate, 12 Power Core, 80 Cataclysite, 20 Dark Matter, 4 Revenant Ash, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cells

Light Shield Core -> Basic Shield Core => Heavy Shield Core => Void Aegis Core
Adaptive Core I => Adaptive Core II => Adaptive Core III => Adaptive Core IV
Absorption Shield Cell I => Absorption Shield Cell II => Absorption Shield Cell III => Absorption Shield Cell IV => Absorption Shield Cell V
Capacity Shield Cell I => Capacity Shield Cell II => Capacity Shield Cell III => Capacity Shield Cell IV => Capacity Shield Cell V
```
<!-- item-tree:end -->

## Núcleos de escudo {#shield-cores}

Equipa núcleos de escudo para generar barreras defensivas activas, en las ranuras de generador de tu nave o en tus [drones](/wiki/03-Mechanics/Drones.md) (la ranura de un dron cuenta como una ranura principal). Ten en cuenta que los escudos pesados reducen tu velocidad. Un núcleo de escudo en una **ranura de habilidad** te da en cambio el **Shield Surge** de la columna Efecto especial, una reparación del escudo durante diez segundos, y no aporta escudo propio (consulta [Habilidades](/wiki/03-Mechanics/Abilities.md)).

| Nombre | Rareza | Capacidad | Vel. de recarga | Absorción | Escudo % | Velocidad % | Ranuras de célula | Efecto especial | Costo |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Light Shield Core** | Deficiente | 10.000 | 333/s | 45 % | +5 % | -1 % | 1 | Shield Surge I | 20.000 créditos |
| **Basic Shield Core** | Común | 15.000 | 500/s | 50 % | +10 % | -3 % | 2 | Shield Surge II | 2.000 Thulium |
| **Heavy Shield Core** | Raro | 25.000 | 833/s | 55 % | +20 % | -5 % | 3 | Shield Surge III | Solo fabricable |
| **Void Aegis Core** | Eterno | 35.000 | 1.166/s | 60 % | +30 % | -5 % | 3 | Shield Surge III | Solo fabricable |

El **Heavy Shield Core** se fabrica en [Ensamblaje](/wiki/06-Items/Overview.md#upgrading-modules) a partir de un Basic Shield Core, con 4.000 Thulium, 30 Cataclysite, 12 Reinforced Hull Plates, 2 Power Cores, 1 Ancient Control Unit y 4 Dark Matter Plates ([Dark Matter y Dark Matter Plates](/wiki/03-Mechanics/Dark-Matter.md)). Conserva el grado de encantamiento y las bonificaciones del núcleo que consume ([Mejoras de módulos](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Quita primero el Basic Shield Core de tu nave (y saca de él sus células): un núcleo que está instalado o que lleva células no se consume.

La **absorción** es la parte de cada impacto que se llevan tus escudos; el casco recibe el resto. Un escudo solo tiene del **45 al 55 %**, y sus células suman el resto: el mejor escudo con las mejores células (un Heavy Shield Core con tres Absorption Shield Cell IV) llega al **91 %**, lo máximo que tiene una nave de serie. A eso se suman tres mejoras: la mejora Shield Absorbance Boost de la Tienda de temporada (+0,1 puntos por nivel, 100 niveles, 25 puntos de reinicio cada uno), las bonificaciones de absorción de la Forja y la investigación de Piloto Field Theory (+4, +7 o +10 puntos). Las fuentes de puntos de reinicio (hasta 1.105 por reinicio, que empiezan de nuevo en cada reinicio) compran en el primer reinicio 44 de esos 100 niveles (+4,4 puntos), lo que con un juego de grado Ascendido totalmente forjado da en torno al **106 %**, y con Field Theory III en torno al **116 %**. Aun así, la estadística no tiene tope en el 100 %: la *penetración de escudo* de un atacante se resta de ella, así que lo que una nave tiene por encima del 100 % es su margen frente a la penetración. Consulta [Mecánicas de los escudos](/wiki/03-Mechanics/Shields.md#2-shield-absorbance-damage-split-).

---

## Generadores híbridos (núcleos adaptativos) {#hybrid-generators-adaptive-cores-}

Los núcleos adaptativos funcionan como generadores híbridos, combinando capacidades de escudo y de velocidad. Admiten tanto propulsores como células de escudo en sus ranuras (un módulo por ranura, de cualquiera de los dos tipos). Su bono de escudo y de velocidad cuenta como el de un escudo o el de un motor (los cuatro mejores, por el rendimiento de la ranura). No tienen absorción: no cambian la absorción de tu nave, y las células que llevan solo suman capacidad y recarga. Solo los escudos se llevan una parte de un impacto, así que las células de un núcleo adaptativo necesitan también un escudo en la nave.

| Nombre | Rareza | Bono de escudo % | Bono de velocidad % | Ranuras | Efecto especial | Costo |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **Adaptive Core I** | Deficiente | +4 % | +1,29 % | 1 | — | 100.000 créditos |
| **Adaptive Core II** | Común | +6,4 % | +2,14 % | 2 | — | Solo fabricable |
| **Adaptive Core III** | Raro | +8 % | +2,57 % | 3 | — | Solo fabricable |
| **Adaptive Core IV** | Eterno | +9,6 % | +3 % | 3 | — | Solo fabricable |

El **Adaptive Core II** se fabrica en [Ensamblaje](/wiki/06-Items/Overview.md#upgrading-modules) a partir de un Adaptive Core I, con 2.000 Thulium, 60 Ship Fragments, 1 Power Core y 4 Velkonite Reinforced Plates. El **Adaptive Core III** se fabrica allí a partir de un Adaptive Core II, con 4.000 Thulium, 110 Ship Fragments, 5 Power Cores, 1 Ancient Control Unit y 4 Dark Matter Plates ([Dark Matter y Dark Matter Plates](/wiki/03-Mechanics/Dark-Matter.md)). Cada uno conserva el grado de encantamiento y las bonificaciones del núcleo que consume ([Mejoras de módulos](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Quita primero de tu nave el núcleo que vas a consumir (y saca de él sus propulsores y células): un núcleo que está instalado o que lleva módulos no se consume. El **Adaptive Core IV** es un objeto Void-Forged: Ensamblaje lo fabrica a partir de un Adaptive Core III, con Void Plates, un Abyssal Core, Dark Matter, 140.000 Thulium y 14.000.000 de créditos ([la receta](/wiki/06-Items/Overview.md#upgrading-modules)).

---

## Células de escudo {#shield-cells}

Las células de escudo se instalan dentro de núcleos de escudo o de núcleos adaptativos (tantas como ranuras tiene el núcleo) para potenciar ese núcleo. En un núcleo de escudo suben también su absorción, en puntos, y con ella la parte de cada impacto que se llevan tus escudos. Hay dos familias de cinco niveles cada una: las **Capacity Shield Cell** aportan más escudo y recarga, las **Absorption Shield Cell** más absorción (en cada nivel, el doble de absorción y la mitad de escudo y recarga que la Capacity de ese nivel). Capacity ayuda a una nave en la que el escudo decide el combate; Absorption, a una en la que lo decide el casco. Un núcleo con todas sus ranuras llenas de una misma célula: un Light Shield Core (1 ranura) da del 48 al 57 %, un Basic Shield Core (2 ranuras) del 56 al 74 % y un Heavy Shield Core (3 ranuras) del 64 al 91 %, de las células Capacity de nivel I a las Absorption de nivel IV. Desequipar el núcleo, o consumirlo como donante de una combinación de la [Forja](/wiki/06-Items/Forge.md), devuelve sus células al inventario.

| Nombre | Rareza | Aumento de capacidad | Aumento de recarga | Aumento de absorción | Costo |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Capacity Shield Cell I** | Deficiente | +4.000 | +250/s | +3 % | 30.000 créditos |
| **Capacity Shield Cell II** | Común | +8.000 | +500/s | +4 % | Solo fabricable |
| **Capacity Shield Cell III** | Raro | +12.000 | +750/s | +5 % | Solo fabricable |
| **Capacity Shield Cell IV** | Épico | +16.000 | +1.000/s | +6 % | Solo fabricable |
| **Capacity Shield Cell V** | Eterno | +20.000 | +1.250/s | +7 % | Solo fabricable |
| **Absorption Shield Cell I** | Deficiente | +2.000 | +125/s | +6 % | 30.000 créditos |
| **Absorption Shield Cell II** | Común | +4.000 | +250/s | +8 % | Solo fabricable |
| **Absorption Shield Cell III** | Raro | +6.000 | +375/s | +10 % | Solo fabricable |
| **Absorption Shield Cell IV** | Épico | +8.000 | +500/s | +12 % | Solo fabricable |
| **Absorption Shield Cell V** | Eterno | +10.000 | +625/s | +14 % | Solo fabricable |

El nivel I de cada familia se vende por 30.000 créditos. Los niveles II a IV se fabrican en [Ensamblaje](/wiki/06-Items/Overview.md#upgrading-modules), cada uno a partir de la célula de la misma familia un nivel por debajo (una Capacity Shield Cell II a partir de una Capacity Shield Cell I, una III a partir de una II, una IV a partir de una III), con Thulium, botín y placas: 4 Velkonite Reinforced Plates de tu Skylab para el nivel II o III, y 4 Dark Matter Plates y una Ancient Control Unit para el nivel IV. Una célula nunca cambia de familia: eliges Capacity o Absorption al comprar el nivel I. La célula nueva conserva el grado de encantamiento y las bonificaciones de la célula que consume ([Mejoras de módulos](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Las células no caben en una [ranura de habilidad](/wiki/03-Mechanics/Abilities.md); van dentro de escudos y de núcleos adaptativos.
