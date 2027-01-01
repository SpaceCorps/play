<!-- wiki-i18n source: d05ec553036d6e11 -->
<!-- wiki-i18n title: Clanes -->
# Clanes {#clans}

Fundar un clan o unirte a uno te permite reunir recursos, mejorar el banco compartido, fijar tasas de impuesto, coordinarte con los miembros de tu facción y gestionar la diplomacia. Un clan también tiene trabajo que hacer en conjunto: cada día recibe una **línea diaria** de misiones que termina con un jefe que solo el clan puede dañar, y los puntos que gana compran **mejoras permanentes** para cada miembro. (En la página Clan del juego un clan se llama *flota*; sus puntos y mejoras se llaman allí puntos de flota y mejoras de la flota.) **Un clan pertenece a un mundo y desaparece con el reinicio:** solo puedes unirte a clanes de tu propio mundo, y en cada reinicio se disuelven todos los clanes ([Clanes y mundos](#clans-and-worlds)).

**En un minuto**

- Cada clan tiene una **página del clan** que puede abrir cualquier piloto de su mundo: nivel, pilotos, líder, descripción, enlace de Discord, requisitos, puntos combinados y mejoras ([La página del clan](#the-clan-page)). El líder y los colíderes la preparan en **Gestión** ([Gestión](#management)).
- Un clan tiene un **mundo** (el de su fundador), solo admite pilotos de ese mundo, y **el reinicio lo disuelve junto con su tesoro**: paga el Tesoro de la flota antes de que termine la cuenta atrás ([el reinicio](#the-wipe-disbands-every-clan)).
- El líder y los colíderes escriben [avisos](#clan-posts) para todo el clan, cada miembro ve [en qué mapa](#where-your-clan-mates-are) vuelan los demás, la ventana [Quién está conectado](#who-is-online) (tecla **H** por defecto) invita a tu grupo a cualquier piloto de tu mundo, el líder puede pagar una [bonificación diaria](#4-daily-bonus) del Tesoro de la flota, y la pestaña [Registro](#fleet-log) cuenta al clan lo que ha pasado en él.
- En vuelo, el botón **Clan** (un banderín) de la barra de herramientas de arriba a la izquierda abre la **ventana del clan**: la página del clan de la estación en una ventana sobre el juego, con las mismas pestañas, respuestas y botones; se recuerdan la posición y el tamaño de la ventana (versión 0.4.21 del juego o posterior; [Invocar a un guardián](#calling-a-warden) cuenta qué cambia en vuelo).
- Una guerra solo termina cuando el otro clan está de acuerdo, y una alianza o un pacto termina al instante cuando uno de los dos clanes lo cancela ([Diplomacia](#diplomacy)).
- Cada día tu clan recibe una [línea diaria](#daily-line): cuatro misiones hechas en orden (derribar alienígenas, volar una distancia y, algunos días, abatir jefes de enjambre) y después un [guardián del clan](#clan-wardens), un jefe que invocas tú y que solo tu clan puede dañar.
- Cada paso terminado paga puntos de clan al instante: 15, 15, 20, 20 y 30, o sea **100 puntos** por una línea completa.
- El líder y los colíderes gastan los puntos en tres [mejoras](#clan-points-and-boosts) de diez niveles cada una: **Daño** (hasta +5 %), **Thulium** (hasta +10 %) y **Créditos** (hasta +10 %).
- Un clan que termina todas las líneas ha comprado todos los niveles el **día 12**. Los puntos, los niveles y el propio clan terminan con el reinicio.
- Necesitas al menos **tres miembros** que hayan hecho su parte y **una tripulación grande** para el combate contra el guardián: desde la 0.4.13 un guardián tiene cinco veces el casco, el escudo y el daño láser que tenía, así que las tripulaciones que antes ganaban, de unos siete pilotos, ahora pierden ([qué tripulación hace falta](#how-big-a-crew)). Una tripulación demasiado pequeña pierde el combate: el clan conserva entonces los **70 puntos** de las cuatro misiones, pero la línea no se termina y no paga [tu recompensa](#the-reward-for-you).
- Un guardián paga un bote grande, repartido según el daño, y **cada piloto que causó el 5 % del daño o más recibe un cofre privado** con su parte del botín, que solo él ve y solo él puede recoger ([paga y botín](#warden-pay-and-loot)). Desde la 0.4.16 la paga es el triple, y mientras un guardián está en pie **llega cada minuto una oleada de Phantasm, Bulwark y (del Warden II en adelante) Goombah** (cada 40 segundos con el Wrath Warden III), dirigida contra los pilotos que golpearon al guardián, y con un **Crystalys** en cada oleada cuando al guardián le queda menos de la mitad del casco ([oleadas](#waves-of-aliens)).
- Tu nave muestra las mejoras que tiene en la ventana **Potenciadores**, como líneas de las categorías que suben ([dónde verlas](#the-three-boosts)).
- La línea y las mejoras requieren un juego de la versión 0.4.10 o posterior; la tarjeta de la ventana Potenciadores, la 0.4.12 o posterior; la página del clan, los avisos, la ventana de conectados, la bonificación diaria, las peticiones de paz, el registro y los clanes por mundo, la 0.4.16 o posterior.

![The Boosters window in flight: the Clan boosts card under the timed boosters lists your clan's tag and each boost with its bonus and level](../../img/wiki-img/shots/clan-boosters-window.jpg)
![Buying a level of a clan boost: the sheet shows the level, the bonus the whole fleet gets and the cost in clan points](../../img/wiki-img/shots/clan-boosts.jpg)
![Summoning a Warden for the clan](../../img/wiki-img/shots/clan-warden.jpg)
![The Clan window in flight: the clan page over the game, with the clan's Operations](../../img/wiki-img/shots/clan-window.jpg)

## Clanes y mundos {#clans-and-worlds}

### Un clan, un mundo {#one-clan-one-world}

Un clan pertenece a un **mundo**, Alpha, Beta o Gamma ([Mundos](/wiki/03-Mechanics/Wipe-Timeline.md#worlds-alpha-beta-and-gamma)): el del piloto que lo funda. Fundar no cuesta nada, pero antes tienes que haber elegido tu mundo.

- **Solo puedes unirte a un clan de tu propio mundo.** No puedes solicitar el ingreso en un clan de otro mundo, unirte a él, ser invitado por él ni aliarte con él, y el juego te dice por qué cuando lo intentas. Tampoco se puede invitar ni aceptar a un piloto de otro mundo.
- **Solo ves los clanes de tu mundo.** El registro de flotas y las dos clasificaciones (PvE y PvP) solo los listan a ellos, y la página de un clan de otro mundo no se abre. Los nombres y las etiquetas de los clanes son únicos entre los tres mundos: un nombre ocupado en Gamma no queda libre en Alpha hasta el reinicio.
- **Las alianzas, los pactos y las guerras se dan entre clanes de un mismo mundo.** Los que se hicieron entre mundos antes de la 0.4.16 siguen en pie hasta que se cancelan, y una guerra de ese tipo aún se puede terminar de común acuerdo ([Diplomacia](#diplomacy)).
- **Los clanes que ya existían** tomaron el mundo de su líder. Un miembro de otro mundo que ya estaba dentro se queda hasta el reinicio o hasta que se vaya; no se le puede volver a añadir.

### El reinicio disuelve todos los clanes {#the-wipe-disbands-every-clan}

En el [reinicio](/wiki/03-Mechanics/Wipe-Timeline.md) se disuelven todos los clanes, en los tres mundos. Con ellos desaparecen: los miembros, el **Tesoro de la flota**, las solicitudes y las invitaciones, las alianzas, los pactos y las guerras, los avisos, el registro, los requisitos, la descripción y el enlace de Discord, la bonificación diaria, los puntos de clan y los niveles de mejora, y la línea del día. El nombre y la etiqueta del clan vuelven a quedar libres, y un clan nuevo empieza en el nivel 1.

- **Te quedas con** todos los créditos que el clan ya te haya pagado (pagos, bonificaciones diarias, recompensas de la línea) y con tu cupo de donaciones, que el reinicio no restablece ([Donaciones](#2-donations)).
- **Pierdes** el clan y **todo lo que quede en su Tesoro de la flota**, a menos que el líder o un colíder lo haya pagado a los pilotos antes del reinicio ([Pagos del banco](#3-bank-payouts)).
- **La cuenta atrás avisa a los clanes.** Con su primera alerta, 5 minutos antes del reinicio, cada piloto que está en un clan recibe una línea y un aviso: el reinicio disuelve todos los clanes y su tesoro se pierde, y los líderes y colíderes deben pagar ya el Tesoro de la flota a sus pilotos. La tarjeta del Tesoro de la flota en Gestión dice lo mismo.

---

## La página del clan {#the-clan-page}

Cada clan tiene una página que **puede abrir cualquier piloto de su mundo**, esté o no en un clan. Haz clic en el nombre del clan en el **registro de flotas** (Clan, mientras no estés en ningún clan), en cualquiera de las dos **clasificaciones** o en el **perfil de un piloto**; el botón **Vista previa de la página del clan** de Gestión te muestra tu propio clan tal como lo ve un piloto de fuera. La página muestra:

- **El clan**: su nombre y etiqueta, el nivel, los pilotos que tiene ahora y los que admite su nivel («Nivel 2 · 14/25 pilotos»), el líder (haz clic en el nombre para ver su perfil), su mundo, cómo se unen los pilotos (Abierto, Por solicitud o Solo invitación), la **descripción** (hasta 200 caracteres, escrita por el líder o un colíder) y el **enlace de Discord** con un botón **Abrir Discord**. Solo se aceptan enlaces `discord.gg` y `discord.com/invite`, y el juego no abre ninguno más.
- **Puntos combinados**: los puntos de experiencia, honor, clasificación PvE y clasificación PvP de todos los pilotos que están ahora en el clan, sumados.
- **Requisitos** ([abajo](#requirements)), con una marca de verificación o una cruz según lo que cumplas.
- **Potenciadores del clan**: las mejoras que el clan ha comprado y cuántos días duran, hasta el reinicio.
- **Solicitar** o **Unirse ya**, como en el registro de flotas. El botón aparece en gris, con el motivo, cuando el clan está lleno o te falta algún requisito.

La página nunca muestra la lista de miembros, los tesoros, las solicitudes ni los puntos de clan: eso es para los miembros del propio clan.

### Requisitos {#requirements}

El líder y los colíderes pueden pedir dos cosas a un piloto que quiere entrar:

- **Un nivel mínimo**, de 1 (sin requisito) a 21.
- **Un rango mínimo**: una categoría de rango de corporación, desde **Piloto** (sin requisito) hasta **Almirante**: Piloto, Sargento, Teniente, Capitán, Mayor, Coronel, General, Almirante ([Rangos](/wiki/03-Mechanics/Ranks.md)). Una categoría cuenta desde su grado más bajo: un clan que pide Capitán admite a un Capitán júnior y a todos los pilotos por encima. Es el rango que tienes ahora en la clasificación de tu corporación en tu mundo.

Se comprueban cuando un piloto **solicita el ingreso o se une**. La **invitación** de un oficial se los salta, y también una solicitud que un oficial acepta. El registro de flotas los muestra como pequeñas cápsulas bajo el nombre del clan, en rojo la que no cumples, y un clan que no ha fijado nada no pide nada.

**Una solicitud cada vez.** Una solicitud que espera aparece como **Solicitado** en el **registro de flotas** y en la página del clan, también después de cerrar el menú y abrirlo de nuevo, y su botón sigue gris. Una segunda solicitud al mismo clan responde «Ya hay una solicitud pendiente» y no envía nada. Si un oficial del clan rechaza la tuya, puedes volver a solicitar a ese clan pasados **60 segundos**, y puedes enviar como máximo **5 solicitudes** en cualquier intervalo de 10 minutos, a todos los clanes juntos.

---

## Progreso del clan {#clan-progression}

Los clanes empiezan en el nivel 1 y pueden mejorarse hasta el nivel 5. Mejorar el clan exige pagar créditos del **banco del clan** (en el juego se llama **Tesoro de la flota**). Las mejoras aumentan la capacidad de miembros y los límites de pago diarios; las mejoras de clan (potenciadores) se compran con puntos de clan, no con niveles.

| Nivel del clan | Límite de miembros | Límite diario de pago (por miembro) | Costo de mejora (créditos) |
| :---: | :---: | :---: | :--- |
| **Nivel 1** | 15 | 2.000.000 Cr | — |
| **Nivel 2** | 25 | 4.000.000 Cr | 10.000.000 Cr |
| **Nivel 3** | 50 | 6.000.000 Cr | 100.000.000 Cr |
| **Nivel 4** | 75 | 8.000.000 Cr | 1.000.000.000 Cr |
| **Nivel 5** | 100 | 10.000.000 Cr | 10.000.000.000 Cr |

---

## Gestión {#management}

La pestaña **Gestión** de la ventana del clan (hasta la 0.4.16 se llamaba Admin) es para el líder y los colíderes; los demás miembros ven un candado. Sus tarjetas, de arriba abajo:

- **Protocolo de reclutamiento**: cómo se unen los pilotos. **Abierto** admite al instante a todo piloto que cumpla los requisitos, **Por solicitud** deja que un oficial decida sobre cada solicitud, **Solo invitación** no admite a nadie que no haya sido invitado.
- **Configuración fiscal**: la tasa de impuesto diaria, del 0 % al 5 % ([Impuesto diario](#1-daily-taxation)).
- **Requisitos de ingreso**: el nivel mínimo y el rango mínimo ([Requisitos](#requirements)).
- **Página del clan**: la descripción (200 caracteres) y el enlace de Discord que leen los pilotos de fuera del clan, y el botón **Vista previa de la página del clan** ([La página del clan](#the-clan-page)). Los miembros del clan leen el enlace en el Resumen.
- **Tesoro de la flota**: los créditos de las donaciones y del impuesto diario, con el recordatorio de que el reinicio disuelve el clan y el tesoro se pierde.
- **Tesoro de Thulium**: una segunda bolsa, que aparece junto al Tesoro de la flota en la cabecera de la ventana del clan. No tiene nada y no entra ni sale nada de ella: está reservada para una actualización futura.
- **Progreso de la flota** y **Mejoras**: los cinco niveles con los pilotos que admite cada uno, lo máximo que se puede pagar a un miembro en un día y el precio, y el botón de mejora del líder. Solo el líder mejora el clan.
- **Bonificación diaria**: el importe del líder para cada rango ([Bonificación diaria](#4-daily-bonus)).

---

## Economía e impuestos del clan {#clan-economy-taxation}

Los clanes funcionan con un sistema financiero basado en impuestos:

### 1. Impuesto diario {#1-daily-taxation}

- **Tasa de impuesto**: el líder o los colíderes pueden fijar una tasa de impuesto diaria de entre el **0 % y el 5 %**.
- **Cobro automático**: una vez al día (UTC), el servidor cobra automáticamente los impuestos a todos los miembros del clan.
- **Fórmula**: el impuesto se calcula como `ClanTaxRate` del saldo actual de créditos de cada miembro.
  - *Ejemplo*: si tienes 10.000.000 de créditos y el impuesto del clan es del 2 %, se descontarán 200.000 créditos de tu cuenta y se ingresarán en el Banco del clan.
  - También se pueden hacer donaciones voluntarias de créditos, hasta el límite de la sección siguiente.

### 2. Donaciones {#2-donations}

- **Donar**: cualquier miembro puede enviar créditos al Banco del clan desde la página Clan. La ventana muestra lo que aún puedes enviar.
- **Límite de donaciones**: un piloto puede enviar como máximo **2.000.000 de créditos a clanes en cualquier periodo de 24 horas**, contando todos los clanes en los que haya estado. Salir de un clan y unirse a otro no da una asignación nueva.
- **Sin reinicio diario**: las 24 horas se desplazan. Cada donación deja de contar exactamente 24 horas después de hacerse, y la ventana te dice cuándo ocurre con la más antigua y cuánto se recupera. Una donación que supere lo que queda se rechaza entera.
- El impuesto diario no es una donación y no gasta tu asignación.

### 3. Pagos del banco {#3-bank-payouts}

- **Límites de pago**: los líderes y oficiales del clan pueden repartir créditos del Banco del clan a miembros concretos.
- **Límite diario**: un miembro no puede recibir más de `2,000,000 * ClanLevel` créditos en pagos en un mismo día natural (UTC).

### 4. Bonificación diaria {#4-daily-bonus}

El líder puede pagar a cada miembro, una vez al día, una bonificación fija del Tesoro de la flota.

- **Fijarla.** En la tarjeta **Bonificación diaria** de Gestión, el líder introduce un importe para cada rango: Piloto, Veterano, Colíder y Líder. **0 desactiva un rango**; cualquier otro importe va de **1.000 a 2.000.000 de créditos**. Los colíderes ven la tarjeta y no pueden cambiarla. Guardar no saca nada del tesoro. La tarjeta muestra lo que costaría un día completo si jugara todo el mundo y para cuántos días alcanzaría el tesoro.
- **Pago.** A un miembro se le paga **una vez por día**, en su primera comprobación de ese día: cuando se conecta, cuando cambia el día estando en línea y cuando el líder guarda importes nuevos. El día es el de la línea del clan, que cambia a las **00:00:00 UTC** ([El día](#the-day)). El piloto recibe una línea del Sistema y una línea en el Registro del juego, y el Resumen muestra «Bonificación diaria: X créditos» y si hoy se ha pagado.
- **Quién.** Un piloto que lleva **al menos 24 horas** en el clan, y **una bonificación por piloto y día entre todos los clanes**: quien entra y sale de clanes para cobrar más cobra una vez.
- **Un tesoro corto.** El tesoro solo paga lo que tiene y nunca baja de cero. Cuando no puede pagar el importe de un miembro, ese día se le salta, aunque el tesoro se llene más tarde, y el [Registro de la flota](#fleet-log) lo anota una vez. Los pilotos cobran por el orden en que se conectan hasta que el tesoro se vacía.
- **No es un pago.** La bonificación no gasta el límite de pago diario de un miembro.

---

## Jerarquía y rangos {#hierarchy-roles}

Los clanes usan una estructura de rangos basada en roles para gestionar los permisos:

- **Líder (rol 3)**: tiene acceso administrativo completo, incluido mejorar, fijar impuestos, los requisitos, la página del clan, la bonificación diaria, la diplomacia, los avisos, los ascensos, las expulsiones y la disolución del clan.
- **Colíder (rol 2)**: puede fijar tasas de impuesto, los requisitos y la página del clan, pagar créditos, gestionar la diplomacia, escribir avisos y ascender o degradar a rangos inferiores.
- **Veterano (rol 1)**: miembro de confianza que puede aceptar solicitudes nuevas de ingreso al clan.
- **Miembro (rol 0)**: jugador normal sin permisos administrativos.

### Tabla de permisos {#permissions-table}

| Acción | Líder | Colíder | Veterano | Miembro |
| :--- | :---: | :---: | :---: | :---: |
| **Disolver el clan** | ✅ | ❌ | ❌ | ❌ |
| **Mejorar el clan** | ✅ | ❌ | ❌ | ❌ |
| **Fijar la tasa de impuesto** | ✅ | ✅ | ❌ | ❌ |
| **Fijar los requisitos y la página del clan** | ✅ | ✅ | ❌ | ❌ |
| **Fijar la bonificación diaria** | ✅ | ❌ | ❌ | ❌ |
| **Escribir avisos del clan** | ✅ | ✅ | ❌ | ❌ |
| **Pagar créditos** | ✅ | ✅ | ❌ | ❌ |
| **Gestionar la diplomacia** | ✅ | ✅ | ❌ | ❌ |
| **Comprar mejoras del clan** | ✅ | ✅ | ❌ | ❌ |
| **Invocar al guardián del clan** | ✅ | ✅ | ❌ | ❌ |
| **Ascender / expulsar** | ✅ | ✅* | ❌ | ❌ |
| **Aceptar solicitudes** | ✅ | ✅ | ✅ | ❌ |

*\*Los colíderes solo pueden ascender, degradar o expulsar a miembros de un rango inferior al suyo.*

### Cuando el líder se va {#when-the-leader-leaves}

Un líder no puede salir de un clan que aún tiene otros miembros: antes debe ascender a un colíder a líder (el líder pasa a colíder) o salir el último, lo que disuelve el clan. Si el líder elimina su cuenta (Configuración › Cuenta), el liderazgo pasa al miembro de mayor rango y, en caso de empate, al que lleve más tiempo; un líder que esté solo en el clan lo disuelve, banco incluido.

---

## Avisos del clan {#clan-posts}

Un **aviso** es una nota corta para todo el clan, un tablón de anuncios para las noticias de los oficiales. Está en la pestaña **Avisos** de la ventana del clan.

- **Quién escribe.** El líder y los colíderes. Todos los miembros leen. El líder y los colíderes borran cualquier aviso, y un autor borra el suyo, incluso después de ser degradado.
- **El texto.** Hasta **200 caracteres** en una sola línea, con un contador bajo el cuadro; Intro lo envía. **Sin enlaces**: un aviso que lleve uno se rechaza.
- **Límites.** Un aviso por autor cada **10 segundos**, y el clan guarda **20** a la vez: el 21.º desplaza al más antiguo.
- **Cuánto dura.** Un aviso dura hasta el reinicio.
- **Aviso a los miembros.** Los miembros que están en línea reciben un mensaje emergente («Nova publicó un aviso en la flota.») y un sonido suave, como mucho una vez cada segundo y medio, lleguen los avisos que lleguen. La lista muestra primero el más reciente, con el autor y hace cuánto se escribió.

## Dónde están tus compañeros de clan {#where-your-clan-mates-are}

La columna **Mapa** de la lista de miembros muestra el sector en el que vuela cada piloto de tu clan («T-2»), con el mundo delante cuando no es el tuyo («Beta · T-2»). Se vuelve a leer cada 10 segundos mientras la lista está abierta. Solo se muestra el **mapa**, nunca coordenadas, y no se guarda nada. Un piloto que está **atracado o desconectado** aparece como **Desconectado**, y también uno cuya nave camuflada no podrías ver en un mapa ([Cloaking CPU](/wiki/06-Items/Extras.md#cloaking-cpu)): un clan no anula un camuflaje.

La columna **Última vez** junto a ella dice hace cuántos días jugó cada piloto de tu clan: **Hoy**, **Hace 1 día**, **Hace 12 días**, en los días del servidor (UTC), en ámbar desde los 14 días y en rojo desde los 30. Es un número entero de días y nunca una fecha ni una hora; un piloto que vuela ahora mismo figura como Hoy, y un piloto del que el servidor no tiene registro, como un guion. Solo los miembros del clan la ven, y solo sobre su propio clan; no se guarda nada para ella (el servidor lee los días que ya guarda para sus estadísticas de uso y para la clasificación de compañías, que quita a un piloto que lleva 30 días sin aparecer). Así un líder o un veterano sabe quién del clan sigue activo.

La columna **Skylab** que la acompaña muestra dónde está el [Skylab](/wiki/03-Mechanics/Skylab.md#clan-skylabs) de cada piloto en el mapa del universo, con el código de la celda: «Atracado en H3» en el puerto de una corporación, «H3, rumbo a K7 en 3 h 12 min» en un viaje (la última celda que pasó, adónde va y el tiempo que falta), «Estacionado en K7» mientras caza y «Destruido en H3» cuando se agotó su casco. Se lee junto con la columna Mapa, y un piloto que aún no tiene mapa del universo (un Núcleo por debajo del nivel 15) muestra un guion. La columna aparece cuando algún piloto de tu clan tiene uno. Solo la ve tu propio clan y un camuflaje no oculta un Skylab. Una destrucción solo se muestra cuando su piloto ha vuelto a mirar el Skylab o le ha dado una orden.

## Quién está conectado {#who-is-online}

El botón **Quién está conectado** de la barra de herramientas del sistema (arriba a la derecha) o la tecla **H** (por defecto) (reasígnala en Configuración › Controles) abre la ventana **Pilotos conectados**.

- **Quién aparece.** Los pilotos que vuelan ahora en **tu mundo**, sin contarte a ti: Alpha, Beta y Gamma no se encuentran. Un piloto cuya nave camuflada no puedes ver no aparece ni se cuenta. La ventana muestra como máximo **100** filas, primero tus compañeros de clan, luego los niveles más altos y luego por nombre, y arriba el número real de pilotos conectados.
- **Qué muestra una fila.** El nombre, el nivel, la corporación, la etiqueta del clan y el símbolo de rango del piloto: lo que el chat y las clasificaciones ya muestran. Nunca una posición, un mapa ni el estado de la nave. Un **nombre dorado** significa que el piloto ha apoyado el juego con Premium en algún momento, como en el chat; una **corona dorada** tras el nombre significa que su Premium está activo ahora.
- **Búsqueda.** Escribe parte de un nombre o de una etiqueta de clan; la ventana vuelve a preguntar al servidor cuando la lista estaba recortada.
- **Invitar.** El botón **Invitar** de una fila es la invitación propia de la ventana Grupo ([Grupos](/wiki/03-Mechanics/Groups.md)), con las mismas respuestas y rechazos (el piloto está en un grupo, el grupo está lleno, No molestar está activado). El botón sale en gris, con el motivo al pasar el ratón, cuando el juego ya sabe que la invitación se rechazaría.
- La lista se vuelve a leer cada 10 segundos mientras la ventana está abierta.

---

## Chat del clan {#clan-chat}

La pestaña **Clan** del chat ([Canales de chat](/wiki/03-Mechanics/Groups.md#chat-channels), el comando `/c`) es solo para los miembros de tu clan. El servidor guarda sus últimas **200 líneas**, ninguna de más de **14 días**, de modo que un miembro que no estaba conectado las encuentra al iniciar sesión o al entrar: la más antigua primero, bajo una línea que dice cuánto tiempo se guarda el chat, con la fecha en las líneas de días anteriores. Quien deja el clan o es expulsado no recibe nada más. Cuando el clan se disuelve, por su Líder o con [el reinicio](#the-wipe-disbands-every-clan), sus líneas se borran con él. El chat funciona en todos los servidores: una línea escrita mientras vuelas desde un servidor regional llega a tu clan estén donde estén sus miembros, y las líneas guardadas también te llegan allí.

---

## Línea diaria {#daily-line}

Cada clan recibe una **línea diaria** al día: cinco pasos, hechos **en orden**, por todo el clan junto. Los cuatro primeros son misiones: derribar tantos alienígenas, volar tanta distancia o, algunos días, abatir jefes de enjambre. El quinto es un **guardián del clan**, un jefe al que invocas y destruyes. Abre **Clan** y su pestaña **Operaciones** para ver la línea de hoy, el paso abierto con su barra, tu propia parte y el tiempo que queda.

### Los cinco pasos {#the-five-steps}

| Paso | Qué | Puntos de clan |
| :---: | :--- | ---: |
| 1 | Primera misión | 15 |
| 2 | Segunda misión | 15 |
| 3 | Tercera misión | 20 |
| 4 | Cuarta misión | 20 |
| 5 | El guardián del clan del día | 30 |
| | **Una línea terminada** | **100** |

- Solo cuenta el **paso abierto**. Un derribo hecho mientras el paso 1 está abierto cuenta para el paso 1 y para nada más. Cuando el paso 1 termina, el paso 2 se abre desde cero. Lo que derribes por encima del objetivo de un paso no se guarda para el siguiente.
- Un paso paga sus puntos **en el momento en que termina**. Un clan que termina las cuatro misiones y luego no consigue reunir una tripulación para el guardián, o pierde el combate, conserva igualmente **70 puntos**; [tu recompensa](#the-reward-for-you) solo llega con la línea terminada.
- El trabajo de todos va a **un solo contador compartido**: los derribos del alienígena del paso abierto y la distancia que vuelan todos tus miembros se suman, así que nadie tiene que hacer un paso solo.

### El día {#the-day}

- El día de un clan es un **día UTC**: cambia a las **00:00:00 UTC**, para todos los clanes en el mismo momento, igual que el impuesto diario del clan. La pestaña Operaciones cuenta atrás hasta ese momento. «Día *n* de 29» cuenta los días UTC de la temporada, y el primero es lo que queda del día en que empezó la temporada. Un clan fundado a las 15:00 recibe la línea de ese día durante lo que quede de él, con los mismos recuentos, mínimos y recompensas. (El día propio de la temporada, que cuentan el PvP, los enjambres y el [reinicio](/wiki/03-Mechanics/Wipe-Timeline.md#30-day-season-schedule), sigue cambiando a la hora del día en que empezó la temporada.)
- Una línea que no se termina **caduca** cuando acaba el día. Los pasos ya hechos conservan sus puntos, el progreso del paso abierto se pierde y no se puede recuperar. Las líneas corren los días 1 a 29 de la temporada; la línea 29 dura hasta que empieza la cuenta atrás del reinicio.
- Los pilotos del clan que están conectados reciben una línea del Sistema cuando empieza la línea nueva, cuando se termina un paso y **una hora antes del cambio** si la línea no está terminada.

### Niveles de dificultad {#difficulty-tiers}

Cada día el juego toma el **nivel medio de los cinco pilotos de mayor nivel** del clan (todos, si tiene menos de cinco) y fija con él la categoría del día:

| Categoría | Nivel medio | Guardián |
| :--- | :--- | :---: |
| Recluta | menos de 4 | I |
| Veterano | de 4 a menos de 7 | II |
| Élite | 7 o más | III |

La categoría decide cuántos alienígenas piden las misiones, qué alienígena pide el paso «pesado» y lo fuerte que es el guardián. **Los puntos son los mismos en todas las categorías.** Los pilotos nuevos de nivel bajo no hunden la categoría: solo cuentan los cinco mejores.

### Quién cuenta {#who-counts}

- **Cuenta el total del clan.** Las barras de la pestaña Operaciones son las de todo el clan.
- **Tu mínimo.** Para compartir la recompensa del día debes hacer el **5 % del trabajo del día**, unos ocho minutos de caza real. La pestaña lo muestra como «Tu trabajo de hoy: 312 de 469 unidades». Una unidad de trabajo es un segundo de juego: un derribo cuenta lo que se tarda en encontrar y destruir a ese alienígena, y un tramo de vuelo lo que se tarda en volarlo. Para un clan Veterano un Seeker vale unas 12 unidades, un Phantasm 22, un Bulwark 123 y 1.000 unidades voladas unas 5; el mínimo es de 453 a 486 unidades, sea cual sea el día y la categoría.
- **Al menos tres miembros** deben haber alcanzado su mínimo para que un paso pueda terminar. Si un paso está lleno y han llegado menos, **espera** («El paso 3 está lleno, pero solo 2 miembros han alcanzado su mínimo»), y los derribos del alienígena de ese paso siguen sumando al trabajo de los miembros que los hicieron hasta que llegue el tercero. Un clan de menos de tres pilotos no puede terminar ningún paso.
- **Quién se lleva un derribo.** El piloto al que se le paga el derribo y sus compañeros de grupo a menos de 8.000 unidades que dispararon en los últimos 15 segundos ([Grupos](/wiki/03-Mechanics/Groups.md#sharing-kills)). Un clan cuenta un derribo **una sola vez**, por muchos pilotos suyos que hubiera en el grupo, y el trabajo del derribo se reparte a partes iguales entre ellos. Dos clanes en un grupo lo cuentan una vez cada uno.
- **Qué derribos.** Solo el alienígena del paso abierto: el Seeker, Phantasm, Bulwark o Goombah normales. Las naves de enjambre, otros pilotos y los ayudantes de un guardián no cuentan como esos alienígenas. Un derribo cuenta para el mundo en el que se hace, y más en un mundo más fuerte: **1 en Alpha, 1,5 en Beta, 2 en Gamma** ([Mundos](/wiki/03-Mechanics/Wipe-Timeline.md#worlds-alpha-beta-and-gamma)). Un paso de jefes cuenta los jefes de los [enjambres](/wiki/05-Swarms/Swarms.md), uno por cada clan que tenga un piloto que haya causado al menos el 5 % del daño.
- **Volar.** Un paso de patrulla cuenta la distancia que vuela cada piloto fuera de las zonas seguras; cinco pilotos que vuelan juntos suman cinco veces la distancia.
- **Entrar y salir.** Lo que hiciste sigue contando si te vas. Un piloto que entra cuenta desde ese momento.

### Las siete líneas {#the-seven-lines}

Las líneas van en un ciclo de siete: la línea del día *d* es la número 1 + ((*d* − 1) mod 7), así que cada una vuelve cada siete días. Las cifras son para un clan **Recluta / Veterano / Élite**. Las dos líneas **Swarm Break** piden jefes de enjambre y solo llegan desde el día 4, cuando aparecen los [enjambres](/wiki/05-Swarms/Swarms.md). Todas las cifras están hechas para unas **2,6 horas de juego en total**, media hora cada uno con cinco pilotos (una estimación, no una medición).

| Línea | Días | Paso 1 | Paso 2 | Paso 3 | Paso 4 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Seeker Sweep | 1, 8, 15, 22, 29 | 150 / 300 / 425 Seeker | 115.000 / 155.000 / 185.000 unidades | 21 / 70 / 130 Phantasm | 21 Phantasm / 12 Bulwark / 14 Goombah |
| Phantasm Purge | 2, 9, 16, 23 | 40 / 140 / 270 Phantasm | 60 / 120 / 170 Seeker | 175.000 / 230.000 / 275.000 unidades | 26 Phantasm / 15 Bulwark / 17 Goombah |
| Long Haul | 3, 10, 17, 24 | 290.000 / 385.000 / 460.000 unidades | 90 / 180 / 260 Seeker | 26 / 85 / 170 Phantasm | 21 Phantasm / 12 Bulwark / 14 Goombah |
| Swarm Break I | 4, 11, 18, 25 | 75 / 150 / 220 Seeker | 3 Boss Seeker / 3 Boss Seeker / 2 Pirate Boss | 26 / 85 / 170 Phantasm | 30 Phantasm / 18 Bulwark / 21 Goombah |
| Heavy Iron | 5, 12, 19, 26 | 40 Phantasm / 24 Bulwark / 28 Goombah | 21 / 70 / 130 Phantasm | 175.000 / 230.000 / 275.000 unidades | 75 / 150 / 220 Seeker |
| Swarm Break II | 6, 13, 20, 27 | 75 / 150 / 220 Seeker | 21 / 70 / 130 Phantasm | 4 Boss Seeker / 2 Pirate Boss / 3 Pirate Boss | 350.000 / 460.000 / 550.000 unidades |
| Grand Round | 7, 14, 21, 28 | 100 / 210 / 300 Seeker | 26 / 85 / 170 Phantasm | 21 Phantasm / 12 Bulwark / 14 Goombah | 230.000 / 305.000 / 365.000 unidades |

### Tu recompensa {#the-reward-for-you}

Cuando la línea está terminada, es decir, cuando el guardián está destruido, cada miembro que alcanzó el mínimo y sigue en el clan cobra, aunque esté desconectado. Una línea que acaba sin el guardián no paga recompensa, hagan lo que hagan las cuatro misiones. El pago es fijo: no lo cambian las mejoras, los potenciadores ni el mundo.

| Categoría | Créditos | Thulium |
| :--- | ---: | ---: |
| Recluta | 5.000 | 20 |
| Veterano | 15.000 | 60 |
| Élite | 22.000 | 90 |

---

## Guardianes del clan {#clan-wardens}

Un **guardián del clan** es el jefe del final de la línea diaria. No es uno de los [enjambres](/wiki/05-Swarms/Swarms.md) públicos que vagan por un sector: tu clan **lo invoca** y **solo tu clan puede dañarlo**. Tres guardianes se turnan, uno por día: el día 1 **Brood**, el día 2 **Siege**, el día 3 **Wrath**, el día 4 otra vez Brood, y así sucesivamente (el día 15 toca Wrath). Cada uno viene en tres fuerzas, **I, II y III**, que fija la categoría del clan. Un guardián es un alienígena de un tipo propio, como las naves de un enjambre: no cuenta como Seeker, Phantasm ni ningún otro alienígena. Un guardián es muy fuerte: tiene cinco veces el casco, el escudo y el daño láser que tenía antes de la 0.4.13, así que es un combate para la tripulación más grande que tu clan pueda reunir ([qué tripulación hace falta](#how-big-a-crew)). Desde la 0.4.16 el Brood Warden III tiene **la mitad** de casco y de escudo, sus drones curan la mitad y llegan la mitad de rápido, y todos los guardianes traen [oleadas de alienígenas](#waves-of-aliens) mientras están en pie. Desde la 0.5.7 un guardián se adapta a la tripulación que está presente cuando se activa: una tripulación más pequeña se enfrenta al mismo casco y al mismo escudo, pero a un guardián que hace menos daño, repara menos y llama a menos alienígenas ([cómo la tripulación cambia al guardián](#strength-by-the-crew)).
Con menos de la mitad del casco, las oleadas de un guardián traen además [un Crystalys](#crystalys-waves).
Desde la 0.4.20 un Wrath Warden **va a por el piloto que lo golpeó** en vez de quedarse donde lo invocaron, el Wrath Warden III trae más alienígenas y más a menudo, y un Crystalys cuando le queda menos de la mitad del casco, y todo lo que trae un guardián llega dirigido contra los pilotos que lo golpearon.
Desde la 0.4.22 **todos los guardianes van a por el piloto que los golpeó**, como el Wrath Warden desde la 0.4.20, en vez de quedarse donde los invocaron o de desplazarse.

| Guardián | Días | Papel | Cómo lucha |
| :--- | :--- | :--- | :--- |
| **Brood Warden** | 1, 4, 7, 10 … | Guardián de la colmena: reparte tu fuego | Vuela hacia el primer piloto que lo golpeó. Cuatro pequeños **Brood Drones** curan su casco y llega uno nuevo cada 8 segundos mientras haya menos de cuatro vivos (cada 16 segundos con el Brood Warden III). Destruye primero los drones y luego al guardián. |
| **Siege Warden** | 2, 5, 8, 11 … | Rompesitios: no dejes de moverte | Vuela hacia el primer piloto que lo golpeó, le dispara un [cohete Rivet](/wiki/06-Items/Rockets.md#the-twelve-rockets) recto y se repara solo. Dos **Siege Escorts** añaden fuego láser. No dejes de moverte y túrnense como objetivo. |
| **Wrath Warden** | 3, 6, 9, 12 … | Señor de la guerra: vence a la furia | Va hacia el primer piloto que lo golpeó, se detiene dentro del alcance de sus láseres y se repara solo. Por debajo de dos tercios del casco, sus láseres golpean **un cuarto más fuerte**, y por debajo de un tercio, **una vez y media más fuerte**. Dos **Wrath Guards** se quedan con él y añaden fuego láser. Derríbalo rápido y mantén los escudos arriba. |

### Invocar a un guardián {#calling-a-warden}

- **Cuándo.** Después de terminar el paso 4. Un clan tiene **dos invocaciones al día**, un solo guardián fuera a la vez, y al día le deben quedar **al menos 30 minutos**.
- **Quién.** El líder o un colíder.
- **Cómo.** En vuelo: el botón **Invocar aquí** aparece en la pantalla de vuelo en cuanto el paso 4 está terminado y te pide confirmar. Colócate fuera de las zonas seguras, en un sector de corporación **x-2, x-3 o x-4** (de cualquier corporación) de tu mundo. La pestaña Operaciones (en la página del clan de la estación o en la ventana del clan en vuelo) muestra el guardián del día, las invocaciones que quedan y por qué el botón está atenuado. En la estación siempre está atenuado, porque un guardián se invoca desde la nave; en la ventana del clan es el botón en sí, atenuado dentro de una zona segura y fuera de los sectores x-2 a x-4 de una corporación, con el motivo del servidor.
- **Tripulación.** Al menos **tres pilotos de tu clan** tienen que estar en vuelo fuera de las zonas seguras en el mapa del guardián, al invocarlo y otra vez cuando se activa: si entonces son menos, se retira y esa invocación se gasta.
- **Dónde aparece.** A entre 3.000 y 4.500 unidades de tu nave, en tu mundo: solo los pilotos de ese mundo pueden llegar a él. La pestaña recomienda **x-2 para un clan Recluta, x-3 para Veterano y x-4 para Élite**. Siguen valiendo las [reglas de PvP](/wiki/03-Mechanics/Wipe-Timeline.md#worlds-alpha-beta-and-gamma) habituales del sector que elijas.
- **Calentamiento.** Permanece **90 segundos** con escudo y pasivo («cargando») y cada piloto del clan que esté conectado sabe dónde. Vuela hacia él mientras se carga: pasados los 90 segundos está activo. Una cápsula bajo la insignia de zona segura de la pantalla de vuelo lo sigue: su nombre, «cargando» con el tiempo que falta, luego «activo» con su sector y el tiempo que falta para que se retire, y «furioso» cuando un Wrath Warden baja de un tercio del casco.
- **Solo tu clan.** Los disparos de pilotos de cualquier otro clan se ignoran y no hacen que responda.
- **Cómo termina.** Cuando lo destruyen. Se **retira** 40 minutos después de activarse, cuando acaba el día, cuando ningún piloto de tu clan lleva 2 minutos en vuelo en su mapa o cuando el servidor se reinicia (esa invocación se devuelve). Un guardián que se retira cuesta una invocación, y la siguiente lo trae de vuelta para la tripulación presente entonces ([cómo la tripulación cambia al guardián](#strength-by-the-crew)).

### Combatir a un guardián {#fighting-a-warden}

- **Un guardián lucha contra el primer piloto que lo golpeó**, como cualquier jefe: deja que empiece la nave más resistente de la tripulación y usa [Shield Surge y Emergency Repair](/wiki/03-Mechanics/Abilities.md).
- **Lleva la tripulación más grande que puedas, con munición x2** ([Láseres](/wiki/06-Items/Lasers.md#laser-ammunition)). Las tripulaciones que ganaban antes de la 0.4.13, de unos siete pilotos, ahora pierden. La tabla de abajo es un cálculo y el mejor caso: incluso en él diez pilotos pierden contra cualquier guardián, y la tripulación más pequeña que puede ganar tiene de 15 a 25 pilotos con munición x2 y de 24 a 37 con munición x1. Las oleadas de abajo no entran en ese cálculo. La tabla de abajo es para un guardián con toda su fuerza: una tripulación más pequeña se enfrenta al mismo casco y al mismo escudo, pero a un guardián que hace menos daño, repara menos y llama a menos alienígenas ([cómo la tripulación cambia al guardián](#strength-by-the-crew)).
- **Brood:** los drones curan su casco, y una tripulación que los ignora necesita cerca de un tercio más de pilotos. Destrúyelos primero y sigue destruyéndolos: llega uno nuevo a los 8 segundos (a los 16 con el Brood Warden III). Desde la 0.4.22 el Brood Warden vuela hacia el piloto que lo golpeó, y sus drones van con él y siguen curándolo.
- **Siege:** sus cohetes son rectos y sin guía, así que una nave que no deja de moverse esquiva la mayoría. No dejes de moverte y túrnense como objetivo. Desde la 0.4.22 ya no se desplaza por el mapa: vuela hacia el primer piloto que lo golpeó y le dispara su Rivet desde hasta 1.000 unidades.
- **Wrath:** cuando su casco baja de dos tercios, cada salva golpea un cuarto más fuerte, y por debajo de un tercio, una vez y media más fuerte, así que el último tercio del combate es el peligroso. Derriba los dos primeros tercios rápido, mantén los escudos arriba y guarda Emergency Repair para la furia. Desde la 0.4.20 ya no se queda quieto: vuela hacia el primer piloto que lo golpeó, a 90 unidades por segundo, hasta estar dentro del alcance de sus láseres (700, 800 o 900 unidades según la fuerza) y dispara desde ahí, así que un arma de más alcance ya no le dispara gratis.
- **Los nueve vuelan hacia el piloto que los golpeó (0.4.22).** El Brood Warden y el Siege Warden hacen lo que el Wrath Warden hace desde la 0.4.20, cada uno a su propia velocidad (90 unidades por segundo el Brood Warden y el Wrath Warden, 110 el Siege Warden), hasta estar dentro del alcance de sus láseres (600, 700 u 800 unidades el Brood Warden y el Siege Warden según la fuerza, 700, 800 o 900 el Wrath Warden), así que un arma de más alcance ya no les dispara gratis. Cuando nadie lo ha golpeado en 10 segundos, suelta al piloto y se queda donde está: no vuelve a donde lo invocaron. A un piloto protegido, en una zona segura o por la protección de una reaparición, lo suelta al instante.
- **Lo que trae un guardián va a por el piloto que lo golpeó.** Desde la 0.4.20 cada alienígena de una oleada, y cada drone, escolta o guardia que llega mientras se combate al guardián, va a por los pilotos que golpearon al guardián, el primero de ellos antes, en el momento en que llega, sin que nadie lo haya golpeado a él.

### Los tres pasos {#the-three-steps}

<!-- mob-ladder:begin -->
<!-- Generated from server/Resources/MobAbilities.json (and the client's locales/<language>/mobs.toml) by scripts/mob-abilities-wiki.sh: don't edit by hand. -->

Un Guardián también tiene tres pasos ([cómo funcionan](/wiki/03-Mechanics/Special-Abilities.md#the-bosses-three-steps)), los mismos con cualquier fuerza.

| Guardián | Al empezar | Por debajo de dos tercios | Por debajo de un tercio |
| :--- | :--- | :--- | :--- |
| **Brood Warden** (I, II, III) | Los 4 drones vienen a su lado de golpe. | Sus drones lo reparan ×1,5 más rápido durante 15 s. | Llegan 2 drones más, por encima de su número habitual, durante 30 s. No pagan nada. |
| **Siege Warden** (I, II, III) | – | Dispara su cohete ×2 más a menudo durante 20 s. | Repara 15 % de su casco y su escudo (una ráfaga de daño la interrumpe). |
| **Wrath Warden** (I, II, III) | – | Sus láseres golpean ×1,25 más fuerte. | Sus láseres golpean ×1,5 más fuerte en total, no sumado al paso anterior. |

<!-- mob-ladder:end -->

### Oleadas de alienígenas {#waves-of-aliens}

Desde la 0.4.16 un guardián no está solo. Desde el momento en que está **armado** (los 90 segundos de calentamiento no tienen oleadas, para que la tripulación pueda reunirse), llega **cada 60 segundos** una **oleada** de alienígenas normales, mientras el guardián siga en pie. Desde la 0.5.0 una oleada es una **mezcla**: más o menos la mitad [Phantasm](/wiki/04-Aliens/Phantasm.md), un cuarto [Bulwark](/wiki/04-Aliens/Bulwark.md) y un cuarto [Goombah](/wiki/04-Aliens/Goombah.md), en todos los mapas, salvo que un Warden I no pide ningún Goombah (la primera viñeta de abajo); antes una oleada era de un solo tipo de alienígena: Phantasm en x-2 y x-3 y Bulwark en x-4. Una oleada tiene tantos alienígenas como antes. La tabla son las oleadas de los guardianes II y III salvo el Wrath Warden III, cuyas [oleadas](#wrath-iii-waves) son más pesadas. Con menos de la mitad del casco, las oleadas de un guardián traen además [un Crystalys](#crystalys-waves).

| Mapa | Una oleada | Máximo vivo a la vez |
| :--- | :--- | ---: |
| x-2 | 3 Phantasm, 1 Bulwark y 1 Goombah | 15, y hasta 3 Crystalys |
| x-3 | 5 Phantasm, 3 Bulwark y 2 Goombah | 30, y hasta 3 Crystalys |
| x-4 | 5 Phantasm, 3 Bulwark y 2 Goombah | 30, y hasta 3 Crystalys |

- **Un Warden I no pide ningún Goombah.** El guardián de un clan de categoría Recluta (nivel medio menor que 4) envía solo Phantasm y Bulwark, tres Phantasm por cada Bulwark, en oleadas del mismo tamaño: **4 Phantasm y 1 Bulwark en x-2, 8 Phantasm y 2 Bulwark en x-3 y x-4**. El máximo vivo a la vez es el de la tabla.
- **Como mucho hay tres oleadas vivas.** Una oleada está viva mientras lo esté uno de sus alienígenas. Una oleada que toca cuando hay tres vivas se salta, no se guarda para más tarde; la siguiente toca un minuto después.
- **Son alienígenas normales**, creados como los crea el mapa: un mundo más fuerte les da más casco, escudo y daño ([Mundos](/wiki/03-Mechanics/Wipe-Timeline.md#worlds-alpha-beta-and-gamma)), sea cual sea la fuerza propia del guardián. Los Bulwark y los Goombah llegan a todos los mapas, también a un sector x-2, donde de otro modo no vive ninguno. Llegan a entre 500 y 1.200 unidades del guardián, repartidos a su alrededor.
- **No forman parte de la lucha por el guardián.** No curan nada, y dispararles no suma nada a tu parte del daño al guardián. Cualquier piloto del mapa puede abatirlos. Cada uno paga la paga normal de su alienígena en tu mundo y suma puntos PvE: una oleada entera paga menos del 2 % de lo que paga su propio guardián.
- **Se acaban con el guardián.** Cuando es destruido o se retira, no llegan más, y los alienígenas que ya están fuera **abandonan el mapa 20 segundos después**, sea cual sea su tipo y estén luchando o no: acaba con ellos en ese tiempo o aléjalos. (Hasta la 0.5.6 se quedaban cinco minutos o más, y un piloto que llegaba después se topaba con ellos.) Se van en silencio, sin derribo y sin pago. Un reinicio del servidor los acaba junto con el guardián.
- **Se avisa al clan.** Cada oleada se anuncia en la pestaña Sistema del chat y en el Registro del juego, con una línea por cada tipo de alienígena que lleva: «Brood Warden II pide refuerzos en M-3: 5 Phantasm.», «Brood Warden II pide refuerzos en M-3: 3 Bulwark.» y «Brood Warden II pide refuerzos en M-3: 2 Goombah.» (un Warden I avisa con dos líneas, porque no tiene Goombah)
- **Llegan dirigidas (0.4.20).** Los alienígenas de una oleada llegan sabiendo a quién combate el guardián: van a por los pilotos que lo golpearon, el primero de ellos antes, desde el momento en que aparecen, y siguen tras ellos mientras se golpea al guardián. Un guardián al que nadie combate envía alienígenas que vagan: los Phantasm y los Bulwark atraen a quien se acerque, como antes, y un Goombah, que nunca empieza una pelea, vaga hasta que alguien le dispara.

#### El Crystalys de cada guardián {#crystalys-waves}

Desde la 0.4.22 **cada guardián** hace lo que hacía el Wrath Warden III desde la 0.4.20: con menos de la mitad del casco **cada oleada que envía trae además un Crystalys**, aparte del tamaño de la oleada. Vale para el Brood, el Siege y el Wrath Warden, en las tres fuerzas. Con más de la mitad del casco la oleada llega sin él, y un guardián que se repara por encima de la mitad envía la oleada siguiente sin él otra vez.

- **El Crystalys** es el alienígena normal más pesado del juego: {{guide:vitals.hull@Crystalys#1}} de casco, {{guide:vitals.shield@Crystalys#1}} de escudo, {{guide:vitals.dps@Crystalys#1}} de daño por salva desde 900 unidades, velocidad {{guide:vitals.speed@Crystalys#1;Crystalys#2;Crystalys#3;Crystalys#4}} (en un mundo más fuerte, más casco, escudo y daño). Paga lo que paga cualquier Crystalys: **{{guide:spoils.pay.credits@Crystalys#1}} créditos, {{guide:spoils.pay.thulium@Crystalys#1}} Thulium, {{guide:spoils.pay.experience@Crystalys#1}} XP y {{guide:spoils.pay.honor@Crystalys#1}} de honor en Alpha** (el doble en Beta, el triple en Gamma), y suelta su botín normal. Forma parte de su oleada: una oleada está viva mientras lo esté su Crystalys, así que un Crystalys que sigue en pie mantiene viva una de las oleadas (tres como mucho, cuatro con el Wrath Warden III), y una oleada que toca cuando hay el máximo vivas se salta.
- **Se anuncia en una línea propia**, después de las líneas de la mezcla: «Wrath Warden III pide refuerzos en M-3: 7 Phantasm.», «…: 4 Bulwark.», «…: 4 Goombah.» y «Wrath Warden III pide refuerzos en M-3: 1 Crystalys.»
- **Lo que pagan.** Una oleada entera de 10 alienígenas con su Crystalys paga cerca del 4 % de lo que paga un Warden I y menos del 4 % de lo que paga un Warden II, y menos con un Warden III.
- **Lo que piden a la tripulación.** El cálculo de [qué tripulación hace falta](#how-big-a-crew), con las oleadas y su Crystalys, da estas tripulaciones más pequeñas con munición x2, con el equipo del nivel propio del guardián, en Alpha. Un clan de nivel 3 tiene 50 miembros, uno de nivel 4 tiene 75 y uno de nivel 5 tiene 100. Desde la 0.5.0 los Bulwark y los Goombah de la mezcla hacen las oleadas más duras, y aunque un Warden I no pide ningún Goombah, el Brood Warden I (57 pilotos) y el Siege Warden I (52) piden más de lo que tiene un clan de nivel 3 en x-3 y x-4: cualquier otro guardián cabe en un clan de nivel 3 en todos los mapas, y un clan de nivel 4 tiene pilotos suficientes para todos ellos. Como la tabla de allí, están calculadas y no medidas, y son el mejor caso; en Gamma, donde los alienígenas de las oleadas son el doble de fuertes, son aún mayores, y en todos los mapas a un clan de nivel 3 le faltan pilotos para algunos guardianes.

| Guardián | x-2 | x-3 | x-4 |
| :--- | ---: | ---: | ---: |
| Brood Warden I | 41 | 57 | 57 |
| Siege Warden I | 46 | 52 | 52 |
| Wrath Warden I | 42 | 44 | 44 |
| Brood Warden II | 38 | 43 | 43 |
| Siege Warden II | 33 | 40 | 40 |
| Wrath Warden II | 35 | 39 | 39 |
| Brood Warden III | 21 | 23 | 23 |
| Siege Warden III | 26 | 28 | 28 |
| Wrath Warden III | 34 | 38 | 38 |

#### Las oleadas del Wrath Warden III {#wrath-iii-waves}

Desde la 0.4.20 el **Wrath Warden III** trae más y más a menudo: una oleada cada **40 segundos**, de 8 a 15 alienígenas en la misma mezcla de Phantasm, Bulwark y Goombah, y hasta **cuatro oleadas** vivas. Como todos los guardianes, añade [un Crystalys](#crystalys-waves) a una oleada cuando le queda menos de la mitad del casco.

| Mapa | Una oleada | Máximo vivo a la vez |
| :--- | :--- | ---: |
| x-2 | 4 Phantasm, 2 Bulwark y 2 Goombah | 32, y hasta 4 Crystalys |
| x-3 | 7 Phantasm, 4 Bulwark y 4 Goombah | 60, y hasta 4 Crystalys |
| x-4 | 7 Phantasm, 4 Bulwark y 4 Goombah | 60, y hasta 4 Crystalys |

- **Como mucho hay cuatro oleadas vivas.** Una oleada que toca cuando hay cuatro vivas se salta, como con los demás guardianes.
- **Lo que pagan.** Una oleada entera de 15 alienígenas con su Crystalys paga alrededor del 2 % de lo que paga el propio guardián.
- **Lo que piden a la tripulación.** El cálculo de [qué tripulación hace falta](#how-big-a-crew), con estas oleadas y el Crystalys, da **34 pilotos en x-2, 38 en x-3 y 38 en x-4** con munición x2 (25 sin oleadas), y 44, 50 y 50 en Gamma, donde los alienígenas de las oleadas son el doble de fuertes. Un clan de nivel 3 tiene 50 miembros, lo que basta en todos los mapas, también en Gamma, pero solo por poco en x-3 y x-4; uno de nivel 5 tiene 100. Como la tabla de allí, está calculado y no medido, y es el mejor caso.

### Cómo la tripulación cambia al guardián {#strength-by-the-crew}

Desde la 0.5.7 un guardián **se adapta a la tripulación que está presente cuando se activa**. Al acabar sus 90 segundos de calentamiento, el juego cuenta los pilotos de tu clan que **vuelan fuera de las zonas seguras en el mapa del guardián**: los pilotos de otros clanes, los que están en una zona segura y los de otros mapas no cuentan. El guardián combate entonces **durante todo el combate** con la parte de su fuerza que su tabla da para ese número: quien llega después no cambia nada, así que reuníos durante el calentamiento. **Su casco y su escudo no se escalan nunca** (desde la 0.5.10): sea cual sea la tripulación, el guardián y sus ayudantes tienen el casco y el escudo completos que dan las tablas de abajo, y tres pilotos se enfrentan a los mismos que un clan completo. Lo demás se escala a la vez: el daño láser del guardián y de sus ayudantes, la recarga de su escudo, lo que reparan, el cohete del Siege Warden y cuántos alienígenas llegan en cada [oleada](#waves-of-aliens), el Crystalys incluido, que solo aparece a partir de la mitad de la fuerza. El pago, el botín y todos los tiempos siguen como estaban.

Los factores de las tablas se calcularon en la 0.5.7 con los mismos combates que [qué tripulación hace falta](#how-big-a-crew), para una tripulación de la categoría del guardián y para un casco y un escudo que también se escalaban: un clan con 5 pilotos presentes se enfrentaba al guardián que, en el cálculo, vence una tripulación un quinto más pequeña, porque el cálculo es el mejor caso y un combate real es más duro. Con el casco y el escudo completos, una tripulación pequeña tiene más que derribar de lo que ese cálculo contaba, así que lleva tantos pilotos como puedas. Un clan con **5 pilotos** se enfrenta a un guardián cuyo daño, reparación y oleadas están **entre el 12 y el 23 %** de los completos, un clan con **8 pilotos** a uno **entre el 17 y el 29 %**, y los valores completos llegan con **29 a 72 pilotos**, según el guardián; entre medias suben en línea recta de un escalón de su tabla al siguiente, y con menos de 3 pilotos se enfrenta a lo que enfrentan 3. Cuando el guardián se activa, tu clan lee una línea en el chat: «Tripulación presente: 5. Brood Warden II tiene todo su casco y su escudo. Su daño, su reparación y sus refuerzos están al 16 %.» Desde la 0.5.12 los factores se calculan de nuevo, con los nuevos movimientos de los guardianes a dos tercios y a un tercio de su casco en los combates, así que cambiaron un poco, sobre todo para el Siege Warden.

### Qué tripulación hace falta {#how-big-a-crew}

> [!NOTE]
> Desde la 0.4.13 cada guardián y cada ayudante tiene **cinco veces** el casco, el escudo, el daño láser, la autorreparación y la curación que tenían en la 0.4.12 (la velocidad, el alcance y el número de ayudantes son los mismos); desde la 0.4.16 el Brood Warden III tiene la mitad de ese casco y de ese escudo, y sus drones la mitad de esa curación. Tarda cinco veces más en caer y pega cinco veces más fuerte todo ese tiempo, así que las tripulaciones que antes ganaban ahora pierden. **Todavía no hemos combatido contra los nuevos guardianes en el juego: los tiempos de abajo están calculados, no medidos.** Son el **mejor caso** de la tripulación: la tripulación va en las naves y el equipo para los que está hecha la categoría, cada piloto usa Shield Surge y Emergency Repair en cuanto están listos, la tripulación dispara primero a los ayudantes del guardián cuando eso es mejor, el guardián y sus ayudantes disparan todos al piloto que golpeó primero y nadie esquiva. En la 0.4.12 el mismo cálculo era más optimista que los combates que hicimos en el propio juego con pilotos automáticos, así que un combate real puede ser más duro que la tabla, y una buena tripulación puede hacerlo mejor: tómala como una guía, no como una promesa. **Las oleadas de alienígenas no entran en el cálculo**, así que un combate real es más duro que la tabla.

La tabla es el mejor caso; en la práctica, lleva a todos los que puedas. Desde la 0.5.12 el cálculo cuenta los nuevos movimientos de los guardianes a dos tercios y a un tercio de su casco.

| Tripulación | Con munición x2 | Con munición x1 |
| :--- | :--- | :--- |
| 5 pilotos | pierden contra todos los guardianes | pierden |
| 10 pilotos | pierden contra todos los guardianes | pierden |
| 20 pilotos | solo ganan a los Siege Warden I y II, en 6,9 a 7,2 minutos y perdiendo 4 a 6 naves, al Brood Warden III, en 3,5 minutos y perdiendo 8 naves, y al Wrath Warden II, en 9,3 minutos y perdiendo 13 naves | pierden |
| 30 pilotos | ganan a todos los guardianes en 2,0 a 4,7 minutos y pierden de 2 a 10 naves | solo ganan a los Siege Warden I y II, en 9,8 a 10,3 minutos y perdiendo 6 a 9 naves, y al Brood Warden III, en 4,8 minutos y perdiendo 11 naves |

En el cálculo, la tripulación más pequeña que gana con munición x2 tiene **de 15 a 25 pilotos** (los menos, contra el Siege Warden II) y pierde **de 9 a 17** naves al hacerlo; con munición x1 tiene **de 24 a 37** pilotos y pierde de 11 a 23. Los láseres de un guardián pegan con cientos por descarga en la fuerza I y con miles en la fuerza III, y sus ayudantes se suman: la nave contra la que combate cae en 18 a 70 segundos, y entonces se vuelve contra la siguiente, así que incluso una tripulación que gana pierde muchas naves.

La tabla es para una tripulación con el equipo de la categoría propia del guardián. Las naves más débiles lo hacen peor. El guardián de **tu** clan siempre corresponde a **tu** categoría, que fijan los cinco mejores pilotos del clan, así que llévalos.

**Un clan demasiado pequeño para su guardián** no queda fuera. Las cuatro misiones pagan sus **70 puntos** pase lo que pase con el guardián, los puntos compran mejoras y el clan puede volver a invocarlo si le queda una invocación (son dos al día): si la tripulación cae y no vuelve, el guardián se retira, lo que cuesta una invocación, y la siguiente lo trae de vuelta para la tripulación presente entonces. Pero la línea no se termina, así que nadie cobra [tu recompensa](#the-reward-for-you), y un clan que nunca mata a su guardián tiene los 30 niveles de mejora como pronto el día 18, no el día 12 ([cuánto se tarda](#how-long-it-takes)).

### Cifras de los guardianes {#warden-numbers}

Los guardianes tienen las mismas cifras en todos los mundos (las de Alpha), y también su paga. Cada dron, escolta o guardia tiene las cifras de la segunda tabla, y se quedan junto al guardián: un Brood Drone cura el casco del guardián, un Siege Escort o un Wrath Guard dispara láseres. Una descarga son los disparos de todos los láseres de una nave en un segundo, sorteados entre el 80 y el 100 % de la cifra mostrada; un Wrath Warden pega un cuarto más fuerte con menos de dos tercios del casco y una vez y media más fuerte con menos de un tercio. El guardián y sus ayudantes disparan todos al piloto contra el que lucha el guardián, así que sus descargas se suman. El [cohete Rivet](/wiki/06-Items/Rockets.md#the-twelve-rockets) del Siege Warden no se sortea: pega con **{{guide:behaviour.ability:rocket.damage@Siege Warden I}}** como máximo en la fuerza I, **{{guide:behaviour.ability:rocket.damage@Siege Warden II}}** en la II y **{{guide:behaviour.ability:rocket.damage@Siege Warden III}}** en la III, mientras que el Rivet de un piloto se sortea entre una cifra mínima y una máxima. Va en línea recta, así que una nave que sigue moviéndose no es alcanzada.

| Guardián | Casco | Escudo | Daño de los láseres (una salva por segundo) | Velocidad | Alcance de los láseres | Se repara solo (casco por segundo) | Cohete y segundos entre disparos |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| Brood Warden I | {{guide:vitals.hull@Brood Warden I}} | {{guide:vitals.shield@Brood Warden I}} | {{guide:vitals.dps@Brood Warden I}} | {{guide:vitals.speed@Brood Warden I}} | 600 | – | – |
| Brood Warden II | {{guide:vitals.hull@Brood Warden II}} | {{guide:vitals.shield@Brood Warden II}} | {{guide:vitals.dps@Brood Warden II}} | {{guide:vitals.speed@Brood Warden II}} | 700 | – | – |
| Brood Warden III | {{guide:vitals.hull@Brood Warden III}} | {{guide:vitals.shield@Brood Warden III}} | {{guide:vitals.dps@Brood Warden III}} | {{guide:vitals.speed@Brood Warden III}} | 800 | – | – |
| Siege Warden I | {{guide:vitals.hull@Siege Warden I}} | {{guide:vitals.shield@Siege Warden I}} | {{guide:vitals.dps@Siege Warden I}} | {{guide:vitals.speed@Siege Warden I}} | 600 | 1.075 | Warden Rivet I: 24 |
| Siege Warden II | {{guide:vitals.hull@Siege Warden II}} | {{guide:vitals.shield@Siege Warden II}} | {{guide:vitals.dps@Siege Warden II}} | {{guide:vitals.speed@Siege Warden II}} | 700 | 1.875 | Warden Rivet II: 12 |
| Siege Warden III | {{guide:vitals.hull@Siege Warden III}} | {{guide:vitals.shield@Siege Warden III}} | {{guide:vitals.dps@Siege Warden III}} | {{guide:vitals.speed@Siege Warden III}} | 800 | 6.925 | Warden Rivet III: 8 |
| Wrath Warden I | {{guide:vitals.hull@Wrath Warden I}} | {{guide:vitals.shield@Wrath Warden I}} | {{guide:vitals.dps@Wrath Warden I}} | {{guide:vitals.speed@Wrath Warden I}} | 700 | 1.075 | – |
| Wrath Warden II | {{guide:vitals.hull@Wrath Warden II}} | {{guide:vitals.shield@Wrath Warden II}} | {{guide:vitals.dps@Wrath Warden II}} | {{guide:vitals.speed@Wrath Warden II}} | 800 | 1.875 | – |
| Wrath Warden III | {{guide:vitals.hull@Wrath Warden III}} | {{guide:vitals.shield@Wrath Warden III}} | {{guide:vitals.dps@Wrath Warden III}} | {{guide:vitals.speed@Wrath Warden III}} | 900 | 6.925 | – |

| Ayudante | Cuántos | Casco | Escudo | Daño de los láseres (una salva por segundo) | Velocidad | Cura al guardián (casco por segundo) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Brood Drone I | 4 | {{guide:vitals.hull@Brood Drone I}} | {{guide:vitals.shield@Brood Drone I}} | {{guide:vitals.dps@Brood Drone I}} | {{guide:vitals.speed@Brood Drone I}} | 600 |
| Brood Drone II | 4 | {{guide:vitals.hull@Brood Drone II}} | {{guide:vitals.shield@Brood Drone II}} | {{guide:vitals.dps@Brood Drone II}} | {{guide:vitals.speed@Brood Drone II}} | 1.050 |
| Brood Drone III | 4 | {{guide:vitals.hull@Brood Drone III}} | {{guide:vitals.shield@Brood Drone III}} | {{guide:vitals.dps@Brood Drone III}} | {{guide:vitals.speed@Brood Drone III}} | 1.925 |
| Siege Escort I | 2 | {{guide:vitals.hull@Siege Escort I}} | {{guide:vitals.shield@Siege Escort I}} | {{guide:vitals.dps@Siege Escort I}} | {{guide:vitals.speed@Siege Escort I}} | – |
| Siege Escort II | 2 | {{guide:vitals.hull@Siege Escort II}} | {{guide:vitals.shield@Siege Escort II}} | {{guide:vitals.dps@Siege Escort II}} | {{guide:vitals.speed@Siege Escort II}} | – |
| Siege Escort III | 2 | {{guide:vitals.hull@Siege Escort III}} | {{guide:vitals.shield@Siege Escort III}} | {{guide:vitals.dps@Siege Escort III}} | {{guide:vitals.speed@Siege Escort III}} | – |
| Wrath Guard I | 2 | {{guide:vitals.hull@Wrath Guard I}} | {{guide:vitals.shield@Wrath Guard I}} | {{guide:vitals.dps@Wrath Guard I}} | {{guide:vitals.speed@Wrath Guard I}} | – |
| Wrath Guard II | 2 | {{guide:vitals.hull@Wrath Guard II}} | {{guide:vitals.shield@Wrath Guard II}} | {{guide:vitals.dps@Wrath Guard II}} | {{guide:vitals.speed@Wrath Guard II}} | – |
| Wrath Guard III | 2 | {{guide:vitals.hull@Wrath Guard III}} | {{guide:vitals.shield@Wrath Guard III}} | {{guide:vitals.dps@Wrath Guard III}} | {{guide:vitals.speed@Wrath Guard III}} | – |

### Paga y botín {#warden-pay-and-loot}

Un guardián paga lo que pagaría un montón del alienígena pesado de la categoría: **900 Phantasm** para un guardián I, **720 Bulwark** para un II y **480 Goombah** para un III, el triple que antes de la 0.4.16. Es un solo bote, repartido según el daño entre los pilotos que causaron al menos el 5 % del daño, igual que con el líder de un [enjambre](/wiki/05-Swarms/Swarms.md#how-a-boss-kill-pays). Tus [mejoras del clan](#what-the-boosts-apply-to) se aplican a tu parte. El bote no crece con el daño que recibes, con la munición que quemas ni con las naves que pierdes.

| Fuerza del guardián | Créditos | Thulium | Experiencia (XP) | Honor |
| :--- | ---: | ---: | ---: | ---: |
| I | {{guide:spoils.pay.credits@Brood Warden I;Siege Warden I;Wrath Warden I}} | {{guide:spoils.pay.thulium@Brood Warden I;Siege Warden I;Wrath Warden I}} | {{guide:spoils.pay.experience@Brood Warden I;Siege Warden I;Wrath Warden I}} | {{guide:spoils.pay.honor@Brood Warden I;Siege Warden I;Wrath Warden I}} |
| II | {{guide:spoils.pay.credits@Brood Warden II;Siege Warden II;Wrath Warden II}} | {{guide:spoils.pay.thulium@Brood Warden II;Siege Warden II;Wrath Warden II}} | {{guide:spoils.pay.experience@Brood Warden II;Siege Warden II;Wrath Warden II}} | {{guide:spoils.pay.honor@Brood Warden II;Siege Warden II;Wrath Warden II}} |
| III | {{guide:spoils.pay.credits@Brood Warden III;Siege Warden III;Wrath Warden III}} | {{guide:spoils.pay.thulium@Brood Warden III;Siege Warden III;Wrath Warden III}} | {{guide:spoils.pay.experience@Brood Warden III;Siege Warden III;Wrath Warden III}} | {{guide:spoils.pay.honor@Brood Warden III;Siege Warden III;Wrath Warden III}} |

**Cada piloto que se haya ganado una parte en un bando que cobra recibe un cofre propio**, en los restos, con su parte del botín (un bando es un grupo o un piloto solo; si en un bando nadie se ha ganado una parte, su piloto que cobra se lleva la del bando). La tabla muestra lo que sortea el derribo entero, y un piloto que causó el 20 % del daño sortea más o menos una quinta parte de cada cantidad: la parte se redondea al azar, así que la media es exacta y una parte pequeña todavía consigue a veces una línea rara. **Solo tú ves tu cofre y solo tú puedes cogerlo**, ni tu clan ni tu grupo, y dura **10 minutos**, sin la espera de 30 segundos ([cajas privadas](/wiki/03-Mechanics/Cargo.md#private-boxes)). En un [grupo](/wiki/03-Mechanics/Groups.md#sharing-kills) los miembros cuentan como un solo piloto para el 5 %. Sus créditos, Thulium, XP y Honor se reparten como cualquier baja en grupo (los compañeros que están cerca y disparando, según el nivel); su parte del botín se reparte **a partes iguales** entre los compañeros que [se han ganado una parte](/wiki/03-Mechanics/Cargo.md#personal-crates) causando daño, absorbiéndolo o curando (absorber y curar solo cuentan con al menos el 0,5 % del daño), con una caja privada para cada uno. El Registro de juego te dice tu parte. Un piloto que causó menos del 5 % no cobra y no se le deja ningún cofre; el Registro de juego se lo dice. Una probabilidad entre paréntesis vale para cada una de esas tiradas: (5 × 50 %) son cinco tiradas con un 50 % de probabilidad cada una. El botín del derribo se sortea una sola vez y se reparte entre los pilotos que cobran, así que ningún objeto está nunca en dos cajas: un objeto que no se puede repartir por igual (una pieza rara) va a un solo piloto, sorteado al azar en proporción a las partes.

| Guardián | Objeto | I | II | III |
| :--- | :--- | :---: | :---: | :---: |
| Brood Warden | – | {{guide:spoils.box@Brood Warden I}} | {{guide:spoils.box@Brood Warden II}} | {{guide:spoils.box@Brood Warden III}} |
| Siege Warden | – | {{guide:spoils.box@Siege Warden I}} | {{guide:spoils.box@Siege Warden II}} | {{guide:spoils.box@Siege Warden III}} |
| Wrath Warden | – | {{guide:spoils.box@Wrath Warden I}} | {{guide:spoils.box@Wrath Warden II}} | {{guide:spoils.box@Wrath Warden III}} |

Desde la 0.4.16 las líneas de munición láser (Advanced Plasma, Ultra Core y Siphon Battery) valen el triple que antes; las demás líneas siguen como estaban.

Un guardián cuenta con su propio nombre en tus estadísticas de derribos y suma puntos PvE a tu [rango](/wiki/03-Mechanics/Ranks.md#how-you-earn-pve-points): **13 a 35** por el líder, según el guardián y su fuerza (un guardián III es el que más vale), y **1 a 6** por cada ayudante, más cuanto más fuerte es la tripulación.

---

## Puntos y mejoras del clan {#clan-points-and-boosts}

Los puntos de clan pertenecen al clan. Cada paso que el clan termina suma a su saldo. El **líder y los colíderes** lo gastan en la tarjeta **Mejoras de la flota** de la pestaña Operaciones: tres mejoras de diez niveles cada una, y todos los miembros las tienen al instante. Una compra es definitiva: no hay reembolso ni reasignación.

### Las tres mejoras {#the-three-boosts}

| Mejora | Niveles | Por nivel | Nivel máximo | Actúa sobre |
| :--- | :---: | :---: | :---: | :--- |
| **Daño de flota** | 10 | +0,5 % | +5 % | Daño láser a alienígenas y pilotos |
| **Thulium de flota** | 10 | +1 % | +10 % | Thulium de derribos y recompensas de misiones |
| **Créditos de flota** | 10 | +1 % | +10 % | Créditos de derribos y recompensas de misiones |

**Dónde verlas.** En vuelo, la ventana **Potenciadores** cuenta las mejoras que tiene tu nave junto con los potenciadores: **Daño de flota** es una línea de la categoría **Daño**, **Thulium de flota** una de **Thulium**, **Créditos de flota** una de **Créditos**, y cada una entra en el total de la categoría, así que el total es lo que recibe tu nave. Abre una categoría para ver la línea: su bonificación y, donde un potenciador muestra su temporizador, su nivel (Nv. 3/10), porque una mejora de clan no tiene temporizador y dura mientras estés en el clan. Pasa el cursor por la línea para ver sobre qué actúa. Un clan que aún no ha comprado nada muestra una tarjeta **Mejoras de la flota** con «Tu flota aún no tiene mejoras», y un piloto sin clan no ve la tarjeta. El perfil de un piloto también los lista. Los números son lo que aplica tu nave, tal como el servidor se lo dice al juego, así que un nivel que los oficiales acaban de comprar aparece al instante. Un juego anterior a la 0.4.12 aplica las mejoras y no muestra nada de esto; antes de la 0.4.27 las mejoras estaban en una tarjeta propia y no entraban en los totales.

### Precios {#boost-prices}

El precio de un nivel es **22 puntos de clan más 4 por cada nivel anterior**, y es el mismo para las tres mejoras: 400 puntos por una mejora, **1.200 por las tres**, que son doce líneas terminadas.

| Nivel | Precio | Total de esta mejora | Daño de flota | Thulium de flota | Créditos de flota |
| :---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 22 | 22 | +0,5 % | +1 % | +1 % |
| 2 | 26 | 48 | +1 % | +2 % | +2 % |
| 3 | 30 | 78 | +1,5 % | +3 % | +3 % |
| 4 | 34 | 112 | +2 % | +4 % | +4 % |
| 5 | 38 | 150 | +2,5 % | +5 % | +5 % |
| 6 | 42 | 192 | +3 % | +6 % | +6 % |
| 7 | 46 | 238 | +3,5 % | +7 % | +7 % |
| 8 | 50 | 288 | +4 % | +8 % | +8 % |
| 9 | 54 | 342 | +4,5 % | +9 % | +9 % |
| 10 | 58 | 400 | +5 % | +10 % | +10 % |

### Sobre qué actúan las mejoras {#what-the-boosts-apply-to}

- **Daño de flota** suma a todo el daño láser que causa tu nave: a alienígenas, naves de enjambre, guardianes y otros pilotos. **No afecta a los cohetes**, de ningún tipo.
- **Thulium de flota y Créditos de flota** suman a la paga de los derribos de alienígenas (los tuyos, tu parte de un jefe y tu parte de un derribo en grupo) y a la recompensa de cada misión que cobras, de nivel, de la estación o Desafío ([Misiones](/wiki/03-Mechanics/Quests.md#rewards)). **No afectan** a las granjas del [Skylab](/wiki/03-Mechanics/Skylab.md#credit-farm-and-thulium-farm), a los pagos del banco, a los códigos de bonificación ni a la recompensa de la línea diaria.
- **Se suman a tus otras bonificaciones** (potenciadores como el Laser Damage Booster, las mejoras de la [tienda de mejoras permanentes](/wiki/03-Mechanics/Wipe-Timeline.md#the-permanent-buff-store)): los porcentajes se suman. Los amplificadores láser (Amps) no cuentan entre ellos: suman daño fijo, y los porcentajes se aplican al total. Cinco puntos de Daño de flota junto a 50 de otras fuentes dan 55, que es un 3,3 % más de daño que antes.
- **Una fracción no se pierde.** Una mejora suele añadir menos de una unidad a un derribo: el 10 % de los 4 Thulium de un Seeker es 0,4. El juego guarda la fracción y la paga con las unidades de tus siguientes derribos, de modo que diez Seekers pagan los 4 que te corresponden. La fracción que guardas se pierde al cerrar sesión.
- **Entrar y salir.** Un piloto tiene las mejoras desde el momento en que entra en el clan y las pierde en el momento en que se va, lo expulsan o el clan se disuelve. El clan conserva sus niveles.

### Cuánto se tarda {#how-long-it-takes}

Un clan que termina todas las líneas gana 100 puntos al día. Si los oficiales compran por igual en las tres mejoras, tiene **4 niveles tras la primera línea, 10 tras la tercera, 16 tras la quinta y los 30 el día 12**. Catorce líneas han pasado cuando empieza el día 15, así que un clan así tiene dos líneas de margen. Un día que no se termina paga igualmente los pasos hechos: un clan que supera las cuatro misiones pero nunca mata a su guardián gana 70 puntos al día y tiene los 30 niveles como pronto el día 18. Tras el último nivel la línea sigue corriendo y sigue pagando tu recompensa; los puntos siguen sumando a lo que el clan ganó esta temporada, que muestra el texto emergente de los puntos de clan en la tarjeta Mejoras de la flota.

### Puntos y reinicio {#clan-points-and-the-wipe}

El reinicio disuelve todos los clanes ([El reinicio disuelve todos los clanes](#the-wipe-disbands-every-clan)), así que los **puntos, los niveles de mejora y las líneas de un clan terminan con él**, y un clan fundado después del reinicio parte de cero: cada temporada es una nueva carrera hacia las mejoras al máximo.

---

## Diplomacia {#diplomacy}

El líder y los colíderes pueden establecer relaciones diplomáticas formales con otro clan de su **mundo** introduciendo su etiqueta ([Clanes y mundos](#clans-and-worlds)):

- **Alianza**: clanes aliados formalmente. El estado amistoso se muestra en el mapa.
- **Pacto de no agresión (NAP)**: acuerdo de no iniciar hostilidades.
- **Guerra**: declaración formal de guerra. Los objetivos de guerra se pueden atacar en cualquier lugar sin penalización.

### Cambiar y terminar un tratado {#changing-and-ending-a-treaty}

Una alianza, un pacto y una guerra empiezan al instante, sin el consentimiento del otro clan. Cómo terminan es distinto:

| Ahora | Puedes | Qué ocurre |
| :--- | :--- | :--- |
| **Alianza** | Cambiar a pacto, cancelar, declarar la guerra | Un pacto la sustituye al instante; una cancelación la termina al instante para los dos clanes; una guerra la sustituye. |
| **Pacto** | Cambiar a alianza, cancelar, declarar la guerra | Una alianza lo sustituye al instante; una cancelación lo termina al instante para los dos clanes; una guerra lo sustituye. |
| **Guerra** | Pedir la paz | Termina **solo cuando el otro clan está de acuerdo**. Una alianza o un pacto no pueden sustituirla, y nadie puede cancelarla por su cuenta. |

- **Cancelar y cambiar** son una pulsación de un líder o colíder de cualquiera de los dos clanes, con una confirmación al cancelar. No hay plazo de aviso.
- **Pedir la paz.** Un líder o colíder de un clan en guerra pulsa **Pedir la paz**. La petición dura **24 horas**. El líder o colíder del otro clan la **acepta** (la guerra termina para los dos) o la **rechaza** (la guerra sigue, y puedes volver a pedirla **1 hora** después del rechazo). Puedes **retirar la petición** en cualquier momento. Si los dos clanes la piden, se hace la paz al instante.
- **Las peticiones de paz** aparecen en una tarjeta de la pestaña Diplomacia, con Aceptar y Rechazar para los oficiales.
- **Se avisa a todos.** Cada cambio entra en el [Registro de la flota](#fleet-log) de los dos clanes, y el líder y los colíderes del otro clan que están en línea reciben una línea del Sistema, un mensaje emergente y un sonido. Un piloto ajeno a los dos clanes no se entera de nada.
- **Tratados antiguos.** Una alianza, un pacto o una guerra hechos entre clanes de mundos distintos antes de la 0.4.16 aún se pueden cancelar o terminar de común acuerdo, y no se puede hacer ninguno nuevo.

---

## Registro de la flota {#fleet-log}

La pestaña **Registro**, la última de la ventana del clan, es la historia del propio clan. **Solo los pilotos del clan pueden leerla.** Guarda las últimas **200 líneas** hasta el reinicio, muestra 50 por página, la más reciente primero, y se vuelve a leer cada 10 segundos mientras está abierta. Cuenta:

- **Misiones del clan.** Cada paso terminado de la línea diaria, con los pilotos cuyo trabajo contó para ese paso, también cuando fue un solo piloto: Se ha completado la misión de la flota «Seeker Sweep». Pilotos que participaron: «Nova», «Vega». El guardián es el paso 5 y se anota con su tipo y su fuerza; la línea terminada tiene una línea propia. Un piloto cuyo trabajo se retiró, o cuya parte del guardián es menor del 5 %, no se nombra.
- **El Tesoro de la flota.** Donaciones, el impuesto diario (una línea al día), pagos, mejoras, cada bonificación diaria pagada, un día en que no pudo pagar (una línea al día para todo el clan) y cada vez que el líder cambia los importes.
- **La plantilla.** La fundación del clan, los pilotos que entran (abierto, solicitud aceptada o invitación), salen o son expulsados, los cambios de rango y un nuevo líder.
- **Diplomacia.** Cada alianza, pacto, guerra, cancelación y petición de terminar una guerra, redactado desde el lado de tu clan («Nuestra flota formó una alianza con [TAG] Name.»).

---

## Puntuación de clan por torneos {#clan-score-from-tournaments}

Con el cambio de clasificación activado, la **puntuación PvP** de un clan ya no es la suma de los puntos por derribos de sus miembros. Es la **puntuación de torneos** del clan en la temporada, calculada solo a partir de eventos de clan: puntos por el puesto de cada equipo, por los emparejamientos ganados y por cada ronda que ganaron sus pilotos. La página del clan la muestra como **Puntuación de torneos**, y la clasificación de clanes ordena por **Torneos**. El Líder o un oficial inscribe al equipo del clan en un evento ([Torneos](/wiki/03-Mechanics/Tournaments.md#clan-events)).

## Trae a un amigo {#bringing-a-friend}

Un amigo que sea nuevo en el juego puede unirse con tu código de invitación personal y recibe un paquete inicial; consulta [Invitar amigos](/wiki/03-Mechanics/Invite-Friends.md). Una vez dentro del juego, puede solicitar el ingreso en tu clan como cualquier piloto del mismo mundo.