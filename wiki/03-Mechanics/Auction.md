# Auction

The Auction is the pilots' market and the game's own hourly lots, on one page of the station menu. In flight it opens in a window: the **Auction** button (a gavel) in the toolbar at the top left shows the same page over the game, and the window's place and size are remembered. It works as it does at the station, except that ammo, rockets and EMP Charges are counted in flight, so you list them from the station (the sell sheet shows them locked, with the reason); you can buy and bid from anywhere. It has five sections. **Market** is what other pilots have for sale and, after all their listings, the flying trader's stock: every kind the Auction lists, at many times the Shop's price, as rows marked with his name in gold, an **NPC** badge and an infinity sign; the items the Shop does not sell cost so much that buying them from him is a last resort, and the rare resources that crafts use a thousand times more again ([Davidski](/wiki/03-Mechanics/Davidski.md)). **Buy orders** is what pilots have asked to buy, and where you place orders of your own ([Buy orders](#buy-orders)). **Lots** are the game's own offers, three every hour. **My listings** is what you have for sale yourself. **History** is your sales, your purchases and the lots you won, and how your trading did.

![The hourly Lots: the ammo, rockets and EMP Charges the Auction puts up every hour, for Credits](../img/wiki-img/shots/auction-lots.jpg)
![A listing picked in the Auction: the lots to buy, the price and what it leaves of your daily limit; Davidski's stock is in the list as rows marked NPC](../img/wiki-img/shots/auction-market.jpg)
![My listings: the open ones with their time left, and what was sold or cancelled recently](../img/wiki-img/shots/auction-mine.jpg)
![The sell sheet: the item, the lot size, the currency, the price with its Minimum, Quick and Fair chips, the time and the fees](../img/wiki-img/shots/auction-sell.jpg)
![The Auction in flight: its page opens in a window over the game, from the gavel button of the toolbar](../img/wiki-img/shots/auction-window.jpg)

<!-- market-glance:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

- You need **level 5** to use the Auction: to list, to buy and to bid.
- A listing is priced per lot, in whole Credits or whole Thulium (not both), and never under the kind's least price. There is **no highest price**.
- A price in Thulium is at least the least price in Credits divided by 1,000, rounded up, and only for kinds whose least price comes to 1 Thulium or more. That is all the rate does: **1 Thulium = 1,000 Credits is a rule for the least price, not an exchange rate.** Nothing is swapped, no worth is shown, and Credits and Thulium are never added together.
- 120 kinds can be listed, and 119 of them can also be priced in Thulium.
- A listing runs for 168 / 336 / 504 hours, as you choose: the choice is the same at every level.
- The **deposit** is 0.25% of the price for every 24 hours the listing runs, at least 50 Credits or 1 Thulium. You pay it when you list; it is never returned, not even if you cancel.
- From level 10 the deposit is 0.4%.
- Your first 10 listings of each UTC day pay no deposit at all, at any time and price. A listing you cancel still counts as made. The tax of a sale is the same for every listing.
- The **tax** is 5% of the price. It is taken out of what the seller receives when the listing sells.
- The deposit and the tax are burned: they go to nobody.
- From season day 28 until the wipe there is no deposit and no tax.
- From season day 30 the Auction is closed until the new season starts: nothing can be listed, bought or bid on. You can still cancel your listings.
- Each currency has its own limit on what you can sell and on what you can buy in 24 hours (the level table below). Lot wins do not count.
- Between two pilots, one buying from the other, at most 32,000,000 Credits or 160,000 Thulium pass in 24 hours.

<!-- market-glance:end -->

## Marketable items

Only items you **earned** can be sold. Everything you earn carries a small tag, **Marketable**, in the [Hangar](/wiki/03-Mechanics/Inventory.md#marketable-items): what you pick up in space (alien, swarm, Warden and black hole drops: [Cargo Boxes](/wiki/03-Mechanics/Cargo.md)), what a mission pays ([Quests](/wiki/03-Mechanics/Quests.md#rewards)) and everything the Assembly and the Forge make. What you **bought** in the Shop, won in a lot, bought on the Market, bought from [Davidski](/wiki/03-Mechanics/Davidski.md), got from a bonus code, an invite pack or the starter kit, or got back as a refund is not Marketable and can never be sold again, so nothing is bought only to be resold. The plates the Skylab's Forgery makes are not Marketable either; the Reinforced Plates a mission pays are. The ammo and the rockets that the Skylab's Ammo Printer and Rocket Factory make are not Marketable either. The items a Repeat of a mission pays are not Marketable either.

The tag is a number of units, not a switch: a stack of ammo can hold bought and earned rounds, and the card says "Marketable (3 of 5)". When you use part of a stack (firing, crafting) the plain units go first, so the Marketable ones last longest. Merging two pieces in the [Forge](/wiki/06-Items/Forge.md#merge) keeps the tag only when both pieces had it, and the merge preview says so.

The Hangar's **Marketable only** chip shows only what you can sell, and the **gavel** beside the trash of a tagged item opens the Auction's sell sheet for it. In the Assembly, a recipe whose result is Marketable says so, and a material you are short of has a link that opens the Auction with its name in the search box.

When the Auction came (0.4.12) the gear you already held that the Shop does not sell, and the resources, were tagged once. These were not, because the Shop once sold them or because what you hold mixes bought and earned pieces: the Quantum Laser III, the Absorption Shield Cells II and III, the Engine II, the Adaptive Core II, the Impulse Thrusters II and III, the two Reinforced Plates, and the oldest Base CPU I of each pilot (the starter kit's). New ones of them that you earn or craft are tagged.

## What can be sold

<!-- market-kinds:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Type | Kinds you can sell | Number |
| :--- | :--- | ---: |
| **Lasers** | Quantum Laser I, Quantum Laser II, Quantum Laser III, Starfire-III, Helios Beam, Abyssal Lance | 6 |
| **Laser amps** | Damage Amp I, Crit Amp I, Penetration Amp I, Damage Amp II, Crit Amp II, Penetration Amp II, Damage Amp III, Crit Amp III, Penetration Amp III, Damage Amp IV, Crit Amp IV, Penetration Amp IV, Damage Amp V, Crit Amp V, Penetration Amp V | 15 |
| **Shield cores** | Light Shield Core, Basic Shield Core, Heavy Shield Core, Void Aegis Core | 4 |
| **Engines** | Engine I, Engine II, Engine III, Engine IV | 4 |
| **Adaptive Cores** | Adaptive Core I, Adaptive Core II, Adaptive Core III, Adaptive Core IV | 4 |
| **Shield cells** | Absorption Shield Cell I, Capacity Shield Cell I, Absorption Shield Cell II, Capacity Shield Cell II, Absorption Shield Cell III, Capacity Shield Cell III, Absorption Shield Cell IV, Capacity Shield Cell IV, Absorption Shield Cell V, Capacity Shield Cell V | 10 |
| **Thrusters** | Impulse Thruster I, Momentum Thruster I, Impulse Thruster II, Momentum Thruster II, Impulse Thruster III, Momentum Thruster III, Impulse Thruster IV, Momentum Thruster IV, Impulse Thruster V, Momentum Thruster V | 10 |
| **Laser ammo** | Standard Battery (in lots of 100), Siphon Battery (in lots of 10), Advanced Plasma (in lots of 10), Siphon Battery II (in lots of 10), Antimatter Battery I (in lots of 10), Ultra Core (in lots of 10), Dark Matter Ammo I (in lots of 10), Antimatter Battery II, Experimental Fusion Core, Dark Matter Ammo II | 10 |
| **Rockets** | Ember I, Lancet I, Rivet I, Scatter I, Ember II, Lancet II, Rivet II, Scatter II, Ricochet, Ember III, Lancet III, Rivet III, Scatter III, Flares, Marking Rocket, Freeze Rocket, Toxic Rocket, EMP Rocket, Shield Breaker, Support Rocket, Cooldown Rocket | 21 |
| **Consumables** | EMP Charge, Energetic Wall II | 2 |
| **Extras** | Repair Drone I, Repair Drone II, Repair Drone III, Repair Drone IV, Cloaking CPU S, Base CPU I, Laser Optics I, Cloaking CPU M, Auto-Repair CPU, Cloaking CPU L, Auto-Rocket CPU, Laser Optics II, Base CPU II, Laser Optics III, Laser Optics IV, Rocket Launcher II, Laser Optics V, Repair Drone V, Rocket Launcher III, Rocket Launcher IV | 20 |
| **Hull plating** | Hull Plating II, Hull Plating III, Hull Plating IV | 3 |
| **Resources** | Cataclysite (in lots of 100), Ship Fragment (in lots of 100), Daraxium (in lots of 100), Nyxite (in lots of 100), Quorvium (in lots of 10), Reinforced Hull Plate (in lots of 10), Power Core, Velkonite Reinforced Plate, Dark Matter, Orvium Reinforced Plate, Void Alloy | 11 |

<!-- market-kinds:end -->

Ships, drones, drone formations, boosters, subscriptions and [P.E.T.s](/wiki/03-Mechanics/Pets.md) can never be sold, nor the Ancient Control Unit, the Velkonite and Orvium ores, the Dark Matter Plate, the Jump CPU, the Extra Slots CPUs, the P.E.T. Station I to III, the three Cluster Chunks, the Energetic Wall I, the N.U.K.E. and the N.I.K.E. Dark Matter Plates are not on the Auction at all, neither as goods nor as a price. An item that is equipped, fitted into another item, fitted in your Skylab's Engine or Defense module, holding modules or in the [Transport Cache](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-) cannot be listed, and neither can a Cloaking CPU, an EMP Charge or a Base CPU that has been used. Ammo and rockets are sold from the station: land your ship first.

## Selling

Press **Sell an item** (or the gavel in the Hangar), pick what you earned (a category drop-down narrows the list, with the same categories as the Market), choose Credits or Thulium, set the price of one lot and how long the listing runs: 7, 14 or 21 days (the sheet starts on 7). The sheet shows the least price, three chips that fill in a price (**Minimum**; **Quick sale**, one under the lowest listing now; and **Fair**, the price of the last sale), and the deposit, the tax and what you receive, before you list. Under the price, **Similar listings** charts what the other pilots ask for the same item and enchant, in the currency you chose: your price is a line on it, and the cheapest and the median of the others, the least price, the last sale and the Shop's price are marked; a line in words says where your price would stand, and the three cheapest listings are shown (with fewer than three other listings, the chart gives way to a plain list of them). The **chart button** of an open listing in My listings opens the same chart for that listing. A piece is a lot of one; ammo and some resources are sold in lots of 10 or 100, and you sell a whole number of lots. What you list leaves your inventory and is held by the server until it sells, you cancel it or it runs out; then it comes back, with its tag. You can cancel at any time, even in the last days of a season. A listing is a snapshot: to change a price, cancel the listing and list it again (the deposit is paid again). A forged piece shows on the sheet as the listing will carry it: the buffs in its sockets with the fractures on them, and its integrity.

Every kind has a **least price**, and there is **no highest price**: ask what you like. The table shows the least price of a few kinds.

<!-- market-bands:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Kind | Sold in lots of | Least price, Credits | Least price, Thulium |
| :--- | ---: | ---: | ---: |
| Quantum Laser II | 1 | 32,000 | 32 |
| Quantum Laser III | 1 | 220,000 | 220 |
| Helios Beam | 1 | 1,800,000 | 1,800 |
| Absorption Shield Cell IV | 1 | 1,700,000 | 1,700 |
| Heavy Shield Core | 1 | 1,300,000 | 1,300 |
| Impulse Thruster IV | 1 | 1,600,000 | 1,600 |
| EMP Charge | 1 | 40,000 | 40 |
| Cloaking CPU S | 1 | 400,000 | 400 |
| Ultra Core | 10 | 800 | 1 |
| Lancet I | 1 | 200 | 1 |
| Ship Fragment | 100 | 600 | 1 |
| Dark Matter | 1 | 33,000 | 33 |

<!-- market-bands:end -->

A price in Thulium follows one rule: the least price in Credits divided by the rate, rounded up. The rate is not a value the game puts on Thulium. It is only how the least Thulium price is worked out, and because of it a Thulium listing can be cheap for a pilot who has Thulium. Most sellers will ask Credits. Every kind but **Quorvium** can be priced in Thulium, the cheap ones too (ammo, rockets, the common resources): their least price is then 1 Thulium, the smallest step. Quorvium alone is Credits only, because 1 Thulium would be more than a lot of it is worth.

Your **open listings** (and a listing an admin has put on hold) use up slots. As you level up you get more slots, up to a top, and you may sell and buy more a day. How long a listing may run is the same at every level.

<!-- market-limits:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Level | Open listings | Longest listing | A day, Credits (sell / buy) | A day, Thulium (sell / buy) | Deposit per 24 h |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 5 | 20 | 504 h | 90,000,000 / 18,000,000 | 450,000 / 90,000 | 0.25% |
| 6 | 40 | 504 h | 120,000,000 / 24,000,000 | 600,000 / 120,000 | 0.25% |
| 7 | 70 | 504 h | 150,000,000 / 30,000,000 | 750,000 / 150,000 | 0.25% |
| 8 | 100 | 504 h | 170,000,000 / 34,000,000 | 850,000 / 170,000 | 0.25% |
| 9 | 100 | 504 h | 200,000,000 / 40,000,000 | 1,000,000 / 200,000 | 0.25% |
| 10 | 100 | 504 h | 300,000,000 / 60,000,000 | 1,500,000 / 300,000 | 0.4% |
| 11 | 100 | 504 h | 300,000,000 / 60,000,000 | 1,500,000 / 300,000 | 0.4% |
| 12 | 100 | 504 h | 300,000,000 / 60,000,000 | 1,500,000 / 300,000 | 0.4% |
| 13 | 100 | 504 h | 400,000,000 / 80,000,000 | 2,000,000 / 400,000 | 0.4% |
| 14 | 100 | 504 h | 400,000,000 / 80,000,000 | 2,000,000 / 400,000 | 0.4% |
| 15 | 100 | 504 h | 400,000,000 / 80,000,000 | 2,000,000 / 400,000 | 0.4% |
| 16 | 100 | 504 h | 400,000,000 / 80,000,000 | 2,000,000 / 400,000 | 0.4% |
| 17 | 100 | 504 h | 400,000,000 / 80,000,000 | 2,000,000 / 400,000 | 0.4% |
| 18 | 100 | 504 h | 400,000,000 / 80,000,000 | 2,000,000 / 400,000 | 0.4% |
| 19 | 100 | 504 h | 400,000,000 / 80,000,000 | 2,000,000 / 400,000 | 0.4% |
| 20 and up | 100 | 504 h | 400,000,000 / 80,000,000 | 2,000,000 / 400,000 | 0.4% |

<!-- market-limits:end -->

## Fees

A listing costs a **deposit**, paid when you list and never returned, and a sale costs a **tax**, taken from what the seller receives. Both are paid in the currency of the listing and **burned**: they go to nobody, so nobody gains by trading with himself. Your **first ten listings of each UTC day** pay no deposit at all, whatever their time and price; a listing you cancel still counts as made, and the tax of a sale is the same for every listing. A listing that the season's end cuts short pays the deposit of the days it runs, not of the time you picked. In the last two days of a season there is no deposit and no tax. A buy order pays the same deposit when it is placed, and the seller who fills it pays the tax ([Buy orders](#buy-orders)).

<!-- market-fees:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Listing | Price | Deposit | Tax | The seller receives |
| :--- | ---: | ---: | ---: | ---: |
| Quantum Laser III: level 6, 168 h | 220,000 Credits | 3,850 Credits | 11,000 Credits | 209,000 Credits |
| Quantum Laser III: level 10, 336 h | 220 Thulium | 13 Thulium | 11 Thulium | 209 Thulium |
| Helios Beam: level 12, 504 h | 2,500,000 Credits | 210,000 Credits | 125,000 Credits | 2,375,000 Credits |
| Helios Beam: level 12, 504 h, in the last days of a season | 2,500,000 Credits | 0 Credits | 0 Credits | 2,500,000 Credits |

<!-- market-fees:end -->

Your **Commerce** skill takes up to half off the deposit of your listings and buy orders (rounded up, never to nothing). The tax is the same for everyone, and the table above is the figure of a pilot at the first level. Every sale and every filled buy order trains the skill, for the seller and for the buyer.

## Buying

The **Market** lists what other pilots sell. Narrow the list with the **category chips** (one for each type of item, with the number of listings in it), search by name, filter by enchant and currency, and sort by price, by what ends soonest or by what is newest. Pick a listing to see what it is, who sells it, how long it runs, and how its price compares with the last sale, the lowest price now and the Shop's price. A stack is bought in whole lots. A big purchase asks you to confirm once more. The seller is paid at once, less the tax; you pay no deposit and no tax. What you buy is **not Marketable**: the page says "You get: not marketable" beside **Buy**, because only what you earn can be sold. You cannot buy your own listing. A listing that sells while you look at it says "That listing is gone."

**Davidski's rows** stand after the pilots' listings. Every kind he sells has a row in Credits and a row in Thulium, with his name in gold, an **NPC** badge, and an infinity sign for the quantity and the time left: his stock never runs out and he never closes. The search, the category chips and the enchant and currency filters narrow his rows like any listing (his items are Standard, so no other enchant shows them); whichever order you choose, **Lowest price**, **Ending soon** or **Newest**, they come after the last pilot's listing, however cheap they are, and inside each of the two groups your order applies. The list loads a page at a time, so they appear once the last page of the pilots' listings is loaded: press **Show more** until it is gone. Pick one and **Buy** goes to him, not to a pilot ([Davidski](/wiki/03-Mechanics/Davidski.md#buying-from-him)): his prices are many times the Shop's, the daily buying limit does not count him, there is no seller to pay, and what you get is not Marketable. He is in none of the price hints, the history or the statistics, which are the pilots' own.

## Buy orders

A **buy order** is the Market turned round. Instead of waiting for a pilot to list what you need, you say what you want, how many lots and what you will pay for one lot, and any pilot who has it can sell it to you. The **Buy orders** section has two views: **Wanted**, the orders of the other pilots, and **My orders**, your own. You need level 5, as for everything on the Auction.

**Placing an order.** Press **New buy order**, pick the kind, the number of lots, Credits or Thulium, the price of one lot and how long the order runs: 7, 14 or 21 days. The price is never under the kind's least price, and there is no highest price; Thulium is open to the same kinds as in a listing. Before you place it, the sheet shows what it costs: the **whole price is held**, taken from your wallet at once (the page counts it as **In orders**), and a **deposit**, the same as a listing's, is paid and burned. Your first ten postings of a UTC day, listings and orders together, pay no deposit. The sheet warns you in words when listings are already at or below your price (it is cheaper to buy one), when your price is far over the lowest listing, when your wallet is too small or your slots are full, and a big order asks you to confirm once more. Orders have slots like listings, with the same numbers by level (the table under Selling), counted apart from your listings, and an order can't be worth more than your whole daily buying limit.

**Standard items only.** An order asks for Standard items: not forged, so no Awakened, Resonant, Radiant or Ascendant piece, and no rolled buffs. One price has to mean one thing, and a forged piece is a different thing every time. Forged pieces still sell as listings, with their enchant and buffs shown. Their integrity is shown too, and a piece with an open Forge offer can't be listed until you choose from it; an offer left for days is settled when you select the piece in the Forge, and the Auction itself never settles it ([Forge](/wiki/06-Items/Forge.md#sockets)).

**When it is filled.** A pilot who sells to your order is paid at once, and you get the items at once, with a toast and a sound of their own; a burst of fills is one toast. The items are **not Marketable**, as everything you buy. The order stays open for the lots still wanted until it is filled, you cancel it or it runs out. You can cancel at any time, even in the last days of a season: the price of the lots left comes back whole. The deposit does not come back, and nobody receives it: it is burned.

**Selling to an order.** In **Wanted**, choose an order and press **Sell**. The sheet lists your items that fit and the reason for each that does not, a stepper sets the number of lots, and **You get** shows what you are paid: the price **less the tax of 5%**, which the buyer does not pay. The chip **I can fill** shows only the orders you could fill from your hangar. What fills an order must be Marketable (earned, not bought) and Standard, and must not be equipped, fitted into another item, in the Transport Cache or holding modules; a Cloaking CPU, an EMP Charge or a Base CPU must not have been used. Ammo, rockets and EMP Charges are sold from the station, as in a listing. You can't fill your own order, and an order that is filled while you look at it says "That buy order is gone." The sell sheet of an item you are about to list shows the best open order for it, so you can sell to it instead.

**The limits.** An order uses the limits of a listing and a sale: level 5, the slots, the daily limits and the limit between two pilots. A fill counts toward the buyer's daily buying limit and the seller's daily selling limit, each in its own currency, so a fill can be refused when the buyer, or you, have reached one. The carry rule for rockets and EMP Charges counts what you ordered: you can't order more than you may carry.

**Fees.** The buyer pays the deposit when the order is placed, for the days the order runs, and the seller pays the tax on each fill. Both are paid in the currency of the order and **burned**. In the last two days of a season there is neither. An order that nobody fills costs its deposit and nothing else.

**Refunds.** When an order is cancelled, runs out, is cancelled by an administrator or ends at the wipe, the price of the lots still wanted goes back to your wallet whole. Orders never match listings by themselves: if you want a listed item at its price, buy it.

## Limits

Each currency has its own daily limit on what you can sell and on what you can buy, counted over the last 24 hours, and a limit on what passes between two pilots, so a second account is no quick way to move a fortune. Credits and Thulium are never added together: a pilot who sells for Thulium uses his Thulium limit, and nothing else. The sell sheet warns you when a sale would pass your daily selling limit, and the Market says so, and keeps **Buy** off, when a purchase would pass your daily buying limit. The limits grow with the level, and Premium changes none of them. Lot wins do not count.

The selling limit is a **rolling window**, not a reset at a fixed hour: every sale counts for 24 hours from the moment it happens, then drops out of the total, and only its own amount comes back. The Auction shows how much of it you have used: a pill in the page header, where the page is wide enough for it (what you have sold and your limit, for the currency you have used more of; hover it for both currencies and for when your oldest sale stops counting), and a card at the top of the sell sheet and of the sale to a buy order, for the currency you are selling in. It turns amber from 80% of the limit and red at the limit. A listing worth more than your whole limit is refused. A listing that would pass the limit is allowed, but it can only sell once older sales stop counting, and the **Sell** button of a sale to a buy order waits when the sale would pass it. A few kinds, the Laser Optics VI and the Rocket Launcher V, can not be sold at any level: their least price is over the most the top level can sell in a day, or over the most that can pass between two pilots. They stay in the sell sheet's list, greyed out, with the reason: "No level can sell this".

Rockets in a listing, in a lot you lead and in your hold all count toward the most of a rocket you may carry: a listing cannot be used to carry more than the Shop's stack allows.

## My listings and History

**My listings** shows your slots, each listing with its state (open, sold, cancelled, expired, returned or on hold), a **Cancel** button, a **chart button** that sets your price against what the other pilots ask for the item, **List again** for a closed one and an **Undercut** chip when another listing of the same item asks less. A listing that ran out comes back to your inventory by itself. **History** opens with your trading of the last 30 days: your sales and purchases, what you earned and spent, the fees and taxes you paid, your net result, your best sale, your average sale and the item you traded most, and two line charts, what you earned each day and your result so far (for Credits or for Thulium, one at a time). Under them is the list of what you sold, bought and won, with the tax. The game keeps the ledger of the Auction for 90 days. Your buy orders have a list of their own, **My orders**, with how much of each is filled, the price still held, the time left and **Cancel**; History shows a fill as an ordinary sale or purchase.

You are told when something sells or when your order is filled: a toast, the Auction's sound and the new balance, and a badge on the Auction entry while the page is closed. A burst of sales is one toast. The Auction has its own quiet sounds, one for each thing you do or that happens to you there (posting, ending, a sale, a bid, being outbid, winning, placing an order, an order filled, selling to an order), and they follow the Interface volume.

## The hourly Lots

The Lots are the game's own offers: ammo, rockets and EMP Charges, three lots every hour (twelve are open at once), for bids. They are a way to buy ammo for less than the Shop asks, and a sink: the winning bid is burned. Only the lots listed in the day table below ever open (never x1 or x4 ammo, never Siphon Batteries, never a Tier I rocket, which the Shop sells, and never a special rocket). The rocket lots are Tier II and Tier III rockets, which the Shop does not sell. **Every lot is bid in Credits**, whatever the Shop asks for its goods: a lot of goods that the Shop sells for Thulium (the x2 and x3 ammo and the EMP Charge, for example) opens at the worth of that Thulium price in Credits, at 200 Credits to a Thulium, so you can bid on any lot with no Thulium at all. You can bid on any lot whatever you already carry: a lot you win is yours whole, even when it takes you above the stack the Shop lets you buy.

<!-- market-lots:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

- 3 new lots open at the start of every UTC hour, each of different goods, and each stays open for 4 hours, so 12 are open at once.
- Every world has its own lots: Alpha, Beta and Gamma each get these lots at every hour, with different goods at the same hour, sized by the pilots of that world. You see, bid on and win only the lots of the world you fly in. The Market and the buy orders are shared by all three worlds.
- The opening bid is 20% of the Shop price of the goods. A bid after that must be at least 5% over the high bid, and at least 100 Credits more.
- A Tier II or III rocket, which the Shop does not sell, opens at 20% of its worth, what it costs to make it.
- Your bid is paid at once and held. If someone outbids you, it comes back to you at once.
- A bid in the last 2 min of a lot moves its end to 2 min after the bid, at most 5 times.
- What you win is for flying, not for trading: it is never Marketable. The winning bid is burned. A lot nobody bids on is not sold and costs nobody anything.
- How big a lot is follows the pilots of level 5 or more who looked at the Auction in the last 3 days: with none it is 10% of the size in the table, with 30 or more the full size, in steps of 500 for ammo, 50 for rockets and 1 for EMP Charges.
- No lot is made in the last 6 hours of a season. The wipe cancels the lots that are still open, and every bid goes back.

<!-- market-lots:end -->

<!-- market-day:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| UTC hour | Lot | Full size | Opening bid at full size |
| :--- | :--- | ---: | ---: |
| 00:00 | Scatter II | 450 | 126,180 Credits |
| 00:00 | Advanced Plasma | 50,000 | 1,000,000 Credits |
| 00:00 | Ultra Core | 10,000 | 400,000 Credits |
| 01:00 | Advanced Plasma | 25,000 | 500,000 Credits |
| 01:00 | Ultra Core | 50,000 | 2,000,000 Credits |
| 01:00 | Scatter II | 450 | 126,180 Credits |
| 02:00 | Lancet II | 4,450 | 1,247,780 Credits |
| 02:00 | Advanced Plasma | 10,000 | 200,000 Credits |
| 02:00 | EMP Charge | 5 | 100,000 Credits |
| 03:00 | EMP Charge | 5 | 100,000 Credits |
| 03:00 | Advanced Plasma | 50,000 | 1,000,000 Credits |
| 03:00 | Lancet II | 4,450 | 1,247,780 Credits |
| 04:00 | Ultra Core | 25,000 | 1,000,000 Credits |
| 04:00 | Advanced Plasma | 25,000 | 500,000 Credits |
| 04:00 | Rivet II | 4,450 | 1,247,780 Credits |
| 05:00 | Rivet III | 550 | 495,880 Credits |
| 05:00 | Advanced Plasma | 25,000 | 500,000 Credits |
| 05:00 | EMP Charge | 5 | 100,000 Credits |
| 06:00 | Advanced Plasma | 10,000 | 200,000 Credits |
| 06:00 | Ultra Core | 50,000 | 2,000,000 Credits |
| 06:00 | Ember III | 550 | 495,660 Credits |
| 07:00 | Advanced Plasma | 50,000 | 1,000,000 Credits |
| 07:00 | Ultra Core | 25,000 | 1,000,000 Credits |
| 07:00 | Rivet III | 550 | 495,880 Credits |
| 08:00 | Ember II | 4,450 | 1,247,780 Credits |
| 08:00 | Advanced Plasma | 10,000 | 200,000 Credits |
| 08:00 | EMP Charge | 5 | 100,000 Credits |
| 09:00 | Ultra Core | 50,000 | 2,000,000 Credits |
| 09:00 | Advanced Plasma | 25,000 | 500,000 Credits |
| 09:00 | Lancet III | 150 | 135,240 Credits |
| 10:00 | Scatter III | 550 | 495,880 Credits |
| 10:00 | Advanced Plasma | 25,000 | 500,000 Credits |
| 10:00 | EMP Charge | 5 | 100,000 Credits |
| 11:00 | EMP Charge | 5 | 100,000 Credits |
| 11:00 | Advanced Plasma | 50,000 | 1,000,000 Credits |
| 11:00 | Lancet II | 4,450 | 1,247,780 Credits |
| 12:00 | Advanced Plasma | 50,000 | 1,000,000 Credits |
| 12:00 | Ultra Core | 25,000 | 1,000,000 Credits |
| 12:00 | Scatter III | 550 | 495,880 Credits |
| 13:00 | Lancet III | 150 | 135,240 Credits |
| 13:00 | Advanced Plasma | 50,000 | 1,000,000 Credits |
| 13:00 | Ultra Core | 10,000 | 400,000 Credits |
| 14:00 | Ultra Core | 10,000 | 400,000 Credits |
| 14:00 | Advanced Plasma | 50,000 | 1,000,000 Credits |
| 14:00 | Ember II | 4,450 | 1,247,780 Credits |
| 15:00 | Advanced Plasma | 25,000 | 500,000 Credits |
| 15:00 | Ultra Core | 50,000 | 2,000,000 Credits |
| 15:00 | Lancet III | 150 | 135,240 Credits |
| 16:00 | Ultra Core | 50,000 | 2,000,000 Credits |
| 16:00 | Advanced Plasma | 10,000 | 200,000 Credits |
| 16:00 | Ember III | 550 | 495,660 Credits |
| 17:00 | Rivet II | 4,450 | 1,247,780 Credits |
| 17:00 | Advanced Plasma | 10,000 | 200,000 Credits |
| 17:00 | EMP Charge | 5 | 100,000 Credits |
| 18:00 | Advanced Plasma | 50,000 | 1,000,000 Credits |
| 18:00 | Ultra Core | 25,000 | 1,000,000 Credits |
| 18:00 | Scatter III | 550 | 495,880 Credits |
| 19:00 | Ember III | 550 | 495,660 Credits |
| 19:00 | Advanced Plasma | 25,000 | 500,000 Credits |
| 19:00 | EMP Charge | 5 | 100,000 Credits |
| 20:00 | Ultra Core | 25,000 | 1,000,000 Credits |
| 20:00 | Advanced Plasma | 25,000 | 500,000 Credits |
| 20:00 | Rivet II | 4,450 | 1,247,780 Credits |
| 21:00 | Advanced Plasma | 25,000 | 500,000 Credits |
| 21:00 | Ultra Core | 25,000 | 1,000,000 Credits |
| 21:00 | Rivet III | 550 | 495,880 Credits |
| 22:00 | Advanced Plasma | 10,000 | 200,000 Credits |
| 22:00 | Ultra Core | 50,000 | 2,000,000 Credits |
| 22:00 | Scatter II | 450 | 126,180 Credits |
| 23:00 | EMP Charge | 5 | 100,000 Credits |
| 23:00 | Advanced Plasma | 50,000 | 1,000,000 Credits |
| 23:00 | Ember II | 4,450 | 1,247,780 Credits |

<!-- market-day:end -->

When few pilots use the Auction the lots are small, so a handful of pilots is not offered thousands of rounds every hour; they grow as more pilots look.

**Bidding with a maximum.** In the bid sheet, switch on *Bid automatically up to a maximum* and type the most you are willing to pay. The Auction then bids for you: it takes the lowest bid the lot accepts, and whenever someone outbids you it bids again, one least raise over the highest bid, up to your maximum and no further. The bid you lead at is the lowest that beats the next best maximum, not your maximum: with maximums of 500 and 800 Credits on a lot that opened at 100, the higher one leads at 600, not at 800. If two maximums are equal, the one set first wins. Your whole maximum is held from your wallet when you set it, so no automatic bid can fail for want of money; when the lot ends you pay only the winning bid and the rest comes back, and if someone passes your maximum it all comes back at once and you are told so. On a lot you lead, the **Maximum** button raises your maximum at any time or lowers it as far as your standing bid. Setting a maximum is not a bid, but every bid counts for the extension rule, the Auction's own too. Setting a maximum has a quiet sound of its own, on the Sound Effects volume.

## The season and the wipe

The Auction follows the season (see [Wipe Timeline](/wiki/03-Mechanics/Wipe-Timeline.md)). In the last two days there are no fees. From day 30, when the wipe's five-minute countdown starts, it is closed: nothing is listed, bought, ordered or bid on, a lot that falls due then is cancelled and its bid returned, and you can still cancel your own listings. A listing never runs past the end of the season.

At the wipe, **every open listing comes back to its seller** as loose items, and the wipe then clears loose items like any other (only what you put in the [Transport Cache](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-) stays): so sell, or cancel and cache what you want to keep. The lots that are still open are cancelled and the bids refunded. Your open buy orders end too: the price they still hold goes back to your wallet whole, and the deposit is gone. Credits and Thulium are not wiped either, up to the [caps](/wiki/03-Mechanics/Wipe-Timeline.md#the-caps): the money that comes back to your wallet from lot bids and buy orders counts before the caps are applied.

## What the Auction does not give you

The Auction is for trading what you earn, and it is honest about its limits.

- **Selling loot is not a grind.** Raw alien drops are resources only and are worth 0.4 to 0.9 percent of what the same level-5 hunting hour pays in kills. What the Market gives a new pilot is the gear his missions pay and does not need (once), the resources of the Challenge missions, the boxes of the swarm bosses, and what he crafts.
- **There is no dealer.** A buy order is a pilot's, held with his own money: the Auction does not buy from you at any price. Buy orders, where a pilot says what he wants to buy and for how much, give a seller a buyer who is always there, and the crafter, who buys materials, makes gear in the Assembly and sells it, a way to ask for them; an order may also wait for a seller, or run out and burn its deposit. They do not change the first point.
- **Shop gear is not for resale.** Gear you bought from the Shop can't be sold again on the Auction: that includes the Quantum Laser I and II, the Light and Basic Shield Cores, Engine I and II, the first tier of cells and thrusters, the amps the Shop sells, and bought ammo. The one Marketable Quantum Laser II a pilot has is the one a mission pays once. The Shop itself takes back the units you bought in it and still hold unfitted, for a fraction of its price (a little more with your **Commerce** skill), and nothing else: what you earned, crafted, bought from other pilots or were given is not bought back.
- **Plates come from missions.** The Velkonite and Orvium Reinforced Plates on the Market are the ones the Challenge missions pay. The Forgery's plates stay out, or they would be the biggest good of the Market.

If a listing looks wrong, report it in the usual way: the game's administrators can put a listing on hold, return it, pause the Auction or ban a pilot from it, and every such action is recorded.
