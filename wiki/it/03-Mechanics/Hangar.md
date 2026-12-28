<!-- wiki-i18n source: b26f72571d8cb3c2 -->
<!-- wiki-i18n title: Hangar -->
# L’Hangar in volo {#the-hangar-in-flight}

Non devi tornare alla base per cambiare la tua nave. Da dentro una zona sicura puoi aprire la finestra **Hangar** (il pulsante del magazzino nella barra degli strumenti in alto a sinistra) e cambiare ciò che è montato, passare all’altra configurazione o volare con un’altra nave che possiedi, senza uscire dal gioco. La finestra è la pagina Hangar della stazione, con gli stessi slot, le stesse statistiche e lo stesso inventario, in una finestra sopra il gioco. Vedi [Inventario ed equipaggiamento](/wiki/03-Mechanics/Inventory.md) per come si montano gli oggetti.

![The Hangar window in flight, opened at the station on its Drones view: the drones, the list of drone formations and the inventory](../../img/wiki-img/shots/hangar-window.jpg)

## Quando è aperto {#when-it-is-open}

Una modifica è consentita solo finché sono vere tutte queste condizioni:

- **Una zona sicura ti protegge.** La stazione di ogni base e ogni portale hanno un anello protettivo (vedi [Combattimento](/wiki/03-Mechanics/Combat.md)); la stazione Mission Control di un settore di confine non ne ha. Al suo interno la protezione scatta quando sono passati 5 secondi dall’ultimo colpo che hai subito e 15 dall’ultimo sparo.
- **Sei fuori dal combattimento** da qualche secondo in più: **10** per impostazione predefinita. Conta quando arrivi già sotto protezione, attraverso un portale, con uno scontro alle spalle.
- Non hai l’occultamento attivo, non sei dentro la finestra del tuo EMP né vicino al [buco nero](/wiki/03-Mechanics/Black-Hole.md), e non hai ancora in aria nessun tuo razzo.

Le riparazioni in corso non ti fermano. In qualsiasi altro posto la finestra Hangar si apre comunque, ma è in sola lettura. Un banner ambra ne spiega il motivo, e conta alla rovescia i secondi quando si tratta di un’attesa (“Hai combattuto un attimo fa. Attendi 6 s per cambiare la tua nave.”). Lo fa rispettare anche il server, quindi nulla può cambiare una nave sul campo.

## Cosa puoi cambiare {#what-you-can-change}

- **Equipaggia e rimuovi qualsiasi cosa**, in ogni tipo di slot: laser, generatori (scudi, motori, Nuclei adattivi), lanciarazzi, extra, slot abilità, slot drone e slot corazza, e gli amp, le celle e i propulsori montati al loro interno. Trascina gli oggetti sugli slot, o cliccaci sopra, esattamente come alla stazione. La tua nave si adegua subito: statistiche, laser, abilità e barra rapida.
- **Rimuovi tutto.** Il pulsante **Rimuovi tutto**, in fondo alla colonna di sinistra dell’Hangar (nella stazione sta lontano da **Gioca** di proposito, perché un clic diretto a Gioca non svuoti mai la tua nave), svuota in un colpo la configurazione mostrata nella vista **Astronave**: laser, scudi, motori, Nuclei adattivi, lanciarazzi, extra e slot abilità **e i laser e gli scudi negli slot dei tuoi droni**, con gli amp, le celle e i propulsori montati al loro interno. Tutto torna nel tuo inventario, tutto o niente. I tuoi **droni restano tuoi** (un drone non viene mai montato su una nave, quindi non c’è nulla da togliere) e la **formazione di droni** che indossi resta addosso. L’altra configurazione non viene toccata. In volo valgono le regole di ogni modifica: da una zona sicura, fuori dal combattimento. La vista **Droni** ha un pulsante tutto suo che svuota solo gli slot dei droni.
- **Entrambe le configurazioni.** Puoi preparare la Config 2 mentre voli con la Config 1, poi passare all’altra con il tasto Cambia conf.; un pulsante **Usa config** nell’Hangar fa lo stesso cambio.
- **Qualsiasi nave.** Imposta attiva un’altra nave e voli con essa da dove ti trovi. Il modello della tua nave cambia davanti a tutti quelli nelle vicinanze.
- **Un nuovo scudo, motore o Nucleo adattivo parte vuoto**, come alla stazione: la carica di scudo della sua configurazione è vuota finché non si ricarica.
- **Formazioni di droni.** La vista Droni elenca sotto i tuoi droni le formazioni che possiedi. Non si montano: in volo ne trascini una dall’elenco Formazioni della barra rapida su uno slot, e il clic o il tasto di quello slot la indossa, con la stessa attesa di 2 secondi di ovunque, zona sicura compresa ([Formazioni di droni](/wiki/03-Mechanics/Formations.md)).
- **Lanciarazzi.** La scheda **Lanciarazzi** della vista **Astronave** ha uno slot su ogni nave, due sulla Protosaur e sulle Ironclad. Un Lanciarazzi da II a V funziona solo quando è in uno slot: trascinalo sullo slot o cliccaci sopra. Uno slot vuoto spara come l’RL1 integrato, e ogni configurazione ha i propri slot ([Razzi](/wiki/06-Items/Rockets.md#firing)).
- **Extra.** Le quattro navi normali, Protos, Kitefin, Ostirion e Nomad (quelle con cui inizi o che compri), hanno 2 slot extra per configurazione; le quattro navi che costruisci all’Assemblaggio, Paragon, Ironclad, Wraith e Storm, ne hanno 3. Le Extra Slots CPU del tuo Skylab ne aggiungono 3, 5 o 7: quindi 5, 7 o 9 sulle normali e 6, 8 o 10 su quelle costruite ([Extra](/wiki/06-Items/Extras.md#extra-slots-cpus)). Con la 0.4.10, un terzo extra su una nave normale è stato rimosso e messo nel tuo inventario: non è stato cancellato nulla, e hai ricevuto un messaggio in chat.
- **Corazza dello scafo.** Ogni nave ha [slot corazza](/wiki/06-Items/Hull-Plating.md#hull-plate-slots) per la corazza dello scafo: le quattro navi del Negozio ne hanno 3, aperti fin dall’inizio, e le navi che costruisci ne hanno di più, ciascuno bloccato finché non lo ricerchi nello Skylab. Una corazza che monti o smonti mantiene la tua quota di scafo, e resta montata quando cambi configurazione.
- **Look.** La sezione **Look** della vista Astronave, dopo la corazza dello scafo, e il riquadro **Livrea dei droni** della vista Droni aprono il **Guardaroba**, dove provi skin, aure e scie sulla tua nave che ruota prima di indossarle. Dove si può cambiare l’equipaggiamento si può cambiare anche il look ([Cosmetici](/wiki/06-Items/Cosmetics.md)).
- **P.E.T.** La vista **P.E.T.** contiene la Culla, dove un Cluster Chunk e una Orvium Reinforced Plate diventano un P.E.T., la P.E.T. Station (i suoi posti, dove è montata e se è su ON) e l’incrocio. In volo la Culla funziona (assemblare, ritirare, incrociare e lasciare andare), ma agganciare e sganciare si può solo con la nave atterrata a una stazione ([P.E.T.](/wiki/03-Mechanics/Pets.md)).

Vendere non fa parte della finestra: il martelletto che apre l’[Asta](/wiki/03-Mechanics/Auction.md) appartiene all’Hangar della stazione, e l’Asta stessa è una pagina della stazione.

La pagina **Build** della Biblioteca può importare ciò che è montato su una delle tue navi, in una qualsiasi delle due configurazioni, come un build che puoi modificare, calcolare, salvare sul tuo account e condividere ([Build](/wiki/01-General/Recipe-Book.md#import)).

## Cambiare nave {#changing-ship}

La nave a cui passi ha **lo scafo e gli scudi che aveva** l’ultima volta che l’hai pilotata, esattamente come se avessi iniziato un volo con essa. L’anello non ripara, quindi cambiare nave non ti cura mai: la nave che lasci conserva i danni che ha, e torna con essi. Una nave distrutta non può volare finché non la ripristini; è gratis e la riporta con al massimo 10.000 di scafo e senza scudo, come un respawn.

Ciò che è tuo resta tuo: le tue munizioni, i tuoi razzi e il loro timer, le ricariche delle tue abilità, i tuoi booster, i tuoi XP e i tuoi Slave Drone. Ciò che apparteneva alla nave finisce: uno Shield Surge o un Afterburner in corso, le riparazioni, il tuo aggancio del bersaglio, il tuo attacco e la rotta che stavi seguendo. Gli equipaggiamenti restano sulla nave su cui sono montati.

## Equipaggiamenti {#loadouts}

La barra **Equipaggiamenti** sotto la tabella delle navi della pagina Hangar salva la nave che guardi, con tutto ciò che vi è montato, e ne rimette uno salvato in un solo passaggio. Nella finestra segue le regole di questa pagina: una zona sicura e qualche secondo fuori dal combattimento, e un foglio mostra cosa cambierà prima che qualcosa cambi. Gli oggetti di un equipaggiamento sono bloccati ([Equipaggiamenti](/wiki/03-Mechanics/Loadouts.md)). In una partita dell’[Arena](/wiki/03-Mechanics/Arena.md) il tuo assetto viene copiato quando la partita si apre.

## Il reset e le tue navi {#the-wipe-and-your-ships}

Il reset conserva **ogni nave che possiedi**, con lo scafo integro e gli scudi vuoti. Quale nave conserva ciò che vi è montato lo decide il [Deposito di trasporto](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-).

L’unica nave che blocchi nel Deposito conserva il suo equipaggiamento e, dopo il reset, diventa la tua nave attiva; se non ne hai bloccata nessuna, la tua nave attiva conserva il suo equipaggiamento. Una nave bloccata è segnata con un lucchetto nell’Hangar e finché è bloccata non si può equipaggiare, svuotare, convertire né pilotare; puoi sbloccarla nel Deposito di trasporto prima del reset. Dal giorno 26 della stagione ogni scheda nave dice se la nave conserva l’equipaggiamento al reset o ne viene spogliata.

## Richieste da altri strumenti {#requests-from-other-tools}

Anche sul server l’Hangar cambia solo da una zona sicura: montare, smontare, eliminare un oggetto, ripristinare una nave o impostare la nave attiva mentre voli risponde “Puoi cambiare la tua nave solo in una zona sicura.” Il cambio di configurazione è l’eccezione, e funziona ovunque (una volta ogni 5 secondi).
