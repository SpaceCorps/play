<!-- wiki-i18n source: a8d52b32f64bc29e -->
<!-- wiki-i18n title: Contenitori -->
# Contenitori {#containers}

<!-- wiki-search: contenitore; contenitori; cassa; lootbox; loot box; probabilità; percentuali; garanzia; pity; ruota; apertura; caveau; crogiolo; archivio; cilindro; rack; container; case; crate; odds; drop rate; vault; crucible; archive; canister -->

Un **contenitore** è un ritrovamento sigillato di Mission Control. Quando ne apri uno, il server estrae un premio da una tabella, e la probabilità di ogni premio di quella tabella è stampata in questa pagina. La pagina Contenitori del gioco mostra la stessa tabella.

**Conta il tuo livello all’apertura.** Le tabelle mostrano le ricompense di base. Salendo di livello ottieni più crediti, Thulium e rifornimenti. Alcune casse danno anche materiali del Deep Void e alcuni equipaggiamenti di grado IV passano al grado V. La pagina dei contenitori mostra le tue ricompense attuali. Probabilità e garanzie restano invariate. Ogni potenziamento dura fino a 4 volte il tempo indicato in base al tuo livello. Dal livello sedici, le ricompense rare di Dark Matter del Caveau dei campioni e del Cilindro di rilevamento includono anche 1 Void Alloy.

> [!NOTE]
> **I contenitori sono ricompense casuali, e le probabilità sono pubblicate qui.** Si guadagnano nel gioco e nessun contenitore viene venduto da solo. L’unica eccezione è l’Archivio cromatico, che contiene solo look: Premium ne porta 5 ogni mese. I giorni di Premium che arrivano come ricompensa non ne portano. Nessun contenitore può essere scambiato o regalato.

## Cos’è un contenitore {#what-a-container-is}

- **Guadagnato.** I contenitori si guadagnano nel gioco. Non c’è prezzo né chiave: il Negozio non li vende. L’unico altro modo sono i 5 archivi cromatici che Premium porta ogni mese (i giorni di Premium che arrivano come ricompensa non ne portano).
- **Solo tuo.** Un contenitore è legato al tuo account. Non puoi scambiarlo, darlo a un amico o metterlo all’[Asta](/wiki/03-Mechanics/Auction.md), e nemmeno ciò che dà un contenitore può essere messo lì.
- **Uguale per ogni pilota.** Premium non dà aperture in più né probabilità migliori. Premium porta 5 archivi cromatici ogni mese, e contengono solo look.
- **Conservato attraverso il reset.** Un contenitore che non hai aperto resta sul tuo account quando arriva il [reset](/wiki/03-Mechanics/Wipe-Timeline.md). Cosa fa il reset ai premi è sotto [Il reset](#the-wipe).
- **Aperto alla stazione.** Apri un contenitore da attraccato, nella pagina Contenitori. Il server estrae il premio quando premi Apri, e la pressione in sé non cambia nulla. Ciò che conta è spiegato in [Come viene scelto un premio](#how-a-prize-is-chosen).

## Da dove vengono i contenitori {#where-containers-come-from}

<!-- containers-sources:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

I contenitori ti arrivano in questi modi:

- Dagli admin del gioco
- Come ricompensa per il tuo rango al reset
- Nel calendario di accesso
- Per i traguardi
- Negli eventi
- Con ogni 30 giorni di Premium: 5 archivi cromatici, che contengono solo look

<!-- containers-sources:end -->

I Chroma Archive arrivano anche dal [Pass stagionale](/wiki/03-Mechanics/Season-Pass.md).

## I cinque contenitori {#the-five-containers}

<!-- containers-glance:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Contenitore | Cosa contiene | Adatto a | Chiude al reset | Garanzia | Premio più raro |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Caveau dei campioni (Specimen Vault)** | Un po’ di tutto: crediti, Thulium, munizioni, razzi, equipaggiamento, piastre, Dark Matter, booster e colori | Ogni pilota | Dal giorno 30 della stagione | Un premio di categoria Raro o migliore entro 10 aperture | 30 Day Premium Voucher: 0,020% |
| **Crogiolo della fonderia (Foundry Crucible)** | Munizioni, razzi, laser, amp, celle scudo, propulsori, equipaggiamento, Void Alloy e 5 navi | Livello 5 e oltre | Dal giorno 30 della stagione | Un premio di categoria Raro o migliore entro 8 aperture | nave: Wraith; Rocket Launcher II; 20 × Void Alloy: 0,020% ciascuno |
| **Archivio cromatico (Chroma Archive)** | Solo look: skin, colori, effetti della scia e aure | Ogni pilota | Resta aperto | Un premio di categoria Epico o migliore entro 12 aperture | Crystal Ice; Comet; Halo; Event Horizon; Accretion; Gravity Well; Singularity: 0,286% ciascuno |
| **Cilindro di rilevamento (Survey Canister)** | Minerale dello Skylab, piastre, Dark Matter, materiali del Deep Void, Cluster Chunks e Thulium | Nucleo 10 dello Skylab e oltre | Dal giorno 30 della stagione | Un premio di categoria Raro o migliore entro 8 aperture | 6 × Void Plate: 0,020% |
| **Rack dei reagenti (Reagent Rack)** | Booster, EMP Charges, Energetic Walls e munizioni | Livello 4 e oltre | Dal giorno 30 della stagione | Un premio di categoria Raro o migliore entro 10 aperture | 30 Day Premium Voucher: 0,020% |

<!-- containers-glance:end -->

**Adatto** è solo un consiglio: il gioco ti lascia aprire qualsiasi contenitore a qualsiasi livello.

## Categorie {#grades}

Ogni premio ha una **categoria**, una delle parole di rarità del gioco. La categoria è la prima cosa che decide l’estrazione. Sulla ruota è la cornice della tessera del premio, di un colore e di una forma, così il colore non è mai l’unico segno.

| Categoria | Colore | Forma |
| :--- | :--- | :--- |
| Comune | Grigio | Cerchio |
| Non comune | Verde | Quadrato |
| Raro | Blu | Rombo |
| Epico | Viola | Esagono |
| Mitico | Rosa | Stella |
| Leggendario | Oro | Diadema |

Ogni contenitore ha la sua probabilità per ogni categoria, esposta qui sotto. Ciò che possiedi non cambia mai la probabilità di una categoria.

## Caveau dei campioni (Specimen Vault) {#specimen-vault}

*Gli xeno-archivisti di Mission Control sigillano in un caveau numerato ogni ritrovamento che non sanno classificare sotto un unico campo e lo spediscono senza aprirlo. Nessuno alla stazione sa cosa contenga un caveau finché un pilota non rompe il sigillo.*

### Probabilità delle categorie {#specimen-vault-grades}

<!-- containers-specimen-vault-grades:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Categoria | Probabilità | Premi inclusi |
| :--- | ---: | ---: |
| Comune | 38,000% | 10 |
| Non comune | 38,000% | 10 |
| Raro | 17,000% | 8 |
| Epico | 5,500% | 7 |
| Mitico | 1,300% | 5 |
| Leggendario | 0,200% | 3 |

<!-- containers-specimen-vault-grades:end -->

### Ogni premio {#specimen-vault-prizes}

<!-- containers-specimen-vault-prizes:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Categoria | Premio | Probabilità |
| :--- | :--- | ---: |
| Comune | 50.000 crediti | 4,868% |
| Comune | 250 Thulium | 3,895% |
| Comune | 10.000 × Standard Battery | 3,895% |
| Comune | 500 × Advanced Plasma | 3,895% |
| Comune | 250 × Ultra Core | 2,921% |
| Comune | **Scorta di razzi I**: 100 di uno su 4, stessa probabilità: Ember I, Lancet I, Rivet I, Scatter I | 5,842% |
| Comune | **Polvere di forgia**: 1.500 × Daraxium + 1.500 × Nyxite | 2,921% |
| Comune | 4.000 × Ship Fragment | 2,921% |
| Comune | 1 h Experience Booster | 5,842% |
| Comune | 10 × Echo Shard | 1,000% |
| Non comune | 150.000 crediti | 5,763% |
| Non comune | 750 Thulium | 5,763% |
| Non comune | 750 × Ultra Core | 4,323% |
| Non comune | 340 × Experimental Fusion Core | 3,842% |
| Non comune | **Scorta di razzi II**: 190 di uno su 4, stessa probabilità: Ember II, Lancet II, Rivet II, Scatter II | 5,763% |
| Non comune | 10 × Velkonite Reinforced Plate | 3,842% |
| Non comune | 1 h Laser Damage Booster I | 3,842% |
| Non comune | **Campione di colore**: uno su 11, stessa probabilità: Cobalt, Indigo, Violet, Magenta, Crimson, Ember, Sunset, Gold, Emerald, Jade, Teal | 3,362% |
| Non comune | 25 × Echo Shard | 1,000% |
| Non comune | 20 × Lattice Shard | 0,500% |
| Raro | 400.000 crediti | 2,500% |
| Raro | 2.000 Thulium | 2,500% |
| Raro | 10 × Dark Matter | 1,500% |
| Raro | **Scorta di razzi III**: 400 di uno su 4, stessa probabilità: Ember III, Lancet III, Rivet III, Scatter III | 2,000% |
| Raro | 1.000 × Experimental Fusion Core | 1,500% |
| Raro | 9 × Orvium Reinforced Plate | 1,500% |
| Raro | 4 h Laser Damage Booster I | 1,500% |
| Raro | **Un pezzo di grado II**: uno su 4, stessa probabilità: Absorption Shield Cell II, Capacity Shield Cell II, Impulse Thruster II, Momentum Thruster II | 4,000% |
| Epico | 1.200.000 crediti | 1,123% |
| Epico | 6.000 Thulium | 1,124% |
| Epico | 30 × Dark Matter | 0,843% |
| Epico | 26 × Orvium Reinforced Plate | 0,843% |
| Epico | **Un pezzo di grado III**: uno su 5, stessa probabilità: Absorption Shield Cell III, Capacity Shield Cell III, Impulse Thruster III, Momentum Thruster III, Starfire-III | 1,217% |
| Epico | Heartshard | 0,100% |
| Epico | 1 Day Premium Voucher | 0,250% |
| Mitico | 18.000 Thulium | 0,382% |
| Mitico | 12 × Dark Matter Plate | 0,286% |
| Mitico | Helios Beam | 0,286% |
| Mitico | **Un amp di grado IV**: uno su 3, stessa probabilità: Damage Amp IV, Crit Amp IV, Penetration Amp IV | 0,286% |
| Mitico | 7 Day Premium Voucher | 0,060% |
| Leggendario | 60.000 Thulium | 0,090% |
| Leggendario | 12.000.000 crediti | 0,090% |
| Leggendario | 30 Day Premium Voucher | 0,020% |

<!-- containers-specimen-vault-prizes:end -->

Il **Campione di colore** dà un colore che non possiedi ancora. Se possiedi già tutti i colori del campione, paga invece Thulium di recupero ([Doppioni e recupero](#duplicates-and-salvage)).

### La garanzia {#specimen-vault-guarantee}

<!-- containers-specimen-vault-guarantee:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

- **Garanzia**: un premio di categoria Raro o migliore almeno una volta ogni 10 aperture
- **Probabilità di un premio di categoria Raro o migliore senza di essa**: 24,000%
- **Con la garanzia, su molte aperture**: 25,649%
- **Aperture imposte dalla garanzia**: 2,170%
- **Aperture tra due premi così, in media**: 3,899

<!-- containers-specimen-vault-guarantee:end -->

## Crogiolo della fonderia (Foundry Crucible) {#foundry-crucible}

*Le fonderie dei Dormant si sono raffreddate con l’ultima colata ancora nel crogiolo: munizioni, equipaggiamento montato e, nelle più profonde, uno scafo mai finito. Gli ingegneri di Mission Control hanno tagliato i crogioli dalle rovine e li consegnano ai piloti ancora sigillati, perché nessuno può dire quale contenga uno scafo.*

### Probabilità delle categorie {#foundry-crucible-grades}

<!-- containers-foundry-crucible-grades:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Categoria | Probabilità | Premi inclusi |
| :--- | ---: | ---: |
| Comune | 45,000% | 6 |
| Non comune | 30,000% | 7 |
| Raro | 16,000% | 6 |
| Epico | 6,500% | 7 |
| Mitico | 2,200% | 8 |
| Leggendario | 0,300% | 4 |

<!-- containers-foundry-crucible-grades:end -->

### Ogni premio {#foundry-crucible-prizes}

<!-- containers-foundry-crucible-prizes:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Categoria | Premio | Probabilità |
| :--- | :--- | ---: |
| Comune | 30.000 × Standard Battery | 7,000% |
| Comune | 1.500 × Advanced Plasma | 7,000% |
| Comune | 750 × Ultra Core | 7,000% |
| Comune | 340 × Experimental Fusion Core | 5,000% |
| Comune | **Scorta di razzi I**: 300 di uno su 4, stessa probabilità: Ember I, Lancet I, Rivet I, Scatter I | 11,000% |
| Comune | **Kit laser**: Quantum Laser II + Damage Amp I + Crit Amp I + Penetration Amp I | 8,000% |
| Non comune | 2.250 × Ultra Core | 4,500% |
| Non comune | 1.020 × Experimental Fusion Core | 4,500% |
| Non comune | **Scorta di razzi II**: 560 di uno su 4, stessa probabilità: Ember II, Lancet II, Rivet II, Scatter II | 8,500% |
| Non comune | Basic Shield Core | 4,500% |
| Non comune | **Trio di amp di grado II**: Damage Amp II + Crit Amp II + Penetration Amp II | 4,000% |
| Non comune | Repair Drone IV | 3,900% |
| Non comune | nave: Nomad | 0,100% |
| Raro | 1.800 × Experimental Fusion Core | 2,500% |
| Raro | **Scorta di razzi III**: 500 di uno su 4, stessa probabilità: Ember III, Lancet III, Rivet III, Scatter III | 3,000% |
| Raro | Quantum Laser III | 2,400% |
| Raro | **Un pezzo di grado II**: uno su 4, stessa probabilità: Absorption Shield Cell II, Capacity Shield Cell II, Impulse Thruster II, Momentum Thruster II | 4,500% |
| Raro | **Un amp di grado III**: uno su 3, stessa probabilità: Damage Amp III, Crit Amp III, Penetration Amp III | 3,500% |
| Raro | nave: Paragon | 0,100% |
| Epico | **Una cella o un propulsore di grado III**: uno su 4, stessa probabilità: Absorption Shield Cell III, Capacity Shield Cell III, Impulse Thruster III, Momentum Thruster III | 2,813% |
| Epico | Starfire-III | 1,125% |
| Epico | Heavy Shield Core | 1,125% |
| Epico | Cloaking CPU M | 0,937% |
| Epico | nave: Storm | 0,050% |
| Epico | nave: Ironclad | 0,050% |
| Epico | Laser Optics I | 0,400% |
| Mitico | Helios Beam | 0,476% |
| Mitico | **Una cella o un propulsore di grado IV**: uno su 4, stessa probabilità: Absorption Shield Cell IV, Capacity Shield Cell IV, Impulse Thruster IV, Momentum Thruster IV | 0,556% |
| Mitico | **Un amp di grado IV**: uno su 3, stessa probabilità: Damage Amp IV, Crit Amp IV, Penetration Amp IV | 0,381% |
| Mitico | Cloaking CPU L | 0,317% |
| Mitico | nave: Wraith | 0,020% |
| Mitico | Laser Optics II | 0,150% |
| Mitico | Auto-Rocket CPU | 0,150% |
| Mitico | 6 × Void Alloy | 0,150% |
| Leggendario | **Arsenale Helios**: Helios Beam + Damage Amp IV + Crit Amp IV + Penetration Amp IV | 0,130% |
| Leggendario | 50.000 Thulium | 0,130% |
| Leggendario | Rocket Launcher II | 0,020% |
| Leggendario | 20 × Void Alloy | 0,020% |

<!-- containers-foundry-crucible-prizes:end -->

Le navi sono elencate con le loro probabilità di base. Una nave che possiedi già non esce mai, quindi le tue probabilità possono differire un po’ da questa tabella: vedi [Le navi](#the-ships).

### La garanzia {#foundry-crucible-guarantee}

<!-- containers-foundry-crucible-guarantee:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

- **Garanzia**: un premio di categoria Raro o migliore almeno una volta ogni 8 aperture
- **Probabilità di un premio di categoria Raro o migliore senza di essa**: 25,000%
- **Con la garanzia, su molte aperture**: 27,781%
- **Aperture imposte dalla garanzia**: 3,708%
- **Aperture tra due premi così, in media**: 3,600

<!-- containers-foundry-crucible-guarantee:end -->

## Archivio cromatico (Chroma Archive) {#chroma-archive}

*I Dormant costruivano in cristallo viola-nero con venature violette, e i loro archivisti conservavano il colore in sottili lastre di vetro che ridipingono qualsiasi cosa vi venga premuta. Ogni Archivio cromatico è una pila sigillata di quelle lastre, catalogata dai coloristi di Mission Control e letta da nessuno finché un pilota non lo apre.*

L’Archivio cromatico estrae prima la categoria e poi un look di quella categoria che non possiedi ancora, ogni look con la stessa probabilità. Una collezione è un solo premio: ti dà una sua skin, per un modello di nave: quella della tua nave attiva se ti manca, altrimenti quella di un’altra nave che possiedi, altrimenti la prima che ti manca. Per quale nave sia lo decide una regola, non un’estrazione, quindi non si estrae nient’altro. La probabilità della tabella è quella di un pilota che non possiede nessun look della categoria. Sale man mano che collezioni, perché restano meno look nell’estrazione. I look stessi sono in [Cosmetici](/wiki/06-Items/Cosmetics.md).

### Probabilità delle categorie {#chroma-archive-grades}

<!-- containers-chroma-archive-grades:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Categoria | Probabilità | Look inclusi |
| :--- | ---: | ---: |
| Comune | 6,000% | 1 |
| Non comune | 50,000% | 14 |
| Raro | 30,000% | 8 |
| Epico | 12,000% | 12 |
| Mitico | 2,000% | 7 |
| Leggendario | 0,000% | – |

<!-- containers-chroma-archive-grades:end -->

### Ogni premio {#chroma-archive-prizes}

<!-- containers-chroma-archive-prizes:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Categoria | Look | Probabilità se non ne possiedi nessuno della categoria |
| :--- | :--- | ---: |
| Comune | Glow (aura) | 6,000% |
| Non comune | Company Supporter (collezione) | 3,571% |
| Non comune | Cobalt (colore) | 3,571% |
| Non comune | Indigo (colore) | 3,571% |
| Non comune | Violet (colore) | 3,571% |
| Non comune | Magenta (colore) | 3,571% |
| Non comune | Crimson (colore) | 3,571% |
| Non comune | Ember (colore) | 3,571% |
| Non comune | Sunset (colore) | 3,571% |
| Non comune | Gold (colore) | 3,571% |
| Non comune | Emerald (colore) | 3,571% |
| Non comune | Jade (colore) | 3,571% |
| Non comune | Teal (colore) | 3,571% |
| Non comune | Twin (effetto della scia) | 3,571% |
| Non comune | Breath (aura) | 3,571% |
| Raro | Nature White (collezione) | 3,750% |
| Raro | Sunrise Orbit (collezione) | 3,750% |
| Raro | Seeker Burnt (colore) | 3,750% |
| Raro | Pirate Brick (colore) | 3,750% |
| Raro | Pulse (effetto della scia) | 3,750% |
| Raro | Helix (effetto della scia) | 3,750% |
| Raro | Motes (aura) | 3,750% |
| Raro | Shimmer (aura) | 3,750% |
| Epico | Midnight Gala (collezione) | 1,000% |
| Epico | Blue Marble (collezione) | 1,000% |
| Epico | Mimosa (collezione) | 1,000% |
| Epico | Olive Branch (collezione) | 1,000% |
| Epico | Steady Pulse (collezione) | 1,000% |
| Epico | Hollow Night (collezione) | 1,000% |
| Epico | Dormant Void (colore) | 1,000% |
| Epico | Ancient Amethyst (colore) | 1,000% |
| Epico | Embers (effetto della scia) | 1,000% |
| Epico | Gradient (effetto della scia) | 1,000% |
| Epico | Sparkle (aura) | 1,000% |
| Epico | Wreath (aura) | 1,000% |
| Mitico | Crystal Ice (colore) | 0,286% |
| Mitico | Comet (effetto della scia) | 0,286% |
| Mitico | Halo (aura) | 0,286% |
| Mitico | Event Horizon (aura) | 0,286% |
| Mitico | Accretion (aura) | 0,286% |
| Mitico | Gravity Well (aura) | 0,286% |
| Mitico | Singularity (aura) | 0,286% |

<!-- containers-chroma-archive-prizes:end -->

### La garanzia {#chroma-archive-guarantee}

<!-- containers-chroma-archive-guarantee:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

- **Garanzia**: un premio di categoria Epico o migliore almeno una volta ogni 12 aperture
- **Probabilità di un premio di categoria Epico o migliore senza di essa**: 14,000%
- **Con la garanzia, su molte aperture**: 16,740%
- **Aperture imposte dalla garanzia**: 3,186%
- **Aperture tra due premi così, in media**: 5,974

<!-- containers-chroma-archive-guarantee:end -->

## Cilindro di rilevamento (Survey Canister) {#survey-canister}

*Le sonde di rilevamento partono dagli Skylab verso la nebbia della mappa dell’universo, e ognuna torna come un cilindro sigillato di campioni di carotaggio. Minerale da un filone che nessuno ha mai cartografato, anomalie e, ogni tanto, un frammento di qualcosa di più antico della mappa: Mission Control cataloga il cilindro per cella e lascia la lettura al proprietario dello Skylab.*

### Probabilità delle categorie {#survey-canister-grades}

<!-- containers-survey-canister-grades:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Categoria | Probabilità | Premi inclusi |
| :--- | ---: | ---: |
| Comune | 45,000% | 8 |
| Non comune | 30,000% | 7 |
| Raro | 16,000% | 6 |
| Epico | 6,500% | 7 |
| Mitico | 2,200% | 4 |
| Leggendario | 0,300% | 3 |

<!-- containers-survey-canister-grades:end -->

### Ogni premio {#survey-canister-prizes}

<!-- containers-survey-canister-prizes:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Categoria | Premio | Probabilità |
| :--- | :--- | ---: |
| Comune | 240 × Velkonite (nello Skylab) | 7,000% |
| Comune | 160 × Orvium (nello Skylab) | 7,000% |
| Comune | 100 × Reinforced Hull Plate | 5,000% |
| Comune | 1.000 × Ship Fragment | 6,000% |
| Comune | **Cristalli di forgia**: 4.000 × Cataclysite + 3.000 × Quorvium | 5,000% |
| Comune | 20 × Power Core | 5,000% |
| Comune | 450 Thulium | 5,000% |
| Comune | 2 × Regular Cluster Chunk | 5,000% |
| Non comune | 780 × Velkonite (nello Skylab) | 5,000% |
| Non comune | 510 × Orvium (nello Skylab) | 5,000% |
| Non comune | 19 × Velkonite Reinforced Plate | 4,000% |
| Non comune | 7 × Dark Matter | 5,000% |
| Non comune | 8 × Ancient Control Unit | 3,000% |
| Non comune | 1.450 Thulium | 4,000% |
| Non comune | 3 × Mythical Cluster Chunk | 4,000% |
| Raro | 17 × Dark Matter | 3,500% |
| Raro | 15 × Orvium Reinforced Plate | 3,000% |
| Raro | 1.900 × Velkonite (nello Skylab) | 2,500% |
| Raro | 1.230 × Orvium (nello Skylab) | 2,500% |
| Raro | 2 × Legendary Cluster Chunk | 1,500% |
| Raro | 3.500 Thulium | 3,000% |
| Epico | 45 × Dark Matter | 1,454% |
| Epico | 39 × Orvium Reinforced Plate | 1,163% |
| Epico | **Cassa di piastre miste**: 60 × Velkonite Reinforced Plate + 20 × Orvium Reinforced Plate | 1,163% |
| Epico | 9.000 Thulium | 1,454% |
| Epico | 6 × Dark Matter Plate | 1,066% |
| Epico | 20 × Revenant Ash | 0,120% |
| Epico | 4 × Mite Swarm Core | 0,080% |
| Mitico | 13 × Dark Matter Plate | 0,839% |
| Mitico | 20.000 Thulium | 0,745% |
| Mitico | 100 × Dark Matter | 0,466% |
| Mitico | Void Plate | 0,150% |
| Leggendario | 32 × Dark Matter Plate | 0,140% |
| Leggendario | 50.000 Thulium | 0,140% |
| Leggendario | 6 × Void Plate | 0,020% |

<!-- containers-survey-canister-prizes:end -->

Il minerale segnato *(nello Skylab)* va nel deposito di minerale del tuo Skylab, quanto consente lo spazio del tuo Magazzino risorse. Il resto arriva come lo stesso minerale nel tuo inventario. Vedi [Skylab](/wiki/03-Mechanics/Skylab.md).

### La garanzia {#survey-canister-guarantee}

<!-- containers-survey-canister-guarantee:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

- **Garanzia**: un premio di categoria Raro o migliore almeno una volta ogni 8 aperture
- **Probabilità di un premio di categoria Raro o migliore senza di essa**: 25,000%
- **Con la garanzia, su molte aperture**: 27,781%
- **Aperture imposte dalla garanzia**: 3,708%
- **Aperture tra due premi così, in media**: 3,600

<!-- containers-survey-canister-guarantee:end -->

## Rack dei reagenti (Reagent Rack) {#reagent-rack}

*Il Centro ricerche dello Skylab distilla i booster con cui voli da fiale di reagente, e un rack è ciò che resta quando un lotto viene interrotto: una dose misurata di ogni reagente nella sua fiala sigillata. Le dosi invecchiano solo mentre una nave vola, quindi un rack resta sullo scaffale tutto il tempo che vuoi.*

### Probabilità delle categorie {#reagent-rack-grades}

<!-- containers-reagent-rack-grades:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Categoria | Probabilità | Premi inclusi |
| :--- | ---: | ---: |
| Comune | 45,000% | 6 |
| Non comune | 33,000% | 10 |
| Raro | 15,000% | 10 |
| Epico | 5,500% | 8 |
| Mitico | 1,300% | 4 |
| Leggendario | 0,200% | 3 |

<!-- containers-reagent-rack-grades:end -->

### Ogni premio {#reagent-rack-prizes}

<!-- containers-reagent-rack-prizes:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Categoria | Premio | Probabilità |
| :--- | :--- | ---: |
| Comune | 1 h Experience Booster | 10,634% |
| Comune | 1 h Honor Booster | 10,633% |
| Comune | 1 h Shield Regen Booster | 8,700% |
| Comune | Energetic Wall I | 7,733% |
| Comune | 500 × Advanced Plasma | 5,800% |
| Comune | 10 × Echo Shard | 1,500% |
| Non comune | 1 h Laser Damage Booster I | 4,758% |
| Non comune | 1 h Shield Wall Booster I | 4,758% |
| Non comune | 1 h Hull Plating Booster I | 4,758% |
| Non comune | 1 h Resource Magnet Booster | 3,330% |
| Non comune | 2 h Experience Booster | 4,282% |
| Non comune | 2 h Honor Booster | 3,330% |
| Non comune | EMP Charge | 3,330% |
| Non comune | 3 × Energetic Wall I | 2,854% |
| Non comune | 30 × Echo Shard | 1,000% |
| Non comune | 10 × Lattice Shard | 0,600% |
| Raro | 2 h Laser Damage Booster I | 2,333% |
| Raro | 2 h Shield Wall Booster I | 1,867% |
| Raro | 2 h Hull Plating Booster I | 1,867% |
| Raro | 4 h Experience Booster | 1,867% |
| Raro | 4 h Honor Booster | 1,867% |
| Raro | 2 h Loot Luck Booster | 1,400% |
| Raro | 3 × EMP Charge | 1,866% |
| Raro | 2 h Resource Magnet Booster | 0,933% |
| Raro | 75 × Echo Shard | 0,600% |
| Raro | 30 × Lattice Shard | 0,400% |
| Epico | 4 h Laser Damage Booster I | 1,102% |
| Epico | 4 h Shield Wall Booster I | 0,918% |
| Epico | 4 h Hull Plating Booster I | 0,918% |
| Epico | 4 h Resource Magnet Booster | 0,643% |
| Epico | 4 h Loot Luck Booster | 0,826% |
| Epico | 8 × EMP Charge | 0,643% |
| Epico | Heartshard | 0,200% |
| Epico | 1 Day Premium Voucher | 0,250% |
| Mitico | **Rack da battaglia**: 4 h Laser Damage Booster I + 4 h Shield Wall Booster I + 4 h Hull Plating Booster I | 0,641% |
| Mitico | **Rack dello studioso**: 4 h Experience Booster + 4 h Honor Booster + 4 h Resource Magnet Booster + 4 h Loot Luck Booster | 0,549% |
| Mitico | 3 × Heartshard | 0,050% |
| Mitico | 7 Day Premium Voucher | 0,060% |
| Leggendario | **Spettro completo**: 4 h Laser Damage Booster I + 4 h Shield Wall Booster I + 4 h Hull Plating Booster I + 4 h Shield Regen Booster + 4 h Experience Booster + 4 h Honor Booster + 4 h Resource Magnet Booster + 4 h Loot Luck Booster | 0,090% |
| Leggendario | Cloaking CPU L | 0,090% |
| Leggendario | 30 Day Premium Voucher | 0,020% |

<!-- containers-reagent-rack-prizes:end -->

Il tempo di booster si somma allo stesso booster se è già attivo, e scorre solo mentre voli. Vedi [Booster](/wiki/06-Items/Boosters.md).

### La garanzia {#reagent-rack-guarantee}

<!-- containers-reagent-rack-guarantee:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

- **Garanzia**: un premio di categoria Raro o migliore almeno una volta ogni 10 aperture
- **Probabilità di un premio di categoria Raro o migliore senza di essa**: 22,000%
- **Con la garanzia, su molte aperture**: 24,001%
- **Aperture imposte dalla garanzia**: 2,565%
- **Aperture tra due premi così, in media**: 4,167

<!-- containers-reagent-rack-guarantee:end -->

## Come viene scelto un premio {#how-a-prize-is-chosen}

Il server sceglie quando apri un contenitore, in tre passi:

1. **La categoria.** Un numero casuale viene confrontato con le probabilità delle categorie.
2. **Il premio.** Un secondo numero viene confrontato con le probabilità dei premi di quella categoria. Una nave che possiedi già non è tra questi (vedi [Le navi](#the-ships)).
3. **La scelta tra pari.** Un premio che dice *uno tra* diversi ne dà uno, ciascuno con la stessa probabilità.

I numeri vengono dal generatore casuale del sistema operativo del server, e vengono estratti dopo che il tuo contenitore è stato preso. Niente di ciò che invii può cambiarli: non il pulsante, non l’ora.

Due cose di prima però contano. Il contatore della garanzia passa da un’apertura alla successiva; la garanzia di ogni contenitore lo descrive sopra. E ciò che possiedi già, compreso ciò che hai vinto nelle aperture precedenti, cambia quali premi restano nell’estrazione: una nave che possiedi non è tra questi, e un look che possiedi non viene estratto finché la sua categoria ne ha ancora uno che non possiedi (vedi [Doppioni e recupero](#duplicates-and-salvage) e [Le navi](#the-ships)). Ciò che possiedi non cambia mai le probabilità delle categorie.

<!-- containers-draw:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

- Ogni probabilità è un numero intero di parti su 100.000. Una parte è 0,001%.

<!-- containers-draw:end -->

**Ogni apertura è registrata** con il suo seed (il numero casuale usato dal server), i numeri estratti, l’hash della tabella da cui ha estratto e i premi che ciò che possiedi ha tolto dall’estrazione. Puoi leggerli sotto **Dettagli** nella **Cronologia** della pagina Contenitori. Se un premio di un evento in corso era nell’estrazione (i look dell’Evento invernale nell’Archivio cromatico), l’hash registrato è seguito da `@` e dall’id dell’evento; un hash senza `@` appartiene a un’estrazione senza premi di evento. Un premio che è fuori dall’estrazione solo perché il suo evento non è in corso non conta tra quelli che ciò che possiedi ha tolto.

**Puoi controllarne una tu stesso.** Lo strumento `scripts/containers-verify.py` nel codice sorgente del gioco legge la tabella e i dettagli di un’apertura e dice se la categoria, il premio e la scelta derivano dal seed. Il metodo è breve:

```text
stream(seed, id): value i, for i = 0, 1, 2, ...
  = the first 8 bytes (big endian) of HMAC-SHA256(
      key     = seed,
      message = "sc-container-v1|" + id + "|" + i )
  where i is written as 4 bytes, big endian
below(n): take values until one is under 2^64 - (2^64 mod n),
  then use it modulo n (no modulo bias)
grade:    roll = below(total of the grades in play);
  the grade is the first whose running sum is above the roll
prize:    sub = below(total of the prizes left in that grade);
  the prize is the first whose running sum is above sub
choice:   a prize that is "one of N" gives the alternative
  number below(N)
event:    a prize that belongs to an event is among the prizes left
  only if the hash saved with the opening has "@" and that event's
  id after it (for example @winter-2026; several events are
  separated by commas). A hash with no "@" had no event prizes
  in its draw.
seed = the 32 bytes shown under Details; id = the container's id.
When the guarantee forces an opening, only the guaranteed grade
and better are in play.
```

## Doppioni e recupero {#duplicates-and-salvage}

- Un **look** che possiedi non viene estratto finché la categoria ha ancora un look che non possiedi. Una collezione conta come posseduta quando hai ogni sua skin. Fino ad allora può uscire di nuovo, ogni volta con una skin che ti manca.
- Quando possiedi ogni look della categoria, il premio paga invece **recupero**: Thulium, per categoria. Conta come premio di quella categoria per la garanzia.
- Gli **oggetti** non vengono mai trasformati in Thulium: si accumulano, oppure arrivano così come sono.
- Le **navi** non vengono mai date due volte né pagate come recupero (vedi [Le navi](#the-ships)).

<!-- containers-salvage:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Categoria | Thulium |
| :--- | ---: |
| Comune | 25 |
| Non comune | 100 |
| Raro | 400 |
| Epico | 1.200 |
| Mitico | 4.000 |

<!-- containers-salvage:end -->

## Le navi {#the-ships}

Il Crogiolo della fonderia può contenere una nave. La tabella elenca le navi con le loro **probabilità di base**, quelle di un pilota che non ne possiede nessuna. Sono le probabilità pubblicate.

Una nave che possiedi già non può mai uscire. Viene tolta dall’estrazione, e la sua parte va agli altri premi della stessa categoria, in proporzione alle loro probabilità. Quindi ciò che possiedi cambia le tue probabilità: un po’ più alte sugli altri premi di quella categoria. Le probabilità delle categorie non cambiano mai, e nemmeno la garanzia. Un design fatto da una nave conta come possederla: un Paragon THUNDER conta come possedere il Paragon.

<!-- containers-ships:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

| Nave | Categoria | Probabilità |
| :--- | :--- | ---: |
| Nomad | Non comune | 0,100% |
| Paragon | Raro | 0,100% |
| Storm | Epico | 0,050% |
| Ironclad | Epico | 0,050% |
| Wraith | Mitico | 0,020% |
| **Tutte e 5** | | **0,320%** |

Esempio: possiedi la nave Nomad. La categoria Non comune mantiene la sua probabilità, ma le 100 parti della nave Nomad sulle 30.000 della categoria vengono tolte dall’estrazione, così ogni altro premio della categoria Non comune è 30.000 / 29.900 = 1,0033 volte più probabile di quanto dice la tabella.

La tabella seguente vale se possiedi tutte le navi della categoria. Se ne possiedi solo alcune, vengono tolte dall’estrazione solo le loro parti, quindi il fattore è più piccolo.

| Categoria | Parti della categoria | Parti di tutte le sue navi | Ogni altro premio della categoria è tante volte più probabile |
| :--- | ---: | ---: | ---: |
| Non comune | 30.000 | 100 | ×1,0033 |
| Raro | 16.000 | 100 | ×1,0063 |
| Epico | 6.500 | 100 | ×1,0156 |
| Mitico | 2.200 | 20 | ×1,0092 |

Esempio: la categoria Epico comprende 2 navi. Se possiedi solo la nave Storm, vengono tolte dall’estrazione solo le sue 50 parti sulle 6.500, così ogni altro premio della categoria Epico è 6.500 / 6.450 = 1,0078 volte più probabile, non 1,0156 volte.

<!-- containers-ships:end -->

La pagina Contenitori del gioco mostra le tue probabilità accanto a quelle pubblicate quando differiscono. Una nave che possiedi resta nell’elenco, in grigio, con la riga «Possiedi questa nave, quindi non può uscire da un contenitore.»

## Il reset {#the-wipe}

- **I contenitori non aperti vengono conservati.** Restano sul tuo account attraverso il reset.
- **Gli oggetti di un contenitore sono oggetti normali.** Al reset vanno persi se non li porti nel Deposito di trasporto ([Cronologia del reset](/wiki/03-Mechanics/Wipe-Timeline.md)).
- **I look e le navi restano con te**, come ogni look e ogni nave. Crediti, Thulium e il tempo rimasto dei booster seguono le loro regole al reset.
- **Niente di un contenitore può essere messo all’Asta.**

<!-- containers-wipe:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

- **Chiusi dal giorno 30 della stagione**: Caveau dei campioni, Crogiolo della fonderia, Cilindro di rilevamento, Rack dei reagenti. Ciò che contengono andrebbe perso al reset, quindi non si possono aprire fino alla fine del reset.
- **Banner**: la pagina Contenitori ti avvisa dal giorno 28 della stagione.
- **Resta aperto**: Archivio cromatico. Contiene solo look, e il reset conserva i look.

<!-- containers-wipe:end -->

## Versione della tabella {#version-of-the-table}

Ogni probabilità di questa pagina è la tabella del server del gioco. Quando una probabilità o una quantità cambia, la tabella riceve una nuova versione e un nuovo hash, e ogni apertura registra l’hash della tabella da cui è stata estratta.

<!-- containers-version:begin -->
<!-- Generated from server/Resources/Containers.json (and Cosmetics.json) by scripts/containers-wiki.sh: don't edit by hand. -->

- **Versione della tabella**: 5
- **Hash della tabella (primi 12 caratteri)**: `cded91de37fe`

Cosa è cambiato:

- Versione 5: Materiali del Deep Void in due contenitori. Cilindro di rilevamento: Revenant Ash (20 per 120 parti) e Mite Swarm Core (4 per 80 parti) si aggiungono al grado Epico, un Void Plate (150 parti) al grado Mitico e un tesoro di 6 Void Plate (20 parti) al grado Leggendario. Crogiolo della fonderia: Void Alloy si aggiunge al grado Mitico (6 per 150 parti) e al grado Leggendario (20 per 20 parti). Le parti sono su 100.000. Le altre righe di quei gradi hanno ceduto, in proporzione, le parti prese dalle righe nuove (le navi, Laser Optics I e II, l'Auto-Rocket CPU e il Rocket Launcher II hanno tenuto le loro), quindi nessuna probabilità di grado e nessuna probabilità di nave è cambiata, e ciò che un contenitore paga in media resta entro mezzo punto percentuale di quanto pagava prima. Le tabelle di questa pagina sono l'estrazione di questa versione senza eventi in corso.
- Versione 4: Archivio cromatico: sette look invernali (le collezioni Santa ed Evergreen, i colori Frost, Holly e Pine, l'effetto della scia Candy e l'aura Flurry) possono uscire solo mentre l'evento invernale è in corso; senza eventi in corso l'estrazione è esattamente quella della versione 3, e ogni tabella di questa pagina descrive quell'estrazione. Mentre l'evento è in corso, il grado Non comune contiene 17 look invece di 14, il grado Raro 10 invece di 8 e il grado Epico 14 invece di 12, quindi ciascuno è un po' più raro; la probabilità dei gradi non cambia. Gli Archivi cromatici delle missioni dell'evento sono gli stessi contenitori di tutti gli altri: qualunque sia la loro origine, i look invernali ci sono dentro finché l'evento è in corso.
- Versione 3: Nuovi premi. Crogiolo della fonderia: Laser Optics I (400 parti), Laser Optics II (150), Auto-Rocket CPU (150) e Rocket Launcher II (20). Caveau dei campioni e Rack dei reagenti: righe di Echo Shard, Lattice Shard e Heartshard, e gli oggetti 1 Day Premium Voucher, 7 Day Premium Voucher e 30 Day Premium Voucher (250, 60 e 20 parti in ciascuno). Archivio cromatico: le quattro aure del buco nero si uniscono agli aspetti mitici. Le parti sono su 100.000. Le altre righe di una categoria hanno ceduto, in proporzione, le parti prese dalle righe nuove, quindi nessuna probabilità di categoria e nessuna probabilità di nave è cambiata.
- Versione 2: Cilindro di rilevamento: le quattro scorte comuni sono più piccole. Reinforced Hull Plate da 1.300 a 100, Ship Fragment da 9.000 a 1.000, Power Core da 450 a 20, Regular Cluster Chunk da 4 a 2. Non è cambiata la probabilità di alcun premio né di alcuna categoria.
- Versione 1: La prima tabella pubblicata.

<!-- containers-version:end -->
