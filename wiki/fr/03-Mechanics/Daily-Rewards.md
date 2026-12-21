<!-- wiki-i18n source: 758c02ca7d3f150a -->
<!-- wiki-i18n title: Récompenses quotidiennes -->
# Récompenses quotidiennes {#daily-rewards}

<!-- wiki-search: daily reward; daily rewards; daily login; login bonus; login reward; calendar; advent calendar; chest; chests; season prize; souvenir; blueprint; streak; récompense quotidienne; connexion quotidienne; calendrier; coffre; récompense de saison; plan; série; level bonus; pilot level -->

Chaque saison a un **calendrier de récompenses quotidiennes** : un cadeau pour chaque jour de la saison, toujours des munitions ou des roquettes. À la station, appuyez sur **Récupérer** et le cadeau du jour est à vous. Plus vous récupérez de jours, plus vous recevez : quatre **coffres** arrivent à 7, 14, 21 et 28 jours récupérés, et pendant les trois derniers jours de la saison vous pouvez prendre la **récompense de saison**. Un jour manqué vous coûte le cadeau de ce jour et rien d’autre. Le calendrier se trouve sur l’**Accueil** (la carte **Récompenses quotidiennes**) et sous **Pilote › Saison › Calendrier**.

## En une minute {#in-one-minute}

- **29 cases.** Une pour chaque jour UTC de la saison. Une saison compte 30 jours, mais le jour 30 est le compte à rebours de 5 minutes de la [réinitialisation](/wiki/03-Mechanics/Wipe-Timeline.md#30-day-season-schedule), il n’y a donc rien à récupérer ce jour-là.
- **Vous appuyez sur Récupérer.** Un appui récupère une case, une fois par pilote. Rien n’est récupéré à votre place.
- **6 heures de délai de grâce.** Une case reste ouverte 6 heures après la fin de son jour.
- **Pas de série.** Un jour manqué fait perdre la case de ce jour et rien d’autre. Ce qui compte, c’est le nombre de jours que vous avez récupérés, pas qu’ils se suivent.
- **4 coffres**, à 7, 14, 21 et 28 jours récupérés.
- **Un bonus de niveau.** À partir du niveau 12 de pilote, les coffres à 7, 14 et 21 jours et trois des contrats du Void ajoutent des Dark Matter Plates, des Void Plates et d’autres matériaux pour l’équipement Void-Forged ([Bonus de niveau](#level-bonus)).
- **Une récompense de saison** pendant les trois derniers jours de la saison : un look souvenir à 10 jours récupérés et un plan de design de vaisseau à 20.
- **Un nouveau calendrier à chaque réinitialisation.** Vous voyez chaque cadeau de la saison dès le jour 1.
- **Munitions et roquettes.** Chaque cadeau quotidien est l’une des deux munitions laser les plus puissantes ou une roquette épique ([Les cadeaux](#the-gifts)). Les coffres et la récompense de saison sont à part.

## Le jour {#the-day}

Le jour du calendrier est un **jour UTC** : il change à **00:00 UTC**, pour tous les pilotes au même instant, et c’est le même décompte de jours que la ligne quotidienne des clans (« Jour *n* sur 29 », voir [Clans](/wiki/03-Mechanics/Clans.md#the-day)). Il ne suit pas votre fuseau horaire, et ce n’est pas le jour de saison de la page Saison, qui change à l’heure de la journée où la saison a commencé. L’horloge du serveur décide de tout : l’horloge de votre ordinateur ne change rien.

La carte et l’onglet indiquent tous deux quand s’ouvre la prochaine récompense **dans votre propre fuseau horaire** (« Les nouvelles récompenses s’ouvrent à 02:00, heure locale (00:00 UTC) »). Pour le calculer vous-même, convertissez 00:00 UTC. Quelques exemples :

| Où | Minuit UTC tombe à |
| :--- | :--- |
| Europe centrale | 01:00 (hiver) ou 02:00 (été) |
| Moscou, Istanbul | 03:00 |
| Japon, Corée | 09:00 |
| Côte est des États-Unis | 19:00 (hiver) ou 20:00 (été) |
| Côte ouest des États-Unis | 16:00 (hiver) ou 17:00 (été) |

- **Le jour 1 est court.** La saison commence à la réinitialisation, au milieu d’un jour UTC, donc la case 1 est ouverte depuis ce moment jusqu’à la fin de ce jour, plus le délai de grâce.
- **Le jour 29 est long.** La dernière case reste ouverte jusqu’au début du compte à rebours de la réinitialisation, ce qui peut faire plus de 24 heures après son ouverture. Une fois le compte à rebours lancé, plus rien ne peut être récupéré avant le début de la nouvelle saison.
- **Les administrateurs peuvent déplacer le jour de saison.** Le calendrier suit. Si le jour avance, les jours sautés comptent comme manqués pour tout le monde, et une case que vous avez déjà récupérée reste récupérée. S’il recule, les jours sont rejoués : les cases des jours à partir du nouveau jour que vous aviez récupérées peuvent l’être de nouveau, chacune quand l’horloge atteint son jour, et chacune verse de nouveau son cadeau. Ce que vous avez reçu n’est pas repris, et les cases avant le nouveau jour, vos coffres et votre récompense de saison restent tels quels (un coffre déjà reçu ne revient pas une seconde fois).

## Les cases {#the-tiles}

L’onglet Calendrier montre une grille avec une case pour chaque jour : le numéro du jour, le cadeau et un état en toutes lettres. Chaque cadeau de la saison est visible dès le premier jour, vous voyez donc ce qui vient. Il compte aussi vos jours (par exemple « 11 jours récupérés sur 29 ») et indique quand arrive le prochain coffre. La carte de l’Accueil montre le cadeau d’aujourd’hui et un seul bouton **Récupérer**.

| État | Ce que cela signifie |
| :--- | :--- |
| **Aujourd’hui** | Ouverte maintenant. Appuyez sur **Récupérer**. |
| **Récupéré** | Vous l’avez. |
| **Hier** | La case d’hier, encore ouverte pendant le délai de grâce. Elle indique le temps restant et a son propre bouton **Récupérer**. |
| **Manqué** | Le jour et son délai de grâce sont terminés. Le cadeau est perdu, et rien d’autre n’a changé. |
| **S’ouvre dans …** | Un jour à venir. Vous voyez son cadeau mais ne pouvez pas encore le récupérer. |
| **Avant votre arrivée** | Un jour antérieur à votre première connexion. Il ne peut pas être récupéré. |

Tant qu’une récompense attend, un petit **(!)** s’affiche sur **Pilote** dans la barre latérale et sur **Retour à la base** en vol, et un message à la connexion vous le dit (une fois par jour et par ordinateur).

## Délai de grâce et jours manqués {#grace-and-missed-days}

Une case ne se ferme pas à minuit : elle reste ouverte **6 heures** après la fin de son jour UTC. Pendant ces 6 heures, deux cases sont ouvertes, celle d’hier et celle d’aujourd’hui, et vous récupérez chacune d’un appui distinct. Après le délai de grâce, la case d’hier est **Manqué** pour de bon, et vous ne pouvez pas remonter plus loin.

Un jour manqué vous coûte **le cadeau de ce jour et rien d’autre**. Il n’y a pas de série à briser : votre décompte de jours récupérés, vos coffres et la récompense de saison continuent. Une case que vous récupérez pendant le délai de grâce compte exactement comme une case récupérée à temps.

## Coffres {#chests}

Un coffre arrive avec le **Récupérer** qui fait atteindre un nombre à votre décompte de jours récupérés, et pas avant : il n’y a rien à presser et aucune clé à trouver. C’est le décompte qui compte, pas la date : le coffre de 7 jours arrive avec votre 7e jour récupéré, quel que soit ce jour de la saison.

| Coffre | Arrive à |
| :---: | :--- |
| **1er** | 7 jours récupérés |
| **2e** | 14 jours récupérés |
| **3e** | 21 jours récupérés |
| **4e** | 28 jours récupérés |

Chaque coffre contient un **Specimen Vault**, le conteneur qui contient un peu de tout. Les derniers coffres peuvent y ajouter un petit supplément que la réinitialisation ne prend pas. L’onglet Calendrier montre ce que contient chaque coffre. Un conteneur est à vous seul et vous l’ouvrez sur la page Conteneurs. Un conteneur que vous n’avez pas ouvert reste sur votre compte à travers la [réinitialisation](/wiki/03-Mechanics/Wipe-Timeline.md) aussi.

Si le jeu ne peut pas donner le conteneur, par exemple parce que les conteneurs ne sont pas activés, le coffre verse à la place un **lot** de crédits, de Thulium et d’un booster de valeur à peu près égale. Un coffre n’est jamais perdu, et vous ne recevez jamais les deux.

## Bonus de niveau {#level-bonus}

À partir du **niveau 12 de pilote**, les récompenses quotidiennes ajoutent des matériaux pour l’[équipement Void-Forged](/wiki/06-Items/Resources.md#void-plate), et plus votre niveau est haut, plus il y en a. En dessous du niveau 12, rien ne change. Ce qui compte, c’est votre niveau de pilote **au moment de la récupération** : un niveau atteint plus tard paie à partir de votre récupération suivante, et un coffre que vous avez déjà n’est pas payé une seconde fois.

**Coffres.** Les coffres à 7, 14 et 21 jours contiennent ce qu’ils ont toujours contenu et, en plus, la ligne de votre niveau. Le coffre à 28 jours et les cases quotidiennes n’ont pas de bonus de niveau.

| Niveau de pilote | 7 jours | 14 jours | 21 jours |
| :--- | :--- | :--- | :--- |
| 1 à 11 | rien de plus | rien de plus | rien de plus |
| 12 à 13 | Dark Matter Plate ×2 | Dark Matter Plate ×2 | Dark Matter Plate ×2, Void Plate ×1 |
| 14 à 16 | Dark Matter Plate ×3 | Dark Matter Plate ×3 | Dark Matter Plate ×3, Void Plate ×1 |
| 17 à 21 | Dark Matter Plate ×4, Void Plate ×1 | Dark Matter Plate ×4, Void Plate ×2 | Dark Matter Plate ×4, Void Plate ×2 |

**Contrats du Void.** Trois des quatorze [contrats du Void](/wiki/03-Mechanics/Deep-Void.md#the-lost-expedition) ajoutent un bonus du même genre quand vous les réclamez : **Chasse aux Revenants** paie [Revenant Ash](/wiki/06-Items/Resources.md#revenant-ash) ×5 dès le niveau 12, ×10 dès le niveau 14 et ×15 dès le niveau 17 ; **Balayage des Mites** paie [Mite Swarm Core](/wiki/06-Items/Resources.md#mite-swarm-core) ×1 dès le niveau 12, ×2 dès le niveau 14 et ×3 dès le niveau 17 ; le contrat difficile **Chasse au Leviathan** paie [Void Plate](/wiki/06-Items/Resources.md#void-plate) ×1 dès le niveau 14. Void Control affiche trois contrats par jour : ceux que vous pouvez réclamer changent donc d’un jour à l’autre. Les quêtes d’hiver n’ont pas de bonus de niveau.

L’onglet Calendrier montre le bonus sous chaque coffre et Mission Control sur chaque contrat : en gris, avec le niveau requis, tant que vous ne l’avez pas atteint. Le survol montre tous les niveaux.

Le bonus se compose d’objets ordinaires : ils ne portent pas l’étiquette **Vendable**, donc ils ne peuvent pas être mis en vente aux enchères, et la réinitialisation les supprime s’ils ne sont pas dans votre [Cache de transport](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-).

## Récompense de saison {#season-prize}

La récompense de saison a deux paliers. Vous les récupérez pendant les **trois derniers jours** de la saison (jours 27 à 29), jusqu’au début du compte à rebours de la réinitialisation. Avant le jour 27, l’onglet indique **S’ouvre les trois derniers jours**, même si vous avez déjà les jours. Chaque palier se récupère une fois, dans l’ordre que vous voulez.

| Palier | Exige | Récompense |
| :---: | :--- | :--- |
| **1** | 10 jours récupérés | Un **souvenir de saison** : un look |
| **2** | 20 jours récupérés | Un **plan de design** : la technologie d’un design de vaisseau |

- **Le souvenir** est un skin, une couleur, une traînée ou une aura ([Cosmétiques](/wiki/06-Items/Cosmetics.md)), choisi pour la saison dans une courte liste de looks mis de côté pour cela et jamais au-dessus d’Épique. Comme tout look, il ne sert qu’à l’apparence, appartient à votre compte et reste après la réinitialisation. Si vous le possédez déjà, vous recevez le souvenir suivant qui vous manque. Si vous les possédez tous, vous recevez 250 Thulium.
- **Le plan** est la recherche d’un design de vaisseau, faite pour vous : la technologie du design et les technologies qu’elle exige. Convertir un vaisseau en ce design se fait toujours à l’Assemblage et coûte toujours ce que dit [Designs de vaisseaux](/wiki/03-Mechanics/Ship-Designs.md#getting-a-design). Le design d’une saison est l’un des 13, pris dans un ordre fixe, si bien qu’un design ne revient pas avant 13 saisons. Si vous le connaissez déjà, vous recevez le design suivant qui vous manque. Si vous connaissez les 13, vous recevez 4 Dark Matter Plates, qui sont des objets : mettez-les dans le Cache de transport avant la réinitialisation.

## Les cadeaux {#the-gifts}

Le cadeau d’un jour est fait de **munitions ou de roquettes**, et de rien d’autre. C’est l’un de ces six objets :

- **Ultra Core** (3,0x) et **Experimental Fusion Core** (4,0x), les deux types de [munitions laser](/wiki/06-Items/Lasers.md#laser-ammunition) les plus puissants.
- **Lancet III**, **Rivet III**, **Ember III** et **Scatter III**, les [roquettes](/wiki/06-Items/Rockets.md#the-twelve-rockets) épiques.

La taille de la pile change d’un jour à l’autre, et le calendrier est différent à chaque réinitialisation. L’onglet Calendrier montre les cadeaux de cette saison. Les coffres et la récompense de saison ne sont pas des cadeaux quotidiens et restent tels quels. Un cadeau est un cadeau : les objets du calendrier ne portent pas l’étiquette **Vendable** ([Objets vendables](/wiki/03-Mechanics/Inventory.md#marketable-items)) et ne peuvent pas être mis en vente aux [Enchères](/wiki/03-Mechanics/Auction.md).

## La réinitialisation {#the-wipe}

Une nouvelle saison, c’est un nouveau calendrier. À la [réinitialisation](/wiki/03-Mechanics/Wipe-Timeline.md), l’ancien se ferme et le nouveau s’ouvre avec ses propres 29 cadeaux, et votre décompte repart à 0. La réinitialisation ne prend rien de ce que vous avez récupéré, sauf ce qu’elle prend à tous les objets :

- **Conservés :** les munitions et les roquettes du calendrier sont reportées d’elles-mêmes par la réinitialisation, jusqu’à une limite pour chaque type ([Munitions et roquettes](/wiki/03-Mechanics/Wipe-Timeline.md#ammo-and-rockets)). Sont aussi conservés : boosters, crédits, Thulium, looks, technologies (un plan) et conteneurs.
- **Supprimés :** tout autre objet que vous possédez, comme les Dark Matter Plates qui remplacent un plan que vous connaissez déjà, est supprimé par la réinitialisation s’il n’est pas dans votre [Cache de transport](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-).
- **Bonus de niveau :** la réinitialisation supprime ses Dark Matter Plates, Void Plates, Revenant Ash et Mite Swarm Cores s’ils ne sont pas dans le Cache de transport ([Bonus de niveau](#level-bonus)).
- **Les quatre derniers jours (26 à 29) ne donnent que des cadeaux conservés**, si bien qu’un cadeau de la dernière semaine n’est jamais perdu à cause de la réinitialisation.

## Arrivées tardives et calendriers tardifs {#late-joiners-and-late-calendars}

**Si vous rejoignez la partie au milieu d’une saison,** les cases antérieures à votre première connexion affichent **Avant votre arrivée** et ne peuvent pas être récupérées. Les coffres et la récompense de saison demandent le même nombre de jours à tout le monde, un pilote arrivé tard peut donc en atteindre moins. Un pilote qui se connecte pour la première fois le jour 16 a encore 14 cases, donc 14 jours est le maximum qu’il peut récupérer : les deux premiers coffres et le palier 1 de la récompense de saison sont à portée, le palier 2 (20 jours) non.

**Un calendrier peut aussi démarrer tard.** D’ordinaire, il s’ouvre avec la saison. Il peut s’ouvrir plus tard, par exemple quand le jeu reçoit les Récompenses quotidiennes en pleine saison. Un tel calendrier n’a que les jours qui restent, et tout s’adapte : celui qui s’ouvre le jour 14 a 16 cases (« sur 16 »), des coffres à 4, 8, 12 et 15 jours récupérés et des paliers de la récompense de saison à 6 et 11. La carte de l’Accueil indique quel jour il s’est ouvert. S’il reste moins de 10 jours, la saison en cours n’a pas de calendrier du tout (**Pas de calendrier cette saison**) et le suivant commence avec la réinitialisation.

## Questions

- **Pourquoi ne puis-je pas récupérer le jour N ?** Il y a quatre raisons. Le jour n’est pas encore venu (**S’ouvre dans …**). Le jour et son délai de grâce sont terminés (**Manqué**). Le jour était antérieur à votre première connexion (**Avant votre arrivée**). Ou le compte à rebours de la réinitialisation a commencé. Une saison sans calendrier, ou un calendrier désactivé, n’a rien à récupérer.
- **Suit-il mon fuseau horaire ?** Non. Le jour est un jour UTC. Seules les heures affichées sont converties dans votre fuseau horaire ([Le jour](#the-day)).
- **Et si le serveur était en panne ?** Les 6 heures de délai de grâce couvrent une brève panne autour de minuit. Pour une panne plus longue, un administrateur peut garder un jour ouvert plus longtemps pour tout le monde. Sa case s’affiche alors comme **Hier** avec son propre compte à rebours.
- **Puis-je récupérer deux jours d’un coup ?** Seulement tant que deux cases sont ouvertes, dans les 6 heures qui suivent un minuit UTC : celle d’hier et celle d’aujourd’hui, un appui chacune. Une case ne peut être récupérée ni deux fois ni à l’avance.
- **Dois-je me connecter tous les jours ?** Non. Il n’y a pas de série : un jour sauté vous coûte le cadeau de ce jour, et les coffres et la récompense de saison comptent seulement combien de jours vous avez récupérés.
- **Premium change-t-il quelque chose ?** Non. Premium ne donne ni cases en plus ni meilleurs cadeaux, et le calendrier ne donne pas de jours Premium.
- **Ai-je besoin d’un clan ?** Non. Le calendrier utilise le même jour que la ligne quotidienne des clans, mais il est à vous seul.
- **Y a-t-il une limite de niveau ?** Non. Tout pilote peut récupérer, dès le niveau 1. Seul le [bonus de niveau](#level-bonus) commence au niveau 12.
- **Que se passe-t-il à la réinitialisation ?** Vous recevez un nouveau calendrier et repartez à 0 jour. Les munitions et les roquettes du calendrier sont reportées, dans leurs limites ; tout autre objet est supprimé s’il n’est pas dans le Cache de transport, et le reste est conservé ([La réinitialisation](#the-wipe)).

## Bon à savoir {#good-to-know}

- Les cadeaux, les nombres et le délai de grâce sont fixés sur le serveur de jeu et peuvent changer avec une mise à jour ; l’onglet Calendrier montre toujours ceux en vigueur.
- Un serveur de jeu antérieur aux Récompenses quotidiennes n’a pas de calendrier, et la carte et l’onglet restent masqués. Un administrateur peut aussi désactiver le calendrier ; ce que vous avez récupéré reste récupéré.
- Chaque nouveau calendrier est préparé avant la réinitialisation, pour que les administrateurs du jeu puissent le consulter avant son début et changer un cadeau qui serait erroné.
- Le [Pass de saison](/wiki/03-Mechanics/Season-Pass.md) est à part : il compte les missions que vous volez, pas les jours où vous appuyez sur Récupérer.
