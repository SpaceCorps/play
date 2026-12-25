<!-- wiki-i18n source: 1624ad51048e6759 -->
<!-- wiki-i18n title: Replays -->
# Replays

Chaque match de l’[Arène](/wiki/03-Mechanics/Arena.md) est **enregistré par le serveur** : Entraînement, Compétitif, Arcade et tournois. Vous pouvez le rejouer plus tard dans le vrai jeu, autant de fois que vous voulez, et d’autres pilotes peuvent aussi le regarder.

**En une minute**

- Vos matchs récents sont dans l’onglet **Replays** de la page Statistiques. Appuyez sur **Regarder**. La feuille de résultat d’un match a aussi **Voir le replay**.
- Un **code de replay** comme `K7M2X-9QD4T` ouvre n’importe quel replay. Appuyez sur **Copier le code du match** sur une feuille de résultat, collez-le dans le chat, et d’autres pourront regarder le match.
- Les enregistrements sont **conservés définitivement** : rien n’expire. Les seules exceptions sont un pilote qui supprime son compte et un enregistrement que l’équipe retire sur demande.
- Tout match terminé en Compétitif, en Arcade ou en tournoi est **public** : tout pilote connecté peut le trouver dans l’Arène sous **Historique**, **Matchs publics**, et le regarder, avec les noms des pilotes. Un match d’**Entraînement** n’est pas dans cette liste : les autres pilotes ont besoin de son code.

## Regarder {#watching}

Ouvrez **Statistiques** et son onglet **Replays**. Il liste vos matchs récents (le mode, la carte et si vous avez gagné, perdu ou fait match nul) et contient une case pour un code de replay. Un replay demande un vaisseau amarré : il se joue à la station. Un match tout juste terminé peut afficher **Pas encore prêt** ; réessayez dans une minute. L’onglet **Historique** de l’Arène liste aussi des matchs : **Mes matchs** contient les vôtres, **Matchs publics** ceux de tout le monde, et vous pouvez choisir un mode ou remonter aux plus anciens.

Le replay se joue dans le vrai jeu, donc les vaisseaux, tirs, murs et éliminations ont l’air de ce qu’ils étaient. La barre au-dessus de l’image comporte :

- **Lecture et pause** (Espace), et la vitesse : **0,25x, 0,5x, 1x, 2x ou 4x**.
- Une **barre de temps** pour sauter à n’importe quel moment, avec des repères pour les **éliminations**, les **boucliers à zéro** et les **capacités**, et des boutons pour sauter à l’**élimination précédente ou suivante** (les touches [ et ]) ou à la capacité suivante.
- Trois caméras : **Suivre** un pilote, **Libre** (W, A, S, D ou les flèches la déplacent, le bouton droit de la souris la fait tourner) et **Vue d’ensemble**.
- **Quitter le replay** (Échap), qui vous ramène à la station, et **Signaler**, qui marque le moment où vous êtes ([Signalements et bannissements](/wiki/03-Mechanics/Arena.md#reports-and-bans)).

Le lecteur charge l’enregistrement par morceaux, donc il démarre avant la fin du téléchargement. Chaque morceau vient directement du stockage privé du jeu par un lien de courte durée que le serveur de jeu délivre, qui nomme un seul fichier et ne contient aucun mot de passe. L’en-tête dit **« Joué sur la version ... »** : un enregistrement est ce qui s’est passé alors, pas une recette, donc un changement d’équilibrage ultérieur ne le modifie pas. Un ancien enregistrement est lu tel quel ; un enregistrement fait par un jeu plus récent vous dit de **mettre le jeu à jour**. Un enregistrement interrompu est marqué incomplet et se joue jusqu’où il va.

## Ce qui est enregistré {#what-is-recorded}

L’enregistreur voit **tout le match**, donc un replay montre des vaisseaux qui étaient cachés par la furtivité ou le camouflage. Il garde le mouvement de chaque vaisseau, les tirs, les impacts, les ruptures de bouclier, les capacités, les éliminations et le début et la fin de chaque manche. Le serveur garde aussi les ordres envoyés par chaque pilote, afin qu’un examinateur puisse vérifier un signalement ; ils ne font pas partie de ce que vous regardez.

Les **noms des pilotes sont dans l’en-tête de l’enregistrement seulement** : les images ne contiennent ni nom ni tag de clan, et le lecteur nomme les vaisseaux d’après l’en-tête. Si **Masquer mon équipement** est activé, vos objets installés sont laissés hors de la liste d’équipement de l’enregistrement (votre vaisseau reste visible).

## Ce que laisse un compte supprimé {#what-a-deleted-account-leaves}

Si un pilote supprime son compte, ses équipements enregistrés, ses verrous d’objets et sa cote d’Arène partent avec lui. Les matchs qu’il a joués **restent**, car ils sont aussi l’histoire des autres pilotes, et leurs enregistrements aussi, mais son nom est retiré de l’en-tête de l’enregistrement et le lecteur l’appelle **Pilote supprimé**. Les signalements qui le visent sont supprimés ; ceux qu’il a déposés perdent son nom.

L’équipe peut aussi **retirer un enregistrement** sur demande. Le match reste dans les listes et indique **Supprimé** là où se trouvait le replay. Ouvrir un enregistrement retiré affiche **Cet enregistrement a été supprimé.** Un nom que l’équipe a masqué dans les listes de l’Arène reste dans l’en-tête des enregistrements de ce pilote : seul le retrait d’un enregistrement l’enlève.

## Tournois {#tournaments}

Les enregistrements des parties d’un tournoi sont aussi **copiés définitivement**, à part des enregistrements ordinaires, afin qu’un événement terminé puisse toujours être revu. Ouvrez le tournoi, appuyez sur **Parties** sur un affrontement terminé puis sur **Voir le replay** ; une partie décidée sans match (une absence) n’a pas d’enregistrement, et un enregistrement encore en cours de sauvegarde dit **Pas encore prêt**. Le bouton **Replays** d’un tournoi liste toutes ses parties au même endroit.
