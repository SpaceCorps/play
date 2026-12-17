<!-- wiki-i18n source: 9ead3d31bf4cc109 -->
<!-- wiki-i18n title: Propulsion -->
# Propulsion et vitesse {#propulsion-speed}

Les systèmes de propulsion déterminent la vitesse de déplacement et la maniabilité de votre vaisseau.

## En une minute {#in-one-minute}

- **Les moteurs produisent de la vitesse, les propulseurs s’installent dedans et en ajoutent.** Un moteur accueille un à trois propulseurs (un Engine I un, un Engine II deux, un Engine III et un Engine IV trois), et un cœur adaptatif aussi (son palier dit combien).
- **Deux familles de cinq paliers.** Les Impulse Thrusters apportent le plus de vitesse fixe. Les Momentum Thrusters apportent moins de vitesse fixe et multiplient davantage la vitesse. Dans les deux familles, chaque palier est meilleur que celui d’en dessous, dans les deux valeurs.
- **Lequel où.** En règle générale, mettez des Momentum Thrusters dans un Engine III ou IV plein (trois propulseurs) et des Impulse Thrusters dans un cœur adaptatif ; dans les moteurs plus petits, les deux sont proches aux paliers I et II, et l’Impulse mène à partir du palier III. [Le tableau ci-dessous](#which-thruster-where) donne les chiffres. Le moteur le plus rapide, un Engine IV avec trois Momentum Thruster V, fait 63,3.
- **Les obtenir.** Le palier I de chaque famille coûte 20 000 crédits. Les paliers II à V se fabriquent à l’Assemblage, chacun à partir du palier d’en dessous, et un propulseur ne change jamais de famille.

<!-- item-tree:begin -->
<!-- Generated from server/Data/Seeds/{items,recipes}.json and Resources/Rockets.json by scripts/trees-wiki.sh: don't edit by hand. -->

## Arbre d’objets {#item-tree}

Ce que fabrique l’Assemblage exige d’abord sa technologie ; pointez un objet pour voir combien de temps sa recherche prend. L’arbre des technologies, le carburant et le boost : [Recherche](/wiki/03-Mechanics/Research.md).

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

## Moteurs {#engines}

Les moteurs sont la principale source de poussée de votre vaisseau. Un moteur placé dans un **emplacement de compétence** vous donne à la place l’**Afterburner** de la colonne Effet spécial, un regain de vitesse de quinze secondes (plus long avec davantage de moteurs), et n’ajoute aucune poussée propre (voir [Compétences](/wiki/03-Mechanics/Abilities.md)).

| Nom | Rareté | Vitesse de base | Bonus de vitesse (%) | Bonus de bouclier (%) | Emplacements | Effet spécial | Coût |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **Engine I** | Médiocre | +3,75 | +1,6 % | -2 % | 1 | Afterburner I | 20 000 crédits |
| **Engine II** | Commun | +7,5 | +2,4 % | -8 % | 2 | Afterburner II | À fabriquer |
| **Engine III** | Rare | +11,25 | +3,2 % | -15 % | 3 | Afterburner III | À fabriquer |
| **Engine IV** | Éternel | +15 | +4 % | -15 % | 3 | Afterburner IV | À fabriquer |

L’**Engine II** se fabrique à l’[Assemblage](/wiki/06-Items/Overview.md#upgrading-modules) à partir d’un Engine I, avec 2 000 Thulium, 60 Ship Fragments, 1 Power Core et 4 Velkonite Reinforced Plates. L’**Engine III** s’y fabrique à partir d’un Engine II, avec 4 000 Thulium, 110 Ship Fragments, 5 Power Cores, 1 Ancient Control Unit et 4 Dark Matter Plates ([Dark Matter et Dark Matter Plates](/wiki/03-Mechanics/Dark-Matter.md)). Chacun garde le rang d’enchantement et les bonus du moteur qu’il consomme ([Améliorations de modules](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Retirez d’abord de votre vaisseau le moteur à consommer (et sortez-en les propulseurs) : un moteur installé ou qui contient des propulseurs n’est pas consommé. Le **Engine IV** est un objet Void-Forged : l’Assemblage le fabrique à partir d’un Engine III, avec des Void Plates, un Abyssal Core, de la Dark Matter, 180 000 Thulium et 18 000 000 de crédits ([la recette](/wiki/06-Items/Overview.md#upgrading-modules)).

Le bonus de bouclier des moteurs figure dans les données de l’objet, mais le jeu ne l’a jamais appliqué : les moteurs n’affaiblissent pas vos boucliers, et les cartes d’objet l’omettent.

---

## Propulseurs {#thrusters}

Les propulseurs s’installent dans des moteurs ou des cœurs adaptatifs pour augmenter leur vitesse. Il y a deux familles de cinq paliers : les **Impulse Thrusters** apportent le plus de vitesse fixe et multiplient un peu la vitesse du moteur dans lequel ils sont installés, les **Momentum Thrusters** moins de vitesse fixe, mais ils la multiplient davantage. Dans les deux familles, chaque palier est meilleur que celui d’en dessous, en vitesse fixe comme en multiplicateur. Un moteur (ou cœur adaptatif) muni de propulseurs produit **sa propre vitesse de base plus les boosts de vitesse fixes des propulseurs, le tout multiplié par les multiplicateurs de vitesse des propulseurs, multipliés entre eux** ([comment la vitesse est calculée](/wiki/03-Mechanics/Speed.md)) : un Engine IV avec trois Momentum Thruster V produit (15 + 3 x 11,135) x 1,0935 x 1,0935 x 1,0935 = 63,3, avec trois Impulse Thruster V (15 + 3 x 14,025) x 1,02975 x 1,02975 x 1,02975 = 62,3, et un Adaptive Core II avec deux Impulse Thruster IV produit (0 + 2 x 12,856) x 1,02603 x 1,02603 = 27,1 (24,8 avec deux Momentum Thruster IV).

| Nom | Rareté | Boost de vitesse fixe | Multiplicateur de vitesse | Coût |
| :--- | :--- | :---: | :---: | :--- |
| **Impulse Thruster I** | Médiocre | +3,896 | 1,01488x | 20 000 crédits |
| **Impulse Thruster II** | Commun | +7,792 | 1,01859x | À fabriquer |
| **Impulse Thruster III** | Rare | +11,688 | 1,02231x | À fabriquer |
| **Impulse Thruster IV** | Épique | +12,856 | 1,02603x | À fabriquer |
| **Impulse Thruster V** | Éternel | +14,025 | 1,02975x | À fabriquer |
| **Momentum Thruster I** | Médiocre | +3,657 | 1,04315x | 20 000 crédits |
| **Momentum Thruster II** | Commun | +7,315 | 1,05035x | À fabriquer |
| **Momentum Thruster III** | Rare | +10,16 | 1,06473x | À fabriquer |
| **Momentum Thruster IV** | Épique | +10,647 | 1,07912x | À fabriquer |
| **Momentum Thruster V** | Éternel | +11,135 | 1,0935x | À fabriquer |

### Quel propulseur où {#which-thruster-where}

L’Impulse apporte plus de vitesse fixe, le Momentum multiplie davantage ; savoir lequel est le plus rapide dépend donc de ce que le moteur produit déjà. La vitesse fixe compte le plus là où il y a peu de vitesse à multiplier : dans un cœur adaptatif (il n’a pas de vitesse propre) et dans un moteur avec un ou deux propulseurs. Un multiplicateur compte le plus dans un Engine III ou IV plein, où il y a beaucoup de vitesse à multiplier, et les Momentum Thrusters l’emportent là à tous les paliers. La vitesse que chacun produit avec des propulseurs de palier IV dans tous les emplacements :

| Où sont les propulseurs | Avec Impulse Thruster IV | Avec Momentum Thruster IV | Plus rapide |
| :--- | :---: | :---: | :--- |
| Engine I, 1 propulseur | 17,0 | 15,5 | Impulse |
| Engine II, 2 propulseurs | 35,0 | 33,5 | Impulse |
| Engine III, 1 propulseur | 24,7 | 23,6 | Impulse |
| Engine III, 2 propulseurs | 38,9 | 37,9 | Impulse |
| Engine III, 3 propulseurs | 53,8 | 54,3 | Momentum |
| Adaptive Core II, 2 propulseurs | 27,1 | 24,8 | Impulse |

- **Paliers inférieurs.** À partir du palier III, l’Impulse mène partout sauf dans un Engine III ou IV plein, de 0,1 à 3,1. Aux paliers I et II, les deux familles sont à un point au plus l’une de l’autre en dehors d’un Engine III ou IV plein : l’Impulse devance ou égale dans un Engine I et dans un Adaptive Core I ou II ; le Momentum devance ou égale dans un Engine III ou IV avec un ou deux propulseurs, dans un Engine II avec deux et dans un Adaptive Core III. L’exception est un Engine III ou IV plein : le Momentum y mène à tous les paliers, de 0,2 à 2,2.
- **Le moteur le plus rapide.** Un Engine IV avec trois Momentum Thruster V : 63,3, un peu au-dessus d’un Impulse et deux Momentum Thruster V (63,2) ou de trois Impulse (62,3).

Le bonus de multiplicateur de vitesse d’un propulseur, issu de la [Forge](/wiki/06-Items/Forge.md), fait croître la part au-dessus de 1 (un bonus de +15 % sur 1,0935x donne 1,1075x), et la Forge ne tire aucun bonus sur un multiplicateur de 1,04x ou moins : sur le 1,01488x à 1,02975x d’un Impulse Thruster, il ajouterait moins de 0,005 (+15 % sur 1,02975x donne 1,034x). Un Impulse Thruster porte un bonus (sa vitesse fixe), un Momentum Thruster deux.

Le palier I de chaque famille se vend 20 000 crédits. Les paliers II à V se fabriquent à l’[Assemblage](/wiki/06-Items/Overview.md#upgrading-modules), chacun à partir du propulseur de la même famille un palier en dessous (un Impulse Thruster II à partir d’un Impulse Thruster I, un III à partir d’un II, un IV à partir d’un III), avec du Thulium, du butin et des plaques : 4 Velkonite Reinforced Plates de votre Skylab pour le palier II ou III, et 4 Dark Matter Plates et une Ancient Control Unit pour le palier IV. Un propulseur ne change jamais de famille : vous choisissez Impulse ou Momentum en achetant le palier I. Chacun garde le rang d’enchantement et les bonus du propulseur qu’il consomme ([Améliorations de modules](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Les propulseurs ne vont pas dans un [emplacement de compétence](/wiki/03-Mechanics/Abilities.md) ; ils se placent dans des moteurs et des cœurs adaptatifs. Le palier V est Void-Forged : l’Assemblage le fabrique à partir du propulseur de palier IV de la même famille, avec des Void Plates, un Abyssal Core, de la Dark Matter, 90 000 Thulium et 9 000 000 de crédits.

### Distancer les aliens {#outrunning-aliens}

Les aliens volent à 120 (Seeker), 160 (Phantasm), 175 (Bulwark), 180 (Goombah) et 230 (Crystalys). Un Ostirion (vitesse de base 260) avec un Engine II et deux propulseurs vole à 282,4 avec des Impulse Thruster I, 290,8 avec des II, 299,3 avec des III, 302,0 avec des IV et 304,8 avec des V : tous les paliers distancent le Crystalys, même l’Impulse Thruster I qu’on peut acheter. Les Momentum Thrusters volent à moins de trois points de là sur ce vaisseau (282,7 avec des Momentum Thruster I ; puis 291,2, 298,5, 300,6 et 302,7 avec des II à V) : tous les paliers des deux familles passent au-dessus d’un Crystalys, d’au moins 52,4.
