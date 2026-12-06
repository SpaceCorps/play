# Research Centre: How SpaceCorps Tech Research Works

2026-12-05 · skylab, progression

![The Research view of the Skylab in SpaceCorps 2027: the Propulsion technology tree with Impulse Thruster III being researched for 3 hours, and the Research Centre, queue and technology cards on the right](https://play.spacecorps.tech/img/blog/2026-12-05-research-centre.webp)

The Research Centre is the laboratory of your Skylab in SpaceCorps 2027: you feed it resources, it turns them into science, and the science researches technologies one at a time, also while you are away. The screenshot is the Research view with the Propulsion tree open and Impulse Thruster III in progress, a 3-hour technology.

This post explains how the Research Centre works: what it takes to build it, what to feed it, how long research takes, how the Thulium boost and the queue help, and where Dark Matter comes into it. The reference is the [Research wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Research.md); here the same numbers are explained in plain words.

## What does the Research Centre do?

Every craft in Assembly needs its technology first. A ship, a laser, a thruster or a CPU cannot be made until it has been researched, and the Research Centre is where you do that. It sits in the [Skylab](https://play.spacecorps.tech/wiki/03-Mechanics/Skylab.md), the personal orbital base that produces while you are offline, and its screen is the Research view of the Skylab page.

You do not research with Credits. You research with science, which you make by feeding the Centre ordinary resources. That makes research a use for the loot you would otherwise leave in the hold.

## How do I unlock the Research Centre?

It is a Skylab module that unlocks at Core level 10. Building it costs 25 Ship Fragments from your inventory (with your ship landed), 25,000 Credits and 500 Thulium. It has levels 1 to 10.

Below Core level 10 you cannot research, so you cannot make anything new in Assembly yet. The Station missions walk you up the Core. In the screenshot, the account used for the capture is a test account, so the Centre shows the message that it needs Core level 10; the same screen still lets you read the whole tree and the fuel table.

The Research Centre arrived in [version 0.4.9](https://play.spacecorps.tech/patchnotes-v0.4.9.html), along with the first Extra Slots CPUs.

![The Propulsion technology tree of the SpaceCorps 2027 Research view: Impulse Thruster II, III and IV, Momentum Thruster II to IV, Engine II and III and Adaptive Core II and III, each with its research time](https://play.spacecorps.tech/img/blog/research-centre-2.webp)

## How does research work, step by step?

The tree in the picture shows the Propulsion family, 3 of 10 researched. Each box is one technology with its research time (30 minutes for the second tier, 3 hours for the third, 10 hours for the fourth), a green tick when you own it and a padlock when you cannot start it yet. An arrow points from a technology to the one it unlocks.

- **Feed it.** A resource you feed becomes science at once.
- **It burns science as it runs.** A research burns 1 science for every second of its research time. A 3-hour technology therefore uses 10,800 science, the figure on the card on the right of the screenshot. With the tank empty it waits, and it goes on when you feed the Centre.
- **One at a time.** The Centre researches one technology at a time, but you can line up up to 5 more behind it with the Queue button. Each one starts by itself when the one before it finishes.
- **A free first hour.** A new Centre starts with 3,600 science in its tank, 1 hour of research.
- **It works while you are away.** The research runs on the server's clock, so it goes on after you log out, until it is finished or the tank is empty.

A higher Centre level gives a bigger tank, not faster research: a technology takes the same time at every level. The tank holds 12 hours of research at level 1 and 25 percent more with every level, which is about 89 hours at level 10. A bigger Centre also draws more power, from 25 at level 1 and 15 percent more per level, and it cannot be switched off.

## What should I feed the Research Centre?

The more work a unit takes to get, the more science it gives. A few figures from the fuel table, as science per unit:

- Ship Fragment: 5 (720 of them run one hour of research)
- Power Core: 100 (36 for one hour)
- Velkonite: 210 (18 for one hour)
- Orvium: 321 (12 for one hour)
- Ancient Control Unit: 650 (6 for one hour)

The ores come from the Resource Storage of your Skylab; the rest come from your inventory. The [Resources wiki article](https://play.spacecorps.tech/wiki/06-Items/Resources.md) says where each one drops. Your Science pilot skill raises the science of every unit, and every technology the Centre finishes trains the skill: see [Pilot Skills](https://play.spacecorps.tech/wiki/03-Mechanics/Pilot-Skills.md).

## What does the technology card tell me?

Point at a technology and a card opens. In the screenshot it is Impulse Thruster III: a Rare propulsion item, the third of four thrusters, researching for 3 hours at 10,800 science, needing Impulse Thruster II and leading to Impulse Thruster IV. It shows what the item does, its numbers (here a speed boost of 12.8 and a multiplier), a small table of the four tiers, and what Assembly asks to craft it. The right-hand part of the view is below.

![The right side of the SpaceCorps 2027 Research view: the Research Centre card, an empty queue, and the Impulse Thruster III card with research time 3 hours, science 10,800, a tier table and the crafting cost](https://play.spacecorps.tech/img/blog/research-centre-3.webp)

For every item, the [Recipe Book](https://play.spacecorps.tech/wiki/01-General/Recipe-Book.md) lists what to research first, the time, and the materials. The thrusters themselves are described in the [Propulsion wiki article](https://play.spacecorps.tech/wiki/06-Items/Propulsion.md).

## How do I speed research up?

Two things help, and both cost something:

- **The Thulium boost.** 5,000 Thulium buys a boost: the Centre researches 2 times faster for 24 hours, and it also burns science 2 times as fast, so a boost buys time and never fuel. Boosts add up, up to 72 hours ahead. Buy it while a research is running, because the Centre refuses one when nothing is researching.
- **Schematics.** This special item takes 24 hours off the research that is running. One finishes any research with 24 hours or less left. Of the 187 technologies in the wiki, 167 take 24 hours or less. It is described in [Special Items](https://play.spacecorps.tech/wiki/06-Items/Special-Items.md).

## Where does Dark Matter come in?

The technologies at the top of the tree need Dark Matter too. In the picture, Impulse Thruster IV and Momentum Thruster IV show 10 Dark Matter next to their 10-hour research time. The rule is simple: an item of Epic rarity or higher whose research takes 10 hours or more needs 10 Dark Matter, plugged into the Centre before the research starts. The wiki lists 17 technologies under that rule, and the drone formations and Hull Plating ask for more.

Cancel a research and the Dark Matter you plugged in comes back; the progress does not. Dark Matter comes from the black hole, where a N.I.K.E. rocket leaves some (see our [black hole article](https://play.spacecorps.tech/blog/2026-12-04-black-hole/)), and now and then from the Dormant Swarm. The [Dark Matter wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Dark-Matter.md) shows the whole path.

Research is also why the biggest ships take time. The [Ironclad](https://play.spacecorps.tech/blog/2026-12-05-ironclad/) needs 1 day of research and 10 Dark Matter before Assembly makes it, and so does the [Storm](https://play.spacecorps.tech/blog/2026-12-05-storm/).

## Does the wipe take my research away?

No. The wipe keeps your technologies, the science in the tank, the Dark Matter plugged in, a research under way and the boost. When research first came into the game, every pilot also received the technology of each item they already held. An item that reaches you later as a gift or reward does not unlock its technology, with a few exceptions that the wiki lists.

The idea of science as slow, patient work has a real counterpart in space agencies. NASA lists the many experiments run on the [International Space Station](https://www.nasa.gov/international-space-station/), and the Wikipedia article on [research and development](https://en.wikipedia.org/wiki/Research_and_development) describes the same idea of turning resources into new technology.

## Watch it

[SpaceCorps 2027 gameplay video, captured in version 0.4.22](https://spacecorps.tech/blog/media/spacecorps-2027.mp4)

For the game itself in motion, see the [SpaceCorps 2027 launch post](https://spacecorps.tech/blog/spacecorps-2027.html) and its [short video](https://spacecorps.tech/blog/media/spacecorps-2027.mp4), captured in version 0.4.22. It shows the game in flight, not the Research view.

## Questions pilots ask

### Do I need to stay logged in for research to finish?

No. A research runs on the server's clock and goes on after you log out, until it finishes or the tank runs dry. A queued technology starts by itself when the one before it is done.

### Why can't I build the Research Centre yet?

It needs Core level 10. The Station missions walk you up the Core, and until then you can still read the tree and the fuel table.

### Does a higher-level Research Centre research faster?

No. A higher level holds more science in its tank and draws more power, but a technology takes the same time at every level. For speed, use the Thulium boost or Schematics.

## See it yourself

SpaceCorps 2027 is a cross-platform space MMORPG in Early Access: Windows, macOS and Linux today, with Android and iOS in testing. Download the game, build up your Skylab to Core level 10 and start a research before you log off. The [blog index](https://play.spacecorps.tech/blog/) has more features, and the [Space3d engine](https://space3d.dev/) is what the game runs on. Tell us on Discord which technology you queued first.

## More from the blog

- [Daily Rewards in SpaceCorps 2027: 29 Gifts, No Streak](https://play.spacecorps.tech/blog/2026-12-06-daily-rewards/)
- [Skylab: Your Real 3D Space Station in SpaceCorps 2027](https://play.spacecorps.tech/blog/2026-12-05-skylab/)
- [The Wraith: 14-Laser Battleship Guide, SpaceCorps 2027](https://play.spacecorps.tech/blog/2026-12-06-wraith/)
- [The Recipe Book in SpaceCorps 2027: What Every Item Takes](https://play.spacecorps.tech/blog/2026-12-06-recipe-book/)
- [The Paragon: Balanced Heavy Cruiser, SpaceCorps 2027](https://play.spacecorps.tech/blog/2026-12-06-paragon/)

Play: https://play.spacecorps.tech/ · Discord: https://discord.gg/VjW67tkrTb
