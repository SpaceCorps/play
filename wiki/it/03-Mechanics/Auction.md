<!-- wiki-i18n source: 8e8fb2568c9172f1 -->
<!-- wiki-i18n title: Asta -->
# Asta {#auction}

L’asta è il mercato dei piloti e, insieme, i lotti orari del gioco stesso, in una pagina del menu della stazione. In volo si apre in una finestra: il pulsante **Asta** (un martelletto) nella barra degli strumenti in alto a sinistra mostra la stessa pagina sopra il gioco, e la posizione e la dimensione della finestra vengono ricordate. Funziona come alla stazione, tranne che le munizioni, i razzi e gli EMP Charge in volo vengono contati, quindi li metti in vendita dalla stazione (la scheda di vendita li mostra bloccati, con il motivo); comprare e fare offerte puoi farlo da ovunque. Ha cinque sezioni. **Mercato** è ciò che altri piloti hanno in vendita e, dopo tutte le loro inserzioni, il magazzino del mercante volante: ogni tipo che l’asta elenca, a molte volte il prezzo del Negozio, come righe segnate dal suo nome in oro, da un distintivo **NPC** e da un segno di infinito; ciò che il Negozio non vende costa tanto che comprarlo da lui è l’ultima spiaggia, e le risorse rare usate nella creazione mille volte tanto ancora ([Davidski](/wiki/03-Mechanics/Davidski.md)). **Ordini di acquisto** mostra ciò che i piloti hanno chiesto di comprare, e qui fai i tuoi ([Ordini di acquisto](#buy-orders)). **Lotti** sono le offerte del gioco stesso, tre ogni ora. **Le mie inserzioni** è ciò che hai tu in vendita. **Cronologia** sono le tue vendite, i tuoi acquisti e i lotti che hai vinto, e come sono andati i tuoi scambi.

![The hourly Lots: the ammo, rockets and EMP Charges the Auction puts up every hour, for Credits](../../img/wiki-img/shots/auction-lots.jpg)
![A listing picked in the Auction: the lots to buy, the price and what it leaves of your daily limit; Davidski's stock is in the list as rows marked NPC](../../img/wiki-img/shots/auction-market.jpg)
![My listings: the open ones with their time left, and what was sold or cancelled recently](../../img/wiki-img/shots/auction-mine.jpg)
![The sell sheet: the item, the lot size, the currency, the price with its Minimum, Quick and Fair chips, the time and the fees](../../img/wiki-img/shots/auction-sell.jpg)
![The Auction in flight: its page opens in a window over the game, from the gavel button of the toolbar](../../img/wiki-img/shots/auction-window.jpg)

<!-- market-glance:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

- Ti serve il **livello 5** per usare l’asta: per mettere in vendita, comprare e fare offerte.
- Un’inserzione ha un prezzo per lotto, in crediti interi o in Thulium interi (non entrambi), e mai sotto il prezzo minimo dell’oggetto. **Non esiste un prezzo massimo.**
- Un prezzo in Thulium è almeno il prezzo minimo in crediti diviso per il tasso (1.000), arrotondato per eccesso, e solo per gli oggetti il cui prezzo minimo arriva a 1 Thulium o più. È tutto ciò che fa il tasso: **1 Thulium = 1.000 crediti è una regola per il prezzo minimo, non un tasso di cambio.** Nulla viene scambiato, nessun valore viene mostrato, e crediti e Thulium non si sommano mai.
- 120 oggetti si possono mettere in vendita, e 119 di essi si possono anche prezzare in Thulium.
- Un’inserzione dura 168 / 336 / 504 ore, a tua scelta: le opzioni sono le stesse a ogni livello.
- Il **deposito** è pari a 0,25% del prezzo per ogni 24 ore di durata dell’inserzione, con un minimo di 50 crediti o 1 Thulium. Lo paghi quando metti in vendita; non viene mai restituito, nemmeno se annulli l’inserzione.
- Dal livello 10 il deposito è pari a 0,4%.
- Le tue prime 10 inserzioni di ogni giorno UTC non pagano alcun deposito, qualunque siano durata e prezzo. Un’inserzione che annulli conta comunque come pubblicata. L’imposta di una vendita è la stessa per ogni inserzione.
- L’**imposta** è pari a 5% del prezzo. Viene trattenuta da ciò che riceve il venditore quando l’inserzione si vende.
- Il deposito e l’imposta vengono distrutti: non vanno a nessuno.
- Dal giorno 28 della stagione fino al reset non ci sono né deposito né imposta.
- Dal giorno 30 della stagione l’asta è chiusa fino all’inizio della nuova stagione: non si può mettere in vendita, comprare o fare offerte. Puoi comunque annullare le tue inserzioni.
- Ogni valuta ha un suo limite su quanto puoi vendere e su quanto puoi comprare in 24 ore (tabella dei livelli qui sotto). I lotti vinti non contano.
- Tra due piloti, uno che compra dall’altro, passano al massimo 32.000.000 crediti o 160.000 Thulium in 24 ore.

<!-- market-glance:end -->

## Oggetti vendibili {#marketable-items}

Si possono vendere solo gli oggetti che hai **guadagnato**. Tutto ciò che guadagni porta nell’[Hangar](/wiki/03-Mechanics/Inventory.md#marketable-items) un piccolo contrassegno, **Vendibile**: ciò che raccogli nello spazio (bottino di alieni, sciami, Warden e buco nero: [Carico](/wiki/03-Mechanics/Cargo.md)), ciò che paga una missione ([Missioni](/wiki/03-Mechanics/Quests.md#rewards)) e tutto ciò che fanno l’Assemblaggio e la Forgia. Ciò che hai **comprato** al Negozio, vinto in un lotto, comprato sul Mercato, comprato da [Davidski](/wiki/03-Mechanics/Davidski.md), ricevuto con un codice bonus, un pacchetto d’invito o il kit iniziale, o riavuto come rimborso non è vendibile e non si può mai rivendere, così nulla viene comprato solo per essere rivenduto. Neppure le piastre prodotte dalla Fucina dello Skylab sono vendibili; le Reinforced Plate che paga una missione lo sono. Neppure le munizioni e i razzi prodotti dalla Stampante di munizioni e dalla Fabbrica di razzi dello Skylab sono vendibili. Neppure gli oggetti che paga la Ripetizione di una missione sono vendibili.

Il contrassegno è un numero di unità, non un interruttore: una pila di munizioni può contenere colpi comprati e guadagnati, e la scheda dice «Vendibile (3 / 5)». Quando usi una parte di una pila (sparare, creare), se ne vanno prima le unità semplici, così quelle vendibili durano più a lungo. Unire due pezzi nella [Forgia](/wiki/06-Items/Forge.md#merge) mantiene il contrassegno solo se lo avevano entrambi, e l’anteprima lo dice.

Il filtro **Solo vendibile** dell’Hangar mostra solo ciò che puoi vendere, e il **martelletto** accanto al cestino di un oggetto contrassegnato apre per lui la scheda di vendita dell’Asta. Nell’Assemblaggio, una ricetta il cui risultato è vendibile lo dice, e un materiale che ti manca ha un collegamento che apre l’Asta con il suo nome nella ricerca.

Quando è arrivata l’Asta (0.4.12), l’equipaggiamento che già avevi e che il Negozio non vende, e le risorse, sono stati contrassegnati una volta. Questi no, perché il Negozio li ha venduti un tempo o perché ciò che hai mescola pezzi comprati e guadagnati: il Quantum Laser III, le Absorption Shield Cell II e III, l’Engine II, l’Adaptive Core II, gli Impulse Thruster II e III, le due Reinforced Plate e la Base CPU I più vecchia di ogni pilota (quella del kit iniziale). I nuovi di questi che guadagni o crei sono contrassegnati.

## Che cosa si può vendere {#what-can-be-sold}

<!-- market-kinds:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Tipo | Oggetti che puoi vendere | Numero |
| :--- | :--- | ---: |
| **Laser** | Quantum Laser I, Quantum Laser II, Quantum Laser III, Starfire-III, Helios Beam, Abyssal Lance | 6 |
| **Amplificatori laser** | Damage Amp I, Crit Amp I, Penetration Amp I, Damage Amp II, Crit Amp II, Penetration Amp II, Damage Amp III, Crit Amp III, Penetration Amp III, Damage Amp IV, Crit Amp IV, Penetration Amp IV, Damage Amp V, Crit Amp V, Penetration Amp V | 15 |
| **Shield Core** | Light Shield Core, Basic Shield Core, Heavy Shield Core, Void Aegis Core | 4 |
| **Motori** | Engine I, Engine II, Engine III, Engine IV | 4 |
| **Adaptive Core** | Adaptive Core I, Adaptive Core II, Adaptive Core III, Adaptive Core IV | 4 |
| **Celle scudo** | Absorption Shield Cell I, Capacity Shield Cell I, Absorption Shield Cell II, Capacity Shield Cell II, Absorption Shield Cell III, Capacity Shield Cell III, Absorption Shield Cell IV, Capacity Shield Cell IV, Absorption Shield Cell V, Capacity Shield Cell V | 10 |
| **Propulsori** | Impulse Thruster I, Momentum Thruster I, Impulse Thruster II, Momentum Thruster II, Impulse Thruster III, Momentum Thruster III, Impulse Thruster IV, Momentum Thruster IV, Impulse Thruster V, Momentum Thruster V | 10 |
| **Munizioni laser** | Standard Battery (in lotti da 100), Siphon Battery (in lotti da 10), Advanced Plasma (in lotti da 10), Siphon Battery II (in lotti da 10), Antimatter Battery I (in lotti da 10), Ultra Core (in lotti da 10), Dark Matter Ammo I (in lotti da 10), Antimatter Battery II, Experimental Fusion Core, Dark Matter Ammo II | 10 |
| **Razzi** | Ember I, Lancet I, Rivet I, Scatter I, Ember II, Lancet II, Rivet II, Scatter II, Ricochet, Ember III, Lancet III, Rivet III, Scatter III, Flares, Marking Rocket, Freeze Rocket, Toxic Rocket, EMP Rocket, Shield Breaker, Support Rocket, Cooldown Rocket | 21 |
| **Consumabili** | EMP Charge, Energetic Wall II | 2 |
| **Extra** | Repair Drone I, Repair Drone II, Repair Drone III, Repair Drone IV, Cloaking CPU S, Base CPU I, Laser Optics I, Cloaking CPU M, Auto-Repair CPU, Cloaking CPU L, Auto-Rocket CPU, Laser Optics II, Base CPU II, Laser Optics III, Laser Optics IV, Rocket Launcher II, Laser Optics V, Repair Drone V, Rocket Launcher III, Rocket Launcher IV | 20 |
| **Corazza dello scafo** | Hull Plating II, Hull Plating III, Hull Plating IV | 3 |
| **Risorse** | Cataclysite (in lotti da 100), Ship Fragment (in lotti da 100), Daraxium (in lotti da 100), Nyxite (in lotti da 100), Quorvium (in lotti da 10), Reinforced Hull Plate (in lotti da 10), Power Core, Velkonite Reinforced Plate, Dark Matter, Orvium Reinforced Plate, Void Alloy | 11 |

<!-- market-kinds:end -->

Navi, droni, formazioni di droni, booster, abbonamenti e [P.E.T.](/wiki/03-Mechanics/Pets.md) non si possono mai vendere, né l’Ancient Control Unit, i minerali Velkonite e Orvium, la Dark Matter Plate, la Jump CPU, le Extra Slots CPU, le P.E.T. Station da I a III, i tre Cluster Chunk, la Energetic Wall I, la N.U.K.E. e la N.I.K.E. Le Dark Matter Plate non sono affatto all’Asta, né come merce né come prezzo. Un oggetto equipaggiato, innestato in un altro oggetto, installato nel Modulo Motori o nel Modulo Difesa del tuo Skylab, con moduli dentro o nel [Deposito di trasporto](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-) non si può mettere in vendita, e nemmeno una Cloaking CPU, una EMP Charge o una Base CPU già usata. Munizioni e razzi si vendono dalla stazione: fai prima atterrare la nave.

## Vendere {#selling}

Premi **Vendi un oggetto** (o il martelletto nell’Hangar), scegli ciò che hai guadagnato (un menu a tendina delle categorie restringe l’elenco, con le stesse categorie del Mercato), scegli crediti o Thulium, fissa il prezzo di un lotto e quanto dura l’inserzione: 7, 14 o 21 giorni (la scheda parte da 7). La scheda mostra il prezzo minimo, tre filtri che inseriscono un prezzo (**Minimo**; **Vendita rapida**, uno sotto l’inserzione più bassa del momento; ed **Equo**, il prezzo dell’ultima vendita), e il deposito, l’imposta e ciò che ricevi, prima di mettere in vendita. Sotto il prezzo, **Inserzioni simili** mostra in un grafico ciò che chiedono gli altri piloti per lo stesso oggetto con lo stesso incantamento, nella valuta che hai scelto: il tuo prezzo è una linea sul grafico, il più economico e la mediana degli altri, il prezzo minimo, l’ultima vendita e il prezzo del Negozio sono segnati, una riga a parole dice dove starebbe il tuo prezzo e sotto compaiono le tre inserzioni più economiche (con meno di tre altre inserzioni, al posto del grafico c’è un semplice elenco). Il **pulsante del grafico** di un’inserzione aperta in Le mie inserzioni apre lo stesso grafico per quell’inserzione. Un pezzo è un lotto di uno; le munizioni e alcune risorse si vendono in lotti da 10 o 100, e vendi un numero intero di lotti. Ciò che metti in vendita lascia il tuo inventario ed è tenuto dal server finché non si vende, non lo annulli o non scade; poi torna, con il suo contrassegno. Puoi annullare in qualsiasi momento, anche negli ultimi giorni di una stagione. Un’inserzione è un’istantanea: per cambiare un prezzo, annulla l’inserzione e rimettila in vendita (il deposito si paga di nuovo). Un pezzo forgiato compare sulla scheda così come lo porterà l’inserzione: i bonus dei suoi slot con le fratture che li colpiscono e la sua integrità.

Ogni oggetto ha un **prezzo minimo** e **non esiste un prezzo massimo**: chiedi quello che vuoi. La tabella mostra il prezzo minimo di alcuni oggetti.

<!-- market-bands:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Oggetto | Venduto in lotti da | Prezzo minimo, crediti | Prezzo minimo, Thulium |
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

Un prezzo in Thulium segue una sola regola: il prezzo minimo in crediti diviso per il tasso, arrotondato per eccesso. Il tasso non è un valore che il gioco dà al Thulium. Serve solo a calcolare il prezzo minimo in Thulium, e per questo un’inserzione in Thulium può essere economica per un pilota che ha Thulium. La maggior parte dei venditori chiederà crediti. Ogni oggetto tranne il **Quorvium** si può prezzare in Thulium, anche quelli economici (munizioni, razzi, risorse comuni): il loro prezzo minimo è allora 1 Thulium, il passo più piccolo. Solo il Quorvium si prezza unicamente in crediti, perché 1 Thulium varrebbe più di un suo lotto.

Le tue **inserzioni aperte** (e un’inserzione che un admin ha sospeso) occupano posti. Salendo di livello hai più posti, fino a un massimo, e puoi vendere e comprare di più al giorno. Quanto può durare un’inserzione è uguale a ogni livello.

<!-- market-limits:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Livello | Inserzioni aperte | Durata massima | Al giorno, crediti (vendita / acquisto) | Al giorno, Thulium (vendita / acquisto) | Deposito ogni 24 h |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 5 | 20 | 504 h | 90.000.000 / 18.000.000 | 450.000 / 90.000 | 0,25% |
| 6 | 40 | 504 h | 120.000.000 / 24.000.000 | 600.000 / 120.000 | 0,25% |
| 7 | 70 | 504 h | 150.000.000 / 30.000.000 | 750.000 / 150.000 | 0,25% |
| 8 | 100 | 504 h | 170.000.000 / 34.000.000 | 850.000 / 170.000 | 0,25% |
| 9 | 100 | 504 h | 200.000.000 / 40.000.000 | 1.000.000 / 200.000 | 0,25% |
| 10 | 100 | 504 h | 300.000.000 / 60.000.000 | 1.500.000 / 300.000 | 0,4% |
| 11 | 100 | 504 h | 300.000.000 / 60.000.000 | 1.500.000 / 300.000 | 0,4% |
| 12 | 100 | 504 h | 300.000.000 / 60.000.000 | 1.500.000 / 300.000 | 0,4% |
| 13 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4% |
| 14 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4% |
| 15 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4% |
| 16 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4% |
| 17 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4% |
| 18 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4% |
| 19 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4% |
| 20 e oltre | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4% |

<!-- market-limits:end -->

## Commissioni {#fees}

Un’inserzione costa un **deposito**, pagato quando la metti in vendita e mai restituito, e una vendita costa un’**imposta**, trattenuta da ciò che riceve il venditore. Entrambi sono pagati nella valuta dell’inserzione e **distrutti**: non vanno a nessuno, quindi nessuno guadagna commerciando con se stesso. Le tue **prime dieci inserzioni di ogni giorno UTC** non pagano alcun deposito, qualunque siano durata e prezzo; un’inserzione che annulli conta comunque come pubblicata, e l’imposta di una vendita è la stessa per ogni inserzione. Un’inserzione che la fine della stagione accorcia paga il deposito dei giorni in cui dura, non della durata che hai scelto. Negli ultimi due giorni di una stagione non ci sono né deposito né imposta. Un ordine di acquisto paga lo stesso deposito quando viene piazzato, e il venditore che lo evade paga l’imposta ([Ordini di acquisto](#buy-orders)).

<!-- market-fees:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Inserzione | Prezzo | Deposito | Imposta | Il venditore riceve |
| :--- | ---: | ---: | ---: | ---: |
| Quantum Laser III: livello 6, 168 h | 220.000 crediti | 3.850 crediti | 11.000 crediti | 209.000 crediti |
| Quantum Laser III: livello 10, 336 h | 220 Thulium | 13 Thulium | 11 Thulium | 209 Thulium |
| Helios Beam: livello 12, 504 h | 2.500.000 crediti | 210.000 crediti | 125.000 crediti | 2.375.000 crediti |
| Helios Beam: livello 12, 504 h, negli ultimi giorni di una stagione | 2.500.000 crediti | 0 crediti | 0 crediti | 2.500.000 crediti |

<!-- market-fees:end -->

La tua abilità **Commerce** toglie fino alla metà del deposito delle tue inserzioni e dei tuoi ordini di acquisto (arrotondato per eccesso, mai a zero). L’imposta è uguale per tutti, e la tabella qui sopra mostra la cifra di un pilota al primo livello. Ogni vendita e ogni ordine di acquisto evaso allena l’abilità, sia del venditore sia dell’acquirente.

## Comprare {#buying}

Il **Mercato** mostra ciò che vendono gli altri piloti. Restringi l’elenco con i **filtri di categoria** (uno per ogni tipo di oggetto, con il numero di inserzioni che contiene), cerca per nome, filtra per incantamento e valuta, e ordina per prezzo, per ciò che finisce prima o per ciò che è più nuovo. Scegli un’inserzione per vedere che cos’è, chi la vende, quanto dura e come sta il suo prezzo rispetto all’ultima vendita, al prezzo più basso del momento e al prezzo del Negozio. Una pila si compra a lotti interi. Un acquisto grande chiede un’ultima conferma. Il venditore è pagato subito, meno l’imposta; tu non paghi né deposito né imposta. Ciò che compri **non è vendibile**: la pagina dice «Ottieni: non commerciabile» accanto a **Compra**, perché si può vendere solo ciò che guadagni. Non puoi comprare la tua inserzione. Un’inserzione che si vende mentre la guardi dice «Questa inserzione non c’è più.»

**Le righe di Davidski** stanno dopo le inserzioni dei piloti. Ogni tipo che vende ha una riga in crediti e una in Thulium, con il suo nome in oro, un distintivo **NPC** e un segno di infinito per la quantità e il tempo rimasto: le sue scorte non finiscono mai e lui non chiude mai. La ricerca, i filtri di categoria e quelli di incantamento e di valuta restringono le sue righe come qualsiasi inserzione (i suoi oggetti sono Standard, quindi nessun altro incantamento le mostra); in qualsiasi ordine, **Prezzo più basso**, **In scadenza** o **Più recenti**, vengono dopo l’ultima inserzione di un pilota, per quanto costino poco, e dentro ciascuno dei due gruppi vale il tuo ordine. L’elenco si carica una pagina alla volta, quindi compaiono quando l’ultima pagina delle inserzioni dei piloti è caricata: premi **Mostra altri** finché non scompare. Scegline una, e **Compra: …** va a lui, non a un pilota ([Davidski](/wiki/03-Mechanics/Davidski.md#buying-from-him)): i suoi prezzi sono molte volte quelli del Negozio, il limite di acquisto giornaliero non lo conta, non c’è un venditore da pagare e ciò che ottieni non è vendibile. Non compare in nessun suggerimento di prezzo, nella cronologia né nelle statistiche, che sono dei piloti.

## Ordini di acquisto {#buy-orders}

Un **ordine di acquisto** è il Mercato alla rovescia. Invece di aspettare che un pilota metta in vendita ciò che ti serve, dici che cosa vuoi, quanti lotti e quanto pagherai per un lotto, e qualsiasi pilota che ce l’ha può venderlo a te. La sezione **Ordini di acquisto** ha due viste: **Richiesti**, gli ordini degli altri piloti, e **I miei ordini**, i tuoi. Ti serve il livello 5, come per tutto nell’Asta.

**Piazzare un ordine.** Premi **Nuovo ordine di acquisto**, scegli il tipo, il numero di lotti, crediti o Thulium, il prezzo di un lotto e quanto dura l’ordine: 7, 14 o 21 giorni. Il prezzo non è mai sotto il prezzo minimo del tipo, e non esiste un prezzo massimo; il Thulium è aperto agli stessi tipi che per un’inserzione. Prima di piazzarlo, la scheda mostra quanto costa: l’**intero prezzo viene trattenuto**, tolto subito dal tuo portafoglio (la pagina lo conta come **Negli ordini**), e si paga e si distrugge un **deposito** uguale a quello di un’inserzione. Le tue prime dieci pubblicazioni di ogni giorno UTC, inserzioni e ordini insieme, non pagano deposito. La scheda ti avvisa a parole quando ci sono già inserzioni al tuo prezzo o sotto (comprarne una costa meno), quando il tuo prezzo è molto sopra l’inserzione più bassa, quando il tuo portafoglio è troppo piccolo o i tuoi posti sono pieni, e un ordine grande chiede un’ultima conferma. Gli ordini hanno posti come le inserzioni, con gli stessi numeri per livello (la tabella sotto Vendere), contati a parte dalle tue inserzioni, e un ordine non può valere più dell’intero limite giornaliero di acquisto.

**Solo oggetti Standard.** Un ordine chiede oggetti Standard: non forgiati, quindi nessun pezzo Risvegliato, Risonante, Radioso o Ascendente e nessun bonus tirato. Un prezzo deve voler dire una cosa sola, e un pezzo forgiato è ogni volta una cosa diversa. I pezzi forgiati si vendono ancora come inserzioni, con incantamento e bonus ben visibili. Si mostra anche la loro integrità, e un pezzo con un’offerta aperta della Forgia non può essere messo in vendita finché non scegli al suo interno; un’offerta lasciata per giorni senza risposta viene risolta quando selezioni il pezzo nella Forgia, e l’Asta stessa non la risolve mai ([Forgia](/wiki/06-Items/Forge.md#sockets)).

**Quando viene evaso.** Un pilota che vende al tuo ordine viene pagato subito, e tu ricevi subito gli oggetti, con una notifica e un suono a parte; una serie di ordini evasi è una sola notifica. Gli oggetti sono **non commerciabili**, come tutto ciò che compri. L’ordine resta aperto per i lotti ancora richiesti finché non viene evaso, non lo annulli o non scade. Puoi annullarlo in qualsiasi momento, anche negli ultimi giorni di una stagione: il prezzo dei lotti rimasti torna per intero. Il deposito non torna, e nessuno lo riceve: viene distrutto.

**Vendere a un ordine.** In **Richiesti**, scegli un ordine e premi **Vendi**. La scheda elenca i tuoi oggetti adatti e il motivo per ciascuno che non lo è, un selettore imposta il numero di lotti, e **Ricevi** mostra quanto ricevi: il prezzo **meno l’imposta del 5%**, che l’acquirente non paga. Il filtro **Posso evadere** mostra solo gli ordini che potresti evadere dal tuo Hangar. Ciò che evade un ordine deve essere commerciabile (guadagnato, non comprato) e Standard, e non deve essere equipaggiato, montato in un altro oggetto, nel Deposito di trasporto o con moduli; un Cloaking CPU, un EMP Charge o un Base CPU non devono essere stati usati. Munizioni, razzi e EMP Charge si vendono dalla stazione, come in un’inserzione. Non puoi evadere il tuo stesso ordine, e un ordine evaso mentre lo guardi dice «Questo ordine di acquisto non c’è più.» La scheda di vendita di un oggetto che stai per mettere in vendita mostra il miglior ordine aperto per esso, così puoi venderlo a quello.

**I limiti.** Un ordine usa i limiti di un’inserzione e di una vendita: livello 5, i posti, i limiti giornalieri e il limite tra due piloti. Un ordine evaso conta nel limite giornaliero di acquisto dell’acquirente e nel limite giornaliero di vendita del venditore, ciascuno nella propria valuta, quindi l’operazione può essere rifiutata se l’acquirente, o tu, ne avete raggiunto uno. La regola di trasporto per razzi ed EMP Charge conta ciò che hai ordinato: non puoi ordinare più di quanto puoi portare.

**Commissioni.** L’acquirente paga il deposito quando l’ordine viene piazzato, per i giorni in cui l’ordine dura, e il venditore paga l’imposta a ogni vendita all’ordine. Entrambi sono pagati nella valuta dell’ordine e **distrutti**. Negli ultimi due giorni di una stagione non c’è né l’uno né l’altra. Un ordine che nessuno evade costa il suo deposito e nient’altro.

**Rimborsi.** Quando un ordine viene annullato, scade, viene annullato da un amministratore o finisce con il reset, il prezzo dei lotti ancora richiesti torna per intero al tuo portafoglio. Gli ordini non si incrociano mai da soli con le inserzioni: se vuoi un oggetto messo in vendita al suo prezzo, compralo.

## Limiti {#limits}

Ogni valuta ha un suo limite giornaliero su quanto puoi vendere e su quanto puoi comprare, contato sulle ultime 24 ore, e un limite su ciò che passa tra due piloti, così un secondo account non è un modo rapido per spostare una fortuna. Crediti e Thulium non si sommano mai: chi vende per Thulium usa il suo limite di Thulium, e nient’altro. La scheda di vendita ti avvisa quando una vendita supererebbe il tuo limite giornaliero di vendita, e quando un acquisto supererebbe il tuo limite giornaliero di acquisto, il Mercato te lo dice e lascia spento **Compra**. I limiti crescono con il livello, e Premium non ne cambia nessuno. I lotti vinti non contano.

Il limite di vendita è una **finestra mobile**, non un azzeramento a un’ora fissa: ogni vendita conta per 24 ore dal momento in cui avviene, poi esce dal totale, e solo il suo importo torna disponibile. L’Asta ti mostra quanto ne hai usato: una pillola nell’intestazione della pagina, se la pagina è abbastanza larga (quanto hai venduto e il tuo limite, per la valuta di cui hai usato di più; passaci sopra per vedere entrambe le valute e quando la tua vendita più vecchia smette di contare) e una scheda in cima alla scheda di vendita e alla vendita a un ordine d’acquisto, per la valuta in cui vendi. Diventa ambra dall’80 % del limite e rossa al limite. Un’inserzione che vale più di tutto il tuo limite viene rifiutata. Un’inserzione che supererebbe il limite è permessa, ma può vendersi solo quando le vendite più vecchie smettono di contare, e il pulsante **Vendi** di una vendita a un ordine d’acquisto aspetta quando la vendita supererebbe il limite. Alcuni tipi, la Laser Optics VI e il Rocket Launcher V, non si possono vendere a nessun livello: il loro prezzo minimo supera il massimo che il livello più alto può vendere in un giorno, o il massimo che può passare tra due piloti. Restano nell’elenco della scheda di vendita, in grigio, con il motivo: «Nessun livello può venderlo».

I razzi in un’inserzione, in un lotto di cui sei in testa e nella tua stiva contano tutti nel massimo di un razzo che puoi portare: con un’inserzione non puoi portare più di quanto consente la pila del Negozio.

## Le mie inserzioni e Cronologia {#my-listings-and-history}

**Le mie inserzioni** mostra i tuoi posti e ogni inserzione con il suo stato (aperta, venduta, annullata, scaduta, restituita o sospesa), un pulsante **Annulla**, un **pulsante del grafico** che mette il tuo prezzo accanto a ciò che chiedono gli altri piloti per l’oggetto, **Rimetti in vendita** per una chiusa e un’etichetta **Battuta** quando un’altra inserzione dello stesso oggetto chiede meno. Un’inserzione scaduta torna da sola nel tuo inventario. La **Cronologia** si apre con i tuoi scambi degli ultimi 30 giorni: le tue vendite e i tuoi acquisti, quanto hai incassato e speso, le commissioni e le imposte che hai pagato, il tuo risultato netto, la tua vendita migliore, la tua vendita media e l’oggetto che hai scambiato di più, e due grafici a linee: i tuoi incassi al giorno e il tuo risultato finora (in crediti o in Thulium, una valuta alla volta). Sotto c’è l’elenco di ciò che hai venduto, comprato e vinto, con l’imposta. Il gioco conserva il registro dell’Asta per 90 giorni. I tuoi ordini di acquisto hanno un elenco a parte, **I miei ordini**, con quanto di ciascuno è stato evaso, il prezzo ancora trattenuto, il tempo che resta e **Annulla**; la Cronologia mostra un ordine evaso come una normale vendita o un normale acquisto.

Vieni avvisato quando qualcosa si vende o quando il tuo ordine viene evaso: da una notifica, dal suono dell’Asta e dal nuovo saldo, e da un badge sulla voce dell’Asta finché la pagina è chiusa. Una serie di vendite è una sola notifica. L’Asta ha suoni discreti tutti suoi, uno per ogni cosa che fai o che ti accade lì (mettere in vendita, finire, una vendita, un’offerta, essere superato, vincere, piazzare un ordine, un ordine evaso, vendere a un ordine), e seguono il volume dell’interfaccia.

## I lotti orari {#the-hourly-lots}

I Lotti sono le offerte del gioco stesso: munizioni, razzi ed EMP Charge, tre lotti ogni ora (dodici sono aperti insieme), per le offerte. Sono un modo per comprare munizioni a meno di quanto chiede il Negozio, e un pozzo: l’offerta vincente viene distrutta. Si aprono solo i lotti della tabella del giorno qui sotto (mai munizioni x1 o x4, mai Siphon Battery, mai un razzo di fascia I, che vende il Negozio, e mai un razzo speciale). I lotti di razzi sono razzi di fascia II e III, che il Negozio non vende. **Le offerte su ogni lotto sono in crediti**, qualunque cosa chieda il Negozio per la sua merce: un lotto di merce che il Negozio vende in Thulium (per esempio le munizioni x2 e x3 e l’EMP Charge) si apre al valore di quel prezzo in Thulium espresso in crediti, a 200 crediti per Thulium, così puoi fare un’offerta su qualsiasi lotto senza avere nemmeno un Thulium. Puoi fare un’offerta su qualsiasi lotto, qualunque cosa porti già: un lotto vinto è tuo per intero, anche se ti porta sopra la pila che il Negozio ti lascia comprare.

<!-- market-lots:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

- All’inizio di ogni ora UTC si aprono 3 nuovi lotti, ciascuno di merce diversa, e ognuno resta aperto 4 ore, così ne sono aperti 12 insieme.
- Ogni mondo ha i suoi lotti: Alpha, Beta e Gamma ricevono questi lotti a ogni ora, con merci diverse alla stessa ora, di dimensione decisa dai piloti di quel mondo. Vedi, fai offerte e vinci solo i lotti del mondo in cui voli. Il Mercato e gli ordini di acquisto sono condivisi da tutti e tre i mondi.
- L’offerta iniziale è pari a 20% del prezzo di Negozio della merce. Ogni offerta successiva deve superare la più alta di almeno 5%, e di almeno 100 crediti.
- Un razzo di fascia II o III, che il Negozio non vende, parte da 20% del suo valore, cioè di quanto costa produrlo.
- La tua offerta viene pagata subito e trattenuta. Se qualcuno rilancia, ti torna indietro subito.
- Un’offerta negli ultimi 2 min di un lotto sposta la sua fine a 2 min dopo l’offerta, al massimo 5 volte.
- Ciò che vinci serve per volare, non per commerciare: non è mai vendibile. L’offerta vincente viene distrutta. Un lotto su cui nessuno offre non viene venduto e non costa nulla a nessuno.
- La dimensione di un lotto segue i piloti di livello 5 o più che hanno guardato l’asta negli ultimi 3 giorni: con nessuno è pari a 10% della dimensione in tabella, da 30 in su la dimensione piena, a passi di 500 per le munizioni, 50 per i razzi e 1 per le EMP Charge.
- Nelle ultime 6 ore di una stagione non viene creato alcun lotto. Il reset annulla i lotti ancora aperti e ogni offerta viene restituita.

<!-- market-lots:end -->

<!-- market-day:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Ora UTC | Lotto | Dimensione piena | Offerta iniziale a dimensione piena |
| :--- | :--- | ---: | ---: |
| 00:00 | Scatter II | 450 | 126.180 crediti |
| 00:00 | Advanced Plasma | 50.000 | 1.000.000 crediti |
| 00:00 | Ultra Core | 10.000 | 400.000 crediti |
| 01:00 | Advanced Plasma | 25.000 | 500.000 crediti |
| 01:00 | Ultra Core | 50.000 | 2.000.000 crediti |
| 01:00 | Scatter II | 450 | 126.180 crediti |
| 02:00 | Lancet II | 4.450 | 1.247.780 crediti |
| 02:00 | Advanced Plasma | 10.000 | 200.000 crediti |
| 02:00 | EMP Charge | 5 | 100.000 crediti |
| 03:00 | EMP Charge | 5 | 100.000 crediti |
| 03:00 | Advanced Plasma | 50.000 | 1.000.000 crediti |
| 03:00 | Lancet II | 4.450 | 1.247.780 crediti |
| 04:00 | Ultra Core | 25.000 | 1.000.000 crediti |
| 04:00 | Advanced Plasma | 25.000 | 500.000 crediti |
| 04:00 | Rivet II | 4.450 | 1.247.780 crediti |
| 05:00 | Rivet III | 550 | 495.880 crediti |
| 05:00 | Advanced Plasma | 25.000 | 500.000 crediti |
| 05:00 | EMP Charge | 5 | 100.000 crediti |
| 06:00 | Advanced Plasma | 10.000 | 200.000 crediti |
| 06:00 | Ultra Core | 50.000 | 2.000.000 crediti |
| 06:00 | Ember III | 550 | 495.660 crediti |
| 07:00 | Advanced Plasma | 50.000 | 1.000.000 crediti |
| 07:00 | Ultra Core | 25.000 | 1.000.000 crediti |
| 07:00 | Rivet III | 550 | 495.880 crediti |
| 08:00 | Ember II | 4.450 | 1.247.780 crediti |
| 08:00 | Advanced Plasma | 10.000 | 200.000 crediti |
| 08:00 | EMP Charge | 5 | 100.000 crediti |
| 09:00 | Ultra Core | 50.000 | 2.000.000 crediti |
| 09:00 | Advanced Plasma | 25.000 | 500.000 crediti |
| 09:00 | Lancet III | 150 | 135.240 crediti |
| 10:00 | Scatter III | 550 | 495.880 crediti |
| 10:00 | Advanced Plasma | 25.000 | 500.000 crediti |
| 10:00 | EMP Charge | 5 | 100.000 crediti |
| 11:00 | EMP Charge | 5 | 100.000 crediti |
| 11:00 | Advanced Plasma | 50.000 | 1.000.000 crediti |
| 11:00 | Lancet II | 4.450 | 1.247.780 crediti |
| 12:00 | Advanced Plasma | 50.000 | 1.000.000 crediti |
| 12:00 | Ultra Core | 25.000 | 1.000.000 crediti |
| 12:00 | Scatter III | 550 | 495.880 crediti |
| 13:00 | Lancet III | 150 | 135.240 crediti |
| 13:00 | Advanced Plasma | 50.000 | 1.000.000 crediti |
| 13:00 | Ultra Core | 10.000 | 400.000 crediti |
| 14:00 | Ultra Core | 10.000 | 400.000 crediti |
| 14:00 | Advanced Plasma | 50.000 | 1.000.000 crediti |
| 14:00 | Ember II | 4.450 | 1.247.780 crediti |
| 15:00 | Advanced Plasma | 25.000 | 500.000 crediti |
| 15:00 | Ultra Core | 50.000 | 2.000.000 crediti |
| 15:00 | Lancet III | 150 | 135.240 crediti |
| 16:00 | Ultra Core | 50.000 | 2.000.000 crediti |
| 16:00 | Advanced Plasma | 10.000 | 200.000 crediti |
| 16:00 | Ember III | 550 | 495.660 crediti |
| 17:00 | Rivet II | 4.450 | 1.247.780 crediti |
| 17:00 | Advanced Plasma | 10.000 | 200.000 crediti |
| 17:00 | EMP Charge | 5 | 100.000 crediti |
| 18:00 | Advanced Plasma | 50.000 | 1.000.000 crediti |
| 18:00 | Ultra Core | 25.000 | 1.000.000 crediti |
| 18:00 | Scatter III | 550 | 495.880 crediti |
| 19:00 | Ember III | 550 | 495.660 crediti |
| 19:00 | Advanced Plasma | 25.000 | 500.000 crediti |
| 19:00 | EMP Charge | 5 | 100.000 crediti |
| 20:00 | Ultra Core | 25.000 | 1.000.000 crediti |
| 20:00 | Advanced Plasma | 25.000 | 500.000 crediti |
| 20:00 | Rivet II | 4.450 | 1.247.780 crediti |
| 21:00 | Advanced Plasma | 25.000 | 500.000 crediti |
| 21:00 | Ultra Core | 25.000 | 1.000.000 crediti |
| 21:00 | Rivet III | 550 | 495.880 crediti |
| 22:00 | Advanced Plasma | 10.000 | 200.000 crediti |
| 22:00 | Ultra Core | 50.000 | 2.000.000 crediti |
| 22:00 | Scatter II | 450 | 126.180 crediti |
| 23:00 | EMP Charge | 5 | 100.000 crediti |
| 23:00 | Advanced Plasma | 50.000 | 1.000.000 crediti |
| 23:00 | Ember II | 4.450 | 1.247.780 crediti |

<!-- market-day:end -->

Quando pochi piloti usano l’Asta, i lotti sono piccoli, così a una manciata di piloti non vengono offerte migliaia di munizioni ogni ora; crescono man mano che più piloti guardano.

**Offrire con un massimo.** Nella finestra dell’offerta attiva *Offri automaticamente fino a un massimo* e scrivi il più che sei disposto a pagare. L’Asta offre allora per te: prende l’offerta più bassa che il lotto accetta e, ogni volta che qualcuno rilancia, offre di nuovo, un rilancio minimo sopra l’offerta più alta, fino al tuo massimo e non oltre. L’offerta con cui sei in testa è la più bassa che batte il miglior massimo successivo, non il tuo massimo: con massimi di 500 e 800 crediti su un lotto aperto a 100, il più alto è in testa a 600, non a 800. Se due massimi sono uguali, vince quello impostato per primo. Tutto il tuo massimo viene trattenuto dal portafoglio quando lo imposti, quindi nessuna offerta automatica può fallire per mancanza di denaro; quando il lotto finisce paghi solo l’offerta vincente e il resto ti torna, e se qualcuno supera il tuo massimo ti torna tutto subito e vieni avvisato. Su un lotto in cui sei in testa, il pulsante **Massimo** alza il tuo massimo in qualsiasi momento o lo abbassa fino alla tua offerta attuale. Impostare un massimo non è un’offerta, ma ogni offerta conta per la regola della proroga, anche quella dell’Asta. Impostare un massimo ha un suo suono discreto, sul volume degli effetti sonori.

## La stagione e il reset {#the-season-and-the-wipe}

L’Asta segue la stagione (vedi [Cronologia del reset](/wiki/03-Mechanics/Wipe-Timeline.md)). Negli ultimi due giorni non ci sono commissioni. Dal giorno 30, quando parte il conto alla rovescia di cinque minuti del reset, è chiusa: nulla viene messo in vendita, comprato, ordinato o offerto, un lotto che finisce allora viene annullato e la sua offerta restituita, e puoi comunque annullare le tue inserzioni. Un’inserzione non dura mai oltre la fine della stagione.

Al reset **ogni inserzione aperta torna al suo venditore** come oggetti sfusi, e il reset cancella poi gli oggetti sfusi come tutti gli altri (resta solo ciò che metti nel [Deposito di trasporto](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-)): quindi vendi, oppure annulla e metti nel Deposito ciò che vuoi tenere. I lotti ancora aperti vengono annullati e le offerte rimborsate. Anche i tuoi ordini di acquisto aperti finiscono: il prezzo che ancora trattengono torna per intero al tuo portafoglio, e il deposito è perso. Anche crediti e Thulium non vengono azzerati, fino ai [tetti](/wiki/03-Mechanics/Wipe-Timeline.md#the-caps): il denaro che torna al tuo portafoglio dalle offerte sui lotti e dagli ordini di acquisto conta prima che i tetti vengano applicati.

## Ciò che l’Asta non ti dà {#what-the-auction-does-not-give-you}

L’Asta serve a scambiare ciò che guadagni, ed è onesta sui suoi limiti.

- **Vendere bottino non è un grind.** Il bottino grezzo degli alieni è fatto solo di risorse e vale dallo 0,4 allo 0,9 per cento di ciò che la stessa ora di caccia al livello 5 paga in uccisioni. Ciò che il Mercato dà a un pilota nuovo è l’equipaggiamento che le sue missioni pagano e di cui non ha bisogno (una volta), le risorse delle missioni Sfida, le casse dei boss degli sciami e ciò che crea.
- **Non c’è un commerciante.** Un ordine di acquisto è di un pilota ed è coperto dal suo denaro: l’Asta non compra da te a nessun prezzo. Gli ordini di acquisto, in cui un pilota dice che cosa vuole comprare e a quanto, danno a chi vende un acquirente sempre presente, e all’artigiano, che compra materiali, crea equipaggiamento nell’Assemblaggio e lo vende, un modo per ordinarli; un ordine può anche aspettare un venditore, oppure scadere e distruggere il suo deposito. Sul primo punto non cambiano nulla.
- **L’equipaggiamento del Negozio non è fatto per la rivendita.** L’equipaggiamento che hai comprato al Negozio non si può rivendere all’Asta: ne fanno parte il Quantum Laser I e II, il Light e il Basic Shield Core, Engine I e II, il primo grado di celle e propulsori, gli amp che vende il Negozio e le munizioni comprate. L’unico Quantum Laser II vendibile di un pilota è quello che una missione paga una volta. Il Negozio stesso riacquista le unità che hai comprato lì e che hai ancora, non montate, per una frazione del suo prezzo (un po’ di più con la tua abilità **Commerce**), e nient’altro: ciò che hai guadagnato, creato, comprato da altri piloti o ricevuto in regalo non viene riacquistato.
- **Le piastre vengono dalle missioni.** Le Velkonite e Orvium Reinforced Plate sul Mercato sono quelle che pagano le missioni Sfida. Le piastre della Fucina restano fuori, altrimenti sarebbero la merce più grande del Mercato.

Se un’inserzione ti sembra sbagliata, segnalala nel modo consueto: gli amministratori del gioco possono sospendere un’inserzione, restituirla, mettere in pausa l’Asta o escludere un pilota, e ogni azione di questo tipo viene registrata.
