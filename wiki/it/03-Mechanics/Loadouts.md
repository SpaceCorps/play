<!-- wiki-i18n source: 845b8be3ae0b697e -->
<!-- wiki-i18n title: Equipaggiamenti -->
# Equipaggiamenti {#loadouts}

Un **equipaggiamento** è una nave e **tutto ciò che vi è montato**, salvato per oggetto: laser, scudi, motori e Nuclei adattivi con i loro amplificatori, celle e propulsori, extra, slot abilità, placche di scafo, droni con la loro formazione, la barra rapida e il livello di forgia e gli incantamenti di ogni pezzo. Le munizioni e i razzi che trasporti vengono conservati per nome e quantità. Applicalo e la nave ha lo stesso equipaggiamento e le stesse statistiche. Puoi conservare **30 equipaggiamenti**, ognuno con un nome di al massimo 40 caratteri.

**In un minuto**

- Nella pagina **Hangar**, la barra **Equipaggiamenti** sotto la tabella delle navi salva la nave che guardi e applica uno già salvato.
- Un oggetto in un equipaggiamento è **bloccato**: non può essere venduto, messo in Asta, ceduto come donatore di una fusione della Forgia né eliminato. L’unica cosa che può ancora consumarlo è un **potenziamento di equipaggiamento nell’Assemblaggio**: chiede prima conferma, poi gli equipaggiamenti ricevono il pezzo potenziato. Anche ogni singolo oggetto può ricevere un **lucchetto**, che rifiuta anche questo.
- **Applica** mostra prima cosa cambierebbe. Su una nave c’è un solo equipaggiamento alla volta.
- In una partita dell’[Arena](/wiki/03-Mechanics/Arena.md) il tuo assetto viene **copiato** quando la partita si apre, così nulla di esso può andare perso.

## Salvare e applicare {#saving-and-applying}

- **Salva** conserva la nave com’è sotto un nome che digiti. Il **tasto C** conserva le sue due configurazioni: per impostazione predefinita si salvano **Entrambe**, o solo **Config. 1** o **Config. 2**. Gli oggetti restano tuoi.
- **Applica** apre un foglio con ciò che **va sulla nave**, ciò che **viene tolto**, ciò che **resta nell’equipaggiamento**, ciò che **lascia un’altra tua nave** e ciò che **non c’è più**, e solo il suo pulsante **Applica** cambia la nave. Sulla nave stessa dell’equipaggiamento ogni oggetto torna al suo slot. Su **un altro scafo** gli oggetti più forti che ci stanno prendono gli slot e il resto resta nell’equipaggiamento: cinque laser su un Protos con due slot laser montano i due migliori, su una nave più grande tutti e cinque. Le statistiche allora differiscono da quelle della nave originale.
- **Un oggetto sta su una nave alla volta.** Applicare toglie oggetti dalla nave su cui erano, e il foglio lo dice.
- Applicare segue le regole proprie dell’Hangar: una **zona sicura** e qualche secondo fuori dal combattimento ([L’Hangar in volo](/wiki/03-Mechanics/Hangar.md#when-it-is-open)). Il passaggio del tasto C tra le due configurazioni non viene cambiato dagli equipaggiamenti.
- L’**aspetto** che hai salvato viene rimesso dove è tuo e si adatta alla nave.
- **Rinomina**, **Sovrascrivi** (l’equipaggiamento contiene allora ciò che la nave ha adesso) ed **Elimina** chiedono prima. Eliminare un equipaggiamento non vende e non perde nulla: i suoi oggetti vengono sbloccati, a meno che un altro equipaggiamento o un lucchetto li trattenga.

## Oggetti bloccati {#locked-items}

Un oggetto è **bloccato** finché è in **un qualsiasi** equipaggiamento o sotto un **lucchetto**. Lo stesso oggetto può stare in più equipaggiamenti, e resta bloccato finché non li lascia tutti. Un piccolo segno sul suo riquadro dice perché: **Con lucchetto**, **In un equipaggiamento** o entrambi. Il pulsante del lucchetto compare al passaggio del mouse: metterlo o toglierlo. Munizioni, razzi e risorse arrivano in pile e non possono avere un lucchetto.

Il rifiuto è lo stesso ovunque: *Quell’oggetto è bloccato in un equipaggiamento o con un lucchetto. Sbloccalo prima.* Vale per l’Asta, il donatore di una fusione della Forgia, l’eliminazione dall’Hangar e ogni uso di un pezzo con **lucchetto** (compreso il potenziamento di un drone). Salire di grado, regolare, ridisporre e riparare nella Forgia cambiano un pezzo senza consumarlo, quindi non hanno mai avuto bisogno dello sblocco.

L’inventario ha dei **chip** per filtrare in base a questo: **Tutti**, **Bloccati**, **In un equipaggiamento**, **Lucchetto** e **Liberi**. Ha anche un menu **rarità**, un menu **livello di forgia**, **Confronta** (scegli due oggetti per vederli affiancati) e **Filtri**, combinazioni salvate di questi ([Inventario ed equipaggiamento](/wiki/03-Mechanics/Inventory.md)).

### Potenziare un pezzo che è in un equipaggiamento {#upgrading-a-piece-in-a-loadout}

Un potenziamento di equipaggiamento nell’Assemblaggio ([Potenziamenti dei moduli](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly): un Damage Amp III in un Damage Amp IV, uno Starfire-III in un Helios Beam) consuma un pezzo e ne crea uno nuovo. Quando il pezzo scelto si trova in equipaggiamenti, l’Assemblaggio **chiede prima** e li nomina (i primi cinque, poi «e altri N»). Se rispondi di sì, il lavoro parte come sempre, allo stesso prezzo e con lo stesso tempo.

- **Quando lo ritiri,** ogni equipaggiamento che conteneva il vecchio pezzo contiene al suo posto il nuovo, nello **stesso slot** della stessa configurazione, con gli **stessi moduli** (un laser conserva gli amplificatori salvati con lui). Il nuovo pezzo è bloccato in essi fin dal momento in cui esiste.
- **Mentre il lavoro è in corso,** questi equipaggiamenti non hanno alcun pezzo in quello slot: applicandone uno, il pezzo risulta tra quelli che non ci sono più. Conservano il posto per il nuovo pezzo e nulla viene segnato come perso.
- **Se annulli il lavoro,** il vecchio pezzo torna e gli equipaggiamenti lo seguono. Un lavoro ancora in attesa quando arriva il wipe viene annullato da questo allo stesso modo.
- **Resta rifiutato:** un pezzo con **lucchetto**, un pezzo **indossato su una nave** (toglilo prima: il pezzo potenziato torna libero e l’equipaggiamento lo rimette quando lo applichi), e un laser, uno scudo, un motore o un nucleo con moduli **davvero montati**. Un laser i cui amplificatori sono salvati solo in un equipaggiamento si può potenziare.

## Potenza {#power}

Ogni equipaggiamento mostra la sua **Potenza**: quanto è forte l’assetto in combattimento, calcolata dal server dai danni, scudo, scafo e velocità reali con i livelli di forgia e gli incantamenti. **Conta anche la tua progressione:** le competenze del pilota, la classe, il copilota, le biforcazioni e i moduli installati nella griglia del tipo di nave cambiano questi valori, quindi gli stessi oggetti possono finire in una fascia più alta per un pilota che è progredito. Il kit nave, il Flux e le abilità non contano nella Potenza. La **fascia** (**Iniziale**, **Intermedio** o **Avanzato**) è l’intervallo in cui cade. I tornei possono limitare la fascia di Potenza ([Tornei](/wiki/03-Mechanics/Tournaments.md#gear-rules)); il Competitivo non ha limite di equipaggiamento.

## Dopo un wipe {#after-a-wipe}

L’equipaggiamento, il suo nome, la nave, la disposizione degli slot, le abilità, i droni, la formazione e la barra rapida **sopravvivono al wipe**; i suoi **oggetti seguono le regole proprie del wipe** ([Il wipe e le tue navi](/wiki/03-Mechanics/Hangar.md#the-wipe-and-your-ships)). Ciò che non c’è più appare come **«n oggetti non ci sono più»**, e la scheda **Per rimpiazzare ciò che manca** dà il prezzo del rimpiazzo in crediti, Thulium e materiali con il tuo sconto del Negozio (i livelli di forgia non sono inclusi; se manca anche la nave, si aggiunge il suo prezzo).

## Build {#builds}

Un **build** è la forma condivisibile di un assetto (nomi di oggetti); un equipaggiamento è la forma che possiedi (oggetto per oggetto). **Salva come equipaggiamento** nella pagina dei Build conserva ciò che possiedi di un build, **Equipaggia** lo mette sulla tua nave, ed **Esporta come build** nella barra degli equipaggiamenti scrive un equipaggiamento in **I miei build** ([Build](/wiki/01-General/Recipe-Book.md)).
