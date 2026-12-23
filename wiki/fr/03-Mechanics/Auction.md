<!-- wiki-i18n source: 8e8fb2568c9172f1 -->
<!-- wiki-i18n title: Enchères -->
# Enchères {#auction}

Les Enchères sont le marché des pilotes et, en même temps, les lots de chaque heure du jeu, sur une page du menu de la station. En vol, elle s’ouvre dans une fenêtre : le bouton **Enchères** (un marteau) de la barre d’outils en haut à gauche affiche la même page par-dessus le jeu, et la position et la taille de la fenêtre sont mémorisées. Elle fonctionne comme à la station, sauf que les munitions, les roquettes et les EMP Charge sont comptés en vol : vous les mettez donc en vente depuis la station (la fiche de vente les montre verrouillées, avec la raison) ; acheter et enchérir se font de n’importe où. Elle a cinq sections. **Marché** montre ce que d’autres pilotes vendent et, après toutes leurs annonces, le stock du marchand volant : chaque sorte que les Enchères listent, à un multiple du prix de la Boutique, en lignes marquées de son nom en doré, d’un badge **PNJ** et d’un signe infini ; ce que la Boutique ne vend pas coûte si cher que l’acheter chez lui est un dernier recours, et les ressources rares de fabrication mille fois plus encore ([Davidski](/wiki/03-Mechanics/Davidski.md)). **Ordres d’achat** montre ce que les pilotes ont demandé à acheter, et c’est là que vous passez les vôtres ([Ordres d’achat](#buy-orders)). **Lots** sont les offres du jeu lui-même, trois par heure. **Mes annonces** montre ce que vous avez vous-même en vente. **Historique** montre vos ventes, vos achats et les lots que vous avez gagnés, et comment se sont passés vos échanges.

![The hourly Lots: the ammo, rockets and EMP Charges the Auction puts up every hour, for Credits](../../img/wiki-img/shots/auction-lots.jpg)
![A listing picked in the Auction: the lots to buy, the price and what it leaves of your daily limit; Davidski's stock is in the list as rows marked NPC](../../img/wiki-img/shots/auction-market.jpg)
![My listings: the open ones with their time left, and what was sold or cancelled recently](../../img/wiki-img/shots/auction-mine.jpg)
![The sell sheet: the item, the lot size, the currency, the price with its Minimum, Quick and Fair chips, the time and the fees](../../img/wiki-img/shots/auction-sell.jpg)
![The Auction in flight: its page opens in a window over the game, from the gavel button of the toolbar](../../img/wiki-img/shots/auction-window.jpg)

<!-- market-glance:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

- Il faut être au **niveau 5** pour utiliser les enchères : pour mettre en vente, acheter et enchérir.
- Une annonce est mise à prix par lot, en crédits entiers ou en Thulium entier (pas les deux), et jamais sous le prix minimum de l’objet. Il n’y a **pas de prix maximum**.
- Un prix en Thulium vaut au moins le prix minimum en crédits divisé par 1 000, arrondi à l’entier supérieur, et seulement pour les objets dont le prix minimum atteint 1 Thulium ou plus. C’est tout ce que fait le taux : **1 Thulium = 1 000 crédits est une règle pour le prix minimum, pas un taux de change.** Rien n’est échangé, aucune valeur n’est affichée, et les crédits et le Thulium ne sont jamais additionnés.
- 120 objets peuvent être mis en vente, et 119 d’entre eux peuvent aussi être mis à prix en Thulium.
- Une annonce dure 168 / 336 / 504 heures, au choix : les durées sont les mêmes à tous les niveaux.
- Le **dépôt** est de 0,25 % du prix pour chaque période de 24 heures de l’annonce, au minimum 50 crédits ou 1 Thulium. Vous le payez à la mise en vente ; il n’est jamais remboursé, même si vous annulez l’annonce.
- À partir du niveau 10, le dépôt est de 0,4 %.
- Vos 10 premières annonces de chaque jour UTC ne paient aucun dépôt, quelle que soit leur durée ou leur prix. Une annonce que vous annulez compte quand même comme publiée. La taxe d’une vente est la même pour toutes les annonces.
- La **taxe** est de 5 % du prix. Elle est prélevée sur ce que reçoit le vendeur quand l’annonce se vend.
- Le dépôt et la taxe sont détruits : ils ne vont à personne.
- À partir du jour 28 de la saison et jusqu’à la réinitialisation, il n’y a ni dépôt ni taxe.
- À partir du jour 30 de la saison, les enchères sont fermées jusqu’au début de la nouvelle saison : rien ne peut être mis en vente, acheté ou enchéri. Vous pouvez toujours annuler vos annonces.
- Chaque monnaie a sa propre limite de ce que vous pouvez vendre et de ce que vous pouvez acheter en 24 heures (tableau des niveaux ci-dessous). Les lots gagnés ne comptent pas.
- Entre deux pilotes, l’un achetant à l’autre, il passe au plus 32 000 000 crédits ou 160 000 Thulium en 24 heures.

<!-- market-glance:end -->

## Objets vendables {#marketable-items}

Seuls les objets que vous avez **gagnés** peuvent être vendus. Tout ce que vous gagnez porte dans le [Hangar](/wiki/03-Mechanics/Inventory.md#marketable-items) une petite étiquette, **Vendable** : ce que vous ramassez dans l’espace (butin des aliens, des essaims, des Wardens et du trou noir : [Cargaison](/wiki/03-Mechanics/Cargo.md)), ce que paie une mission ([Quêtes](/wiki/03-Mechanics/Quests.md#rewards)) et tout ce que fabriquent l’Assemblage et la Forge. Ce que vous avez **acheté** en Boutique, gagné dans un lot, acheté sur le Marché, acheté à [Davidski](/wiki/03-Mechanics/Davidski.md), reçu avec un code bonus, un pack d’invitation ou le kit de départ, ou récupéré en remboursement n’est pas vendable et ne peut jamais être revendu, pour que rien ne soit acheté juste pour être revendu. Les plaques que fabrique la Fonderie du Skylab ne sont pas vendables non plus ; les Reinforced Plates qu’une mission paie le sont. Les munitions et les roquettes que fabriquent l’Imprimante à munitions et l’Usine à roquettes du Skylab ne sont pas vendables non plus. Les objets que paie la Répétition d’une mission ne sont pas vendables non plus.

L’étiquette est un nombre d’unités, pas un interrupteur : une pile de munitions peut contenir des coups achetés et gagnés, et la fiche indique « Vendable (3 sur 5) ». Quand vous utilisez une partie d’une pile (tir, fabrication), les unités ordinaires partent d’abord, si bien que les vendables durent le plus longtemps. Fusionner deux pièces dans la [Forge](/wiki/06-Items/Forge.md#merge) ne garde l’étiquette que si les deux pièces l’avaient, et l’aperçu le dit.

La pastille **Vendable uniquement** du Hangar ne montre que ce que vous pouvez vendre, et le **marteau** à côté de la corbeille d’un objet étiqueté ouvre pour lui la fiche de vente des Enchères. Dans l’Assemblage, une recette dont le résultat est vendable le dit, et un matériau qui vous manque a un lien qui ouvre les Enchères avec son nom dans la zone de recherche.

Quand les Enchères sont arrivées (0.4.12), l’équipement que vous déteniez déjà et que la Boutique ne vend pas, ainsi que les ressources, ont été étiquetés une fois. Ceux-ci ne l’ont pas été, parce que la Boutique les a vendus un temps ou parce que ce que vous détenez mêle pièces achetées et gagnées : le Quantum Laser III, les Absorption Shield Cells II et III, l’Engine II, l’Adaptive Core II, les Impulse Thrusters II et III, les deux Reinforced Plates et la plus ancienne Base CPU I de chaque pilote (celle du kit de départ). Les nouveaux exemplaires que vous gagnez ou fabriquez sont étiquetés.

## Ce qui peut être vendu {#what-can-be-sold}

<!-- market-kinds:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Catégorie | Objets que vous pouvez vendre | Nombre |
| :--- | :--- | ---: |
| **Lasers** | Quantum Laser I, Quantum Laser II, Quantum Laser III, Starfire-III, Helios Beam, Abyssal Lance | 6 |
| **Amplis laser** | Damage Amp I, Crit Amp I, Penetration Amp I, Damage Amp II, Crit Amp II, Penetration Amp II, Damage Amp III, Crit Amp III, Penetration Amp III, Damage Amp IV, Crit Amp IV, Penetration Amp IV, Damage Amp V, Crit Amp V, Penetration Amp V | 15 |
| **Boucliers** | Light Shield Core, Basic Shield Core, Heavy Shield Core, Void Aegis Core | 4 |
| **Moteurs** | Engine I, Engine II, Engine III, Engine IV | 4 |
| **Adaptive Cores** | Adaptive Core I, Adaptive Core II, Adaptive Core III, Adaptive Core IV | 4 |
| **Cellules de bouclier** | Absorption Shield Cell I, Capacity Shield Cell I, Absorption Shield Cell II, Capacity Shield Cell II, Absorption Shield Cell III, Capacity Shield Cell III, Absorption Shield Cell IV, Capacity Shield Cell IV, Absorption Shield Cell V, Capacity Shield Cell V | 10 |
| **Propulseurs** | Impulse Thruster I, Momentum Thruster I, Impulse Thruster II, Momentum Thruster II, Impulse Thruster III, Momentum Thruster III, Impulse Thruster IV, Momentum Thruster IV, Impulse Thruster V, Momentum Thruster V | 10 |
| **Munitions laser** | Standard Battery (par lots de 100), Siphon Battery (par lots de 10), Advanced Plasma (par lots de 10), Siphon Battery II (par lots de 10), Antimatter Battery I (par lots de 10), Ultra Core (par lots de 10), Dark Matter Ammo I (par lots de 10), Antimatter Battery II, Experimental Fusion Core, Dark Matter Ammo II | 10 |
| **Roquettes** | Ember I, Lancet I, Rivet I, Scatter I, Ember II, Lancet II, Rivet II, Scatter II, Ricochet, Ember III, Lancet III, Rivet III, Scatter III, Flares, Marking Rocket, Freeze Rocket, Toxic Rocket, EMP Rocket, Shield Breaker, Support Rocket, Cooldown Rocket | 21 |
| **Consommables** | EMP Charge, Energetic Wall II | 2 |
| **Extras** | Repair Drone I, Repair Drone II, Repair Drone III, Repair Drone IV, Cloaking CPU S, Base CPU I, Laser Optics I, Cloaking CPU M, Auto-Repair CPU, Cloaking CPU L, Auto-Rocket CPU, Laser Optics II, Base CPU II, Laser Optics III, Laser Optics IV, Rocket Launcher II, Laser Optics V, Repair Drone V, Rocket Launcher III, Rocket Launcher IV | 20 |
| **Blindage de coque** | Hull Plating II, Hull Plating III, Hull Plating IV | 3 |
| **Ressources** | Cataclysite (par lots de 100), Ship Fragment (par lots de 100), Daraxium (par lots de 100), Nyxite (par lots de 100), Quorvium (par lots de 10), Reinforced Hull Plate (par lots de 10), Power Core, Velkonite Reinforced Plate, Dark Matter, Orvium Reinforced Plate, Void Alloy | 11 |

<!-- market-kinds:end -->

Les vaisseaux, les drones, les formations de drones, les boosters, les abonnements et les [P.E.T.s](/wiki/03-Mechanics/Pets.md) ne peuvent jamais être vendus, pas plus que l’Ancient Control Unit, les minerais Velkonite et Orvium, la Dark Matter Plate, la Jump CPU, les Extra Slots CPU, les P.E.T. Station I à III, les trois Cluster Chunks, l’Energetic Wall I, la N.U.K.E. et la N.I.K.E. Les Dark Matter Plates ne sont pas du tout aux Enchères, ni comme marchandise ni comme prix. Un objet équipé, enchâssé dans un autre objet, monté dans le Module Moteurs ou le Module Défense de votre Skylab, contenant des modules ou placé dans le [Cache de transport](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-) ne peut pas être mis en vente, pas plus qu’une Cloaking CPU, une EMP Charge ou une Base CPU déjà utilisée. Les munitions et les roquettes se vendent depuis la station : posez d’abord votre vaisseau.

## Vendre {#selling}

Appuyez sur **Vendre un objet** (ou sur le marteau dans le Hangar), choisissez ce que vous avez gagné (un menu de catégories réduit la liste, avec les mêmes catégories que le Marché), choisissez crédits ou Thulium, fixez le prix d’un lot et la durée de l’annonce : 7, 14 ou 21 jours (la fiche commence à 7). La fiche montre le prix minimum, trois pastilles qui remplissent un prix (**Minimum** ; **Vente rapide**, un de moins que l’annonce la moins chère du moment ; et **Équitable**, le prix de la dernière vente), puis le dépôt, la taxe et ce que vous recevez, avant de mettre en vente. Sous le prix, **Annonces similaires** montre sur un graphique ce que demandent les autres pilotes pour le même objet, avec le même enchantement, dans la monnaie que vous avez choisie : votre prix y est une ligne, le moins cher et la médiane des autres, le prix minimum, la dernière vente et le prix de la Boutique sont repérés, une ligne en mots dit où se situerait votre prix, et les trois annonces les moins chères sont affichées (avec moins de trois autres annonces, le graphique laisse la place à une simple liste). Le **bouton de graphique** d’une annonce ouverte dans Mes annonces ouvre le même graphique pour cette annonce. Une pièce est un lot de un ; les munitions et certaines ressources se vendent par lots de 10 ou 100, et vous vendez un nombre entier de lots. Ce que vous mettez en vente quitte votre inventaire et est tenu par le serveur jusqu’à ce que ce soit vendu, que vous annuliez ou que l’annonce expire ; alors cela revient, avec son étiquette. Vous pouvez annuler à tout moment, même pendant les derniers jours d’une saison. Une annonce est un instantané : pour changer un prix, annulez l’annonce et remettez-la en vente (le dépôt est payé de nouveau). Une pièce forgée apparaît sur la fiche telle que l’annonce la portera : les bonus de ses emplacements avec les fractures qui les touchent, et son intégrité.

Chaque objet a un **prix minimum** et il n’y a **pas de prix maximum** : demandez ce que vous voulez. Le tableau montre le prix minimum de quelques objets.

<!-- market-bands:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Objet | Vendu par lots de | Prix minimum, crédits | Prix minimum, Thulium |
| :--- | ---: | ---: | ---: |
| Quantum Laser II | 1 | 32 000 | 32 |
| Quantum Laser III | 1 | 220 000 | 220 |
| Helios Beam | 1 | 1 800 000 | 1 800 |
| Absorption Shield Cell IV | 1 | 1 700 000 | 1 700 |
| Heavy Shield Core | 1 | 1 300 000 | 1 300 |
| Impulse Thruster IV | 1 | 1 600 000 | 1 600 |
| EMP Charge | 1 | 40 000 | 40 |
| Cloaking CPU S | 1 | 400 000 | 400 |
| Ultra Core | 10 | 800 | 1 |
| Lancet I | 1 | 200 | 1 |
| Ship Fragment | 100 | 600 | 1 |
| Dark Matter | 1 | 33 000 | 33 |

<!-- market-bands:end -->

Un prix en Thulium suit une seule règle : le prix minimum en crédits divisé par le taux, arrondi à l’entier supérieur. Le taux n’est pas une valeur que le jeu donne au Thulium. Il sert seulement à calculer le prix minimum en Thulium, et à cause de lui une annonce en Thulium peut être bon marché pour un pilote qui a du Thulium. La plupart des vendeurs demanderont des crédits. Tous les objets sauf le **Quorvium** peuvent être mis à prix en Thulium, les bon marché aussi (munitions, roquettes, ressources communes) : leur prix minimum est alors de 1 Thulium, le plus petit pas. Seul le Quorvium reste en crédits uniquement, car 1 Thulium vaudrait plus qu’un lot de Quorvium.

Vos **annonces ouvertes** (et une annonce qu’un admin a suspendue) occupent des emplacements. En montant de niveau, vous avez plus d’emplacements, jusqu’à un maximum, et vous pouvez vendre et acheter davantage par jour. La durée que peut avoir une annonce est la même à tous les niveaux.

<!-- market-limits:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Niveau | Annonces ouvertes | Durée maximale | Par jour, crédits (vente / achat) | Par jour, Thulium (vente / achat) | Dépôt par 24 h |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 5 | 20 | 504 h | 90 000 000 / 18 000 000 | 450 000 / 90 000 | 0,25 % |
| 6 | 40 | 504 h | 120 000 000 / 24 000 000 | 600 000 / 120 000 | 0,25 % |
| 7 | 70 | 504 h | 150 000 000 / 30 000 000 | 750 000 / 150 000 | 0,25 % |
| 8 | 100 | 504 h | 170 000 000 / 34 000 000 | 850 000 / 170 000 | 0,25 % |
| 9 | 100 | 504 h | 200 000 000 / 40 000 000 | 1 000 000 / 200 000 | 0,25 % |
| 10 | 100 | 504 h | 300 000 000 / 60 000 000 | 1 500 000 / 300 000 | 0,4 % |
| 11 | 100 | 504 h | 300 000 000 / 60 000 000 | 1 500 000 / 300 000 | 0,4 % |
| 12 | 100 | 504 h | 300 000 000 / 60 000 000 | 1 500 000 / 300 000 | 0,4 % |
| 13 | 100 | 504 h | 400 000 000 / 80 000 000 | 2 000 000 / 400 000 | 0,4 % |
| 14 | 100 | 504 h | 400 000 000 / 80 000 000 | 2 000 000 / 400 000 | 0,4 % |
| 15 | 100 | 504 h | 400 000 000 / 80 000 000 | 2 000 000 / 400 000 | 0,4 % |
| 16 | 100 | 504 h | 400 000 000 / 80 000 000 | 2 000 000 / 400 000 | 0,4 % |
| 17 | 100 | 504 h | 400 000 000 / 80 000 000 | 2 000 000 / 400 000 | 0,4 % |
| 18 | 100 | 504 h | 400 000 000 / 80 000 000 | 2 000 000 / 400 000 | 0,4 % |
| 19 | 100 | 504 h | 400 000 000 / 80 000 000 | 2 000 000 / 400 000 | 0,4 % |
| 20 et plus | 100 | 504 h | 400 000 000 / 80 000 000 | 2 000 000 / 400 000 | 0,4 % |

<!-- market-limits:end -->

## Frais {#fees}

Une annonce coûte un **dépôt**, payé à la mise en vente et jamais remboursé, et une vente coûte une **taxe**, prélevée sur ce que reçoit le vendeur. Les deux sont payés dans la monnaie de l’annonce et **détruits** : ils ne vont à personne, donc personne ne gagne à commercer avec soi-même. Vos **dix premières annonces de chaque jour UTC** ne paient aucun dépôt, quelle que soit leur durée ou leur prix ; une annonce que vous annulez compte quand même comme publiée, et la taxe d’une vente est la même pour toutes les annonces. Une annonce que la fin de la saison écourte paie le dépôt des jours qu’elle dure, non de la durée que vous avez choisie. Pendant les deux derniers jours d’une saison, il n’y a ni dépôt ni taxe. Un ordre d’achat paie le même dépôt quand il est passé, et le vendeur qui l’honore paie la taxe ([Ordres d’achat](#buy-orders)).

<!-- market-fees:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Annonce | Prix | Dépôt | Taxe | Le vendeur reçoit |
| :--- | ---: | ---: | ---: | ---: |
| Quantum Laser III : niveau 6, 168 h | 220 000 crédits | 3 850 crédits | 11 000 crédits | 209 000 crédits |
| Quantum Laser III : niveau 10, 336 h | 220 Thulium | 13 Thulium | 11 Thulium | 209 Thulium |
| Helios Beam : niveau 12, 504 h | 2 500 000 crédits | 210 000 crédits | 125 000 crédits | 2 375 000 crédits |
| Helios Beam : niveau 12, 504 h, pendant les derniers jours d’une saison | 2 500 000 crédits | 0 crédits | 0 crédits | 2 500 000 crédits |

<!-- market-fees:end -->

Votre compétence **Commerce** retire jusqu’à la moitié du dépôt de vos annonces et de vos ordres d’achat (arrondi à l’unité supérieure, jamais à zéro). La taxe est la même pour tout le monde, et le tableau ci-dessus donne le chiffre d’un pilote du premier niveau. Chaque vente et chaque ordre d’achat exécuté entraîne la compétence, chez le vendeur comme chez l’acheteur.

## Acheter {#buying}

Le **Marché** montre ce que vendent les autres pilotes. Réduisez la liste avec les **pastilles de catégorie** (une par type d’objet, avec le nombre d’annonces qu’elle contient), cherchez par nom, filtrez par enchantement et monnaie, et triez par prix, par ce qui se termine le plus tôt ou par ce qui est le plus récent. Choisissez une annonce pour voir ce que c’est, qui la vend, combien de temps elle dure et comment son prix se situe par rapport à la dernière vente, au prix le plus bas du moment et au prix de la Boutique. Une pile s’achète par lots entiers. Un gros achat demande une dernière confirmation. Le vendeur est payé tout de suite, moins la taxe ; vous ne payez ni dépôt ni taxe. Ce que vous achetez **n’est pas vendable** : la page dit « Vous obtenez : non commercialisable » à côté de **Acheter pour …**, parce que seul ce que vous gagnez peut être vendu. Vous ne pouvez pas acheter votre propre annonce. Une annonce qui se vend pendant que vous la regardez dit « Cette annonce n’existe plus. »

**Les lignes de Davidski** se tiennent après les annonces des pilotes. Chaque sorte qu’il vend a une ligne en crédits et une ligne en Thulium, avec son nom en doré, un badge **PNJ** et un signe infini pour la quantité et le temps restant : son stock ne s’épuise jamais et il ne ferme jamais. La recherche, les pastilles de catégorie et les filtres d’enchantement et de monnaie réduisent ses lignes comme n’importe quelle annonce (ses objets sont Standard, aucun autre enchantement ne les montre) ; dans chaque ordre, **Prix le plus bas**, **Fin proche** ou **Plus récentes**, elles viennent après la dernière annonce d’un pilote, aussi bon marché soient-elles, et dans chacun des deux groupes votre ordre s’applique. La liste se charge page par page : elles n’apparaissent donc qu’une fois la dernière page des annonces des pilotes chargée ; appuyez sur **Afficher plus** jusqu’à ce qu’il disparaisse. Choisissez-en une, et **Acheter pour …** va chez lui, pas chez un pilote ([Davidski](/wiki/03-Mechanics/Davidski.md#buying-from-him)) : ses prix sont un multiple de ceux de la Boutique, la limite d’achat quotidienne ne le compte pas, il n’y a aucun vendeur à payer et ce que vous obtenez n’est pas vendable. Il ne figure dans aucune indication de prix, dans l’historique ni dans les statistiques, qui sont celles des pilotes.

## Ordres d’achat {#buy-orders}

Un **ordre d’achat** est le Marché à l’envers. Au lieu d’attendre qu’un pilote mette en vente ce dont vous avez besoin, vous dites ce que vous voulez, combien de lots et ce que vous paierez pour un lot, et tout pilote qui l’a peut vous le vendre. La section **Ordres d’achat** a deux vues : **Demandés**, les ordres des autres pilotes, et **Mes ordres**, les vôtres. Il faut le niveau 5, comme pour tout aux Enchères.

**Passer un ordre.** Appuyez sur **Nouvel ordre d’achat**, choisissez la sorte, le nombre de lots, les crédits ou le Thulium, le prix d’un lot et la durée de l’ordre : 7, 14 ou 21 jours. Le prix n’est jamais inférieur au prix minimal de la sorte, et il n’y a pas de prix maximal ; le Thulium est ouvert aux mêmes sortes que pour une annonce. Avant de le passer, la fiche montre ce qu’il coûte : le **prix entier est retenu**, prélevé sur votre portefeuille sur-le-champ (la page le compte sous **En ordres**), et un **dépôt** comme celui d’une annonce est payé et détruit. Vos dix premières mises en ligne de chaque jour UTC, annonces et ordres ensemble, ne paient aucun dépôt. La fiche vous prévient en toutes lettres quand des annonces sont déjà à votre prix ou en dessous (en acheter une coûte moins), quand votre prix est très au-dessus de l’annonce la plus basse, quand votre portefeuille est trop petit ou vos emplacements pleins, et un gros ordre demande une dernière confirmation. Les ordres ont des emplacements comme les annonces, avec les mêmes nombres par niveau (le tableau sous Vendre), comptés à part de vos annonces, et un ordre ne peut pas valoir plus que toute votre limite quotidienne d’achat.

**Objets Standard seulement.** Un ordre demande des objets Standard : ni forgés, donc aucune pièce Éveillé, Résonant, Radieux ou Ascendant, ni bonus tirés. Un prix doit vouloir dire une seule chose, et une pièce forgée est chaque fois autre chose. Les pièces forgées se vendent toujours en annonces, avec leur enchantement et leurs bonus bien visibles. Leur intégrité est montrée aussi, et une pièce qui a une offre ouverte de la Forge ne peut pas être mise en vente tant que vous n’avez pas choisi dedans ; une offre laissée des jours sans réponse est tranchée quand vous sélectionnez la pièce dans la Forge, et les Enchères elles-mêmes ne la tranchent jamais ([Forge](/wiki/06-Items/Forge.md#sockets)).

**Quand il est honoré.** Un pilote qui vend à votre ordre est payé sur-le-champ, et vous recevez les objets sur-le-champ, avec une notification et un son à part ; une série d’ordres honorés ne fait qu’une notification. Les objets sont **non commercialisables**, comme tout ce que vous achetez. L’ordre reste ouvert pour les lots encore demandés jusqu’à ce qu’il soit honoré, que vous l’annuliez ou qu’il expire. Vous pouvez l’annuler à tout moment, même pendant les derniers jours d’une saison : le prix des lots restants vous revient en entier. Le dépôt ne revient pas, et personne ne le reçoit : il est détruit.

**Vendre à un ordre.** Dans **Demandés**, choisissez un ordre et appuyez sur **Vendre**. La fiche liste vos objets qui conviennent et la raison pour chacun qui ne convient pas, un sélecteur règle le nombre de lots, et **Vous recevez** montre ce que vous touchez : le prix **moins la taxe de 5 %**, que l’acheteur ne paie pas. La pastille **Je peux livrer** n’affiche que les ordres que vous pourriez honorer depuis votre hangar. Ce qui honore un ordre doit être commercialisable (gagné, non acheté) et Standard, et ne doit pas être équipé, monté dans un autre objet, dans le Cache de transport ni porter de modules ; un Cloaking CPU, un EMP Charge ou un Base CPU ne doit pas avoir servi. Les munitions, les roquettes et les EMP Charge se vendent depuis la station, comme dans une annonce. Vous ne pouvez pas honorer votre propre ordre, et un ordre honoré pendant que vous le regardez dit « Cet ordre d’achat n’existe plus. » La fiche de vente d’un objet que vous allez mettre en vente montre le meilleur ordre ouvert pour lui, pour que vous puissiez lui vendre à la place.

**Les limites.** Un ordre utilise les limites d’une annonce et d’une vente : niveau 5, les emplacements, les limites quotidiennes et la limite entre deux pilotes. Un ordre honoré compte dans la limite quotidienne d’achat de l’acheteur et dans la limite quotidienne de vente du vendeur, chacune dans sa propre monnaie ; l’opération peut donc être refusée quand l’acheteur, ou vous, avez atteint l’une d’elles. La règle de charge des roquettes et des EMP Charge compte ce que vous avez commandé : vous ne pouvez pas en commander plus que vous n’en pouvez porter.

**Frais.** L’acheteur paie le dépôt quand l’ordre est passé, pour les jours que dure l’ordre, et le vendeur paie la taxe chaque fois qu’il honore l’ordre. Les deux sont payés dans la monnaie de l’ordre et **détruits**. Pendant les deux derniers jours d’une saison, il n’y a ni l’un ni l’autre. Un ordre que personne n’honore coûte son dépôt et rien d’autre.

**Remboursements.** Quand un ordre est annulé, expire, est annulé par un administrateur ou prend fin à la réinitialisation, le prix des lots encore demandés revient en entier dans votre portefeuille. Les ordres ne se croisent jamais tout seuls avec les annonces : si vous voulez un objet en vente à son prix, achetez-le.

## Limites {#limits}

Chaque monnaie a sa propre limite quotidienne de ce que vous pouvez vendre et de ce que vous pouvez acheter, comptée sur les dernières 24 heures, et une limite de ce qui passe entre deux pilotes, pour qu’un second compte ne soit pas un moyen rapide de déplacer une fortune. Les crédits et le Thulium ne sont jamais additionnés : qui vend en Thulium use sa limite de Thulium, et rien d’autre. La fiche de vente vous avertit quand une vente dépasserait votre limite quotidienne de vente, et quand un achat dépasserait votre limite quotidienne d’achat, le Marché vous le dit et laisse **Acheter pour …** inactif. Les limites grandissent avec le niveau, et Premium n’en change aucune. Les lots gagnés ne comptent pas.

La limite de vente est une **fenêtre glissante**, pas une remise à zéro à heure fixe : chaque vente compte pendant 24 heures à partir du moment où elle a lieu, puis sort du total, et seul son propre montant revient. L’Enchère te montre ce que tu en as utilisé : une pastille dans l’en-tête de la page, si la page est assez large (ce que tu as vendu et ta limite, pour la monnaie dont tu as utilisé le plus ; survole-la pour voir les deux monnaies et le moment où ta plus ancienne vente cesse de compter) et une carte en haut de la fiche de vente et de la vente à un ordre d’achat, pour la monnaie dans laquelle tu vends. Elle passe à l’orange dès 80 % de la limite et au rouge à la limite. Une annonce qui vaut plus que toute ta limite est refusée. Une annonce qui dépasserait la limite est permise, mais elle ne peut se vendre que lorsque les ventes plus anciennes cessent de compter, et le bouton **Vendre** d’une vente à un ordre d’achat attend quand la vente dépasserait la limite. Quelques sortes, la Laser Optics VI et le Rocket Launcher V, ne peuvent être vendues à aucun niveau : leur prix minimal dépasse ce que le niveau le plus haut peut vendre en un jour, ou ce qui peut passer entre deux pilotes. Elles restent dans la liste de la fiche de vente, grisées, avec la raison : « Aucun niveau ne peut le vendre ».

Les roquettes d’une annonce, d’un lot que vous menez et de votre soute comptent toutes dans le maximum d’une roquette que vous pouvez emporter : une annonce ne permet pas d’emporter plus que ce qu’autorise la pile de la Boutique.

## Mes annonces et Historique {#my-listings-and-history}

**Mes annonces** montre vos emplacements et chaque annonce avec son état (ouverte, vendue, annulée, expirée, rendue ou suspendue), un bouton **Annuler**, un **bouton de graphique** qui met votre prix en regard de ce que demandent les autres pilotes pour l’objet, **Remettre en vente** pour une annonce terminée et une pastille **Sous-cotée** quand une autre annonce du même objet demande moins. Une annonce arrivée à son terme revient d’elle-même dans votre inventaire. L’**Historique** s’ouvre sur vos échanges des 30 derniers jours : vos ventes et vos achats, ce que vous avez gagné et dépensé, les frais et taxes que vous avez payés, votre résultat net, votre meilleure vente, votre vente moyenne et l’objet que vous avez le plus échangé, avec deux courbes : vos gains par jour et votre résultat à ce jour (en crédits ou en Thulium, une monnaie à la fois). En dessous vient la liste de ce que vous avez vendu, acheté et gagné, avec la taxe. Le jeu garde le registre des Enchères 90 jours. Vos ordres d’achat ont une liste à eux, **Mes ordres**, avec la part honorée de chacun, le prix encore retenu, le temps restant et **Annuler** ; l’Historique montre un ordre honoré comme une vente ou un achat ordinaire.

Vous êtes prévenu quand quelque chose se vend ou quand votre ordre est honoré : par une notification, le son des Enchères et le nouveau solde, et par un badge sur l’entrée des Enchères tant que la page est fermée. Une série de ventes ne fait qu’une notification. Les Enchères ont leurs propres sons discrets, un pour chaque chose que vous y faites ou qui vous y arrive (mettre en vente, terminer, une vente, une enchère, être surenchéri, gagner, passer un ordre, un ordre honoré, vendre à un ordre), et ils suivent le volume de l’interface.

## Les lots de chaque heure {#the-hourly-lots}

Les Lots sont les offres du jeu lui-même : munitions, roquettes et EMP Charges, trois lots chaque heure (douze sont ouverts à la fois), à enchérir. C’est un moyen d’acheter des munitions moins cher que la Boutique, et un puits : l’enchère gagnante est détruite. Seuls s’ouvrent les lots du tableau du jour ci-dessous (jamais de munitions x1 ou x4, jamais de Siphon Batteries, jamais de roquette de gamme I, que vend la Boutique, et jamais de roquette spéciale). Les lots de roquettes sont des roquettes de gamme II et III, que la Boutique ne vend pas. **On enchérit sur tous les lots en crédits**, quoi que la Boutique demande pour leurs marchandises : un lot de marchandises que la Boutique vend contre du Thulium (par exemple les munitions x2 et x3 et l’EMP Charge) s’ouvre à la valeur de ce prix en Thulium exprimée en crédits, à 200 crédits le Thulium, si bien que vous pouvez enchérir sur n’importe quel lot sans avoir le moindre Thulium. Vous pouvez enchérir sur n’importe quel lot, quoi que vous emportiez déjà : un lot gagné est à vous en entier, même s’il vous met au-dessus de la pile que la Boutique vous laisse acheter.

<!-- market-lots:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

- Au début de chaque heure UTC, 3 nouveaux lots s’ouvrent, chacun d’un article différent, et chacun reste ouvert 4 heures, si bien que 12 sont ouverts en même temps.
- Chaque monde a ses propres lots : Alpha, Beta et Gamma reçoivent ces lots à chaque heure, avec des articles différents à la même heure, de taille fixée par les pilotes de ce monde. Vous ne voyez, ne remportez et ne misez que sur les lots du monde où vous volez. Le Marché et les ordres d’achat sont communs aux trois mondes.
- La mise de départ est de 20 % du prix en Boutique de la marchandise. Une enchère suivante doit dépasser la meilleure d’au moins 5 %, et d’au moins 100 crédits.
- Une roquette de gamme II ou III, que la Boutique ne vend pas, démarre à 20 % de sa valeur, ce que coûte sa fabrication.
- Votre enchère est payée tout de suite et retenue. Si quelqu’un surenchérit, elle vous est rendue tout de suite.
- Une enchère dans les 2 min qui précèdent la fin d’un lot repousse sa fin à 2 min après l’enchère, au plus 5 fois.
- Ce que vous gagnez sert à voler, pas à commercer : ce n’est jamais vendable. L’enchère gagnante est détruite. Un lot sur lequel personne n’enchérit n’est pas vendu et ne coûte rien à personne.
- La taille d’un lot suit les pilotes de niveau 5 ou plus qui ont consulté les enchères ces 3 derniers jours : sans aucun, elle est de 10 % de la taille du tableau, à partir de 30 la taille complète, par paliers de 500 pour les munitions, 50 pour les roquettes et 1 pour les EMP Charges.
- Aucun lot n’est créé pendant les 6 dernières heures d’une saison. La réinitialisation annule les lots encore ouverts, et chaque enchère est rendue.

<!-- market-lots:end -->

<!-- market-day:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Heure UTC | Lot | Taille complète | Mise de départ à taille complète |
| :--- | :--- | ---: | ---: |
| 00:00 | Scatter II | 450 | 126 180 crédits |
| 00:00 | Advanced Plasma | 50 000 | 1 000 000 crédits |
| 00:00 | Ultra Core | 10 000 | 400 000 crédits |
| 01:00 | Advanced Plasma | 25 000 | 500 000 crédits |
| 01:00 | Ultra Core | 50 000 | 2 000 000 crédits |
| 01:00 | Scatter II | 450 | 126 180 crédits |
| 02:00 | Lancet II | 4 450 | 1 247 780 crédits |
| 02:00 | Advanced Plasma | 10 000 | 200 000 crédits |
| 02:00 | EMP Charge | 5 | 100 000 crédits |
| 03:00 | EMP Charge | 5 | 100 000 crédits |
| 03:00 | Advanced Plasma | 50 000 | 1 000 000 crédits |
| 03:00 | Lancet II | 4 450 | 1 247 780 crédits |
| 04:00 | Ultra Core | 25 000 | 1 000 000 crédits |
| 04:00 | Advanced Plasma | 25 000 | 500 000 crédits |
| 04:00 | Rivet II | 4 450 | 1 247 780 crédits |
| 05:00 | Rivet III | 550 | 495 880 crédits |
| 05:00 | Advanced Plasma | 25 000 | 500 000 crédits |
| 05:00 | EMP Charge | 5 | 100 000 crédits |
| 06:00 | Advanced Plasma | 10 000 | 200 000 crédits |
| 06:00 | Ultra Core | 50 000 | 2 000 000 crédits |
| 06:00 | Ember III | 550 | 495 660 crédits |
| 07:00 | Advanced Plasma | 50 000 | 1 000 000 crédits |
| 07:00 | Ultra Core | 25 000 | 1 000 000 crédits |
| 07:00 | Rivet III | 550 | 495 880 crédits |
| 08:00 | Ember II | 4 450 | 1 247 780 crédits |
| 08:00 | Advanced Plasma | 10 000 | 200 000 crédits |
| 08:00 | EMP Charge | 5 | 100 000 crédits |
| 09:00 | Ultra Core | 50 000 | 2 000 000 crédits |
| 09:00 | Advanced Plasma | 25 000 | 500 000 crédits |
| 09:00 | Lancet III | 150 | 135 240 crédits |
| 10:00 | Scatter III | 550 | 495 880 crédits |
| 10:00 | Advanced Plasma | 25 000 | 500 000 crédits |
| 10:00 | EMP Charge | 5 | 100 000 crédits |
| 11:00 | EMP Charge | 5 | 100 000 crédits |
| 11:00 | Advanced Plasma | 50 000 | 1 000 000 crédits |
| 11:00 | Lancet II | 4 450 | 1 247 780 crédits |
| 12:00 | Advanced Plasma | 50 000 | 1 000 000 crédits |
| 12:00 | Ultra Core | 25 000 | 1 000 000 crédits |
| 12:00 | Scatter III | 550 | 495 880 crédits |
| 13:00 | Lancet III | 150 | 135 240 crédits |
| 13:00 | Advanced Plasma | 50 000 | 1 000 000 crédits |
| 13:00 | Ultra Core | 10 000 | 400 000 crédits |
| 14:00 | Ultra Core | 10 000 | 400 000 crédits |
| 14:00 | Advanced Plasma | 50 000 | 1 000 000 crédits |
| 14:00 | Ember II | 4 450 | 1 247 780 crédits |
| 15:00 | Advanced Plasma | 25 000 | 500 000 crédits |
| 15:00 | Ultra Core | 50 000 | 2 000 000 crédits |
| 15:00 | Lancet III | 150 | 135 240 crédits |
| 16:00 | Ultra Core | 50 000 | 2 000 000 crédits |
| 16:00 | Advanced Plasma | 10 000 | 200 000 crédits |
| 16:00 | Ember III | 550 | 495 660 crédits |
| 17:00 | Rivet II | 4 450 | 1 247 780 crédits |
| 17:00 | Advanced Plasma | 10 000 | 200 000 crédits |
| 17:00 | EMP Charge | 5 | 100 000 crédits |
| 18:00 | Advanced Plasma | 50 000 | 1 000 000 crédits |
| 18:00 | Ultra Core | 25 000 | 1 000 000 crédits |
| 18:00 | Scatter III | 550 | 495 880 crédits |
| 19:00 | Ember III | 550 | 495 660 crédits |
| 19:00 | Advanced Plasma | 25 000 | 500 000 crédits |
| 19:00 | EMP Charge | 5 | 100 000 crédits |
| 20:00 | Ultra Core | 25 000 | 1 000 000 crédits |
| 20:00 | Advanced Plasma | 25 000 | 500 000 crédits |
| 20:00 | Rivet II | 4 450 | 1 247 780 crédits |
| 21:00 | Advanced Plasma | 25 000 | 500 000 crédits |
| 21:00 | Ultra Core | 25 000 | 1 000 000 crédits |
| 21:00 | Rivet III | 550 | 495 880 crédits |
| 22:00 | Advanced Plasma | 10 000 | 200 000 crédits |
| 22:00 | Ultra Core | 50 000 | 2 000 000 crédits |
| 22:00 | Scatter II | 450 | 126 180 crédits |
| 23:00 | EMP Charge | 5 | 100 000 crédits |
| 23:00 | Advanced Plasma | 50 000 | 1 000 000 crédits |
| 23:00 | Ember II | 4 450 | 1 247 780 crédits |

<!-- market-day:end -->

Quand peu de pilotes utilisent les Enchères, les lots sont petits, pour qu’une poignée de pilotes ne se voie pas offrir des milliers de coups chaque heure ; ils grandissent à mesure que plus de pilotes regardent.

**Enchérir avec un maximum.** Dans la fenêtre d’enchère, activez *Enchérir automatiquement jusqu’à un maximum* et saisissez le plus que vous acceptez de payer. Les Enchères enchérissent alors pour vous : elles prennent l’enchère la plus basse que le lot accepte et, chaque fois que quelqu’un surenchérit, elles enchérissent de nouveau, d’une surenchère minimale au-dessus de la meilleure enchère, jusqu’à votre maximum et pas plus. L’enchère avec laquelle vous menez est la plus basse qui bat le meilleur maximum suivant, pas votre maximum : avec des maximums de 500 et 800 crédits sur un lot ouvert à 100, le plus haut mène à 600, pas à 800. Si deux maximums sont égaux, celui fixé en premier l’emporte. Tout votre maximum est bloqué dans votre portefeuille quand vous le fixez, donc aucune enchère automatique ne peut échouer faute d’argent ; à la fin du lot vous ne payez que l’enchère gagnante et le reste vous est rendu, et si quelqu’un dépasse votre maximum, tout vous est rendu aussitôt et vous en êtes averti. Sur un lot que vous menez, le bouton **Maximum** relève votre maximum à tout moment ou l’abaisse jusqu’à votre enchère actuelle. Fixer un maximum n’est pas enchérir, mais toute enchère compte pour la règle de prolongation, celle faite par les Enchères aussi. Fixer un maximum a un son discret à lui, sur le volume des effets sonores.

## La saison et la réinitialisation {#the-season-and-the-wipe}

Les Enchères suivent la saison (voir [Chronologie des réinitialisations](/wiki/03-Mechanics/Wipe-Timeline.md)). Pendant les deux derniers jours, il n’y a pas de frais. À partir du jour 30, quand le compte à rebours de cinq minutes de la réinitialisation commence, elles sont fermées : rien n’est mis en vente, acheté, commandé ou enchéri, un lot qui se termine alors est annulé et son enchère rendue, et vous pouvez toujours annuler vos propres annonces. Une annonce ne dépasse jamais la fin de la saison.

À la réinitialisation, **chaque annonce ouverte revient à son vendeur** comme objets en vrac, et la réinitialisation supprime ensuite les objets en vrac comme tous les autres (seul reste ce que vous mettez dans le [Cache de transport](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-)) : vendez donc, ou annulez et mettez au Cache ce que vous voulez garder. Les lots encore ouverts sont annulés et les enchères remboursées. Vos ordres d’achat ouverts prennent fin eux aussi : le prix qu’ils retiennent encore revient en entier dans votre portefeuille, et le dépôt est perdu. Les crédits et le Thulium ne sont pas non plus réinitialisés, jusqu’aux [plafonds](/wiki/03-Mechanics/Wipe-Timeline.md#the-caps) : l’argent qui revient dans votre portefeuille depuis les enchères sur les lots et les ordres d’achat compte avant l’application des plafonds.

## Ce que les Enchères ne vous donnent pas {#what-the-auction-does-not-give-you}

Les Enchères servent à échanger ce que vous gagnez, et elles sont honnêtes sur leurs limites.

- **Vendre du butin n’est pas un grind.** Le butin brut des aliens n’est composé que de ressources et vaut de 0,4 à 0,9 pour cent de ce que paient en kills la même heure de chasse au niveau 5. Ce que le Marché donne à un nouveau pilote, c’est l’équipement que lui paient ses missions et dont il n’a pas besoin (une fois), les ressources des missions Défi, les caisses des boss d’essaim et ce qu’il fabrique.
- **Il n’y a pas de revendeur.** Un ordre d’achat est celui d’un pilote et se couvre avec son propre argent : les Enchères ne vous achètent rien, à aucun prix. Les ordres d’achat, où un pilote dit ce qu’il veut acheter et pour combien, donnent au vendeur un acheteur toujours là, et à l’artisan, qui achète des matériaux, fabrique de l’équipement dans l’Assemblage et le vend, un moyen de les demander ; un ordre peut aussi attendre un vendeur, ou expirer et détruire son dépôt. Ils ne changent rien au premier point.
- **L’équipement de la Boutique n’est pas fait pour être revendu.** L’équipement que vous avez acheté en Boutique ne peut pas être revendu aux Enchères : cela comprend le Quantum Laser I et II, le Light et le Basic Shield Core, Engine I et II, le premier rang de cellules et de propulseurs, les amplis que vend la Boutique et les munitions achetées. Le seul Quantum Laser II vendable d’un pilote est celui qu’une mission paie une fois. La Boutique elle-même reprend les unités que vous y avez achetées et que vous détenez encore sans les avoir équipées, pour une fraction de son prix (un peu plus avec votre compétence **Commerce**), et rien d’autre : ce que vous avez gagné, fabriqué, acheté à d’autres pilotes ou reçu en cadeau n’est pas repris.
- **Les plaques viennent des missions.** Les Velkonite et Orvium Reinforced Plates du Marché sont celles que paient les missions Défi. Les plaques de la Fonderie restent dehors, sinon elles seraient la plus grosse marchandise du Marché.

Si une annonce vous semble anormale, signalez-la de la façon habituelle : les administrateurs du jeu peuvent suspendre une annonce, la rendre, mettre les Enchères en pause ou en exclure un pilote, et chacune de ces actions est enregistrée.
