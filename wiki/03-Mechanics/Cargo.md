# Cargo Boxes

Destroyed aliens leave their loot in space as glowing cargo crates. Fly over and pick them up before someone else does.

![Picking up a cargo box: the channel bar fills while the ship stays near](../img/wiki-img/shots/cargo-pickup.jpg)

## What Drops

- **Aliens** drop their loot as one crate where they blew up: the resources and parts listed under each alien's *Loot Drops* (see the [Aliens](/wiki/04-Aliens/Phantasm.md) articles). Credits, Thulium, XP and Honor are still paid the moment you make the kill. An alien whose loot rolls nothing (a Seeker four times in five) leaves no crate. **A group that fought it together gets a crate for each pilot who earned a share** (see [personal crates](#personal-crates)).
- **Company pilots** leave no crate when they are destroyed, whoever or whatever destroys them. See [Company pilots](/wiki/03-Mechanics/Company-Pilots.md).
- **Player ships** leave no wreck and no crate when they are destroyed, whoever or whatever destroys them, and nothing is taken from the pilot's inventory.
- **The black hole** lays crates of **Dark Matter** on the rim of its zone for a N.I.K.E. rocket fired into it (see [The Black Hole](/wiki/03-Mechanics/Black-Hole.md)). They are the one kind of crate that lies inside the hole's ring.
- **The leaders of the [swarms](/wiki/05-Swarms/Swarms.md) (the Tesseract excepted) and the Dormant Pulses** drop a box of their own, with ammo, rockets and resources. It is reserved for the pilot who dealt the most damage to the ship (and that pilot's clan), not for the first to hit it. If the pilot's [group](/wiki/03-Mechanics/Groups.md) has two or more pilots who earned a share, it is split into [personal crates](#personal-crates) instead.
- **A [Clan Warden](/wiki/03-Mechanics/Clans.md#warden-pay-and-loot)** lays no such box: every side that dealt 5% or more of the damage (a group, or a pilot alone) gets its part of the loot in [private boxes](#private-boxes), one for each of its pilots who [earned a share](#personal-crates).
- **The [Tesseract](/wiki/05-Swarms/Tesseract-Swarm.md)** lays no box at its wreck either: every side its kill pays gets its part of the Hull Plates, Reinforced Plates, Power Cores, Ancient Control Units and Dark Matter in [private boxes](#private-boxes), one for each of its pilots who earned a share.
- **[Asteroids](/wiki/03-Mechanics/Asteroid-Mining.md)** leave **chunks** instead of one crate: small nuggets and crystals that hold Credits and Thulium, and a stone that holds ore. The Credits and Thulium are paid when you collect a chunk, not when the asteroid breaks. A chunk is collected like a crate, and it is reserved for the pilot it was laid for: for 30 seconds only he can take it, not his clan mates, and then it is free, as a crate is.

An alien a company pilot finishes drops its loot for the pilot the kill counts for (the one holding its claim, else the pilot of its company fighting it); one a company pilot fought alone drops nothing, since company pilots never collect.

The crate's lights take the colour of the rarest item inside: teal for common loot, then green, blue, purple, pink, gold and orange-red from uncommon to eternal.

## Collecting

- **Left-click** a crate: your ship flies to it and takes it once within reach (200 units). A click on a crate never counts as a move order; any other move order (a click in space, the minimap) calls the pickup off. When a ship or alien is right under the pointer too, the click goes to whichever is nearer the pointer, so a fight passing over a crate keeps its targets.
- **Collecting takes half a second.** Once your ship is in reach and allowed to take the crate, the pickup starts: a bar over your hotbar ("Collecting…") fills and a beam scans the crate. Your ship keeps flying, and the crate is yours when the bar is full. Fly out of reach, or lose the crate to another pilot, and the pickup is called off. Being attacked does not interrupt it, anywhere.
- You do one thing at a time: you cannot collect while you [jump](/wiki/01-General/Spacemap%20Travel.md), and starting a jump gives the pickup up. Asking again for a crate you are already collecting changes nothing.
- Hover a crate to see what's inside, who it's reserved for and, in its last minute, how long it has left.
- Picking a crate up plays a short pickup sound where it was; you hear other pilots' pickups nearby too, more quietly.
- What you collect goes straight to your Hangar inventory, onto your loose stack of that item (never onto equipment or anything in the Transport Cache). A toast tells you what you got; crates collected one after another add up in the same toast.
- What you collect is **Marketable**: you can sell it on the [Auction](/wiki/03-Mechanics/Auction.md#marketable-items).
- After a chunk of an [asteroid](/wiki/03-Mechanics/Asteroid-Mining.md) is yours, your ship goes on by itself to the next chunk within reach that you may take; any move order of yours stops it.
- **A Retriever collects for you.** A docked [Retriever](/wiki/03-Mechanics/Pets.md#the-retriever) P.E.T. takes crates without a click, within a reach of its own (from 255 units for the weakest to 880 for a Legendary of level 20, against the 200 of your own pickup), the nearest first and **one at a time, half a second each**: never faster than a hand. It takes only what you may take yourself: a crate reserved for another pilot waits for its time to end, and another pilot's [private box](#private-boxes) it never touches. It works while you fly outside a safe zone, idle or not, but not while you are cloaked or jumping, so it never ends a cloak. It is not a channel: no bar fills and it never blocks your own pickups or your jumps, and a crate you are collecting by hand is left to you. Of your hand and your Retriever reaching one crate together, exactly one gets it. A pickup by a Retriever plays a small blip of its own instead of the pickup sound.

## Who Gets It

- The pilot paid for the kill, and the members of that pilot's **clan**, have the crate to themselves for **30 seconds**. For an alien that is the pilot holding its claim, the first to hit it (see [Combat](/wiki/03-Mechanics/Combat.md)), whoever finished it. Other pilots see it dimmed and can't take it yet; a ship sent to it waits nearby until the time is up. The chunks of an [asteroid](/wiki/03-Mechanics/Asteroid-Mining.md#the-rules) are the exception: for those 30 seconds only the pilot they were laid for can take them, not his clan mates. The pilots of a group who earned a share each have a crate of their own instead ([personal crates](#personal-crates)).
- After that, **anyone** on the map may take it.
- Only a ship on the crate's map can take it: if you are destroyed, jump or log off on the way (or during the half second the pickup takes), the crate stays for the others.
- If two pilots collect the same crate at once, the one whose pickup finishes first gets it, exactly once; the other is told it is gone.
- A crate nobody takes drifts away after **3 minutes** (it blinks in its last 10 seconds). A map holds at most 64 crates; when a new one would pass that, the oldest goes. The boxes of a [giant excavator](/wiki/03-Mechanics/Giant-Excavator.md) are free for anyone from the moment they lie, last longer than a crate and have a pool of their own, so they never push another crate out. Asteroid chunks have a pool of their own inside the 64: they never push another crate out, and no other crate pushes a chunk out ([the rules](/wiki/03-Mechanics/Asteroid-Mining.md#the-rules)). Dark Matter crates last 4 minutes, and are yours alone for the first minute.

## Personal Crates

When two or more pilots of a [group](/wiki/03-Mechanics/Groups.md) earned a share of an alien or a swarm leader and the group holds the kill, its loot is rolled once, as always, and then **split equally into one crate for each of them**: with three pilots each gets about a third of every amount, whoever dealt more.

- **Who earns a share.** A pilot who dealt at least **3%** of all the damage done to it. In a group where somebody did that, also a mate who **soaked at least 3%** of the damage it dealt to pilots (the tank), or who **gave at least 3%** of the hull and shield restored to the pilots fighting it (the support: a Heal Pod, a healing channel, a group heal, a revive). A tank or a support must also have dealt at least **0.5%** of all the damage done to it: soaking or healing alone earns nothing. A buff that restores nothing does not count. A pilot who was destroyed in the fight keeps the share as long as they are still logged in. A pilot who flew to another map before the kill, without being destroyed, earns no share. If nobody on a side that is paid earned a share, the pilot who is paid takes that side's part of the loot all the same.
- **Each crate is its pilot's alone for 30 seconds**, not his clan's and not his group's: the others see it dimmed, with his name. After 30 seconds anyone on the map may take it, like any crate, and it drifts away after 3 minutes.
- **What is split is never copied.** What does not divide evenly (one plate among three pilots, a unique piece) goes to one of them, drawn with equal chances: a plate rolled once is one plate in all. A pilot whose part comes to nothing gets no crate. The named parts of the [Deep Void](/wiki/03-Mechanics/Deep-Void.md#group-loot) are the exception.
- **A pilot alone**, or the only one of his group who earned a share, gets the one crate for him and his clan, as ever. The Credits, Thulium, XP and Honor are paid as before.
- **They lie in a ring** round the wreck, so you can tell yours. Personal crates have a pool of their own beside the 64 of a map (at most 128), so a group's kill never pushes another crate out.

## Private Boxes

A [Clan Warden](/wiki/03-Mechanics/Clans.md#warden-pay-and-loot)'s loot is not one crate for one pilot: **every side that dealt at least 5% of the damage gets its part in private crates** ([the details](/wiki/03-Mechanics/Clans.md#warden-pay-and-loot)): a side is a group or a pilot alone, its part of the loot follows its damage, and a group splits its part equally among the mates who earned a share. The [Tesseract](/wiki/05-Swarms/Tesseract-Swarm.md)'s loot works the same way. The loot of the kill is rolled once and cut between the pilots, so no item is ever in two boxes (see [personal crates](#personal-crates)). The named parts of the [Deep Void](/wiki/03-Mechanics/Deep-Void.md#group-loot) are given in full to every pilot who earned a share, in private boxes too; only a lone earner's may lie in the alien's ordinary crate instead.

- **Only you see it, and only you can take it.** Your clan and your group do not see it and cannot take it; to everyone else it is simply not there. It shows on your screen with a thin ring under it.
- **It lies for 10 minutes** from the kill, and the whole time it is yours: there is no 30-second wait. Then it drifts away like any crate. The Game Log tells you your share of the loot when the Warden or the Tesseract falls.
- **It does not push other crates out.** Private boxes have a pool of their own beside the 64 of a map (at most 32), so a Warden's kill never takes the place of another crate, and a full map never costs you your box.
- Collecting is the same as for any crate ([above](#collecting)): your ship flies to it and the pickup takes half a second. Your Retriever takes your private boxes too, and nobody else's.

## Boosters

- **Loot Luck Booster** (and the Luck Boost permanent buff, and the Luck of your docked [P.E.T.s](/wiki/03-Mechanics/Pets.md)) raise the chance of each loot entry when the killer makes the kill. Your [Instinct](/wiki/03-Mechanics/Pilot-Skills.md#the-stats) skill adds to that chance too, on top of the booster's.
- **Resource Magnet Booster** adds **25%** to the resources in every crate you collect, by hand or with a Retriever, whoever made the kill. Dark Matter is the exception: the Magnet adds nothing to it. Only your own Antimatter skill adds Dark Matter (up to +75% at level 100); without it, five N.I.K.E.s are ten Dark Matter.
