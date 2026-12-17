<!-- wiki-i18n source: ebe3cc8a0d83df4c -->
<!-- wiki-i18n title: Scudi -->
# Scudi e difesa {#shields-defense}

I moduli difensivi forniscono capacità scudo, assorbono il danno e ricaricano le tue difese.

<!-- item-tree:begin -->
<!-- Generated from server/Data/Seeds/{items,recipes}.json and Resources/Rockets.json by scripts/trees-wiki.sh: don't edit by hand. -->

## Albero degli oggetti {#item-tree}

Ciò che crea l’Assemblaggio richiede prima la sua tecnologia; passa il puntatore su un oggetto per vedere quanto tempo serve a ricercarla. L’albero delle tecnologie, il carburante e il boost: [Ricerca](/wiki/03-Mechanics/Research.md).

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

## Shield Core {#shield-cores}

Equipaggia gli Shield Core per generare barriere difensive attive, negli slot dei generatori della tua nave o sui tuoi [droni](/wiki/03-Mechanics/Drones.md) (lo slot di un drone conta come slot principale). Nota che gli scudi pesanti riducono la tua velocità. Uno Shield Core in uno **slot abilità** ti dà invece lo **Shield Surge** indicato nella colonna Effetto speciale, un ripristino dello scudo in dieci secondi, e non aggiunge scudo proprio (vedi [Abilità](/wiki/03-Mechanics/Abilities.md)).

| Nome | Rarità | Capacità | Vel. ricarica | Assorbimento | Scudo % | Velocità % | Slot celle | Effetto speciale | Costo |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Light Shield Core** | Scadente | 10.000 | 333/s | 45% | +5% | -1% | 1 | Shield Surge I | 20.000 crediti |
| **Basic Shield Core** | Comune | 15.000 | 500/s | 50% | +10% | -3% | 2 | Shield Surge II | 2.000 Thulium |
| **Heavy Shield Core** | Raro | 25.000 | 833/s | 55% | +20% | -5% | 3 | Shield Surge III | Solo da creare |
| **Void Aegis Core** | Eterno | 35.000 | 1.166/s | 60% | +30% | -5% | 3 | Shield Surge III | Solo da creare |

L’**Heavy Shield Core** si crea in [Assemblaggio](/wiki/06-Items/Overview.md#upgrading-modules) da un Basic Shield Core, con 4.000 Thulium, 30 Cataclysite, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit e 4 Dark Matter Plate ([Dark Matter e Dark Matter Plate](/wiki/03-Mechanics/Dark-Matter.md)). Mantiene il grado di incantamento e i bonus del nucleo che consuma ([Potenziamenti dei moduli](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Togli prima il Basic Shield Core dalla tua nave (e togli da esso le sue celle): uno Shield Core montato sulla nave o che contiene celle non viene consumato.

L’**assorbimento** è la quota di ogni colpo che i tuoi scudi prendono; il resto lo prende lo scafo. Uno scudo da solo ha **dal 45 al 55%** e le sue celle aggiungono il resto: il miglior scudo con le migliori celle (un Heavy Shield Core con tre Absorption Shield Cell IV) arriva all’**91%**, il massimo che una nave ha di serie. A questo si aggiungono tre potenziamenti permanenti: lo Shield Absorbance Boost dell’Emporio (+0,1 punti a livello, 100 livelli, 25 punti reset ciascuno), i bonus di assorbimento della Forgia e la ricerca Pilota Field Theory (+4, +7 o +10 punti). Le fonti di punti reset (fino a 1.105 per reset, che ricominciano a ogni reset) comprano 44 di quei 100 livelli (+4,4 punti) nel primo reset, il che con un set Ascendente completamente forgiato fa circa il **106%**, e circa il **116%** con Field Theory III. La statistica però non ha un tetto al 100%: la *penetrazione dello scudo* di un attaccante viene tolta da essa, quindi ciò che una nave ha oltre il 100% è il suo margine contro la penetrazione. Vedi [Meccaniche degli scudi](/wiki/03-Mechanics/Shields.md#2-shield-absorbance-damage-split-).

---

## Generatori ibridi (Nuclei adattivi) {#hybrid-generators-adaptive-cores-}

I Nuclei adattivi fanno da generatori ibridi, combinando capacità di scudo e di velocità. Accettano nei loro slot sia propulsori sia celle scudo (un modulo per slot, dell’uno o dell’altro tipo). Il loro Bonus scudo e il loro Bonus velocità contano come quelli di uno scudo o di un motore (i quattro migliori, per la quota dello slot). Non hanno assorbimento: non cambiano l’assorbimento della tua nave, e le celle al loro interno aggiungono solo capacità e ricarica. Solo gli scudi prendono una quota di un colpo, quindi le celle in un Nucleo adattivo richiedono anche uno scudo sulla nave.

| Nome | Rarità | Bonus scudo % | Bonus velocità % | Slot | Effetto speciale | Costo |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **Adaptive Core I** | Scadente | +4% | +1,29% | 1 | — | 100.000 crediti |
| **Adaptive Core II** | Comune | +6,4% | +2,14% | 2 | — | Solo da creare |
| **Adaptive Core III** | Raro | +8% | +2,57% | 3 | — | Solo da creare |
| **Adaptive Core IV** | Eterno | +9,6% | +3% | 3 | — | Solo da creare |

L’**Adaptive Core II** si crea in [Assemblaggio](/wiki/06-Items/Overview.md#upgrading-modules) da un Adaptive Core I, con 2.000 Thulium, 60 Ship Fragment, 1 Power Core e 4 Velkonite Reinforced Plate. L’**Adaptive Core III** si crea lì da un Adaptive Core II, con 4.000 Thulium, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit e 4 Dark Matter Plate ([Dark Matter e Dark Matter Plate](/wiki/03-Mechanics/Dark-Matter.md)). Ciascuno mantiene il grado di incantamento e i bonus del nucleo che consuma ([Potenziamenti dei moduli](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Togli prima dalla tua nave il nucleo da consumare (e togli da esso i suoi propulsori e le sue celle): un nucleo montato sulla nave o che contiene moduli non viene consumato. L’**Adaptive Core IV** è un oggetto Void-Forged: l’Assemblaggio lo crea da un Adaptive Core III, con Void Plate, un Abyssal Core, Dark Matter, 140.000 Thulium e 14.000.000 di crediti ([la ricetta](/wiki/06-Items/Overview.md#upgrading-modules)).

---

## Celle scudo {#shield-cells}

Le celle scudo si montano dentro gli Shield Core o i Nuclei adattivi (tante quanti sono gli slot del nucleo) per potenziarli. In uno Shield Core aumentano anche il suo assorbimento, in punti, e con esso la quota di ogni colpo che i tuoi scudi prendono. Ci sono due famiglie di cinque tier ciascuna: le **Capacity Shield Cell** danno più scudo e ricarica, le **Absorption Shield Cell** più assorbimento (a ogni tier il doppio dell’assorbimento e la metà di scudo e ricarica della Capacity dello stesso tier). La Capacity aiuta una nave in cui è lo scudo a decidere lo scontro, l’Absorption una nave in cui è lo scafo. Un nucleo con tutti gli slot pieni di una sola cella: un Light Shield Core (1 slot) fa dal 48 al 57%, un Basic Shield Core (2 slot) dal 56 al 74% e un Heavy Shield Core (3 slot) dal 64 all’91%, dalle celle Capacity di tier I a quelle Absorption di tier IV. Rimuovere il nucleo, o consumarlo come donatore di un’unione della [Forgia](/wiki/06-Items/Forge.md), restituisce le sue celle all’inventario.

| Nome | Rarità | Bonus capacità | Bonus ricarica | Bonus assorbimento | Costo |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Capacity Shield Cell I** | Scadente | +4.000 | +250/s | +3% | 30.000 crediti |
| **Capacity Shield Cell II** | Comune | +8.000 | +500/s | +4% | Solo da creare |
| **Capacity Shield Cell III** | Raro | +12.000 | +750/s | +5% | Solo da creare |
| **Capacity Shield Cell IV** | Epico | +16.000 | +1.000/s | +6% | Solo da creare |
| **Capacity Shield Cell V** | Eterno | +20.000 | +1.250/s | +7% | Solo da creare |
| **Absorption Shield Cell I** | Scadente | +2.000 | +125/s | +6% | 30.000 crediti |
| **Absorption Shield Cell II** | Comune | +4.000 | +250/s | +8% | Solo da creare |
| **Absorption Shield Cell III** | Raro | +6.000 | +375/s | +10% | Solo da creare |
| **Absorption Shield Cell IV** | Epico | +8.000 | +500/s | +12% | Solo da creare |
| **Absorption Shield Cell V** | Eterno | +10.000 | +625/s | +14% | Solo da creare |

Il tier I di ogni famiglia si compra a 30.000 crediti. I tier da II a IV si creano in [Assemblaggio](/wiki/06-Items/Overview.md#upgrading-modules), ciascuno dalla cella della stessa famiglia un tier più in basso (una Capacity Shield Cell II da una Capacity Shield Cell I, una III da una II, una IV da una III), con Thulium, drop e piastre: 4 Velkonite Reinforced Plate dal tuo Skylab per il tier II o III, e 4 Dark Matter Plate e una Ancient Control Unit per il tier IV. Una cella non cambia mai famiglia: scegli Capacity o Absorption quando compri il tier I. La nuova cella mantiene il grado di incantamento e i bonus della cella che consuma ([Potenziamenti dei moduli](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Le celle non entrano in uno [slot abilità](/wiki/03-Mechanics/Abilities.md): vanno dentro gli scudi e i Nuclei adattivi.
