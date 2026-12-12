<!-- wiki-i18n source: 2aa05cb06886fabf -->
<!-- wiki-i18n title: Davidski -->
# Davidski

Davidski è un mercante che vola. È una nave NPC pacifica che esce una volta al giorno, a un’ora che nessuno annuncia, e pattuglia un [settore pericoloso](/wiki/01-General/Danger-Sectors.md) alla volta, ha il miglior equipaggiamento del gioco e vende ogni oggetto che l’[asta](/wiki/03-Mechanics/Auction.md) elenca, con scorte infinite, a molte volte il prezzo del Negozio. Non appartiene a nessuna corporazione, non compare in nessuna classifica e non spara mai per primo. Compri da lui all’asta, e puoi combatterlo nello spazio.

## Dove si trova {#where-he-is}

- **Una volta al giorno, senza annuncio**: in ogni [mondo](/wiki/03-Mechanics/Wipe-Timeline.md#worlds-alpha-beta-and-gamma) esce una volta per giorno UTC, in un momento tra le 00:00 e le 20:00 UTC che è diverso in ogni mondo e ogni giorno. Nessuno viene avvisato: né in chat, né nel registro di gioco, né con un avviso. Vola finché non viene distrutto o il giorno finisce.
- **Un settore pericoloso al giorno**: vola su `DS-1`, `DS-2` e `DS-3` a turno, uno al giorno, e in ogni mondo la sua nave è sullo stesso settore.
- **Come trovarlo**: guardando. Lo vedono solo i piloti nel settore in cui vola: il suo nome è dorato, con un negozio davanti, e la minimappa lo disegna come un punto dorato dentro un anello. La mappa galattica non lo mostra. I dettagli di una sua riga nell’asta dicono solo se oggi è fuori: **Vola oggi**, **Oggi non è uscito** o **Distrutto oggi**. Non dicono mai dove né quando.
- **A fine giornata** se ne va quando nessuno lo colpisce da un minuto. Uno scontro non viene mai interrotto dalla mezzanotte: dopo 15 minuti se ne va, qualunque cosa succeda. Il Davidski del giorno dopo esce nel momento del giorno dopo, sul settore successivo.
- **Dopo un reset** la sua nave viene rifatta, ma il suo giorno viene ricordato: se era fuori e non era stato distrutto, è di nuovo lì subito; se era stato distrutto, resta via fino al giorno dopo.

## La sua nave {#his-ship}

Una **Ironclad TITANIC** dipinta d’oro, della grandezza propria della TITANIC, con il meglio di ogni tipo di componente, forgiato ad Ascendente:

| Cosa | Oggetto |
|---|---|
| Laser | 10 Helios Beam, ciascuno con un Damage Amp IV, un Crit Amp IV e un Penetration Amp IV |
| Scudi e motori | 11 Heavy Shield Core e 4 Adaptive Core, ciascuno con Capacity e Absorption Shield Cell IV oppure Impulse e Momentum Thruster IV |
| Extra | un Repair Drone IV, una Auto-Repair CPU e una Base CPU II |
| Scafo | 15 Hull Plating III |

Con la forza di Alpha ha **{{guide:vitals.hull@Davidski}} di scafo**, **{{guide:vitals.shield@Davidski}} di scudo** (si ricarica di {{guide:vitals.shieldRecharge@Davidski}} al secondo dopo 15 secondi senza colpi), assorbimento del {{guide:vitals.absorbance@Davidski}}, velocità {{guide:vitals.speed@Davidski}}, portata 945 e una salva di **{{guide:vitals.dps@Davidski}} al secondo**. Beta ha 1,5 volte quei valori e Gamma 2 volte, come ogni alieno.

## Combatterlo {#fighting-him}

- **È pacifico.** Segue la sua rotta e non attacca nessuno. Un pilota dentro un anello sicuro, o uno occultato, non è un bersaglio per lui.
- **Risponde al fuoco.** Chi lo colpisce diventa il suo bersaglio: vola verso il primo dei suoi aggressori che riesce a raggiungere, spara la sua salva e lascia perdere dieci secondi dopo l’ultimo colpo subito. Lasciato in pace per un minuto e mezzo, è di nuovo integro (il suo scudo si ricarica dopo 15 secondi, il suo scafo si ripara del 2% al secondo a partire da 30 secondi dopo l’ultimo colpo).
- **Sparargli di proposito.** Un doppio clic non apre il fuoco su di lui, come sulla nave di un pilota di corporazione: selezionalo, poi usa il tasto di attacco o uno slot munizioni.
- **I piloti di corporazione ne restano fuori**: come ogni nave di sciame, non è affar loro.
- **Durante l’Evento invernale è Santa Davidski.** La sua nave è rossa con finiture bianche e quattro renne volano con lui. Non attaccano nessuno finché non viene colpito lui o una di loro; allora tutte e quattro vanno contro il pilota che ha colpito per primo. Non pagano nulla e non lasciano bottino, e la paga e i limiti dello stesso Davidski non cambiano. Un pilota da solo non può vincere questo scontro: portate un equipaggio.

### Distrutto {#destroyed}

Paga come un boss, in base al danno inflitto da ogni pilota (una quota sotto il 5% del danno non vale nulla, come per ogni boss di sciame) e lascia una [cassa di carico](/wiki/03-Mechanics/Cargo.md) per il pilota che ha inflitto di più:

| | Alpha | Beta | Gamma |
|---|---:|---:|---:|
| Crediti | {{guide:spoils.pay.credits@Davidski}} | {{guide:spoils.pay.credits*2@Davidski}} | {{guide:spoils.pay.credits*3@Davidski}} |
| Thulium | {{guide:spoils.pay.thulium@Davidski}} | {{guide:spoils.pay.thulium*2@Davidski}} | {{guide:spoils.pay.thulium*3@Davidski}} |
| Esperienza | {{guide:spoils.pay.experience@Davidski}} | {{guide:spoils.pay.experience*2@Davidski}} | {{guide:spoils.pay.experience*3@Davidski}} |
| Onore | {{guide:spoils.pay.honor@Davidski}} | {{guide:spoils.pay.honor*2@Davidski}} | {{guide:spoils.pay.honor*3@Davidski}} |

| La sua cassa |
|---|
| {{guide:spoils.box@Davidski}} |

Una distruzione **non dà punti PvE** alla tua classifica (lui è fuori da tutte le classifiche, vedi sotto); l’esperienza che paga conta come qualsiasi altra esperienza, e la distruzione è contata con il nome Davidski nelle tue statistiche di distruzioni.

- **Viene distrutto al massimo una volta al giorno.** Dopo la sua morte resta via fino al giorno UTC successivo, quando esce di nuovo nel momento di quel giorno, con lo scafo integro. Nessuno viene avvisato che è caduto; i piloti che l’hanno combattuto vedono il proprio pagamento.
- **Paga a un pilota due distruzioni al giorno e a un mondo otto** (UTC). Con un Davidski al giorno per mondo questi limiti contano di rado; oltre, vieni avvisato e non ricevi nulla per la distruzione.

## Comprare da lui {#buying-from-him}

Le sue scorte sono nell’elenco del **Mercato** dell’asta, dopo le inserzioni dei piloti: una riga per ciascuno degli 84 tipi che l’asta elenca, in crediti e in Thulium (168 righe), con il prezzo di un lotto, con il suo nome in oro, un distintivo **NPC** e un segno di infinito per la quantità e il tempo rimasto. La ricerca, le categorie e i filtri di incantamento e di valuta del Mercato restringono le sue righe come qualsiasi inserzione (i suoi oggetti sono Standard), e ogni ordinamento dell’elenco le mette dopo l’ultima inserzione di un pilota (per prezzo vanno, tra loro, dalla più economica alla più cara). Scegline una per vedere i dettagli e **Compra: …**; l’acquisto va a lui, non a un pilota. I prezzi:

- **100 volte il prezzo del Negozio in crediti e 40 volte in Thulium** per gli oggetti che il Negozio vende; un prezzo del Negozio in una valuta vale nell’altra a 200 crediti per Thulium. Un Repair Drone I (5.000 crediti al Negozio) costa 500.000 crediti o 1.000 Thulium, un Quantum Laser I 800.000 crediti o 1.600 Thulium, i razzi da 50.000 a 100.000 crediti l’uno. I due prezzi non valgono uguale: a 200 crediti per Thulium, 1.000 Thulium sarebbero solo 200.000 crediti.
- **L’equipaggiamento che il Negozio non vende è la sua ultima spiaggia: 200 volte il valore di riferimento in crediti e 80 volte in Thulium**, almeno 50 volte quanto costa la via più economica per ottenerlo (crearlo da te, o il prezzo di un altro pilota). Un Quantum Laser III costa 84.966.000 crediti o 169.932 Thulium, un Helios Beam 682.192.400 crediti o 1.364.388 Thulium e un Hull Plating III 1.271.074.400 crediti o 2.542.152 Thulium. Queste righe portano un piccolo distintivo **Ultima spiaggia**, come le risorse rare qui sotto.
- **Le risorse rare usate nella creazione costano ancora 1.000 volte tanto**, in entrambe le valute: le risorse che le ricette richiedono come ingredienti (Ship Fragment, Cataclysite, Power Core, Quorvium, Daraxium, Nyxite, Reinforced Hull Plate, Velkonite Reinforced Plate, Orvium Reinforced Plate e Dark Matter) e l’Experimental Fusion Core. Un Power Core costa 20.000.000 crediti o 40.000 Thulium, un lotto da dieci Quorvium 16.000.000 crediti o 32.000 Thulium, un Experimental Fusion Core 44.000.000 crediti o 88.000 Thulium, una Velkonite Reinforced Plate 1.491.000.000 crediti o 2.982.000 Thulium e una Orvium Reinforced Plate 4.558.200.000 crediti o 9.118.000 Thulium. Tutto il resto che il Negozio vende resta ai prezzi della prima riga (le altre munizioni, i razzi, l’equipaggiamento di primo livello). Se punti il prezzo di una risorsa rara, una nota lo dice.
- **Le sue scorte non finiscono mai.** Un acquisto prende fino a 1.000 lotti (25 pezzi di un oggetto che non è una pila), e un razzo si porta fino alla sua pila come ovunque.
- **Nessun limite giornaliero.** Il limite giornaliero d’acquisto dell’asta e il limite tra due piloti valgono per piloti che comprano da piloti; lui non è nessuno e nulla passa a nessuno. Non ci sono né imposta né deposito: ciò che paghi sparisce dal gioco.
- **Ciò che ottieni è un oggetto semplice**: non [vendibile](/wiki/03-Mechanics/Auction.md#marketable-items), quindi non può essere messo in vendita per un altro pilota.
- **Valgono le regole dell’asta**: livello 5, la pausa, un divieto e i giorni di chiusura dell’asta. Le sue righe sono le stesse, che stia volando o no, e non c’è nulla da annullare o su cui fare offerte.

## Classifiche {#rankings}

Non compare in **nessuna classifica**. L’**Albo d’oro** della pagina Classifiche elenca solo piloti, in entrambe le tabelle (PvE e PvP) di ogni mondo, e la posizione sul profilo di un pilota conta solo piloti.

- **Un suo abbattimento non vale nessun punto PvE.** L’elenco accanto ai punti PvE nella pagina Classifiche non lo mostra, e la tabella dei [Gradi](/wiki/03-Mechanics/Ranks.md) non ha nessuna riga per lui. L’esperienza che paga un abbattimento conta come qualsiasi altra esperienza, quindi il tuo livello, e i punti che ne derivano, salgono come dopo qualsiasi abbattimento.
- **Non ha né una riga né un profilo.** Non ha un account e non toglie il posto a nessun pilota: le tabelle e le posizioni nei profili sono le stesse che se non esistesse.
- **Non appartiene a nessuna corporazione**, quindi non è su nessuna scala di corporazione dei [gradi](/wiki/03-Mechanics/Ranks.md) e non può portare la corona.
