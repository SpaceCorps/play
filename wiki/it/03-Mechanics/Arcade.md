<!-- wiki-i18n source: 25fb5a83c21182df -->
<!-- wiki-i18n title: Arcade -->
# L’Arcade {#the-arcade}

L’**Arcade** raccoglie le modalità di gioco dell’[Arena](/wiki/03-Mechanics/Arena.md): partite con regole proprie, giocate per divertimento. Una modalità è fatta di **dati**, un elenco di regole con un limite per ogni numero, così lo staff può aggiungere modalità senza una nuova versione del gioco. L’Arcade **non è mai classificata e non paga nulla**, ogni partita viene registrata ([Replay](/wiki/03-Mechanics/Replays.md)) e può essere guardata, e si gioca sul tuo **server di origine**.

**In un minuto**

- Apri la scheda **Arcade** della pagina dell’Arena. Le modalità sono elencate per **Più apprezzate**, **Più recenti** o **Più giocate**; una casella apre una modalità con il suo **codice** (da 3 a 8 lettere e cifre).
- **Gioca** o **Unisciti**: piloti la tua nave, una copia, con la **progressione del tuo pilota**, come in ogni partita dell’Arena. Gli altri piloti hanno **mezzo minuto** per unirsi, e i bot prendono tutti i posti rimasti.
- Le modalità del gioco sono **Deathmatch a squadre**, **Tutti contro tutti** e **Last Ship Flying**.
- Lo staff pubblica le modalità per primo; la pubblicazione da parte dei piloti di livello 8 e oltre è un interruttore che è spento.

## La lobby {#the-lobby}

Una modalità con piloti in attesa mostra **Unisciti** invece di Gioca. La **sala d’attesa** elenca chi c’è dentro, quanti posti ha la partita e il tempo rimasto. La partita inizia **30 secondi** dopo l’apertura della sala, **subito quando ogni posto ha un pilota**, o quando il pilota che ha aspettato di più preme **Avvia ora**. **Lascia** cede il tuo posto. La difficoltà dei bot (Facile, Normale o Difficile) e la mappa sono di chi l’ha aperta. In una modalità a squadre i piloti prendono a turno un posto di ciascuna squadra, così due amici giocano su lati **opposti**; non puoi scegliere un lato. La tua partita si apre da qualsiasi pagina della stazione, e anche dal volo ([Entrare dal volo](/wiki/03-Mechanics/Arena.md#entering-from-flight)).

Puoi mettere **mi piace** a una modalità (e toglierlo) o **segnalarla** come **Non funziona**, **Nome o testo offensivo**, **Regole ingiuste** o **Altro**. Le modalità del gioco non si possono né apprezzare né segnalare.

## Le modalità del gioco {#the-games-modes}

| Modalità | Forma | Vittoria |
| :--- | :--- | :--- |
| Deathmatch a squadre | 2 squadre da 3 al massimo | la prima squadra a 25 uccisioni, o chi ne ha di più a 5 minuti |
| Tutti contro tutti | da 2 a 8 piloti | il primo a 15 uccisioni, o chi ne ha di più a 5 minuti |
| Last Ship Flying | 16 piloti, ciascuno da solo | l’ultimo pilota in volo, o la quota maggiore di scafo e scudo a 10 minuti |

Nelle prime due torni dopo pochi secondi (3 per impostazione predefinita), quindi lo scontro è sulle uccisioni; si gioca con la tua nave su una delle due mappe piccole. La scheda di una modalità dice tutto a parole: i limiti, le vite, i moltiplicatori di scafo, scudo, danno e velocità, le navi ammesse, se **Stealth** ed **EMP** sono disattivati e se una Miyuki può rianimare un compagno.

## Last Ship Flying

Sedici piloti atterrano sul bordo di una grande mappa, la **Distesa**, e combattono finché ne resta uno. **Tutti pilotano la stessa nave standard**, un Protos con un debole Quantum Laser I e senza scudo, quindi la tua nave e il tuo equipaggiamento restano indietro (la progressione del tuo pilota conta comunque, tranne il kit nave). I numeri qui sotto sono valori iniziali e possono cambiare.

- **Atterraggio.** Circa 60 secondi, con le **armi bloccate** finché la prima fase dell’anello non si è chiusa.
- **Contenitori.** Circa 120 sono sparsi sulla mappa: **Comuni**, **Rari** ed **Epici**, con oggetti migliori nei migliori. Vola vicino a uno e **prendilo** (o premi il suo tasto): ogni oggetto al suo interno viene **montato subito** in uno slot libero, o al posto di un oggetto più debole dello stesso tipo, e la scatola dice cosa è cambiato. Ciò che non entra da nessuna parte resta nella scatola.
- **Relitti e lanci.** Una nave distrutta lascia un **relitto** con i suoi migliori oggetti montati (fino a quattro). Un **lancio di rifornimenti** con oggetti di prima scelta cade circa ogni 75 secondi, annunciato un minuto prima.
- **L’anello.** Un cerchio si chiude in **cinque fasi** e brucia lo scafo di ogni nave all’esterno, anche occultata, dall’1% al 12% dello scafo al secondo, crescendo a ogni fase. Ferma il Drone riparatore. Lo schermo mostra la fase, il tempo alla chiusura e un avviso.
- **La fine.** Vince l’ultimo pilota in volo. A 10 minuti vince la quota maggiore di scafo e scudo. I piazzamenti vanno secondo chi vola ancora, poi i caduti, l’ultimo a cadere per primo. Lo stealth funziona, ma l’anello brucia comunque.

Nulla di una partita di Last Ship Flying arriva al tuo inventario, alla stiva, alle missioni, alla paga o alle statistiche: una scatola contiene definizioni di oggetti, non i tuoi oggetti.

## Coppe Last Ship Flying {#last-ship-flying-cups}

Una **coppa Last Ship Flying** è un [torneo](/wiki/03-Mechanics/Tournaments.md) che non è un tabellone ma una **tabella di punti su più partite Last Ship Flying** (3 per impostazione predefinita, da 1 a 5). I piloti si iscrivono e fanno il check-in da soli, vengono distribuiti in tavoli da 16 al massimo (bilanciati per forza) e premono **Pronto** per ogni partita; i **bot** riempiono gli altri posti e non fanno mai punti. Tutti pilotano la nave standard della modalità.

- **Punti predefiniti:** 15, 12, 10, 8, 6, 4, 4, 4, 2, 2, 2 e 2 per i posti da 1 a 12 e nulla dopo, più **2 per ogni uccisione**. Una morte nell’anello non accredita nessuno.
- La tabella ordina i piloti per punti, poi per **miglior piazzamento singolo**, poi per **uccisioni**, poi per **iscrizione più precoce**.
- Prima di ogni partita successiva i tavoli vengono ridistribuiti **secondo la classifica**, così i primi si incontrano. Un pilota che non era pronto non vola in quella partita e vi fa 0.
- I premi vanno secondo la posizione finale nella tabella. Per tutti valgono le stesse regole dell’Arena, e nessuna valutazione si muove.
