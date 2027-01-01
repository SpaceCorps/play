<!-- wiki-i18n source: 2f87816823bffe40 -->
<!-- wiki-i18n title: Dungeon -->
# Dungeon {#dungeons}

<!-- wiki-search: dungeon; dungeons; gate; gates; clan gate; clan gates; clan dungeon; summon; warlord; gate warlord; boss; maze; loot zone; chest; card; vote; stage; instance; gate delta; gate epsilon; gate zeta; gate eta; gate theta; gate iota; gate goombah; gate pirate; gate crystalys; portal; clan portal; join; clan gate alerts; clan dungeon window; clan dungeon alerts; dungeon goombah; dungeon pirate; dungeon crystalys; dungeon warlord; 75 percent; three quarters; start room; fog; guards; locked room; boss room; booster; boosters; swarm assist; focus most wanted; zone of chaos; rocket barrage; porta; porte; signore della guerra; labirinto; fase; zona del bottino; carta; portale; portale del clan; booster; nebbia; guardiani; sala di partenza; sala chiusa; supporto dello sciame; zona del caos; avvisi porta del clan; dungeon del clan; avvisi dungeon del clan; tre quarti; 75 per cento; radiation donut; donut; ciambella di radiazione -->

Un **dungeon** è un labirinto chiuso con un **Signore della guerra** in fondo (prima della 0.5.2 il gioco lo chiamava porta). Un Co-leader o il Leader di un [clan](/wiki/03-Mechanics/Clans.md) ne apre uno e lo paga con la banca del clan, e i membri del clan ci volano dentro insieme come un unico [gruppo](/wiki/03-Mechanics/Groups.md). Si fanno strada tra gli alieni del labirinto, aprono zone del bottino per scegliere una carta da ciascuna e abbattono il Signore della guerra. Tutti volano come un unico gruppo, e un gruppo non è risparmiato dal danno ad area di un razzo: l’esplosione di un Ember, di uno Scatter o di una N.U.K.E. e la zona di radiazione che lascia una N.U.K.E. danneggiano te e i membri del tuo gruppo per metà di ciò che fanno a un’altra nave. Fai quindi attenzione a dove spari (vedi [Gruppi](/wiki/03-Mechanics/Groups.md#rules-of-engagement)). Ogni pilota che ha preso parte allo scontro viene pagato quando il Signore della guerra cade, entro i limiti più sotto. I dungeon si trovano nella scheda **Dungeon** della pagina del clan.

Un dungeon è uno scontro solo contro gli alieni: dentro nessuno può attaccare un compagno di clan né nessun altro. Gli alieni pagano quando cadono, come gli alieni del gioco su cui sono modellati ([cosa pagano gli alieni](#what-the-aliens-pay)). Il completamento è del Signore della guerra, quindi l’unico modo per essere pagati per esso è essere nello scontro quando cade.

Un dungeon non è una [porta solo](/wiki/03-Mechanics/Solo-Gates.md). Una porta solo è un’arena in cui voli solo tu, aperta con pezzi che trovi con il Materializzatore di energia; i due hanno regole, pagamenti e limiti separati.

## In breve {#at-a-glance}

<!-- dungeons-glance:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **Apre**: Dal giorno 1 della stagione
- **Chi apre un dungeon**: Un co-leader o il leader, che paga il prezzo con la banca del clan
- **Gruppo**: Da 3 a 10 membri del clan, in un solo gruppo
- **Dungeon al giorno**: 6 per clan in un giorno UTC, una sola aperta alla volta
- **Dungeon contemporanei**: 6 in un mondo
- **Mappe**: Gate Delta, Gate Epsilon, Gate Zeta, Gate Eta, Gate Theta, Gate Iota
- **Labirinti**: 8; uno viene scelto all’apertura di un dungeon
- **Stanza del boss**: Si apre quando 75% dei Crystalys e dei loro Twin è distrutto, arrotondato per eccesso, e ogni zona del bottino è conquistata
- **Raduno**: 10 min per radunarsi e avviare. Un dungeon che nessuno avvia si chiude, e il suo prezzo torna alla banca del clan
- **Limite di tempo**: Fase 1: 95 min, Fase 2: 130 min, Fase 3: 165 min, Dungeon corrotto: 200 min dall’avvio. Quando scade, il dungeon fallisce e il completamento non paga nulla
- **Lasciata vuota**: Un dungeon con nessuno all’interno per 3 min fallisce
- **Dopo la caduta del Signore della guerra**: Il dungeon resta aperto per 2 min, per i piloti all’interno
- **Tornare dentro**: Un pilota che è uscito o è stato distrutto può rientrare in volo tutte le volte che vuole, con almeno 20 s tra un rientro e l’altro

<!-- dungeons-glance:end -->

## Come si svolge una partita {#how-a-run-goes}

1. **Convoca.** Nella scheda Dungeon un [Co-leader o il Leader](/wiki/03-Mechanics/Clans.md#hierarchy-roles) sceglie una fase e preme **Convoca**. Il prezzo esce dalla [banca del clan](/wiki/03-Mechanics/Clans.md#clan-economy-taxation), e il dungeon prende una delle mappe elencate sopra. Un dungeon che nessuno avvia si chiude, e il prezzo torna alla banca.
2. **Entra.** I membri del clan premono **Entra** nella finestra del Clan mentre sono in volo, saltano attraverso il portale del clan o premono **Unisciti** sulla scheda di avviso (vedi Entrare). Tutti atterrano nella sala di partenza, e i piloti all’interno sono il gruppo del dungeon.
3. **Avvia.** La sala di partenza è una piccola sala a un’estremità del labirinto, e il suo portello resta chiuso mentre il dungeon si riunisce. Dentro non ci sono alieni, quindi si può aspettare in sicurezza. Il dungeon **parte da solo** quando ogni pilota che aspetta è dentro e il gruppo è abbastanza grande. Aspetta i membri del clan che sono online, non assenti e nel gruppo di un pilota che è entrato, e parte subito quando il gruppo è pieno. Il pilota che ha aperto il dungeon, o un ufficiale, può premere **Avvia** per cominciare prima con i piloti che sono dentro, se sono abbastanza. Un pilota che se ne va non viene più aspettato, e nemmeno uno che non è ancora entrato e ha lasciato il gruppo o è andato offline. Quando il dungeon parte, il portello si apre per sempre, e dopo possono tornare solo i piloti che erano già dentro.
4. **Aprirsi la strada nel labirinto.** Si entra a un’estremità del labirinto e il Signore della guerra aspetta all’altra, in una sala chiusa. Il labirinto è buio: si vede solo ciò che il gruppo ha esplorato e ciò che è vicino alle sue navi. Gli alieni aspettano in branchi nei corridoi, e un branco esce nel momento in cui un pilota vola nel tratto di corridoio dove aspetta, poi dà la caccia al gruppo attraverso il labirinto.
5. **Aprire le zone del bottino.** Degli anelli nel labirinto segnano le zone. Tienine una e il gruppo vota una carta, che viene pagata insieme alla paga del Signore della guerra. Il portello della sala del Signore della guerra si apre solo quando ogni zona è conquistata.
6. **Sbloccare la sala del boss.** Distruggi tre quarti dei Crystalys e dei loro Twin del labirinto e conquista ogni zona del bottino, e il portello della sala del Signore della guerra si apre. Fino ad allora il Signore della guerra non può essere ferito. Gli altri alieni restano dove sono, e puoi distruggere anche loro.
7. **Sconfiggere il Signore della guerra.** Rompi il suo scudo e il suo scafo, e rispondi alle sue abilità. Quando cade, il dungeon è completato.
8. **Essere pagati.** La paga arriva nel momento in cui il Signore della guerra cade. Il dungeon resta aperto ancora un po’ per i piloti all’interno, poi si chiude.

## Entrare {#entering}

Per entrare in un dungeon ti serve una **nave in volo**, quindi premi **Gioca** prima e poi apri la finestra del Clan, e un [gruppo](/wiki/03-Mechanics/Groups.md) con abbastanza membri del clan. Ti serve anche il **livello** richiesto dalla fase, e non puoi essere già dentro un altro dungeon. Il gruppo di un dungeon ha un limite di dimensione: quando è pieno, nessun altro può entrare.

Un Co-leader o il Leader apre un dungeon, uno alla volta per il clan, e solo fino al numero di dungeon al giorno. La banca del clan deve avere il prezzo. Un clan può aprire una fase solo dopo aver completato quella precedente.

Dentro un dungeon non puoi cambiare mondo, e la Jump CPU e la Base CPU non funzionano. Il pulsante **Esci** nella finestra Dungeon del clan ti porta fuori. Prima chiede conferma, a meno che il Signore della guerra non sia già caduto: allora esci subito. Un pilota che se n’è andato, o che è stato distrutto, può rientrare; l’elenco sotto **In breve** dice quante volte e quanto deve aspettare tra un rientro e l’altro.

### Il portale del clan e l’avviso {#the-clan-portal-and-the-call}

Quando un dungeon viene aperto, il clan riceve per essa un **portale** sulla mappa di casa di ogni corporazione (`M-1`, `T-1` e `G-1`), un po’ fuori dalla zona sicura della stazione. Solo i piloti del clan lo vedono: per tutti gli altri non c’è. Non ha una zona sicura propria. Vola fino a lui e salta come a ogni altro portale, e ti porta nel dungeon con le regole di **Entra**: una nave in volo, un gruppo con abbastanza membri del clan, il livello della fase e posto nel gruppo. Quando il dungeon è partito, possono usarlo solo i piloti che erano già dentro. Il portale sparisce quando il dungeon è finito.

Mentre il dungeon del tuo clan si sta riunendo e tu voli altrove, ti arriva un **avviso**: una scheda in alto nella schermata di volo, con un suono. Dice chi ha aperto il dungeon, quanti piloti ci sono dentro e per quanto tempo il dungeon resta aperto. **Unisciti** ti porta dentro, come **Entra** nella scheda Dungeon, e quando esci dal dungeon la tua nave torna dov’era. Unisciti è disattivato finché il tuo gruppo è troppo piccolo. **Non ora** nasconde la scheda per quel dungeon. Se il tuo gruppo è già dentro e il dungeon ti aspetta, la scheda lo dice. La scheda arriva ai piloti del clan che sono in volo (non a quelli attraccati a una stazione) e che hanno il livello richiesto dalla fase. Puoi disattivare la scheda e il suo suono con **Avvisi dungeon del clan** in Impostazioni › Generali › Gruppi.

### La finestra Dungeon del clan {#the-clan-dungeon-window}

Dentro un dungeon la partita ha una finestra tutta sua, **Dungeon del clan**. Mostra il tempo trascorso e quello che resta, quanti alieni volano e quanti sono stati distrutti, che cosa deve fare ora il gruppo (esplorare il labirinto, tenere una zona, trovare il boss, distruggere tre quarti dei Crystalys e dei loro Twin e conquistare ogni zona del bottino, sconfiggere il Signore della guerra), la barra di tenuta mentre sei in una zona, l’abilità del Signore della guerra con il suo conto alla rovescia e il pulsante **Esci**. È una finestra come le altre: trascinala dalla barra del titolo e chiudila con la luce rossa nel suo angolo. Si apre da sola quando entri in un dungeon, una volta per ogni dungeon: se la chiudi, resta chiusa fino al dungeon successivo. La barra degli strumenti ha un pulsante **Dungeon del clan** per esso finché sei in un dungeon. Mentre la finestra è chiusa, un’abilità del Signore della guerra che sta per iniziare o è in corso compare come una striscia di una riga con il suo nome e il conto alla rovescia. Fai clic sulla striscia per riaprire la finestra. Finché una votazione per la ricompensa o una scelta di booster è aperta e la sua finestra è chiusa, la finestra Dungeon del clan ha una riga per essa, con il suo conto alla rovescia e un pulsante **Scegli** che la riapre.

## Le fasi {#the-stages}

Un dungeon ha una fase, e la fase è la sua difficoltà. Una fase più alta ha alieni più resistenti che colpiscono più forte, e paga di più. I moltiplicatori della tabella sono quelli degli alieni. Il danno indica i loro laser e razzi. Il Signore della guerra non segue la tabella: ha numeri suoi per ogni fase, più in basso. La tabella dice anche quanti alieni manda una fase rispetto alla prima. Il **prezzo** viene prelevato dalla banca del clan quando il dungeon viene aperto.

<!-- dungeons-stages:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Fase | Richiede | Scafo e scudo degli alieni | Numero di alieni | Danno degli alieni | Prezzo del dungeon (crediti, dalla banca del clan) |
| :--- | :--- | ---: | ---: | ---: | ---: |
| **Fase 1** | Dal livello 6 | ×1 | ×1 | ×1 | 500.000 |
| **Fase 2** | Dal livello 7 | ×1,5 | ×1 | ×1,5 | 1.000.000 |
| **Fase 3** | Dal livello 8 | ×2 | ×1 | ×2 | 2.000.000 |
| **Dungeon corrotto** | Dal livello 9 | ×2,5 | ×1 | ×4 | 4.000.000 |

<!-- dungeons-stages:end -->

## Il labirinto {#the-maze}

Ogni dungeon è un labirinto chiuso su una mappa a sé, una delle mappe dell’elenco qui sopra, e il labirinto è uno di diversi schemi. Il labirinto riempie tutta la mappa, da un bordo all’altro: una griglia di sale e corridoi con pareti piene. Le navi non possono attraversare una parete, e una parete blocca i colpi, quindi è una copertura. Un meteorite cade dall’alto, e una parete non lo ferma.

**Sale e portelli.** La sala di partenza, dove atterri, e la sala del Signore della guerra, all’estremità opposta, hanno ciascuna un portello. Un portello chiuso è un muro per navi, colpi e alieni allo stesso modo. Il portello di partenza si apre quando il dungeon parte. Quello del Signore della guerra resta bloccato finché tre quarti dei Crystalys e dei loro Twin non sono distrutti e ogni zona del bottino non è conquistata (vedi [La sala chiusa](#the-locked-room)). Tra i due, il labirinto ha una sala del bottino per ogni zona del bottino.

**Nebbia.** Il labirinto è buio. In volo vedi le sue pareti e i suoi alieni solo dove è stato il gruppo, e per un breve tratto attorno a ogni nave del gruppo. Una sala conta come esplorata appena uno di voi è dentro. La minimappa funziona allo stesso modo: è una mappa dell’intero piano che si riempie man mano che il gruppo lo esplora, con l’ingresso, il portello del Signore della guerra, le zone che avete trovato e il Signore della guerra una volta trovato. I piloti del tuo gruppo sono sempre mostrati.

## Gli alieni {#the-aliens}

Quattro tipi di alieni custodiscono il labirinto. Aspettano in branchi nei corridoi, mai in una sala, e un branco esce nel momento in cui un pilota vola nel tratto di corridoio dove aspetta. Dove nessun pilota è stato non c’è nulla sulla mappa, quindi nessun branco sta dietro i muri, in fondo al labirinto, prima che tu arrivi. Un branco non aspetta posto: è sulla mappa in quello stesso momento, per quanti alieni siano già fuori. Un tratto di corridoio ospita un solo branco, quindi nel tratto in cui voli incontri un branco e non la somma di più branchi (un gruppo di dieci ha più branchi che tratti, e lì un tratto ne ospita due, che escono entrambi). Un branco che è fuori non ti aspetta: dà la caccia al gruppo attraverso il labirinto, e un branco che perde tutti torna dove è uscito e si cura. Un branco esce una volta sola: quello che distruggi non torna, e quello da cui voli via resta sulla mappa. Le ondate delle zone del bottino sono diverse: il dungeon tiene in aria solo un certo numero di alieni alla volta, e quel numero cresce con la dimensione del gruppo, quindi un’ondata che lo supererebbe aspetta posto, e un branco che distruggi fa entrare l’ondata successiva. Un gruppo più grande incontra più alieni, in proporzione, uno più piccolo meno, e un tipo di alieno non scende mai sotto uno.

<!-- dungeons-population:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Alieni, per un gruppo di 5 | Fase 1 | Fase 2 | Fase 3 | Dungeon corrotto |
| :--- | ---: | ---: | ---: | ---: |
| Dungeon Goombah | 156 | 156 | 156 | 156 |
| Dungeon Pirate | 34 | 34 | 34 | 34 |
| Dungeon Crystalys | 34 | 34 | 34 | 34 |
| Dungeon Crystalys Twin | 11 | 11 | 11 | 11 |
| Insieme | 235 | 235 | 235 | 235 |
| Per aprire la stanza del boss | 34 | 34 | 34 | 34 |
| L’ondata di una zona del bottino | 12 × Dungeon Goombah e 1 × Dungeon Crystalys | 12 × Dungeon Goombah e 1 × Dungeon Crystalys | 12 × Dungeon Goombah e 1 × Dungeon Crystalys | 12 × Dungeon Goombah e 1 × Dungeon Crystalys |

- **L’ondata di una zona del bottino aspetta posto**: Quando ci sono 10 vivi per ogni pilota del gruppo, o 70 in tutto

<!-- dungeons-population:end -->

Un tipo alla volta. Scafo e scudo sono i valori usuali moltiplicati per il fattore della fase della colonna.

<!-- dungeons-enemies:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

### Dungeon Goombah

- **Ha l’aspetto di**: Goombah
- **Vola in branchi da**: 6
- **Ricompensa e bottino come**: Goombah

|  | Fase 1 | Fase 2 | Fase 3 | Dungeon corrotto |
| :--- | ---: | ---: | ---: | ---: |
| Scafo | {{guide:vitals.hull@Dungeon Goombah}} | {{guide:vitals.hull*1.5@Dungeon Goombah}} | {{guide:vitals.hull*2@Dungeon Goombah}} | {{guide:vitals.hull*2.5@Dungeon Goombah}} |
| Scudo | {{guide:vitals.shield@Dungeon Goombah}} | {{guide:vitals.shield*1.5@Dungeon Goombah}} | {{guide:vitals.shield*2@Dungeon Goombah}} | {{guide:vitals.shield*2.5@Dungeon Goombah}} |
| Danno dei laser (una raffica al secondo) | {{guide:vitals.dps@Dungeon Goombah}} | {{guide:vitals.dps*1.5@Dungeon Goombah}} | {{guide:vitals.dps*2@Dungeon Goombah}} | {{guide:vitals.dps*4@Dungeon Goombah}} |
| Velocità | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} |
| Portata dei laser | 800 | 800 | 800 | 800 |
| Raggio di aggressione | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} |
| Ricompensa e bottino, multiplo dell’originale | ×1 | ×1,5 | ×2 | ×2,5 |
| Crediti per distruzione | {{guide:spoils.pay.credits@Goombah#1}} | {{guide:spoils.pay.credits*1.5@Goombah#1}} | {{guide:spoils.pay.credits*2@Goombah#1}} | {{guide:spoils.pay.credits*2.5@Goombah#1}} |
| Thulium per distruzione | {{guide:spoils.pay.thulium@Goombah#1}} | {{guide:spoils.pay.thulium*1.5@Goombah#1}} | {{guide:spoils.pay.thulium*2@Goombah#1}} | {{guide:spoils.pay.thulium*2.5@Goombah#1}} |
| Esperienza per distruzione | {{guide:spoils.pay.experience@Goombah#1}} | {{guide:spoils.pay.experience*1.5@Goombah#1}} | {{guide:spoils.pay.experience*2@Goombah#1}} | {{guide:spoils.pay.experience*2.5@Goombah#1}} |
| Onore per distruzione | {{guide:spoils.pay.honor@Goombah#1}} | {{guide:spoils.pay.honor*1.5@Goombah#1}} | {{guide:spoils.pay.honor*2@Goombah#1}} | {{guide:spoils.pay.honor*2.5@Goombah#1}} |

### Dungeon Pirate

- **Ha l’aspetto di**: Pirate Boss
- **Vola in branchi da**: 2
- **Ricompensa e bottino come**: Pirate Boss
- **Razzo**: Un razzo diritto ogni 5 s, gittata 1.100 unità

|  | Fase 1 | Fase 2 | Fase 3 | Dungeon corrotto |
| :--- | ---: | ---: | ---: | ---: |
| Scafo | {{guide:vitals.hull@Dungeon Pirate}} | {{guide:vitals.hull*1.5@Dungeon Pirate}} | {{guide:vitals.hull*2@Dungeon Pirate}} | {{guide:vitals.hull*2.5@Dungeon Pirate}} |
| Scudo | {{guide:vitals.shield@Dungeon Pirate}} | {{guide:vitals.shield*1.5@Dungeon Pirate}} | {{guide:vitals.shield*2@Dungeon Pirate}} | {{guide:vitals.shield*2.5@Dungeon Pirate}} |
| Danno dei laser (una raffica al secondo) | {{guide:vitals.dps@Dungeon Pirate}} | {{guide:vitals.dps*1.5@Dungeon Pirate}} | {{guide:vitals.dps*2@Dungeon Pirate}} | {{guide:vitals.dps*4@Dungeon Pirate}} |
| Danno dei razzi | {{guide:behaviour.ability:rocket.damage@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*1.5@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*2@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*4@Dungeon Pirate}} |
| Velocità | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} |
| Portata dei laser | 700 | 700 | 700 | 700 |
| Raggio di aggressione | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} |
| Ricompensa e bottino, multiplo dell’originale | ×1 | ×1,5 | ×2 | ×2,5 |
| Crediti per distruzione | {{guide:spoils.pay.credits@Pirate Boss#1}} | {{guide:spoils.pay.credits*1.5@Pirate Boss#1}} | {{guide:spoils.pay.credits*2@Pirate Boss#1}} | {{guide:spoils.pay.credits*2.5@Pirate Boss#1}} |
| Thulium per distruzione | {{guide:spoils.pay.thulium@Pirate Boss#1}} | {{guide:spoils.pay.thulium*1.5@Pirate Boss#1}} | {{guide:spoils.pay.thulium*2@Pirate Boss#1}} | {{guide:spoils.pay.thulium*2.5@Pirate Boss#1}} |
| Esperienza per distruzione | {{guide:spoils.pay.experience@Pirate Boss#1}} | {{guide:spoils.pay.experience*1.5@Pirate Boss#1}} | {{guide:spoils.pay.experience*2@Pirate Boss#1}} | {{guide:spoils.pay.experience*2.5@Pirate Boss#1}} |
| Onore per distruzione | {{guide:spoils.pay.honor@Pirate Boss#1}} | {{guide:spoils.pay.honor*1.5@Pirate Boss#1}} | {{guide:spoils.pay.honor*2@Pirate Boss#1}} | {{guide:spoils.pay.honor*2.5@Pirate Boss#1}} |

### Dungeon Crystalys

- **Ha l’aspetto di**: Crystalys
- **Vola in branchi da**: 2
- **Ricompensa e bottino come**: Crystalys

|  | Fase 1 | Fase 2 | Fase 3 | Dungeon corrotto |
| :--- | ---: | ---: | ---: | ---: |
| Scafo | {{guide:vitals.hull@Dungeon Crystalys}} | {{guide:vitals.hull*1.5@Dungeon Crystalys}} | {{guide:vitals.hull*2@Dungeon Crystalys}} | {{guide:vitals.hull*2.5@Dungeon Crystalys}} |
| Scudo | {{guide:vitals.shield@Dungeon Crystalys}} | {{guide:vitals.shield*1.5@Dungeon Crystalys}} | {{guide:vitals.shield*2@Dungeon Crystalys}} | {{guide:vitals.shield*2.5@Dungeon Crystalys}} |
| Danno dei laser (una raffica al secondo) | {{guide:vitals.dps@Dungeon Crystalys}} | {{guide:vitals.dps*1.5@Dungeon Crystalys}} | {{guide:vitals.dps*2@Dungeon Crystalys}} | {{guide:vitals.dps*4@Dungeon Crystalys}} |
| Velocità | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} |
| Portata dei laser | 900 | 900 | 900 | 900 |
| Raggio di aggressione | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} |
| Ricompensa e bottino, multiplo dell’originale | ×1 | ×1,5 | ×2 | ×2,5 |
| Crediti per distruzione | {{guide:spoils.pay.credits@Crystalys#1}} | {{guide:spoils.pay.credits*1.5@Crystalys#1}} | {{guide:spoils.pay.credits*2@Crystalys#1}} | {{guide:spoils.pay.credits*2.5@Crystalys#1}} |
| Thulium per distruzione | {{guide:spoils.pay.thulium@Crystalys#1}} | {{guide:spoils.pay.thulium*1.5@Crystalys#1}} | {{guide:spoils.pay.thulium*2@Crystalys#1}} | {{guide:spoils.pay.thulium*2.5@Crystalys#1}} |
| Esperienza per distruzione | {{guide:spoils.pay.experience@Crystalys#1}} | {{guide:spoils.pay.experience*1.5@Crystalys#1}} | {{guide:spoils.pay.experience*2@Crystalys#1}} | {{guide:spoils.pay.experience*2.5@Crystalys#1}} |
| Onore per distruzione | {{guide:spoils.pay.honor@Crystalys#1}} | {{guide:spoils.pay.honor*1.5@Crystalys#1}} | {{guide:spoils.pay.honor*2@Crystalys#1}} | {{guide:spoils.pay.honor*2.5@Crystalys#1}} |

### Dungeon Crystalys Twin

- **Ha l’aspetto di**: Crystalys, 1,4 volte più grande
- **Vola in branchi da**: 1
- **Ricompensa e bottino come**: Crystalys

|  | Fase 1 | Fase 2 | Fase 3 | Dungeon corrotto |
| :--- | ---: | ---: | ---: | ---: |
| Scafo | {{guide:vitals.hull@Dungeon Crystalys Twin}} | {{guide:vitals.hull*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.hull*2@Dungeon Crystalys Twin}} | {{guide:vitals.hull*2.5@Dungeon Crystalys Twin}} |
| Scudo | {{guide:vitals.shield@Dungeon Crystalys Twin}} | {{guide:vitals.shield*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.shield*2@Dungeon Crystalys Twin}} | {{guide:vitals.shield*2.5@Dungeon Crystalys Twin}} |
| Danno dei laser (una raffica al secondo) | {{guide:vitals.dps@Dungeon Crystalys Twin}} | {{guide:vitals.dps*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.dps*2@Dungeon Crystalys Twin}} | {{guide:vitals.dps*4@Dungeon Crystalys Twin}} |
| Velocità | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} |
| Portata dei laser | 900 | 900 | 900 | 900 |
| Raggio di aggressione | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} |
| Ricompensa e bottino, multiplo dell’originale | ×2 | ×3 | ×4 | ×5 |
| Crediti per distruzione | {{guide:spoils.pay.credits*2@Crystalys#1}} | {{guide:spoils.pay.credits*3@Crystalys#1}} | {{guide:spoils.pay.credits*4@Crystalys#1}} | {{guide:spoils.pay.credits*5@Crystalys#1}} |
| Thulium per distruzione | {{guide:spoils.pay.thulium*2@Crystalys#1}} | {{guide:spoils.pay.thulium*3@Crystalys#1}} | {{guide:spoils.pay.thulium*4@Crystalys#1}} | {{guide:spoils.pay.thulium*5@Crystalys#1}} |
| Esperienza per distruzione | {{guide:spoils.pay.experience*2@Crystalys#1}} | {{guide:spoils.pay.experience*3@Crystalys#1}} | {{guide:spoils.pay.experience*4@Crystalys#1}} | {{guide:spoils.pay.experience*5@Crystalys#1}} |
| Onore per distruzione | {{guide:spoils.pay.honor*2@Crystalys#1}} | {{guide:spoils.pay.honor*3@Crystalys#1}} | {{guide:spoils.pay.honor*4@Crystalys#1}} | {{guide:spoils.pay.honor*5@Crystalys#1}} |

<!-- dungeons-enemies:end -->

## Il Signore della guerra {#the-warlord}

Il Signore della guerra aspetta nella sala all’estremità opposta del labirinto, e la sua caduta è ciò che paga il completamento. Non paga una distruzione propria, come invece fanno gli altri alieni. È un Crystalys diventato enorme. Il suo scafo e il suo scudo crescono con la dimensione del gruppo: più piloti entrano, più è resistente, in proporzione. Non lascia mai la sua sala, con la porta chiusa o aperta: resta tra le pareti della sala e non dà la caccia nei corridoi. Un pilota all’esterno può attirarlo solo fino al bordo della sala, e da una porta aperta spara comunque a tutto ciò che il suo laser raggiunge. Usa le sue abilità una alla volta, in ordine casuale, ognuna con il suo tempo di ricarica. Dalla fase 2 il suo laser spara a due piloti alla volta: i due più vicini che riesce a vedere prendono ciascuno un’intera raffica.

<!-- dungeons-boss:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **Ha l’aspetto di**: Crystalys, 3 volte più grande
- **Ricarica dello scudo**: 3.000 al secondo, dopo 15 s senza danni

|  | Fase 1 | Fase 2 | Fase 3 | Dungeon corrotto |
| :--- | ---: | ---: | ---: | ---: |
| Scafo | {{guide:vitals.hull@Dungeon Warlord}} | {{guide:vitals.hull*1.5@Dungeon Warlord}} | {{guide:vitals.hull*2.5@Dungeon Warlord}} | {{guide:vitals.hull*3.5@Dungeon Warlord}} |
| Scudo | {{guide:vitals.shield@Dungeon Warlord}} | {{guide:vitals.shield*1.5@Dungeon Warlord}} | {{guide:vitals.shield*2.5@Dungeon Warlord}} | {{guide:vitals.shield*3.5@Dungeon Warlord}} |
| Danno dei laser (una raffica al secondo) | {{guide:vitals.dps*0.875~1.125@Dungeon Warlord}} | {{guide:vitals.dps*1.3125~1.6875@Dungeon Warlord}} su ciascuno di 2 piloti | {{guide:vitals.dps*1.75~2.25@Dungeon Warlord}} su ciascuno di 2 piloti | {{guide:vitals.dps*2.45~3.15@Dungeon Warlord}} su ciascuno di 2 piloti |
| Velocità | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} |
| Portata dei laser | 1.100 | 1.100 | 1.100 | 1.100 |

Lo scafo e lo scudo qui sopra valgono per un gruppo di 5. Crescono con il gruppo: sono lo scafo e lo scudo del Signore della guerra insieme, in base al numero di piloti nel gruppo all’avvio del dungeon.

| Piloti nel gruppo | Fase 1 | Fase 2 | Fase 3 | Dungeon corrotto |
| :--- | ---: | ---: | ---: | ---: |
| 3 | {{guide:vitals.hull*0.6@Dungeon Warlord}} + {{guide:vitals.shield*0.6@Dungeon Warlord}} | {{guide:vitals.hull*0.9@Dungeon Warlord}} + {{guide:vitals.shield*0.9@Dungeon Warlord}} | {{guide:vitals.hull*1.5@Dungeon Warlord}} + {{guide:vitals.shield*1.5@Dungeon Warlord}} | {{guide:vitals.hull*2.1@Dungeon Warlord}} + {{guide:vitals.shield*2.1@Dungeon Warlord}} |
| 4 | {{guide:vitals.hull*0.8@Dungeon Warlord}} + {{guide:vitals.shield*0.8@Dungeon Warlord}} | {{guide:vitals.hull*1.2@Dungeon Warlord}} + {{guide:vitals.shield*1.2@Dungeon Warlord}} | {{guide:vitals.hull*2@Dungeon Warlord}} + {{guide:vitals.shield*2@Dungeon Warlord}} | {{guide:vitals.hull*2.8@Dungeon Warlord}} + {{guide:vitals.shield*2.8@Dungeon Warlord}} |
| 5 | {{guide:vitals.hull@Dungeon Warlord}} + {{guide:vitals.shield@Dungeon Warlord}} | {{guide:vitals.hull*1.5@Dungeon Warlord}} + {{guide:vitals.shield*1.5@Dungeon Warlord}} | {{guide:vitals.hull*2.5@Dungeon Warlord}} + {{guide:vitals.shield*2.5@Dungeon Warlord}} | {{guide:vitals.hull*3.5@Dungeon Warlord}} + {{guide:vitals.shield*3.5@Dungeon Warlord}} |
| 6 | {{guide:vitals.hull*1.2@Dungeon Warlord}} + {{guide:vitals.shield*1.2@Dungeon Warlord}} | {{guide:vitals.hull*1.8@Dungeon Warlord}} + {{guide:vitals.shield*1.8@Dungeon Warlord}} | {{guide:vitals.hull*3@Dungeon Warlord}} + {{guide:vitals.shield*3@Dungeon Warlord}} | {{guide:vitals.hull*4.2@Dungeon Warlord}} + {{guide:vitals.shield*4.2@Dungeon Warlord}} |
| 7 | {{guide:vitals.hull*1.4@Dungeon Warlord}} + {{guide:vitals.shield*1.4@Dungeon Warlord}} | {{guide:vitals.hull*2.1@Dungeon Warlord}} + {{guide:vitals.shield*2.1@Dungeon Warlord}} | {{guide:vitals.hull*3.5@Dungeon Warlord}} + {{guide:vitals.shield*3.5@Dungeon Warlord}} | {{guide:vitals.hull*4.9@Dungeon Warlord}} + {{guide:vitals.shield*4.9@Dungeon Warlord}} |
| 8 | {{guide:vitals.hull*1.6@Dungeon Warlord}} + {{guide:vitals.shield*1.6@Dungeon Warlord}} | {{guide:vitals.hull*2.4@Dungeon Warlord}} + {{guide:vitals.shield*2.4@Dungeon Warlord}} | {{guide:vitals.hull*4@Dungeon Warlord}} + {{guide:vitals.shield*4@Dungeon Warlord}} | {{guide:vitals.hull*5.6@Dungeon Warlord}} + {{guide:vitals.shield*5.6@Dungeon Warlord}} |
| 9 | {{guide:vitals.hull*1.8@Dungeon Warlord}} + {{guide:vitals.shield*1.8@Dungeon Warlord}} | {{guide:vitals.hull*2.7@Dungeon Warlord}} + {{guide:vitals.shield*2.7@Dungeon Warlord}} | {{guide:vitals.hull*4.5@Dungeon Warlord}} + {{guide:vitals.shield*4.5@Dungeon Warlord}} | {{guide:vitals.hull*6.3@Dungeon Warlord}} + {{guide:vitals.shield*6.3@Dungeon Warlord}} |
| 10 | {{guide:vitals.hull*2@Dungeon Warlord}} + {{guide:vitals.shield*2@Dungeon Warlord}} | {{guide:vitals.hull*3@Dungeon Warlord}} + {{guide:vitals.shield*3@Dungeon Warlord}} | {{guide:vitals.hull*5@Dungeon Warlord}} + {{guide:vitals.shield*5@Dungeon Warlord}} | {{guide:vitals.hull*7@Dungeon Warlord}} + {{guide:vitals.shield*7@Dungeon Warlord}} |

<!-- dungeons-boss:end -->

### La sala chiusa {#the-locked-room}

Il portello della sala del Signore della guerra è chiuso dal momento in cui il dungeon viene aperto, e finché è chiuso il Signore della guerra non può essere ferito: nessun laser, razzo o esplosione lo tocca, e non usa nessuna abilità. Il portello si apre per sempre quando sono stati distrutti **tre quarti dei Crystalys e dei loro Twin** con cui il dungeon è stato creato, arrotondati per eccesso (la tabella degli alieni qui sopra li conta per un gruppo di 5,  Il portello aspetta anche le zone del bottino: **ogni zona del bottino del labirinto deve essere conquistata**, e una zona è conquistata quando la sua barra di tenuta è piena e la sua votazione si è aperta (vedi [Zone del bottino](#loot-zones)). Il portello si apre solo quando valgono entrambe le condizioni. Contano i Crystalys e i Twin dei branchi del labirinto, e chiunque li distrugga. Un branco esce solo quando un pilota vola nel suo tratto di corridoio, quindi il gruppo deve trovarne abbastanza per aprire il portello. Per il portello non contano gli altri alieni, le ondate delle zone del bottino, i Goombah che il Signore della guerra chiama e il Signore della guerra stesso.

La finestra Dungeon del clan conta quanti di essi restano da distruggere per aprire la sala e dice, in un’etichetta, che il Signore della guerra non può essere ferito, e un messaggio ti avvisa quando la sala viene sbloccata. Un branco che non è ancora uscito conta per intero, quindi il gruppo deve trovare i Crystalys e i loro Twin nel labirinto e volare nei loro tratti di corridoio. **Gli altri alieni non spariscono quando il portello si apre.** Restano nel labirinto, escono quando un pilota vola nel loro tratto di corridoio e si possono distruggere come prima, quindi un gruppo che lo vuole può distruggerli tutti prima di affrontare il Signore della guerra: il conteggio degli alieni nella finestra arriva fino a tutti gli alieni con cui il dungeon è stato creato, e risulta pieno quando non ne resta nessuno. Pagano quando cadono ([cosa pagano gli alieni](#what-the-aliens-pay)), e quelli ancora vivi quando il Signore della guerra cade se ne vanno con il dungeon. Sulla minimappa il portello è una linea rossa finché è bloccato e una verde quando è aperto. Un dungeon non è mai una trappola: il limite di tempo pone comunque fine a un dungeon il cui portello resta chiuso, e un amministratore può sbloccare la sala di un dungeon in stallo. La finestra conta gli alieni ancora da distruggere e anche le zone del bottino ancora da conquistare, e il suggerimento della porta sulla minimappa dice che cosa aspetta.

### Le sue abilità {#its-abilities}

- **L’anello rosso** dell’Aura di furto vitale ferisce ogni pilota al suo interno e cura il Signore della guerra con il danno. Anche l’Assorbimento dello scudo ha un anello rosso: svuota gli scudi dei piloti all’interno e carica quello del Signore della guerra. In entrambi i casi, esci dall’anello o mettiti dietro una parete.
- **Gli anelli ambra** della Pioggia di meteore mostrano dove i meteoriti cadranno un istante dopo. Continua a muoverti ed esci dall’anello prima che cada.
- **Focus sul più ricercato** segna il pilota che ha inflitto più danno al Signore della guerra, con una parentesi dorata sulla sua nave, e il Signore della guerra gli spara un colpo in più ogni secondo finché dura. La sua mira non cambia: continua a sparare al pilota più vicino che riesce a vedere, quindi un pilota segnato che è anche il più vicino prende entrambi. Il colpo in più richiede una linea libera e la portata del laser del Signore della guerra, quindi una parete o un po’ di distanza lo salva. Non inizia finché nessuno ha inflitto danno.
- **La Raffica di razzi** manda un razzo a ricerca su ogni pilota che il Signore della guerra può vedere, e finché dura manda un altro giro ogni pochi secondi. Una parete sulla strada ferma un razzo. Un anello mostra quale pilota un razzo segue. Una EMP Charge o l’occultamento li scrolla di dosso.
- **Il Supporto dello sciame** è il Signore della guerra che chiama i suoi Goombah. Finché vivono, non può essere ferito, e non spara né usa altre abilità. Distruggili tutti: lo striscione conta quanti ne restano. Se passa un minuto, il Signore della guerra può di nuovo essere ferito e i Goombah rimasti restano a combattere. Non contano per la sala del boss, e non pagano nulla.
- **La Zona del Caos** è un anello viola sul terreno, attorno al Signore della guerra, e finché dura va dovunque vada il Signore della guerra. Nessuno dentro l’anello può attaccare, né con i laser né con i razzi, ma riparazioni, occultamento e volo funzionano ancora, e il Signore della guerra e i suoi alieni sparano come sempre. L’anello compare un attimo prima di fare effetto: esci da esso e resta fuori, perché segue il Signore della guerra. Un pilota fuori può ancora sparare, fin dove arrivano le sue armi.
- **La Lancia fantasma** fa sparire il Signore della guerra per un secondo. Ricompare in un altro punto della sua stanza con tre illusioni di sé stesso. Finché un’illusione vive, spara al pilota più vicino che riesce a vedere con metà della raffica del Signore della guerra e cura ogni secondo lo scafo e lo scudo del Signore della guerra (i numeri sono nella tabella delle abilità). Le illusioni hanno uno scafo proprio: distruggile per fermare la cura. Non pagano nulla e se ne vanno con il Signore della guerra quando cade. Il Signore della guerra può essere distrutto finché esse vivono.
- **La Ciambella di radiazione** accende tre anelli di radiazione intorno al punto in cui si trovava il Signore della guerra quando ha iniziato l’abilità, uno dopo l’altro dal Signore della guerra verso l’esterno, con uno o due secondi tra un anello e l’altro. Ogni anello mostra i suoi due bordi un attimo prima di accendersi e poi brucia ogni pilota al suo interno per qualche secondo, direttamente dallo scafo (la tabella delle abilità dà i tempi e la parte di scafo al secondo). Un anello non si spegne quando si accende il successivo: due anelli, e nelle fasi più alte tutti e tre, possono bruciare insieme. Il buco intorno al Signore della guerra, il terreno tra gli anelli e il terreno oltre l’ultimo sono sicuri: restaci sopra ed esci da un anello prima che si accenda. Una parete non ferma la radiazione e l’occultamento non salva un pilota da essa; la Tecnica antiradiazioni riduce la dose.

<!-- dungeons-abilities:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Abilità | Preparazione | Durata | Ricarica | Raggio dell’anello (unità) | Il Signore della guerra recupera, al massimo |
| :--- | ---: | :--- | ---: | ---: | :--- |
| **Aura di furto vitale** | 2 s | 15 s | 2 min | 900 | 8% di scafo e scudo |
| **Pioggia di meteore** | 1,5 s | 3 raffiche, a 4 s di distanza | 2 min | 546 | – |
| **Focus sul più ricercato** | 1 s | 20 s | 2 min | – | – |
| **Raffica di razzi** | 1,5 s | 45 s | 2 min | – | – |
| **Assorbimento dello scudo** | 2 s | 15 s | 2 min | 900 | 6% del suo scudo |
| **Supporto dello sciame** | 2 s | Fino a 1 min | 3 min | – | – |
| **Zona del Caos** | 2 s | 15 s | 2 min | 900 | – |
| **Lancia fantasma** | 1,5 s | 1 s | 2 min | – | – |
| **Ciambella di radiazione** | 1 s | Fino a 10 s | 75 s | 2.150 | – |

| Abilità | Fase 1 | Fase 2 | Fase 3 | Dungeon corrotto |
| :--- | :--- | :--- | :--- | :--- |
| **Aura di furto vitale** | {{guide:behaviour.ability:lifesteal.drainPerSec@Dungeon Warlord}} al secondo | {{guide:behaviour.ability:lifesteal.drainPerSec*1.25@Dungeon Warlord}} al secondo | {{guide:behaviour.ability:lifesteal.drainPerSec*1.5@Dungeon Warlord}} al secondo | {{guide:behaviour.ability:lifesteal.drainPerSec*1.75@Dungeon Warlord}} al secondo |
| **Pioggia di meteore** | 6 meteoriti per raffica, {{guide:behaviour.ability:meteor.damage@Dungeon Warlord}} ciascuno | 8 meteoriti per raffica, {{guide:behaviour.ability:meteor.damage*1.25@Dungeon Warlord}} ciascuno | 10 meteoriti per raffica, {{guide:behaviour.ability:meteor.damage*1.5@Dungeon Warlord}} ciascuno | 12 meteoriti per raffica, {{guide:behaviour.ability:meteor.damage*1.75@Dungeon Warlord}} ciascuno |
| **Focus sul più ricercato** | {{guide:vitals.dps*1.3125~1.6875@Dungeon Warlord}} per colpo extra al pilota che ha inflitto più danni, uno ogni 1 s | {{guide:vitals.dps*1.96875~2.53125@Dungeon Warlord}} per colpo extra al pilota che ha inflitto più danni, uno ogni 1 s | {{guide:vitals.dps*2.625~3.375@Dungeon Warlord}} per colpo extra al pilota che ha inflitto più danni, uno ogni 1 s | {{guide:vitals.dps*3.675~4.725@Dungeon Warlord}} per colpo extra al pilota che ha inflitto più danni, uno ogni 1 s |
| **Raffica di razzi** | {{guide:behaviour.ability:barrage.damageMin@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage@Dungeon Warlord}} a razzo su ogni pilota, uno ogni 15 s | {{guide:behaviour.ability:barrage.damageMin*1.25@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.25@Dungeon Warlord}} a razzo su ogni pilota, uno ogni 15 s | {{guide:behaviour.ability:barrage.damageMin*1.5@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.5@Dungeon Warlord}} a razzo su ogni pilota, uno ogni 15 s | {{guide:behaviour.ability:barrage.damageMin*1.75@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.75@Dungeon Warlord}} a razzo su ogni pilota, uno ogni 15 s |
| **Assorbimento dello scudo** | {{guide:behaviour.ability:absorb.drainPerSec@Dungeon Warlord}} di scudo al secondo | {{guide:behaviour.ability:absorb.drainPerSec*1.25@Dungeon Warlord}} di scudo al secondo | {{guide:behaviour.ability:absorb.drainPerSec*1.5@Dungeon Warlord}} di scudo al secondo | {{guide:behaviour.ability:absorb.drainPerSec*1.75@Dungeon Warlord}} di scudo al secondo |
| **Supporto dello sciame** | 12 Goombahs | 18 Goombahs | 24 Goombahs | 30 Goombahs |
| **Zona del Caos** | I piloti dentro l’anello non possono attaccare | I piloti dentro l’anello non possono attaccare | I piloti dentro l’anello non possono attaccare | I piloti dentro l’anello non possono attaccare |
| **Lancia fantasma** | 3 illusioni; ognuna spara il 50% della raffica del Signore della guerra e, finché vive, cura il Signore della guerra di 50.000 di scafo e 50.000 di scudo al secondo | 3 illusioni; ognuna spara il 50% della raffica del Signore della guerra e, finché vive, cura il Signore della guerra di 50.000 di scafo e 50.000 di scudo al secondo | 3 illusioni; ognuna spara il 50% della raffica del Signore della guerra e, finché vive, cura il Signore della guerra di 50.000 di scafo e 50.000 di scudo al secondo | 3 illusioni; ognuna spara il 50% della raffica del Signore della guerra e, finché vive, cura il Signore della guerra di 50.000 di scafo e 50.000 di scudo al secondo |
| **Ciambella di radiazione** | 3 anelli, accesi uno dopo l’altro; ognuno brucia per 2 s e toglie il 8% dello scafo di un pilota al secondo | 3 anelli, accesi uno dopo l’altro; ognuno brucia per 3 s e toglie il 8% dello scafo di un pilota al secondo | 3 anelli, accesi uno dopo l’altro; ognuno brucia per 4,5 s e toglie il 8% dello scafo di un pilota al secondo | 3 anelli, accesi uno dopo l’altro; ognuno brucia per 6 s e toglie il 8% dello scafo di un pilota al secondo |

<!-- dungeons-abilities:end -->

### Le sue tre fasi {#its-three-steps}

<!-- mob-ladder:begin -->
<!-- Generated from server/Resources/MobAbilities.json (and the client's locales/<language>/mobs.toml) by scripts/mob-abilities-wiki.sh: don't edit by hand. -->

Il Signore della guerra ha tre fasi ([come funzionano](/wiki/03-Mechanics/Special-Abilities.md#the-bosses-three-steps)); ognuna avviene una volta.

- **Sotto i due terzi**: La pausa tra le sue abilità scende a 4 s e le loro attese a ×0,75.
- **Sotto un terzo**: La pausa scende a 2 s, le attese a ×0,5 e il suo danno sale a ×1,25; lancia una raffica di Meteor gratuita, e il suo Swarm non torna mai più in fretta di ogni 120 s.
- **Una pausa a ogni fase.** Quando comincia una fase, il Signore della guerra non può essere ferito per 3 s.

<!-- mob-ladder:end -->

## Zone del bottino {#loot-zones}

Un anello sul pavimento del labirinto segna ogni zona del bottino non appena il gruppo l’ha trovata. Resta un momento al suo interno e la zona si sveglia, e un’ondata di alieni si dirige verso di essa. Allora il gruppo deve **tenere** la zona: lasciare un pilota dentro finché la barra si riempie. Più piloti ci sono nell’anello, più in fretta si riempie la barra: un numero accanto alla barra dice quante volte più in fretta, e la tabella qui sotto dà i tempi. Abbastanza alieni nell’anello fermano la barra (l’elenco qui sotto dice quanti), e la barra torna indietro finché nessuno è dentro, quindi elimina prima l’ondata. Quando la zona si apre, il gruppo vede tre carte diverse e **vota** per una. Una zona si apre una volta sola, e la sua ondata non torna. La votazione è una piccola finestra a sé sul lato destro dello schermo, con una riga per ogni ricompensa: la sua immagine, il suo nome, quante ne ricevi e quanti voti ha. Punta una riga per leggere che cos’è e chi la riceve, e premi una riga per votarla (premi un’altra riga per cambiare il tuo voto). La finestra si apre da sola a ogni votazione e non copre il combattimento, così puoi continuare a volare mentre il gruppo sceglie. Trascinala dove vuoi o chiudila con la luce rossa; il pulsante **Scegli** della finestra Dungeon del clan la riapre. Il tuo voto conta ancora, e il conto alla rovescia continua, mentre la finestra è chiusa.

<!-- dungeons-zones:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **Zone del bottino**: 6 in ogni labirinto
- **Raggio**: 450 unità
- **Risveglio**: Resta dentro l’anello per 2 s
- **Tenuta**: Tieni un pilota dentro per 30 s. La barra si ferma finché ci sono 3 o più alieni nell’anello e torna indietro finché non c’è nessuno
- **Scelta**: Il gruppo ha 45 s per votare. Il voto finisce prima se ogni pilota presente ha votato o se una carta ha più della metà dei voti

Più piloti nell’anello tengono una zona più in fretta. Quanto ci vuole per tenere una zona:

| Piloti nell’anello | Tempo per tenere la zona |
| :--- | ---: |
| 1 | 30 s |
| 2 | 20 s |
| 3 | 15 s |
| 4 | 12 s |
| 5 o più | 10 s |

<!-- dungeons-zones:end -->

### Booster {#boosters}

Alle fasi 2 e 3 il gruppo guadagna dei booster distruggendo gli alieni del dungeon. Un booster cade a ogni decimo di essi: quando è stato distrutto un decimo degli alieni, poi due decimi, e così via fino a tutti, dieci cadute in tutto. Conta ogni alieno con cui è stato creato il dungeon, chiunque lo distrugga (è il conteggio degli alieni distrutti nella finestra Dungeon del clan); le ondate delle zone del bottino e gli alieni che chiama il Signore della guerra non contano, quindi una zona non porta alcun booster. A ogni caduta ogni pilota riceve una finestra di mezzo minuto per scegliere un booster temporaneo per sé tra tre che il gioco estrae a caso da cinque: **Danni** (i tuoi laser colpiscono più forte), **Punti scafo** (la tua nave regge più scafo), **Scudo** (il tuo scudo regge di più), **Velocità** (la tua nave vola più veloce) e **Ricarica scudo** (il tuo scudo si ricarica più in fretta). Premi una carta per sceglierla. Se non rispondi in tempo, il gioco sceglie Punti scafo per te, o il primo dei tre se Punti scafo non è tra loro. Una scelta vale il 3% alla fase 3 e l’1,5% alla fase 2, quindi dieci scelte si sommano fino al trenta per cento al massimo alla fase 3 e al quindici per cento alla fase 2, di qualunque tipo siano. La fase 1 non ha booster. I tre booster sono le righe di una piccola finestra a sé, come la votazione per la ricompensa: si apre da sola a ogni caduta sul lato destro dello schermo, e il mezzo minuto è il suo conto alla rovescia. Punta una riga per leggere che cosa fa quel tipo e quanto ne hai già. Trascina la finestra, chiudila con la luce rossa o riaprila con il pulsante **Scegli** della finestra Dungeon del clan.

La decima caduta arriva con l’ultimo alieno. Un gruppo che distrugge ogni alieno prima di combattere il Signore della guerra ottiene tutte e dieci le cadute; un gruppo che apre la sala del Signore della guerra e prosegue ottiene le cadute degli alieni che ha distrutto fino a quel momento, e gli alieni rimasti restano e possono ancora essere distrutti. Quando lo scontro con il Signore della guerra è iniziato, non cade più alcun booster.

Un booster dura finché il dungeon non è completato. Se esci dal dungeon, o vieni distrutto, perdi i tuoi booster, e li riottieni quando rientri in volo. Un’etichetta sotto la finestra Dungeon del clan elenca quelli che hai.

### Le carte {#the-cards}

Le carte vengono estratte una alla volta dal mazzo qui sotto. La probabilità è quella di una carta in un’estrazione. Ogni carta va a ogni pilota pagato, comprese le carte di equipaggiamento: una carta con molte copie ne dà altrettante a ciascuno, e una carta di equipaggiamento dà a ciascuno un pezzo suo, forgiato per lui. Un pilota che non viene pagato non riceve nemmeno la carta, e una zona aperta in un dungeon che fallisce non paga nulla.

<!-- dungeons-cards:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Carta | Fase 1 | Fase 2 | Fase 3 | Dungeon corrotto | Probabilità | Va a |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Thulium | 4.000 | 6.000 | 10.000 | 10.000 | 23,9% | Ogni pilota pagato |
| Velkonite Reinforced Plate | 10 | 15 | 25 | 25 | 13,65% | Ogni pilota pagato |
| Velkonite | 200 | 300 | 500 | 500 | 13,65% | Ogni pilota pagato |
| Orvium | 200 | 300 | 500 | 500 | 13,65% | Ogni pilota pagato |
| Ultra Core | 5.000 | 7.500 | 12.500 | 12.500 | 11,4% | Ogni pilota pagato |
| Experimental Fusion Core | 3.000 | 4.500 | 7.500 | 7.500 | 9,1% | Ogni pilota pagato |
| Dark Matter | 10 | 16 | 24 | 24 | 9,1% | Ogni pilota pagato |
| Dark Matter Plate | 4 | 6 | 8 | 8 | 4,55% | Ogni pilota pagato |
| Starfire-III | – | – | 1 | 1 | 0,07% | Ogni pilota pagato |
| Helios Beam | – | – | 1 | 1 | 0,07% | Ogni pilota pagato |
| Engine III | – | – | 1 | 1 | 0,07% | Ogni pilota pagato |
| Adaptive Core III | – | – | 1 | 1 | 0,07% | Ogni pilota pagato |
| Heavy Shield Core | – | – | 1 | 1 | 0,07% | Ogni pilota pagato |
| Momentum Thruster IV | – | – | 1 | 1 | 0,07% | Ogni pilota pagato |
| Impulse Thruster IV | – | – | 1 | 1 | 0,07% | Ogni pilota pagato |
| Hull Plating II | – | – | 1 | 1 | 0,07% | Ogni pilota pagato |
| Hull Plating III | – | – | 1 | 1 | 0,07% | Ogni pilota pagato |
| Damage Amp IV | – | – | 1 | 1 | 0,07% | Ogni pilota pagato |
| Crit Amp IV | – | – | 1 | 1 | 0,07% | Ogni pilota pagato |
| Penetration Amp IV | – | – | 1 | 1 | 0,07% | Ogni pilota pagato |
| Capacity Shield Cell IV | – | – | 1 | 1 | 0,08% | Ogni pilota pagato |
| Absorption Shield Cell IV | – | – | 1 | 1 | 0,08% | Ogni pilota pagato |

- **Equipaggiamento**: Le carte con un solo esemplare sono equipaggiamento: insieme 1% delle carte

<!-- dungeons-cards:end -->

Le carte con una sola copia sono **equipaggiamento**, e solo un dungeon di fase 3 può offrirle. Un pezzo di equipaggiamento viene forgiato per ogni pilota pagato al momento del pagamento: ciascuno tira un proprio [grado di incantamento](/wiki/06-Items/Overview.md#item-enchants) con le stesse probabilità di un pezzo che costruisci nell’Assemblaggio, quindi la maggior parte esce Standard, e un grado più alto, fino a Ascendente, con potenziamenti, è un ritrovamento raro. Ogni pezzo tira anche la sua [integrità](/wiki/06-Items/Forge.md#integrity-and-fractures), come fa un pezzo fabbricato.

## Paga {#pay}

Quando il Signore della guerra cade, ogni pilota che se l’è guadagnata viene pagato, una volta per partita. Le carte scelte dal gruppo si aggiungono alla paga della fase. Non c’è moltiplicatore di mondo: la paga è la stessa in ogni mondo.

Le **Orvium Reinforced Plates** e gli **Echo Shard** e **Lattice Shard** della Forgia non sono una carta del voto. Fanno parte della paga della fase, e ogni pilota pagato li riceve una volta per il completamento. Gli **Heartshard** sono pagati in un altro modo: la riga sotto la tabella spiega come. Gli oggetti che paga il completamento non sono vendibili: non puoi [venderli all’Asta](/wiki/03-Mechanics/Auction.md#marketable-items).

<!-- dungeons-pay:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Fase | Onore | Esperienza | Crediti | Thulium | Munizioni x4 | Orvium Reinforced Plates | Echo Shards | Lattice Shards | Punti classifica PvE |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Fase 1** | 25.000 | 600.000 | 5.000.000 | 8.000 | 4.000 | 5 | 24 | 10 | 850 |
| **Fase 2** | 50.000 | 1.500.000 | 10.000.000 | 18.000 | 9.000 | 10 | 16 | 12 | 2.000 |
| **Fase 3** | 100.000 | 2.400.000 | 17.500.000 | 30.000 | 15.000 | 15 | 16 | 14 | 3.400 |
| **Dungeon corrotto** | 200.000 | 3.300.000 | 25.000.000 | 42.000 | 21.000 | 20 | 16 | 16 | 5.300 |

- **Heartshards**: 1 con il primo completamento pagato di ogni livello in una stagione, e il 5% di probabilità di uno in più a ogni completamento pagato.

<!-- dungeons-pay:end -->

### Chi viene pagato {#who-is-paid}

Queste regole decidono chi viene pagato **per il completamento**. Una partita si gioca per intero anche quando non paga nulla, e la schermata dei risultati dice perché. L’ingresso non viene mai rifiutato perché sei già stato pagato per una fase: il completamento in sé semplicemente non paga, e gli alieni che hai colpito ti pagano comunque ([cosa pagano gli alieni](#what-the-aliens-pay)). Gli alieni leggono le stesse regole, una distruzione alla volta, tranne la parte nello scontro e i due limiti.

<!-- dungeons-rules:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **Un giorno**: Una fase paga un pilota una volta per giorno UTC: il giorno in cui cade il Signore della guerra
- **Una settimana**: Un pilota è pagato per al massimo 14 fasi completate per settimana UTC, da lunedì a domenica
- **Dentro**: Almeno 2 min in tutto
- **Parte nello scontro**: Almeno una di queste: ha inflitto 0,1% dello scafo e dello scudo del Signore della guerra; ha distrutto 10 alieni del dungeon; ha curato altri piloti per 50.000 durante lo scontro con il Signore della guerra

<!-- dungeons-rules:end -->

### Quanto valgono un giorno e una settimana {#what-a-day-and-a-week-are-worth}

Ciò che un pilota può ricevere per i completamenti in un giorno, e nella settimana migliore che i limiti consentono (la paga degli alieni si aggiunge). L’ultima colonna è ciò che la paga aggiunge ai tuoi [punti PvE](/wiki/03-Mechanics/Ranks.md#how-you-earn-pve-points).

<!-- dungeons-totals:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Paga per ogni pilota | Onore | Esperienza | Crediti | Thulium | Munizioni x4 | Orvium Reinforced Plates | Echo Shards | Lattice Shards | Punti classifica PvE |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Un giorno, ogni fase una volta | 375.000 | 7.800.000 | 57.500.000 | 98.000 | 49.000 | 50 | 72 | 52 | 11.550 |
| La settimana migliore: 7 × Dungeon corrotto e 7 × Fase 3 | 2.100.000 | 39.900.000 | 297.500.000 | 504.000 | 252.000 | 245 | 224 | 210 | 60.900 |

L’esperienza e l’onore di una fase completata e pagata contano per i tuoi punti classifica PvE: un punto ogni 1.000 di esperienza e uno ogni 100 di onore.

<!-- dungeons-totals:end -->

### Cosa pagano gli alieni {#what-the-aliens-pay}

Ogni alieno di un dungeon paga quando cade e lascia cadere del bottino, come l’alieno del gioco su cui è modellato: un Dungeon Goombah come un [Goombah](/wiki/04-Aliens/Goombah.md), un Dungeon Crystalys e il suo Twin come un [Crystalys](/wiki/04-Aliens/Crystalys.md), un Dungeon Pirate come il Pirate Boss dello [Sciame Pirate](/wiki/05-Swarms/Pirate-Swarm.md). Ciò che paga e lascia cadere una distruzione è quello dell’originale **moltiplicato per il rapporto tra scafo e scudo di entrambi insieme**: un alieno resistente come il suo originale paga quanto paga l’originale, uno due volte più resistente paga il doppio e lascia cadere il doppio di ogni oggetto, e così via. La sezione di ogni tipo di alieno sotto [Gli alieni](#the-aliens) indica il rapporto e la paga di una distruzione in ogni fase.

- **Chi viene pagato.** I piloti che hanno colpito l’alieno, in base al danno inflitto, come per gli alieni degli sciami: un pilota o un gruppo che l’ha solo sfiorato non riceve nulla, un gruppo viene pagato come uno solo, e dentro un gruppo i membri vicini al relitto che hanno sparato da poco si dividono per livello quanto viene pagato. Un pilota che non ha inflitto danni all’alieno non riceve nulla per esso, per quanto vicino abbia volato, e un alieno che nessun pilota ha colpito non paga nessuno. Chi se n’è andato o chi non è stato dentro abbastanza a lungo non riceve nulla per gli alieni, e gli altri hanno la sua parte. Chi è già stato pagato oggi per la fase o chi ha avuto tutti i completamenti pagati della settimana è pagato anche per gli alieni, alla tariffa dell’originale (vedi **I limiti**), e questo non toglie nulla ai piloti che le regole qui sopra pagano. Una distruzione non chiede la parte nello scontro: aver colpito l’alieno è la parte. Se il membro di un gruppo che ha inflitto più danni è stato distrutto o non è più sulla mappa, i membri vicini al relitto che hanno sparato da poco si dividono la paga senza di lui.
- **Cosa viene pagato.** Crediti, Thulium, esperienza e onore, una volta per distruzione. La paga è quella dell’originale in Alpha, in ogni mondo: un dungeon non ha moltiplicatore di mondo. I tuoi booster, la formazione e i bonus del tuo clan contano come per qualsiasi distruzione, e l’esperienza conta per i tuoi [punti PvE](/wiki/03-Mechanics/Ranks.md#how-you-earn-pve-points) come quella del completamento.
- **Il bottino.** Viene tirato con le probabilità dell’originale, tranne l’Echo Shard, che è due volte più probabile e cade a due a due, poi ogni quantità viene moltiplicata per il rapporto (una frazione di unità è una probabilità di averne una in più). Cade come una cassa sul relitto, prima per il pilota che ha inflitto più danni e il suo clan, poi per chiunque sulla mappa, e infine sparisce. Se il [gruppo](/wiki/03-Mechanics/Groups.md) del pilota che ha fatto più danni ha due o più piloti che [si sono guadagnati una quota](/wiki/03-Mechanics/Cargo.md#personal-crates) e possono riceverla, il bottino viene invece diviso in parti uguali in [casse personali](/wiki/03-Mechanics/Cargo.md#personal-crates), una per ciascuno, prima riservata al suo pilota, poi di chiunque sulla mappa. Un membro del gruppo che non si è guadagnato una quota o non è dentro da abbastanza tempo non riceve casse, e nemmeno un pilota trattenuto dal limite giornaliero o settimanale quando anche un pilota pagato secondo le regole sopra ha colpito l'alieno (vedi **I limiti**). Gli altri gruppi e i piloti che volano da soli sono pagati per la loro parte e non hanno una cassa di questo bottino. La mappa regge solo un certo numero di casse alla volta, quindi raccoglile mentre combatti, e ciò che resta sulla mappa quando il dungeon si chiude se ne va con lui. A differenza degli oggetti del completamento, sono bottini ordinari di un alieno: si possono [vendere all’Asta](/wiki/03-Mechanics/Auction.md#marketable-items) se l’oggetto è vendibile.
- **Cosa non paga.** Il Signore della guerra non paga una distruzione, solo il completamento. I Goombah che chiama non pagano nulla, perché la chiamata ritorna finché dura lo scontro. Per le [missioni](/wiki/03-Mechanics/Quests.md#where-it-counts) contano comunque, come qualsiasi Dungeon Goombah.
- **Non una distruzione del gioco.** Una distruzione in un dungeon non conta per gli obiettivi, i contatori di distruzioni, i punti reset, i punti PvE di una distruzione, i droni o i P.E.T. Per le missioni conta solo in due casi ([Dove conta](/wiki/03-Mechanics/Quests.md#where-it-counts)): per un passaggio che chiede gli alieni propri del dungeon, come i Dungeon Goombah, e per un passaggio di uccisione che non indica alcun settore, dove un Dungeon Goombah conta come un Goombah e un Dungeon Crystalys o il suo Twin come un Crystalys.
- **I limiti.** I limiti del giorno e della settimana qui sopra trattengono **il completamento** e la tariffa propria del dungeon per i suoi alieni, ma non la paga degli alieni. Un pilota già pagato oggi per la fase, o che ha avuto tutti i completamenti pagati della settimana, è comunque pagato per ogni alieno che colpisce quanto paga l’originale: senza il rapporto tra scafo e scudo (il Twin e gli alieni delle fasi successive sono più resistenti dei loro originali, quindi pagano a quel pilota meno che agli altri), senza il bonus dell’Echo Shard e senza moltiplicatore del mondo, come per tutti qui. La sua parte è la sua quota di tutto il danno inflitto da lui e dai piloti che le regole qui sopra pagano: un quinto del danno è un quinto di quanto paga l’originale e, come ovunque, una quota inferiore a un ventesimo non vale nulla. Viene pagata in più rispetto a quanto ricevono gli altri piloti, la cui parte non cambia. Quando hanno colpito l’alieno solo piloti così, si dividono tutta la sua paga in base al danno, e il suo bottino cade come quello di ogni alieno qui: la cassa del pilota che ha inflitto più danni o, dentro il suo gruppo, una cassa personale per ogni pilota che [si è guadagnato una quota](/wiki/03-Mechanics/Cargo.md#personal-crates); quando lo ha colpito anche un pilota che le regole qui sopra pagano, il bottino è suo e a loro resta solo la paga. Un dungeon che non viene completato paga le sue distruzioni come sopra, e nulla per il completamento.

## La ricompensa della banca del clan {#clan-bank-reward}

Viene pagata anche la banca del clan, in crediti e non in Thulium, la prima volta che il clan completa una fase in una stagione. Il clan deve essere abbastanza vecchio, e devono essere pagati abbastanza piloti di quella partita. La banca viene pagata una volta per fase in una stagione.

<!-- dungeons-clan:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Fase | Crediti per la banca del clan |
| :--- | ---: |
| **Fase 1** | 10.000.000 |
| **Fase 2** | 20.000.000 |
| **Fase 3** | 30.000.000 |
| **Dungeon corrotto** | 40.000.000 |

- **Età del clan**: Almeno 3 g
- **Piloti pagati**: Almeno 3 nel dungeon

<!-- dungeons-clan:end -->

## Consigli {#tips}

- Elimina l’ondata di una zona prima di provare a tenerla, e combatti dentro l’anello se gli alieni entrano.
- Porta tutto il gruppo in una zona: più piloti ci sono nell’anello, più in fretta viene tenuta.
- Cerca i Crystalys e i loro Twin nel labirinto e conquista ogni zona del bottino: il portello del Signore della guerra si apre quando tre quarti di loro sono morti e ogni zona è conquistata, e non prima. Gli altri alieni possono aspettare, oppure essere distrutti anche loro.
- Usa le pareti: i laser non le attraversano, gli anelli rossi delle aure del Signore della guerra si fermano contro di esse, e una parete ferma anche i razzi del Signore della guerra.
- Tieni da parte una EMP Charge per la Raffica di razzi.
- Quando il Signore della guerra chiama i suoi Goombah, distruggili per primi: non può essere ferito finché non sono spariti. Nella Zona del Caos, esci dall’anello prima di sparare.
- Controlla l’orologio nella finestra Dungeon del clan. Quando il tempo finisce, il dungeon fallisce e il completamento non paga nulla.
