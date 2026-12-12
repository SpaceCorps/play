<!-- wiki-i18n source: ed99d1dbe4a69ab2 -->
<!-- wiki-i18n title: Ranked -->
# Ranked: la cola competitiva {#ranked-the-competitive-queue}

**Competitivo** es la cola clasificatoria de la [Arena](/wiki/03-Mechanics/Arena.md): partidas contra pilotos de tu nivel, una puntuación que se mueve con cada partida, un rango con nombre de mineral y un premio al final de la temporada. Es la **única clasificación PvP**: el viejo Salón de la Fama de puntos por derribos es ahora un archivo ([El cambio de clasificación](#the-ranking-switch)).

**En un minuto**

- Necesitas **nivel de piloto 8**, el juego de escritorio y un sitio donde estar: no en una partida y no apartado de la Arena. Desde el vuelo se te saca primero del vuelo ([Entrar desde el vuelo](/wiki/03-Mechanics/Arena.md#entering-from-flight)).
- Dos colas, **1v1** y **3v3**, cada una con su propia puntuación. Tus diez primeras partidas de una cola son de **posicionamiento**.
- Una partida es **al mejor de tres rondas**, una vida por ronda. Se puede volar con todo lo que tengas: no hay límites de equipo.
- Una partida mueve tu puntuación 45 puntos como máximo. No se paga nada por partida: los premios llegan al final de una temporada.

## La búsqueda {#searching}

Abre la tarjeta **Competitivo** de la página de la Arena, elige la cola y la **región** (Europa, Norteamérica o Asia, cada una con tu latencia hacia ella) y pulsa **Buscar partida**. La búsqueda muestra cuánto has esperado y cuántos pilotos buscan contigo.

- **1v1** eres tú solo. **3v3** te acepta solo (te juntan con otros pilotos que buscan) o a un **grupo de exactamente tres** cuyo líder pulsa Buscar partida: todo el grupo entra en la cola y juega como un equipo. Las puntuaciones de los miembros pueden diferir como mucho 600 puntos, y al grupo se le busca con su puntuación más alta.
- La búsqueda mira dentro de **75 puntos** de la tuya y se amplía 25 cada 10 segundos. Prefiere un rival distinto del último.
- Las partidas se forman **dentro de tu región**. Tras 60 segundos sin ninguna, la búsqueda también puede mirar en la región más cercana, y entonces la **oferta** nombra el servidor y tu latencia antes de que aceptes.
- Tu equipamiento se **congela al empezar la búsqueda**: vuelas con la nave tal como está. Para cambiarla, cancela y busca de nuevo.

Cuando se encuentra una partida, **Acepta** en **11 segundos**. Si alguien rechaza o no responde, los demás vuelven a buscar con el tiempo que ya habían esperado, y quien rechazó espera **30 segundos** antes de volver a buscar.

## La partida {#the-match}

Las rondas duran 3 minutos en 1v1 y 4 en 3v3; al acabar el tiempo gana la ronda la mayor proporción de casco y escudo restante. Sigilo, camuflaje y EMP están permitidos, y en 3v3 una **Miyuki** puede reanimar a un compañero caído en 30 segundos. La progresión cuenta: Flux, clase, copiloto, bifurcaciones, módulos y kit de nave se aplican. **Abandonar cuenta como derrota** (tras la ventana de reconexión de 20 segundos), también antes de la primera ronda. Una partida en la que todos se desconectan es nula y no cambia nada. El resto es como en cualquier partida: [La partida](/wiki/03-Mechanics/Arena.md#the-match).

## Tu puntuación {#your-rating}

La puntuación es un número **Glicko-2**. Empiezas con **1500** y una incertidumbre alta, así que las primeras partidas la mueven más; el juego dice **«La puntuación aún se está ajustando.»** hasta que se asienta.

- Una partida cambia la puntuación **45 puntos como máximo**, en un sentido o en otro. En 3v3 las puntuaciones medias de los equipos deciden lo que se esperaba, y cada miembro se mueve según su propia incertidumbre. La puntuación en sí no tiene techo y **nunca baja de 600**.
- **Posicionamiento:** las diez primeras partidas de una cola muestran **«Partidas de posicionamiento: n de 10»**. No tienes rango hasta terminarlas, y no estás en la clasificación.
- Los **rivales repetidos** en 24 horas cuentan el 100 %, el 50 %, el 25 % y luego el 0 % de un cambio normal, de modo que ganar una y otra vez al mismo amigo vale menos; una partida que cuenta el 0 % no es de posicionamiento.
- Una pausa larga amplía la incertidumbre («provisional») pero **no quita nada** de tu puntuación.

## Los rangos {#the-ranks}

Ocho niveles con nombre de mineral, cada uno con tres divisiones de 100 puntos (Leviathan no tiene). Los nombres no se traducen.

| Nivel | Desde la puntuación |
| :--- | ---: |
| Velkonite | 600 |
| Daraxium | 900 |
| Nyxite | 1200 |
| Cataclysite | 1500 |
| Quorvium | 1800 |
| Orvium | 2100 |
| Dark Matter | 2400 |
| Leviathan | 2700 |

La división 1 es la entrada de un nivel y la 3 la más alta. Un **ascenso es inmediato**; caes a la división inferior solo cuando tu puntuación está **25 puntos por debajo** del inicio de la tuya. La pestaña **Clasificación** lista los 100 mejores de una cola (pilotos que han terminado sus partidas de posicionamiento), y la pestaña **Historial** lista cada partida con tu puntuación antes y después. Tu posición también está en tu perfil de piloto y en el resultado de cada partida clasificatoria.

## Temporadas y premios {#seasons-and-prizes}

Una temporada clasificatoria es **la temporada del juego** y acaba con el [reinicio](/wiki/03-Mechanics/Wipe-Timeline.md). Hasta el primer reinicio tras la apertura de la Arena, Competitivo funciona como **pretemporada**: sus puntuaciones se archivan y se reinician en ese reinicio, de modo que la primera temporada real empieza a todos en 1500 con 10 partidas de posicionamiento, y la pretemporada no paga nada. Unos 20 minutos antes de un reinicio no empieza ninguna partida clasificatoria nueva, y las que están en juego terminan.

Al final de una temporada, en un solo paso:

1. cada piloto que jugó se **archiva** con su puntuación, puesto y rango;
2. cada piloto que terminó sus partidas de posicionamiento recibe **un premio, según el mejor rango que tenga en cualquiera de las dos colas**: créditos que crecen con el nivel, un contenedor de botín desde Cataclysite y Quorvium, y para Leviathan un título. El personal fija las cantidades y cada tipo tiene un tope por temporada. Un piloto con bloqueo o apartado de la Arena no recibe nada;
3. cada puntuación **vuelve a medias hacia 1500**, se eleva la incertidumbre, y un piloto que había terminado su posicionamiento juega **5** partidas nuevas.

Lo que te dio la temporada está en tu Informe de temporada ([Temporadas y recompensas](/wiki/03-Mechanics/Seasons-and-Rewards.md#arena-seasons)). Tus equipamientos sobreviven al reinicio, tu puntuación no ([Equipamientos](/wiki/03-Mechanics/Loadouts.md#after-a-wipe)).

## El cambio de clasificación {#the-ranking-switch}

Con el cambio activado, **la puntuación de la Arena es la única clasificación PvP.**

- **El Salón de la Fama pasa a ser un archivo.** El último tablero de puntos por derribos se conserva como estaba, con la etiqueta **Puntos PvP (archivo)** en la página de Clasificaciones, en tu perfil y en la página de Estadísticas. Los puntos ya no cambian.
- **Los derribos de PvP en el mundo abierto no dan puntos de clasificación.** Un derribo sigue contando en tus estadísticas de derribos y en tus logros, y las reglas de derribos repetidos siguen vigentes, pero no suma nada a ninguna clasificación.
- **La puntuación PvP de un clan es su puntuación de torneos**, calculada solo a partir de los eventos de clan ([Clanes](/wiki/03-Mechanics/Clans.md#clan-score-from-tournaments)).
- **Veteranos.** Los pilotos del top 100 del tablero archivado de un mundo reciben una vez el título **Veterano**.
- **Las puntuaciones de la Arena no se siembran con los puntos por derribos antiguos**: miden el farmeo, no la habilidad.

Tres logros pertenecen a la Arena: **Debut en la Arena** (gana una primera partida), **Trepador de la clasificación** (gana 10 partidas Competitivas) y **Entre los cuatro mejores** (acaba entre los cuatro primeros puestos de un torneo con más de cuatro inscritos) ([Logros](/wiki/03-Mechanics/Achievements.md)).
