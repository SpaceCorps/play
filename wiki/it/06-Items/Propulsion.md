<!-- wiki-i18n source: 9ead3d31bf4cc109 -->
<!-- wiki-i18n title: Propulsione -->
# Propulsione e velocità {#propulsion-speed}

I sistemi di propulsione determinano la velocità di movimento e la manovrabilità della tua nave.

## In un minuto {#in-one-minute}

- **I motori producono velocità, i propulsori ci stanno dentro e la aumentano.** Un motore ospita da uno a tre propulsori (un Engine I uno, un Engine II due, un Engine III e un Engine IV tre), e lo stesso vale per un Nucleo adattivo (il suo tier dice quanti).
- **Due famiglie di cinque tier ciascuna.** Gli Impulse Thruster danno più velocità fissa. I Momentum Thruster danno meno velocità fissa e moltiplicano di più la velocità. In entrambe le famiglie ogni tier è migliore di quello sotto, in entrambi i valori.
- **Quale dove.** Come regola, metti i Momentum in un Engine III o IV pieno (tre propulsori) e gli Impulse in un Nucleo adattivo; nei motori più piccoli i due sono vicini ai tier I e II e dal tier III in poi l’Impulse è avanti. [La tabella qui sotto](#which-thruster-where) ha i numeri. Il motore più veloce, un Engine IV con tre Momentum Thruster V, fa 63,3.
- **Come ottenerli.** Il tier I di ogni famiglia costa 20.000 crediti. I tier da II a V si creano nell’Assemblaggio, ciascuno da quello sotto, e un propulsore non cambia mai famiglia.

<!-- item-tree:begin -->
<!-- Generated from server/Data/Seeds/{items,recipes}.json and Resources/Rockets.json by scripts/trees-wiki.sh: don't edit by hand. -->

## Albero degli oggetti {#item-tree}

Ciò che crea l’Assemblaggio richiede prima la sua tecnologia; passa il puntatore su un oggetto per vedere quanto tempo serve a ricercarla. L’albero delle tecnologie, il carburante e il boost: [Ricerca](/wiki/03-Mechanics/Research.md).

```tree
Engine I | engine, shoddy | buy 20000 Credits | /wiki/06-Items/Propulsion.md#engines
Engine II | engine, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Engine I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#engines
Engine III | engine, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Engine II, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#engines
Engine IV | engine, eternal | craft 18000000 Credits, 180000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Engine III, 300 Ship Fragment, 56 Reinforced Hull Plate, 30 Power Core, 30 Dark Matter, 3 Lurker Fang, 6 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#engines
Impulse Thruster I | thruster, shoddy | buy 20000 Credits | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster I | thruster, shoddy | buy 20000 Credits | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster II | thruster, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Impulse Thruster I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster II | thruster, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Momentum Thruster I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster III | thruster, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Impulse Thruster II, 80 Ship Fragment, 4 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster III | thruster, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Momentum Thruster II, 80 Ship Fragment, 4 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster IV | thruster, epic | craft 4000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Impulse Thruster III, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster IV | thruster, epic | craft 4000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Momentum Thruster III, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster V | thruster, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Impulse Thruster IV, 200 Ship Fragment, 28 Reinforced Hull Plate, 16 Power Core, 15 Dark Matter, 2 Shade Mask, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster V | thruster, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Momentum Thruster IV, 200 Ship Fragment, 28 Reinforced Hull Plate, 16 Power Core, 15 Dark Matter, 2 Shade Mask, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#thrusters

Engine I => Engine II => Engine III => Engine IV
Impulse Thruster I => Impulse Thruster II => Impulse Thruster III => Impulse Thruster IV => Impulse Thruster V
Momentum Thruster I => Momentum Thruster II => Momentum Thruster III => Momentum Thruster IV => Momentum Thruster V
```
<!-- item-tree:end -->

## Motori {#engines}

I motori sono la fonte principale di spinta della tua nave. Un motore in uno **slot abilità** ti dà invece l’**Afterburner** indicato nella colonna Effetto speciale, uno scatto di velocità di quindici secondi (più lungo con più motori), e non aggiunge spinta propria (vedi [Abilità](/wiki/03-Mechanics/Abilities.md)).

| Nome | Rarità | Velocità base | Bonus velocità % | Bonus scudo % | Slot | Effetto speciale | Costo |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **Engine I** | Scadente | +3,75 | +1,6% | -2% | 1 | Afterburner I | 20.000 crediti |
| **Engine II** | Comune | +7,5 | +2,4% | -8% | 2 | Afterburner II | Solo da creare |
| **Engine III** | Raro | +11,25 | +3,2% | -15% | 3 | Afterburner III | Solo da creare |
| **Engine IV** | Eterno | +15 | +4% | -15% | 3 | Afterburner IV | Solo da creare |

L’**Engine II** si crea in [Assemblaggio](/wiki/06-Items/Overview.md#upgrading-modules) da un Engine I, con 2.000 Thulium, 60 Ship Fragment, 1 Power Core e 4 Velkonite Reinforced Plate. L’**Engine III** si crea lì da un Engine II, con 4.000 Thulium, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit e 4 Dark Matter Plate ([Dark Matter e Dark Matter Plate](/wiki/03-Mechanics/Dark-Matter.md)). Ciascuno mantiene il grado di incantamento e i bonus del motore che consuma ([Potenziamenti dei moduli](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Togli prima dalla tua nave il motore da consumare (e togli da esso i suoi propulsori): un motore montato sulla nave o che contiene propulsori non viene consumato. L’**Engine IV** è un oggetto Void-Forged: l’Assemblaggio lo crea da un Engine III, con Void Plate, un Abyssal Core, Dark Matter, 180.000 Thulium e 18.000.000 di crediti ([la ricetta](/wiki/06-Items/Overview.md#upgrading-modules)).

Il Bonus scudo dei motori è nei dati dell’oggetto, ma il gioco non lo ha mai applicato: i motori non indeboliscono i tuoi scudi, e le schede degli oggetti lo omettono.

---

## Propulsori {#thrusters}

I propulsori si inseriscono dentro i motori o i Nuclei adattivi per aumentarne la resa in velocità. Ci sono due famiglie di cinque tier ciascuna: gli **Impulse Thruster** danno più velocità fissa e moltiplicano un po’ la velocità del motore in cui sono montati, i **Momentum Thruster** meno velocità fissa, ma la moltiplicano di più. In entrambe le famiglie ogni tier è migliore di quello sotto, sia nella velocità fissa sia nel moltiplicatore. Un motore (o Nucleo adattivo) con dei propulsori produce **la propria velocità base più i bonus di velocità fissi dei propulsori, il tutto per i moltiplicatori di velocità dei propulsori moltiplicati tra loro** ([come si calcola la velocità](/wiki/03-Mechanics/Speed.md)): un Engine IV con tre Momentum Thruster V produce (15 + 3 x 11,135) x 1,0935 x 1,0935 x 1,0935 = 63,3, con tre Impulse Thruster V (15 + 3 x 14,025) x 1,02975 x 1,02975 x 1,02975 = 62,3, e un Adaptive Core II con due Impulse Thruster IV ne produce (0 + 2 x 12,856) x 1,02603 x 1,02603 = 27,1 (24,8 con due Momentum Thruster IV).

| Nome | Rarità | Bonus velocità fisso | Molt. velocità | Costo |
| :--- | :--- | :---: | :---: | :--- |
| **Impulse Thruster I** | Scadente | +3,896 | 1,01488x | 20.000 crediti |
| **Impulse Thruster II** | Comune | +7,792 | 1,01859x | Solo da creare |
| **Impulse Thruster III** | Raro | +11,688 | 1,02231x | Solo da creare |
| **Impulse Thruster IV** | Epico | +12,856 | 1,02603x | Solo da creare |
| **Impulse Thruster V** | Eterno | +14,025 | 1,02975x | Solo da creare |
| **Momentum Thruster I** | Scadente | +3,657 | 1,04315x | 20.000 crediti |
| **Momentum Thruster II** | Comune | +7,315 | 1,05035x | Solo da creare |
| **Momentum Thruster III** | Raro | +10,16 | 1,06473x | Solo da creare |
| **Momentum Thruster IV** | Epico | +10,647 | 1,07912x | Solo da creare |
| **Momentum Thruster V** | Eterno | +11,135 | 1,0935x | Solo da creare |

### Quale propulsore dove {#which-thruster-where}

L’Impulse dà più velocità fissa, il Momentum moltiplica di più, quindi quale sia più veloce dipende da ciò che il motore produce già. La velocità fissa conta di più dove c’è poca velocità da moltiplicare: in un Nucleo adattivo (non ha velocità propria) e in un motore con uno o due propulsori. Un moltiplicatore conta di più in un Engine III o IV pieno, dove c’è molta velocità da moltiplicare, e lì i Momentum Thruster vincono a ogni tier. La velocità che ciascuno produce con propulsori di tier IV in tutti gli slot:

| Dove stanno i propulsori | Con Impulse Thruster IV | Con Momentum Thruster IV | Più veloce |
| :--- | :---: | :---: | :--- |
| Engine I, 1 propulsore | 17,0 | 15,5 | Impulse |
| Engine II, 2 propulsori | 35,0 | 33,5 | Impulse |
| Engine III, 1 propulsore | 24,7 | 23,6 | Impulse |
| Engine III, 2 propulsori | 38,9 | 37,9 | Impulse |
| Engine III, 3 propulsori | 53,8 | 54,3 | Momentum |
| Adaptive Core II, 2 propulsori | 27,1 | 24,8 | Impulse |

- **Tier più bassi.** Dal tier III in poi l’Impulse è avanti ovunque tranne che in un Engine III o IV pieno, di 0,1–3,1. Ai tier I e II le due famiglie distano al massimo un punto fuori da un Engine III o IV pieno: l’Impulse è avanti o pari in un Engine I e in un Adaptive Core I o II; il Momentum è avanti o pari in un Engine III o IV con uno o due propulsori, in un Engine II con due e in un Adaptive Core III. L’eccezione è un Engine III o IV pieno: lì il Momentum è avanti a ogni tier, di 0,2–2,2.
- **Il motore più veloce.** Un Engine IV con tre Momentum Thruster V: 63,3, un po’ sopra un Impulse e due Momentum Thruster V (63,2) o tre Impulse (62,3).

Il bonus al moltiplicatore di velocità di un propulsore, della [Forgia](/wiki/06-Items/Forge.md), fa crescere la parte sopra 1 (un bonus di +15% su 1,0935x dà 1,1075x), e la Forgia non genera alcun bonus su un moltiplicatore di 1,04x o inferiore: sull’1,01488x–1,02975x di un Impulse Thruster aggiungerebbe meno di 0,005 (+15% su 1,02975x dà 1,034x). Un Impulse Thruster contiene un bonus (la sua velocità fissa), un Momentum Thruster due.

Il tier I di ogni famiglia si compra a 20.000 crediti. I tier da II a V si creano in [Assemblaggio](/wiki/06-Items/Overview.md#upgrading-modules), ciascuno dal propulsore della stessa famiglia un tier più in basso (un Impulse Thruster II da un Impulse Thruster I, un III da un II, un IV da un III), con Thulium, drop e piastre: 4 Velkonite Reinforced Plate dal tuo Skylab per il tier II o III, e 4 Dark Matter Plate e una Ancient Control Unit per il tier IV. Un propulsore non cambia mai famiglia: scegli Impulse o Momentum quando compri il tier I. Ognuno mantiene il grado di incantamento e i bonus del propulsore che consuma ([Potenziamenti dei moduli](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). I propulsori non entrano in uno [slot abilità](/wiki/03-Mechanics/Abilities.md): vanno dentro i motori e i Nuclei adattivi. Il tier V è Void-Forged: l’Assemblaggio lo crea dal propulsore di tier IV della stessa famiglia, con Void Plate, un Abyssal Core, Dark Matter, 90.000 Thulium e 9.000.000 di crediti.

### Seminare gli alieni {#outrunning-aliens}

Gli alieni volano a 120 (Seeker), 160 (Phantasm), 175 (Bulwark), 180 (Goombah) e 230 (Crystalys). Una nave Ostirion (velocità base 260) con un Engine II e due propulsori vola a 282,4 con gli Impulse Thruster I, a 290,8 con i II, a 299,3 con i III, a 302,0 con i IV e a 304,8 con i V: ogni tier supera in velocità il Crystalys, anche gli Impulse Thruster I che si possono comprare. I Momentum Thruster su questa nave volano entro tre punti da questi valori (282,7 con i Momentum Thruster I; poi 291,2, 298,5, 300,6 e 302,7 con i II, i III, i IV e i V): ogni tier di entrambe le famiglie sta sopra un Crystalys, di almeno 52,4.
