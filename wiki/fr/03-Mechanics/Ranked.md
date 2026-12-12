<!-- wiki-i18n source: ed99d1dbe4a69ab2 -->
<!-- wiki-i18n title: Ranked -->
# Ranked : la file compétitive {#ranked-the-competitive-queue}

Le **Compétitif** est la file classée de l’[Arène](/wiki/03-Mechanics/Arena.md) : des matchs contre des pilotes de votre force, une cote qui bouge à chaque match, un rang nommé d’après un minerai et un prix à la fin de la saison. C’est le **seul classement PvP** : l’ancien Panthéon des points d’éliminations est désormais une archive ([Le changement de classement](#the-ranking-switch)).

**En une minute**

- Il vous faut le **niveau de pilote 8**, le jeu pour ordinateur et une place où vous tenir : pas dans un match, pas écarté de l’Arène. Depuis le vol, on vous fait d’abord quitter le vol ([Entrer depuis le vol](/wiki/03-Mechanics/Arena.md#entering-from-flight)).
- Deux files, **1v1** et **3v3**, chacune avec sa propre cote. Vos dix premiers matchs d’une file sont des **placements**.
- Un match se joue **au meilleur des trois manches**, une vie par manche. Tout ce que vous possédez peut être piloté : il n’y a pas de limites d’équipement.
- Un match fait bouger votre cote de 45 points au plus. Rien n’est payé par match : les prix viennent à la fin d’une saison.

## La recherche {#searching}

Ouvrez la carte **Compétitif** de la page de l’Arène, choisissez la file et la **région** (Europe, Amérique du Nord ou Asie, chacune avec votre latence vers elle) et appuyez sur **Trouver un match**. La recherche montre depuis combien de temps vous attendez et combien de pilotes cherchent avec vous.

- **1v1**, c’est vous seul. **3v3** vous prend seul (on vous met en équipe avec d’autres pilotes en recherche) ou un **groupe d’exactement trois** dont le chef appuie sur Trouver un match : tout le groupe entre dans la file et joue comme une équipe. Les cotes des membres peuvent différer de 600 points au plus, et le groupe est cherché avec sa cote la plus haute.
- La recherche regarde dans les **75 points de cote** autour de la vôtre et s’élargit de 25 toutes les 10 secondes. Elle préfère un adversaire autre que le dernier.
- Les matchs se font **dans votre région**. Après 60 secondes sans match, la recherche peut aussi regarder dans la région voisine, et l’**offre** nomme alors le serveur et votre latence avant que vous acceptiez.
- Votre configuration est **figée au début de la recherche** : le vaisseau tel qu’il est est celui que vous pilotez. Pour le changer, annulez et cherchez à nouveau.

Quand un match est trouvé, **acceptez** dans les **11 secondes**. Si quelqu’un refuse ou ne répond pas, les autres retournent chercher avec le temps déjà attendu, et celui qui a refusé attend **30 secondes** avant de chercher à nouveau.

## Le match {#the-match}

Les manches durent 3 minutes en 1v1 et 4 en 3v3 ; à la fin du temps, la plus grande part de coque et de bouclier restante gagne la manche. Furtivité, camouflage et EMP sont autorisés, et en 3v3 une **Miyuki** peut ranimer un équipier tombé dans les 30 secondes. La progression compte : Flux, classe, copilote, bifurcations, modules et kit de vaisseau s’appliquent tous. **Quitter compte comme une défaite** (après la fenêtre de reconnexion de 20 secondes), même avant la première manche. Un match où tout le monde se déconnecte est nul et ne change rien. Le reste est comme dans tout match : [Le match](/wiki/03-Mechanics/Arena.md#the-match).

## Votre cote {#your-rating}

La cote est un nombre **Glicko-2**. Vous commencez à **1500** avec une forte incertitude, donc les premiers matchs la font bouger le plus ; le jeu dit **« La cote se stabilise encore. »** jusqu’à ce qu’elle soit stable.

- Un match change la cote de **45 points au plus**, dans un sens ou dans l’autre. En 3v3, les cotes moyennes des équipes décident de ce qui était attendu, et chaque membre bouge selon sa propre incertitude. La cote elle-même n’a pas de plafond et **ne descend jamais sous 600**.
- **Placements :** les dix premiers matchs d’une file affichent **« Matchs de placement : n sur 10 »**. Vous n’avez pas de rang tant qu’ils ne sont pas finis, et vous n’êtes pas au classement.
- Les **adversaires répétés** dans les 24 heures comptent 100 %, 50 %, 25 % puis 0 % d’un changement normal, si bien que battre le même ami encore et encore vaut moins ; un match qui compte 0 % n’est pas un placement.
- Une longue pause élargit l’incertitude (« provisoire ») mais **n’enlève rien** à votre cote.

## Les rangs {#the-ranks}

Huit paliers nommés d’après des minerais, chacun avec trois divisions de 100 points (Leviathan n’en a pas). Les noms ne sont pas traduits.

| Palier | À partir de la cote |
| :--- | ---: |
| Velkonite | 600 |
| Daraxium | 900 |
| Nyxite | 1200 |
| Cataclysite | 1500 |
| Quorvium | 1800 |
| Orvium | 2100 |
| Dark Matter | 2400 |
| Leviathan | 2700 |

La division 1 est l’entrée d’un palier et la 3 le sommet. Une **promotion est immédiate** ; vous ne tombez à la division inférieure que lorsque votre cote est **25 points sous** le début de la vôtre. L’onglet **Classement** liste les 100 meilleurs d’une file (les pilotes qui ont fini leurs placements), et l’onglet **Historique** liste chaque match avec votre cote avant et après. Votre position figure aussi sur votre profil de pilote et dans le résultat de chaque match classé.

## Saisons et prix {#seasons-and-prizes}

Une saison classée est **la saison du jeu** et se termine avec la [réinitialisation](/wiki/03-Mechanics/Wipe-Timeline.md). Jusqu’à la première réinitialisation après l’ouverture de l’Arène, le Compétitif fonctionne en **pré-saison** : ses cotes sont archivées et remises à zéro à cette réinitialisation, si bien que la première vraie saison fait partir tout le monde à 1500 avec 10 placements, et la pré-saison ne paie rien. Environ 20 minutes avant une réinitialisation, aucun nouveau match classé ne démarre, et ceux qui sont en cours se terminent.

À la fin d’une saison, en une seule étape :

1. chaque pilote qui a joué est **archivé** avec sa cote, sa place et son rang ;
2. chaque pilote qui a fini ses placements reçoit **un prix, selon le meilleur rang qu’il détient dans l’une ou l’autre file** : des crédits qui croissent avec le palier, un conteneur de butin à partir de Cataclysite et Quorvium, et pour Leviathan un titre. Les montants sont fixés par l’équipe et chaque sorte a un plafond par saison. Un pilote banni ou écarté de l’Arène ne reçoit rien ;
3. chaque cote **revient à moitié vers 1500**, l’incertitude est relevée, et un pilote qui avait fini ses placements en joue **5** nouveaux.

Ce que la saison vous a donné figure dans votre Rapport de saison ([Saisons et récompenses](/wiki/03-Mechanics/Seasons-and-Rewards.md#arena-seasons)). Vos équipements survivent à la réinitialisation, votre cote non ([Équipements](/wiki/03-Mechanics/Loadouts.md#after-a-wipe)).

## Le changement de classement {#the-ranking-switch}

Une fois le changement activé, **la cote d’Arène est le seul classement PvP.**

- **Le Panthéon devient une archive.** Le dernier tableau de points d’éliminations est conservé tel qu’il était, avec l’étiquette **Points PvP (archive)** sur la page des Classements, votre profil et la page des Statistiques. Les points ne changent plus.
- **Les éliminations en PvP du monde ouvert ne rapportent pas de points de classement.** Une élimination compte toujours dans vos statistiques d’éliminations et vos succès, et les règles sur les éliminations répétées s’appliquent toujours, mais elle n’ajoute rien à aucun classement.
- **Le score PvP d’un clan est son score de tournois**, calculé à partir des seuls événements de clan ([Clans](/wiki/03-Mechanics/Clans.md#clan-score-from-tournaments)).
- **Vétérans.** Les pilotes du top 100 du tableau archivé d’un monde reçoivent le titre **Vétéran**, une seule fois.
- **Les cotes d’Arène ne sont pas initialisées à partir des anciens points d’éliminations** : ils mesurent le farm, pas le talent.

Trois succès appartiennent à l’Arène : **Débuts dans l’Arène** (gagner un premier match), **Grimpeur du classement** (gagner 10 matchs Compétitifs) et **Dans le dernier carré** (finir dans les quatre premières places d’un tournoi de plus de quatre inscrits) ([Succès](/wiki/03-Mechanics/Achievements.md)).
