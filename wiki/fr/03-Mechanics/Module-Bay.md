<!-- wiki-i18n source: c58a0d1607c9b5e7 -->
<!-- wiki-i18n title: Baie de modules -->
# Baie de modules {#module-bay}

Chaque type de vaisseau a une **grille de modules**. Le niveau de vaisseau ouvre ses cellules, et vous y installez des **modules**. Un module est un objet qui donne un bonus à votre vaisseau tant qu’il se trouve dans la grille. Ouvrez le [Hangar](/wiki/03-Mechanics/Hangar.md) à la station et choisissez la vue **Modules**. La vue apparaît quand votre serveur a la baie de modules, et la fenêtre du Hangar en vol ne l’a pas : les modules se changent à quai.

<!-- wiki-search: module; modules; baie de modules; grille; cellule; cellules; niveau de vaisseau; xp de vaisseau; sceau; sceau de groupe; sceau de clan; style de jeu; plating bar; flux cell; heartshard -->

## Une grille par type de vaisseau {#one-grid-for-each-hull}

Il y a une grille pour chacun des neuf types de vaisseau. Tous les vaisseaux d’un type la partagent, quel que soit leur modèle : un Wraith RAPTOR utilise la grille du Wraith, le Protosaur celle du Protos et chaque niveau du Miyuki celle du Miyuki. Les deux configurations d’un vaisseau utilisent la même grille.

Une grille commence avec quelques cellules ouvertes au milieu. Le reste est fermé, sauf les roches, qui ne reçoivent jamais rien. Quelques cellules portent un [sceau](#seals).

| Type de vaisseau | Cellules de départ | Niveau de vaisseau max. | Coût de toutes | Roches | Sceaux de groupe | Sceaux de clan |
| :--- | ---: | ---: | :--- | ---: | ---: | ---: |
| Protos | 4 | 11 | 81 000 Thulium | 1 | 1 | 0 |
| Kitefin | 4 | 22 | 198 000 Thulium, 6 Heartshards | 1 | 1 | 1 |
| Ostirion | 5 | 26 | 246 000 Thulium, 9 Heartshards | 2 | 1 | 1 |
| Nomad | 5 | 35 | 351 000 Thulium, 16 Heartshards | 3 | 2 | 2 |
| Paragon | 6 | 42 | 474 000 Thulium, 25 Heartshards | 4 | 2 | 2 |
| Storm | 6 | 38 | 408 000 Thulium, 18 Heartshards | 2 | 1 | 2 |
| Miyuki | 8 | 38 | 405 000 Thulium, 20 Heartshards | 4 | 2 | 2 |
| Ironclad | 8 | 50 | 579 000 Thulium, 28 Heartshards | 4 | 2 | 2 |
| Wraith | 8 | 42 | 498 000 Thulium, 28 Heartshards | 6 | 2 | 2 |

## Niveau et XP de vaisseau {#ship-level}

Chaque type de vaisseau a son propre **niveau de vaisseau**. Il monte avec l’**XP de vaisseau** : quand vous touchez de l’XP en pilotant un vaisseau d’un type, ce type reçoit la même quantité en XP de vaisseau. Les aliens abattus, les donjons terminés, les récompenses des [portes solo](/wiki/03-Mechanics/Solo-Gates.md) et la première lumière d’une Lanterne dans le [Deep Void](/wiki/03-Mechanics/Deep-Void.md) comptent tous. Les récompenses de quête, l’expédition et la cagnotte d’un groupe ne donnent pas d’XP de vaisseau.

## Ouvrir des cellules {#opening-cells}

Chaque niveau de vaisseau vous laisse ouvrir **une** cellule fermée. Vous choisissez laquelle, mais elle doit toucher par un côté une cellule ouverte. Appuyez sur **Ouvrir des cellules**, choisissez une cellule allumée et confirmez. Une cellule ouverte le reste : elle ne peut être ni refermée ni remboursée.

Une cellule coûte d’autant plus cher qu’elle est loin des cellules de départ :

| Pas depuis les cellules de départ | Prix |
| ---: | :--- |
| 1 | 6 000 Thulium |
| 2 | 9 000 Thulium |
| 3 | 12 000 Thulium et 1 Heartshard |
| 4 | 15 000 Thulium et 1 Heartshard |
| 5 | 18 000 Thulium et 1 Heartshard |
| 6 | 21 000 Thulium et 1 Heartshard |

Les Heartshards viennent entre autres des [donjons](/wiki/03-Mechanics/Dungeons.md) et des [portes solo](/wiki/03-Mechanics/Solo-Gates.md). Si vous ne pouvez pas payer, rien n’est prélevé.

## Obtenir des modules {#getting-modules}

Un module se fabrique comme le reste de l’équipement :

1. Recherchez-le au [Centre de recherche](/wiki/03-Mechanics/Research.md).
2. Fabriquez-le à l’Assemblage. Il demande des Credits, du Thulium et du temps, aucun matériau.
3. Si vous voulez, renforcez-le à la [Forge](/wiki/06-Items/Forge.md). Un module forgé vaut jusqu’à 15 % de plus.

Les boutons **Rechercher**, **Fabriquer** et **Forger** d’un module dans la baie vous y mènent. Un module ne s’use jamais. Il ne s’empile pas, ne se vend pas aux Enchères et ne tombe pas des conteneurs.

## Installer des modules {#fitting-modules}

Vos modules libres sont listés à côté de la grille.

- **À la souris :** faites glisser un module sur la grille, ou cliquez dessus puis sur une cellule. **R** (par défaut) ou un clic droit le pivote, **M** (par défaut) le retourne et **Esc** le repose. Vous pouvez changer les deux touches dans **Paramètres › Commandes**.
- **Au doigt :** touchez un module, touchez une cellule pour voir où il se placerait, puis touchez-la encore pour le poser.

Un module ne tient que sur des cellules ouvertes qu’aucun autre module ne couvre. Le jeu montre en rouge où il ne peut pas aller. Cliquez sur un module installé pour **Déplacer** ou **Retirer**.

Un module n’est que dans une grille à la fois. Pour l’utiliser sur un autre type de vaisseau, retirez-le d’abord. Vous pouvez installer autant d’exemplaires d’un module que vous en avez et que la place le permet, chacun à pleine valeur. Un module dans la cache de transport ne peut pas être installé. Dans l’inventaire du Hangar, un module placé dans une grille porte une marque de grille. Tant qu’il y reste, il ne peut être ni jeté, ni consommé par une fusion à la Forge, ni mis dans la cache de transport.

## Les quinze modules {#the-fifteen-modules}

Il y a quatre sortes de modules : **Coque**, **Arme**, **Propulseur** et **Relais**. Chaque module a une forme. Son bonus est le bonus par cellule, multiplié par son nombre de cellules, multiplié par le facteur de sa forme. Les formes malcommodes sont plus difficiles à placer et ont un facteur plus élevé.

| Module | Sorte | Forme (cellules) | Facteur de forme | Bonus par cellule |
| :--- | :--- | :--- | ---: | :--- |
| Plating Bar | Coque | I (4) | 1,25 | +2 % de coque maximale |
| Shield Block | Coque | O (4) | 1,25 | +2 % de capacité de bouclier |
| Absorber T | Coque | T (4) | 1,4 | +1 % d’absorption du bouclier |
| Shield Pip | Coque | Simple (1) | 1,0 | +2 % de capacité de bouclier |
| Focus Lens | Arme | L (4) | 1,35 | +1,5 % de dégâts laser |
| Crit Coil | Arme | S (4) | 1,5 | +1 % de chance de critique |
| Penetrator | Arme | Ligne (3) | 1,15 | +1,5 % de pénétration de bouclier |
| Ion Coupler | Arme | Domino (2) | 1,1 | 3 % des dégâts laser en dégâts ioniques |
| Drive Line | Propulseur | Ligne (3) | 1,15 | +2 % de vitesse |
| Loop Engine | Propulseur | T (4) | 1,4 | -2 % de recharge des compétences |
| Evasion Fin | Propulseur | Coin (3) | 1,2 | +0,8 % d’esquive |
| Flux Cell | Relais | O (4) | 1,25 | +8 de Flux max. |
| Mender | Relais | S (4) | 1,5 | +4 % de soins prodigués |
| Regen Coil | Relais | Domino (2) | 1,1 | +0,3 Flux par seconde |
| Aura Bar | Relais | I (4) | 1,25 | votre groupe régénère 0,25 % de bouclier par seconde |

Un Plating Bar, par exemple, donne 2 % x 4 x 1,25 = 10 % de coque maximale. La liste **Effets** à côté de la grille additionne tout ce qui est installé.

## Rangées complètes {#full-rows}

Une rangée est **complète** quand chacune de ses cellules, roches exceptées, est couverte par un module. Un sceau fermé dans la rangée l’empêche d’être complète.

- Une rangée complète donne **+10 %** à chaque module qu’elle contient.
- Si tous les modules de la rangée complète sont d’une même sorte, elle donne **+20 %** à la place.
- Un module placé dans plusieurs rangées complètes reçoit la meilleure d’entre elles, une seule fois.

Le Plating Bar ci-dessus, dans une rangée complète de modules de coque, donne 12 % de coque maximale.

## Style de jeu {#play-style}

La grille donne un nom au style de jeu de votre vaisseau d’après les sortes de modules qu’il porte. La sorte qui couvre le plus de cellules compte. Une seconde sorte compte aussi si elle en couvre au moins la moitié. Ce n’est qu’un nom, qui ne change aucun chiffre.

| Sortes | Style de jeu |
| :--- | :--- |
| Coque | Rempart |
| Arme | Attaquant |
| Propulseur | Éclaireur |
| Relais | Médecin |
| Coque et Arme | Avant-garde |
| Coque et Propulseur | Bélier |
| Coque et Relais | Gardien |
| Arme et Propulseur | Pillard |
| Arme et Relais | Batterie |
| Propulseur et Relais | Bouée de secours |

## Sceaux {#seals}

Une cellule scellée ne s’ouvre pas avec un niveau de vaisseau. Un sceau ne s’ouvre que pour le type de vaisseau que vous pilotiez en le gagnant : chaque type demande donc sa propre partie.

- Les **sceaux de groupe** s’ouvrent quand vous terminez le stade 3 d’un [donjon](/03-Mechanics/Dungeons.md) dans le temps imparti (165 minutes) et que vous êtes [payé pour cette réussite](/03-Mechanics/Dungeons.md#who-is-paid). Une réussite qui ne vous paie rien, comme un second stade 3 le même jour UTC, n’ouvre rien. Les sceaux s’ouvrent pour le type de vaisseau que vous avez piloté le plus longtemps pendant la partie du donjon, et tous les sceaux de groupe de ce type de vaisseau s’ouvrent ensemble.
- Les **sceaux de clan** s’ouvrent quand un [gardien de clan](/wiki/03-Mechanics/Clans.md#clan-wardens) est détruit et que vous avez infligé au moins 0,1 % des dégâts. Tous les sceaux de clan du type de vaisseau s’ouvrent ensemble.

Une cellule de sceau ouverte s’utilise comme toute autre cellule ouverte. Elle reste ouverte si vous quittez votre clan.

## La réinitialisation {#the-wipe}

La [réinitialisation](/wiki/03-Mechanics/Wipe-Timeline.md) conserve votre XP de vaisseau, les cellules ouvertes, vos sceaux et tous les modules, dans la grille ou dans l’inventaire.
