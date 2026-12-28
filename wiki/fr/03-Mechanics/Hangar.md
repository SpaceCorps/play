<!-- wiki-i18n source: b26f72571d8cb3c2 -->
<!-- wiki-i18n title: Hangar -->
# Le hangar en vol {#the-hangar-in-flight}

Vous n’avez pas besoin de retourner à la base pour changer de vaisseau. Depuis une zone sûre, vous pouvez ouvrir la fenêtre **Hangar** (le bouton en forme d’entrepôt dans la barre d’outils en haut à gauche) et modifier ce qui est installé, passer à l’autre configuration ou piloter un autre vaisseau que vous possédez, sans quitter le jeu. Cette fenêtre est la page Hangar de la station, avec les mêmes emplacements, les mêmes stats et le même inventaire, dans une fenêtre par-dessus le jeu. Voir [Inventaire et équipement](/wiki/03-Mechanics/Inventory.md) pour savoir comment les objets s’installent.

![The Hangar window in flight, opened at the station on its Drones view: the drones, the list of drone formations and the inventory](../../img/wiki-img/shots/hangar-window.jpg)

## Quand il est ouvert {#when-it-is-open}

Une modification n’est autorisée que lorsque toutes ces conditions sont réunies :

- **Une zone sûre vous protège.** La station de chaque base d’origine et chaque portail sont entourés d’un anneau protecteur (voir [Combat](/wiki/03-Mechanics/Combat.md)) ; la station Mission Control d’un secteur frontière n’en a pas. À l’intérieur, vous êtes protégé dès que 5 secondes se sont écoulées depuis votre dernier coup reçu et 15 depuis votre dernier tir.
- **Vous êtes sorti du combat** depuis quelques secondes de plus : **10** par défaut. Cela compte quand vous arrivez protégé aussitôt, par un portail, avec un combat derrière vous.
- Vous n’êtes pas occulté, pas dans la fenêtre de votre propre EMP et pas près du [trou noir](/wiki/03-Mechanics/Black-Hole.md), et aucune de vos roquettes n’est encore en vol.

Les réparations en cours ne vous bloquent pas. Partout ailleurs, la fenêtre Hangar s’ouvre quand même, mais en lecture seule. Une bannière ambre en donne la raison, et décompte les secondes quand il s’agit d’une attente (« Vous étiez en combat il y a un instant. Attendez 6 s pour modifier votre vaisseau. »). Le serveur l’impose lui aussi : rien ne peut donc modifier un vaisseau sur le terrain.

## Ce que vous pouvez modifier {#what-you-can-change}

- **Équiper et déséquiper n’importe quoi**, dans tous les types d’emplacements : lasers, générateurs (boucliers, moteurs, cœurs adaptatifs), lance-roquettes, extras, emplacements de compétence, emplacements de drone et emplacements de blindage, ainsi que les amplis, cellules et propulseurs qui y sont installés. Faites glisser les objets sur les emplacements, ou cliquez dessus, exactement comme à la station. Votre vaisseau suit aussitôt : stats, lasers, compétences et barre rapide.
- **Tout déséquiper.** Le bouton **Tout déséquiper**, tout en bas de la colonne de gauche du Hangar (à la station, il est loin de **Jouer** à dessein, pour qu’un clic visant Jouer ne vide jamais votre vaisseau), vide d’un coup la configuration affichée dans la vue **Vaisseau** : les lasers, boucliers, moteurs, cœurs adaptatifs, lance-roquettes, extras et emplacements de compétence **et les lasers et boucliers dans les emplacements de vos drones**, avec les amplis, cellules et propulseurs qui y sont installés. Tout retourne dans votre inventaire, en entier ou pas du tout. Vos **drones restent à vous** (un drone n’est jamais monté sur un vaisseau, il n’y a donc rien à lui retirer) et la **formation de drones** que vous portez reste en place. L’autre configuration n’est pas touchée. En vol, les règles de tout changement s’appliquent : depuis une zone sûre, hors combat. La vue **Drones** a un bouton à elle qui ne vide que les emplacements des drones.
- **L’une ou l’autre configuration.** Vous pouvez préparer la config 2 en pilotant avec la config 1, puis basculer avec la touche Changer config. Un bouton **Piloter avec config** du hangar fait le même changement.
- **N’importe quel vaisseau.** Activez un autre vaisseau et vous le pilotez depuis l’endroit où vous êtes. Le modèle de votre vaisseau change devant tous ceux qui sont à proximité.
- **Un nouveau bouclier, moteur ou cœur adaptatif démarre vide**, comme à la station : la charge de bouclier de sa configuration est vide jusqu’à ce qu’elle se recharge.
- **Formations de drones.** La vue Drones liste sous vos drones les formations que vous possédez. Elles ne se montent pas : en vol, vous en faites glisser une depuis la liste Formations de la barre rapide sur un emplacement, et le clic ou la touche de cet emplacement la porte, avec la même attente de 2 secondes que partout, zone sûre comprise ([Formations de drones](/wiki/03-Mechanics/Formations.md)).
- **Lance-roquettes.** La carte **Lance-roquettes** de la vue **Vaisseau** a un emplacement sur tous les vaisseaux, deux sur le Protosaur et les Ironclad. Un Lance-roquettes II à V ne fonctionne que dans un emplacement : faites-le glisser dessus, ou cliquez dessus. Un emplacement vide tire comme le RL1 intégré, et chaque configuration a ses propres emplacements ([Roquettes](/wiki/06-Items/Rockets.md#firing)).
- **Extras.** Les quatre vaisseaux ordinaires, le Protos, le Kitefin, l’Ostirion et le Nomad (ceux avec lesquels vous commencez ou que vous achetez), ont 2 emplacements extras par configuration ; les quatre vaisseaux que vous fabriquez à l’Assemblage, le Paragon, l’Ironclad, le Wraith et le Storm, en ont 3. Les Extra Slots CPU de votre Skylab en ajoutent 3, 5 ou 7 : 5, 7 ou 9 sur les ordinaires et 6, 8 ou 10 sur ceux que l’on fabrique ([Extras](/wiki/06-Items/Extras.md#extra-slots-cpus)). Avec la 0.4.10, un troisième extra sur un vaisseau ordinaire a été retiré et placé dans votre inventaire : rien n’a été supprimé, et vous avez reçu un message dans le chat.
- **Blindage de coque.** Tous les vaisseaux ont des [emplacements de blindage](/wiki/06-Items/Hull-Plating.md#hull-plate-slots) pour le blindage de coque : les quatre vaisseaux de la Boutique en ont 3, ouverts dès le départ, et les vaisseaux que vous fabriquez en ont davantage, chacun verrouillé tant que vous ne l’avez pas recherché dans le Skylab. Un blindage que vous montez ou retirez conserve votre part de coque, et il reste en place quand vous changez de configuration.
- **Look.** La section **Look** de la vue Vaisseau, après le blindage de coque, et la case **Livrée des drones** de la vue Drones ouvrent la **Garde-robe**, où vous essayez skins, auras et traînées sur votre vaisseau qui tourne avant de les porter. Là où l’équipement peut changer, le look le peut aussi ([Cosmétiques](/wiki/06-Items/Cosmetics.md)).
- **P.E.T.s.** La vue **P.E.T.** contient le Berceau, où un Cluster Chunk et une Orvium Reinforced Plate deviennent un P.E.T., la P.E.T. Station (ses places, où elle est équipée et si elle est sur ON) et le croisement. En vol, le Berceau fonctionne (assembler, récupérer, croiser et relâcher), mais arrimer et désarrimer ne se font que vaisseau posé à une station ([P.E.T.s](/wiki/03-Mechanics/Pets.md)).

Vendre ne fait pas partie de la fenêtre : le marteau qui ouvre les [Enchères](/wiki/03-Mechanics/Auction.md) appartient au Hangar de la station, et les Enchères sont elles-mêmes une page de la station.

La page **Builds** de la Bibliothèque peut importer ce qui est équipé sur l’un de vos vaisseaux, dans l’une ou l’autre des deux configurations, sous forme d’un build que vous pouvez modifier, chiffrer, enregistrer sur votre compte et partager ([Builds](/wiki/01-General/Recipe-Book.md#import)).

## Changer de vaisseau {#changing-ship}

Le vaisseau vers lequel vous passez a **la coque et les boucliers qu’il avait** la dernière fois que vous l’avez piloté, exactement comme si vous aviez commencé un vol avec lui. L’anneau ne répare pas : changer de vaisseau ne vous soigne donc jamais. Le vaisseau que vous quittez garde ses dégâts et revient avec eux. Un vaisseau détruit ne peut pas être piloté tant que vous ne l’avez pas réparé, ce qui est gratuit et le ramène avec 10 000 de coque au plus et sans bouclier, comme une réapparition.

Ce qui est à vous reste à vous : vos munitions, vos roquettes et leur minuteur, les temps de recharge de vos compétences, vos boosters, votre XP et vos Slave Drones. Ce qui appartenait au vaisseau prend fin : un Shield Surge ou un Afterburner en cours, les réparations, votre verrouillage de cible, votre attaque et la route que vous suiviez. Les équipements restent sur le vaisseau qui les porte.

## Équipements {#loadouts}

La barre **Équipements** sous le tableau des vaisseaux de la page Hangar enregistre le vaisseau que vous regardez, avec tout ce qui y est installé, et en remet un enregistré en une seule étape. Dans la fenêtre, elle suit les règles de cette page : une zone sûre et quelques secondes hors combat, et une feuille montre ce qui va changer avant que quoi que ce soit change. Les objets d’un équipement sont verrouillés ([Équipements](/wiki/03-Mechanics/Loadouts.md)). Dans un match de l’[Arène](/wiki/03-Mechanics/Arena.md), votre configuration est copiée à l’ouverture du match.

## La réinitialisation et vos vaisseaux {#the-wipe-and-your-ships}

La réinitialisation garde **tous les vaisseaux que vous possédez**, avec la coque entière et les boucliers vides. Quel vaisseau garde ce qui y est monté, c’est la [cache de transport](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-) qui le décide.

Le vaisseau que vous verrouillez dans la cache garde son équipement et, après la réinitialisation, devient votre vaisseau actif ; si aucun n’est verrouillé, votre vaisseau actif garde son équipement. Un vaisseau verrouillé est marqué d’un cadenas dans le Hangar et ne peut être ni équipé, ni déséquipé, ni converti, ni piloté tant qu’il est verrouillé ; vous pouvez le déverrouiller dans la cache de transport avant la réinitialisation. À partir du jour 26 de la saison, chaque carte de vaisseau indique s’il garde son équipement à la réinitialisation ou s’il en est dépouillé.

## Requêtes provenant d’autres outils {#requests-from-other-tools}

Côté serveur aussi, le hangar ne change que depuis une zone sûre : installer, retirer ou supprimer un objet, réparer un vaisseau ou activer un autre vaisseau en vol renvoie « Vous ne pouvez modifier votre vaisseau que dans une zone sûre. » Le changement de configuration fait exception, et fonctionne partout (une fois toutes les 5 secondes).
