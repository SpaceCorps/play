# The Auction: How Pilots Trade in SpaceCorps 2027

2026-12-06 · economy, ui

![The Auction page of SpaceCorps 2027 on the Market tab: a long list of items for sale by Davidski, marked NPC, with the lowest price first, above chips for category, enchant and currency](https://play.spacecorps.tech/img/blog/2026-12-06-auction.webp)

The Auction in SpaceCorps 2027 is the market where pilots of level 5 and up sell what they earned to each other, for Credits or for Thulium, with a second part where the game itself puts up ammo and rockets for bids every hour. The screenshot shows the Market tab: the category chips on top, the filters for enchant, currency and sort order, and a long list of rows sold by Davidski, the flying trader, marked with a gold name and an NPC badge.

This post explains who can trade, what can be sold, what a listing costs, how buy orders and hourly lots work, and what the Auction deliberately will not do. The full reference is the [Auction wiki article](https://play.spacecorps.tech/wiki/03-Mechanics/Auction.md), and the page was added in [version 0.4.12](https://play.spacecorps.tech/patchnotes-v0.4.12.html).

## What is the Auction in SpaceCorps 2027?

It is one page in the station menu, and in flight a gavel button in the toolbar opens the same page in a window over the game. It has five sections: **Market** (listings by pilots, then the flying trader's stock), **Buy orders** (what pilots ask to buy), **Lots** (the game's own offers), **My listings** and **History**. You need level 5 for all of it: to list, to buy and to bid.

The price of a listing is for one lot, in whole Credits or whole Thulium, never both, and it has a least price per kind but no highest price. A listing runs 7, 14 or 21 days. The wiki says plainly that "1 Thulium = 1,000 Credits" is a rule for the least price and not an exchange rate: nothing is swapped, and the two currencies are never added together.

## What can I sell on the Auction?

Only items you earned. Everything you pick up in space, get as a mission reward or make in Assembly and the [Forge](https://play.spacecorps.tech/wiki/06-Items/Forge.md) carries a small **Marketable** tag. What you bought in the Shop, won in a lot, bought on the Market, bought from Davidski or got from a bonus code is not Marketable and can never be sold again, so nothing is bought just to be resold.

The game lists 107 kinds that can be sold, in groups such as lasers, laser amps, shield cores, engines, rockets, extras, hull plating and resources. A few of them are sold in lots (Standard Battery in lots of 100, for example). The Hangar has a **Marketable only** chip and a gavel button beside the trash of a tagged item, which opens the sell sheet for it. Read how items and tags work in the [Inventory article](https://play.spacecorps.tech/wiki/03-Mechanics/Inventory.md).

## What does a listing cost?

There are two fees, and both are burned, which means they go to nobody, so trading with yourself gains nothing:

- **Deposit:** 0.25% of the price for every 24 hours the listing runs (0.4% from level 10), at least 50 Credits or 1 Thulium, paid when you list and never returned. Your first 10 listings of each UTC day pay no deposit at all.
- **Tax:** 5% of the price, taken from what the seller receives when it sells. The buyer pays no tax.

The wiki's example: a Quantum Laser III listed at 220,000 Credits for 168 hours at level 6 costs a deposit of 3,850 Credits, takes 11,000 in tax and pays the seller 209,000. The **Commerce** pilot skill cuts up to half off the deposit, and each trade trains it: see [Pilot Skills](https://play.spacecorps.tech/wiki/03-Mechanics/Pilot-Skills.md). From season day 28 until the wipe there is no deposit and no tax.

![The Lots tab of the Auction of SpaceCorps 2027 on a local test server: the hourly lots page says no lot is open right now and shows the next lot opening in minutes](https://play.spacecorps.tech/img/blog/auction-2.webp)

## How do the hourly Lots work?

Three new lots open at the start of every UTC hour, each stays open for 4 hours, so twelve are open at once. They are ammo, Tier II and III rockets and EMP Charges, and every lot is bid in Credits. The opening bid is 20% of the Shop's price, a later bid has to be at least 5% over the high bid and at least 100 Credits more, and your bid is held and comes back at once if someone outbids you. A bid in the last 2 minutes moves the end to 2 minutes after the bid, at most 5 times.

Lots are meant for flying, not for trading: what you win is never Marketable, and the winning bid is burned. A lot nobody bids on is not sold and costs nobody anything. How large a lot is follows how many pilots of level 5 or more looked at the Auction in the last 3 days. For the rockets themselves, see the [Rockets article](https://play.spacecorps.tech/wiki/06-Items/Rockets.md) and the post on the [N.U.K.E.](https://play.spacecorps.tech/blog/2026-12-05-nuke/).

## What are buy orders?

A buy order turns the Market round: you say what you want, how many lots and what you pay for one, and any pilot who has it can sell to you. The whole price is held from your wallet at once and returns whole if you cancel or the order runs out; only the deposit is lost. The seller pays the 5% tax when they fill it. Orders ask for Standard items, not forged ones, and what fills them must be Marketable and not fitted anywhere. Orders never match listings by themselves: if you want a listed item at its price, you buy it. Buy orders came with [version 0.4.25](https://play.spacecorps.tech/patchnotes-v0.4.25.html).

![The Buy orders tab of the Auction of SpaceCorps 2027 on a local test server, with the Wanted and My orders views, a New buy order button and an empty list because nobody has posted an order](https://play.spacecorps.tech/img/blog/auction-3.webp)

The idea is old. A list of what buyers will pay is an [order book](https://en.wikipedia.org/wiki/Order_book) in the language of trading, and a timed sale with rising bids is an [auction](https://en.wikipedia.org/wiki/Auction) in the oldest sense.

## Who is Davidski and why is he in the list?

Davidski is a trader who flies. He comes out once a UTC day on one of the Danger Sectors DS-1, DS-2 and DS-3, and he sells every kind the Auction lists, with no stock limit. In the Auction his rows come after all the pilots' listings, marked NPC with an infinity sign for the quantity. The wiki warns that his prices are a last resort, and rare resources cost a thousand times more again. Read the [Davidski article](https://play.spacecorps.tech/wiki/03-Mechanics/Davidski.md) for how to find his ship.

## What the Auction does not give you

The wiki is honest about it. Selling raw alien drops is not a grind: they are worth 0.4 to 0.9 percent of what a level-5 hunting hour pays in kills. Shop gear cannot be resold. There is no dealer who buys from you at any price. The limits per currency grow with level, and between two pilots at most 16,000,000 Credits or 80,000 Thulium can pass in 24 hours, so a second account is no shortcut.

At the wipe every open listing comes back to you as loose items and the wipe clears loose items like any other, so sell, or cancel and put what you want to keep in the Transport Cache. Details are in the [Wipe Timeline](https://play.spacecorps.tech/wiki/03-Mechanics/Wipe-Timeline.md).

## Watch it

[SpaceCorps 2027 gameplay video, captured in version 0.4.22](https://spacecorps.tech/blog/media/spacecorps-2027.mp4)

Footage of the real game is in the [SpaceCorps 2027 launch post](https://spacecorps.tech/blog/spacecorps-2027.html), with a short video of the game in flight. It was captured in version 0.4.22.

## Questions pilots ask

### Can I sell something I bought in the Shop?

No. Only items you earned carry the Marketable tag. The Shop itself takes back the units you bought in it and still hold unfitted, for a fraction of its price.

### Is the Thulium price an exchange rate?

No. The least price in Thulium is the least price in Credits divided by 1,000, rounded up. That is a floor, not a rate, and the seller sets the actual price in the currency they chose.

### What happens to my listings if the season ends?

A listing never runs past the end of the season, and from day 30 the Auction is closed. You can still cancel your own listings. At the wipe the open ones come back to you as loose items.

## See it yourself

SpaceCorps 2027 is a cross-platform space MMORPG in Early Access: Windows, macOS and Linux today, with Android and iOS in testing. Download the game from the [play site](https://play.spacecorps.tech/), reach level 5 and open the Auction from the station menu. Tell us in the [Discord](https://discord.gg/VjW67tkrTb) what you sold first. The [blog index](https://play.spacecorps.tech/blog/) lists more features, and the [Space3d engine](https://space3d.dev/) draws every screen you see here.

## More from the blog

- [Containers in SpaceCorps 2027: Published Odds, Never Sold](https://play.spacecorps.tech/blog/2026-12-06-containers/)
- [Pilot Skills Guide: The 19-Stat Skill Tree Explained](https://play.spacecorps.tech/blog/2026-12-08-pilot-skills/)
- [The Recipe Book in SpaceCorps 2027: What Every Item Takes](https://play.spacecorps.tech/blog/2026-12-06-recipe-book/)
- [Daily Rewards in SpaceCorps 2027: 29 Gifts, No Streak](https://play.spacecorps.tech/blog/2026-12-06-daily-rewards/)
- [Respawn in SpaceCorps: Choose Where You Come Back](https://play.spacecorps.tech/blog/2026-12-05-respawn/)

Play: https://play.spacecorps.tech/ · Discord: https://discord.gg/VjW67tkrTb
