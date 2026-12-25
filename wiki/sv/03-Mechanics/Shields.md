<!-- wiki-i18n source: ac0b49af3a6d25a4 -->
<!-- wiki-i18n title: Sköldar -->
# Sköldmekanik {#shield-mechanics}

Sköldar tar emot merparten av den inkommande skadan och skyddar skeppets skrov från direkt skada.

## Sköldberäkningar {#shield-calculations}

Skeppets slutliga sköldvärden beräknas så här:

\[\text{Slutlig sköldkapacitet} = \text{Total grundkapacitet} \times (1,0 + \text{Total sköldbonus i procent})\]
\[\text{Slutlig sköldladdningstakt} = \text{Total grundladdning} \times (1,0 + \text{Total sköldbonus i procent})\]

### 1. Platseffektivitet och avtagande avkastning {#1-slot-efficiency-diminishing-returns}

Liksom motorer sorteras utrustade sköldar (och hybridgeneratorer) med de bästa först och påverkas av platseffektivitet (kärnplats: 100 %, stödplats: 75 %, hjälpplats: 50 %, en drönares plats: 100 %, som en kärnplats) och en kurva för avtagande avkastning utifrån deras rang. En sköld rangordnas efter vad som räknas av den: dess kapacitet gånger platsens andel. Återladdningen har en egen ordning (dess värde gånger platsens andel), och de **fyra bästa** sköldbonusarna räknas. En sköld på en av dina [drönare](/wiki/03-Mechanics/Drones.md) rangordnas med skeppets egna:

- **1:a till 4:e skölden**: **100 %** (1,0) marginaleffektivitet.
- **5:e skölden**: **85 %** (0,85) marginaleffektivitet.
- **6:e skölden**: **70 %** (0,70) marginaleffektivitet.
- **7:e skölden**: **55 %** (0,55) marginaleffektivitet.
- **8:e och därefter**: **50 %** (0,50) marginaleffektivitet. (Till och med version 0.4.7 var det 25 %, som för motorerna; motorerna har kvar 25 %, se [Hastighet](/wiki/03-Mechanics/Speed.md).)

**Mer utrustning sänker aldrig din sköld.** Att lägga till en sköld eller en sköldcell sänker aldrig din sköldkapacitet eller din återladdning: varje tal rangordnas med det bästa först efter vad som räknas, så en ny del tar den plats den förtjänar. Absorptionen är medelvärdet av dina sköldar, så den sänks av en ny sköld som är svagare än ditt medelvärde; en cell sänker den aldrig.

**Hangaren visar det.** En sköld, en motor eller en adaptiv kärna som inte räknas med hela sin styrka har en liten procentsats på sin plats (till exempel `64%`: den 5:e skölden, 85 %, på en stödplats, 75 %), och håller du pekaren över den visas uppdelningen. Håll pekaren över rutorna Sköldar och Hastighet bland stridsvärdena för att se dina föremål efter plats och vad en till skulle räknas för. Skeppsfönstret under flygning visar samma listor när du håller pekaren över sköldmätaren och hastigheten.

### 2. Sköldabsorption (skadefördelning) {#2-shield-absorbance-damage-split-}

Absorption är den andel av varje träff som dina sköldar tar; resten går direkt till träffpoängen (HP).
- **Per sköld**: en skölds absorption plus absorptionen hos de sköldceller som sitter i den. En sköld ensam har **45 till 55 %** (Light 45 %, Basic 50 %, Heavy 55 %); celler ger 3 till 12 punkter var (Capacity Shield Cell I–IV +3 %, +4 %, +5 %, +6 %; Absorption Shield Cell I–IV +6 %, +8 %, +10 %, +12 %).
- **Genomsnittlig absorption**: skeppets absorption är det enkla medelvärdet över sköldarna i kärn-, stöd- och hjälpplatser och på dina drönare. Adaptiva kärnor har ingen egen absorption och räknas inte med i medelvärdet (celler i en adaptiv kärna ger bara kapacitet och laddning). Utan någon sköld utrustad är din absorption 0 %: skrovet tar varje träff, och sköldpoäng från celler i en adaptiv kärna används inte, så sätt dit en sköld också.
- **Mest rakt ur lådan är 91 %**: den bästa skölden med de bästa cellerna, en Heavy Shield Core med tre Absorption Shield Cell IV i varje plats. Blandar du in svagare sköldar sänks medelvärdet. Ingen buff från säsongsbutiken och ingen bonus från Smedjan ingår i det talet.
- **Exempel**: en Basic Shield Core (50 %) med två Absorption Shield Cell I ger 62 %; lägg till en Light Shield Core (45 %) och medelvärdet blir 53,5 %.
- **Värdet har inget tak vid 100 %.** Det är vad sköldarna skulle ta av en träff, innan angriparens *sköldgenomträngning* dras av, så ett skepp kan ha mer än en hel träff: 112 % tar fortfarande en hel träff från en angripare med upp till 12 % genomträngning.

#### Sköldgenomträngning {#shield-penetration}

Vissa attacker har en **sköldgenomträngning**: punkter som dras av från din absorption för den träffen. Den andel dina sköldar tar är

\[\text{Sköldandel} = \text{clamp}(\text{Absorption} - \text{Genomträngning},\ 0,\ 100\%)\]

- Sköldarna tar högst `round(damage x share)` av träffen; skrovet tar resten. En sköld som är för låg för sin andel för över skillnaden till HP, och är sköldarna på 0 går all skada direkt på HP.
- **Varifrån genomträngning kommer**: en enkelmålsrakets *sköldgenomträngning* (Lancet I 10 %, Lancet II 25 %, Lancet III 35 %, Rivet I 5 %, Rivet II 25 %, Rivet III 35 %, N.I.K.E. 35 %; områdesskada har ingen, se [Raketer](/wiki/06-Items/Rockets.md)) och laserammunitionens (Ultra Core 5 %, Experimental Fusion Core 10 %; se [Lasrar och ammunition](/wiki/06-Items/Lasers.md)). Utomjordingar har ingen, och det har inte heller x1- och x2-ammunitionen. En laserträff drar också av Penetration Amps i skyttens lasrar (+5,6 % till +24 % per plats, nivå I till V, medelvärdet över dess lasrar) och en drönarformations genomträngning (Gemini +12 %; Stiletto ger +25 % bara åt en direkt raket); en direkt raket lägger formationens till sin egen. **Inget sätter tak för summan**: sköldarna tar absorptionen minus allt detta, ner till ingenting av träffen ([så läggs en laserträff ihop](/wiki/06-Items/Lasers.md#shield-penetration-of-a-laser-hit)).
- **Exempel**: 91 % absorption mot en Lancet III (35 %): sköldarna tar 56 % av träffen, skrovet 44 %. 100 % mot den: 65 % och 35 %. 112 % mot 12 % genomträngning: hela träffen. 45 % (en Light Shield Core ensam) mot 35 %: 10 % på skölden, resten på skrovet. En raket ensam tränger inte helt igenom någon kärna, men en Lancet III med en Stiletto (35 % + 25 % = 60 %) lämnar ingenting av träffen åt en Light Shield Core ensam (45 %), och det gör den bästa lasern (82 %) också: mot den lasern tar den bästa skölden (91 %) 9 % av träffen och skrovet 91 %.
- Utomjordingar har inget absorptionsvärde: de delar varje träff 85 % / 15 %, minus träffens genomträngning. Varelserna i Deep Void är undantaget: de delar varje träff 95 % / 5 %.
- Skadan från en Siphon Battery tas enbart ur målets sköld: absorption och genomträngning spelar ingen roll.

**Där sköldarna inte tar något.** En genomträngning som är lika med eller större än absorptionen lämnar sköldarna ingenting av träffen: skrovet tar allt. Tabellen visar vad sköldarna tar av en träff från den bästa lasern (82 %; en Antimatter Battery i stället för Experimental Fusion Core ger 92 % vid x3 skada) och den bästa enkelmålsraketen (en Lancet III eller en Rivet III med en Stiletto, 60 %):

| Sköld | Absorption | Sköldarna tar, bästa laser (82 %) | Sköldarna tar, bästa enkelmålsraket (60 %) |
| :--- | ---: | ---: | ---: |
| Light Shield Core | 45 % | 0 % | 0 % |
| Basic Shield Core | 50 % | 0 % | 0 % |
| Heavy Shield Core | 55 % | 0 % | 0 % |
| Den bästa skölden utan buffar | 91 % | 9 % | 31 % |
| En sköld på 100 % | 100 % | 18 % | 40 % |
| En sköld på 120 % | 120 % | 38 % | 60 % |

#### Att nå och passera 100 % {#reaching-and-passing-100-}

- **Rakt ur lådan**: högst 91 % (se ovan).
- **Shield Absorbance Boost**: en permanent buff i säsongsbutiken som köps med wipepoäng, **+0,1 punkter per nivå, högst +10 punkter** (100 nivåer, 25 WP var). Den lägger fasta punkter på ditt skepps absorption, lika på alla skepp med sköld: 91 % blir 91,4 % med 4 nivåer (100 WP), och de 45 % som en Light Shield Core har blir 46,2 % med 12 nivåer (300 WP). Ett skepp utan sköld utrustad stannar på 0 %. De 100 nivåerna kostar 2 500 WP, ett mål för flera wipes: källorna till wipepoäng (milstolparna för nedskjutningar, uppdragen och de fem Dormant Knowledge-forskningarna) betalar upp till 1 105 WP i en wipe och börjar om vid varje wipe, din grad lägger till 5 till 400 vid wipen, och 1 105 köper 44 nivåer, +4,4 punkter. Se [Säsong och wipepoäng](/wiki/03-Mechanics/Wipe-Timeline.md#cross-season-progression-permanent-buffs-).
- **Smedjan**: sköldar och sköldceller kan få en bonus på **absorption**, som multiplicerar värdet: +5 % på en sköld med 55 % är +2,75 punkter. En fullt smidd bästa uppsättning på nivån Uppstigen (kärna och tre celler, varje bonus slumpad till högsta nivå, +15 %) ger upp till 13,65 punkter, i snitt omkring 11 (se [Smedjan](/wiki/06-Items/Forge.md)).
- **Absorber T**: den här modulen i [Modulutrymmet](/wiki/03-Mechanics/Module-Bay.md) multiplicerar sköldarnas absorption innan fasta punkter läggs till: +5,6 % på en sköld med 50 % är +2,8 punkter. Flera exemplar räknas fullt upp till +20 %, och som mest till +30 %. Den ingår inte i siffrorna under **Tillsammans**.
- **Field Theory**: Pilot-forskningen Field Theory I, II och III ([Forskning](/wiki/03-Mechanics/Research.md#pilot-technologies)) lägger **+4, +7 och +10 punkter** på absorptionen hos alla dina skepp, sammanlagt och inte varje nivå ovanpå den förra, mot krediter, Thulium och Dark Matter. Liksom säsongsbutikens buff är det fasta punkter på alla skepp med sköld, och de finns kvar efter wipen.
- **Sköldteknik**: [pilotfärdigheten](/wiki/03-Mechanics/Pilot-Skills.md#the-stats) lägger på nivå 100 upp till **+5 punkter** på den absorption som ditt skepp har av allt ovan, utan tak för summan: ett skepp på 119 % hamnar på 124 %, och ett skepp utan utrustad sköld stannar på 0 %. Den ingår inte i siffrorna under **Tillsammans**.
- **Tillsammans**: 91 % rakt ur lådan, +4,4 punkters buff (en wipes 1 105 wipepoäng), upp till +13,65 punkter i bonusar från Smedjan och +10 punkter från Field Theory III blir som mest **119,05 %** efter en wipe på ett vanligt skepp, utan [design](/wiki/03-Mechanics/Ship-Designs.md) och utan [formation](/wiki/03-Mechanics/Formations.md); med alla buffens 100 nivåer (+10 punkter, 2 500 WP) skulle det bli 124,65 %. En design med +10 % sköldabsorption (Paragon BUCKY, Wraith ATARAXIS) eller +15 % (Ironclad DUMA) och formationen Rampart (+17 %) multiplicerar sköldarnas absorption innan buffens och Field Theorys fasta punkter läggs till; samma skepp med DUMA och Rampart når därför **155,21 %** efter en wipe (160,81 % med alla 100 nivåer), och 149,1 % (154,7 %) med en design på +10 %. Var och en av de tre går förbi 100 % på egen hand: buffen vid sin gräns och Field Theory III ger 101 %, en uppsättning på nivån Uppstigen med de bästa slumpvärdena 104,65 %; en uppsättning på nivån Uppstigen tillsammans med Field Theory III når 109 till 115 %, och buffens nivåer kommer ovanpå. Alla dessa siffror räknar bara källorna till wipepoäng, inte de 5 till 400 wipepoäng som din grad betalar vid wipen och som köper fler nivåer av buffen.

### Sköldförstärkningar: kapacitet, absorption, laddning {#shield-boosts-capacity-absorbance-recharge}

Varje sköldförstärkning höjer ett av de tre värdena och listas under sin egen sort i fönstret Boosters:

- **Kapacitet** (maximala sköldpoäng): Shield Wall Booster I och II och den permanenta förstärkningen Shield Capacity Boost.
- **Absorption** (den andel av en träff som dina sköldar tar): den permanenta förstärkningen Shield Absorbance Boost (+0,1 punkter per nivå, högst +10 punkter) och pilotfärdigheten Sköldteknik (upp till +5 punkter).
- **Laddning** (sköldpoäng som återställs per sekund): Shield Regen Booster och pilotfärdigheten Sköldteknik (upp till +50 % på nivå 100).

Se [Boosters](/wiki/06-Items/Boosters.md) för siffrorna.

---

## Passiv sköldregenerering {#shield-passive-regeneration}

Sköldar regenereras passivt över tid så att du är redo för strid.

- **Regenereringstick**: Om sköldarna ligger under maximal kapacitet återställer de sköldpoäng motsvarande din laddningstakt per sekund.
- **Avbrott vid strid (15 s fördröjning)**: Regenereringen upphör när du tar skada och återupptas först efter **15 sekunder** utan skada. Drönarformationerna Adamant och Redoubt ([Drönarformationer](/wiki/03-Mechanics/Formations.md)) är undantaget: de ger tillbaka sköld varje sekund, även i strid.
