<!-- wiki-i18n source: 845b8be3ae0b697e -->
<!-- wiki-i18n title: Équipements -->
# Équipements {#loadouts}

Un **équipement** est un vaisseau et **tout ce qui y est installé**, enregistré par objet : lasers, boucliers, moteurs et Noyaux adaptatifs avec leurs amplificateurs, cellules et propulseurs, extras, emplacements de capacité, plaques de coque, drones avec leur formation, la barre rapide et le palier de forge et les enchantements de chaque pièce. Les munitions et roquettes que vous transportez sont conservées par nom et quantité. Appliquez-le et le vaisseau a le même matériel et les mêmes statistiques. Vous pouvez garder **30 équipements**, chacun avec un nom de 40 caractères au plus.

**En une minute**

- Sur la page **Hangar**, la barre **Équipements** sous le tableau des vaisseaux enregistre le vaisseau que vous regardez et applique un équipement enregistré.
- Un objet d’un équipement est **verrouillé** : il ne peut être ni vendu, ni mis en vente aux enchères, ni donné comme donneur d’une fusion de la Forge, ni supprimé. Seule une **amélioration d’équipement à l’Assemblage** peut encore le consommer : elle demande d’abord, puis les équipements reçoivent la pièce améliorée. N’importe quel objet seul peut aussi recevoir un **cadenas**, qui refuse cela aussi.
- **Appliquer** montre d’abord ce qui changerait. Un seul équipement est sur un vaisseau à la fois.
- Dans un match de l’[Arène](/wiki/03-Mechanics/Arena.md), votre configuration est **copiée** à l’ouverture du match, si bien que rien ne peut en être perdu.

## Enregistrer et appliquer {#saving-and-applying}

- **Enregistrer** conserve le vaisseau tel qu’il est sous un nom que vous tapez. La **touche C** conserve ses deux configurations : **Les deux** sont enregistrées par défaut, ou seulement la **Config. 1** ou la **Config. 2**. Les objets restent à vous.
- **Appliquer** ouvre une feuille avec ce qui **va sur le vaisseau**, ce qui **en sort**, ce qui **reste dans l’équipement**, ce qui **vient d’un autre de vos vaisseaux** et ce qui **a disparu**, et seul son bouton **Appliquer** change le vaisseau. Sur le vaisseau propre de l’équipement, chaque objet retourne à son emplacement. Sur **une autre coque**, les objets les plus forts qui conviennent prennent les emplacements et le reste demeure dans l’équipement : cinq lasers sur un Protos à deux emplacements de laser montent les deux meilleurs, sur un plus gros vaisseau les cinq. Les statistiques diffèrent alors de celles du vaisseau d’origine.
- **Un objet n’est que sur un vaisseau à la fois.** Appliquer retire des objets du vaisseau où ils étaient, et la feuille le dit.
- Appliquer suit les règles propres du Hangar : une **zone sûre** et quelques secondes hors combat ([Le Hangar en vol](/wiki/03-Mechanics/Hangar.md#when-it-is-open)). Le basculement de la touche C entre les deux configurations n’est pas modifié par les équipements.
- L’**apparence** que vous avez enregistrée est remise là où elle est à vous et va au vaisseau.
- **Renommer**, **Remplacer** (l’équipement contient alors ce que le vaisseau a maintenant) et **Supprimer** demandent confirmation. Supprimer un équipement ne vend et ne perd rien : ses objets sont déverrouillés, sauf si un autre équipement ou un cadenas les retient.

## Objets verrouillés {#locked-items}

Un objet est **verrouillé** tant qu’il est dans **un** équipement quelconque ou sous un **cadenas**. Le même objet peut être dans plusieurs équipements, et il reste verrouillé jusqu’à ce qu’il les quitte tous. Une petite marque sur sa tuile dit pourquoi : **Protégé par un cadenas**, **Dans un équipement** ou les deux. Le bouton du cadenas apparaît au survol : le poser ou le retirer. Les munitions, roquettes et ressources viennent en piles et ne peuvent pas recevoir de cadenas.

Le refus est le même partout : *Cet objet est verrouillé dans un équipement ou par un cadenas. Déverrouillez-le d’abord.* Il couvre les Enchères, le donneur d’une fusion de la Forge, la suppression du Hangar et tout usage d’une pièce sous **cadenas** (l’amélioration d’un drone comprise). Monter de rang, régler, réagencer et réparer à la Forge modifient une pièce sans la consommer : ils n’ont jamais eu besoin du verrou.

L’inventaire a des **puces** pour filtrer selon cela : **Tous**, **Verrouillés**, **Dans un équipement**, **Cadenas** et **Libres**. Il a aussi un menu de **rareté**, un menu de **palier de forge**, **Comparer** (choisissez deux objets pour les voir côte à côte) et **Filtres**, des combinaisons enregistrées de ceux-ci ([Inventaire et équipement](/wiki/03-Mechanics/Inventory.md)).

### Améliorer une pièce qui est dans un équipement {#upgrading-a-piece-in-a-loadout}

Une amélioration d’équipement à l’Assemblage ([Améliorations de modules](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly) : un Damage Amp III en Damage Amp IV, un Starfire-III en Helios Beam) consomme une pièce et en fabrique une nouvelle. Quand la pièce choisie est dans des équipements, l’Assemblage **demande d’abord** et les nomme (les cinq premiers, puis « et N autres »). Si vous répondez oui, la tâche démarre comme d’habitude, au même prix et pour la même durée.

- **Quand vous la récupérez,** chaque équipement qui contenait l’ancienne pièce contient la nouvelle à sa place, dans le **même emplacement** de la même configuration, avec les **mêmes modules** (un laser garde les amplificateurs enregistrés avec lui). La nouvelle pièce y est verrouillée dès l’instant où elle existe.
- **Pendant que la tâche tourne,** ces équipements n’ont aucune pièce à cet emplacement : en appliquer un affiche cette pièce comme disparue. Ils gardent la place de la nouvelle pièce et rien n’est marqué comme perdu.
- **Si vous annulez la tâche,** l’ancienne pièce revient et les équipements la suivent. Une tâche encore en attente lors de la réinitialisation est annulée par celle-ci de la même façon.
- **Toujours refusé :** une pièce sous **cadenas**, une pièce **portée sur un vaisseau** (retirez-la d’abord : la pièce améliorée revient libre, et l’équipement la remet quand vous l’appliquez), et un laser, un bouclier, un moteur ou un noyau avec des modules **réellement installés**. Un laser dont les amplificateurs ne sont enregistrés que dans un équipement peut être amélioré.

## Puissance {#power}

Chaque équipement affiche sa **Puissance** : la force de la configuration dans un combat, calculée par le serveur à partir des vrais dégâts, bouclier, coque et vitesse avec les paliers de forge et les enchantements. **Votre progression compte aussi :** vos aptitudes de pilote, votre classe, votre copilote, vos bifurcations et les modules installés dans la grille du type de vaisseau modifient ces chiffres, si bien que le même équipement peut tomber dans une tranche plus haute pour un pilote qui a progressé. Le kit de vaisseau, le Flux et les capacités ne comptent pas dans la Puissance. La **tranche** (**Début**, **Milieu** ou **Fin**) est la plage où elle tombe. Les tournois peuvent limiter la tranche de Puissance ([Tournois](/wiki/03-Mechanics/Tournaments.md#gear-rules)) ; le Compétitif n’a pas de limite d’équipement.

## Après une réinitialisation {#after-a-wipe}

L’équipement, son nom, son vaisseau, la disposition des emplacements, les capacités, les drones, la formation et la barre rapide **survivent à la réinitialisation** ; ses **objets suivent les règles propres de la réinitialisation** ([La réinitialisation et vos vaisseaux](/wiki/03-Mechanics/Hangar.md#the-wipe-and-your-ships)). Ce qui a disparu s’affiche comme **« n objets disparus »**, et la carte **Pour remplacer ce qui a disparu** chiffre le remplacement en crédits, Thulium et matériaux avec votre remise de Boutique (les paliers de forge ne sont pas inclus ; si le vaisseau a disparu aussi, son prix s’ajoute).

## Builds

Un **build** est la forme partageable d’une configuration (des noms d’objets) ; un équipement est la forme que vous possédez (objet par objet). **Enregistrer comme équipement** sur la page des Builds conserve ce que vous possédez d’un build, **Équiper** le met sur votre vaisseau, et **Exporter comme build** dans la barre des équipements écrit un équipement dans **Mes builds** ([Builds](/wiki/01-General/Recipe-Book.md)).
