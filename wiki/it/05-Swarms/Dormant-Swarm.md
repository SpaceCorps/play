<!-- wiki-i18n source: fcba1b51b68a9123 -->
<!-- wiki-i18n title: Sciame Dormant -->
# Sciame Dormant {#dormant-swarm}

Lo sciame Dormant è una **Dormant Force** con le sue **Dormant Pulse**: un gruppo di navi che non iniziano mai uno scontro e colpiscono molto forte una volta svegliate. Ce n’è uno solo nei settori pericolosi di ogni mondo (il [Deep Void](/wiki/03-Mechanics/Deep-Void.md#the-dormant-swarms-visit) ha una visita tutta sua, una volta al giorno). Vaga da un settore pericoloso al successivo, ed è lo scontro più duro e il bottino più ricco degli sciami: uno scontro per un grande gruppo delle navi più forti. Dal giorno 11 della stagione parte dal [Dormant Swamp](/wiki/03-Mechanics/Dormant-Swamp.md) su `DS-4`, ritorna prima e paga il doppio (vedi l’elenco *In breve*).

## In breve {#at-a-glance}

<!-- dormant-glance:begin -->
<!-- Generated from server/Resources/Swarms.json (and Rockets.json, Values/ranking-config.json, Data/Seeds/items.json) by scripts/swarms-wiki.sh: don't edit by hand. -->

- **Dove**: I settori pericolosi `DS-1`, `DS-2`, `DS-3`, `DS-4`, volando dall’uno all’altro
- **Quanti**: Uno in ogni mondo
- **Compare**: Dal giorno 4 della stagione fino al reset (Beta e Gamma: dal giorno 1 della stagione)
- **Capo**: Dormant Force
- **Seguaci**: 2 × Dormant Pulse, che volano con il capo
- **I seguaci restano vicini**: al massimo 700 unità dal capo
- **Capo distrutto**: Dormant Pulse prende il comando
- **Capo distrutto**: I seguaci se ne vanno 30 s dopo la distruzione del capo, anche se stanno attaccando
- **Spostamenti**: Resta da 8 a 15 min su una mappa, poi vola alla porta di un altro settore pericoloso. Non prende mai le porte che escono dai settori pericolosi e non entra mai nell’anello del buco nero
- **Ritorna**: {{guide:vitals.respawn@Dormant Force#1;Dormant Force#2;Dormant Force#3}} dopo la distruzione dell’intero sciame, in un settore pericoloso casuale
- **Richiamarlo**: Scansionalo 5 volte per la [Guida del Viaggiatore](/wiki/03-Mechanics/Travelers-Guide.md) (uno Scanner II conta doppio), poi richiamalo dalla sua scheda finché è morto. Una chiamata costa 2.590 Ultra Core, 2.590 Experimental Fusion Core e 2 Dark Matter dal tuo hangar, più 389.000 crediti e 778 Thulium in Alpha (2 volte tanto in Beta, 3 volte tanto in Gamma). Lo sciame arriva 1 min dopo la chiamata, nel settore pericoloso dove lo hai chiamato, e quel settore non può essere richiamato per 5 min. Dal giorno 11 della stagione si può chiamare solo nel [Dormant Swamp](/wiki/03-Mechanics/Dormant-Swamp.md) di `DS-4`, e una chiamata costa ×2 i crediti e il Thulium (i materiali restano gli stessi). Un boss che nessuno tocca se ne va dopo 10 min e la chiamata viene restituita. Uno che è stato colpito ed è ancora vivo se ne va dopo 1 h, e la chiamata non viene restituita.
- **Dal giorno 11 della stagione**: Compare nel [Dormant Swamp](/wiki/03-Mechanics/Dormant-Swamp.md) di `DS-4` invece che in un settore pericoloso casuale, ritorna dopo circa 30 min dalla distruzione dell’intero sciame, e ogni nave paga ×2 (crediti, Thulium, XP e onore; il bottino resta lo stesso)
- **Avvisi**: I piloti di tutto il mondo vengono avvisati quando lo sciame compare e quando viene distrutto. Sono righe di Sistema: compaiono nella scheda **Sistema** della chat, con un conteggio delle righe non lette, e non in **Globale** né in **Locale**. Un segnalino lo mostra sulle mappe dei settori pericolosi e sulla mappa galattica. Il kill feed nomina il pilota a cui viene accreditato l’abbattimento.

<!-- dormant-glance:end -->

## I membri {#the-members}

- **Dormant Force**: una Wraith a piena forza, con laser che colpiscono tre volte più forte di quelli di un equipaggiamento tipico. Guida lo sciame, è passiva finché non viene colpita e spara **razzi dritti** al primo pilota che l’ha colpita.
- **Dormant Pulse**: una Paragon a piena forza, con laser pesanti dello stesso genere, ciascuno dei quali colpisce il doppio di uno della Force, e razzi propri. Una Pulse ha meno laser della Force, quindi la sua raffica intera è più grande di quella della Force, ma non il doppio (i numeri sono più sotto). Le Pulse volano vicino alla Force, e quando la Force viene distrutta una di loro prende il comando.

Sono passive: non attaccano mai un pilota. Se ne colpisci una, le altre vicine si uniscono allo scontro contro il primo pilota che l’ha colpita.

## Come va lo scontro {#how-the-fight-goes}

- **Trovalo.** Tutto il mondo viene avvisato quando compare, e un segnalino lo mostra sulle mappe dei settori pericolosi e sulla mappa galattica. Resta su una mappa per il tempo indicato nell’elenco *In breve*, poi vola alla porta di un altro settore pericoloso e salta; non prende mai una porta che esca dai settori pericolosi e non entra mai nell’anello del buco nero. Vola alla velocità della sua nave più lenta e, come un pilota, non inizia né termina un salto sotto il fuoco. Dal giorno 11 della stagione compare prima appena fuori dalla zona del [Dormant Swamp](/wiki/03-Mechanics/Dormant-Swamp.md), dove un gruppo può aspettarlo lontano dai cannoni della palude, e poi esce in volo da un portale di `DS-4`.
- **Da soli, o in pochi, non si batte.** Otto piloti di livello 8 su Paragon con munizioni x2 o x4 lo distruggono in circa un minuto in Alpha, perdendo al massimo una nave; una Paragon da sola viene distrutta, e così tre o quattro con munizioni x2. Gli sciami di Beta e Gamma sono più forti ([Mondi](/wiki/05-Swarms/Swarms.md#the-worlds)), quindi quei mondi richiedono gruppi più grandi.
- **I suoi laser decidono lo scontro.** Insieme possono distruggere una Paragon in meno di un minuto, e perfino una con i migliori scudi in meno di due, razzi o non razzi: porta il tuo danno in fretta, con i migliori scudi che hai.
- **Nave per nave.** Ogni nave ha il suo scafo e la sua ricompensa, quindi la Force o una Pulse può essere distrutta per prima. Lo sciame viene sostituito solo quando è distrutto per intero, dopo il tempo indicato nell’elenco *In breve*.

## Le tre fasi del capo {#the-leaders-three-steps}

<!-- mob-ladder:begin -->
<!-- Generated from server/Resources/MobAbilities.json (and the client's locales/<language>/mobs.toml) by scripts/mob-abilities-wiki.sh: don't edit by hand. -->

Il suo scontro ha tre fasi ([come funzionano](/wiki/03-Mechanics/Special-Abilities.md#the-bosses-three-steps)); ognuna avviene una volta.

- **All’inizio**: Subisce solo 70% di ogni colpo finché uno dei suoi Dormant Pulses è vivo.
- **Sotto i due terzi**: I suoi Dormant Pulses sparano un razzo ogni 2,5 s per 15 s.
- **Sotto un terzo**: Finché tutti i suoi Dormant Pulses sono vivi, lo riparano di 5% del suo scafo al secondo per 6 s.

<!-- mob-ladder:end -->

## Ricompense e bottino {#rewards-and-drops}

Ogni nave paga per sé, in base al danno che ha subito ([come paga l’abbattimento di un boss](/wiki/05-Swarms/Swarms.md#how-a-boss-kill-pays)), e ognuna lascia una cassa per il pilota che le ha inflitto più danno. La **cassa della Force** è il premio: moltissime munizioni x3 e x4, razzi Epici di un solo tipo e, ogni tanto, un N.I.K.E. o un N.U.K.E. Le **Pulse** possono lasciare una Ancient Control Unit, un Power Core o Dark Matter. Un minuto di scontro con lo sciame paga più di un minuto di scontro con il Crystalys, l’alieno meglio pagato. Dal giorno 11 della stagione ogni nave paga il doppio (vedi l’elenco *In breve*); le casse sono le stesse.

## I valori {#the-numbers}

I valori delle navi dello sciame nei tre mondi ([Mondi](/wiki/05-Swarms/Swarms.md#the-worlds)). I crediti, il Thulium, l’XP e l’onore delle tabelle sono la ricompensa precedente al giorno 11 della stagione; da quel giorno un abbattimento paga il doppio.

<!-- dormant-members:begin -->
<!-- Generated from server/Resources/Swarms.json (and Rockets.json, Values/ranking-config.json, Data/Seeds/items.json) by scripts/swarms-wiki.sh: don't edit by hand. -->

### Dormant Force

Base: Wraith; rispetto all’originale, scafo 100% e danno dei laser 300%; velocità e portata sono quelle della nave di partenza. Spara un razzo dritto ogni 5 s: [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets).

| | Alpha | Beta | Gamma |
| :--- | ---: | ---: | ---: |
| Scafo | {{guide:vitals.hull@Dormant Force#1}} | {{guide:vitals.hull@Dormant Force#2}} | {{guide:vitals.hull@Dormant Force#3}} |
| Scudo | {{guide:vitals.shield@Dormant Force#1}} | {{guide:vitals.shield@Dormant Force#2}} | {{guide:vitals.shield@Dormant Force#3}} |
| Danno dei laser (una raffica al secondo) | {{guide:vitals.dps@Dormant Force#1}} | {{guide:vitals.dps@Dormant Force#2}} | {{guide:vitals.dps@Dormant Force#3}} |
| Velocità | {{guide:vitals.speed@Dormant Force#1}} | {{guide:vitals.speed@Dormant Force#2}} | {{guide:vitals.speed@Dormant Force#3}} |
| Portata dei laser | 800 | 800 | 800 |
| Raggio di aggressione | solo se attaccato | solo se attaccato | solo se attaccato |
| Danno dei razzi, al massimo | {{guide:behaviour.ability:rocket.damage@Dormant Force#1}} | {{guide:behaviour.ability:rocket.damage@Dormant Force#2}} | {{guide:behaviour.ability:rocket.damage@Dormant Force#3}} |
| Crediti | {{guide:spoils.pay.credits@Dormant Force#1}} | {{guide:spoils.pay.credits@Dormant Force#2}} | {{guide:spoils.pay.credits@Dormant Force#3}} |
| Thulium | {{guide:spoils.pay.thulium@Dormant Force#1}} | {{guide:spoils.pay.thulium@Dormant Force#2}} | {{guide:spoils.pay.thulium@Dormant Force#3}} |
| Esperienza (XP) | {{guide:spoils.pay.experience@Dormant Force#1}} | {{guide:spoils.pay.experience@Dormant Force#2}} | {{guide:spoils.pay.experience@Dormant Force#3}} |
| Onore | {{guide:spoils.pay.honor@Dormant Force#1}} | {{guide:spoils.pay.honor@Dormant Force#2}} | {{guide:spoils.pay.honor@Dormant Force#3}} |
| Punti PvE per abbattimento | 25 | 25 | 25 |

**Bottino**: una cassa, per il pilota che ha inflitto più danno.

| Oggetto |
| :--- |
| {{guide:spoils.box@Dormant Force#1;Dormant Force#2;Dormant Force#3}} |

### Dormant Pulse

Base: Paragon; rispetto all’originale, scafo 100% e danno dei laser 600%; velocità e portata sono quelle della nave di partenza. Spara un razzo dritto ogni 5 s: [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets).

| | Alpha | Beta | Gamma |
| :--- | ---: | ---: | ---: |
| Scafo | {{guide:vitals.hull@Dormant Pulse#1}} | {{guide:vitals.hull@Dormant Pulse#2}} | {{guide:vitals.hull@Dormant Pulse#3}} |
| Scudo | {{guide:vitals.shield@Dormant Pulse#1}} | {{guide:vitals.shield@Dormant Pulse#2}} | {{guide:vitals.shield@Dormant Pulse#3}} |
| Danno dei laser (una raffica al secondo) | {{guide:vitals.dps@Dormant Pulse#1}} | {{guide:vitals.dps@Dormant Pulse#2}} | {{guide:vitals.dps@Dormant Pulse#3}} |
| Velocità | {{guide:vitals.speed@Dormant Pulse#1}} | {{guide:vitals.speed@Dormant Pulse#2}} | {{guide:vitals.speed@Dormant Pulse#3}} |
| Portata dei laser | 800 | 800 | 800 |
| Raggio di aggressione | solo se attaccato | solo se attaccato | solo se attaccato |
| Danno dei razzi, al massimo | {{guide:behaviour.ability:rocket.damage@Dormant Pulse#1}} | {{guide:behaviour.ability:rocket.damage@Dormant Pulse#2}} | {{guide:behaviour.ability:rocket.damage@Dormant Pulse#3}} |
| Crediti | {{guide:spoils.pay.credits@Dormant Pulse#1}} | {{guide:spoils.pay.credits@Dormant Pulse#2}} | {{guide:spoils.pay.credits@Dormant Pulse#3}} |
| Thulium | {{guide:spoils.pay.thulium@Dormant Pulse#1}} | {{guide:spoils.pay.thulium@Dormant Pulse#2}} | {{guide:spoils.pay.thulium@Dormant Pulse#3}} |
| Esperienza (XP) | {{guide:spoils.pay.experience@Dormant Pulse#1}} | {{guide:spoils.pay.experience@Dormant Pulse#2}} | {{guide:spoils.pay.experience@Dormant Pulse#3}} |
| Onore | {{guide:spoils.pay.honor@Dormant Pulse#1}} | {{guide:spoils.pay.honor@Dormant Pulse#2}} | {{guide:spoils.pay.honor@Dormant Pulse#3}} |
| Punti PvE per abbattimento | 11 | 11 | 11 |

**Bottino**: una cassa, per il pilota che ha inflitto più danno.

| Oggetto |
| :--- |
| {{guide:spoils.box@Dormant Pulse#1;Dormant Pulse#2;Dormant Pulse#3}} |

<!-- dormant-members:end -->
