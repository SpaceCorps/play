# Active Ship Abilities

Abilities are the buttons you press in the heat of a fight: a shield that comes back, a burst of speed to get out of range, a repair when your hull is nearly gone. They come from the **shield, engine or Repair Drone** you fit into your ship's **Ability Slots**, and the better that item, the better the ability. They are made for the moment you need them, not for pressing on every cooldown: each one takes ten to fifteen seconds and then rests for a minute and a half to two minutes. A few [ship designs](/wiki/03-Mechanics/Ship-Designs.md) have one more, of their own: see [Ship abilities](#ship-abilities).

A new pilot starts with one: the **Repair Drone I** of the starter kit is already fitted in the Protos' ability slot, so the Emergency Repair button (`E` by default) is there from the first minute. A second Repair Drone I from the kit sits in an extra slot: that one mends the hull slowly by itself and is not an ability (see [Extras](/wiki/06-Items/Extras.md#repair-drones)).

![The Afterburner](../img/wiki-img/shots/afterburner.jpg)
![Emergency Repair: repair drones beam the hull](../img/wiki-img/shots/emergency-repair.jpg)
![Shield Surge: a bubble of shield around the ship and its drones](../img/wiki-img/shots/surge.jpg)

## Ability slots

Every ship has a fixed number of Ability Slots in the Hangar:

- **Protos** (starter): 1 slot
- **Kitefin**: 1 slot
- **Ostirion**: 2 slots
- **Nomad**: 2 slots
- **Paragon**: 3 slots
- **Storm**: 3 slots
- **Ironclad**: 4 slots
- **Wraith**: 3 slots

An ability slot takes a **Shield Core**, an **Engine** or a **Repair Drone**, and each makes its own ability. Drag the item onto the slot. Configuration 1 and configuration 2 have their own slots. In the Hangar a click on a shield, an engine or a Repair Drone puts it in its usual slot, and in the first free ability slot when its usual slots (the generator slots, or the extras for a Repair Drone) are all taken.

- **Shield Cells and Thrusters do not fit an ability slot.** They are modules of shields, engines and Adaptive Cores.
- **An item in an ability slot adds nothing else.** It gives no shield capacity, recharge, absorbance or speed, and none of a shield's slowdown. The same Heavy Shield Core either sits in a generator slot for its shield at every moment, or in an ability slot for its Surge. You choose.
- A shield or engine that holds cells or thrusters gives them back to your inventory when you drag it onto an ability slot.
- A Repair Drone in an ability slot makes Emergency Repair and does not repair the hull by itself. The slow drone (**REP**) needs a Repair Drone in an extra slot.

## Several modules of one kind

You may fit **several shields, engines or Repair Drones** into the ability slots of one configuration. They are still one ability, one button and one cooldown, but a stronger one:

- **The worst-ranked module sets the base.** Its rank gives the strength and the cooldown. A Heavy Shield Core next to a Light Shield Core behaves as two Rank I modules: a better second module buys the bonus and never a better strength or a shorter cooldown.
- **Every other module adds 50% of the base**, added up, not multiplied. Engines make the Afterburner **last longer**: 15 s, 22.5 s with two engines, 30 s with three, 37.5 s with four (the speed bonus and the cooldown do not change). Shields make the Shield Surge **restore more**, and Repair Drones make Emergency Repair **heal more**, in the same ten seconds: 100%, 150%, 200% and 250% of the total for one, two, three and four modules.
- **The extra modules cost slots.** A ship with three ability slots can have three of one kind, or one of each, or two and one; the Ironclad, with four, can have four of one kind, or two of one kind and one of each of the other two. A Protos or a Kitefin has a single slot and cannot stack; an Ostirion or a Nomad can have two of one kind.
- Equal ranks are simply that rank. Of two modules of one rank the one with the weaker enchant sets the base.

## The three abilities

### Shield Surge (shields), key `Q` (by default) {#shield-surge-shields-key-q}

For ten seconds your ship's shield is **repaired**: the Surge restores a share of your max shield evenly, up to the max and never over it. It is not a barrier and does not change how hits are split; it puts shield back, and what it put back stays. It does not stop when you are hit (the ordinary recharge waits 15 seconds after a hit; the Surge does not). A ship with a full shield gets little from it, so press it when the shield is going. The total is never less than 60% of the core's own capacity, so a ship with little shield still gets a real repair (up to its max).

- Refused inside a safe zone's protection, and on a ship with no shield at all, so a misclick doesn't burn it.
- Piercing rockets still partly bypass the shields, as they always did.

### Afterburner (engines), key `W` (by default) {#afterburner-engines-key-w}

Your final speed is multiplied by the rank's bonus for its duration. It does not change turning, targeting or damage taken: it turns time into distance. Use it to leave a fight, to reach a station or gate ring, or to close in on a target that runs. It works anywhere, safe zones included. More engines make it last longer, not faster.

### Emergency Repair (Repair Drones), key `E` (by default) {#emergency-repair-repair-drones-key-e}

Heals a share of your **max hull evenly over ten seconds**, never above the max. Hits do not interrupt it: it is an emergency ability, and it works under fire, in the black hole's radiation, under a cloak and inside an EMP window. It ends when the time is up or when your ship is destroyed. It does not touch your shield, does not count as a hit, and leaves the slow REP repair as it was. Refused at full hull.

## Ship abilities

Ten of the fourteen [ship designs](/wiki/03-Mechanics/Ship-Designs.md) come with an ability that belongs to the design, not to an item. It takes **no ability slot** and needs nothing fitted: it is there as long as you fly the design. It has a button of its own, the fourth in the hotbar's column, and its key is `F` (by default) (you can change it in the settings). It has its own cooldown, kept like the others: swapping configuration, jumping and logging out do not reset it, and a ship that is destroyed starts the next flight with every ability ready.

| Ability | Design | What it does | Lasts | Cooldown |
| :--- | :--- | :--- | ---: | ---: |
| **Blink** | Storm NOTSUM, Ironclad TITANIC, Protosaur | Speed 2,500 toward your move order | 1 s | 120 s |
| **Chameleon** | Storm RECON, Protosaur | Invisible to every other pilot, the minimap too | until it breaks | 60 s |
| **Target** | Storm RECON | A selected enemy ship within your laser range takes 20% more damage | 5 s | 60 s |
| **Slow** | Storm RECON | A selected enemy ship within your laser range flies 60% slower | 4 s | 60 s |
| **Focus Fire** | Ironclad DUMA | Enemy ships within 1,000 units are forced to attack you | 5 s | 60 s |
| **Venom** | Wraith RAPTOR | 125,000 damage straight to a target's hull | 30 s | 120 s |
| **Diminisher** | Wraith BILLY | You take 75% less damage and deal 25% less | 25 s | 120 s |
| **Heal Pod** | Storm BRATAN, Wraith MENATI | A pod heals friendly ships within 600 units 20,000 + 2% of their max hull a second | 5 s | 120 s |
| **Shield Buff** | Wraith ATARAXIS | Your shield capacity doubles and regenerates 2% of its maximum a second | 10 s | 120 s |
| **Heal Pod** | Miyuki (I–V) | The same pod, but it stays longer; from Miyuki III it heals 30,000 + 3% of their max hull a second | 7.5 s | 120 s |
| **Channel Heal** | Miyuki (II–V) | Links you to a ship you selected within 1,200 units: it gets 50,000 hull a second and you get 10,000 (75,000 for it from Miyuki IV) | 5 s | 120 s (100 s from Miyuki IV) |
| **Channel Shield** | Miyuki (III-V) | Links you to a ship you selected within 1,200 units: it gets 150,000 shield a second and you get 30,000, and each of the two ships also gets 3% (Miyuki III), 4% (IV) or 5% (V) of its own maximum shield a second | 5 s | 120 s (80 s from Miyuki V) |
| **Revive** | Miyuki (I–V) | Brings back the broken-down ship of a friend within 600 units: stay within reach for 10 seconds and it returns where it was destroyed with 30% of its hull and no shield | 10 s | 120 s |

- **Blink.** For 1 second your speed is 2,500, toward your move order. You stop where the order ends, and the edge of the map stops you. Then it rests for 120 seconds.
- **Chameleon.** You vanish: no other pilot sees you, on the map or on the minimap, and nobody can lock you. Your own company still sees you, as a ghost. An EMP cannot break it. It ends when you take any damage, fire a laser volley, launch a rocket, use Target or Slow or collect a box, or when you press the button again, and its 60 seconds start when it ends, however it ends. A safe zone does not end it, and neither does a portal jump: the cloak goes through the gate with you. You cannot start it within 10 seconds of a shot or a hit, or inside a safe zone's ring, and not while a Cloaking CPU is on. When your own attack ends it, you get an **Ambush** for 3 seconds: 25% more damage and 25% more speed. The Stealth pilot skill shortens its wait, as it does the Cloaking CPU's.
- **Target.** Lock or select an enemy ship within your laser range and press: for 5 seconds it takes 20% more damage from everyone, the Marking Rocket's effect, and the ships around see the mark. It works on pilots of other companies and on aliens, not on your group or company, not on a ship a safe zone protects, and not where a laser lock is refused (the Peace Protocol, a sector without PvP); it is refused inside a safe zone. It counts as an attack: it ends your cloak, so a Chameleon that Targets gets its Ambush. Then it rests for 60 seconds.
- **Slow.** The same, for 4 seconds: the ship's speed is cut by 60%, the Freeze Rocket's effect, and it rests for 60 seconds.
- **Focus Fire.** For 5 seconds every enemy pilot and alien within 1,000 units is forced to attack you: a pilot's lock is set on you and cannot be changed, an alien turns on you. Pilots of your group and company, ships inside a safe zone's protection and cloaked ships are left alone, and it is refused inside a safe zone or with no enemy in range. They can still fly where they like.
- **Venom.** Lock a target within your laser range and press: 125,000 damage goes straight to its hull over 30 seconds, evenly, and its shield takes no share. It works on pilots of other companies and on aliens alike, not on your group or company, not on a ship a safe zone protects, and not where a laser lock is refused (the Peace Protocol, a sector without PvP). A ship carries one Venom at a time. Every tick counts as a hit, so the target cannot hide in a safe zone until it ends. Repair, a Heal Pod and a Diminisher on the target cut it, it ends when the target or you die, and the kill and its points are yours.
- **Diminisher.** For 25 seconds every hit you take is cut to a quarter before your shield takes its share, so shield and hull both lose a quarter, and every hit you deal is cut to three quarters: lasers, direct rockets and blasts. A second press does nothing while it runs.
- **Heal Pod.** A pod drops where you are and stays for 5 seconds. It heals every friendly ship within 600 units by 20,000 plus 2% of that ship's maximum hull a second: you, your group and your company, nobody else, and never above the maximum. The heal arrives a little with every server tick, not once a second, so a ship gets it for exactly as long as it stays in reach. Nothing can lock the pod or shoot it, and it goes on healing if you die. The Miyuki's pod stays 7.5 seconds; from Miyuki III it heals 30,000 plus 3% a second. Every part of a second that Tactics adds to a pod heals too.
- **Shield Buff.** For 10 seconds your shield capacity is doubled, with the shield you hold doubled too, and the shield regenerates 2% of the doubled maximum each second. When it ends the capacity goes back and the shield goes with it, keeping its share, so the buff never heals you: it is room to be hit in. It is refused on a ship with no shield.
- **Channel Heal.** Select a ship within 1,200 units and press (a friend, or an enemy pilot or alien too: the link heals whoever it joins, so choose well; the boss of a dungeon or of a solo gate cannot be linked): a link joins you to it for 5 seconds. It heals that ship by 50,000 hull a second and you by 10,000, both at the same time and never above the maximum. It pays with every server tick, not once a second: a link that Tactics stretches, or one that breaks early, has healed for exactly as long as it stood. From Miyuki IV the other ship gets 75,000 and the wait is 100 seconds; your own 10,000 stays. Your Healing makes both heals stronger, and a heal of an enemy gives you no Healing XP. The link ends when its time is up, when either ship is destroyed or leaves the map, when you are more than 1,200 units apart, or when an EMP hits either ship; what was healed stays.
- **Channel Shield.** The same link with shield: 150,000 shield a second to the other ship and 30,000 to you, for 5 seconds, and on top of that each of the two ships gets back a share of its own maximum shield a second: 3% on Miyuki III, 4% on IV and 5% on V, so a Miyuki V link of 5 seconds restores 25% of each maximum in all besides the points. Points and share arrive with every server tick, as the Channel Heal's hull does. Never above the maximum shield. On Miyuki V it rests 80 seconds instead of 120. Your Healing makes its points and its share stronger too, and it ends in the same ways.
- **Revive.** When a pilot of your group or company is destroyed, his ship stays on the map as a broken-down ship for 30 seconds: you see it with his name and the seconds left, nobody else does, and nothing can shoot it or lock it. Click it to choose it (press with none chosen and the nearest one is taken) and press the Revive within 600 units, then stay within that reach for 10 seconds. A hit on you, an EMP, flying out of reach, your own destruction or the 30 seconds running out breaks it; a broken Revive rests only 3 seconds. When it completes, the pilot is back where he died, with 30% of his hull, no shield and the protection of a respawn, and the Revive rests 120 seconds from that moment. It pays no experience and no honor, your Healing does not touch it, and a pilot who chooses a respawn gives it up. It works on every map but a solo gate: in a clan dungeon the pilot is back inside the run without a rejoin being counted, and on the [Deep Void](/wiki/03-Mechanics/Deep-Void.md) he stays where he died and nobody pays the crossing again (a pilot nobody revives goes to his base, as before). It works only for a pilot whose game is up to date.

The **Miyuki** is a support ship, not a design, and carries up to four of these: her Heal Pod on `F` (by default), a Channel Heal from level II on `D`, a Channel Shield from level III on `S` and, on every level, the Revive, always her last button: it is on `D` on level I, on `S` on level II and from level III on the minus key `-`. The buttons of the second and the ones after it stand in a column of their own to the left of the first, each with its own cooldown. A link needs the ship selected when you press; the game picks none for you. The **Storm RECON** carries three: its Chameleon on `F`, and Target and Slow in the column of their own, which need an enemy ship selected or locked.

An **EMP** that goes off near you jams the button for 5 seconds: a press is refused and no cooldown starts. An ability that is already running goes on, and a Chameleon stays hidden. The other pilots see these abilities too: a streak behind a Blink, a red ring and lines to the ships a Focus Fire forces, a Chameleon only as a ghost to its own company. An EMP that hits you or the ship you are linked to also breaks a link.

## Ranks

The strength of an ability is a **share of your own ship's number** (max shield, speed, max hull), so it grows with the ship. The rank comes from the item: a better model gives a better ability. An enchanted item adds its enchant bonus to the strength, at most 15%. The table is for one module; the stack is below it.

<!-- abilities:begin -->
<!-- Generated from server/Resources/AbilityConfig.json and the items' stats by scripts/abilities-wiki.sh: don't edit by hand. -->

| Ability | Rank | Item | Strength (one module) | Lasts | Cooldown | Flux | Up |
| :--- | :---: | :--- | :--- | --: | --: | --: | --: |
| **Shield Surge** | I | Light Shield Core | restores 18% of your max shield | 10 s | 120 s | 38 | 8.3% |
| **Shield Surge** | II | Basic Shield Core | restores 36% of your max shield | 10 s | 105 s | 38 | 9.5% |
| **Shield Surge** | III | Heavy Shield Core, Void Aegis Core | restores 60% of your max shield | 10 s | 90 s | 38 | 11.1% |
| **Afterburner** | I | Engine I | +20% speed | 15 s | 120 s | 28 | 12.5% |
| **Afterburner** | II | Engine II | +30% speed | 15 s | 105 s | 28 | 14.3% |
| **Afterburner** | III | Engine III | +40% speed | 15 s | 90 s | 28 | 16.7% |
| **Afterburner** | IV | Engine IV | +50% speed | 15 s | 90 s | 28 | 16.7% |
| **Emergency Repair** | I | Repair Drone I | heals 12% of your max hull | 10 s | 120 s | 38 | 8.3% |
| **Emergency Repair** | II | Repair Drone II | heals 15% of your max hull | 10 s | 105 s | 38 | 9.5% |
| **Emergency Repair** | III | Repair Drone III | heals 19.2% of your max hull | 10 s | 90 s | 38 | 11.1% |
| **Emergency Repair** | IV | Repair Drone IV | heals 24% of your max hull | 10 s | 75 s | 38 | 13.3% |
| **Emergency Repair** | V | Repair Drone V | heals 28.8% of your max hull | 10 s | 60 s | 38 | 16.7% |

Several modules of a kind in one configuration: the worst-ranked sets the strength and the cooldown above, and every other one adds 50% of it.

| Modules of a kind | Afterburner lasts | Shield Surge restores | Emergency Repair heals |
| :---: | --: | --: | --: |
| 1 | 15 s | 100% | 100% |
| 2 | 22.5 s | 150% | 150% |
| 3 | 30 s | 200% | 200% |
| 4 | 37.5 s | 250% | 250% |

<!-- abilities:end -->

The Engine II and the rank III shields and engines (the Heavy Shield Core, Engine III) are not sold: you make them in [Assembly](/wiki/06-Items/Overview.md#upgrading-modules) from an Engine I, a Basic Shield Core and an Engine II, with Thulium, drops and plates (4 Velkonite Reinforced Plates for the Engine II, 4 Dark Matter Plates and an Ancient Control Unit for the others: [Dark Matter and Dark Matter Plates](/wiki/03-Mechanics/Dark-Matter.md)). Emergency Repair has a fourth rank, the Repair Drone IV.

## Cooldowns and limits

- **The cooldown starts when you press** the ability and includes its duration. So a 10-second Surge on a 90-second cooldown is up 11% of the time at most, and unavailable for 80 seconds after it ends. Several modules do not shorten it (it is the worst-ranked module's); even three Afterburners are up at most 33% of the time.
- **Cooldowns belong to you, not to the item.** Swapping configuration, changing the item, jumping to another sector and logging out do not reset them. A ship that is destroyed starts the next flight with every ability ready.
- **Each ability has its own cooldown.** Using one does not lock the others.
- **A running effect keeps the numbers it started with.** Unfitting the item or swapping configuration does not change or end it. A jump or a reconnect does not end it either; logging out does, and its cooldown stays.
- Other pilots see your abilities' timers on the map, as they always did: a spent Surge tells them the next minutes are open.

## Pilot skills

Four of your [Pilot Skills](/wiki/03-Mechanics/Pilot-Skills.md) change how abilities run, the `F` (by default) ability of your ship's design included:

- **Reflex** makes cooldowns run out sooner, a little more with every level. A cooldown still starts when you press and includes the ability's duration.
- **Tactics** makes an ability last longer. A Shield Surge or an Emergency Repair gives the same points a second over the longer time, so it puts back more in all, and an Afterburner runs longer. The cooldown does not grow with it, so the wait after the ability ends gets shorter.
- **Sabotage** strengthens poisons, such as the Venom of a Wraith RAPTOR, in damage and in duration, on top of Tactics.
- **Healing** makes the heals of your own gear stronger: an Emergency Repair, a Repair Drone in an extra slot (REP) and every heal of the Heal Pod you drop (a pod keeps the Healing you had when you dropped it). It multiplies with Tactics, which makes an Emergency Repair and a Heal Pod last longer (a Heal Pod stays up to a fifth longer and heals for all of that time): with both at level 100, an Emergency Repair or a Heal Pod heals 56% more in all. The Support Rocket always heals the same fixed amount. A Channel Heal or a Channel Shield you open works on both ships by that factor (a Channel Shield's share of the maximum shield too). On the Miyuki, Healing also shortens the wait of the Heal Pod, the Channel Heal and the Channel Shield: 10% less at level 100, in a straight line from level 1. The Heal Pod of any other ship keeps its whole wait.

The figures of each level are in the table of [Pilot Skills](/wiki/03-Mechanics/Pilot-Skills.md#the-stats).

## Keys and buttons

By default: `Q` Shield Surge, `W` Afterburner, `E` Emergency Repair and `F` the ability of your ship's design; a Miyuki adds `D` Channel Heal, `S` Channel Shield and, last, the Revive (on `D` or `S` while she has fewer buttons, and from level III on the minus key `-`; all configurable in the settings). Each button appears beside the hotbar only when your configuration has that ability (the buttons of your ship's own abilities, when the ship you fly has them), so a new pilot's `E` is there from the first minute. The ring around its icon tells where the ability is: whole in the ability's colour when it is ready, draining with the seconds left while it runs (the Emergency Repair too, now that it heals over ten seconds), and filling up again while it recharges, with the seconds left in the middle. A stack of several modules wears its mark (`x2`, `x3`) in the button's corner. The Emergency Repair button is dimmed while your hull is full, and the Shield Surge button on a ship with no shield at all. Hover a button for the numbers on your ship, the stack counted (for example *Afterburner II x2: +30% speed for 22.5 s*), and, while a Surge or a repair runs, how much it gives a second and how much is still to come.

## In the Hangar

Drag a shield, an engine or a Repair Drone onto an ability slot, or right-click it in your inventory to put it in the first free one. A second and a third of the same kind go into the next free slots and stack. The name and rank of the ability sit under each filled slot, with the stack mark and the numbers of all its modules together (*Afterburner II x2*, *x2 · 22.5 s*; for one Repair Drone II on a Wraith *+81,000 hull*), and hovering a slot shows what it is worth on your ship, the stack counted, and which module of the stack sets the rank. Every module of a kind shows the same ability, because they are one. Hovering the item anywhere else shows the ability with the shares of your own ship and one sentence on what a further module adds.

## What everyone sees

A Shield Surge is a bubble around the ship for as long as it runs, that flickers for its last two seconds and closes in when it ends. The shield bars (yours in the Ship window, and a target's in the Target window) simply fill as the Surge puts shield back, and the bar pulses lightly while there is room for it. An Afterburner burns the engines hotter for as long as it runs, 15, 22.5, 30 or 37.5 seconds, and sends a ring out from the ship when it starts, wider for a stack. An Emergency Repair sends out a green pulse when it starts, then for its ten seconds wraps the hull in a soft green glow with a few plus signs rising off it, floats the hull it heals each second over your own ship, and ends with a last flash. While it runs, small repair drones circle the ship and mend it: one for a Repair Drone I, two for a II, three for a III or IV, and one more for each further Repair Drone in a stack (never more than three). They leave the hull, aim soft green beams at plates of it, send pulses along the beams from tier II on, and fly back to dock when the ten seconds are over; a Shield Surge has up to two blue ones inside its bubble. Every pilot on the map sees all three abilities, the drones too (smaller on another pilot's ship, and fewer on the lower graphics settings, where Low shows beams and glows without drone models, and a beam a little wider for each rank of the drone), so a spent Surge is a signal to the enemy as much as to you. The drones make three quiet sounds of their own, far under the repair's bell: a soft blip as they leave the hull, one as they dock and a faint tone under their beams while they work (a Surge's drones a little higher); you hear them from ships on your screen, at most a few at once, and the Sound Effects volume turns them down. With *Reduce Motion* on, the glow stays steady, the plus signs are left out, the last flash is a fade, and the drones stay parked beside the ship with a steady beam (the sounds stay). A Repair Drone in an extra slot (REP) draws its drones too, for as long as it mends the hull: one for a Repair Drone I, two for a II, three for a III or IV, circling the ship and beaming it, and every pilot on the map sees them. They fly back to dock when the repair stops. Switching it on with REP also plays a soft repair pulse, the Emergency Repair's a little lower and quieter, and like an Emergency Repair it floats the hull it heals each second over your own ship.

## What changed

Before the 0.4.3 update the ability slots took Shield Cells (Shield Regen) and Thrusters (Speed Boost). Shield Cells and Thrusters that sat in ability slots went back to your inventory when the game updated, and you keep them: they are still modules of shields, engines and Adaptive Cores. Since then the Shield Surge no longer gives an overshield barrier but repairs your shield over ten seconds, Emergency Repair heals over ten seconds instead of at once, and you can fit several modules of a kind for a longer Afterburner, a bigger Surge or a bigger repair. Since the 0.5.0 update the Afterburner gives +20%, +30% and +40% speed for 15 seconds (ranks I, II and III), where it gave +30%, +45% and +60% for 10 seconds: the same distance gained, spread over more time. The cooldowns did not change, and a stack of engines now lasts 22.5 seconds with two and 30 with three.
