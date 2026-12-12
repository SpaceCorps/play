# Ranked: the Competitive Queue

<!-- wiki-search: ranked; competitive; rating; mmr; rank; tier; division; placement; placements; leaderboard; season; velkonite; daraxium; nyxite; cataclysite; quorvium; orvium; dark matter; leviathan; ranking switch; hall of fame; veteran; glicko -->

**Competitive** is the ranked queue of the [Arena](/wiki/03-Mechanics/Arena.md): matches against pilots of your own strength, a rating that moves with every match, a rank named after an ore, and a prize at the end of the season. It is the **only PvP ranking**: the old kill-point Hall of Fame is now an archive ([The ranking switch](#the-ranking-switch)).

**In one minute**

- You need **pilot level 8**, the desktop game and a place to stand: not in a match, not barred from the Arena. From flight you are taken out of the flight first ([Entering from flight](/wiki/03-Mechanics/Arena.md#entering-from-flight)).
- Two queues, **1v1** and **3v3**, each with its own rating. Your first ten matches of a queue are **placements**.
- A match is **best of three rounds**, one life a round. Anything you own may be flown: there are no gear limits.
- A match moves your rating by at most 45 points. Nothing is paid per match: prizes come at the end of a season.

## Searching

Open the **Competitive** card on the Arena page, pick the queue and the **region** (Europe, North America or Asia, each with your delay to it) and press **Find match**. The search shows how long you have waited and how many pilots search with you.

- **1v1** is you alone. **3v3** takes you alone (you are teamed with other searching pilots), or a **group of exactly three** whose leader presses Find match: the whole group queues and plays as one team. The members' ratings may be at most 600 points apart, and the group is searched with its highest rating.
- The search looks within **75 rating points** of yours and widens by 25 every 10 seconds. It prefers an opponent other than your last one.
- Matches are made **inside your region**. After 60 seconds without one the search may also look in the nearest other region, and the **offer** then names the server and your delay before you accept.
- Your setup is **frozen when the search starts**: the ship as it stands is the one you fly. To change it, cancel and search again.

When a match is found, **Accept** within **11 seconds**. If somebody declines or does not answer, the others go back to searching with the time they had waited, and the one who declined waits **30 seconds** before searching again.

## The match

Rounds last 3 minutes in 1v1 and 4 in 3v3; at the clock the larger share of hull and shield left wins the round. Stealth, cloak and EMP are allowed, and in 3v3 a **Miyuki** can revive a fallen teammate within 30 seconds. Progression counts: Flux, class, co-pilot, forks, modules and ship kit all apply. **Leaving counts as a loss** (after the 20-second reconnect window), also before the first round. A match where everybody drops is void and changes nothing. The rest is as in every match: [The match](/wiki/03-Mechanics/Arena.md#the-match).

## Your rating

The rating is a **Glicko-2** number. You start at **1500** with a high uncertainty, so the first matches move it most; the game says **"The rating is still settling"** until it has settled.

- A match changes the rating by **at most 45 points**, either way. In 3v3 the teams' average ratings decide what was expected, and each member moves by his own uncertainty. The rating itself has no ceiling and **never falls below 600**.
- **Placements:** the first ten matches of a queue show **"Placements n of 10"**. You have no rank until they are done, and you are not on the leaderboard.
- **Repeat opponents** inside 24 hours count 100%, 50%, 25% and then 0% of a normal change, so winning against the same friend again and again is worth less; a match that counts 0% is no placement.
- A long break widens the uncertainty ("provisional") but **takes nothing off** your rating.

## The ranks

Eight tiers named after ores, each with three divisions of 100 points (Leviathan has none). The names are not translated.

| Tier | From rating |
| :--- | ---: |
| Velkonite | 600 |
| Daraxium | 900 |
| Nyxite | 1200 |
| Cataclysite | 1500 |
| Quorvium | 1800 |
| Orvium | 2100 |
| Dark Matter | 2400 |
| Leviathan | 2700 |

Division 1 is the entry of a tier and 3 the top. A **promotion is immediate**; you fall to the division below only when your rating is **25 points under** the start of yours. The **Leaderboard** tab lists the best 100 of a queue (pilots who have finished their placements), and the **History** tab lists every match with your rating before and after it. Your standing is also on your pilot profile and in the result of every ranked match.

## Seasons and prizes

A ranked season is **the game's season** and ends with the [wipe](/wiki/03-Mechanics/Wipe-Timeline.md). Until the first wipe after the Arena opened, Competitive runs as a **preseason**: its ratings are archived and reset at that wipe, so the first real season starts everybody at 1500 with 10 placements, and the preseason pays nothing. About 20 minutes before a wipe no new ranked match starts, and the matches that run finish.

At the end of a season, in one step:

1. every pilot who played is **archived** with his rating, place and rank;
2. each pilot who finished his placements gets **one prize, by the best rank he holds in either queue**: credits that grow with the tier, a loot container from Cataclysite and Quorvium, and for Leviathan a title. The amounts are set by the staff and each kind has a cap for a season. A pilot under a ban or an Arena ban gets nothing;
3. every rating moves **half way back to 1500**, the uncertainty is raised, and a pilot who finished his placements plays **5** new ones.

What the season gave you is on your Season Report ([Seasons and Rewards](/wiki/03-Mechanics/Seasons-and-Rewards.md#arena-seasons)). Your Loadouts survive the wipe, your rating does not ([Loadouts](/wiki/03-Mechanics/Loadouts.md#after-a-wipe)).

## The ranking switch

With the switch on, **the arena rating is the only PvP ranking.**

- **The Hall of Fame becomes an archive.** The last kill-point board is kept as it stood, labelled **PvP points (archive)** on the Rankings page, your profile and the Stats page. The points no longer change.
- **Open-world PvP kills pay no ranking points.** A kill still counts in your kill statistics and your achievements, and the repeat-kill rules still apply, but it adds nothing to any ranking.
- **A clan's PvP score is its tournament score**, worked out from clan events alone ([Clans](/wiki/03-Mechanics/Clans.md#clan-score-from-tournaments)).
- **Veterans.** The pilots in the top 100 of a world's archived board get the title **Veteran**, once.
- **Arena ratings are not seeded from old kill points**: they measure farming, not skill.

Three achievements belong to the Arena: **Arena Debut** (win a first match), **Ladder Climber** (win 10 Competitive matches) and **Final Four** (finish in the first four places of a tournament with more than four entries) ([Achievements](/wiki/03-Mechanics/Achievements.md)).
