# Skylab: Your Real 3D Space Station in SpaceCorps 2027

2026-12-05 · skylab

![The Skylab space station of SpaceCorps 2027 seen from above: three ringed Cores joined by two bridges, with labelled modules such as Core, Thulium Farm, Resource Storage, Core 2 and Solar, and unbuilt modules drawn as blue holograms](https://play.spacecorps.tech/img/blog/2026-12-05-skylab.webp)

The Skylab is your own space station in SpaceCorps 2027, and it is built for real, in 3D, module by module. The screenshot is a station at Core level 20 seen from above: a ringed Core on the left with its farms and collectors around it, a bridge to a second Core, a second bridge to a third, and the solar array at the far end. The blue holograms are modules that are not built yet.

This post explains what the Skylab is, how its power works, what each module does, how the station grows, and why it matters even when you are not playing. The full reference is the [Skylab wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Skylab.md).

## What is the Skylab in SpaceCorps 2027?

It is your personal orbital facility. It builds and upgrades modules that make Credits and Thulium, mine ore, forge plates and, from Core level 10, research the technologies Assembly needs. It works for you even while you are offline, and a full farm waits with its cargo until you collect it.

The name is a tribute: the real [Skylab](https://en.wikipedia.org/wiki/Skylab) was the first American space station, and the idea of a base that works above the planet is still the same. Real stations, such as the [International Space Station described by NASA](https://www.nasa.gov/international-space-station/) and by [ESA](https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/International_Space_Station), are also made of modules joined together.

## Is the Skylab really 3D?

Yes. Since [version 0.4.0](https://play.spacecorps.tech/patchnotes-v0.4.0.html) the Skylab is a 3D station you can orbit with the camera: drag to turn, scroll to zoom, and click a module (or press 1 to 9) to open its sheet beside the station. A chip over each module shows its name and level. Upgrades put up scaffolding with construction drones, unbuilt modules show as holograms, a full farm stacks its cargo and sends up a beacon, a switched-off module goes grey, and in a power shortage the lights flicker red.

The station is drawn live by the game's own engine, [Space3d](https://space3d.dev/), the same Rust engine that draws the [black hole](https://play.spacecorps.tech/blog/2026-12-04-black-hole/).

![A second view of the SpaceCorps 2027 Skylab, from a lower angle: three ringed Cores joined by two long bridges, the first with farms and a hangar bay, the next two with blue hologram modules, and a solar array at the right edge](https://play.spacecorps.tech/img/blog/skylab-2.webp)

## What do I build first?

Solar. Nothing in the Skylab runs without its power. In the wiki's own words the order is: Solar first, then the Credit Farm (which costs nothing to build) and the Thulium Farm (5,000 Credits and 500 Thulium). Building Solar costs 500 Credits and 50 Thulium.

- **Solar** at level N makes enough power for every other module at level N, plus about a tenth more: 255 at level 1, 965 at level 7, 18,575 at level 20.
- **The Credit Farm** makes 2,250 Credits an hour at level 1 and 225,000 at level 20.
- **The Thulium Farm** is the main source of Thulium: 40 an hour at level 1 and 1,280 at level 20.
- Farms and collectors fill a hopper holding 72 hours' worth while you are away. **Collect** moves it to your account.

Solar keeps making all of its power while it upgrades, so an upgrade never stops your farms. If your power use is higher than the power made, the farms and collectors stop until the balance is back: what they already hold stays and you can still collect it. [Solar panels on real spacecraft](https://en.wikipedia.org/wiki/Solar_panels_on_spacecraft) do the same job: no sunlight, no power.

## What does the Core do?

The Core is the clock of the station. No module goes above the Core's level, and the Core's own climb takes about 16 and a half days. Its levels also change the shape of the station: it changes at levels 1, 5, 10, 15 and 20, and in between every level lights one more lamp on each module's collar. The number of lit lamps is the level.

- **Level 5** opens the Velkonite Collector, the Orvium Collector, the Resource Storage and the Forgery, which is the supply chain that turns ore into plates.
- **Level 10** adds a bridge and a second Core with six more module seats, and the [Research Centre](https://play.spacecorps.tech/blog/2026-12-05-research-centre/), the Ammo Printer, the Rocket Factory and the Ore Bay. The step into level 10 costs 2,000 Thulium more.
- **Level 15** adds a second bridge and Core 3 with four more seats, for the four Expedition modules. The step into level 15 costs 4,000 Thulium more.

That is exactly what the screenshot shows: Core 2 and Core 3 with their free seats and the unbuilt modules drawn as holograms.

![A close view of the first Core of the SpaceCorps 2027 Skylab: a ringed Core with Orvium Collector, Forgery, Velkonite Collector, Resource Storage and a hangar with a ship waiting on the left](https://play.spacecorps.tech/img/blog/skylab-3.webp)

## How do ore, plates and the supply chain work?

From Core level 5 the Velkonite and Orvium collectors mine ore into the Resource Storage, which keeps a cap of its own for each ore (one day of the collector's output at level 1, four days at level 20). The Forgery forges ore into plates, which Assembly then turns into the best lasers. The Ore Bay, from Core level 10, moves the ore you carry in your inventory into the storage. Ores are also fuel for research: see our [Research Centre article](https://play.spacecorps.tech/blog/2026-12-05-research-centre/). The names of the ores and plates are in the [Resources wiki article](https://play.spacecorps.tech/wiki/06-Items/Resources.md).

## What can the Skylab do on its own?

From Core level 15 the Skylab flies. With an Engine Module, a Defense Module holding lasers, ammunition from your Ammo Printer and a Trophies Bay to keep the loot, it makes expeditions across the universe map: 150 hexagonal cells, 15 columns by 10 rows. It hunts the aliens of the cells it reaches while you are away and brings the loot home. It runs on the server's clock and no player can attack it: only the danger of the cell can hurt it. Every module has a weight in mass units, and the weight of the station and its engines decide how fast it flies.

The wiki spells out an important limit: the map is the Skylab's own layer, not the game's sectors, and nothing on it is flown in real time.

## Does the wipe take my Skylab?

No. The Skylab is never wiped: modules keep their levels, the Resource Storage keeps its ore and the Research Centre keeps its technologies, its tank and a research under way. A trip under way is settled at the wipe, and the Skylab starts the new season at home with a new universe map. The [Wipe Timeline](https://play.spacecorps.tech/wiki/03-Mechanics/Wipe-Timeline.md) lists what carries over.

## How does the Skylab help my ships?

Almost everything that makes your ships better passes through it. The [Ironclad](https://play.spacecorps.tech/blog/2026-12-05-ironclad/) and the [Storm](https://play.spacecorps.tech/blog/2026-12-05-storm/) need research in the Centre; their hull plate slots are researched there too; and the Extra Slots CPUs are made from research. Ten Station missions in Mission Control walk you through the first steps (see [Quests](https://play.spacecorps.tech/wiki/03-Mechanics/Quests.md)).

## Watch it

[SpaceCorps 2027 gameplay video, captured in version 0.4.22](https://spacecorps.tech/blog/media/spacecorps-2027.mp4)

For the game in motion, see the [SpaceCorps 2027 launch post](https://spacecorps.tech/blog/spacecorps-2027.html) and its [short video](https://spacecorps.tech/blog/media/spacecorps-2027.mp4). It was captured in version 0.4.22, so the station there is the earlier one and the video is of the game in flight rather than the Skylab.

## Questions pilots ask

### Does the Skylab work when I am offline?

Yes. Farms and collectors fill their hoppers (72 hours' worth), the Research Centre researches on the server's clock and an expedition continues. Collect when you return.

### What happens if I run out of power?

All farms and collectors stop producing until Solar covers the use again. What they already hold stays, and you can still collect it. The Forgery starts no new batch and the Research Centre starts no new research, though a running one goes on.

### Can other pilots attack my Skylab?

Not on an expedition: no player can attack it, and only the danger of the cell hurts it.

## See it yourself

SpaceCorps 2027 is a cross-platform space MMORPG in Early Access: Windows, macOS and Linux today, with Android and iOS in testing. Download the game, open the Skylab page, build Solar and orbit your station. The [blog index](https://play.spacecorps.tech/blog/) lists more features. Tell us on Discord how far your Core has climbed.

## More from the blog

- [Research Centre: How SpaceCorps Tech Research Works](https://play.spacecorps.tech/blog/2026-12-05-research-centre/)
- [SpaceCorps Achievements: 50 Goals, Rewards and Titles](https://play.spacecorps.tech/blog/2026-12-13-achievements/)
- [SpaceCorps Combat: Damage, Crits and Shields Explained](https://play.spacecorps.tech/blog/2026-12-12-combat/)
- [Wipe Timeline: The 30-Day Season Cycle Explained](https://play.spacecorps.tech/blog/2026-12-11-wipe-timeline/)
- [Ship Designs in SpaceCorps 2027: 13 Conversions](https://play.spacecorps.tech/blog/2026-12-11-ship-designs/)

Play: https://play.spacecorps.tech/ · Discord: https://discord.gg/VjW67tkrTb
