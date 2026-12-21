<!-- wiki-i18n source: 333893c071e1675e -->
<!-- wiki-i18n title: Ricerca -->
# Ricerca {#research}

Il **Centro ricerche** è il laboratorio del tuo [Skylab](/wiki/03-Mechanics/Skylab.md). Gli dai risorse, le trasforma in **scienza**, e la scienza ricerca **tecnologie**. Ogni creazione nell’[Assemblaggio](/wiki/06-Items/Overview.md#upgrading-modules) richiede prima la sua tecnologia: una nave, un laser, un propulsore o una CPU non si possono creare finché non sono stati ricercati.

Questa pagina riunisce l’intero albero delle tecnologie con il tempo di ciascuna, la scienza che dà ogni risorsa, il boost di Thulium, la regola della Dark Matter e le nuove CPU. I suoi numeri sono letti dai dati stessi del gioco, quindi sono sempre quelli del gioco. Per vedere tutto ciò che un oggetto richiede (prima la tecnologia da ricercare, con la sua durata e le tecnologie che le servono, poi i materiali e la creazione), apri l’oggetto nel [Ricettario](/wiki/01-General/Recipe-Book.md).

![The Research view with a technology that needs Dark Matter picked: its Dark Matter row, the Add and Take back buttons, where Dark Matter comes from and the Wiki button](../../img/wiki-img/shots/research-dark-matter.jpg)
![The Research view filtered to the Defence tree: the shield and hull formations, each a technology with its Dark Matter](../../img/wiki-img/shots/research-formations.jpg)
![The Research view of the Skylab with the pointer on Impulse Thruster III: its kind and tier, what it does, its numbers, the four tiers of its family and what Assembly asks to craft it](../../img/wiki-img/shots/research-hover.jpg)
![The Research view with technologies queued behind the running one: the Dark Matter all of them need, what the Research Centre holds and the Add button that gives the rest](../../img/wiki-img/shots/research-queue.jpg)

## Il Centro ricerche {#the-research-centre}

<!-- research-centre:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

- **Si sblocca al livello 10 del Nucleo.** Il Centro ricerche è un modulo del tuo [Skylab](/wiki/03-Mechanics/Skylab.md), che si costruisce come gli altri: 25 Ship Fragment dal tuo inventario (con la nave atterrata), 25.000 crediti e 500 Thulium. Il suo schermo è la vista **Ricerca** della pagina dello Skylab.
- **Livelli da 1 a 10.** Un livello più alto dà un serbatoio più grande e consuma più energia. Non rende la ricerca più veloce: una tecnologia richiede lo stesso tempo a ogni livello.
- **Il serbatoio.** Il Centro tiene la sua scienza in un serbatoio che al livello 1 contiene 12 h di ricerca e, a ogni livello, 25% in più (vedi la tabella qui sotto).
- **Dal carburante alla scienza.** Una risorsa che inserisci diventa subito scienza, come mostra la tabella del carburante. Una ricerca brucia 1 di scienza per ogni secondo del suo tempo di ricerca; con il serbatoio vuoto aspetta, e riprende quando alimenti il Centro.
- **Una prima ora gratis.** Un nuovo Centro parte con 3.600 di scienza nel serbatoio, cioè 1 h di ricerca.
- **Una alla volta.** Il Centro ricerca una tecnologia alla volta, ma con il pulsante Metti in coda puoi metterne in coda fino a 5 altre dietro di essa. Ognuna parte da sola appena finisce quella prima, anche se non ci sei. Mettere in coda non costa nulla: una tecnologia prende la sua Dark Matter quando parte, e una in coda si può togliere di nuovo gratis. Puoi cambiare l’ordine di quelle in attesa con le frecce sulle loro righe nella scheda della coda: in cima, su di una posizione, giù di una posizione. La ricerca in corso non si sposta mai, e un ordine che metterebbe una tecnologia prima di una che le serve viene rifiutato.
- **Mentre sei via.** Una ricerca segue l’orologio del server, quindi prosegue dopo che ti sei disconnesso, finché non è finita o il serbatoio non è vuoto. Un blackout o un potenziamento del Centro non la fermano.
- **Energia.** Il Centro consuma 25 al livello 1 e, a ogni livello, 15% in più, e non si può spegnere.
- **Il reset conserva tutto:** le tue tecnologie, la scienza nel serbatoio, la Dark Matter inserita, una ricerca in corso e il boost.
- **Ciò che possiedi è tuo.** Quando la ricerca è arrivata nel gioco, ogni pilota ha ricevuto la tecnologia di ogni oggetto che già possedeva, e le tecnologie che quelli richiedevano. Un oggetto che ti arriva dopo (un regalo, un codice, una ricompensa) non sblocca la sua tecnologia, con una eccezione: un Engine II, un Engine III, un Adaptive Core II o un Adaptive Core III che ti dà un codice, una missione, un invito o un amministratore sblocca subito la sua tecnologia e quelle che richiede.
- **Sotto il livello 10 del Nucleo** non puoi ricercare, quindi non puoi ancora creare nulla di nuovo nell’Assemblaggio. Le missioni Stazione ti accompagnano a salire con il Nucleo.

<!-- research-centre:end -->

**Schematics.** Uno [Schematics](/wiki/06-Items/Special-Items.md#schematics) toglie 24 ore alla ricerca in corso: se ne restano 24 o meno, viene completata subito, e una più lunga perde 24 ore e continua (220 delle 248 tecnologie richiedono 24 ore o meno, quindi uno le completa fin dall’inizio; le altre 28 ne richiedono da 2 a 10). Ciò che la ricerca è costata è stato pagato all’inizio e non viene restituito, la scienza che il tempo saltato avrebbe bruciato resta nel tuo serbatoio e, quando la ricerca è completata, la tecnologia successiva della tua coda parte subito.

**Gli amplificatori laser e l’ultimo tier.** I Damage, Crit e Penetration Amp dei tier da II a IV si ricercano come ogni altra creazione. I piloti che possedevano o avevano in coda degli amp all’arrivo delle linee di amp hanno ricevuto la tecnologia di ciascuno di essi e quella dei tier sotto. Tredici tecnologie richiedono una tecnologia di un altro albero, quella della Dark Matter Plate, dell’albero Risorse, perché l’ultimo tier di ogni catena di potenziamento richiede quattro plate e una Ancient Control Unit: i Damage, Crit e Penetration Amp del tier IV, le Absorption e Capacity Shield Cell del tier IV, gli Impulse e Momentum Thruster del tier IV, l’Heavy Shield Core, l’Engine III, l’Adaptive Core III, l’Helios Beam, l’Extra Slots CPU III e il Base CPU II. Un pilota che ne ha ricercata una prima la conserva, ma per creare le sue plate gli serve la tecnologia della plate. L’albero qui sotto non traccia alcuna freccia per essa, ma la tabella la elenca e la scheda nel gioco la nomina ([Dark Matter e Dark Matter Plate](/wiki/03-Mechanics/Dark-Matter.md)).

Nella vista **Ricerca** del tuo Skylab una tecnologia ti dice più di un riquadro degli alberi qui sotto. Passa il puntatore su una tecnologia e si apre una scheda con il tempo di ricerca e la scienza che brucia e, sotto, che cosa l’oggetto **è e fa**: il suo tipo e il suo grado nella famiglia (per esempio il terzo dei quattro Impulse Thruster), la sua descrizione, i suoi numeri come li mostrano l’Hangar e il Negozio (il danno, la probabilità di critico e la portata di un laser, la capacità, la ricarica e l’assorbimento di uno scudo, il bonus di velocità e il moltiplicatore di un propulsore, il danno, il raggio dell’esplosione e la portata di un razzo, che cosa dà una formazione di droni e che cosa ti costa), una piccola tabella dei gradi della sua famiglia e ciò che l’Assemblaggio chiede poi per crearlo: il tempo, i crediti e il Thulium e i materiali. Così vedi che cosa dà un grado prima di ricercarlo. Clicca su una tecnologia per sceglierla: la scheda accanto all’albero mostra lo stesso per intero, sotto il pulsante **Avvia ricerca**. Mentre una ricerca è in corso, **Metti in coda** prende il posto del pulsante di avvio: una tecnologia in coda mostra il suo numero d’ordine sull’albero, e una scheda della coda sotto la ricerca in corso le elenca tutte, ciascuna con una croce per toglierla. Se la prossima non può partire (la Dark Matter che le serve non è nel Centro, o il serbatoio è vuoto), la coda aspetta e dice perché, finché non risolvi e premi **Avvia coda**.

### Il serbatoio a ogni livello {#the-tank-at-every-level}

<!-- research-tank:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| Livello | Serbatoio (scienza) | Contiene ricerca per | … con il boost | Energia |
| :--- | ---: | ---: | ---: | ---: |
| 1 | 43.200 | 12 h | 6 h | 25 |
| 2 | 54.000 | 15 h | 7,5 h | 28,7 |
| 3 | 67.500 | 18,8 h | 9,4 h | 33,1 |
| 4 | 84.375 | 23,4 h | 11,7 h | 38 |
| 5 | 105.469 | 29,3 h | 14,6 h | 43,7 |
| 6 | 131.836 | 36,6 h | 18,3 h | 50,3 |
| 7 | 164.795 | 45,8 h | 22,9 h | 57,8 |
| 8 | 205.994 | 57,2 h | 28,6 h | 66,5 |
| 9 | 257.492 | 71,5 h | 35,8 h | 76,5 |
| 10 | 321.865 | 89,4 h | 44,7 h | 87,9 |

<!-- research-tank:end -->

## Carburante {#fuel}

Alimenti il Centro con le risorse, e ogni unità diventa subito scienza. Più lavoro serve per ottenere un’unità, più scienza dà: i valori seguono quanto è difficile ottenerla, non la sua etichetta di rarità. I minerali fanno eccezione: un’unità dà più scienza dei secondi che un collettore impiega a estrarla, quindi un’ora del minerale di un collettore a metà dei suoi livelli alimenta circa due ore di ricerca. I minerali vengono dal Magazzino risorse del tuo [Skylab](/wiki/03-Mechanics/Skylab.md#resource-storage); ogni altra risorsa viene dal tuo inventario, e la tua nave deve essere atterrata. La Velkonite Reinforced Plate, l’Orvium Reinforced Plate, la Dark Matter Plate, la Dark Matter, i crediti e il Thulium non si possono bruciare; la Reinforced Hull Plate sì. La Velkonite e l’Orvium che le casse di un escavatore mettono nel tuo inventario arrivano nel Magazzino risorse tramite la [Baia del minerale](/wiki/03-Mechanics/Skylab.md#ore-bay). Sotto i pulsanti +1, +10 e Max di ogni carburante c’è un campo numerico: scrivi il numero esatto di unità e premi Versa o Invio. Il Centro prende al massimo ciò che hai, finché il serbatoio ha spazio, e il campo te lo dice se il tuo numero è maggiore.

<!-- research-fuel:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| Risorsa | Rarità | Prelevata da | Scienza per unità | Unità per 1 ora |
| :--- | :--- | :--- | ---: | ---: |
| [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) | Comune | Il tuo inventario | 5 | 720 |
| [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) | Comune | Il tuo inventario | 5 | 720 |
| [Daraxium](/wiki/06-Items/Resources.md#daraxium) | Comune | Il tuo inventario | 7 | 515 |
| [Nyxite](/wiki/06-Items/Resources.md#nyxite) | Comune | Il tuo inventario | 7 | 515 |
| [Quorvium](/wiki/06-Items/Resources.md#quorvium) | Comune | Il tuo inventario | 8 | 450 |
| [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) | Comune | Il tuo inventario | 33 | 110 |
| [Power Core](/wiki/06-Items/Resources.md#power-core) | Non comune | Il tuo inventario | 100 | 36 |
| [Velkonite](/wiki/06-Items/Resources.md#velkonite) | Non comune | Magazzino risorse | 210 | 18 |
| [Orvium](/wiki/06-Items/Resources.md#orvium) | Raro | Magazzino risorse | 321 | 12 |
| [Ancient Control Unit](/wiki/06-Items/Resources.md#ancient-control-unit) | Raro | Il tuo inventario | 650 | 6 |

L’ultima colonna è il numero di unità che alimentano un’ora di ricerca senza il boost, arrotondato per eccesso; con il boost sono 2 volte tante.

<!-- research-fuel:end -->

La tua abilità **Science** aumenta la scienza di ogni unità che immetti, e il serbatoio conta la scienza con la stessa cifra. La tabella qui sopra mostra la cifra di un pilota al primo livello. Ogni tecnologia che il Centro ricerche completa allena l’abilità. Fa anche terminare prima ogni ricerca che avvii, fino a un quarto più in fretta all’ultimo livello, con la stessa scienza in tutto.

## Il boost di Thulium {#the-thulium-boost}

<!-- research-boost:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

- **5.000 Thulium** comprano un boost: il Centro ricerca **2 volte più in fretta per 24 ore**.
- Brucia anche **la scienza 2 volte più in fretta**, quindi un boost compra tempo e mai carburante: una tecnologia brucia la stessa scienza, con il boost o senza.
- Un boost parte nel momento in cui lo compri e segue l’orologio, che il serbatoio abbia carburante o no, quindi compralo mentre una ricerca è in corso. Il Centro lo rifiuta quando non si sta ricercando nulla.
- I boost si sommano: comprarne uno mentre un altro è in corso aggiunge 24 ore alla sua fine, fino a 72 ore in anticipo. Un boost appartiene al tuo Centro ricerche, non a una singola ricerca.

Che cosa fa un boost al tempo di una ricerca, con il boost attivo dal suo inizio:

| Tempo di ricerca | Con il boost | Boost per tutta la ricerca | Thulium |
| :--- | :--- | ---: | ---: |
| 30 min | 15 min | 1 | 5.000 |
| 1 h | 30 min | 1 | 5.000 |
| 2 h | 1 h | 1 | 5.000 |
| 3 h | 1 h 30 min | 1 | 5.000 |
| 4 h | 2 h | 1 | 5.000 |
| 6 h | 3 h | 1 | 5.000 |
| 7 h | 3 h 30 min | 1 | 5.000 |
| 8 h | 4 h | 1 | 5.000 |
| 10 h | 5 h | 1 | 5.000 |
| 11 h | 5 h 30 min | 1 | 5.000 |
| 15 h | 7 h 30 min | 1 | 5.000 |
| 16 h | 8 h | 1 | 5.000 |
| 17 h | 8 h 30 min | 1 | 5.000 |
| 18 h | 9 h | 1 | 5.000 |
| 1 g | 12 h | 1 | 5.000 |
| 2 g | 1 g | 1 | 5.000 |
| 3 g | 1 g 12 h | 2 | 10.000 |
| 4 g | 2 g | 2 | 10.000 |
| 7 g | 3 g 12 h | 4 | 20.000 |
| 10 g | 5 g | 5 | 25.000 |

<!-- research-boost:end -->

## Dark Matter

Le tecnologie in cima all’albero richiedono anche Dark Matter. Viene dal [buco nero](/wiki/03-Mechanics/Black-Hole.md#dark-matter), dove un razzo N.I.K.E. che lo raggiunge ne lascia un po’, e ogni tanto da un Dormant Pulse dello [Sciame Dormant](/wiki/05-Swarms/Dormant-Swarm.md).

<!-- research-dark-matter:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

- **10 Dark Matter** per ciascuna delle 44 tecnologie della tabella qui sotto, oltre alla scienza: inseriscila nel Centro ricerche (dal tuo inventario, con la nave atterrata) prima di iniziare, e la ricerca la prende quando parte.
- **La regola:** un oggetto di rarità Epico o superiore la cui ricerca dura 10 h o più. La N.I.K.E., con cui si produce la Dark Matter, non ne ha mai bisogno.
- **Le formazioni di droni** sono fuori dalla regola: ogni ricerca di formazione richiede Dark Matter, 5, 13 o 20 in base alla potenza, come mostra la tabella.
- **La corazza dello scafo** è fuori dalla regola anche lei: le sue due ricerche richiedono di più, 25 Dark Matter per un giorno di ricerca e 40 per due giorni, come mostra la tabella.
- **Se annulli una ricerca,** la Dark Matter che hai inserito per essa torna al Centro. L’avanzamento e la scienza già bruciata, no.
- **Una coda intera.** Mettere in coda non costa nulla, e ogni tecnologia in coda prende la sua Dark Matter quando parte: inserisci quindi in una volta la Dark Matter per tutta la coda. Il pulsante Aggiungi riempie il Centro fino a quanto le tecnologie in coda prendono in tutto (e la tecnologia scelta, se non è ancora in coda), qualunque sia il bisogno della prima, e ogni tecnologia in coda mostra se la Dark Matter nel Centro la copre. Una coda ferma per mancanza di Dark Matter parte da sola nel momento in cui aggiungi ciò che mancava.
- Tutte insieme richiedono 694 Dark Matter.

| Tecnologia | Rarità | Tempo di ricerca | Dark Matter |
| :--- | :--- | :--- | ---: |
| [Impulse Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | Epico | 10 h | 10 |
| [Momentum Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | Epico | 10 h | 10 |
| [Absorption Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | Epico | 10 h | 10 |
| [Capacity Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | Epico | 10 h | 10 |
| [Starfire-III](/wiki/06-Items/Lasers.md#lasers) | Mitico | 1 g | 10 |
| [Helios Beam](/wiki/06-Items/Lasers.md#lasers) | Mitico | 1 g | 10 |
| [Damage Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Epico | 10 h | 10 |
| [Crit Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Epico | 10 h | 10 |
| [Ironclad](/wiki/02-Ships/Ironclad.md) | Epico | 1 g | 10 |
| [Storm](/wiki/02-Ships/Storm.md) | Epico | 1 g | 10 |
| [Wraith](/wiki/02-Ships/Wraith.md) | Mitico | 2 g | 10 |
| [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | Mitico | 1 g | 10 |
| [N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | Leggendario | 1 g | 10 |
| [Extra Slots CPU III](/wiki/06-Items/Extras.md#extra-slots-cpus) | Epico | 1 g | 10 |
| [Jump CPU](/wiki/06-Items/Extras.md#jump-cpu) | Epico | 1 g | 10 |
| [Testudo Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epico | 10 h | 5 |
| [Bodkin Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epico | 1 g | 13 |
| [Asterism Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epico | 10 h | 5 |
| [Gemini Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Mitico | 2 g | 20 |
| [Adamant Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epico | 10 h | 5 |
| [Ballista Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epico | 1 g | 13 |
| [Stiletto Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Mitico | 2 g | 20 |
| [Rampart Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Mitico | 2 g | 20 |
| [Sanctum Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epico | 1 g | 13 |
| [Shrike Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epico | 10 h | 5 |
| [Culler Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epico | 1 g | 13 |
| [Redoubt Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epico | 1 g | 13 |
| [Auger Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epico | 1 g | 13 |
| [Cordon Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epico | 1 g | 13 |
| [Centurion Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epico | 10 h | 5 |
| [Gyre Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Epico | 1 g | 13 |
| [Penetration Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Epico | 10 h | 10 |
| [Hull Plating II](/wiki/06-Items/Hull-Plating.md#the-three-platings) | Raro | 1 g | 25 |
| [Hull Plating III](/wiki/06-Items/Hull-Plating.md#the-three-platings) | Epico | 2 g | 40 |
| [Gravitational N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | Mitico | 1 g | 10 |
| [Miyuki](/wiki/02-Ships/Miyuki.md) | Raro | 1 g | 10 |
| [Miyuki II](/wiki/02-Ships/Miyuki.md) | Raro | 1 g | 10 |
| [Miyuki III](/wiki/02-Ships/Miyuki.md) | Epico | 1 g | 10 |
| [Miyuki IV](/wiki/02-Ships/Miyuki.md) | Epico | 2 g | 10 |
| [Miyuki V](/wiki/02-Ships/Miyuki.md) | Mitico | 2 g | 10 |
| [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | Mitico | 1 g | 10 |
| [Void Plate](/wiki/06-Items/Resources.md#void-plate) | Mitico | 1 g | 10 |
| [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core) | Mitico | 1 g | 10 |
| [Abyssal Lance](/wiki/06-Items/Lasers.md#lasers) | Eterno | 2 g | 10 |
| [Damage Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Eterno | 1 g | 10 |
| [Crit Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Eterno | 1 g | 10 |
| [Penetration Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Eterno | 1 g | 10 |
| [Void Aegis Core](/wiki/06-Items/Shields.md#shield-cores) | Eterno | 2 g | 10 |
| [Capacity Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | Eterno | 1 g | 10 |
| [Absorption Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | Eterno | 1 g | 10 |
| [Hull Plating IV](/wiki/06-Items/Hull-Plating.md#the-three-platings) | Eterno | 2 g | 10 |
| [Repair Drone V](/wiki/06-Items/Extras.md#repair-drones) | Eterno | 1 g | 10 |
| [Laser Optics VI](/wiki/06-Items/Extras.md#laser-optics) | Eterno | 3 g | 10 |
| [Engine IV](/wiki/06-Items/Propulsion.md#engines) | Eterno | 2 g | 10 |
| [Impulse Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | Eterno | 1 g | 10 |
| [Momentum Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | Eterno | 1 g | 10 |
| [Adaptive Core IV](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | Eterno | 1 g | 10 |
| [Abyssal Drone](/wiki/06-Items/Drones.md#available-drones) | Eterno | 3 g | 10 |
| [Rivet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | Eterno | 10 h | 10 |
| [Lancet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | Eterno | 10 h | 10 |
| [Ember IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | Eterno | 10 h | 10 |
| [Scatter IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | Eterno | 10 h | 10 |

<!-- research-dark-matter:end -->

## L’albero delle tecnologie {#the-technology-tree}

Ogni riquadro è una tecnologia: l’oggetto che ti permette di creare, con il tempo di ricerca sotto il nome (l’orologio) e, dove serve Dark Matter, il distintivo della Dark Matter. Una freccia va da una tecnologia a quella che ne ha bisogno, che ricerchi prima; un riquadro senza frecce si può ricercare subito. Passa il puntatore su un riquadro per vedere il tempo di ricerca, la scienza che brucia e ciò che l’Assemblaggio chiede poi per l’oggetto, e clicca per aprire la pagina dell’oggetto. Gli alberi sono disegnati dai dati stessi del gioco. Due degli alberi, **Difesa** e **Attacco e mobilità**, contengono le sedici [formazioni di droni](/wiki/03-Mechanics/Formations.md).

<!-- research-tree:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

### Propulsione e velocità {#tree-propulsion}

```tree research
Impulse Thruster II | thruster, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Impulse Thruster I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster III | thruster, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Impulse Thruster II, 80 Ship Fragment, 4 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster IV | thruster, epic | craft 4000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Impulse Thruster III, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster II | thruster, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Momentum Thruster I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster III | thruster, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Momentum Thruster II, 80 Ship Fragment, 4 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster IV | thruster, epic | craft 4000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Momentum Thruster III, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#thrusters
Engine III | engine, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Engine II, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#engines
Engine II | engine, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Engine I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#engines
Adaptive Core II | hybrid-generator, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Adaptive Core I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Adaptive Core III | hybrid-generator, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Adaptive Core II, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-

Impulse Thruster II => Impulse Thruster III => Impulse Thruster IV
Momentum Thruster II => Momentum Thruster III => Momentum Thruster IV
Engine II => Engine III
Adaptive Core II => Adaptive Core III
```

### Scudi e difesa {#tree-shields}

```tree research
Absorption Shield Cell II | shield-cell, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Absorption Shield Cell I, 50 Ship Fragment, 8 Reinforced Hull Plate, 20 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell III | shield-cell, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Absorption Shield Cell II, 50 Ship Fragment, 10 Reinforced Hull Plate, 2 Power Core, 25 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell IV | shield-cell, epic | craft 5000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Absorption Shield Cell III, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell II | shield-cell, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Capacity Shield Cell I, 50 Ship Fragment, 8 Reinforced Hull Plate, 20 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell III | shield-cell, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Capacity Shield Cell II, 50 Ship Fragment, 10 Reinforced Hull Plate, 2 Power Core, 25 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell IV | shield-cell, epic | craft 5000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Capacity Shield Cell III, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cells
Heavy Shield Core | shield, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Basic Shield Core, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cores

Absorption Shield Cell II => Absorption Shield Cell III => Absorption Shield Cell IV
Capacity Shield Cell II => Capacity Shield Cell III => Capacity Shield Cell IV
```

### Laser e munizioni {#tree-lasers}

```tree research
Quantum Laser III | laser, rare | craft 1500 Thulium, 60 s | research 10800 s, 10800 science | 1 Quantum Laser II, 10 Ship Fragment, 3 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#lasers
Starfire-III | laser, mythical | craft 100000 Credits, 1500 Thulium, 60 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Quantum Laser III, 15 Ship Fragment, 1 Reinforced Hull Plate, 8 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#lasers
Helios Beam | laser, mythical | craft 2000 Thulium, 180 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Starfire-III, 4 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 50 Cataclysite, 18 Orvium Reinforced Plate, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#lasers
Damage Amp IV | laser-amp, epic | craft 2400 Thulium, 60 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Damage Amp III, 1 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp IV | laser-amp, epic | craft 2400 Thulium, 60 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Crit Amp III, 1 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Damage Amp II | laser-amp, uncommon | craft 500 Thulium, 60 s | research 1800 s, 1800 science | 1 Damage Amp I, 50 Ship Fragment, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Damage Amp III | laser-amp, rare | craft 2000 Thulium, 60 s | research 10800 s, 10800 science | 1 Damage Amp II, 50 Ship Fragment, 2 Power Core, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp II | laser-amp, uncommon | craft 500 Thulium, 60 s | research 1800 s, 1800 science | 1 Crit Amp I, 50 Ship Fragment, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp III | laser-amp, rare | craft 2000 Thulium, 60 s | research 10800 s, 10800 science | 1 Crit Amp II, 50 Ship Fragment, 2 Power Core, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp II | laser-amp, uncommon | craft 500 Thulium, 60 s | research 1800 s, 1800 science | 1 Penetration Amp I, 50 Ship Fragment, 20 Daraxium, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp III | laser-amp, rare | craft 2000 Thulium, 60 s | research 10800 s, 10800 science | 1 Penetration Amp II, 50 Ship Fragment, 2 Power Core, 30 Nyxite, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp IV | laser-amp, epic | craft 2400 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Penetration Amp III, 1 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 40 Quorvium, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Laser Optics I | extra, uncommon | craft 8000 Thulium, 300 s | research 10800 s, 10800 science | 40 Ship Fragment, 2 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics
Laser Optics II | extra, uncommon | craft 15000 Thulium, 450 s | research 21600 s, 21600 science | 1 Laser Optics I, 80 Ship Fragment, 8 Reinforced Hull Plate, 4 Power Core, 6 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics
Laser Optics III | extra, rare | craft 30000 Thulium, 600 s | research 36000 s, 36000 science | 1 Laser Optics II, 120 Ship Fragment, 10 Reinforced Hull Plate, 6 Power Core, 12 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics
Laser Optics IV | extra, rare | craft 50000 Thulium, 750 s | research 57600 s, 57600 science | 1 Laser Optics III, 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 2 Ancient Control Unit, 14 Velkonite Reinforced Plate, 6 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics
Laser Optics V | extra, rare | craft 75000 Thulium, 900 s | research 86400 s, 86400 science | 1 Laser Optics IV, 240 Ship Fragment, 25 Reinforced Hull Plate, 12 Power Core, 3 Ancient Control Unit, 15 Velkonite Reinforced Plate, 10 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics

Quantum Laser III => Starfire-III => Helios Beam
Damage Amp II => Damage Amp III => Damage Amp IV
Crit Amp II => Crit Amp III => Crit Amp IV
Penetration Amp II => Penetration Amp III => Penetration Amp IV
Laser Optics I => Laser Optics II => Laser Optics III => Laser Optics IV => Laser Optics V
```

### Booster {#tree-boosters}

```tree research
Laser Damage Booster II | booster, rare | craft 20000 Thulium, 60 s | research 10800 s, 10800 science | 5 Ship Fragment | /wiki/06-Items/Boosters.md#active-boosters
Shield Wall Booster II | booster, rare | craft 15000 Thulium, 60 s | research 10800 s, 10800 science | 5 Ship Fragment | /wiki/06-Items/Boosters.md#active-boosters
Hull Plating Booster II | booster, rare | craft 15000 Thulium, 60 s | research 10800 s, 10800 science | 5 Ship Fragment | /wiki/06-Items/Boosters.md#active-boosters
```

### Droni {#tree-drones}

```tree research
Master Drone | drone, rare | craft 1000000 Credits, 50000 Thulium, 60 s | research 36000 s, 36000 science | 1 Slave Drone, 250 Ship Fragment, 2 Ancient Control Unit, 5 Velkonite Reinforced Plate, 5 Orvium Reinforced Plate, 10 Dark Matter Plate | /wiki/06-Items/Drones.md#available-drones
```

### Navi {#tree-ships}

```tree research
Paragon | ship, rare | craft 1500 Thulium, 900 s | research 21600 s, 21600 science | 120 Ship Fragment, 20 Reinforced Hull Plate, 5 Power Core | /wiki/02-Ships/Paragon.md
Ironclad | ship, epic | craft 10500 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 500 Ship Fragment, 200 Reinforced Hull Plate, 10 Power Core, 3 Ancient Control Unit | /wiki/02-Ships/Ironclad.md
Storm | ship, epic | craft 15000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 200 Ship Fragment, 35 Reinforced Hull Plate, 20 Power Core, 3 Ancient Control Unit | /wiki/02-Ships/Storm.md
Wraith | ship, mythical | craft 20000 Thulium, 900 s | research 172800 s, 172800 science, 10 Dark Matter | 500 Ship Fragment, 200 Reinforced Hull Plate, 20 Power Core, 3 Ancient Control Unit | /wiki/02-Ships/Wraith.md
Miyuki | ship, rare | craft 6000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 160 Ship Fragment, 25 Reinforced Hull Plate, 10 Power Core, 1 Ancient Control Unit | /wiki/02-Ships/Miyuki.md
Miyuki II | ship, rare | craft 20000 Thulium, 600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Miyuki, 80 Ship Fragment, 8 Reinforced Hull Plate, 4 Power Core, 8 Dark Matter Plate | /wiki/02-Ships/Miyuki.md
Miyuki III | ship, epic | craft 35000 Thulium, 600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Miyuki II, 120 Ship Fragment, 10 Reinforced Hull Plate, 6 Power Core, 1 Ancient Control Unit, 8 Dark Matter Plate | /wiki/02-Ships/Miyuki.md
Miyuki IV | ship, epic | craft 50000 Thulium, 900 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Miyuki III, 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 2 Ancient Control Unit, 8 Dark Matter Plate | /wiki/02-Ships/Miyuki.md
Miyuki V | ship, mythical | craft 75000 Thulium, 900 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Miyuki IV, 240 Ship Fragment, 25 Reinforced Hull Plate, 12 Power Core, 3 Ancient Control Unit, 8 Dark Matter Plate | /wiki/02-Ships/Miyuki.md

Paragon => Ironclad
Paragon => Storm
Paragon => Wraith
Paragon => Miyuki => Miyuki II => Miyuki III => Miyuki IV => Miyuki V
```

### Risorse {#tree-resources}

```tree research
Dark Matter Plate | resource, mythical | craft 250 Thulium, 120 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Velkonite Reinforced Plate, 1 Orvium Reinforced Plate, 5 Dark Matter | /wiki/06-Items/Resources.md#dark-matter-plate
```

### Razzi {#tree-rockets}

```tree research
N.I.K.E. | rocket, mythical | craft 100000 Credits, 1500 Thulium, 300 s, x5 | research 10800 s, 10800 science | 20 Ship Fragment, 4 Reinforced Hull Plate, 40 Cataclysite | /wiki/06-Items/Rockets.md#the-craft-only-rockets
N.U.K.E. | rocket, legendary | craft 150000 Credits, 3000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 6 Scatter III, 40 Ship Fragment, 10 Reinforced Hull Plate, 4 Power Core, 80 Cataclysite | /wiki/06-Items/Rockets.md#the-craft-only-rockets
Lancet II | rocket, rare | craft 50000 Credits, 200 Thulium, 120 s, x100 | research 1800 s, 1800 science | 100 Lancet I, 5 Ship Fragment, 10 Nyxite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Lancet III | rocket, epic | craft 150000 Credits, 800 Thulium, 300 s, x100 | research 10800 s, 10800 science | 100 Lancet II, 15 Ship Fragment, 2 Reinforced Hull Plate, 20 Nyxite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Rivet II | rocket, rare | craft 50000 Credits, 200 Thulium, 120 s, x100 | research 1800 s, 1800 science | 100 Rivet I, 5 Ship Fragment, 10 Daraxium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Rivet III | rocket, epic | craft 150000 Credits, 800 Thulium, 300 s, x100 | research 10800 s, 10800 science | 100 Rivet II, 15 Ship Fragment, 2 Reinforced Hull Plate, 20 Daraxium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Ember II | rocket, rare | craft 50000 Credits, 200 Thulium, 120 s, x100 | research 1800 s, 1800 science | 100 Ember I, 5 Ship Fragment, 10 Cataclysite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Ember III | rocket, epic | craft 150000 Credits, 800 Thulium, 300 s, x100 | research 10800 s, 10800 science | 100 Ember II, 15 Ship Fragment, 2 Reinforced Hull Plate, 20 Cataclysite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Scatter II | rocket, rare | craft 50000 Credits, 200 Thulium, 120 s, x100 | research 1800 s, 1800 science | 100 Scatter I, 5 Ship Fragment, 10 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Scatter III | rocket, epic | craft 150000 Credits, 800 Thulium, 300 s, x100 | research 10800 s, 10800 science | 100 Scatter II, 15 Ship Fragment, 2 Reinforced Hull Plate, 20 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Freeze Rocket | rocket, epic | craft 50000 Credits, 1000 Thulium, 300 s, x5 | research 14400 s, 14400 science | 10 Ship Fragment, 1 Power Core, 30 Cataclysite | /wiki/06-Items/Rockets.md#the-twelve-rockets
EMP Rocket | rocket, epic | craft 60000 Credits, 1200 Thulium, 300 s, x5 | research 14400 s, 14400 science | 10 Ship Fragment, 2 Power Core, 20 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Shield Breaker | rocket, epic | craft 80000 Credits, 1500 Thulium, 300 s, x5 | research 21600 s, 21600 science | 15 Ship Fragment, 3 Reinforced Hull Plate, 40 Cataclysite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Toxic Rocket | rocket, epic | craft 60000 Credits, 1000 Thulium, 300 s, x5 | research 14400 s, 14400 science | 10 Ship Fragment, 30 Nyxite, 10 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Marking Rocket | rocket, epic | craft 50000 Credits, 800 Thulium, 300 s, x5 | research 14400 s, 14400 science | 10 Ship Fragment, 30 Daraxium, 10 Nyxite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Cooldown Rocket | rocket, legendary | craft 100000 Credits, 2500 Thulium, 600 s, x3 | research 28800 s, 28800 science | 20 Ship Fragment, 3 Power Core, 1 Ancient Control Unit, 40 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Gravitational N.U.K.E. | rocket, mythical | craft 150000 Credits, 3000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 1 N.U.K.E., 4 Power Core, 2 Ancient Control Unit, 40 Quorvium | /wiki/06-Items/Rockets.md#the-craft-only-rockets
Support Rocket | rocket, epic | craft 90000 Credits, 2000 Thulium, 600 s, x3 | research 21600 s, 21600 science | 20 Ship Fragment, 2 Power Core, 40 Nyxite, 20 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Rocket Launcher II | extra, rare | craft 150000 Thulium, 28800 s | research 172800 s, 172800 science | 300 Ship Fragment, 50 Reinforced Hull Plate, 30 Power Core, 5 Ancient Control Unit | /wiki/06-Items/Extras.md
Rocket Launcher III | extra, rare | craft 400000 Thulium, 43200 s | research 345600 s, 345600 science | 1 Rocket Launcher II, 800 Ship Fragment, 120 Reinforced Hull Plate, 80 Power Core, 15 Ancient Control Unit | /wiki/06-Items/Extras.md
Rocket Launcher IV | extra, rare | craft 900000 Thulium, 57600 s | research 604800 s, 604800 science | 1 Rocket Launcher III, 1800 Ship Fragment, 250 Reinforced Hull Plate, 160 Power Core, 30 Ancient Control Unit | /wiki/06-Items/Extras.md
Rocket Launcher V | extra, rare | craft 2000000 Thulium, 86400 s | research 864000 s, 864000 science | 1 Rocket Launcher IV, 4000 Ship Fragment, 500 Reinforced Hull Plate, 300 Power Core, 60 Ancient Control Unit | /wiki/06-Items/Extras.md

Lancet II => Lancet III
Lancet III => Freeze Rocket
Lancet III => EMP Rocket
Lancet III => Toxic Rocket
Lancet III => Marking Rocket
Lancet III => Cooldown Rocket
Rivet II => Rivet III => Shield Breaker
Ember II => Ember III
Scatter II => Scatter III
Scatter III => N.U.K.E. => Gravitational N.U.K.E.
Scatter III => Support Rocket
Rocket Launcher II => Rocket Launcher III => Rocket Launcher IV => Rocket Launcher V
```

### CPU {#tree-cpus}

```tree research
Extra Slots CPU I | extra, uncommon | craft 12000 Thulium, 300 s | research 1800 s, 1800 science | 60 Ship Fragment, 3 Power Core, 6 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#extra-slots-cpus
Extra Slots CPU II | extra, rare | craft 30000 Thulium, 600 s | research 36000 s, 36000 science | 120 Ship Fragment, 10 Reinforced Hull Plate, 6 Power Core, 12 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#extra-slots-cpus
Extra Slots CPU III | extra, epic | craft 75000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 240 Ship Fragment, 25 Reinforced Hull Plate, 12 Power Core, 2 Ancient Control Unit, 6 Orvium Reinforced Plate, 4 Dark Matter Plate | /wiki/06-Items/Extras.md#extra-slots-cpus
Base CPU I | extra, uncommon | craft 8000 Thulium, 300 s | research 10800 s, 10800 science | 40 Ship Fragment, 2 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#base-cpus
Base CPU II | extra, rare | craft 20000 Thulium, 600 s | research 36000 s, 36000 science | 100 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 2 Orvium Reinforced Plate, 4 Dark Matter Plate | /wiki/06-Items/Extras.md#base-cpus
Jump CPU | extra, epic | craft 40000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 200 Ship Fragment, 20 Reinforced Hull Plate, 10 Power Core, 3 Ancient Control Unit, 15 Velkonite Reinforced Plate, 10 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#jump-cpu
Auto-Repair CPU | extra, rare | craft 15000 Thulium, 600 s | research 21600 s, 21600 science | 80 Ship Fragment, 8 Reinforced Hull Plate, 4 Power Core, 6 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#auto-repair-cpu
Energetic Wall II | consumable, rare | craft 600 Thulium, 120 s | research 21600 s, 21600 science | 5 Ship Fragment, 1 Power Core | /wiki/06-Items/Extras.md#energetic-wall
Auto-Rocket CPU | extra, rare | craft 20000 Thulium, 900 s | research 36000 s, 36000 science | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 1 Ancient Control Unit, 8 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#auto-rocket-cpu
Mine II | consumable, rare | craft 200 Thulium, 120 s | research 10800 s, 10800 science | 2 Mine I, 3 Ship Fragment, 1 Power Core | /wiki/06-Items/Extras.md#mine
Mine III | consumable, epic | craft 400 Thulium, 300 s | research 21600 s, 21600 science | 2 Mine II, 8 Ship Fragment, 1 Reinforced Hull Plate, 2 Power Core | /wiki/06-Items/Extras.md#mine
Organic Scanner I | extra, rare | craft 20000 Credits, 10000 Thulium, 600 s | research 1800 s, 1800 science | 60 Ship Fragment, 2 Power Core, 1 Ancient Control Unit, 5 Orvium Reinforced Plate | /wiki/06-Items/Extras.md
Organic Scanner II | extra, epic | craft 50000 Credits, 20000 Thulium, 900 s | research 7200 s, 7200 science | 1 Organic Scanner I, 2 Lurker Fang, 2 Angler Lure, 1 Leviathan Scale | /wiki/06-Items/Extras.md

Extra Slots CPU I => Extra Slots CPU II => Extra Slots CPU III
Base CPU I => Base CPU II => Jump CPU
Mine II => Mine III
Organic Scanner I => Organic Scanner II
```

### Difesa {#tree-defence}

```tree research
Testudo Formation | formation, epic | craft 15000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Adamant Formation | formation, epic | craft 18000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Rampart Formation | formation, mythical | craft 77000 Thulium, 900 s | research 172800 s, 172800 science, 20 Dark Matter | 260 Ship Fragment, 26 Reinforced Hull Plate, 13 Power Core, 2 Ancient Control Unit, 14 Velkonite Reinforced Plate, 30 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Sanctum Formation | formation, epic | craft 40000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Redoubt Formation | formation, epic | craft 42000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Cordon Formation | formation, epic | craft 43000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations

Testudo Formation => Sanctum Formation => Rampart Formation
Adamant Formation => Redoubt Formation => Cordon Formation
```

### Attacco e mobilità {#tree-strike-mobility}

```tree research
Bodkin Formation | formation, epic | craft 42000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Asterism Formation | formation, epic | craft 14000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Gemini Formation | formation, mythical | craft 76000 Thulium, 900 s | research 172800 s, 172800 science, 20 Dark Matter | 260 Ship Fragment, 26 Reinforced Hull Plate, 13 Power Core, 2 Ancient Control Unit, 14 Velkonite Reinforced Plate, 30 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Ballista Formation | formation, epic | craft 48000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Stiletto Formation | formation, mythical | craft 92000 Thulium, 900 s | research 172800 s, 172800 science, 20 Dark Matter | 260 Ship Fragment, 26 Reinforced Hull Plate, 13 Power Core, 2 Ancient Control Unit, 14 Velkonite Reinforced Plate, 30 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Shrike Formation | formation, epic | craft 17000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Culler Formation | formation, epic | craft 40000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Auger Formation | formation, epic | craft 41000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Centurion Formation | formation, epic | craft 16000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Gyre Formation | formation, epic | craft 40000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations

Asterism Formation => Bodkin Formation => Ballista Formation
Gemini Formation => Stiletto Formation
Centurion Formation => Shrike Formation => Culler Formation
Gyre Formation => Auger Formation
```

### Corazza dello scafo {#tree-hull-plating}

```tree research
Hull Plating II | hull-plating, rare | craft 2500 Thulium, 300 s | research 86400 s, 86400 science, 25 Dark Matter | 1 Hull Plating I, 150 Ship Fragment, 20 Reinforced Hull Plate, 6 Power Core, 5 Dark Matter Plate | /wiki/06-Items/Hull-Plating.md#the-three-platings
Hull Plating III | hull-plating, epic | craft 4000 Thulium, 600 s | research 172800 s, 172800 science, 40 Dark Matter | 1 Hull Plating II, 300 Ship Fragment, 40 Reinforced Hull Plate, 12 Power Core, 1 Ancient Control Unit, 8 Dark Matter Plate | /wiki/06-Items/Hull-Plating.md#the-three-platings

Hull Plating II => Hull Plating III
```

### P.E.T. {#tree-p-e-t}

```tree research
P.E.T. Station I | extra, common | craft 100000 Credits, 2000 Thulium, 300 s | research 10800 s, 10800 science | 25 Ship Fragment, 2 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md
P.E.T. Station II | extra, uncommon | craft 300000 Credits, 4000 Thulium, 600 s | research 36000 s, 36000 science | 1 P.E.T. Station I, 35 Ship Fragment, 6 Reinforced Hull Plate, 2 Power Core, 4 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate | /wiki/06-Items/Extras.md
P.E.T. Station III | extra, rare | craft 1100000 Credits, 12000 Thulium, 900 s | research 86400 s, 86400 science | 1 P.E.T. Station II, 60 Ship Fragment, 6 Reinforced Hull Plate, 4 Power Core, 2 Ancient Control Unit, 4 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate | /wiki/06-Items/Extras.md

P.E.T. Station I => P.E.T. Station II => P.E.T. Station III
```

### Munizioni laser {#tree-laser-ammo}

```tree research
Ultra Core | ammo, rare | buy 1 Thulium | craft 320 Credits, 687 Thulium, 600 s, x1000 | research 1800 s, 1800 science | 120 Cataclysite, 90 Quorvium, 4 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-ammunition
Experimental Fusion Core | ammo, epic | craft 9058 Credits, 1315 Thulium, 900 s, x1000 | research 14400 s, 14400 science | 140 Cataclysite, 105 Quorvium, 8 Velkonite Reinforced Plate, 1 Orvium Reinforced Plate | /wiki/06-Items/Lasers.md#laser-ammunition
Siphon Battery II | ammo, rare | craft 250 Thulium, 300 s, x1000 | research 3600 s, 3600 science | 1000 Siphon Battery | /wiki/06-Items/Lasers.md#siphon-battery
Antimatter Battery I | ammo, rare | craft 100 Thulium, 600 s, x1000 | research 10800 s, 10800 science | 1000 Siphon Battery II | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo
Antimatter Battery II | ammo, epic | craft 4740 Credits, 75 Thulium, 900 s, x1000 | research 28800 s, 28800 science | 1000 Antimatter Battery I, 3 Dark Matter | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo
Dark Matter Ammo I | ammo, rare | craft 4873 Credits, 987 Thulium, 300 s, x1000 | research 3600 s, 3600 science | 120 Cataclysite, 90 Quorvium, 1 Dark Matter | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo
Dark Matter Ammo II | ammo, epic | craft 200 Thulium, 900 s, x1000 | research 21600 s, 21600 science | 1000 Dark Matter Ammo I, 4 Dark Matter | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo

Ultra Core => Experimental Fusion Core
Siphon Battery II => Antimatter Battery I => Antimatter Battery II
Dark Matter Ammo I => Dark Matter Ammo II
```

### Moduli {#tree-modules}

```tree research
Plating Bar | module, epic | craft 125000 Credits, 750 Thulium, 6000 s | research 54000 s, 20000 science | /wiki/03-Mechanics/Research.md
Shield Block | module, epic | craft 125000 Credits, 750 Thulium, 6000 s | research 54000 s, 20000 science | /wiki/03-Mechanics/Research.md
Absorber T | module, epic | craft 140000 Credits, 840 Thulium, 6720 s | research 61200 s, 22400 science | /wiki/03-Mechanics/Research.md
Shield Pip | module, rare | craft 25000 Credits, 150 Thulium, 1200 s | research 10800 s, 4000 science | /wiki/03-Mechanics/Research.md
Focus Lens | module, epic | craft 135000 Credits, 810 Thulium, 6480 s | research 57600 s, 21600 science | /wiki/03-Mechanics/Research.md
Crit Coil | module, epic | craft 150000 Credits, 900 Thulium, 7200 s | research 64800 s, 24000 science | /wiki/03-Mechanics/Research.md
Penetrator | module, rare | craft 86250 Credits, 518 Thulium, 4140 s | research 36000 s, 13800 science | /wiki/03-Mechanics/Research.md
Drive Line | module, rare | craft 86250 Credits, 518 Thulium, 4140 s | research 36000 s, 13800 science | /wiki/03-Mechanics/Research.md
Loop Engine | module, epic | craft 140000 Credits, 840 Thulium, 6720 s | research 61200 s, 22400 science | /wiki/03-Mechanics/Research.md
Evasion Fin | module, rare | craft 90000 Credits, 540 Thulium, 4320 s | research 39600 s, 14400 science | /wiki/03-Mechanics/Research.md
Flux Cell | module, epic | craft 125000 Credits, 750 Thulium, 6000 s | research 54000 s, 20000 science | /wiki/03-Mechanics/Research.md
Mender | module, epic | craft 150000 Credits, 900 Thulium, 7200 s | research 64800 s, 24000 science | /wiki/03-Mechanics/Research.md
Regen Coil | module, rare | craft 55000 Credits, 330 Thulium, 2640 s | research 25200 s, 8800 science | /wiki/03-Mechanics/Research.md
Aura Bar | module, epic | craft 125000 Credits, 750 Thulium, 6000 s | research 54000 s, 20000 science | /wiki/03-Mechanics/Research.md
```

### Void Forging {#tree-void-forging}

```tree research
Void Alloy | resource, mythical | craft 40000 Credits, 400 Thulium, 300 s | research 86400 s, 86400 science, 10 Dark Matter | 20 Ship Fragment, 7 Reinforced Hull Plate, 2 Velkonite Reinforced Plate, 10 Dark Matter, 3 Revenant Ash | /wiki/06-Items/Resources.md#void-alloy
Void Plate | resource, mythical | craft 100000 Credits, 1000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 14 Reinforced Hull Plate, 4 Power Core, 17 Orvium Reinforced Plate, 3 Dark Matter Plate, 2 Mite Swarm Core, 4 Void Alloy | /wiki/06-Items/Resources.md#void-plate
Abyssal Core | resource, mythical | craft 250000 Credits, 2500 Thulium, 1800 s | research 86400 s, 86400 science, 10 Dark Matter | 10 Power Core, 1 Ancient Control Unit, 2 Lurker Fang, 1 Leviathan Scale, 2 Shade Mask | /wiki/06-Items/Resources.md#abyssal-core
Abyssal Lance | laser, eternal | craft 14000000 Credits, 140000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Helios Beam, 400 Ship Fragment, 112 Reinforced Hull Plate, 40 Power Core, 200 Cataclysite, 40 Dark Matter, 3 Listener Shard, 8 Void Plate, 2 Abyssal Core | /wiki/06-Items/Lasers.md#lasers
Damage Amp V | laser-amp, eternal | craft 7000000 Credits, 70000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Damage Amp IV, 100 Ship Fragment, 28 Reinforced Hull Plate, 100 Cataclysite, 15 Dark Matter, 2 Angler Lure, 3 Void Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp V | laser-amp, eternal | craft 7000000 Credits, 70000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Crit Amp IV, 100 Ship Fragment, 28 Reinforced Hull Plate, 100 Cataclysite, 15 Dark Matter, 2 Angler Lure, 3 Void Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp V | laser-amp, eternal | craft 7000000 Credits, 70000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Penetration Amp IV, 100 Ship Fragment, 28 Reinforced Hull Plate, 60 Cataclysite, 100 Quorvium, 15 Dark Matter, 2 Angler Lure, 3 Void Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Void Aegis Core | shield, eternal | craft 18000000 Credits, 180000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Heavy Shield Core, 300 Ship Fragment, 84 Reinforced Hull Plate, 20 Power Core, 100 Cataclysite, 30 Dark Matter, 5 Revenant Ash, 6 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cores
Capacity Shield Cell V | shield-cell, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Capacity Shield Cell IV, 150 Ship Fragment, 56 Reinforced Hull Plate, 12 Power Core, 80 Cataclysite, 20 Dark Matter, 4 Revenant Ash, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell V | shield-cell, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Absorption Shield Cell IV, 150 Ship Fragment, 56 Reinforced Hull Plate, 12 Power Core, 80 Cataclysite, 20 Dark Matter, 4 Revenant Ash, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cells
Hull Plating IV | hull-plating, eternal | craft 9000000 Credits, 90000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Hull Plating III, 400 Ship Fragment, 140 Reinforced Hull Plate, 30 Power Core, 20 Dark Matter, 2 Leviathan Scale, 5 Void Plate, 1 Abyssal Core | /wiki/06-Items/Hull-Plating.md#the-three-platings
Repair Drone V | extra, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Repair Drone IV, 150 Ship Fragment, 42 Reinforced Hull Plate, 10 Power Core, 10 Dark Matter, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Extras.md#repair-drones
Laser Optics VI | extra, eternal | craft 350000000 Credits, 3500000 Thulium, 14400 s | research 259200 s, 259200 science, 10 Dark Matter | 1 Laser Optics V, 1000 Ship Fragment, 210 Reinforced Hull Plate, 120 Power Core, 56 Orvium Reinforced Plate, 100 Dark Matter, 3 Listener Shard, 20 Void Plate, 3 Abyssal Core | /wiki/06-Items/Extras.md#laser-optics
Engine IV | engine, eternal | craft 18000000 Credits, 180000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Engine III, 300 Ship Fragment, 56 Reinforced Hull Plate, 30 Power Core, 30 Dark Matter, 3 Lurker Fang, 6 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#engines
Impulse Thruster V | thruster, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Impulse Thruster IV, 200 Ship Fragment, 28 Reinforced Hull Plate, 16 Power Core, 15 Dark Matter, 2 Shade Mask, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster V | thruster, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Momentum Thruster IV, 200 Ship Fragment, 28 Reinforced Hull Plate, 16 Power Core, 15 Dark Matter, 2 Shade Mask, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#thrusters
Adaptive Core IV | hybrid-generator, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Adaptive Core III, 200 Ship Fragment, 42 Reinforced Hull Plate, 20 Power Core, 20 Dark Matter, 2 Shade Mask, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Abyssal Drone | drone, eternal | craft 230000000 Credits, 2300000 Thulium, 14400 s | research 259200 s, 259200 science, 10 Dark Matter | 1 Master Drone, 1000 Ship Fragment, 280 Reinforced Hull Plate, 100 Power Core, 100 Dark Matter, 1 Flagship Log, 2 Listener Shard, 15 Void Plate, 4 Abyssal Core | /wiki/06-Items/Drones.md#available-drones
Rivet IV | rocket, eternal | craft 900000 Credits, 9000 Thulium, 600 s, x100 | research 36000 s, 36000 science, 10 Dark Matter | 100 Rivet III, 20 Ship Fragment, 7 Reinforced Hull Plate, 5 Dark Matter, 2 Void Alloy | /wiki/06-Items/Rockets.md#the-twelve-rockets
Lancet IV | rocket, eternal | craft 900000 Credits, 9000 Thulium, 600 s, x100 | research 36000 s, 36000 science, 10 Dark Matter | 100 Lancet III, 20 Ship Fragment, 7 Reinforced Hull Plate, 5 Dark Matter, 2 Void Alloy | /wiki/06-Items/Rockets.md#the-twelve-rockets
Ember IV | rocket, eternal | craft 900000 Credits, 9000 Thulium, 600 s, x100 | research 36000 s, 36000 science, 10 Dark Matter | 100 Ember III, 20 Ship Fragment, 7 Reinforced Hull Plate, 5 Dark Matter, 2 Void Alloy | /wiki/06-Items/Rockets.md#the-twelve-rockets
Scatter IV | rocket, eternal | craft 900000 Credits, 9000 Thulium, 600 s, x100 | research 36000 s, 36000 science, 10 Dark Matter | 100 Scatter III, 20 Ship Fragment, 7 Reinforced Hull Plate, 5 Dark Matter, 2 Void Alloy | /wiki/06-Items/Rockets.md#the-twelve-rockets

Void Alloy => Void Plate
Void Alloy => Abyssal Core
Void Alloy => Rivet IV
Void Alloy => Lancet IV
Void Alloy => Ember IV
Void Alloy => Scatter IV
Void Plate => Abyssal Lance
Void Plate => Damage Amp V
Void Plate => Crit Amp V
Void Plate => Penetration Amp V
Void Plate => Void Aegis Core
Void Plate => Capacity Shield Cell V
Void Plate => Absorption Shield Cell V
Void Plate => Hull Plating IV
Void Plate => Repair Drone V
Void Plate => Laser Optics VI
Void Plate => Engine IV
Void Plate => Impulse Thruster V
Void Plate => Momentum Thruster V
Void Plate => Adaptive Core IV
Void Plate => Abyssal Drone
Abyssal Core => Abyssal Lance
Abyssal Core => Void Aegis Core
Abyssal Core => Capacity Shield Cell V
Abyssal Core => Absorption Shield Cell V
Abyssal Core => Hull Plating IV
Abyssal Core => Repair Drone V
Abyssal Core => Laser Optics VI
Abyssal Core => Engine IV
Abyssal Core => Impulse Thruster V
Abyssal Core => Momentum Thruster V
Abyssal Core => Adaptive Core IV
Abyssal Core => Abyssal Drone
```


<!-- research-tree:end -->

## Design delle navi e slot corazza {#ship-technologies}

La famiglia Navi della vista Ricerca del tuo Skylab contiene due tipi di tecnologie che non sono creazioni. L’albero qui sopra le lascia fuori, perché ciò che aprono è uno slot o una conversione, non un oggetto.

- **Slot corazza.** Una tecnologia per ogni [slot corazza](/wiki/06-Items/Hull-Plating.md#hull-plate-slots) delle quattro navi che costruisci. Ciascuna viene dopo la precedente, la prima dopo la tecnologia della nave stessa. Nel gioco gli slot di una nave sono un’unica scheda con un punto per ogni slot.
- **Design delle navi.** Una tecnologia per ogni [design](/wiki/03-Mechanics/Ship-Designs.md). Ciascuna ha bisogno della tecnologia della sua nave e di quella della Dark Matter Plate.

I loro tempi, il loro Dark Matter e i totali sono nella pagina [Design delle navi](/wiki/03-Mechanics/Ship-Designs.md#the-technologies).

## Moduli dello Skylab {#module-technologies}

La famiglia Skylab della vista Ricerca contiene ancora un tipo di tecnologia che non è una fabbricazione: i livelli del **Modulo Motori**, del **Modulo Difesa** e del **Modulo Radar**, che il livello quindici del Core sblocca. Ogni livello ha una tecnologia sua e si costruisce solo dopo di essa; il primo livello di ogni modulo non chiede Dark Matter, i successivi ne chiedono di più a ogni livello. L’albero qui sopra li lascia fuori, perché ciò che aprono è un livello di modulo e non un oggetto. Il loro Dark Matter si aggiunge ai totali qui sopra, e [Dark Matter](/wiki/03-Mechanics/Dark-Matter.md) lo somma. I loro tempi e ciò che fa ogni modulo sono nell’articolo [Skylab](/wiki/03-Mechanics/Skylab.md).

## Pilota {#pilot-technologies}

La famiglia Pilota della vista Ricerca contiene tecnologie che non sono fabbricazioni: non producono nulla nell’Assemblaggio. La maggior parte sono **potenziamenti permanenti** per te. L’albero qui sopra le lascia fuori, perché ciò che aprono è un potenziamento e non un oggetto.

- **Quanto costano.** Oltre alla scienza e al Dark Matter, un potenziamento chiede **crediti e Thulium**. Il Centro prende tutto all’inizio della ricerca e restituisce tutto se la annulli prima che finisca.
- **Restano.** Come il resto delle tue ricerche, queste tecnologie restano dopo il reset, e con esse i loro potenziamenti.
- **In serie.** Ogni livello richiede il precedente, e un livello più alto sostituisce quello più basso: la tabella mostra il totale che dà ogni livello, non quanto aggiunge.
- **Spuntini efficienti** (Kebab, Pelmeni, Burger) aggiungono scafo a ogni tua nave, in entrambe le configurazioni.
- **Retroporta sigillata** alza il limite di trasporto di ogni razzo, ovunque tu lo compri, lo crei o lo scambi.
- **Estrazione con escavatore** dà a un [escavatore gigante](/wiki/03-Mechanics/Giant-Excavator.md) che avvii una quota che tiene finché non riposa: ogni cassa che deposita contiene altrettanto in più, Thulium e minerale insieme, chiunque avvii le sue sessioni successive, lo rifornisca o raccolga le casse. L’escavatore tiene la quota più alta ricevuta: un pilota con un livello più alto la alza, un livello più basso non la abbassa mai. Il pannello di controllo dell’escavatore mostra la quota, chi l’ha data e di chi è la sessione.
- **Teoria dei campi** alza la parte di ogni colpo che i tuoi scudi assorbono. Una nave senza scudo non riceve nulla.
- **Conoscenza dormiente** paga punti reset per ogni livello quando la sua ricerca finisce nel Centro, e di nuovo dopo ogni reset ([Guadagnare punti reset](/wiki/03-Mechanics/Wipe-Timeline.md#earning-wipe-points)). Oltre al livello precedente, richiede una parte delle altre tecnologie ricercate (contano quelle della famiglia Pilota, non le cinque di Conoscenza dormiente), in qualunque modo tu le abbia ottenute; la tabella mostra ogni parte e quante tecnologie sono.

<!-- research-pilot:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| Tecnologia | Cosa dà | Richiede prima | Tempo di ricerca | Dark Matter | Crediti | Thulium |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| Spuntini efficienti: Kebab | +5.000 scafo su tutte le tue navi | – | 10 h | 10 | 250.000 | 2.500 |
| Spuntini efficienti: Pelmeni | +10.000 scafo su tutte le tue navi | Spuntini efficienti: Kebab | 1 g | 20 | 1.000.000 | 10.000 |
| Spuntini efficienti: Burger | +15.000 scafo su tutte le tue navi | Spuntini efficienti: Pelmeni | 2 g | 30 | 3.500.000 | 35.000 |
| Retroporta sigillata I | +25% limite di trasporto dei razzi | – | 6 h | 5 | 100.000 | 1.000 |
| Retroporta sigillata II | +50% limite di trasporto dei razzi | Retroporta sigillata I | 10 h | 10 | 300.000 | 3.000 |
| Retroporta sigillata III | +100% limite di trasporto dei razzi | Retroporta sigillata II | 1 g | 15 | 750.000 | 7.500 |
| Retroporta sigillata IV | +150% limite di trasporto dei razzi | Retroporta sigillata III | 2 g | 25 | 1.750.000 | 17.500 |
| Retroporta sigillata V | +200% limite di trasporto dei razzi | Retroporta sigillata IV | 3 g | 40 | 3.500.000 | 35.000 |
| Estrazione con escavatore I | +20% resa dell’escavatore | – | 1 g | 10 | 500.000 | 5.000 |
| Estrazione con escavatore II | +30% resa dell’escavatore | Estrazione con escavatore I | 2 g | 20 | 1.500.000 | 15.000 |
| Estrazione con escavatore III | +40% resa dell’escavatore | Estrazione con escavatore II | 3 g | 30 | 4.000.000 | 40.000 |
| Teoria dei campi I | +4% assorbimento dello scudo | – | 1 g | 20 | 500.000 | 5.000 |
| Teoria dei campi II | +7% assorbimento dello scudo | Teoria dei campi I | 2 g | 40 | 1.500.000 | 15.000 |
| Teoria dei campi III | +10% assorbimento dello scudo | Teoria dei campi II | 3 g | 60 | 5.000.000 | 50.000 |
| Conoscenza dormiente I | +50 punti reset | 20% delle altre tecnologie (30 su 146) | 1 h | – | – | – |
| Conoscenza dormiente II | +50 punti reset | Conoscenza dormiente I; 40% delle altre tecnologie (59 su 146) | 1 h | – | – | – |
| Conoscenza dormiente III | +50 punti reset | Conoscenza dormiente II; 60% delle altre tecnologie (88 su 146) | 1 h | – | – | – |
| Conoscenza dormiente IV | +50 punti reset | Conoscenza dormiente III; 80% delle altre tecnologie (117 su 146) | 1 h | – | – | – |
| Conoscenza dormiente V | +50 punti reset | Conoscenza dormiente IV; 100% delle altre tecnologie (146 su 146) | 1 h | – | – | – |

<!-- research-pilot:end -->

## Tutte le tecnologie {#all-the-technologies}

<!-- research-technologies:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| Tecnologia | Richiede prima | Classe | Tempo di ricerca | Scienza | Dark Matter |
| :--- | :--- | :--- | ---: | ---: | ---: |
| [Impulse Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | – | A | 30 min | 1.800 | – |
| [Impulse Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | [Impulse Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | B | 3 h | 10.800 | – |
| [Impulse Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Impulse Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | C | 10 h | 36.000 | 10 |
| [Momentum Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | – | A | 30 min | 1.800 | – |
| [Momentum Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | [Momentum Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | B | 3 h | 10.800 | – |
| [Momentum Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Momentum Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | C | 10 h | 36.000 | 10 |
| [Engine III](/wiki/06-Items/Propulsion.md#engines) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Engine II](/wiki/06-Items/Propulsion.md#engines) | B | 3 h | 10.800 | – |
| [Absorption Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | – | A | 30 min | 1.800 | – |
| [Absorption Shield Cell III](/wiki/06-Items/Shields.md#shield-cells) | [Absorption Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | B | 3 h | 10.800 | – |
| [Absorption Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | [Absorption Shield Cell III](/wiki/06-Items/Shields.md#shield-cells), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10 h | 36.000 | 10 |
| [Capacity Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | – | A | 30 min | 1.800 | – |
| [Capacity Shield Cell III](/wiki/06-Items/Shields.md#shield-cells) | [Capacity Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | B | 3 h | 10.800 | – |
| [Capacity Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | [Capacity Shield Cell III](/wiki/06-Items/Shields.md#shield-cells), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10 h | 36.000 | 10 |
| [Heavy Shield Core](/wiki/06-Items/Shields.md#shield-cores) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | B | 3 h | 10.800 | – |
| [Quantum Laser III](/wiki/06-Items/Lasers.md#lasers) | – | B | 3 h | 10.800 | – |
| [Starfire-III](/wiki/06-Items/Lasers.md#lasers) | [Quantum Laser III](/wiki/06-Items/Lasers.md#lasers) | D | 1 g | 86.400 | 10 |
| [Helios Beam](/wiki/06-Items/Lasers.md#lasers) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Starfire-III](/wiki/06-Items/Lasers.md#lasers) | D | 1 g | 86.400 | 10 |
| [Damage Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Damage Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | C | 10 h | 36.000 | 10 |
| [Crit Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Crit Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | C | 10 h | 36.000 | 10 |
| [Laser Damage Booster II](/wiki/06-Items/Boosters.md#active-boosters) | – | B | 3 h | 10.800 | – |
| [Shield Wall Booster II](/wiki/06-Items/Boosters.md#active-boosters) | – | B | 3 h | 10.800 | – |
| [Hull Plating Booster II](/wiki/06-Items/Boosters.md#active-boosters) | – | B | 3 h | 10.800 | – |
| [Master Drone](/wiki/06-Items/Drones.md#available-drones) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10 h | 36.000 | – |
| [Paragon](/wiki/02-Ships/Paragon.md) | – | B | 6 h | 21.600 | – |
| [Ironclad](/wiki/02-Ships/Ironclad.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 1 g | 86.400 | 10 |
| [Storm](/wiki/02-Ships/Storm.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 1 g | 86.400 | 10 |
| [Wraith](/wiki/02-Ships/Wraith.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 2 g | 172.800 | 10 |
| [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | – | D | 1 g | 86.400 | 10 |
| [N.I.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | – | B | 3 h | 10.800 | – |
| [N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | D | 1 g | 86.400 | 10 |
| [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | – | A | 30 min | 1.800 | – |
| [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | C | 10 h | 36.000 | – |
| [Extra Slots CPU III](/wiki/06-Items/Extras.md#extra-slots-cpus) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | D | 1 g | 86.400 | 10 |
| [Base CPU I](/wiki/06-Items/Extras.md#base-cpus) | – | B | 3 h | 10.800 | – |
| [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | [Base CPU I](/wiki/06-Items/Extras.md#base-cpus), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10 h | 36.000 | – |
| [Jump CPU](/wiki/06-Items/Extras.md#jump-cpu) | [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | D | 1 g | 86.400 | 10 |
| [Auto-Repair CPU](/wiki/06-Items/Extras.md#auto-repair-cpu) | – | B | 6 h | 21.600 | – |
| [Testudo Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10 h | 36.000 | 5 |
| [Bodkin Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Asterism Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 g | 86.400 | 13 |
| [Asterism Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10 h | 36.000 | 5 |
| [Gemini Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | D | 2 g | 172.800 | 20 |
| [Adamant Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10 h | 36.000 | 5 |
| [Ballista Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Bodkin Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 g | 86.400 | 13 |
| [Stiletto Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Gemini Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 2 g | 172.800 | 20 |
| [Rampart Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Sanctum Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 2 g | 172.800 | 20 |
| [Sanctum Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Testudo Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 g | 86.400 | 13 |
| [Shrike Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Centurion Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | C | 10 h | 36.000 | 5 |
| [Culler Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Shrike Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 g | 86.400 | 13 |
| [Redoubt Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Adamant Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 g | 86.400 | 13 |
| [Auger Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Gyre Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 g | 86.400 | 13 |
| [Cordon Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Redoubt Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 g | 86.400 | 13 |
| [Centurion Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10 h | 36.000 | 5 |
| [Gyre Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | D | 1 g | 86.400 | 13 |
| [Damage Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | – | A | 30 min | 1.800 | – |
| [Damage Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Damage Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | B | 3 h | 10.800 | – |
| [Crit Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | – | A | 30 min | 1.800 | – |
| [Crit Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Crit Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | B | 3 h | 10.800 | – |
| [Penetration Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | – | A | 30 min | 1.800 | – |
| [Penetration Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Penetration Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | B | 3 h | 10.800 | – |
| [Penetration Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Penetration Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | C | 10 h | 36.000 | 10 |
| [Hull Plating II](/wiki/06-Items/Hull-Plating.md#the-three-platings) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | D | 1 g | 86.400 | 25 |
| [Hull Plating III](/wiki/06-Items/Hull-Plating.md#the-three-platings) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Hull Plating II](/wiki/06-Items/Hull-Plating.md#the-three-platings) | D | 2 g | 172.800 | 40 |
| [Engine II](/wiki/06-Items/Propulsion.md#engines) | – | A | 30 min | 1.800 | – |
| [Adaptive Core II](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | – | A | 30 min | 1.800 | – |
| [Adaptive Core III](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | [Adaptive Core II](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | B | 3 h | 10.800 | – |
| [Energetic Wall II](/wiki/06-Items/Extras.md#energetic-wall) | – | B | 6 h | 21.600 | – |
| [P.E.T. Station I](/wiki/06-Items/Extras.md) | – | B | 3 h | 10.800 | – |
| [P.E.T. Station II](/wiki/06-Items/Extras.md) | [P.E.T. Station I](/wiki/06-Items/Extras.md) | C | 10 h | 36.000 | – |
| [P.E.T. Station III](/wiki/06-Items/Extras.md) | [P.E.T. Station II](/wiki/06-Items/Extras.md) | D | 1 g | 86.400 | – |
| [Auto-Rocket CPU](/wiki/06-Items/Extras.md#auto-rocket-cpu) | – | C | 10 h | 36.000 | – |
| [Ultra Core](/wiki/06-Items/Lasers.md#laser-ammunition) | – | A | 30 min | 1.800 | – |
| [Experimental Fusion Core](/wiki/06-Items/Lasers.md#laser-ammunition) | [Ultra Core](/wiki/06-Items/Lasers.md#laser-ammunition) | B | 4 h | 14.400 | – |
| [Siphon Battery II](/wiki/06-Items/Lasers.md#siphon-battery) | – | A | 1 h | 3.600 | – |
| [Antimatter Battery I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | [Siphon Battery II](/wiki/06-Items/Lasers.md#siphon-battery) | B | 3 h | 10.800 | – |
| [Antimatter Battery II](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | [Antimatter Battery I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | C | 8 h | 28.800 | – |
| [Dark Matter Ammo I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | – | A | 1 h | 3.600 | – |
| [Dark Matter Ammo II](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | [Dark Matter Ammo I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | B | 6 h | 21.600 | – |
| [Lancet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30 min | 1.800 | – |
| [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3 h | 10.800 | – |
| [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30 min | 1.800 | – |
| [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3 h | 10.800 | – |
| [Ember II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30 min | 1.800 | – |
| [Ember III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Ember II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3 h | 10.800 | – |
| [Scatter II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30 min | 1.800 | – |
| [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Scatter II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3 h | 10.800 | – |
| [Freeze Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4 h | 14.400 | – |
| [EMP Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4 h | 14.400 | – |
| [Shield Breaker](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 6 h | 21.600 | – |
| [Toxic Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4 h | 14.400 | – |
| [Marking Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4 h | 14.400 | – |
| [Cooldown Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | C | 8 h | 28.800 | – |
| [Gravitational N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | [N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | D | 1 g | 86.400 | 10 |
| [Support Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 6 h | 21.600 | – |
| [Rocket Launcher II](/wiki/06-Items/Extras.md) | – | D | 2 g | 172.800 | – |
| [Rocket Launcher III](/wiki/06-Items/Extras.md) | [Rocket Launcher II](/wiki/06-Items/Extras.md) | D | 4 g | 345.600 | – |
| [Rocket Launcher IV](/wiki/06-Items/Extras.md) | [Rocket Launcher III](/wiki/06-Items/Extras.md) | D | 7 g | 604.800 | – |
| [Rocket Launcher V](/wiki/06-Items/Extras.md) | [Rocket Launcher IV](/wiki/06-Items/Extras.md) | D | 10 g | 864.000 | – |
| [Mine II](/wiki/06-Items/Extras.md#mine) | – | B | 3 h | 10.800 | – |
| [Mine III](/wiki/06-Items/Extras.md#mine) | [Mine II](/wiki/06-Items/Extras.md#mine) | B | 6 h | 21.600 | – |
| [Laser Optics I](/wiki/06-Items/Extras.md#laser-optics) | – | B | 3 h | 10.800 | – |
| [Laser Optics II](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics I](/wiki/06-Items/Extras.md#laser-optics) | B | 6 h | 21.600 | – |
| [Laser Optics III](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics II](/wiki/06-Items/Extras.md#laser-optics) | C | 10 h | 36.000 | – |
| [Laser Optics IV](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics III](/wiki/06-Items/Extras.md#laser-optics) | D | 16 h | 57.600 | – |
| [Laser Optics V](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics IV](/wiki/06-Items/Extras.md#laser-optics) | D | 1 g | 86.400 | – |
| [Miyuki](/wiki/02-Ships/Miyuki.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 1 g | 86.400 | 10 |
| [Miyuki II](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki](/wiki/02-Ships/Miyuki.md) | D | 1 g | 86.400 | 10 |
| [Miyuki III](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki II](/wiki/02-Ships/Miyuki.md) | D | 1 g | 86.400 | 10 |
| [Miyuki IV](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki III](/wiki/02-Ships/Miyuki.md) | D | 2 g | 172.800 | 10 |
| [Miyuki V](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki IV](/wiki/02-Ships/Miyuki.md) | D | 2 g | 172.800 | 10 |
| [Organic Scanner I](/wiki/06-Items/Extras.md) | – | A | 30 min | 1.800 | – |
| [Organic Scanner II](/wiki/06-Items/Extras.md) | [Organic Scanner I](/wiki/06-Items/Extras.md) | B | 2 h | 7.200 | – |
| [Plating Bar](/wiki/03-Mechanics/Research.md) | – | D | 15 h | 20.000 | – |
| [Shield Block](/wiki/03-Mechanics/Research.md) | – | D | 15 h | 20.000 | – |
| [Absorber T](/wiki/03-Mechanics/Research.md) | – | D | 17 h | 22.400 | – |
| [Shield Pip](/wiki/03-Mechanics/Research.md) | – | B | 3 h | 4.000 | – |
| [Focus Lens](/wiki/03-Mechanics/Research.md) | – | D | 16 h | 21.600 | – |
| [Crit Coil](/wiki/03-Mechanics/Research.md) | – | D | 18 h | 24.000 | – |
| [Penetrator](/wiki/03-Mechanics/Research.md) | – | C | 10 h | 13.800 | – |
| [Drive Line](/wiki/03-Mechanics/Research.md) | – | C | 10 h | 13.800 | – |
| [Loop Engine](/wiki/03-Mechanics/Research.md) | – | D | 17 h | 22.400 | – |
| [Evasion Fin](/wiki/03-Mechanics/Research.md) | – | D | 11 h | 14.400 | – |
| [Flux Cell](/wiki/03-Mechanics/Research.md) | – | D | 15 h | 20.000 | – |
| [Mender](/wiki/03-Mechanics/Research.md) | – | D | 18 h | 24.000 | – |
| [Regen Coil](/wiki/03-Mechanics/Research.md) | – | C | 7 h | 8.800 | – |
| [Aura Bar](/wiki/03-Mechanics/Research.md) | – | D | 15 h | 20.000 | – |
| [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | – | D | 1 g | 86.400 | 10 |
| [Void Plate](/wiki/06-Items/Resources.md#void-plate) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | D | 1 g | 86.400 | 10 |
| [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core) | [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | D | 1 g | 86.400 | 10 |
| [Abyssal Lance](/wiki/06-Items/Lasers.md#lasers) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Helios Beam](/wiki/06-Items/Lasers.md#lasers), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2 g | 172.800 | 10 |
| [Damage Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Damage Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 g | 86.400 | 10 |
| [Crit Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Crit Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 g | 86.400 | 10 |
| [Penetration Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Penetration Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 g | 86.400 | 10 |
| [Void Aegis Core](/wiki/06-Items/Shields.md#shield-cores) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Heavy Shield Core](/wiki/06-Items/Shields.md#shield-cores), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2 g | 172.800 | 10 |
| [Capacity Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Capacity Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 g | 86.400 | 10 |
| [Absorption Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | [Absorption Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells), [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 g | 86.400 | 10 |
| [Hull Plating IV](/wiki/06-Items/Hull-Plating.md#the-three-platings) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Hull Plating III](/wiki/06-Items/Hull-Plating.md#the-three-platings), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2 g | 172.800 | 10 |
| [Repair Drone V](/wiki/06-Items/Extras.md#repair-drones) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 g | 86.400 | 10 |
| [Laser Optics VI](/wiki/06-Items/Extras.md#laser-optics) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Laser Optics V](/wiki/06-Items/Extras.md#laser-optics), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 3 g | 259.200 | 10 |
| [Engine IV](/wiki/06-Items/Propulsion.md#engines) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Engine III](/wiki/06-Items/Propulsion.md#engines), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2 g | 172.800 | 10 |
| [Impulse Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Impulse Thruster IV](/wiki/06-Items/Propulsion.md#thrusters), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 g | 86.400 | 10 |
| [Momentum Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Momentum Thruster IV](/wiki/06-Items/Propulsion.md#thrusters), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 g | 86.400 | 10 |
| [Adaptive Core IV](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Adaptive Core III](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 g | 86.400 | 10 |
| [Abyssal Drone](/wiki/06-Items/Drones.md#available-drones) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Master Drone](/wiki/06-Items/Drones.md#available-drones), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 3 g | 259.200 | 10 |
| [Rivet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10 h | 36.000 | 10 |
| [Lancet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10 h | 36.000 | 10 |
| [Ember IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Ember III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10 h | 36.000 | 10 |
| [Scatter IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10 h | 36.000 | 10 |

Le classi, per tempo di ricerca:

| Classe | Tempo di ricerca | Tecnologie | Una dopo l’altra | Scienza | Dark Matter |
| :--- | :--- | ---: | ---: | ---: | ---: |
| A | da 30 min a 1 h | 18 | 10 h | 36.000 | 0 |
| B | da 2 h a 6 h | 39 | 6 g 1 h | 515.200 | 0 |
| C | da 7 h a 10 h | 27 | 10 g 23 h | 886.000 | 135 |
| D | da 11 h a 10 g | 63 | 93 g 5 h | 7.696.800 | 559 |
| Tutte |  | 147 | 110 g 15 h | 9.134.000 | 694 |

Ricercato una tecnologia dopo l’altra, l’intero albero richiede 110 g 15 h. Con il boost sempre attivo richiede 55 g 7 h 30 min, cioè 56 boost e 280.000 Thulium; la scienza è la stessa.

<!-- research-technologies:end -->

## Le CPU {#the-cpus}

Anche le nuove CPU si ricercano qui, poi si creano nell’Assemblaggio. La stessa tabella e le stesse note sono nella pagina [Extra](/wiki/06-Items/Extras.md#research-cpus).

<!-- research-cpus:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| CPU | Tempo di ricerca | Richiede prima | Thulium per la creazione | Tempo di creazione |
| :--- | :--- | :--- | ---: | ---: |
| [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | 30 min | – | 12.000 | 5 min |
| [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | 10 h | [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | 30.000 | 10 min |
| [Extra Slots CPU III](/wiki/06-Items/Extras.md#extra-slots-cpus) | 1 g | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | 75.000 | 15 min |
| [Base CPU I](/wiki/06-Items/Extras.md#base-cpus) | 3 h | – | 8.000 | 5 min |
| [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | 10 h | [Base CPU I](/wiki/06-Items/Extras.md#base-cpus), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | 20.000 | 10 min |
| [Jump CPU](/wiki/06-Items/Extras.md#jump-cpu) | 1 g | [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | 40.000 | 15 min |
| [Auto-Repair CPU](/wiki/06-Items/Extras.md#auto-repair-cpu) | 6 h | – | 15.000 | 10 min |
| [Energetic Wall II](/wiki/06-Items/Extras.md#energetic-wall) | 6 h | – | 600 | 2 min |
| [Auto-Rocket CPU](/wiki/06-Items/Extras.md#auto-rocket-cpu) | 10 h | – | 20.000 | 15 min |
| [Mine II](/wiki/06-Items/Extras.md#mine) | 3 h | – | 200 | 2 min |
| [Mine III](/wiki/06-Items/Extras.md#mine) | 6 h | [Mine II](/wiki/06-Items/Extras.md#mine) | 400 | 5 min |
| [Organic Scanner I](/wiki/06-Items/Extras.md) | 30 min | – | 10.000 | 10 min |
| [Organic Scanner II](/wiki/06-Items/Extras.md) | 2 h | [Organic Scanner I](/wiki/06-Items/Extras.md) | 20.000 | 15 min |

Nessuna si vende nel Negozio: ricerca la tecnologia, poi crea la CPU nell’Assemblaggio. Passa il puntatore su una CPU nel suo albero per vedere che cosa chiede l’Assemblaggio per crearla.

### Extra Slots CPUs

- **Che cosa fanno.** Le Extra Slots CPU I, II e III danno a ogni nave 3, 5 e 7 slot extra in più, cioè 6, 8 e 10 in tutto su una nave che ne ha già 3, e 5, 7 e 9 su una che ne ha già 2. Una CPU superiore sostituisce la precedente: la II non si somma alla I.
- **Installata, non trasportata.** Una Extra Slots CPU non è un oggetto: quando la ritiri nell’Assemblaggio si installa da sola nel tuo Skylab, per ogni nave in entrambe le configurazioni, e non occupa nessuno slot. Resta anche dopo il reset.
- **In ordine.** Creale una dopo l’altra: la II solo quando la I è installata, la III solo quando la II è installata; fino ad allora l’Assemblaggio ti dice quale installare prima. Le tre costano 117.000 Thulium in tutto: 12.000, 30.000 e 75.000.

### Jump CPU

- **Che cosa fa.** Fa saltare la tua nave in qualsiasi settore di corporazione del tuo mondo, della tua corporazione come delle altre, settori base inclusi (`M`, `T` e `G`, settori da 1 a 4), per **500 Thulium** a salto. Non ha limiti di utilizzi: paghi solo il Thulium. Non porta mai in un settore pericoloso (`DS`) né in un settore neutrale (`N`).
- **Il salto.** Premi lo slot JMP, scegli il settore sulla mappa del Sistema stellare e conferma: la nave si carica per 5 secondi, poi arriva a un portale di quel settore, protetta come dopo qualsiasi salto di portale. Dopo il tuo arrivo la CPU si raffredda per 30 secondi.
- **Non in combattimento.** Non può partire entro 10 secondi da uno sparo o da un colpo subito, e uno sparo o un colpo durante la carica annulla il salto; allora non si paga nulla. Non puoi saltare mentre sei occultato.
- **Non da un settore neutrale:** un pilota in un settore neutrale o senza corporazione non può usarla.
- Può lasciare un settore pericoloso quando non sei in combattimento.

### Base CPUs

- **Che cosa fanno.** Teletrasportano la tua nave alla base della tua corporazione, nella zona sicura attorno alla sua stazione (`M-1`, `T-1` o `G-1`, il settore con Mission Control), senza costi in Thulium. Si avviano dallo slot BSE della barra rapida.
- **Non in combattimento.** Una carica di 10 secondi, uguale per entrambe. Non può partire entro 10 secondi da uno sparo o da un colpo subito, né mentre sei occultato o se sei già nella zona sicura della tua base, e uno sparo o un colpo durante la carica la annulla.

| CPU | Utilizzi | Ricarica |
| :--- | ---: | ---: |
| [Base CPU I](/wiki/06-Items/Extras.md#base-cpus) | 10 | 10 min |
| [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | 25 | 5 min |

- **Si esaurisce, non si ricarica.** Ogni utilizzo consuma uno degli utilizzi della CPU, e una CPU senza utilizzi rimasti sparisce: creane una nuova. Con entrambe montate, si usa per prima la migliore (II).

### Auto-Repair CPU

- **Che cosa fa.** Lancia da solo il Repair Drone montato nei tuoi slot extra, ogni volta che avresti potuto lanciarlo a mano: il tuo scafo non è pieno, il drone non è già fuori e sono passati 10 secondi dall’ultimo colpo. Non c’è nessuna soglia di scafo da impostare.
- Occupa uno slot extra tutto suo e non fa nulla senza un Repair Drone in uno slot extra della stessa configurazione. Non lancia mai un Repair Drone in uno slot abilità (quello è il pulsante Emergency Repair).
- **Se fermi il drone a mano,** la CPU lo lascia stare finché il tuo scafo non è di nuovo pieno, o finché non lanci tu il drone.

### Auto-Rocket CPU

- **Che cosa fa.** Finché è su ON e sei in combattimento (i tuoi laser sono su un alieno, su un pilota nemico o su un asteroide), spara da sola il tuo razzo attivo, l’ultimo che hai lanciato, su quel bersaglio, ogni volta che la pressione del tasto Lancia razzo funzionerebbe: il timer dei razzi è pronto e te ne resta uno. Il server controlla ogni lancio come controlla i tuoi. Contro un asteroide spende razzi come contro una nave, quindi tienila su OFF finché estrai soltanto.
- **L’interruttore.** Montala in uno slot Extra e premi il suo slot ARL per portarla su ON o OFF. Parte su OFF e resta come l’hai lasciata, anche quando accedi di nuovo. Lo slot dice ON o OFF e si illumina quando la CPU spara.
- **Che cosa non fa mai.** Non sceglie mai un bersaglio, non spara mai da una zona sicura né con l’occultamento attivo, e non spara mai un razzo N.U.K.E. o N.I.K.E. Un razzo che lanci tu funziona sempre. Se per 3 minuti non premi un tasto, non fai clic né muovi il mouse, aspetta che tu faccia qualcosa.
- **Razzi finiti.** Te lo dice una volta e torna a sparare appena ne hai altri.


<!-- research-cpus:end -->
