<!-- wiki-i18n source: ac0b49af3a6d25a4 -->
<!-- wiki-i18n title: Scudi -->
# Meccaniche degli scudi {#shield-mechanics}

Gli scudi assorbono la maggior parte del danno in arrivo e proteggono lo scafo della tua nave dai danni diretti.

## Calcolo degli scudi {#shield-calculations}

I parametri finali dello scudo della tua nave si calcolano così:

\[\text{Capacità finale dello scudo} = \text{Capacità base totale} \times (1,0 + \text{Percentuale totale del bonus scudo})\]
\[\text{Velocità di ricarica finale dello scudo} = \text{Ricarica base totale} \times (1,0 + \text{Percentuale totale del bonus scudo})\]

### 1. Efficienza degli slot e rendimenti decrescenti {#1-slot-efficiency-diminishing-returns}

Come per i motori, gli scudi equipaggiati (e i generatori ibridi) vengono ordinati dal migliore e soggetti all’efficienza dello slot (principale: 100%, di supporto: 75%, ausiliario: 50%, lo slot di un drone: 100%, come uno slot principale) e a una curva di rendimenti decrescenti basata sulla loro posizione. Uno scudo viene classificato in base a ciò che conta di lui: la sua capacità per la quota del suo slot. La ricarica ha un proprio ordine (il suo valore per la quota dello slot), e contano i **quattro migliori** bonus scudo. Uno scudo su uno dei tuoi [droni](/wiki/03-Mechanics/Drones.md) viene classificato insieme a quelli della nave:

- **Dal 1º al 4º scudo**: **100%** (1,0) di efficienza marginale.
- **5º scudo**: **85%** (0,85) di efficienza marginale.
- **6º scudo**: **70%** (0,70) di efficienza marginale.
- **7º scudo**: **55%** (0,55) di efficienza marginale.
- **8º e oltre**: **50%** (0,50) di efficienza marginale. (Fino alla versione 0.4.7 era il 25%, come per i motori; i motori restano al 25%, vedi [Velocità](/wiki/03-Mechanics/Speed.md).)

**Aggiungere non abbassa mai il tuo scudo.** Aggiungere uno scudo o una cella scudo non abbassa mai la tua capacità scudo né la tua ricarica: ogni numero viene ordinato dal migliore in base a ciò che conta, quindi un pezzo nuovo prende il posto che si merita. L’assorbimento è la media dei tuoi scudi, quindi lo abbassa un nuovo scudo più debole della tua media; una cella mai.

**L’hangar lo mostra.** Uno scudo, un motore o un nucleo adattivo che non conta con tutta la sua forza porta una piccola percentuale sul suo slot (per esempio `64%`: il 5º scudo, all’85%, in uno slot di supporto, al 75%), e passandoci sopra il cursore compare il dettaglio. Passa il cursore sulle caselle Scudi e Velocità delle statistiche di combattimento per vedere i tuoi oggetti per posizione e quanto conterebbe uno in più. La finestra Nave in volo mostra le stesse liste quando passi il cursore sulla sua barra dello scudo e sulla velocità.

### 2. Assorbimento dello scudo (ripartizione del danno) {#2-shield-absorbance-damage-split-}

L’assorbimento è la quota di ogni colpo che viene presa dai tuoi scudi; il resto va direttamente ai punti scafo.
- **Per scudo**: l’assorbimento di uno scudo più quello delle celle scudo montate al suo interno. Uno scudo da solo ha **dal 45 al 55%** (Light 45%, Basic 50%, Heavy 55%); ogni cella aggiunge da 3 a 12 punti (Capacity Shield Cell da I a IV +3%, +4%, +5%, +6%; Absorption Shield Cell da I a IV +6%, +8%, +10%, +12%).
- **Assorbimento medio**: l’assorbimento della tua nave è la semplice media degli scudi negli slot principali, di supporto e ausiliari e sui tuoi droni. I Nuclei adattivi non hanno un assorbimento proprio e non contano nella media (le celle in un Nucleo adattivo aggiungono solo capacità e ricarica). Senza uno scudo equipaggiato il tuo assorbimento è 0%: lo scafo subisce ogni colpo, e i punti scudo delle celle in un Nucleo adattivo restano inutilizzati, quindi monta anche uno scudo.
- **Il massimo di serie è l’91%**: il miglior scudo con le migliori celle, un Heavy Shield Core con tre Absorption Shield Cell IV in ogni slot. Mescolare scudi più deboli abbassa la media. Nessun potenziamento dell’Emporio e nessun bonus della Forgia fa parte di quel numero.
- **Esempio**: un Basic Shield Core (50%) con due Absorption Shield Cell I fa il 62%; aggiungi un Light Shield Core (45%) e la media è 53,5%.
- **La statistica non ha un tetto del 100%.** È ciò che gli scudi prenderebbero di un colpo, prima che venga tolta la *penetrazione dello scudo* dell’attaccante, quindi una nave può arrivare oltre un colpo intero: con il 112% gli scudi prendono comunque un colpo intero da un attaccante con una penetrazione fino al 12%.

#### Penetrazione dello scudo {#shield-penetration}

Alcuni attacchi hanno una **penetrazione dello scudo**: punti che vengono tolti al tuo assorbimento per quel colpo. La quota che prendono i tuoi scudi è

\[\text{Quota dello scudo} = \text{clamp}(\text{Assorbimento} - \text{Penetrazione},\ 0,\ 100\%)\]

- Gli scudi prendono al massimo `round(damage x share)` del colpo; lo scafo prende il resto. Uno scudo troppo basso per la sua quota passa la differenza ai punti scafo, e se gli scudi sono a 0 tutto il danno colpisce direttamente i punti scafo.
- **Da dove viene la penetrazione**: dalla *penetrazione dello scudo* di un razzo diretto (Lancet I 10%, Lancet II 25%, Lancet III 35%, Rivet I 5%, Rivet II 25%, Rivet III 35%, N.I.K.E. 35%; le esplosioni ad area non ne hanno, vedi [Razzi](/wiki/06-Items/Rockets.md)) e da quella delle munizioni laser (Ultra Core 5%, Experimental Fusion Core 10%; vedi [Laser e munizioni](/wiki/06-Items/Lasers.md)). Gli alieni non ne hanno, e nemmeno le munizioni x1 e x2. Un colpo laser toglie anche i Penetration Amp dei laser di chi spara (da +5,6% a +24% per slot, dal tier I al V, la media dei suoi laser) e la penetrazione di una formazione di droni (Gemini +12%; lo Stiletto dà +25% solo a un razzo diretto); un razzo diretto somma quella della formazione alla propria. **Niente limita il totale**: gli scudi prendono l’assorbimento meno tutto questo, fino a non prendere nulla del colpo ([come si somma un colpo laser](/wiki/06-Items/Lasers.md#shield-penetration-of-a-laser-hit)).
- **Esempi**: con un assorbimento dell’91% contro un Lancet III (35%) gli scudi prendono il 56% del colpo, lo scafo il 44%. Con il 100%: 65% e 35%. Con il 112% contro una penetrazione del 12%: tutto il colpo. Con il 45% (un Light Shield Core da solo) contro il 35%: il 10% sullo scudo, il resto sullo scafo. Un razzo da solo non penetra completamente alcun nucleo, ma un Lancet III con uno Stiletto (35% + 25% = 60%) non lascia nulla del colpo a un Light Shield Core da solo (45%), e così fa il miglior laser (82%): contro quel laser il miglior scudo (91%) prende il 9% del colpo e lo scafo il 91%.
- Gli alieni non hanno una statistica di assorbimento: ripartiscono ogni colpo 85% / 15%, meno la penetrazione del colpo. Le creature della Deep Void sono l’eccezione: ripartiscono ogni colpo 95% / 5%.
- Il danno di una Siphon Battery esce solo dallo scudo: assorbimento e penetrazione non c’entrano.

**Dove gli scudi non prendono nulla.** Una penetrazione pari o superiore all’assorbimento non lascia agli scudi nulla del colpo: lo scafo prende tutto. La tabella mostra quanto prendono gli scudi di un colpo del miglior laser (82%; con una Antimatter Battery al posto dell’Experimental Fusion Core diventa 92% con danno x3) e del miglior razzo diretto (un Lancet III o un Rivet III con uno Stiletto, 60%):

| Scudo | Assorbimento | Gli scudi prendono, miglior laser (82%) | Gli scudi prendono, miglior razzo diretto (60%) |
| :--- | ---: | ---: | ---: |
| Light Shield Core | 45% | 0% | 0% |
| Basic Shield Core | 50% | 0% | 0% |
| Heavy Shield Core | 55% | 0% | 0% |
| Il miglior scudo di serie | 91% | 9% | 31% |
| Uno scudo al 100% | 100% | 18% | 40% |
| Uno scudo al 120% | 120% | 38% | 60% |

#### Raggiungere e superare il 100% {#reaching-and-passing-100-}

- **Di serie**: al massimo l’91% (vedi sopra).
- **Shield Absorbance Boost**: un potenziamento permanente dell’Emporio acquistato con i punti reset, **+0,1 punti per livello, al massimo +10 punti** (100 livelli, 25 PR ciascuno). Aggiunge punti fissi all’assorbimento della tua nave, gli stessi su qualsiasi nave con uno scudo: l’91% diventa 91,4% con 4 livelli (100 PR), e il 45% di un Light Shield Core diventa 46,2% con 12 livelli (300 PR). Una nave senza scudo equipaggiato resta allo 0%. I 100 livelli costano 2.500 PR, un obiettivo da più reset: le fonti di punti reset (i traguardi degli abbattimenti, le missioni e le cinque ricerche Dormant Knowledge) pagano fino a 1.105 PR per reset e ricominciano a ogni reset, il tuo grado ne aggiunge da 5 a 400 al reset, e 1.105 comprano 44 livelli, +4,4 punti. Vedi [Stagione e punti reset](/wiki/03-Mechanics/Wipe-Timeline.md#cross-season-progression-permanent-buffs-).
- **Forgia**: scudi e celle scudo possono ricevere un bonus di **assorbimento**, che moltiplica la statistica: +5% su uno scudo al 55% sono +2,75 punti. Il miglior set Ascendente forgiato al massimo (nucleo e tre celle, ogni bonus uscito al valore più alto, +15%) aggiunge fino a 13,65 punti, circa 11 in media (vedi [La Forgia](/wiki/06-Items/Forge.md)).
- **Absorber T**: questo modulo della [Baia moduli](/wiki/03-Mechanics/Module-Bay.md) moltiplica l’assorbimento degli scudi prima che si sommino i punti fissi: +5,6% su uno scudo al 50% sono +2,8 punti. Più copie contano per intero fino a +20%, e al massimo per +30%. Non è nelle cifre di **Insieme**.
- **Field Theory**: la ricerca Pilota Field Theory I, II e III ([Ricerca](/wiki/03-Mechanics/Research.md#pilot-technologies)) aggiunge **+4, +7 e +10 punti** all’assorbimento di tutte le tue navi, in tutto e non ogni livello sopra il precedente, in cambio di crediti, Thulium e Dark Matter. Come il potenziamento dell’Emporio, sono punti fissi su qualsiasi nave con uno scudo, e restano dopo il reset.
- **Tecnologia degli scudi**: la [competenza del pilota](/wiki/03-Mechanics/Pilot-Skills.md#the-stats) aggiunge fino a **+5 punti** al livello 100 all’assorbimento che la tua nave ha da tutto quanto sopra, senza alcun tetto sul totale: una nave al 119% arriva al 124%, e una nave senza scudo equipaggiato resta allo 0%. Non è nelle cifre di **Insieme**.
- **Insieme**: l’91% di serie, +4,4 punti di potenziamento (i 1.105 punti reset di un reset), fino a +13,65 punti di bonus della Forgia e +10 punti di Field Theory III fanno **119,05%** al massimo dopo un reset su una nave semplice, senza [design](/wiki/03-Mechanics/Ship-Designs.md) né [formazione](/wiki/03-Mechanics/Formations.md); con tutti i 100 livelli del potenziamento (+10 punti, 2.500 PR) sarebbe il 124,65%. Un design con +10% di assorbimento dello scudo (il Paragon BUCKY, il Wraith ATARAXIS) o con +15% (l’Ironclad DUMA) e la formazione Rampart (+17%) moltiplicano l’assorbimento degli scudi prima che si sommino i punti fissi del potenziamento e di Field Theory; la stessa nave con il DUMA e la formazione Rampart arriva quindi al **155,21%** dopo un reset (160,81% con tutti i 100 livelli), e al 149,1% (154,7%) con un design da +10%. Ciascuno dei tre supera da solo il 100%: il potenziamento al limite e Field Theory III fanno 101%, un set Ascendente con tutti i valori al massimo il 104,65%; un set Ascendente insieme a Field Theory III arriva al 109–115%, e i livelli del potenziamento si aggiungono sopra. Tutte queste cifre contano solo le fonti dei punti reset, non i punti reset (da 5 a 400) che il tuo grado paga al reset e con cui si comprano altri livelli del potenziamento.

### Bonus agli scudi: capacità, assorbimento, ricarica {#shield-boosts-capacity-absorbance-recharge}

Ogni bonus agli scudi aumenta una delle tre statistiche e compare sotto il proprio tipo nella finestra Booster:

- **Capacità** (punti scudo massimi): Shield Wall Booster I e II e lo Shield Capacity Boost permanente.
- **Assorbimento** (la quota di un colpo che prendono i tuoi scudi): lo Shield Absorbance Boost permanente (+0,1 punti per livello, al massimo +10 punti) e la competenza del pilota Tecnologia degli scudi (fino a +5 punti).
- **Ricarica** (punti scudo ripristinati al secondo): lo Shield Regen Booster e la competenza del pilota Tecnologia degli scudi (fino a +50% al livello 100).

Per i numeri vedi [Booster](/wiki/06-Items/Boosters.md).

---

## Rigenerazione passiva dello scudo {#shield-passive-regeneration}

Gli scudi si rigenerano passivamente nel tempo per tenerti pronto al combattimento.

- **Impulso di rigenerazione**: se gli scudi sono sotto la capacità massima, ripristinano ogni secondo punti scudo pari alla tua velocità di ricarica.
- **Interruzione da combattimento (ritardo di 15 s)**: la rigenerazione si ferma quando subisci danni e riprende solo dopo **15 secondi** senza subirne. Le formazioni di droni Adamant e Redoubt ([Formazioni di droni](/wiki/03-Mechanics/Formations.md)) fanno eccezione: restituiscono scudo ogni secondo, anche in combattimento.
