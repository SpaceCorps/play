<!-- wiki-i18n source: 9ead3d31bf4cc109 -->
<!-- wiki-i18n title: Propulsión -->
# Propulsión y velocidad {#propulsion-speed}

Los sistemas de propulsión determinan la velocidad de movimiento y la maniobrabilidad de tu nave.

## En un minuto {#in-one-minute}

- **Los motores producen velocidad, los propulsores van dentro de ellos y la aumentan.** Un motor admite de uno a tres propulsores (un Engine I uno, un Engine II dos, un Engine III y un Engine IV tres), y un núcleo adaptativo también (su nivel indica cuántos).
- **Dos familias de cinco niveles cada una.** Los Impulse Thruster aportan la mayor velocidad fija. Los Momentum Thruster aportan menos velocidad fija y multiplican más la velocidad. En las dos familias cada nivel es mejor que el de abajo, en ambas cifras.
- **Cuál va dónde.** Como regla, pon Momentum Thrusters en un Engine III o IV lleno (tres propulsores) e Impulse Thrusters en un núcleo adaptativo; en los motores más pequeños los dos están cerca en los niveles I y II, y desde el nivel III va por delante el Impulse. [La tabla de más abajo](#which-thruster-where) tiene las cifras. El motor más rápido, un Engine IV con tres Momentum Thruster V, da 63,3.
- **Cómo conseguirlos.** El nivel I de cada familia cuesta 20.000 créditos. Los niveles II a V se fabrican en Ensamblaje, cada uno a partir del anterior, y un propulsor nunca cambia de familia.

<!-- item-tree:begin -->
<!-- Generated from server/Data/Seeds/{items,recipes}.json and Resources/Rockets.json by scripts/trees-wiki.sh: don't edit by hand. -->

## Árbol de objetos {#item-tree}

Lo que fabrica Ensamblaje necesita antes su tecnología; pasa el cursor por un objeto para ver cuánto tarda en investigarse. El árbol de tecnologías, el combustible y el impulso: [Investigación](/wiki/03-Mechanics/Research.md).

```tree
Engine I | engine, shoddy | buy 20000 Credits | /wiki/06-Items/Propulsion.md#engines
Engine II | engine, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Engine I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#engines
Engine III | engine, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Engine II, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#engines
Engine IV | engine, eternal | craft 18000000 Credits, 180000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Engine III, 300 Ship Fragment, 56 Reinforced Hull Plate, 30 Power Core, 30 Dark Matter, 3 Lurker Fang, 6 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#engines
Impulse Thruster I | thruster, shoddy | buy 20000 Credits | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster I | thruster, shoddy | buy 20000 Credits | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster II | thruster, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Impulse Thruster I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster II | thruster, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Momentum Thruster I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster III | thruster, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Impulse Thruster II, 80 Ship Fragment, 4 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster III | thruster, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Momentum Thruster II, 80 Ship Fragment, 4 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster IV | thruster, epic | craft 4000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Impulse Thruster III, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster IV | thruster, epic | craft 4000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Momentum Thruster III, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster V | thruster, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Impulse Thruster IV, 200 Ship Fragment, 28 Reinforced Hull Plate, 16 Power Core, 15 Dark Matter, 2 Shade Mask, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster V | thruster, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Momentum Thruster IV, 200 Ship Fragment, 28 Reinforced Hull Plate, 16 Power Core, 15 Dark Matter, 2 Shade Mask, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#thrusters

Engine I => Engine II => Engine III => Engine IV
Impulse Thruster I => Impulse Thruster II => Impulse Thruster III => Impulse Thruster IV => Impulse Thruster V
Momentum Thruster I => Momentum Thruster II => Momentum Thruster III => Momentum Thruster IV => Momentum Thruster V
```
<!-- item-tree:end -->

## Motores {#engines}

Los motores son la fuente principal de empuje de tu nave. Un motor en una **ranura de habilidad** te da en cambio el **Afterburner** de la columna Efecto especial, una ráfaga de velocidad durante quince segundos (más con más motores), y no aporta empuje propio (consulta [Habilidades](/wiki/03-Mechanics/Abilities.md)).

| Nombre | Rareza | Velocidad base | Bono de velocidad % | Bono de escudo % | Ranuras | Efecto especial | Costo |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **Engine I** | Deficiente | +3,75 | +1,6 % | -2 % | 1 | Afterburner I | 20.000 créditos |
| **Engine II** | Común | +7,5 | +2,4 % | -8 % | 2 | Afterburner II | Solo fabricable |
| **Engine III** | Raro | +11,25 | +3,2 % | -15 % | 3 | Afterburner III | Solo fabricable |
| **Engine IV** | Eterno | +15 | +4 % | -15 % | 3 | Afterburner IV | Solo fabricable |

El **Engine II** se fabrica en [Ensamblaje](/wiki/06-Items/Overview.md#upgrading-modules) a partir de un Engine I, con 2.000 Thulium, 60 Ship Fragments, 1 Power Core y 4 Velkonite Reinforced Plates. El **Engine III** se fabrica allí a partir de un Engine II, con 4.000 Thulium, 110 Ship Fragments, 5 Power Cores, 1 Ancient Control Unit y 4 Dark Matter Plates ([Dark Matter y Dark Matter Plates](/wiki/03-Mechanics/Dark-Matter.md)). Cada uno conserva el grado de encantamiento y las bonificaciones del motor que consume ([Mejoras de módulos](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Quita primero de tu nave el motor que vas a consumir (y saca de él sus propulsores): un motor que está instalado o que lleva propulsores no se consume. El **Engine IV** es un objeto Void-Forged: Ensamblaje lo fabrica a partir de un Engine III, con Void Plates, un Abyssal Core, Dark Matter, 180.000 Thulium y 18.000.000 de créditos ([la receta](/wiki/06-Items/Overview.md#upgrading-modules)).

El bono de escudo de los motores figura en los datos del objeto, pero el juego nunca lo ha aplicado: los motores no debilitan tus escudos, y las tarjetas de los objetos lo omiten.

---

## Propulsores {#thrusters}

Los propulsores se instalan dentro de motores o de núcleos adaptativos para aumentar su aporte de velocidad. Hay dos familias de cinco niveles cada una: los **Impulse Thruster** aportan más velocidad fija y multiplican un poco la velocidad del motor en el que van, los **Momentum Thruster** menos velocidad fija, pero la multiplican más. En las dos familias cada nivel es mejor que el de abajo, tanto en velocidad fija como en multiplicador. Un motor (o núcleo adaptativo) con propulsores produce **su propia velocidad base más los aumentos fijos de velocidad de los propulsores, todo ello multiplicado por los multiplicadores de velocidad de los propulsores, multiplicados entre sí** ([cómo se calcula la velocidad](/wiki/03-Mechanics/Speed.md)): un Engine IV con tres Momentum Thruster V produce (15 + 3 x 11,135) x 1,0935 x 1,0935 x 1,0935 = 63,3, con tres Impulse Thruster V (15 + 3 x 14,025) x 1,02975 x 1,02975 x 1,02975 = 62,3, y un Adaptive Core II con dos Impulse Thruster IV produce (0 + 2 x 12,856) x 1,02603 x 1,02603 = 27,1 (24,8 con dos Momentum Thruster IV).

| Nombre | Rareza | Aumento fijo de velocidad | Multiplicador de velocidad | Costo |
| :--- | :--- | :---: | :---: | :--- |
| **Impulse Thruster I** | Deficiente | +3,896 | x1,01488 | 20.000 créditos |
| **Impulse Thruster II** | Común | +7,792 | x1,01859 | Solo fabricable |
| **Impulse Thruster III** | Raro | +11,688 | x1,02231 | Solo fabricable |
| **Impulse Thruster IV** | Épico | +12,856 | x1,02603 | Solo fabricable |
| **Impulse Thruster V** | Eterno | +14,025 | x1,02975 | Solo fabricable |
| **Momentum Thruster I** | Deficiente | +3,657 | x1,04315 | 20.000 créditos |
| **Momentum Thruster II** | Común | +7,315 | x1,05035 | Solo fabricable |
| **Momentum Thruster III** | Raro | +10,16 | x1,06473 | Solo fabricable |
| **Momentum Thruster IV** | Épico | +10,647 | x1,07912 | Solo fabricable |
| **Momentum Thruster V** | Eterno | +11,135 | x1,0935 | Solo fabricable |

### Qué propulsor va dónde {#which-thruster-where}

El Impulse aporta más velocidad fija y el Momentum multiplica más, así que cuál es más rápido depende de lo que el motor ya produce. La velocidad fija cuenta más donde hay poca velocidad que multiplicar: en un núcleo adaptativo (no tiene velocidad propia) y en un motor con uno o dos propulsores. Un multiplicador cuenta más en un Engine III o IV lleno, donde hay mucha velocidad que multiplicar, y allí ganan los Momentum Thrusters en todos los niveles. La velocidad que produce cada uno con propulsores de nivel IV en todas las ranuras:

| Dónde van los propulsores | Con Impulse Thruster IV | Con Momentum Thruster IV | Más rápido |
| :--- | :---: | :---: | :--- |
| Engine I, 1 propulsor | 17,0 | 15,5 | Impulse |
| Engine II, 2 propulsores | 35,0 | 33,5 | Impulse |
| Engine III, 1 propulsor | 24,7 | 23,6 | Impulse |
| Engine III, 2 propulsores | 38,9 | 37,9 | Impulse |
| Engine III, 3 propulsores | 53,8 | 54,3 | Momentum |
| Adaptive Core II, 2 propulsores | 27,1 | 24,8 | Impulse |

- **Niveles inferiores.** Desde el nivel III el Impulse gana en todos los casos salvo en un Engine III o IV lleno, por 0,1 a 3,1. En los niveles I y II las dos familias están como mucho a un punto fuera de un Engine III o IV lleno: el Impulse va por delante o igualado en un Engine I y en un Adaptive Core I o II; el Momentum va por delante o igualado en un Engine III o IV con uno o dos propulsores, en un Engine II con dos y en un Adaptive Core III. La excepción es un Engine III o IV lleno: allí el Momentum gana en todos los niveles, por 0,2 a 2,2.
- **El motor más rápido.** Un Engine IV con tres Momentum Thruster V: 63,3, algo por encima de un Impulse y dos Momentum Thruster V (63,2) o de tres Impulse (62,3).

La bonificación de multiplicador de velocidad de un propulsor, de la [Forja](/wiki/06-Items/Forge.md), hace crecer la parte por encima de 1 (una bonificación de +15 % sobre x1,0935 da x1,1075), y la Forja no sortea ninguna bonificación sobre un multiplicador de x1,04 o menos: en el x1,01488 a x1,02975 de un Impulse Thruster añadiría menos de 0,005 (+15 % sobre x1,02975 da x1,034). Un Impulse Thruster lleva una bonificación (su velocidad fija), un Momentum Thruster dos.

El nivel I de cada familia se vende por 20.000 créditos. Los niveles II a V se fabrican en [Ensamblaje](/wiki/06-Items/Overview.md#upgrading-modules), cada uno a partir del propulsor de la misma familia un nivel por debajo (un Impulse Thruster II a partir de un Impulse Thruster I, uno III a partir de uno II, uno IV a partir de uno III), con Thulium, botín y placas: 4 Velkonite Reinforced Plates de tu Skylab para el nivel II o III, y 4 Dark Matter Plates y una Ancient Control Unit para el nivel IV. Un propulsor nunca cambia de familia: eliges Impulse o Momentum al comprar el nivel I. Cada uno conserva el grado de encantamiento y las bonificaciones del propulsor que consume ([Mejoras de módulos](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Los propulsores no caben en una [ranura de habilidad](/wiki/03-Mechanics/Abilities.md); van dentro de motores y núcleos adaptativos. El nivel V es Void-Forged: Ensamblaje lo fabrica a partir del propulsor de nivel IV de la misma familia, con Void Plates, un Abyssal Core, Dark Matter, 90.000 Thulium y 9.000.000 de créditos.

### Cómo dejar atrás a los alienígenas {#outrunning-aliens}

Los alienígenas vuelan a 120 (Seeker), 160 (Phantasm), 175 (Bulwark), 180 (Goombah) y 230 (Crystalys). Una Ostirion (velocidad base 260) con un Engine II y dos propulsores vuela a 282,4 con Impulse Thruster I, 290,8 con II, 299,3 con III, 302,0 con IV y 304,8 con V: todos los niveles dejan atrás al Crystalys, incluso el Impulse Thruster I que se puede comprar. Los Momentum Thruster vuelan a menos de tres puntos de eso en esa nave (282,7 con un Momentum Thruster I; después 291,2, 298,5, 300,6 y 302,7 con II a V): todos los niveles de las dos familias quedan por encima de un Crystalys, al menos por 52,4.
