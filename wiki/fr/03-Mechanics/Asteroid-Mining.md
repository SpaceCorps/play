<!-- wiki-i18n source: a038c547db7f7f49 -->
<!-- wiki-i18n title: Extraction d’astéroïdes -->
# Extraction d’astéroïdes {#asteroid-mining}

Les **astéroïdes** sont de gros rochers qui flottent dans le plan de vol des secteurs des corporations et des secteurs dangereux. Ils restent où ils sont et ne tirent jamais. Des astéroïdes ne tombent que sur [`DV-2`](/wiki/03-Mechanics/Deep-Void.md#the-falling-asteroids), dans le Deep Void. Brisez-en un avec des **roquettes** ou des **lasers** et il éclate en petits **fragments** de crédits, de Thulium et de minerai, que vous ramassez comme une [cargaison](/wiki/03-Mechanics/Cargo.md). Les roquettes sont l’outil qu’il faut : vos lasers endommagent aussi un astéroïde, mais à 5 % seulement de ce qu’ils infligent à un vaisseau, et les drones ne lui font rien. Une chose de plus brise des astéroïdes pour vous : un P.E.T. **Mole** arrimé ([plus bas](#the-mole-pet)).

L’extraction est un travail différent de la chasse, pas un remplacement : elle ne donne ni XP, ni honneur, ni points de classement, et les roquettes que vous tirez coûtent des crédits ou du Thulium. Elle vous offre des crédits et du Thulium, du minerai pour la [Forge](/wiki/06-Items/Forge.md) et pour fabriquer sans combattre, et un travail qu’un [groupe](/wiki/03-Mechanics/Groups.md) peut partager. Elle paie bien : selon le modèle du jeu lui-même, une heure sur les bons astéroïdes avec la bonne roquette rapporte de 2,6 à 6,8 fois la meilleure heure de chasse de votre niveau, une fois les roquettes payées. Elle n’a pas de limite journalière : chaque fragment que vous ramassez paie en entier, si bien que ce qui borne votre journée, ce sont les astéroïdes que le secteur contient et la vitesse à laquelle ils repoussent.

![An asteroid of tier 5 selected: the Target window gives its tier, its hull, what it breaks into and the Cluster Chunks (P.E.T. parts) it can leave](../../img/wiki-img/shots/rock-target.jpg)

## Ce qu’est un astéroïde {#what-an-asteroid-is}

- **Au niveau des vaisseaux.** Un astéroïde se trouve dans le plan de vol, derrière chaque vaisseau, roquette et fragment qui passe au-dessus de lui, et il reste où il est. Il est solide : votre vaisseau ne peut pas y entrer, les tirs ne le traversent pas et les aliens le contournent (voir le point suivant et [Abri](#cover)). Chaque astéroïde est dessiné dans ses vraies proportions : le Motherlode et le Prism Cluster se dressent au lieu de s’aplatir. Les rochers ternes loin derrière la carte sont du décor : vous ne pouvez pas les toucher et ils ne contiennent rien.
- **Solide.** Les astéroïdes sont solides : brisez-les ou contournez-les. Votre vaisseau ne peut entrer dans aucun. Si vous lui ordonnez d’aller à un endroit situé derrière un astéroïde, il le contourne à sa propre vitesse, du côté où se trouve votre ordre ; si vous lui ordonnez d’aller à un endroit à l’intérieur d’un astéroïde, il y vole et s’arrête au bord, de votre côté. Le centre du vaisseau s’arrête à un rayon du vaisseau et 4 unités du bord de l’astéroïde : la coque telle qu’elle est dessinée ne le touche donc jamais, et seul un vaisseau qui y tient passe par un intervalle entre deux astéroïdes. Un vaisseau sur lequel un astéroïde a été posé en ressort par le chemin le plus court et n’en subit aucun dégât. Les caisses et les fragments ne sont pas des vaisseaux : ils flottent là où ils sont.
- **Un type et une famille.** Chaque astéroïde est l’un des types de [Les types](#the-kinds), et chaque type appartient à une famille qui dit comment il est. L’éclat d’un astéroïde dit ce qu’il contient. Un **anneau simple** au sol marque un astéroïde ordinaire, un **anneau double** un astéroïde blindé et un **anneau en pointillés** un astéroïde fragile.
- **Sur la mini-carte.** Chaque astéroïde du secteur est un petit hexagone de la couleur de son type, creux tant qu’il n’est pas touché, puis plein ; les fragments sont de petits points ronds.
- **La fenêtre cible.** Cliquez sur un astéroïde pour le sélectionner. Le cercle sur un astéroïde sélectionné reste sur lui pendant que vous volez autour : un clic dans le vide, ou juste à côté de l’astéroïde, ne fait que faire voler votre vaisseau, et Esc ou la croix de la fenêtre cible le lâche. La fenêtre affiche son nom, sa famille et sa taille, sa coque, les pastilles **Blindage** et **Explosions**, environ combien de roquettes du type que vous tenez il faut et environ combien de salves de vos lasers, ce qu’il laisse dans votre monde et qui a infligé quelle part des dégâts. Sélectionner un astéroïde ne change pas la cible de votre vaisseau ni celle d’un alien, vos lasers gardent donc leur verrouillage.

## Briser un astéroïde {#breaking-one}

1. **Visez-le.** Cliquez sur l’astéroïde pour le sélectionner : une roquette guidée (Lancet, Ember) va alors vers lui. Sans astéroïde sélectionné, une roquette guidée ne va vers un astéroïde sous le curseur que si vous n’avez non plus ni vaisseau ni alien sélectionné, de sorte qu’un chasseur qui se bat à côté d’un astéroïde continue de tirer sur l’alien (un peu au-delà de son bord compte, tout comme son hexagone sur la mini-carte). Une roquette droite (Rivet, Scatter) ignore l’astéroïde que vous avez sélectionné : elle vole vers votre curseur, comme vers n’importe quelle cible, et, avec le curseur sur l’astéroïde (son image ou son anneau au sol, sans marge), elle vole vers le centre de l’astéroïde. Une roquette qui n’a aucun astéroïde à viser est une roquette ordinaire, mais un astéroïde sur son chemin l’arrête quand même ([Abri](#cover)).
2. **Tirez.** N’importe laquelle des douze [roquettes](/wiki/06-Items/Rockets.md#the-twelve-rockets) de la boutique convient, ainsi que la N.U.K.E. Une roquette guidée a besoin que l’astéroïde soit dans sa portée de verrouillage, mesurée jusqu’au centre de l’astéroïde, et vole vers ce centre. Une roquette droite n’a aucune portée vers l’astéroïde à vérifier : elle vole vers le point sous votre curseur et retombe trop court, comme sur n’importe quelle cible, si ce point est plus loin que son vol. Avec le curseur sur l’astéroïde, elle va vers le centre : peu importe où se trouve le curseur sur l’astéroïde ; avec le curseur à côté de l’astéroïde, elle va là, et ne brise l’astéroïde que s’il se trouve sur son chemin. La [N.I.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) ne peut pas blesser un astéroïde.
3. **Continuez à tirer.** Toutes les roquettes partagent un seul minuteur de rechargement, et chaque roquette coûte ce qu’elle coûte : la roquette est le prix du travail.

- **Une roquette guidée tirée sur un astéroïde vole vers lui.** Elle passe tous les vaisseaux sur son chemin, et le premier autre astéroïde sur sa route la prend à sa place ([Abri](#cover)). Une roquette droite est une roquette ordinaire : un vaisseau sur sa ligne est touché en premier, et un astéroïde sur sa ligne l’arrête. L’explosion d’une roquette de zone blesse toujours tout vaisseau qu’elle atteint, comme partout ; les autres astéroïdes dedans ne subissent rien.
- **Les lasers blessent un peu, les drones pas du tout.** Sélectionnez l’astéroïde, puis double-cliquez dessus, appuyez sur la touche d’attaque ou sur un emplacement de munition : vos lasers lui tirent dessus une fois par seconde tant que son centre est à portée de vos lasers, et consomment des munitions comme sur un vaisseau. Un double-clic tire toujours sur l’astéroïde ; la touche d’attaque et les emplacements de munition le font quand aucun vaisseau ni alien n’est sélectionné. La munition Siphon ne fait que drainer les boucliers, elle ne peut donc pas endommager un astéroïde et cet ordre est refusé.
- **Votre vaisseau lui fait face.** Tant que vos lasers tirent sur un astéroïde à portée, votre vaisseau se tourne vers lui, quelle que soit sa direction de vol, comme avec un alien que vous attaquez.
- **Dégâts.** Une roquette retire de la coque de l’astéroïde son tirage propre, et le bonus de roquettes de votre [formation de drones](/wiki/03-Mechanics/Formations.md) compte comme contre un vaisseau (le +55 % de Ballista aussi) ; vos lasers, amplificateurs, boosters et munitions ne changent pas le tirage d’une roquette. Une salve laser retire 5 % de ce qu’elle infligerait à un vaisseau sans bouclier, avec vos amplificateurs, boosters, munitions, coups critiques et formation comptés. Le bonus passe en premier : un astéroïde **blindé** retire ensuite les points de son blindage à chaque coup, et une explosion de zone fait plus de dégâts à un astéroïde de cristal **fragile** (les chiffres sont dans Les règles et Les types). Un astéroïde n’a pas de bouclier et ne guérit jamais : un rocher que vous avez entamé reste entamé jusqu’à ce que quelqu’un le brise.
- **Combien.** Chaque type est conçu pour une roquette, et Les types dit environ combien il en faut pour le briser ; la fenêtre cible et la carte qui s’affiche au survol le disent pour la roquette que vous tenez et, à côté, environ combien de salves de vos lasers il faut. Un monde plus fort signifie une coque plus grande (Les mondes). Une de vos roquettes en vol quand quelqu’un d’autre brise l’astéroïde continue comme une roquette ordinaire et est perdue.

## Abri {#cover}

Un astéroïde est un abri. **Le premier astéroïde sur la trajectoire d’un tir prend le tir.** Une salve laser, une roquette ou l’explosion d’une roquette de zone, tirée sur un pilote, un alien ou un autre astéroïde, est arrêtée par le premier astéroïde sur la ligne droite entre le tireur et sa cible : la cible ne subit rien et l’astéroïde encaisse le coup. Vous pouvez donc vous cacher derrière un astéroïde, des pilotes comme des aliens. Un verrouillage n’est pas un tir et n’est pas arrêté : vous pouvez verrouiller un pilote derrière un astéroïde, mais vos lasers toucheront l’astéroïde. Une [Energetic Wall](/wiki/06-Items/Extras.md#energetic-wall) arrête les tirs de la même façon, des deux côtés.

- **De l’intérieur.** Les vaisseaux ne volent pas dans les astéroïdes : cela ne concerne qu’un vaisseau sur lequel un astéroïde a été posé, tant qu’il en ressort. Son centre est à l’intérieur de l’astéroïde, et il touche cet astéroïde à chaque tir, où qu’il vise.
- **Ce qui est arrêté.** Chaque salve laser et chaque roquette d’un pilote, d’un alien (les vaisseaux d’essaim, les Clan Warden, les Slumbering Void) et d’un pilote de corporation, la N.U.K.E. comprise. Deux choses volent au-dessus des astéroïdes : la [N.I.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) et les canons du Dormant Swamp. Les capacités comme Venom et le trou noir ne sont pas des tirs.
- **Ce que l’astéroïde encaisse.** Une roquette lui retire ce qu’une roquette retire ; une salve laser, ce que les lasers retirent à un astéroïde : 5 % de ce qu’elle infligerait à un vaisseau, moins le blindage de l’astéroïde. Cela compte comme des dégâts infligés à l’astéroïde, comme les autres, si bien que le pilote dont les tirs en brisent un est payé pour eux ([Qui reçoit les fragments](#who-gets-the-chunks)). Un alien ne tire jamais sur un astéroïde, et une roquette d’alien qu’un astéroïde arrête ne lui retire rien : il n’y a personne à payer. La seule exception est l’Inert Mass du [Dormant Swamp](/wiki/03-Mechanics/Dormant-Swamp.md) : sa Dormant Lance endommage l’astéroïde qu’elle rencontre de son propre dégât, et personne n’est payé pour cela.
- **La ligne.** Un astéroïde est le cercle qui l’enferme juste tel qu’il est dessiné, et une roquette le touche quelques unités avant son bord, comme elle touche un vaisseau. Une cible derrière un astéroïde, ou dont le centre est à l’intérieur d’un astéroïde, est couverte ; une cible exactement sur son bord ne l’est pas. Un astéroïde à côté de la ligne, derrière la cible ou derrière le tireur ne gêne pas.
- **Dépensé comme toujours.** Un tir qu’un astéroïde arrête coûte ses munitions, sa roquette et son minuteur, comme n’importe quel tir.
- **Les aliens contournent.** Un alien ne vole jamais dans un astéroïde : il le contourne, quoi qu’il fasse, et un alien sur lequel un astéroïde a été posé en ressort en volant. Si vous vous cachez derrière un astéroïde, un alien qui vous poursuit ne reste pas à tirer sur l’astéroïde : il le contourne en vol jusqu’à un endroit d’où sa ligne vers vous est dégagée, et tire de là. Gardez l’astéroïde entre lui et vous, et il continue de tourner. Un pilote de compagnie fait de même. Votre propre vaisseau contourne l’astéroïde comme un alien (voir plus haut).

## Ce que laisse un astéroïde brisé {#what-a-break-leaves}

Rien n’est payé quand un astéroïde se brise. Il éclate en débris et lance quelques **fragments** : de petites pépites dorées pour les crédits, des cristaux lavande pour le Thulium et une pierre rugueuse pour le minerai. Ils dérivent hors des débris et flottent comme n’importe quelle [caisse](/wiki/03-Mechanics/Cargo.md) : cliquez sur l’un, votre vaisseau y vole et la récupération prend son bref canal, comme pour toute caisse ([récupération](/wiki/03-Mechanics/Cargo.md#collecting)). Le minerai va dans l’inventaire de votre hangar, les crédits et le Thulium sur votre compte, et une notification vous dit ce que vous avez obtenu.

Un astéroïde plus gros laisse plus de pièces (la colonne Fragments d’argent de Les types : les crédits et le Thulium viennent en autant de pièces, et le minerai en une de plus). Après une récupération, votre vaisseau passe tout seul au fragment suivant d’un astéroïde proche que vous pouvez prendre ; tout ordre de déplacement de votre part l’arrête.

Une rupture peut aussi laisser un **Cluster Chunk** entier, dans le morceau de minerai du groupe qui a fait le plus de dégâts : un **Regular Cluster Chunk** dès le palier 1, un **Mythical Cluster Chunk** dès le palier 3 et un **Legendary Cluster Chunk** dès le palier 4 ; la Motherlode les donne le plus souvent. Les chances sont dans [Ressources](/wiki/06-Items/Resources.md#regular-cluster-chunk). La chance ne les change pas, pas même celle d’un P.E.T. Avec une Orvium Reinforced Plate, un chunk devient un [P.E.T.](/wiki/03-Mechanics/Pets.md) dans le Berceau du hangar.

## Qui reçoit les fragments {#who-gets-the-chunks}

Un astéroïde est un travail partagé : autant de pilotes que l’on veut peuvent le toucher, avec des roquettes, des lasers ou les impulsions d’un Mole, et les fragments vont selon les dégâts infligés par chacun, non selon qui tire en premier ou en dernier. La ligne de dégâts de la fenêtre cible montre qui a infligé quelle part et ce qui l’a été avant votre arrivée. Les crédits et le Thulium d’une destruction sont tirés une fois et répartis selon les dégâts ; le minerai est partagé entre les pilotes qui ont infligé le plus ; les trouvailles rares vont à celui qui a infligé le plus. Un pilote qui a infligé moins que la part indiquée dans Les règles ne reçoit rien, et le Journal de jeu le dit. Les fragments sont posés pour chaque pilote payé. Pendant un temps, seul ce pilote peut les prendre, pas les membres de son clan ; puis ils sont libres pour tous.

## Le P.E.T. Mole {#the-mole-pet}

Un **Mole** arrimé (un type de [P.E.T.](/wiki/03-Mechanics/Pets.md#the-mole)) travaille pour vous pendant que vous volez : toutes les 3 secondes, il donne une impulsion à l’astéroïde le plus proche dans un rayon d’environ cinq longueurs de vaisseau et demie autour de votre vaisseau, jusqu’à sa rupture, puis prend le suivant. Ses impulsions entrent à votre nom dans les dégâts de l’astéroïde, donc une rupture vous paie comme si vous l’aviez brisé avec une roquette : les fragments, les trouvailles, la chance d’un Cluster Chunk et votre mission d’astéroïdes.

- **Combien il brise.** Un Mole au sommet (un Legendary de niveau 20) brise au moins autant d’astéroïdes à l’heure qu’un pilote qui leur tire la meilleure roquette, Rivet III, et les grades et niveaux plus bas en brisent moins ([le tableau](/wiki/03-Mechanics/Pets.md#how-strong)). Il n’utilise ni munitions ni roquettes. Vos lasers, roquettes, amplificateurs, boosters, formation et les Dégâts de vos P.E.T.s ne changent pas une impulsion, et le blindage ralentit une impulsion comme il ralentit une roquette.
- **Quels astéroïdes.** Le plus proche à portée qu’aucun autre astéroïde ni Energetic Wall ne couvre. Tout astéroïde qu’une roquette pourrait toucher convient : la Motherlode et les épaves (Cache Pod, Scrap Hulk, Derelict Hulk, Derelict Cruiser) aussi, ainsi qu’un astéroïde que d’autres pilotes ont touché, et les chunks vont alors selon les dégâts, comme toujours. Les épaves que vous voyez dériver à l’arrière-plan ne sont qu’un décor, pas des astéroïdes. Il ne travaille pas en zone sûre, occulté, pendant que vous sautez ni pendant que votre vaisseau est détruit.
- **Pas de limite propre.** Un Mole travaille chaque heure où vous volez, que vous touchiez aux touches ou non (un vaisseau inactif est une cible), et aucune limite quotidienne ne l’arrête, ni la sienne ni celle du monde. Reste ce qui borne tout le monde : les astéroïdes à sa portée et la vitesse à laquelle ils repoussent. Ses fragments paient en entier, comme les vôtres.
- **Tous les Moles travaillent.** Depuis la 0.4.27, chaque Mole de votre Station travaille, chacun avec son drone et son faisceau, donc plus de Moles brisent plus d’astéroïdes, tant qu’il y en a assez à portée. Depuis la 0.5.0, vos Moles peuvent travailler le même astéroïde : chacun prend le plus proche, donc cinq Moles avec un seul astéroïde à portée y travaillent tous et le brisent plus vite. Les impulsions qui arrivent après celle qui brise un astéroïde sont perdues, donc un petit astéroïde coûte un peu plus de travail de Mole que ne le dit sa coque.

## Les règles {#the-rules}

<!-- asteroids-rules:begin -->
<!-- Generated from server/Resources/Asteroids.json (and Rockets.json, Pets.json) by scripts/asteroids-wiki.sh: don't edit by hand. -->

- Un pilote qui a infligé au moins 5 % des dégâts à un astéroïde reçoit une part de ses fragments, proportionnelle aux dégâts infligés. Quand personne n’atteint 5 %, le pilote qui a infligé le plus reçoit tout.
- Un [groupe](/wiki/03-Mechanics/Groups.md#sharing-kills) compte comme un seul pilote, et sa part est répartie selon le niveau entre les équipiers proches qui tirent.
- Pendant 30 s, les fragments d’une destruction ne peuvent être pris que par le pilote pour qui ils ont été posés, pas par les membres de son clan. Ensuite, n’importe qui sur la carte peut les prendre. Un fragment que personne ne prend disparaît au bout de 3 min.
- Une carte contient au plus 36 fragments, dans les 64 caisses qu’elle peut contenir : les fragments ne chassent jamais les caisses des aliens, et celles-ci ne chassent jamais un fragment. Quand la carte n’a plus de place pour un fragment, le pilote pour qui il était est payé aussitôt.
- Les crédits et le Thulium sont payés quand on ramasse un fragment, pas quand l’astéroïde se brise. Il n’y a pas de limite journalière à ce que vous pouvez recevoir : chaque fragment paie en entier ses crédits et son Thulium, quel que soit le nombre que vous en ramassez en une journée.
- Le gain est le même pour tout le monde : aucun bonus Premium, bonus de la boutique de saison, bonus de clan, Loot Luck ni booster ne change les crédits, le Thulium ni les trouvailles. Le [Resource Magnet Booster](/wiki/06-Items/Boosters.md) ajoute aux ressources d’un fragment de minerai quand vous le ramassez, comme à n’importe quelle caisse.
- Le blindage retire ses points de chaque coup, mais au moins 20 % d’un coup passent toujours.
- Une explosion de zone fait 1,6 fois plus de dégâts à un astéroïde fragile qu’à tout autre.
- Un astéroïde n’est jamais à moins de 1 550 unités du bord d’un anneau de zone sûre, de 5 000 unités du centre du trou noir ni de 600 unités du bord de la carte, et il n’apparaît jamais à moins de 1 200 unités d’un pilote.
- Après une destruction, un astéroïde du même type repousse ailleurs sur la carte après le délai de la ligne du secteur, à 25 % près.
- Motherlode revient après environ 1 h, quel que soit le secteur.

<!-- asteroids-rules:end -->

## Les mondes {#the-worlds}

Chaque monde, Alpha, Beta et Gamma, a ses propres astéroïdes aux mêmes endroits ([Mondes](/wiki/03-Mechanics/Wipe-Timeline.md#worlds-alpha-beta-and-gamma)), si bien que l’astéroïde que vous brisez dans votre monde n’est pas brisé dans un autre. Un monde plus grand signifie une coque plus grande et un gain plus grand.

<!-- asteroids-worlds:begin -->
<!-- Generated from server/Resources/Asteroids.json (and Rockets.json, Pets.json) by scripts/asteroids-wiki.sh: don't edit by hand. -->

| Monde | Coque | Gain |
| :--- | ---: | ---: |
| **Alpha** | ×1 | ×1 |
| **Beta** | ×1,5 | ×2 |
| **Gamma** | ×2 | ×3 |

Les tableaux ci-dessous donnent les chiffres d’un astéroïde d’Alpha. **Coque** est le facteur du monde sur la coque de chaque astéroïde et **Gain** son facteur sur les crédits et le Thulium d’une destruction ; le minerai et les trouvailles rares sont les mêmes dans tous les mondes. Les fragments paient en entier : il n’y a pas de limite journalière.

<!-- asteroids-worlds:end -->

## Où ils se trouvent {#where-they-are}

Chaque secteur d’origine des trois corporations et des secteurs dangereux a des astéroïdes, dans un mélange qui lui est propre : surtout les types de son anneau, avec un ou deux invités de l’anneau du dessus ou du dessous. Les secteurs neutres, où aucun portail ne mène, n’en ont aucun. Les astéroïdes des secteurs dangereux apparaissent à partir du jour de saison du tableau (dans Alpha, le jour où le PvP s’ouvre, [Premier contact](/wiki/03-Mechanics/Wipe-Timeline.md) ; dans Beta et Gamma, dès le premier jour), les autres dès le premier jour. Après une destruction, un nouvel astéroïde du même type repousse après le délai de la ligne du secteur. Aucun astéroïde ne se trouve près d’un pulsar, qui brille dès le premier jour de la saison ; dès le jour 11, aucun non plus près d’une excavatrice géante ni du milieu du Dormant Swamp ([Secteurs dangereux](/wiki/01-General/Danger-Sectors.md#where-everything-is)), et une roche qui s’y trouvait quand l’événement 2 a commencé a disparu. Dans Beta et Gamma, l’anneau autour d’une excavatrice géante reste lui aussi dégagé dès le premier jour.

**`DV-2`, dans le Deep Void, est différent.** Des astéroïdes y tombent jour et nuit depuis le nord dans un trou noir, et aucun champ ne repousse. La plupart sont des Cinder gris, qui ne contiennent rien ; quelques types rapportent, avec la coque et la paie de Gamma pour tous. Votre vaisseau ne les contourne pas : celui qui le heurte vous coûte de la coque ou du bouclier et ne paie personne. Voir [DV-2, Event Horizon](/wiki/03-Mechanics/Deep-Void.md#dv-2-event-horizon).

<!-- asteroids-maps:begin -->
<!-- Generated from server/Resources/Asteroids.json (and Rockets.json, Pets.json) by scripts/asteroids-wiki.sh: don't edit by hand. -->

| Secteur | Astéroïdes | À partir du jour | Revient | Types |
| :--- | ---: | ---: | ---: | :--- |
| `M-1` | 12 | 1 | 2 min | 3 × Pebble, 3 × Cobble, 2 × Glimmer, 2 × Cache Pod, 2 × Ironhide |
| `T-1` | 12 | 1 | 2 min | 3 × Rime, 3 × Cache Pod, 2 × Cobble, 2 × Pebble, 2 × Dark Chondrite |
| `G-1` | 12 | 1 | 2 min | 4 × Glimmer, 2 × Pebble, 2 × Rime, 2 × Cobble, 2 × Nyx Geode |
| `M-2` | 14 | 1 | 3 min | 4 × Ironhide, 3 × Dark Chondrite, 3 × Scrap Hulk, 2 × Vein Rock, 1 × Cobble, 1 × Pebble |
| `T-2` | 14 | 1 | 3 min | 4 × Scrap Hulk, 3 × Dark Chondrite, 3 × Vein Rock, 2 × Nyx Geode, 2 × Rime |
| `G-2` | 14 | 1 | 3 min | 4 × Nyx Geode, 3 × Vein Rock, 3 × Dark Chondrite, 2 × Ironhide, 2 × Glimmer |
| `M-3` | 16 | 1 | 5 min | 3 × Plateback, 3 × Slag Block, 3 × Lode Rock, 3 × Cataclast, 2 × Derelict Hulk, 2 × Cataclysite Mass |
| `T-3` | 16 | 1 | 5 min | 3 × Derelict Hulk, 3 × Slag Block, 3 × Cataclast, 3 × Lode Rock, 2 × Thulium Geode, 2 × Derelict Cruiser |
| `G-3` | 16 | 1 | 5 min | 4 × Cataclast, 3 × Slag Block, 3 × Thulium Geode, 2 × Plateback, 2 × Lode Rock, 2 × Quorvium Boulder |
| `M-4` | 18 | 1 | 5 min | 4 × Anvil, 4 × Cataclysite Mass, 4 × Quorvium Boulder, 2 × Derelict Cruiser, 2 × Vault Rock, 2 × Plateback |
| `T-4` | 18 | 1 | 5 min | 4 × Derelict Cruiser, 4 × Quorvium Boulder, 4 × Cataclysite Mass, 2 × Thulium Cluster, 2 × Vault Rock, 2 × Thulium Geode |
| `G-4` | 18 | 1 | 5 min | 5 × Quorvium Boulder, 3 × Cataclysite Mass, 3 × Anvil, 3 × Lode Rock, 2 × Thulium Cluster, 2 × Vault Rock |
| `DS-1` | 24 | 4 (1 dans Bêta et Gamma) | 5 min | 8 × Rich Lode, 6 × Prism Cluster, 4 × Ancient Husk, 3 × Star Crystal, 2 × Vault Rock, 1 × Motherlode |
| `DS-2` | 24 | 4 (1 dans Bêta et Gamma) | 5 min | 7 × Rich Lode, 7 × Ancient Husk, 3 × Star Crystal, 3 × Anvil, 3 × Derelict Cruiser, 1 × Motherlode |
| `DS-3` | 24 | 4 (1 dans Bêta et Gamma) | 5 min | 9 × Prism Cluster, 5 × Rich Lode, 4 × Star Crystal, 3 × Quorvium Boulder, 2 × Cataclysite Mass, 1 × Motherlode |
| `DS-4` | 24 | 4 (1 dans Bêta et Gamma) | 5 min | 9 × Rich Lode, 5 × Prism Cluster, 4 × Ancient Husk, 3 × Cataclysite Mass, 2 × Derelict Cruiser, 1 × Motherlode |

<!-- asteroids-maps:end -->

## Les types {#the-kinds}

<!-- asteroids-kinds:begin -->
<!-- Generated from server/Resources/Asteroids.json (and Rockets.json, Pets.json) by scripts/asteroids-wiki.sh: don't edit by hand. -->

### Paliers et pièces de P.E.T. {#tiers-and-pet-parts}

Le **palier** d’un astéroïde est l’anneau de secteurs auquel appartient son type : les paliers 1 à 4 sont les secteurs x-1 à x-4 des trois corporations et le palier 5 les secteurs dangereux. Le palier monte avec la taille : plus l’astéroïde est gros, plus son palier est élevé. Les deux ne sont pourtant pas la même chose : la plupart des paliers comptent deux tailles, que donne le tableau. La fenêtre cible et la carte qui s’affiche au survol montrent la famille, la taille et le palier d’un astéroïde.

Le palier décide aussi d’une trouvaille à part : une **pièce de P.E.T.**, un Cluster Chunk que prend le Berceau des [P.E.T.](/wiki/03-Mechanics/Pets.md). Le tableau donne la chance qu’un astéroïde brisé laisse chaque grade (un tiret : jamais). Chaque grade est tiré une fois par astéroïde brisé, le pilote qui a infligé le plus de dégâts reçoit le chunk entier, et la chance de butin n’y change rien. La Motherlode a ses propres chances. Sélectionnez un astéroïde et la fenêtre cible liste les pièces de P.E.T. de son type.

| Palier | Secteurs | Taille | Types | [Regular Cluster Chunk](/wiki/06-Items/Resources.md#regular-cluster-chunk) | [Mythical Cluster Chunk](/wiki/06-Items/Resources.md#mythical-cluster-chunk) | [Legendary Cluster Chunk](/wiki/06-Items/Resources.md#legendary-cluster-chunk) |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: |
| 1 | `x-1` | Minuscule, Petit | Pebble, Cobble, Glimmer, Rime, Cache Pod | 0,5 % | – | – |
| 2 | `x-2` | Petit, Moyen | Dark Chondrite, Ironhide, Vein Rock, Nyx Geode, Scrap Hulk | 1 % | – | – |
| 3 | `x-3` | Moyen | Slag Block, Plateback, Cataclast, Lode Rock, Derelict Hulk, Thulium Geode | 2,5 % | 0,35 % | – |
| 4 | `x-4` | Moyen, Grand | Quorvium Boulder, Cataclysite Mass, Anvil, Derelict Cruiser, Thulium Cluster, Vault Rock | 5 % | 0,5 % | 0,1 % |
| 5 | Secteurs dangereux | Grand | Rich Lode, Prism Cluster, Ancient Husk, Star Crystal | 10 % | 1 % | 0,5 % |
| 5 | Secteurs dangereux | Énorme | Motherlode | 20 % | 5 % | 3 % |

Il y a 27 types d’astéroïde, dans 8 familles. **Conçu pour** nomme la roquette pour laquelle un type est équilibré et environ combien il en faut pour le briser dans Alpha. **Trouvailles** sont le minerai et les trouvailles rares qu’une destruction tire et que ses fragments se partagent : un pourcentage est la chance de cette ligne, les autres lignes sont toujours trouvées. Les crédits et le Thulium sont les montants d’Alpha d’une destruction.

### Pierre {#stone}

Roche ordinaire : ni blindage ni point faible.

| Type | Coque | Taille | Palier | Particularité | Fragments d’argent | Conçu pour | Crédits | Thulium | Trouvailles | Où le trouver |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Pebble** | 11 500 | Minuscule | 1 | – | 1 | Environ 3× [Rivet I](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 9 000–14 850 | 29 % pour 3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3 (42 %) | `M-1`, `T-1`, `G-1`, `M-2` |
| **Cobble** | 11 500 | Petit | 1 | – | 1 | Environ 3× [Rivet I](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 7 200–12 000 | 28 % pour 3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3–6 (87 %) | `M-1`, `T-1`, `G-1`, `M-2` |
| **Dark Chondrite** | 12 000 | Petit | 2 | – | 1 | Environ 2× [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 7 050–11 850 | 64 % pour 3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3–9 (86 %), [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3 (70 %); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (2 %) | `T-1`, `M-2`, `T-2`, `G-2` |
| **Vein Rock** | 18 000 | Petit | 2 | – | 1 | Environ 3× [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 13 350–22 350 | 50 % pour 3–9 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3 (83 %), [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3 (34 %); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (2 %) | `M-2`, `T-2`, `G-2` |
| **Slag Block** | 24 000 | Moyen | 3 | – | 2 | Environ 4× [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 18 600–31 050 | 50 % pour 3–9 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3 (68 %), [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 3 (89 %); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1,5 %) | `M-3`, `T-3`, `G-3` |
| **Cataclast** | 36 000 | Moyen | 3 | – | 2 | Environ 5× [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 22 350–37 200 | 50 % pour 6–15 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 6–12, [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–15; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1,5 %) | `M-3`, `T-3`, `G-3` |
| **Lode Rock** | 52 000 | Moyen | 3 | – | 2 | Environ 7× [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 34 950–58 200 | 50 % pour 18–39 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 6–12, [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–18; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1,5 %) | `M-3`, `T-3`, `G-3`, `G-4` |
| **Cataclysite Mass** | 72 000 | Grand | 4 | – | 2 | Environ 7× [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 44 700–74 550 | 50 % pour 18–45 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 12–21, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–15 (97 %); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3 %) | `M-3`, `M-4`, `T-4`, `G-4`, `DS-3`, `DS-4` |
| **Rich Lode** | 80 000 | Grand | 5 | – | 3 | Environ 8× [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 61 800–102 900 | 50 % pour 39–90 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–18, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–12 (95 %); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (8 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (5 %) | `DS-1`, `DS-2`, `DS-3`, `DS-4` |

### Glace {#ice}

Roche gelée : ni blindage ni point faible.

| Type | Coque | Taille | Palier | Particularité | Fragments d’argent | Conçu pour | Crédits | Thulium | Trouvailles | Où le trouver |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Rime** | 12 000 | Petit | 1 | – | 1 | Environ 3× [Rivet I](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 8 250–13 650 | 54 % pour 3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3 (97 %) | `T-1`, `G-1`, `T-2` |

### Cristal {#crystal}

Fragile : une explosion de zone fait plus de dégâts à un astéroïde de cristal qu’un coup direct.

| Type | Coque | Taille | Palier | Particularité | Fragments d’argent | Conçu pour | Crédits | Thulium | Trouvailles | Où le trouver |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Glimmer** | 12 500 | Minuscule | 1 | Explosions ×1,6 | 1 | Environ 3× [Rivet I](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 8 550–14 250 | 57 % pour 3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3–6 (67 %) | `M-1`, `G-1`, `G-2` |
| **Nyx Geode** | 26 000 | Moyen | 2 | Explosions ×1,6 | 2 | Environ 4× [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 16 650–27 750 | 50 % pour 9–21 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3–15 (89 %), [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3–6 (73 %); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (2 %) | `G-1`, `T-2`, `G-2` |
| **Quorvium Boulder** | 48 000 | Moyen | 4 | Explosions ×1,6 | 2 | Environ 5× [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 29 850–49 650 | 50 % pour 12–30 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–15, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–9 (97 %); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3 %) | `G-3`, `M-4`, `T-4`, `G-4`, `DS-3` |
| **Prism Cluster** | 100 000 | Grand | 5 | Explosions ×1,6 | 3 | Environ 10× [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 71 550–119 400 | 50 % pour 27–60 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 18–33, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 9–15; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (8 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (5 %) | `DS-1`, `DS-3`, `DS-4` |

### Épave {#salvage}

Épaves et nacelles : ils contiennent des Ship Fragments.

| Type | Coque | Taille | Palier | Particularité | Fragments d’argent | Conçu pour | Crédits | Thulium | Trouvailles | Où le trouver |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Cache Pod** | 14 000 | Minuscule | 1 | – | 1 | Environ 3× [Rivet I](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 9 000–14 850 | 29 % pour 3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3 (79 %), [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 3–6 (76 %) | `M-1`, `T-1` |
| **Scrap Hulk** | 20 000 | Petit | 2 | – | 1 | Environ 3× [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 12 150–20 400 | 91 % pour 3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3–6 (96 %), [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3 (59 %), [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 3–12 (96 %); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (2 %) | `M-2`, `T-2` |
| **Derelict Hulk** | 52 000 | Moyen | 3 | – | 2 | Environ 7× [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 33 150–55 200 | 50 % pour 9–18 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3–12 (92 %), [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 6–12, [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 21–39; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1,5 %) | `M-3`, `T-3` |
| **Derelict Cruiser** | 72 000 | Grand | 4 | – | 2 | Environ 7× [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 46 050–76 800 | 50 % pour 18–39 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 3–15 (95 %), [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–6 (97 %), [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 15–30; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3 %) | `T-3`, `M-4`, `T-4`, `DS-2`, `DS-4` |

### Fer {#iron}

Blindé : chaque coup perd des points à cause du blindage, ils demandent donc des roquettes plus fortes que leur coque ne le laisse croire.

| Type | Coque | Taille | Palier | Particularité | Fragments d’argent | Conçu pour | Crédits | Thulium | Trouvailles | Où le trouver |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Ironhide** | 14 000 | Petit | 2 | Blindage 500 | 1 | Environ 3× [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 13 050–21 750 | 98 % pour 3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3 (81 %), [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3 (33 %); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (2 %) | `M-1`, `M-2`, `G-2` |
| **Plateback** | 36 000 | Moyen | 3 | Blindage 1 500 | 2 | Environ 7× [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 29 700–49 650 | 50 % pour 6–18 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3–12 (82 %), [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 3–15 (90 %), [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 18–36; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1,5 %) | `M-3`, `G-3`, `M-4` |
| **Anvil** | 80 000 | Grand | 4 | Blindage 3 000 | 2 | Environ 11× [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 70 650–117 750 | 50 % pour 24–60 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–18, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–12 (89 %), [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 24–48; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3 %) | `M-4`, `G-4`, `DS-2` |

### Trésor {#treasure}

Les meilleurs payeurs : chacun paie plus de crédits et de Thulium que l’astéroïde moyen de son anneau.

| Type | Coque | Taille | Palier | Particularité | Fragments d’argent | Conçu pour | Crédits | Thulium | Trouvailles | Où le trouver |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Thulium Geode** | 66 000 | Moyen | 3 | Explosions ×1,6 | 2 | Environ 9× [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 42 450–70 800 | 72–168 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3–15 (97 %), [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–15; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1,5 %) | `T-3`, `G-3`, `T-4` |
| **Thulium Cluster** | 100 000 | Grand | 4 | – | 2 | Environ 10× [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 62 100–103 500 | 42–99 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–15, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–12 (81 %); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3 %) | `T-4`, `G-4` |
| **Vault Rock** | 130 000 | Grand | 4 | – | 3 | Environ 13× [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 101 250–168 900 | 50 % pour 36–84 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 6–12, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–9 (84 %); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3 %) | `M-4`, `T-4`, `G-4`, `DS-1` |
| **Star Crystal** | 150 000 | Grand | 5 | Explosions ×1,6 | 3 | Environ 15× [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 109 500–182 550 | 60–141 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 12–24, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 6–12; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (8 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (5 %) | `DS-1`, `DS-2`, `DS-3` |

### Relique {#relic}

La carapace d’un vaisseau d’essaim mort : blindé et riche en trouvailles rares.

| Type | Coque | Taille | Palier | Particularité | Fragments d’argent | Conçu pour | Crédits | Thulium | Trouvailles | Où le trouver |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Ancient Husk** | 120 000 | Grand | 5 | Blindage 2 000 | 3 | Environ 15× [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 103 950–173 250 | 50 % pour 51–117 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 15–30, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 9–15; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (16 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (10 %) | `DS-1`, `DS-2`, `DS-4` |

### Titan

Le plus gros de tous, un rocher pour un groupe.

| Type | Coque | Taille | Palier | Particularité | Fragments d’argent | Conçu pour | Crédits | Thulium | Trouvailles | Où le trouver |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Motherlode** | 450 000 | Énorme | 5 | – | 3 | Environ 43× [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 348 900–581 400 | 165–381 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 51–96, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 27–48; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (8 %), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (5 %) | `DS-1`, `DS-2`, `DS-3`, `DS-4` |

<!-- asteroids-kinds:end -->

## Ce qu’il ne donne pas {#what-it-does-not-give}

Un astéroïde n’est pas une élimination. Le briser ne donne ni XP, ni honneur, ni compte d’éliminations, ni points PvE ou PvP, ni classement, ni [points de réinitialisation](/wiki/03-Mechanics/Wipe-Timeline.md#earning-wipe-points), ni XP de drone, ni progression dans une [mission](/wiki/03-Mechanics/Quests.md), sauf la [mission d’astéroïdes de chaque niveau](/wiki/03-Mechanics/Quests.md#levels). Les bonus de la boutique de saison ne s’y appliquent pas non plus. Il donne ce qui est dans les tableaux : des crédits, du Thulium et du minerai, que la page [Ressources](/wiki/06-Items/Resources.md) liste avec le butin des aliens.

## Conseils {#tips}

- **Commencez avec la roquette pour laquelle le type est conçu.** Une roquette plus faible brise aussi l’astéroïde, mais il en faut plus et il faut plus de minuteur. Une plus forte est plus rapide, mais ce qu’un coup inflige au-delà de la coque restante est perdu, et une roquette coûte le même prix quoi qu’elle touche.
- **Prenez des explosions pour le cristal et de la force pour le fer.** Une Scatter ou une Ember est la roquette d’un astéroïde fragile, et un astéroïde blindé demande une roquette plus forte que sa coque ne le laisse croire, parce que le blindage retire ses points de chaque coup.
- **Laissez travailler vos lasers entre les roquettes.** Ils tirent une fois par seconde et coûtent des munitions, pas des roquettes, mais une salve ne fait que 5 % de ce qu’elle fait à un vaisseau : ils s’ajoutent aux roquettes et ne les remplacent pas.
- **Surveillez l’offre.** Les fragments n’ont pas de limite journalière, mais un secteur ne contient qu’un certain nombre d’astéroïdes et chacun ne repousse qu’au bout d’un moment ; dans un secteur bondé, chaque pilote en reçoit moins, alors passez dans un secteur plus calme.
- **Brisez les gros ensemble.** L’astéroïde Motherlode est un rocher pour un groupe : un groupe compte comme un seul pilote et sa part est répartie selon le niveau entre les équipiers proches qui tirent. Un Mole la travaille aussi, pour celui qui vole avec lui.
- **Gardez un œil sur le secteur.** Les astéroïdes ne ripostent pas, mais les secteurs autour d’eux contiennent toujours des aliens et, dans les secteurs dangereux, d’autres pilotes.
- **Servez-vous-en, et méfiez-vous-en.** Un astéroïde entre vous et un rival ou un alien tient vos lasers et les leurs éloignés les uns des autres. Un rival qui vous tire dessus par-dessus l’astéroïde que vous minez l’endommage et est payé aux dégâts infligés, comme n’importe quel autre pilote.
