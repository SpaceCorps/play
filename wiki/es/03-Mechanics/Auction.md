<!-- wiki-i18n source: 8e8fb2568c9172f1 -->
<!-- wiki-i18n title: Subasta -->
# Subasta {#auction}

La subasta es el mercado de los pilotos y, a la vez, los lotes de cada hora del propio juego, en una página del menú de la estación. En vuelo se abre en una ventana: el botón **Subasta** (un martillo) de la barra de herramientas de arriba a la izquierda muestra la misma página sobre el juego, y se recuerdan la posición y el tamaño de la ventana. Funciona como en la estación, salvo que la munición, los cohetes y los EMP Charge se cuentan en vuelo, así que los pones a la venta desde la estación (la hoja de venta los muestra bloqueados, con el motivo); comprar y pujar puedes hacerlo desde cualquier sitio. Tiene cinco secciones. **Mercado** es lo que otros pilotos tienen a la venta y, después de todos sus anuncios, el almacén del comerciante volador: todos los tipos que lista la Subasta, a muchas veces el precio de la Tienda, como filas marcadas con su nombre en dorado, una insignia **NPC** y un signo de infinito; lo que la Tienda no vende cuesta tanto que comprárselo a él es el último recurso, y los recursos raros de fabricación mil veces más todavía ([Davidski](/wiki/03-Mechanics/Davidski.md)). **Órdenes de compra** es lo que los pilotos han pedido comprar, y donde haces las tuyas ([Órdenes de compra](#buy-orders)). **Lotes** son las ofertas del propio juego, tres cada hora. **Mis anuncios** es lo que tú tienes a la venta. **Historial** son tus ventas, tus compras y los lotes que has ganado, y cómo te ha ido comerciando.

![The hourly Lots: the ammo, rockets and EMP Charges the Auction puts up every hour, for Credits](../../img/wiki-img/shots/auction-lots.jpg)
![A listing picked in the Auction: the lots to buy, the price and what it leaves of your daily limit; Davidski's stock is in the list as rows marked NPC](../../img/wiki-img/shots/auction-market.jpg)
![My listings: the open ones with their time left, and what was sold or cancelled recently](../../img/wiki-img/shots/auction-mine.jpg)
![The sell sheet: the item, the lot size, the currency, the price with its Minimum, Quick and Fair chips, the time and the fees](../../img/wiki-img/shots/auction-sell.jpg)
![The Auction in flight: its page opens in a window over the game, from the gavel button of the toolbar](../../img/wiki-img/shots/auction-window.jpg)

<!-- market-glance:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

- Necesitas el **nivel 5** para usar la subasta: para publicar, comprar y pujar.
- Un anuncio se pone a precio por lote, en créditos enteros o en Thulium entero (no los dos), y nunca por debajo del precio mínimo del objeto. **No hay precio máximo.**
- Un precio en Thulium es como mínimo el precio mínimo en créditos dividido entre 1.000, redondeado hacia arriba, y solo para los objetos cuyo precio mínimo llega a 1 Thulium o más. Eso es todo lo que hace la tasa: **1 Thulium = 1.000 créditos es una regla para el precio mínimo, no un tipo de cambio.** No se cambia nada, no se muestra ningún valor y los créditos y el Thulium nunca se suman.
- Se pueden publicar 120 objetos distintos, y 119 de ellos también se pueden poner a precio en Thulium.
- Un anuncio dura 168 / 336 / 504 horas, a tu elección: las opciones son las mismas en todos los niveles.
- El **depósito** es el 0,25 % del precio por cada 24 horas que dura el anuncio, con un mínimo de 50 créditos o 1 Thulium. Lo pagas al publicar; nunca se devuelve, ni siquiera si cancelas el anuncio.
- Desde el nivel 10, el depósito es el 0,4 %.
- Tus primeros 10 anuncios de cada día UTC no pagan ningún depósito, con cualquier duración y precio. Un anuncio que cancelas cuenta igualmente como publicado. El impuesto de una venta es el mismo en todos los anuncios.
- El **impuesto** es el 5 % del precio. Se descuenta de lo que recibe el vendedor cuando se vende el anuncio.
- El depósito y el impuesto se queman: no van a parar a nadie.
- Desde el día 28 de la temporada hasta el reinicio no hay depósito ni impuesto.
- Desde el día 30 de la temporada la subasta está cerrada hasta que empieza la nueva temporada: no se puede publicar, comprar ni pujar nada. Aun así puedes cancelar tus anuncios.
- Cada moneda tiene su propio límite de lo que puedes vender y de lo que puedes comprar en 24 horas (tabla de niveles más abajo). Lo que ganas en los Lotes no cuenta.
- Entre dos pilotos, uno que compra al otro, pasan como máximo 32.000.000 créditos o 160.000 Thulium en 24 horas.

<!-- market-glance:end -->

## Objetos comercializables {#marketable-items}

Solo se pueden vender los objetos que has **ganado**. Todo lo que ganas lleva en el [Hangar](/wiki/03-Mechanics/Inventory.md#marketable-items) una pequeña etiqueta, **Comercializable**: lo que recoges en el espacio (botín de alienígenas, enjambres, Wardens y agujero negro: [Carga](/wiki/03-Mechanics/Cargo.md)), lo que paga una misión ([Misiones](/wiki/03-Mechanics/Quests.md#rewards)) y todo lo que fabrican el Ensamblaje y la Forja. Lo que has **comprado** en la Tienda, ganado en un lote, comprado en el Mercado, comprado a [Davidski](/wiki/03-Mechanics/Davidski.md), recibido con un código de bonificación, un paquete de invitación o el kit inicial, o recuperado como reembolso no es comercializable y no se puede volver a vender, para que nada se compre solo para revenderlo. Las placas que fabrica la Forja del Skylab tampoco son comercializables; las Reinforced Plates que paga una misión sí. Tampoco son comercializables la munición y los cohetes que fabrican la Impresora de munición y la Fábrica de cohetes del Skylab. Tampoco son comercializables los objetos que paga la Repetición de una misión.

La etiqueta es un número de unidades, no un interruptor: una pila de munición puede tener balas compradas y ganadas, y la tarjeta dice «Comercializable (3 de 5)». Cuando gastas parte de una pila (disparar, fabricar), se van primero las unidades normales, así que las comercializables duran más. Al combinar dos piezas en la [Forja](/wiki/06-Items/Forge.md#merge), la etiqueta se mantiene solo si las dos piezas la tenían, y la vista previa lo dice.

El chip **Solo comercializable** del Hangar muestra solo lo que puedes vender, y el **martillo** junto a la papelera de un objeto con etiqueta abre la hoja de venta de la Subasta para él. En el Ensamblaje, una receta cuyo resultado es comercializable lo dice, y un material que te falta tiene un enlace que abre la Subasta con su nombre en el cuadro de búsqueda.

Cuando llegó la Subasta (0.4.12), el equipo que ya tenías y que la Tienda no vende, y los recursos, se etiquetaron una vez. No se etiquetaron estos, porque la Tienda los vendió en su día o porque lo que tienes mezcla piezas compradas y ganadas: el Quantum Laser III, las Absorption Shield Cells II y III, el Engine II, el Adaptive Core II, los Impulse Thrusters II y III, las dos Reinforced Plates y la Base CPU I más antigua de cada piloto (la del kit inicial). Los nuevos de estos que ganes o fabriques sí llevan etiqueta.

## Qué se puede vender {#what-can-be-sold}

<!-- market-kinds:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Categoría | Objetos que puedes vender | Número |
| :--- | :--- | ---: |
| **Láseres** | Quantum Laser I, Quantum Laser II, Quantum Laser III, Starfire-III, Helios Beam, Abyssal Lance | 6 |
| **Amplificadores láser** | Damage Amp I, Crit Amp I, Penetration Amp I, Damage Amp II, Crit Amp II, Penetration Amp II, Damage Amp III, Crit Amp III, Penetration Amp III, Damage Amp IV, Crit Amp IV, Penetration Amp IV, Damage Amp V, Crit Amp V, Penetration Amp V | 15 |
| **Núcleos de escudo** | Light Shield Core, Basic Shield Core, Heavy Shield Core, Void Aegis Core | 4 |
| **Motores** | Engine I, Engine II, Engine III, Engine IV | 4 |
| **Adaptive Cores** | Adaptive Core I, Adaptive Core II, Adaptive Core III, Adaptive Core IV | 4 |
| **Células de escudo** | Absorption Shield Cell I, Capacity Shield Cell I, Absorption Shield Cell II, Capacity Shield Cell II, Absorption Shield Cell III, Capacity Shield Cell III, Absorption Shield Cell IV, Capacity Shield Cell IV, Absorption Shield Cell V, Capacity Shield Cell V | 10 |
| **Propulsores** | Impulse Thruster I, Momentum Thruster I, Impulse Thruster II, Momentum Thruster II, Impulse Thruster III, Momentum Thruster III, Impulse Thruster IV, Momentum Thruster IV, Impulse Thruster V, Momentum Thruster V | 10 |
| **Munición láser** | Standard Battery (en lotes de 100), Siphon Battery (en lotes de 10), Advanced Plasma (en lotes de 10), Siphon Battery II (en lotes de 10), Antimatter Battery I (en lotes de 10), Ultra Core (en lotes de 10), Dark Matter Ammo I (en lotes de 10), Antimatter Battery II, Experimental Fusion Core, Dark Matter Ammo II | 10 |
| **Cohetes** | Ember I, Lancet I, Rivet I, Scatter I, Ember II, Lancet II, Rivet II, Scatter II, Ricochet, Ember III, Lancet III, Rivet III, Scatter III, Flares, Marking Rocket, Freeze Rocket, Toxic Rocket, EMP Rocket, Shield Breaker, Support Rocket, Cooldown Rocket | 21 |
| **Consumibles** | EMP Charge, Energetic Wall II | 2 |
| **Extras** | Repair Drone I, Repair Drone II, Repair Drone III, Repair Drone IV, Cloaking CPU S, Base CPU I, Laser Optics I, Cloaking CPU M, Auto-Repair CPU, Cloaking CPU L, Auto-Rocket CPU, Laser Optics II, Base CPU II, Laser Optics III, Laser Optics IV, Rocket Launcher II, Laser Optics V, Repair Drone V, Rocket Launcher III, Rocket Launcher IV | 20 |
| **Blindaje de casco** | Hull Plating II, Hull Plating III, Hull Plating IV | 3 |
| **Recursos** | Cataclysite (en lotes de 100), Ship Fragment (en lotes de 100), Daraxium (en lotes de 100), Nyxite (en lotes de 100), Quorvium (en lotes de 10), Reinforced Hull Plate (en lotes de 10), Power Core, Velkonite Reinforced Plate, Dark Matter, Orvium Reinforced Plate, Void Alloy | 11 |

<!-- market-kinds:end -->

Las naves, los drones, las formaciones de drones, los potenciadores, las suscripciones y los [P.E.T.s](/wiki/03-Mechanics/Pets.md) no se pueden vender nunca, ni tampoco la Ancient Control Unit, los minerales Velkonite y Orvium, la Dark Matter Plate, la Jump CPU, las Extra Slots CPU, las P.E.T. Station I a III, los tres Cluster Chunks, la Energetic Wall I, la N.U.K.E. y la N.I.K.E. Las Dark Matter Plates no están en la Subasta en absoluto, ni como mercancía ni como precio. No se puede publicar un objeto equipado, encajado en otro objeto, montado en el Módulo de motores o el Módulo de defensa de tu Skylab, con módulos dentro o en el [Alijo de Transporte](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-), ni una Cloaking CPU, una EMP Charge o una Base CPU que ya se haya usado. La munición y los cohetes se venden desde la estación: aterriza primero tu nave.

## Vender {#selling}

Pulsa **Vender un objeto** (o el martillo del Hangar), elige lo que has ganado (un menú de categorías acota la lista, con las mismas categorías que el Mercado), escoge créditos o Thulium, fija el precio de un lote y cuánto dura el anuncio: 7, 14 o 21 días (la hoja empieza en 7). La hoja muestra el precio mínimo, tres chips que rellenan un precio (**Mínimo**; **Venta rápida**, uno por debajo del anuncio más barato ahora; y **Justo**, el precio de la última venta) y el depósito, el impuesto y lo que recibes, antes de publicar. Bajo el precio, **Anuncios similares** muestra en un gráfico lo que piden los demás pilotos por el mismo objeto con el mismo encantamiento, en la moneda que has elegido: tu precio es una línea en él, el más barato y la mediana de los demás, el precio mínimo, la última venta y el precio de la Tienda van marcados, una línea en palabras dice dónde quedaría tu precio y debajo se ven los tres anuncios más baratos (con menos de tres anuncios de otros, el gráfico deja su lugar a una lista sencilla). El **botón de gráfico** de un anuncio abierto en Mis anuncios abre el mismo gráfico para ese anuncio. Una pieza es un lote de uno; la munición y algunos recursos se venden en lotes de 10 o 100, y vendes un número entero de lotes. Lo que publicas sale de tu inventario y el servidor lo guarda hasta que se venda, lo canceles o caduque; entonces vuelve, con su etiqueta. Puedes cancelar en cualquier momento, incluso en los últimos días de una temporada. Un anuncio es una instantánea: para cambiar un precio, cancela el anuncio y publícalo de nuevo (el depósito se paga otra vez). Una pieza forjada aparece en la hoja tal como la llevará el anuncio: las bonificaciones de sus ranuras con las fracturas que tienen y su integridad.

Cada objeto tiene un **precio mínimo** y **no hay precio máximo**: pide lo que quieras. La tabla muestra el precio mínimo de algunos objetos.

<!-- market-bands:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Objeto | Se vende en lotes de | Precio mínimo, créditos | Precio mínimo, Thulium |
| :--- | ---: | ---: | ---: |
| Quantum Laser II | 1 | 32.000 | 32 |
| Quantum Laser III | 1 | 220.000 | 220 |
| Helios Beam | 1 | 1.800.000 | 1.800 |
| Absorption Shield Cell IV | 1 | 1.700.000 | 1.700 |
| Heavy Shield Core | 1 | 1.300.000 | 1.300 |
| Impulse Thruster IV | 1 | 1.600.000 | 1.600 |
| EMP Charge | 1 | 40.000 | 40 |
| Cloaking CPU S | 1 | 400.000 | 400 |
| Ultra Core | 10 | 800 | 1 |
| Lancet I | 1 | 200 | 1 |
| Ship Fragment | 100 | 600 | 1 |
| Dark Matter | 1 | 33.000 | 33 |

<!-- market-bands:end -->

Un precio en Thulium sigue una sola regla: el precio mínimo en créditos dividido entre la tasa, redondeado hacia arriba. La tasa no es un valor que el juego dé al Thulium. Es solo la forma de calcular el precio mínimo en Thulium, y por ella un anuncio en Thulium puede ser barato para un piloto que tiene Thulium. La mayoría de los vendedores pedirá créditos. Todo objeto salvo el **Quorvium** puede ponerse a precio en Thulium, también los baratos (munición, cohetes, los recursos comunes): su precio mínimo es entonces 1 Thulium, el paso más pequeño. Solo el Quorvium va únicamente en créditos, porque 1 Thulium sería más de lo que vale un lote suyo.

Tus **anuncios abiertos** (y un anuncio que un admin haya puesto en espera) ocupan huecos. Al subir de nivel tienes más huecos, hasta un máximo, y puedes vender y comprar más cada día. Cuánto puede durar un anuncio es igual en todos los niveles.

<!-- market-limits:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Nivel | Anuncios abiertos | Duración máxima | Al día, créditos (venta / compra) | Al día, Thulium (venta / compra) | Depósito por 24 h |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 5 | 20 | 504 h | 90.000.000 / 18.000.000 | 450.000 / 90.000 | 0,25 % |
| 6 | 40 | 504 h | 120.000.000 / 24.000.000 | 600.000 / 120.000 | 0,25 % |
| 7 | 70 | 504 h | 150.000.000 / 30.000.000 | 750.000 / 150.000 | 0,25 % |
| 8 | 100 | 504 h | 170.000.000 / 34.000.000 | 850.000 / 170.000 | 0,25 % |
| 9 | 100 | 504 h | 200.000.000 / 40.000.000 | 1.000.000 / 200.000 | 0,25 % |
| 10 | 100 | 504 h | 300.000.000 / 60.000.000 | 1.500.000 / 300.000 | 0,4 % |
| 11 | 100 | 504 h | 300.000.000 / 60.000.000 | 1.500.000 / 300.000 | 0,4 % |
| 12 | 100 | 504 h | 300.000.000 / 60.000.000 | 1.500.000 / 300.000 | 0,4 % |
| 13 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4 % |
| 14 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4 % |
| 15 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4 % |
| 16 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4 % |
| 17 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4 % |
| 18 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4 % |
| 19 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4 % |
| 20 o más | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4 % |

<!-- market-limits:end -->

## Comisiones {#fees}

Un anuncio cuesta un **depósito**, que se paga al publicar y nunca se devuelve, y una venta cuesta un **impuesto**, que se descuenta de lo que recibe el vendedor. Los dos se pagan en la moneda del anuncio y se **queman**: no van a parar a nadie, así que nadie gana comerciando consigo mismo. Tus **diez primeros anuncios de cada día UTC** no pagan ningún depósito, con cualquier duración y precio; un anuncio que cancelas cuenta igualmente como publicado, y el impuesto de una venta es el mismo en todos los anuncios. Un anuncio que el final de la temporada acorta paga el depósito de los días que dura, no de la duración que elegiste. En los dos últimos días de una temporada no hay depósito ni impuesto. Una orden de compra paga el mismo depósito al publicarse, y el vendedor que la cumple paga el impuesto ([Órdenes de compra](#buy-orders)).

<!-- market-fees:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Anuncio | Precio | Depósito | Impuesto | El vendedor recibe |
| :--- | ---: | ---: | ---: | ---: |
| Quantum Laser III: nivel 6, 168 h | 220.000 créditos | 3.850 créditos | 11.000 créditos | 209.000 créditos |
| Quantum Laser III: nivel 10, 336 h | 220 Thulium | 13 Thulium | 11 Thulium | 209 Thulium |
| Helios Beam: nivel 12, 504 h | 2.500.000 créditos | 210.000 créditos | 125.000 créditos | 2.375.000 créditos |
| Helios Beam: nivel 12, 504 h, en los últimos días de una temporada | 2.500.000 créditos | 0 créditos | 0 créditos | 2.500.000 créditos |

<!-- market-fees:end -->

Tu habilidad **Commerce** rebaja hasta la mitad el depósito de tus anuncios y órdenes de compra (redondeado hacia arriba, nunca a cero). El impuesto es el mismo para todos, y la tabla de arriba muestra la cifra de un piloto del primer nivel. Cada venta y cada orden de compra cumplida entrena la habilidad, tanto del vendedor como del comprador.

## Comprar {#buying}

El **Mercado** muestra lo que venden otros pilotos. Acota la lista con los **chips de categoría** (uno por cada tipo de objeto, con el número de anuncios que tiene), busca por nombre, filtra por encantamiento y moneda, y ordena por precio, por lo que termina antes o por lo más nuevo. Elige un anuncio para ver qué es, quién lo vende, cuánto dura y cómo está su precio frente a la última venta, el precio más bajo ahora y el precio de la Tienda. Una pila se compra en lotes enteros. Una compra grande te pide confirmar una vez más. El vendedor cobra al instante, menos el impuesto; tú no pagas depósito ni impuesto. Lo que compras **no es comercializable**: la página dice «Recibes: no comerciable» junto a **Comprar por …**, porque solo se puede vender lo que ganas. No puedes comprar tu propio anuncio. Un anuncio que se vende mientras lo miras dice «Ese anuncio ya no está.»

**Las filas de Davidski** van después de los anuncios de los pilotos. Cada tipo que vende tiene una fila en créditos y otra en Thulium, con su nombre en dorado, una insignia **NPC** y un signo de infinito en la cantidad y el tiempo restante: su existencia nunca se acaba y nunca cierra. La búsqueda, los chips de categoría y los filtros de encantamiento y de moneda acotan sus filas como cualquier anuncio (sus objetos son Estándar, así que ningún otro encantamiento las muestra); en cualquier orden, **Precio más bajo**, **Termina pronto** o **Más recientes**, van después del último anuncio de un piloto, por baratas que sean, y dentro de cada uno de los dos grupos se aplica tu orden. La lista se carga por páginas, así que aparecen cuando se ha cargado la última página de los anuncios de los pilotos: pulsa **Mostrar más** hasta que desaparezca. Elige una y **Comprar por …** va a él, no a un piloto ([Davidski](/wiki/03-Mechanics/Davidski.md#buying-from-him)): sus precios son muchas veces los de la Tienda, el límite diario de compra no lo cuenta, no hay vendedor al que pagar y lo que recibes no es comercializable. No aparece en ninguna pista de precio, en el historial ni en las estadísticas, que son solo de los pilotos.

## Órdenes de compra {#buy-orders}

Una **orden de compra** es el Mercado al revés. En lugar de esperar a que un piloto anuncie lo que necesitas, dices qué quieres, cuántos lotes y cuánto pagarás por un lote, y cualquier piloto que lo tenga puede vendértelo. La sección **Órdenes de compra** tiene dos vistas: **Se buscan**, las órdenes de los demás pilotos, y **Mis órdenes**, las tuyas. Necesitas el nivel 5, como para todo en la Subasta.

**Publicar una orden.** Pulsa **Nueva orden de compra**, elige el tipo, el número de lotes, créditos o Thulium, el precio de un lote y cuánto dura la orden: 7, 14 o 21 días. El precio nunca es menor que el precio mínimo del tipo, y no hay precio máximo; el Thulium está abierto a los mismos tipos que en un anuncio. Antes de publicarla, la hoja muestra lo que cuesta: **se retiene el precio entero**, que sale de tu cartera al instante (la página lo cuenta como **En órdenes**), y se paga y se quema un **depósito** igual que el de un anuncio. Tus diez primeras publicaciones de cada día UTC, anuncios y órdenes juntos, no pagan depósito. La hoja te avisa con palabras cuando ya hay anuncios a tu precio o por debajo (comprar uno sale más barato), cuando tu precio está muy por encima del anuncio más bajo, cuando tu cartera es demasiado pequeña o tus huecos están llenos, y una orden grande te pide confirmar una vez más. Las órdenes tienen huecos como los anuncios, con los mismos números por nivel (la tabla de la sección Vender), contados aparte de tus anuncios, y una orden no puede valer más que todo tu límite diario de compra.

**Solo objetos Estándar.** Una orden pide objetos Estándar: sin forjar, es decir, ninguna pieza Despierto, Resonante, Radiante ni Ascendido, y sin bonificaciones aleatorias. Un precio tiene que significar una sola cosa, y una pieza forjada es cada vez otra cosa. Las piezas forjadas se siguen vendiendo como anuncios, con su encantamiento y sus bonificaciones a la vista. También se muestra su integridad, y una pieza con una oferta abierta de la Forja no se puede anunciar hasta que elijas en ella; una oferta que lleva días sin respuesta se resuelve cuando seleccionas la pieza en la Forja, y la Subasta misma nunca la resuelve ([Forja](/wiki/06-Items/Forge.md#sockets)).

**Cuando se cumple.** Un piloto que vende a tu orden cobra al instante, y tú recibes los objetos al instante, con un aviso emergente y un sonido propio; una racha de cumplimientos es un solo aviso. Los objetos son **no comerciables**, como todo lo que compras. La orden sigue abierta por los lotes que aún se piden hasta que se cumple, la cancelas o caduca. Puedes cancelarla en cualquier momento, incluso en los últimos días de una temporada: el precio de los lotes que quedan vuelve entero. El depósito no vuelve, y nadie lo recibe: se quema.

**Vender a una orden.** En **Se buscan**, elige una orden y pulsa **Vender**. La hoja enumera tus objetos que encajan y el motivo de cada uno que no, un selector fija el número de lotes y **Recibes** muestra lo que cobras: el precio **menos el impuesto del 5 %**, que el comprador no paga. El chip **Puedo cumplir** muestra solo las órdenes que podrías cumplir desde tu hangar. Lo que cumple una orden tiene que ser comercializable (ganado, no comprado) y Estándar, y no puede estar equipado, encajado en otro objeto, en el Alijo de Transporte ni llevar módulos; un Cloaking CPU, un EMP Charge o un Base CPU no pueden haberse usado. La munición, los cohetes y los EMP Charge se venden desde la estación, como en un anuncio. No puedes cumplir tu propia orden, y una orden que se cumple mientras la miras dice «Esa orden de compra ya no está.» La hoja de venta de un objeto que vas a anunciar muestra la mejor orden abierta para él, para que puedas venderle a ella en su lugar.

**Los límites.** Una orden usa los límites de un anuncio y de una venta: nivel 5, los huecos, los límites diarios y el límite entre dos pilotos. Un cumplimiento cuenta para el límite diario de compra del comprador y el límite diario de venta del vendedor, cada uno en su propia moneda, así que un cumplimiento puede rechazarse cuando el comprador, o tú, han alcanzado uno. La regla de carga de cohetes y EMP Charge cuenta lo que has pedido: no puedes pedir más de lo que puedes llevar.

**Comisiones.** El comprador paga el depósito cuando se publica la orden, por los días que dura, y el vendedor paga el impuesto en cada cumplimiento. Los dos se pagan en la moneda de la orden y se **queman**. En los dos últimos días de una temporada no hay ninguno. Una orden que nadie cumple cuesta su depósito y nada más.

**Devoluciones.** Cuando una orden se cancela, caduca, la cancela un administrador o termina con el reinicio, el precio de los lotes que aún se piden vuelve entero a tu cartera. Las órdenes nunca se emparejan solas con los anuncios: si quieres un objeto anunciado a su precio, cómpralo.

## Límites {#limits}

Cada moneda tiene su propio límite diario de lo que puedes vender y de lo que puedes comprar, contado en las últimas 24 horas, y un límite de lo que pasa entre dos pilotos, para que una segunda cuenta no sea una forma rápida de mover una fortuna. Los créditos y el Thulium nunca se suman: quien vende por Thulium gasta su límite de Thulium y nada más. La hoja de venta te avisa cuando una venta pasaría tu límite diario de ventas, y cuando una compra pasaría tu límite diario de compras, el Mercado te lo dice y deja **Comprar por …** desactivado. Los límites crecen con el nivel, y Premium no cambia ninguno. Lo que ganas en los Lotes no cuenta.

El límite de venta es una **ventana móvil**, no un reinicio a una hora fija: cada venta cuenta durante 24 horas desde el momento en que ocurre, luego sale del total, y solo su propio importe vuelve a quedar libre. La Subasta te muestra cuánto has usado: una insignia en la cabecera de la página, si la página es lo bastante ancha (lo que has vendido y tu límite, de la moneda de la que has usado más; pasa el ratón por encima para ver las dos monedas y cuándo deja de contar tu venta más antigua) y una tarjeta arriba en la hoja de venta y en la venta a una orden de compra, de la moneda en la que vendes. Se vuelve ámbar a partir del 80 % del límite y roja en el límite. Se rechaza un anuncio que vale más que todo tu límite. Un anuncio que superaría el límite está permitido, pero solo puede venderse cuando las ventas más antiguas dejen de contar, y el botón **Vender** de una venta a una orden de compra espera cuando la venta superaría el límite. Unas pocas clases, la Laser Optics VI y el Rocket Launcher V, no pueden venderse en ningún nivel: su precio mínimo supera lo máximo que el nivel más alto puede vender en un día, o lo máximo que puede pasar entre dos pilotos. Siguen en la lista de la hoja de venta, en gris, con el motivo: «Ningún nivel puede venderlo».

Los cohetes de un anuncio, de un lote en el que vas en cabeza y de tu bodega cuentan todos para el máximo de un cohete que puedes llevar: un anuncio no sirve para llevar más de lo que permite la pila de la Tienda.

## Mis anuncios e Historial {#my-listings-and-history}

**Mis anuncios** muestra tus huecos y cada anuncio con su estado (abierto, vendido, cancelado, caducado, devuelto o en espera), un botón **Cancelar**, un **botón de gráfico** que sitúa tu precio frente a lo que piden los demás pilotos por el objeto, **Publicar de nuevo** para uno cerrado y un chip **Superado** cuando otro anuncio del mismo objeto pide menos. Un anuncio que ha caducado vuelve solo a tu inventario. El **Historial** empieza con tu actividad de los últimos 30 días: tus ventas y compras, lo que ingresaste y gastaste, las tasas e impuestos que pagaste, tu resultado neto, tu mejor venta, tu venta media y el objeto que más negociaste, y dos gráficos de línea: lo que ingresas cada día y tu resultado hasta ahora (para créditos o para Thulium, de uno en uno). Debajo está la lista de lo que vendiste, compraste y ganaste, con el impuesto. El juego guarda el libro de cuentas de la Subasta 90 días. Tus órdenes de compra tienen una lista propia, **Mis órdenes**, con cuánto se ha cumplido de cada una, el precio que sigue retenido, el tiempo que queda y **Cancelar**; el Historial muestra un cumplimiento como una venta o compra normal.

Te enteras de que algo se vende, o de que se cumple tu orden, por un aviso emergente, el sonido de la Subasta y el nuevo saldo, y por una insignia en la entrada de la Subasta mientras la página está cerrada. Una racha de ventas es un solo aviso. La Subasta tiene sus propios sonidos suaves, uno para cada cosa que haces o que te pasa allí (publicar, terminar, una venta, una puja, que te superen, ganar, publicar una orden, una orden cumplida, vender a una orden), y siguen el volumen de la interfaz.

## Los Lotes de cada hora {#the-hourly-lots}

Los Lotes son las ofertas del propio juego: munición, cohetes y EMP Charges, tres lotes cada hora (doce están abiertos a la vez), para pujar. Son una forma de comprar munición por menos de lo que pide la Tienda, y un sumidero: la puja ganadora se quema. Solo se abren los lotes de la tabla del día de abajo (nunca munición x1 ni x4, nunca Siphon Batteries, nunca un cohete de gama I, que vende la Tienda, ni nunca un cohete especial). Los lotes de cohetes son cohetes de gama II y III, que la Tienda no vende. **Las pujas por todos los lotes son en créditos**, pida lo que pida la Tienda por sus artículos: un lote de artículos que la Tienda vende por Thulium (por ejemplo, la munición x2 y x3 y la EMP Charge) se abre con el valor de ese precio en Thulium expresado en créditos, a 200 créditos por Thulium, de modo que puedes pujar por cualquier lote sin tener nada de Thulium. Puedes pujar por cualquier lote, lleves lo que lleves ya: un lote que ganas es tuyo entero, aunque te lleve por encima de la pila que la Tienda te deja comprar.

<!-- market-lots:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

- Al comienzo de cada hora UTC se abren 3 lotes nuevos, cada uno de un artículo distinto, y cada uno sigue abierto 4 horas, así que hay 12 abiertos a la vez.
- Cada mundo tiene sus propios lotes: Alpha, Beta y Gamma reciben estos lotes cada hora, con artículos distintos a la misma hora, con un tamaño que depende de los pilotos de ese mundo. Solo ves, pujas y ganas los lotes del mundo en el que vuelas. El Mercado y las órdenes de compra son comunes a los tres mundos.
- La puja inicial es el 20 % del precio de la tienda de lo que se ofrece. Cada puja posterior debe superar la puja más alta en al menos un 5 %, y en al menos 100 créditos.
- Un cohete de gama II o III, que la tienda no vende, abre al 20 % de su valor, lo que cuesta fabricarlo.
- Tu puja se paga al instante y queda retenida. Si alguien te supera, te la devuelven al instante.
- Una puja en los últimos 2 min de un lote mueve su final a 2 min después de la puja, como máximo 5 veces.
- Lo que ganas es para volar, no para comerciar: nunca es comercializable. La puja ganadora se quema. Un lote en el que nadie puja no se vende y no le cuesta nada a nadie.
- El tamaño de un lote depende de los pilotos de nivel 5 o más que han mirado la subasta en los últimos 3 días: con ninguno es el 10 % del tamaño de la tabla, con 30 o más es el tamaño completo, en pasos de 500 para munición, 50 para cohetes y 1 para EMP Charges.
- En las últimas 6 horas de una temporada no se crea ningún lote. El reinicio cancela los lotes que siguen abiertos y se devuelven todas las pujas.

<!-- market-lots:end -->

<!-- market-day:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Hora UTC | Lote | Tamaño completo | Puja inicial con tamaño completo |
| :--- | :--- | ---: | ---: |
| 00:00 | Scatter II | 450 | 126.180 créditos |
| 00:00 | Advanced Plasma | 50.000 | 1.000.000 créditos |
| 00:00 | Ultra Core | 10.000 | 400.000 créditos |
| 01:00 | Advanced Plasma | 25.000 | 500.000 créditos |
| 01:00 | Ultra Core | 50.000 | 2.000.000 créditos |
| 01:00 | Scatter II | 450 | 126.180 créditos |
| 02:00 | Lancet II | 4.450 | 1.247.780 créditos |
| 02:00 | Advanced Plasma | 10.000 | 200.000 créditos |
| 02:00 | EMP Charge | 5 | 100.000 créditos |
| 03:00 | EMP Charge | 5 | 100.000 créditos |
| 03:00 | Advanced Plasma | 50.000 | 1.000.000 créditos |
| 03:00 | Lancet II | 4.450 | 1.247.780 créditos |
| 04:00 | Ultra Core | 25.000 | 1.000.000 créditos |
| 04:00 | Advanced Plasma | 25.000 | 500.000 créditos |
| 04:00 | Rivet II | 4.450 | 1.247.780 créditos |
| 05:00 | Rivet III | 550 | 495.880 créditos |
| 05:00 | Advanced Plasma | 25.000 | 500.000 créditos |
| 05:00 | EMP Charge | 5 | 100.000 créditos |
| 06:00 | Advanced Plasma | 10.000 | 200.000 créditos |
| 06:00 | Ultra Core | 50.000 | 2.000.000 créditos |
| 06:00 | Ember III | 550 | 495.660 créditos |
| 07:00 | Advanced Plasma | 50.000 | 1.000.000 créditos |
| 07:00 | Ultra Core | 25.000 | 1.000.000 créditos |
| 07:00 | Rivet III | 550 | 495.880 créditos |
| 08:00 | Ember II | 4.450 | 1.247.780 créditos |
| 08:00 | Advanced Plasma | 10.000 | 200.000 créditos |
| 08:00 | EMP Charge | 5 | 100.000 créditos |
| 09:00 | Ultra Core | 50.000 | 2.000.000 créditos |
| 09:00 | Advanced Plasma | 25.000 | 500.000 créditos |
| 09:00 | Lancet III | 150 | 135.240 créditos |
| 10:00 | Scatter III | 550 | 495.880 créditos |
| 10:00 | Advanced Plasma | 25.000 | 500.000 créditos |
| 10:00 | EMP Charge | 5 | 100.000 créditos |
| 11:00 | EMP Charge | 5 | 100.000 créditos |
| 11:00 | Advanced Plasma | 50.000 | 1.000.000 créditos |
| 11:00 | Lancet II | 4.450 | 1.247.780 créditos |
| 12:00 | Advanced Plasma | 50.000 | 1.000.000 créditos |
| 12:00 | Ultra Core | 25.000 | 1.000.000 créditos |
| 12:00 | Scatter III | 550 | 495.880 créditos |
| 13:00 | Lancet III | 150 | 135.240 créditos |
| 13:00 | Advanced Plasma | 50.000 | 1.000.000 créditos |
| 13:00 | Ultra Core | 10.000 | 400.000 créditos |
| 14:00 | Ultra Core | 10.000 | 400.000 créditos |
| 14:00 | Advanced Plasma | 50.000 | 1.000.000 créditos |
| 14:00 | Ember II | 4.450 | 1.247.780 créditos |
| 15:00 | Advanced Plasma | 25.000 | 500.000 créditos |
| 15:00 | Ultra Core | 50.000 | 2.000.000 créditos |
| 15:00 | Lancet III | 150 | 135.240 créditos |
| 16:00 | Ultra Core | 50.000 | 2.000.000 créditos |
| 16:00 | Advanced Plasma | 10.000 | 200.000 créditos |
| 16:00 | Ember III | 550 | 495.660 créditos |
| 17:00 | Rivet II | 4.450 | 1.247.780 créditos |
| 17:00 | Advanced Plasma | 10.000 | 200.000 créditos |
| 17:00 | EMP Charge | 5 | 100.000 créditos |
| 18:00 | Advanced Plasma | 50.000 | 1.000.000 créditos |
| 18:00 | Ultra Core | 25.000 | 1.000.000 créditos |
| 18:00 | Scatter III | 550 | 495.880 créditos |
| 19:00 | Ember III | 550 | 495.660 créditos |
| 19:00 | Advanced Plasma | 25.000 | 500.000 créditos |
| 19:00 | EMP Charge | 5 | 100.000 créditos |
| 20:00 | Ultra Core | 25.000 | 1.000.000 créditos |
| 20:00 | Advanced Plasma | 25.000 | 500.000 créditos |
| 20:00 | Rivet II | 4.450 | 1.247.780 créditos |
| 21:00 | Advanced Plasma | 25.000 | 500.000 créditos |
| 21:00 | Ultra Core | 25.000 | 1.000.000 créditos |
| 21:00 | Rivet III | 550 | 495.880 créditos |
| 22:00 | Advanced Plasma | 10.000 | 200.000 créditos |
| 22:00 | Ultra Core | 50.000 | 2.000.000 créditos |
| 22:00 | Scatter II | 450 | 126.180 créditos |
| 23:00 | EMP Charge | 5 | 100.000 créditos |
| 23:00 | Advanced Plasma | 50.000 | 1.000.000 créditos |
| 23:00 | Ember II | 4.450 | 1.247.780 créditos |

<!-- market-day:end -->

Cuando pocos pilotos usan la Subasta, los lotes son pequeños, para que a un puñado de pilotos no se le ofrezcan miles de balas cada hora; crecen cuantos más pilotos miran.

**Pujar con un máximo.** En la hoja de puja, activa *Pujar automáticamente hasta un máximo* y escribe lo máximo que estás dispuesto a pagar. La Subasta puja entonces por ti: toma la puja más baja que acepta el lote y, cada vez que alguien te supera, vuelve a pujar, una subida mínima por encima de la puja más alta, hasta tu máximo y no más. La puja con la que vas en cabeza es la más baja que supera el siguiente mejor máximo, no tu máximo: con máximos de 500 y 800 créditos en un lote que abrió en 100, el más alto va en cabeza con 600, no con 800. Si dos máximos son iguales, gana el que se fijó primero. Todo tu máximo se retiene de tu cartera al fijarlo, así que ninguna puja automática puede fallar por falta de dinero; cuando el lote termina pagas solo la puja ganadora y el resto se te devuelve, y si alguien supera tu máximo se te devuelve todo al instante y se te avisa. En un lote en el que vas en cabeza, el botón **Máximo** sube tu máximo en cualquier momento o lo baja hasta tu puja actual. Fijar un máximo no es una puja, pero toda puja cuenta para la regla de prórroga, también la de la Subasta. Fijar un máximo tiene un sonido suave propio, en el volumen de efectos de sonido.

## La temporada y el reinicio {#the-season-and-the-wipe}

La Subasta sigue la temporada (consulta la [Cronología del reinicio](/wiki/03-Mechanics/Wipe-Timeline.md)). En los dos últimos días no hay comisiones. Desde el día 30, cuando empieza la cuenta atrás de cinco minutos del reinicio, está cerrada: no se publica, compra, pide ni puja nada, un lote que termina entonces se cancela y se devuelve su puja, y aun así puedes cancelar tus propios anuncios. Un anuncio nunca dura más allá del final de la temporada.

Con el reinicio, **cada anuncio abierto vuelve a su vendedor** como objetos sueltos, y el reinicio borra después los objetos sueltos como cualquier otro (solo se queda lo que guardas en el [Alijo de Transporte](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-)): así que vende, o cancela y guarda en el Alijo lo que quieras conservar. Los lotes que siguen abiertos se cancelan y las pujas se devuelven. Tus órdenes de compra abiertas terminan también: el precio que aún retienen vuelve entero a tu cartera, y el depósito se pierde. Los créditos y el Thulium tampoco se borran, hasta los [topes](/wiki/03-Mechanics/Wipe-Timeline.md#the-caps): el dinero que vuelve a tu cartera de las pujas por lotes y de las órdenes de compra cuenta antes de que se apliquen los topes.

## Lo que la Subasta no te da {#what-the-auction-does-not-give-you}

La Subasta sirve para comerciar con lo que ganas, y es honesta sobre sus límites.

- **Vender botín no es un grind.** Los botines en bruto de los alienígenas son solo recursos y valen entre el 0,4 y el 0,9 por ciento de lo que paga en bajas la misma hora de caza a nivel 5. Lo que el Mercado da a un piloto nuevo es el equipo que le pagan sus misiones y que no necesita (una vez), los recursos de las misiones de Desafío, las cajas de los jefes de enjambre y lo que fabrica.
- **No hay comerciante.** Una orden de compra es de un piloto y se cubre con su propio dinero: la Subasta no te compra a ningún precio. Las órdenes de compra, en las que un piloto dice qué quiere comprar y por cuánto, dan al vendedor un comprador que siempre está ahí, y al artesano, que compra materiales, fabrica equipo en el Ensamblaje y lo vende, una forma de pedirlos; una orden también puede esperar a un vendedor, o caducar y quemar su depósito. No cambian el primer punto.
- **El equipo de la Tienda no es para revender.** El equipo que has comprado en la Tienda no se puede volver a vender en la Subasta: eso incluye el Quantum Laser I y II, los Light y Basic Shield Core, Engine I y II, el primer grado de células y propulsores, los amps que vende la Tienda y la munición comprada. El único Quantum Laser II comercializable de un piloto es el que paga una misión una vez. La propia Tienda recompra las unidades que compraste en ella y que sigues teniendo sin instalar, por una fracción de su precio (algo más con tu habilidad **Commerce**), y nada más: lo que has ganado, fabricado, comprado a otros pilotos o recibido de regalo no lo recompra.
- **Las placas vienen de misiones.** Las Velkonite y Orvium Reinforced Plates del Mercado son las que pagan las misiones de Desafío. Las placas de la Forja se quedan fuera; si no, serían el mayor producto del Mercado.

Si un anuncio te parece raro, avísalo de la forma habitual: los administradores del juego pueden poner un anuncio en espera, devolverlo, pausar la Subasta o prohibir a un piloto usarla, y cada una de esas acciones queda registrada.
