<!-- wiki-i18n source: ed99d1dbe4a69ab2 -->
<!-- wiki-i18n title: Ranked -->
# Ranked: la coda competitiva {#ranked-the-competitive-queue}

Il **Competitivo** è la coda classificata dell’[Arena](/wiki/03-Mechanics/Arena.md): partite contro piloti della tua forza, una valutazione che si muove a ogni partita, un rango che prende il nome da un minerale e un premio a fine stagione. È **l’unica classifica PvP**: il vecchio Albo d’oro dei punti uccisione è ora un archivio ([Il cambio di classifica](#the-ranking-switch)).

**In un minuto**

- Ti serve il **livello pilota 8**, il gioco per desktop e un posto dove stare: non in una partita, non escluso dall’Arena. Dal volo vieni prima fatto uscire dal volo ([Entrare dal volo](/wiki/03-Mechanics/Arena.md#entering-from-flight)).
- Due code, **1v1** e **3v3**, ognuna con la propria valutazione. Le tue prime dieci partite di una coda sono di **piazzamento**.
- Una partita è **al meglio di tre round**, una vita per round. Si può pilotare tutto ciò che possiedi: non ci sono limiti di equipaggiamento.
- Una partita sposta la tua valutazione di 45 punti al massimo. Non si paga nulla per partita: i premi arrivano a fine stagione.

## La ricerca {#searching}

Apri la scheda **Competitivo** della pagina dell’Arena, scegli la coda e la **regione** (Europa, Nord America o Asia, ciascuna con il tuo ritardo verso di essa) e premi **Cerca partita**. La ricerca mostra da quanto aspetti e quanti piloti cercano con te.

- **1v1** sei tu solo. **3v3** ti prende da solo (vieni messo in squadra con altri piloti in ricerca) o un **gruppo di esattamente tre** il cui leader preme Cerca partita: tutto il gruppo entra in coda e gioca come una squadra. Le valutazioni dei membri possono differire al massimo di 600 punti, e il gruppo viene cercato con la sua valutazione più alta.
- La ricerca guarda entro **75 punti di valutazione** dalla tua e si allarga di 25 ogni 10 secondi. Preferisce un avversario diverso dall’ultimo.
- Le partite si formano **nella tua regione**. Dopo 60 secondi senza una partita la ricerca può guardare anche nella regione più vicina, e l’**offerta** nomina allora il server e il tuo ritardo prima che tu accetti.
- Il tuo assetto è **congelato all’inizio della ricerca**: la nave com’è è quella che piloti. Per cambiarla, annulla e cerca di nuovo.

Quando viene trovata una partita, **accetta** entro **11 secondi**. Se qualcuno rifiuta o non risponde, gli altri tornano a cercare con il tempo già atteso, e chi ha rifiutato aspetta **30 secondi** prima di cercare di nuovo.

## La partita {#the-match}

I round durano 3 minuti nell’1v1 e 4 nel 3v3; allo scadere del tempo vince il round la quota maggiore di scafo e scudo rimasta. Stealth, occultamento ed EMP sono ammessi, e nel 3v3 una **Miyuki** può rianimare un compagno caduto entro 30 secondi. La progressione conta: Flux, classe, copilota, biforcazioni, moduli e kit nave si applicano tutti. **Lasciare conta come una sconfitta** (dopo la finestra di riconnessione di 20 secondi), anche prima del primo round. Una partita in cui tutti cadono è nulla e non cambia nulla. Il resto è come in ogni partita: [La partita](/wiki/03-Mechanics/Arena.md#the-match).

## La tua valutazione {#your-rating}

La valutazione è un numero **Glicko-2**. Parti da **1500** con un’alta incertezza, quindi le prime partite la spostano di più; il gioco dice **«La valutazione si sta ancora assestando.»** finché non si è assestata.

- Una partita cambia la valutazione di **al massimo 45 punti**, in un senso o nell’altro. Nel 3v3 le valutazioni medie delle squadre decidono cosa era atteso, e ogni membro si muove in base alla propria incertezza. La valutazione in sé non ha tetto e **non scende mai sotto 600**.
- **Piazzamento:** le prime dieci partite di una coda mostrano **«Partite di piazzamento: n su 10»**. Non hai un rango finché non sono finite, e non sei in classifica.
- Gli **avversari ripetuti** entro 24 ore contano il 100%, il 50%, il 25% e poi lo 0% di una variazione normale, così battere sempre lo stesso amico vale meno; una partita che conta lo 0% non è di piazzamento.
- Una lunga pausa allarga l’incertezza («provvisoria») ma **non toglie nulla** alla tua valutazione.

## I ranghi {#the-ranks}

Otto livelli che prendono il nome da minerali, ciascuno con tre divisioni da 100 punti (Leviathan non ne ha). I nomi non si traducono.

| Livello | Dalla valutazione |
| :--- | ---: |
| Velkonite | 600 |
| Daraxium | 900 |
| Nyxite | 1200 |
| Cataclysite | 1500 |
| Quorvium | 1800 |
| Orvium | 2100 |
| Dark Matter | 2400 |
| Leviathan | 2700 |

La divisione 1 è l’ingresso di un livello e la 3 la cima. Una **promozione è immediata**; scendi alla divisione inferiore solo quando la tua valutazione è **25 punti sotto** l’inizio della tua. La scheda **Classifica** elenca i migliori 100 di una coda (piloti che hanno finito i piazzamenti), e la scheda **Cronologia** elenca ogni partita con la tua valutazione prima e dopo. La tua posizione è anche nel profilo pilota e nel risultato di ogni partita classificata.

## Stagioni e premi {#seasons-and-prizes}

Una stagione classificata è **la stagione del gioco** e finisce con il [wipe](/wiki/03-Mechanics/Wipe-Timeline.md). Fino al primo wipe dopo l’apertura dell’Arena il Competitivo funziona come **pre-stagione**: le sue valutazioni vengono archiviate e azzerate a quel wipe, così la prima vera stagione fa partire tutti da 1500 con 10 piazzamenti, e la pre-stagione non paga nulla. Circa 20 minuti prima di un wipe non parte nessuna nuova partita classificata, e quelle in corso finiscono.

A fine stagione, in un solo passaggio:

1. ogni pilota che ha giocato viene **archiviato** con valutazione, posto e rango;
2. ogni pilota che ha finito i piazzamenti riceve **un premio, in base al miglior rango che detiene in una delle due code**: crediti che crescono con il livello, un contenitore di bottino da Cataclysite e Quorvium e, per Leviathan, un titolo. Gli importi li fissa lo staff e ogni tipo ha un tetto per stagione. Un pilota bandito o escluso dall’Arena non riceve nulla;
3. ogni valutazione **torna a metà strada verso 1500**, l’incertezza viene alzata e un pilota che aveva finito i piazzamenti ne gioca **5** nuovi.

Ciò che la stagione ti ha dato è nel tuo Rapporto di stagione ([Stagioni e ricompense](/wiki/03-Mechanics/Seasons-and-Rewards.md#arena-seasons)). I tuoi equipaggiamenti sopravvivono al wipe, la tua valutazione no ([Equipaggiamenti](/wiki/03-Mechanics/Loadouts.md#after-a-wipe)).

## Il cambio di classifica {#the-ranking-switch}

Con il cambio attivo, **la valutazione dell’Arena è l’unica classifica PvP.**

- **L’Albo d’oro diventa un archivio.** L’ultima classifica dei punti uccisione viene conservata com’era, con l’etichetta **Punti PvP (archivio)** nella pagina delle Classifiche, nel tuo profilo e nella pagina delle Statistiche. I punti non cambiano più.
- **Le uccisioni PvP nel mondo aperto non danno punti classifica.** Un’uccisione conta ancora nelle tue statistiche di uccisioni e nei tuoi traguardi, e le regole sulle uccisioni ripetute valgono ancora, ma non aggiunge nulla a nessuna classifica.
- **Il punteggio PvP di un clan è il suo punteggio dei tornei**, calcolato solo dagli eventi di clan ([Clan](/wiki/03-Mechanics/Clans.md#clan-score-from-tournaments)).
- **Veterani.** I piloti nella top 100 della classifica archiviata di un mondo ricevono il titolo **Veterano**, una sola volta.
- **Le valutazioni dell’Arena non partono dai vecchi punti uccisione**: misurano il farming, non l’abilità.

Tre traguardi appartengono all’Arena: **Debutto nell’Arena** (vinci una prima partita), **Scalatore della classifica** (vinci 10 partite Competitive) e **Ultimi quattro** (finisci tra i primi quattro posti di un torneo con più di quattro iscritti) ([Traguardi](/wiki/03-Mechanics/Achievements.md)).
