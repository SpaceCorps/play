<!-- wiki-i18n source: 25fb5a83c21182df -->
<!-- wiki-i18n title: Arcade -->
# L’Arcade {#the-arcade}

L’**Arcade** regroupe les modes de jeu de l’[Arène](/wiki/03-Mechanics/Arena.md) : des matchs avec leurs propres règles, joués pour le plaisir. Un mode est fait de **données**, une liste de règles avec une limite pour chaque nombre, si bien que l’équipe peut ajouter des modes sans nouvelle version du jeu. L’Arcade **n’est jamais classée et ne rapporte rien**, chaque match est enregistré ([Replays](/wiki/03-Mechanics/Replays.md)) et peut être regardé, et elle se joue sur votre **serveur d’origine**.

**En une minute**

- Ouvrez la carte **Arcade** de la page de l’Arène. Les modes sont listés par **Les plus aimés**, **Les plus récents** ou **Les plus joués** ; une case ouvre un mode par son **code** (3 à 8 lettres et chiffres).
- **Jouer** ou **Rejoindre** : vous pilotez votre propre vaisseau, une copie, avec la **progression de votre pilote**, comme dans tout match d’Arène. Les autres pilotes ont **une demi-minute** pour rejoindre, et des bots prennent toutes les places restantes.
- Les modes propres au jeu sont **Match à mort par équipes**, **Chacun pour soi** et **Last Ship Flying**.
- L’équipe publie les modes en premier ; la publication par des pilotes de niveau 8 et plus est un interrupteur qui est éteint.

## Le salon {#the-lobby}

Un mode avec des pilotes en attente affiche **Rejoindre** au lieu de Jouer. La **salle d’attente** liste qui est dedans, combien de places le match a et le temps restant. Le match démarre **30 secondes** après l’ouverture de la salle, **tout de suite quand chaque place a un pilote**, ou quand le pilote qui a attendu le plus longtemps appuie sur **Lancer maintenant**. **Quitter** abandonne votre place. La difficulté des bots (Facile, Normale ou Difficile) et la carte sont celles de celui qui a ouvert la salle. Dans un mode par équipes, les pilotes prennent à tour de rôle une place de chaque équipe, si bien que deux amis jouent dans des camps **opposés** ; vous ne pouvez pas choisir de camp. Votre match s’ouvre depuis n’importe quelle page de la station, et depuis le vol aussi ([Entrer depuis le vol](/wiki/03-Mechanics/Arena.md#entering-from-flight)).

Vous pouvez **aimer** un mode (et retirer votre mention) ou le **signaler** comme **Il ne fonctionne pas**, **Nom ou texte offensant**, **Règles injustes** ou **Autre chose**. Les modes propres au jeu ne peuvent être ni aimés ni signalés.

## Les modes du jeu {#the-games-modes}

| Mode | Forme | Victoire |
| :--- | :--- | :--- |
| Match à mort par équipes | 2 équipes de 3 au plus | la première équipe à 25 éliminations, ou celle qui en a le plus à 5 minutes |
| Chacun pour soi | de 2 à 8 pilotes | le premier à 15 éliminations, ou celui qui en a le plus à 5 minutes |
| Last Ship Flying | 16 pilotes, chacun seul | le dernier pilote en vol, ou la plus grande part de coque et de bouclier à 10 minutes |

Dans les deux premiers, vous revenez après quelques secondes (3 par défaut), donc le combat porte sur les éliminations ; ils se jouent avec votre propre vaisseau sur l’une des deux petites cartes. La carte d’un mode dit tout en mots : les limites, les vies, les multiplicateurs de coque, bouclier, dégâts et vitesse, les vaisseaux autorisés, si la **Furtivité** et l’**EMP** sont désactivés, et si une Miyuki peut ranimer un équipier.

## Last Ship Flying

Seize pilotes atterrissent au bord d’une grande carte, **Grande étendue**, et se battent jusqu’à ce qu’il n’en reste qu’un. **Tout le monde pilote le même vaisseau standard**, un Protos avec un faible Quantum Laser I et sans bouclier, donc votre propre vaisseau et votre équipement restent à l’arrière (la progression de votre pilote compte quand même, sauf le kit de vaisseau). Les chiffres ci-dessous sont des valeurs de départ et peuvent changer.

- **Atterrissage.** Environ 60 secondes, avec les **armes verrouillées** jusqu’à ce que la première étape de l’anneau se soit refermée.
- **Conteneurs.** Environ 120 sont répartis sur la carte : **Communs**, **Rares** et **Épiques**, avec de meilleurs objets dans les meilleurs. Volez près de l’un d’eux et **prenez-le** (ou appuyez sur sa touche) : chaque objet qu’il contient est **monté tout de suite** dans un emplacement libre, ou à la place d’un objet plus faible du même genre, et la boîte dit ce qui a changé. Ce qui ne va nulle part reste dans la boîte.
- **Épaves et largages.** Un vaisseau détruit laisse une **épave** avec ses meilleurs objets montés (jusqu’à quatre). Un **largage de ravitaillement** avec des objets de premier choix tombe environ toutes les 75 secondes, annoncé une minute avant.
- **L’anneau.** Un cercle se referme en **cinq étapes** et brûle la coque de chaque vaisseau à l’extérieur, même camouflé, de 1 % à 12 % de la coque par seconde, en augmentant à chaque étape. Il arrête le Drone réparateur. L’écran montre l’étape, le temps avant la fermeture et un avertissement.
- **La fin.** Le dernier pilote en vol gagne. À 10 minutes, la plus grande part de coque et de bouclier gagne. Les places vont selon qui vole encore, puis les tombés, le dernier tombé en premier. La furtivité fonctionne, mais l’anneau brûle quand même.

Rien d’un match de Last Ship Flying n’atteint votre inventaire, votre soute, vos quêtes, votre paie ni vos statistiques : une boîte contient des définitions d’objets, pas vos objets.

## Coupes Last Ship Flying {#last-ship-flying-cups}

Une **coupe Last Ship Flying** est un [tournoi](/wiki/03-Mechanics/Tournaments.md) qui n’est pas un tableau mais une **table de points sur plusieurs matchs Last Ship Flying** (3 par défaut, de 1 à 5). Les pilotes s’inscrivent et font le check-in seuls, sont répartis en tables de 16 au plus (équilibrées en force) et appuient sur **Prêt** pour chaque match ; des **bots** remplissent les autres places et ne marquent jamais. Tout le monde pilote le vaisseau standard du mode.

- **Points par défaut :** 15, 12, 10, 8, 6, 4, 4, 4, 2, 2, 2 et 2 pour les places 1 à 12 et rien ensuite, plus **2 par élimination**. Une mort dans l’anneau ne crédite personne.
- La table classe les pilotes par points, puis par **meilleure place unique**, puis par **éliminations**, puis par **inscription la plus ancienne**.
- Avant chaque match suivant, les tables sont redistribuées **selon le classement**, si bien que les meneurs se rencontrent. Un pilote qui n’était pas prêt ne vole pas dans ce match et y marque 0.
- Les prix vont selon la place finale dans la table. Les mêmes règles d’Arène s’appliquent à tous, et aucune cote ne bouge.
