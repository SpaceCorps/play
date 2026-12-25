<!-- wiki-i18n source: 2fd2ae37d0a1a10c -->
<!-- wiki-i18n title: Baia moduli -->
# Baia moduli {#module-bay}

Ogni tipo di nave ha una **griglia moduli**. Il livello nave ne apre le celle, e dentro ci installi i **moduli**. Un modulo è un oggetto che dà un bonus alla tua nave finché resta nella griglia. Apri l’[Hangar](/wiki/03-Mechanics/Hangar.md) alla stazione e scegli la vista **Moduli**. La vista compare quando il tuo server ha la baia moduli, e la finestra dell’Hangar in volo non ce l’ha: i moduli si cambiano da attraccati.

<!-- wiki-search: modulo; moduli; baia moduli; griglia; cella; celle; livello nave; xp nave; sigillo; sigillo di gruppo; sigillo del clan; stile di gioco; plating bar; flux cell; heartshard -->

## Una griglia per ogni tipo di nave {#one-grid-for-each-hull}

C’è una griglia per ognuno dei nove tipi di nave. Tutte le navi di un tipo la condividono, qualunque sia il loro progetto: una Wraith RAPTOR usa la griglia della Wraith, la Protosaur quella della Protos e ogni livello della Miyuki quella della Miyuki. Le due configurazioni di una nave usano la stessa griglia.

Una griglia parte con poche celle aperte al centro. Le altre sono chiuse, tranne le rocce, che non ospitano mai nulla. Alcune celle portano un [sigillo](#seals).

| Tipo di nave | Celle iniziali | Livello nave massimo | Costo di tutte | Rocce | Sigilli di gruppo | Sigilli del clan |
| :--- | ---: | ---: | :--- | ---: | ---: | ---: |
| Protos | 4 | 11 | 81.000 Thulium | 1 | 1 | 0 |
| Kitefin | 4 | 22 | 198.000 Thulium, 6 Heartshards | 1 | 1 | 1 |
| Ostirion | 5 | 26 | 246.000 Thulium, 9 Heartshards | 2 | 1 | 1 |
| Nomad | 5 | 35 | 351.000 Thulium, 16 Heartshards | 3 | 2 | 2 |
| Paragon | 6 | 42 | 474.000 Thulium, 25 Heartshards | 4 | 2 | 2 |
| Storm | 6 | 38 | 408.000 Thulium, 18 Heartshards | 2 | 1 | 2 |
| Miyuki | 8 | 38 | 405.000 Thulium, 20 Heartshards | 4 | 2 | 2 |
| Ironclad | 8 | 50 | 579.000 Thulium, 28 Heartshards | 4 | 2 | 2 |
| Wraith | 8 | 42 | 498.000 Thulium, 28 Heartshards | 6 | 2 | 2 |

## Livello nave e XP nave {#ship-level}

Ogni tipo di nave ha il suo **livello nave**. Cresce con la **XP nave**: quando ricevi XP mentre piloti una nave di un tipo, quel tipo riceve la stessa quantità come XP nave. Valgono le uccisioni di alieni, i dungeon completati, le ricompense delle [porte solo](/wiki/03-Mechanics/Solo-Gates.md) e la prima luce di una Lanterna nel [Deep Void](/wiki/03-Mechanics/Deep-Void.md). Le ricompense delle missioni, la spedizione e il piatto di un gruppo non danno XP nave.

## Aprire le celle {#opening-cells}

Ogni livello nave ti lascia aprire **una** cella chiusa. Scegli tu quale, ma deve toccare con un lato una cella aperta. Premi **Apri celle**, scegli una cella illuminata e conferma. Una cella aperta resta aperta: non si può richiudere né rimborsare.

Una cella costa di più quanto più è lontana dalle celle iniziali:

| Passi dalle celle iniziali | Prezzo |
| ---: | :--- |
| 1 | 6.000 Thulium |
| 2 | 9.000 Thulium |
| 3 | 12.000 Thulium e 1 Heartshard |
| 4 | 15.000 Thulium e 1 Heartshard |
| 5 | 18.000 Thulium e 1 Heartshard |
| 6 | 21.000 Thulium e 1 Heartshard |

Gli Heartshard arrivano, tra l’altro, dai [dungeon](/wiki/03-Mechanics/Dungeons.md) e dalle [porte solo](/wiki/03-Mechanics/Solo-Gates.md). Se non puoi pagare, non ti viene tolto nulla.

## Ottenere i moduli {#getting-modules}

Un modulo si fabbrica come il resto dell’equipaggiamento:

1. Ricercalo al [Centro ricerche](/wiki/03-Mechanics/Research.md).
2. Crealo in Assemblaggio. Richiede Credits, Thulium e tempo, nessun materiale.
3. Se vuoi, potenzialo alla [Forgia](/wiki/06-Items/Forge.md). Un modulo forgiato vale fino al 15% in più.

I pulsanti **Ricerca**, **Crea** e **Forgia** di un modulo nella baia ti ci portano. Un modulo non si consuma mai. Non si impila, non si può vendere all’Asta e non cade dai container.

## Installare i moduli {#fitting-modules}

I tuoi moduli liberi sono elencati accanto alla griglia.

- **Con il mouse:** trascina un modulo sulla griglia, oppure cliccalo e poi clicca una cella. **R** (per impostazione predefinita) o il clic destro lo ruota, **M** (per impostazione predefinita) lo riflette ed **Esc** lo posa. Puoi cambiare entrambi i tasti in **Impostazioni › Comandi**.
- **Con il dito:** tocca un modulo, tocca una cella per vedere dove starebbe, poi toccala di nuovo per metterlo.

Un modulo entra solo in celle aperte non coperte da altri moduli. Il gioco mostra in rosso dove non può stare. Clicca un modulo installato per usare **Sposta** o **Togli**.

Un modulo sta in una sola griglia alla volta. Per usarlo su un altro tipo di nave, toglilo prima. Puoi installare tutte le copie di un modulo che possiedi e che ci stanno, ma quando le copie di un modulo sommano più di +20%, ogni copia in più conta meno (vedi [Molte copie di un modulo](#many-copies)). Un modulo nel Deposito di trasporto non si può installare. Nell’inventario dell’Hangar, un modulo che sta in una griglia porta il segno della griglia. Finché resta lì non si può buttare via, consumare in un’unione alla Forgia né mettere nel Deposito di trasporto.

## I quattordici moduli {#the-fourteen-modules}

Ci sono quattro tipi di modulo: **Scafo**, **Arma**, **Propulsore** e **Relè**. Ogni modulo ha una forma. Il suo bonus è il bonus per cella, per il numero di celle, per il fattore della forma. Le forme scomode sono più difficili da sistemare e hanno un fattore più alto.

| Modulo | Tipo | Forma (celle) | Fattore forma | Bonus per cella |
| :--- | :--- | :--- | ---: | :--- |
| Plating Bar | Scafo | I (4) | 1,25 | +2% scafo massimo |
| Shield Block | Scafo | O (4) | 1,25 | +2% capacità dello scudo |
| Absorber T | Scafo | T (4) | 1,4 | +1% dell’assorbimento proprio degli scudi |
| Shield Pip | Scafo | Singola (1) | 1,0 | +2% capacità dello scudo |
| Focus Lens | Arma | L (4) | 1,35 | +1,5% danno laser |
| Crit Coil | Arma | S (4) | 1,5 | +1% probabilità di critico |
| Penetrator | Arma | Linea (3) | 1,15 | +1,5% penetrazione degli scudi |
| Drive Line | Propulsore | Linea (3) | 1,15 | +2% velocità |
| Loop Engine | Propulsore | T (4) | 1,4 | -2% ricarica delle abilità |
| Evasion Fin | Propulsore | Angolo (3) | 1,2 | +0,8% schivata |
| Flux Cell | Relè | O (4) | 1,25 | +8 Flux massimo |
| Mender | Relè | S (4) | 1,5 | +4% cure effettuate |
| Regen Coil | Relè | Domino (2) | 1,1 | +0,3 Flux al secondo |
| Aura Bar | Relè | I (4) | 1,25 | le navi del tuo gruppo entro 800 unità rigenerano 0,25% di scudo al secondo |

Un Plating Bar, per esempio, dà 2% x 4 x 1,25 = 10% di scafo massimo. L’elenco **Effetti** accanto alla griglia somma tutto ciò che è installato.

L’**Aura Bar** è un modulo di gruppo. Ogni nave del tuo gruppo entro 800 unità dalla tua nave, compresa la tua, rigenera ogni secondo quella quota del proprio scudo massimo, anche in combattimento. Gli Aura Bar di una stessa nave si sommano, le aure di piloti diversi no: una nave riceve solo l’aura più forte a portata, quindi dieci piloti con Aura Bar danno a un gruppo un’aura, non dieci. Ogni Aura Bar in più aggiunge comunque qualcosa, ma sempre meno: i primi 2,5% al secondo contano per intero, di ciò che sta tra il 2,5% e il 5% al secondo conta il 50%, di ciò che sta oltre il 5% al secondo conta il 25%. Il bonus di una riga piena conta prima di questo, quindi una riga piena vale ancora la pena. Lo stesso vale nelle partite di Arena e Ranked, dove una nave da sola nella sua squadra riceve la propria aura.

## Molte copie di un modulo {#many-copies}

Le copie di un modulo contano per intero fino a **+20%** (20 punti per probabilità di critico e schivata). È la somma di tutte le copie, dopo celle, fattore forma, righe piene e Forgia. Oltre +20% ogni copia in più aggiunge sempre meno, e la somma è al massimo **+30%**. Una riduzione conta allo stesso modo per la sua entità: la riduzione di ricarica del Loop Engine non supera mai -30%.

Per esempio, quattro Plating Bar sommano +40% di scafo massimo e la tua nave ottiene +28,6%. Per quante ne installi, la somma non supera mai +30%.

- L’elenco **Effetti** accanto alla griglia mostra il valore che la nave ottiene davvero. Una riga finisce con «(limitato)» quando le copie di un modulo dietro di essa superano +20%.
- Moduli diversi si sommano ancora. La capacità degli scudi è l’unico bonus che danno due moduli (Shield Block e Shield Pip), quindi insieme possono arrivare a quasi +60%.
- Flux Cell e Regen Coil danno una quantità di Flux, quindi si contano rispetto alla base della nave: 100 Flux più un bonus del tipo di nave (un Wraith ha 125) per il Flux Cell, 2 Flux al secondo per il Regen Coil. Fino a +20% di quella base la somma conta per intero e al massimo vale +30% di essa; ciò che aggiungono gli attributi del tuo pilota va oltre. Un solo Flux Cell su un Wraith (+40 Flux) conta già come +33,7 Flux.
- L’Aura Bar dà un ritmo suo, e questa regola non lo riguarda.

## Righe piene {#full-rows}

Una riga è **piena** quando ogni sua cella, rocce escluse, è coperta da un modulo. Un sigillo chiuso nella riga le impedisce di essere piena.

- Una riga piena dà **+10%** a ogni modulo che contiene.
- Se tutti i moduli della riga piena sono dello stesso tipo, dà invece **+20%**.
- Una riga piena che contiene una roccia dà solo la **metà**: **+5%**, o **+10%** se tutti i suoi moduli sono dello stesso tipo. Una roccia o più, è sempre la stessa metà.
- Un modulo che sta in più righe piene riceve la migliore, una volta sola.

Il Plating Bar di prima, in una riga piena di moduli scafo senza rocce, dà 12% di scafo massimo. In una riga piena con una roccia ne dà 11%.

## Stile di gioco {#play-style}

La griglia dà un nome allo stile di gioco della tua nave in base ai tipi di modulo che porta. Conta il tipo che copre più celle. Conta anche un secondo tipo se ne copre almeno la metà. È solo un nome e non cambia nessun numero.

| Tipi | Stile di gioco |
| :--- | :--- |
| Scafo | Baluardo |
| Arma | Attaccante |
| Propulsore | Esploratore |
| Relè | Medico |
| Scafo e Arma | Avanguardia |
| Scafo e Propulsore | Ariete |
| Scafo e Relè | Custode |
| Arma e Propulsore | Predone |
| Arma e Relè | Batteria |
| Propulsore e Relè | Ancora di salvezza |

## Sigilli {#seals}

Una cella sigillata non si apre con un livello nave. Un sigillo si apre solo per il tipo di nave che pilotavi quando l’hai guadagnato, quindi ogni tipo richiede la sua partita.

- I **sigilli di gruppo** si aprono quando completi lo stadio 3 di un [dungeon](/03-Mechanics/Dungeons.md) entro il limite di tempo (165 minuti) e vieni [pagato per quel completamento](/03-Mechanics/Dungeons.md#who-is-paid). Un completamento che non ti paga nulla, come un secondo stadio 3 nello stesso giorno UTC, non apre nulla. I sigilli si aprono sul tipo di nave che hai pilotato più a lungo nella partita del dungeon, e tutti i sigilli di gruppo di quel tipo di nave si aprono insieme.
- I **sigilli del clan** si aprono quando un [custode del clan](/wiki/03-Mechanics/Clans.md#clan-wardens) viene distrutto e hai inflitto almeno lo 0,1% del danno. Tutti i sigilli del clan del tipo di nave si aprono insieme.

Una cella con il sigillo aperto si usa come ogni altra cella aperta. Resta aperta se lasci il clan.

## Il reset {#the-wipe}

Il [reset](/wiki/03-Mechanics/Wipe-Timeline.md) conserva la tua XP nave, le celle aperte, i tuoi sigilli e tutti i moduli, nella griglia o nell’inventario.
