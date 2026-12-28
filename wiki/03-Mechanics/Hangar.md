# The Hangar in Flight

You don't have to return to base to change your ship. From inside a safe zone you can open the **Hangar** window (the warehouse button in the top-left toolbar) and change what is fitted, swap to the other configuration or fly another ship you own, without leaving the game. The window is the Hangar page of the station, the same slots, stats and inventory, in a window over the game. See [Inventory & Equipment](/wiki/03-Mechanics/Inventory.md) for how items fit.

![The Hangar window in flight, opened at the station on its Drones view: the drones, the list of drone formations and the inventory](../img/wiki-img/shots/hangar-window.jpg)

## When It Is Open

A change is allowed only while all of these are true:

- **A safe zone protects you.** Every home base's station and every portal has a protective ring (see [Combat](/wiki/03-Mechanics/Combat.md)); the Mission Control station of a border sector has none. Inside it you're protected once 5 seconds have passed since you were hit and 15 since you fired.
- **You have been out of combat** for a few more seconds: **10** by default. It matters when you arrive protected at once, through a portal, with a fight behind you.
- You are not cloaked, not inside your own EMP's window and not near the [black hole](/wiki/03-Mechanics/Black-Hole.md), and you have no rocket of yours still in the air.

Repairs going on don't stop you. Anywhere else the Hangar window still opens, but it is read-only. An amber banner says why, and counts the seconds down when it is a wait ("You were in combat a moment ago. Wait 6 s to change your ship."). The server enforces it too, so nothing can change a ship in the field.

## What You Can Change

- **Equip and unequip anything**, in every kind of slot: lasers, generators (shields, engines, Adaptive Cores), rocket launchers, extras, ability slots, drone slots and hull plate slots, and the amps, cells and thrusters fitted into them. Drag items onto slots, or click them, exactly as in the station. Your ship follows at once: stats, lasers, abilities and the hotbar.
- **Unequip all.** The **Unequip all** button at the very bottom of the Hangar's left column (in the station it stands far from the **Play** button on purpose, so that a click aimed at Play cannot empty your ship) empties the configuration shown in the **Spaceship** view in one go: the lasers, shields, engines, Adaptive Cores, rocket launchers, extras and ability slots **and the lasers and shields in your drones' slots**, with the amps, cells and thrusters fitted into them. Everything goes back to your inventory, all of it or none. Your **drones stay yours** (a drone is never fitted to a ship, so there is nothing to take off it) and the **drone formation** you wear stays on. The other configuration is not touched. In flight it follows the rules of any change: from a safe zone, out of combat. The **Drones** view has a button of its own that empties the drones' slots only.
- **Either configuration.** You can prepare Config 2 while flying Config 1, then swap with the Switch Config key. A **Fly config** button in the Hangar does the same swap.
- **Any ship.** Set another ship active and you fly it from where you are. Your ship's model changes in front of everyone nearby.
- **A new shield, engine or Adaptive Core starts empty**, as in the station: its configuration's shield charge is empty until it recharges.
- **Drone formations.** The Drones view lists the formations you own under your drones. They are not fitted: in flight you drag one from the hotbar's Formations list onto a slot, and that slot's click or key wears it, with the same 2-second wait as anywhere, a safe zone included ([Drone Formations](/wiki/03-Mechanics/Formations.md)).
- **Rocket launchers.** The **Rocket launchers** card of the Spaceship view has one slot on every ship, two on the Protosaur and the Ironclads. A Rocket Launcher II to V works only while it is in one: drag it onto the slot or click it. An empty slot fires as the built-in RL1, and each configuration has its own slots ([Rockets](/wiki/06-Items/Rockets.md#firing)).
- **Extras.** The four regular ships, the Protos, Kitefin, Ostirion and Nomad (the ones you start with or buy), have 2 extra slots in each configuration; the four ships you craft in Assembly, the Paragon, Ironclad, Wraith and Storm, have 3. The Extra Slots CPUs of your Skylab add 3, 5 or 7 on top: 5, 7 or 9 on the regular ships and 6, 8 or 10 on the crafted ones ([Extras](/wiki/06-Items/Extras.md#extra-slots-cpus)). When 0.4.10 came, a third extra on a regular ship was unequipped into your inventory: nothing was deleted, and you got one chat message.
- **Hull plates.** Every ship has hull plate slots for [Hull Plating](/wiki/06-Items/Hull-Plating.md#hull-plate-slots): the Shop's four ships have 3, open from the start, and the ships you craft have more, each locked until you research it in the Skylab. A plate you fit or take off keeps your share of hull, and it stays on when you swap configuration.
- **Looks.** The **Look** section of the Spaceship view, after the hull plates, and the **Drone livery** box of the Drones view open the **Wardrobe**, where skins, auras and exhausts are tried on your turning ship before you wear them. Where gear can change, a look can too ([Cosmetics](/wiki/06-Items/Cosmetics.md)).
- **P.E.T.s.** The **P.E.T.** view holds the Cradle, where a Cluster Chunk and an Orvium Reinforced Plate become a P.E.T., the P.E.T. Station (its places, where it is fitted and whether it is ON) and the crossbreeding. In flight the Cradle works (assemble, collect, crossbreed and let go), but docking and undocking need your ship landed at a station ([P.E.T.s](/wiki/03-Mechanics/Pets.md)).

Selling is not part of the window: the gavel that opens the [Auction](/wiki/03-Mechanics/Auction.md) belongs to the Hangar of the station, and the Auction itself is a page of the station.

The Library's **Builds** page can import what is fitted on one of your ships, in either configuration, as a build you can edit, price, save on your account and share ([Builds](/wiki/01-General/Recipe-Book.md#import)).

## Changing Ship

The ship you switch to has **the hull and shields it had** when you last flew it, exactly as if you had started a flight with it. The ring doesn't repair, so changing ship never heals you: the ship you leave keeps the damage it has, and comes back with it. A wrecked ship can't be flown until you revive it, which is free and brings it back with at most 10,000 hull and no shield, as a respawn does.

What is yours stays yours: your ammo, your rockets and their timer, your ability cooldowns, your boosters, your XP and your Slave Drones. What belonged to the ship ends: a running Shield Surge or Afterburner, repairs, your target lock, your attack and the course you were flying. Fittings stay on the ship they are fitted to.

## Loadouts

The **Loadouts** bar under the ship board of the Hangar page saves the ship you look at, with everything fitted to it, and puts a saved one back in one step. In the window it follows the rules of this page: a safe zone and some seconds out of combat, and a sheet shows what will change before anything does. The items of a Loadout are locked ([Loadouts](/wiki/03-Mechanics/Loadouts.md)). In an [Arena](/wiki/03-Mechanics/Arena.md) match your setup is copied when the match opens.

## The wipe and your ships

The wipe keeps **every ship you own**, with a full hull and empty shields. Which ship keeps what is fitted to it is decided by the [Transport Cache](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-).

The one ship you lock in the Cache keeps its gear and, after the wipe, becomes your active ship; with none locked, your active ship keeps its gear. A locked ship is marked with a lock in the Hangar and can't be fitted, unfitted, converted or flown while it is locked; you can unlock it in the Transport Cache before the wipe. From season day 26 every ship card says whether the ship keeps its gear at the wipe or is stripped.

## Requests From Other Tools

The Hangar changes only from a safe zone on the server too: fitting, unfitting, deleting an item, reviving a ship or setting the active ship while you fly answers "You can only change your ship in a safe zone." The configuration swap is the exception, and works anywhere (once every 5 seconds).
