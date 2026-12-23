<!-- wiki-i18n source: 8e8fb2568c9172f1 -->
<!-- wiki-i18n title: 拍卖行 -->
# 拍卖行 {#auction}

拍卖行是飞行员之间的市场，也是游戏自己每小时开出的拍品，都在空间站菜单的同一个页面里。飞行中它以窗口的形式打开：左上角工具栏中的**拍卖行**按钮（拍卖槌）会把同一个页面显示在游戏之上，窗口的位置和大小会被记住。它的用法和在空间站里一样，只是弹药、火箭和 EMP Charge 在飞行中由飞船计数，所以要从空间站挂出（出售窗口会把它们显示为锁定，并写明原因）；购买和竞价在哪里都可以。它分为五个部分。**市场**是其他飞行员在卖的东西，在他们所有的挂单之后是会飞的商人的存货：拍卖行列出的每一种东西，价格都是商店的许多倍，显示为带有他金色名字、**NPC** 徽章和无穷符号的行；商店不出售的东西贵到向他购买只是最后手段，制造所用的稀有资源还要再贵一千倍（[Davidski](/wiki/03-Mechanics/Davidski.md)）。**求购单**是飞行员想买的东西，你也在这里发布自己的求购单（[求购单](#buy-orders)）。**拍品**是游戏自己的出售，每小时三个。**我的挂单**是你自己在卖的东西。**记录**是你的出售、购买、你赢得的拍品，以及你的交易表现。

![The hourly Lots: the ammo, rockets and EMP Charges the Auction puts up every hour, for Credits](../../img/wiki-img/shots/auction-lots.jpg)
![A listing picked in the Auction: the lots to buy, the price and what it leaves of your daily limit; Davidski's stock is in the list as rows marked NPC](../../img/wiki-img/shots/auction-market.jpg)
![My listings: the open ones with their time left, and what was sold or cancelled recently](../../img/wiki-img/shots/auction-mine.jpg)
![The sell sheet: the item, the lot size, the currency, the price with its Minimum, Quick and Fair chips, the time and the fees](../../img/wiki-img/shots/auction-sell.jpg)
![The Auction in flight: its page opens in a window over the game, from the gavel button of the toolbar](../../img/wiki-img/shots/auction-window.jpg)

<!-- market-glance:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

- 要使用拍卖行（挂单、购买和出价），需要 **5 级**。
- 挂单按每组定价，用整数信用点或整数 Thulium（二选一），且不能低于该物品的最低价。**没有最高价。**
- Thulium 定价至少是信用点最低价除以汇率（1,000）后向上取整的值，且只适用于最低价达到 1 Thulium 或以上的物品。汇率只起这一个作用：**1 Thulium = 1,000 信用点只是最低价的规则，不是兑换汇率。**不会换算任何东西，也不显示任何价值，信用点和 Thulium 永远不会相加。
- 共有 120 种物品可以挂单，其中 119 种还可以用 Thulium 定价。
- 挂单时长可在 168 / 336 / 504 小时中选择，每个等级的可选时长都一样。
- **押金**是价格的 0.25%，按挂单每 24 小时计，最低 50 信用点 或 1 Thulium。挂单时支付，永远不退还，取消挂单也不退。
- 从 10 级起，押金为 0.4%。
- 每个 UTC 日的前 10 条挂单完全不收押金，不论时长和价格。取消的挂单仍算作已挂出。出售时的税，每条挂单都一样。
- **税**是价格的 5%。挂单售出时，从卖家所得中扣除。
- 押金和税都会被销毁：不会给任何人。
- 赛季第 28 天起直到重置，没有押金，也没有税。
- 赛季第 30 天起，拍卖行关闭，直到新赛季开始：不能挂单、购买或出价。你仍然可以取消自己的挂单。
- 每种货币各有自己的上限，限制你在 24 小时内能卖多少、能买多少（见下方等级表）。拍品得标不计入。
- 两名飞行员之间（一方向另一方购买），24 小时内最多只能流动 32,000,000 信用点 或 160,000 Thulium。

<!-- market-glance:end -->

## 可交易的物品 {#marketable-items}

只有你**赚来的**物品才能出售。你赚到的一切在[机库](/wiki/03-Mechanics/Inventory.md#marketable-items)里都带有一个小小的**可交易**标记：你在太空中拾取的东西（外星人、虫群、Warden 和黑洞的掉落：[货箱](/wiki/03-Mechanics/Cargo.md)）、任务发放的东西（[任务](/wiki/03-Mechanics/Quests.md#rewards)），以及装配站和锻造炉制作的一切。你在商店**购买**的、在拍品中赢得的、在市场上买到的、从 [Davidski](/wiki/03-Mechanics/Davidski.md) 买到的、通过奖励码、邀请礼包或新手套装获得的、或作为退款拿回的东西都不可交易，也永远不能再次出售，所以没有什么东西是为了转手而买的。Skylab 锻造厂制作的板材同样不可交易；任务发放的 Reinforced Plate 则可以交易。Skylab 弹药打印机和火箭工厂制造的弹药和火箭同样不可交易。任务的重复所发放的物品同样不可交易。

标记是单位数量，不是开关：一叠弹药里可以既有买来的也有赚来的，卡片上会写“可交易（3/5）”。当你用掉一叠中的一部分（射击、制作）时，普通单位先用掉，所以可交易的单位留得最久。在[锻造炉](/wiki/06-Items/Forge.md#merge)里合并两件物品时，只有两件都带标记，标记才会保留，预览会显示这一点。

机库里的**仅可交易**按钮只显示你能卖的东西，带标记物品的垃圾桶旁的**拍卖槌**会为它打开拍卖行的出售窗口。在装配站里，结果可交易的配方会这样标明，缺少的材料旁有一个链接，会用它的名字打开拍卖行的搜索。

拍卖行上线时（0.4.12），你已有的商店不卖的装备以及资源，被一次性加上了标记。下面这些没有加标记，因为商店曾经卖过它们，或者因为你持有的东西里买来的和赚来的混在一起：Quantum Laser III、Absorption Shield Cell II 和 III、Engine II、Adaptive Core II、Impulse Thruster II 和 III、两种 Reinforced Plate，以及每位飞行员最旧的 Base CPU I（新手套装里的那个）。你之后新赚到或制作的这些物品是带标记的。

## 可以出售什么 {#what-can-be-sold}

<!-- market-kinds:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| 类型 | 可出售的物品 | 数量 |
| :--- | :--- | ---: |
| **激光** | Quantum Laser I, Quantum Laser II, Quantum Laser III, Starfire-III, Helios Beam, Abyssal Lance | 6 |
| **激光增幅器** | Damage Amp I, Crit Amp I, Penetration Amp I, Damage Amp II, Crit Amp II, Penetration Amp II, Damage Amp III, Crit Amp III, Penetration Amp III, Damage Amp IV, Crit Amp IV, Penetration Amp IV, Damage Amp V, Crit Amp V, Penetration Amp V | 15 |
| **护盾核心** | Light Shield Core, Basic Shield Core, Heavy Shield Core, Void Aegis Core | 4 |
| **引擎** | Engine I, Engine II, Engine III, Engine IV | 4 |
| **Adaptive Core** | Adaptive Core I, Adaptive Core II, Adaptive Core III, Adaptive Core IV | 4 |
| **护盾电池** | Absorption Shield Cell I, Capacity Shield Cell I, Absorption Shield Cell II, Capacity Shield Cell II, Absorption Shield Cell III, Capacity Shield Cell III, Absorption Shield Cell IV, Capacity Shield Cell IV, Absorption Shield Cell V, Capacity Shield Cell V | 10 |
| **推进器** | Impulse Thruster I, Momentum Thruster I, Impulse Thruster II, Momentum Thruster II, Impulse Thruster III, Momentum Thruster III, Impulse Thruster IV, Momentum Thruster IV, Impulse Thruster V, Momentum Thruster V | 10 |
| **激光弹药** | Standard Battery（每组 100 个）, Siphon Battery（每组 10 个）, Advanced Plasma（每组 10 个）, Siphon Battery II（每组 10 个）, Antimatter Battery I（每组 10 个）, Ultra Core（每组 10 个）, Dark Matter Ammo I（每组 10 个）, Antimatter Battery II, Experimental Fusion Core, Dark Matter Ammo II | 10 |
| **火箭** | Ember I, Lancet I, Rivet I, Scatter I, Ember II, Lancet II, Rivet II, Scatter II, Ricochet, Ember III, Lancet III, Rivet III, Scatter III, Flares, Marking Rocket, Freeze Rocket, Toxic Rocket, EMP Rocket, Shield Breaker, Support Rocket, Cooldown Rocket | 21 |
| **消耗品** | EMP Charge, Energetic Wall II | 2 |
| **附加装置** | Repair Drone I, Repair Drone II, Repair Drone III, Repair Drone IV, Cloaking CPU S, Base CPU I, Laser Optics I, Cloaking CPU M, Auto-Repair CPU, Cloaking CPU L, Auto-Rocket CPU, Laser Optics II, Base CPU II, Laser Optics III, Laser Optics IV, Rocket Launcher II, Laser Optics V, Repair Drone V, Rocket Launcher III, Rocket Launcher IV | 20 |
| **船体装甲** | Hull Plating II, Hull Plating III, Hull Plating IV | 3 |
| **资源** | Cataclysite（每组 100 个）, Ship Fragment（每组 100 个）, Daraxium（每组 100 个）, Nyxite（每组 100 个）, Quorvium（每组 10 个）, Reinforced Hull Plate（每组 10 个）, Power Core, Velkonite Reinforced Plate, Dark Matter, Orvium Reinforced Plate, Void Alloy | 11 |

<!-- market-kinds:end -->

飞船、无人机、无人机阵型、增益道具、订阅和 [P.E.T.](/wiki/03-Mechanics/Pets.md) 永远不能出售，Ancient Control Unit、矿石 Velkonite 和 Orvium、Dark Matter Plate、Jump CPU、Extra Slots CPU、P.E.T. Station I 至 III、三种 Cluster Chunk、Energetic Wall I、N.U.K.E. 和 N.I.K.E. 也不能。Dark Matter Plate 根本不在拍卖行里，既不作为商品，也不作为价格。已装备的、嵌入另一件物品的、装在你的 Skylab 引擎模块或防御模块里的、里面有模块的，或放在[运输储藏库](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-)里的物品不能挂单，用过的 Cloaking CPU、EMP Charge 或 Base CPU 也不能。弹药和火箭从空间站出售：请先让你的飞船降落。

## 出售 {#selling}

按下**出售物品**（或机库里的拍卖槌），选择你赚来的东西（分类下拉菜单可以缩小列表，分类与市场相同），选择信用点或 Thulium，设定每组的价格和挂单时长：7 天、14 天或 21 天（窗口从 7 天开始）。窗口会显示最低价、三个自动填价的按钮（**最低价**；**快速出售**，比当前最便宜的挂单低一点；**公允价**，即上一次成交价），以及挂单前就能看到的押金、税和你的所得。价格下方的**相似挂单**会用图表显示其他飞行员对同一物品、同一附魔的要价，使用你选择的货币：你的价格是图上的一条线，其他挂单的最低价和中位数、最低限价、上一次成交价和商店价格都有标记，一行文字说明你的价格会排在哪里，下面还列出最便宜的三个挂单（其他挂单少于三个时，图表会换成一个简单的列表）。**我的挂单**里开放挂单的**图表按钮**会为该挂单打开同样的图表。一件物品就是一组；弹药和部分资源按 10 或 100 一组出售，你出售的是整数组。你挂出的东西会离开你的物品栏，由服务器保管，直到售出、你取消或到期；之后它带着标记回来。你随时可以取消，赛季最后几天也一样。挂单是一张快照：要改价格，就取消挂单再重新挂出（押金要再付一次）。锻造过的物品会按挂单将呈现的样子显示在窗口中：插槽里的加成、其上的裂痕，以及完整度。

每种物品都有**最低价**，而且**没有最高价**：想要多少就要多少。下表是几种物品的最低价。

<!-- market-bands:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| 物品 | 每组数量 | 最低价，信用点 | 最低价，Thulium |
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

Thulium 定价只有一条规则：信用点最低价除以汇率，向上取整。汇率不是游戏给 Thulium 定的价值，它只是用来算出 Thulium 最低价的办法，所以对持有 Thulium 的飞行员来说，Thulium 挂单可能很便宜。大多数卖家会要信用点。除 **Quorvium** 外，每一种物品都可以用 Thulium 定价，便宜的也可以（弹药、火箭、普通资源）：它们的最低价就是 1 Thulium，也就是最小的一步。只有 Quorvium 仅限信用点定价，因为 1 Thulium 比一组 Quorvium 还要值钱。

你的**开放挂单**（以及被管理员搁置的挂单）会占用挂单位。等级提高后，挂单位会增加，直到上限，每天可以卖和买的也更多。挂单能持续多久，在每个等级都一样。

<!-- market-limits:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| 等级 | 在挂单数 | 最长挂单时间 | 每日，信用点 (卖出 / 买入) | 每日，Thulium (卖出 / 买入) | 每 24 小时押金 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 5 | 20 | 504 小时 | 90,000,000 / 18,000,000 | 450,000 / 90,000 | 0.25% |
| 6 | 40 | 504 小时 | 120,000,000 / 24,000,000 | 600,000 / 120,000 | 0.25% |
| 7 | 70 | 504 小时 | 150,000,000 / 30,000,000 | 750,000 / 150,000 | 0.25% |
| 8 | 100 | 504 小时 | 170,000,000 / 34,000,000 | 850,000 / 170,000 | 0.25% |
| 9 | 100 | 504 小时 | 200,000,000 / 40,000,000 | 1,000,000 / 200,000 | 0.25% |
| 10 | 100 | 504 小时 | 300,000,000 / 60,000,000 | 1,500,000 / 300,000 | 0.4% |
| 11 | 100 | 504 小时 | 300,000,000 / 60,000,000 | 1,500,000 / 300,000 | 0.4% |
| 12 | 100 | 504 小时 | 300,000,000 / 60,000,000 | 1,500,000 / 300,000 | 0.4% |
| 13 | 100 | 504 小时 | 400,000,000 / 80,000,000 | 2,000,000 / 400,000 | 0.4% |
| 14 | 100 | 504 小时 | 400,000,000 / 80,000,000 | 2,000,000 / 400,000 | 0.4% |
| 15 | 100 | 504 小时 | 400,000,000 / 80,000,000 | 2,000,000 / 400,000 | 0.4% |
| 16 | 100 | 504 小时 | 400,000,000 / 80,000,000 | 2,000,000 / 400,000 | 0.4% |
| 17 | 100 | 504 小时 | 400,000,000 / 80,000,000 | 2,000,000 / 400,000 | 0.4% |
| 18 | 100 | 504 小时 | 400,000,000 / 80,000,000 | 2,000,000 / 400,000 | 0.4% |
| 19 | 100 | 504 小时 | 400,000,000 / 80,000,000 | 2,000,000 / 400,000 | 0.4% |
| 20 级及以上 | 100 | 504 小时 | 400,000,000 / 80,000,000 | 2,000,000 / 400,000 | 0.4% |

<!-- market-limits:end -->

## 费用 {#fees}

挂单要付**押金**，挂单时支付，永不退还；成交要付**税**，从卖家所得中扣除。两者都用挂单的货币支付并被**销毁**：它们不会给任何人，所以没有人能靠自己和自己交易获利。每个 UTC 日的**前十条挂单**完全不收押金，不论时长和价格；取消的挂单仍算作已挂出，出售时的税对每条挂单都一样。被赛季结束缩短的挂单，按它实际存在的天数付押金，而不是按你选的时长。在赛季的最后两天没有押金，也没有税。求购单在发布时付同样的押金，满足它的卖家付税（[求购单](#buy-orders)）。

<!-- market-fees:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| 挂单 | 价格 | 押金 | 税 | 卖家所得 |
| :--- | ---: | ---: | ---: | ---: |
| Quantum Laser III：6 级，168 小时 | 220,000 信用点 | 3,850 信用点 | 11,000 信用点 | 209,000 信用点 |
| Quantum Laser III：10 级，336 小时 | 220 Thulium | 13 Thulium | 11 Thulium | 209 Thulium |
| Helios Beam：12 级，504 小时 | 2,500,000 信用点 | 210,000 信用点 | 125,000 信用点 | 2,375,000 信用点 |
| Helios Beam：12 级，504 小时，赛季最后几天 | 2,500,000 信用点 | 0 信用点 | 0 信用点 | 2,500,000 信用点 |

<!-- market-fees:end -->

你的 **Commerce** 技能最多可将你挂单和求购单的押金减半（向上取整，不会降为零）。税对所有人都一样，上表是处于第一级的飞行员的数值。每笔成交的出售和每个被满足的求购单，都会锻炼卖家和买家的该技能。

## 购买 {#buying}

**市场**显示其他飞行员在卖的东西。可以用**分类标签**缩小列表（每种物品类型一个，标出其中的挂单数量），再按名称搜索，按附魔和货币筛选，按价格、最先结束或最新排序。选一个挂单，可以看到它是什么、谁在卖、还剩多久，以及它的价格与上一次成交价、当前最低价和商店价格相比如何。一叠按整数组购买。大额购买会再让你确认一次。卖家立刻收到款项（扣除税）；你不用付押金，也不用付税。你买到的东西**不可交易**：页面会在**购买**按钮旁写上“你得到的：不可交易”，因为只有你赚来的东西才能出售。你不能买自己的挂单。你正在看的挂单如果被别人买走，会提示“该上架物品已不存在。”

**Davidski 的行**排在飞行员的挂单之后。他出售的每一种东西都有一行信用点和一行 Thulium，带有他金色的名字、**NPC** 徽章，数量和剩余时间处是无穷符号：他的存货永不枯竭，他也从不关门。搜索、分类标签以及附魔和货币筛选会像对待任何挂单一样缩小他的行（他的物品是标准品质，所以选其他附魔时不会显示）；无论选哪种排序（**价格最低**、**即将结束**或**最新**），它们都排在最后一个飞行员挂单之后，不管有多便宜，两组各自的内部则按你选的排序。列表是一页一页加载的，所以要等飞行员挂单的最后一页加载完，它们才会出现：一直点**显示更多**，直到它消失。选一行，**购买**就会交给他，而不是飞行员（[Davidski](/wiki/03-Mechanics/Davidski.md#buying-from-him)）：他的价格是商店的许多倍，每日购买限额不计入他，没有卖家可付款，得到的东西不可交易。价格提示、记录和统计里都没有他，这些只属于飞行员。

## 求购单 {#buy-orders}

**求购单**是把市场反过来。你不必等某个飞行员挂出你需要的东西，而是说出你想要什么、要几组、愿意为一组付多少，任何有这东西的飞行员都可以卖给你。**求购单**部分有两个视图：**求购中**是其他飞行员的求购单，**我的求购**是你自己的。和拍卖行里的一切一样，需要 5 级。

**发布求购单。** 按**新建求购单**，选择种类、组数、信用点或 Thulium、一组的价格，以及求购单持续多久：7、14 或 21 天。价格不会低于该种类的最低价，也没有最高价；Thulium 对哪些种类开放，和挂单一样。发布前，窗口会显示它要花多少：**全部价款会被冻结**，立刻从你的钱包中扣除（页面把它算作**求购中**），并支付与挂单相同的**押金**，押金会被销毁。每个 UTC 日的前十次发布（挂单和求购单合计）不收押金。窗口会用文字提醒你：已经有价格等于或低于你的挂单时（直接买一个更便宜），你的价格远高于最便宜的挂单时，钱包太小或挂单位已满时；大额求购单会再让你确认一次。求购单和挂单一样有挂单位，各等级的数量相同（见“出售”下面的表格），与你的挂单分开计算，一张求购单的价值不能超过你全部的每日购买上限。

**只收标准物品。** 求购单只要标准物品：未经锻造，也就是没有觉醒、共鸣、辉耀或升华的部件，也没有随机出的加成。一个价格只能指一种东西，而锻造过的部件每次都不一样。锻造过的部件仍然作为挂单出售，附魔和加成清清楚楚地显示出来。挂单上也会显示完整度；带有未决锻造炉候选的装备，在你从候选里选定之前不能上架；搁置了好几天的候选，会在你于锻造炉里选中这件装备时决定，拍卖行本身从不决定（[锻造炉](/wiki/06-Items/Forge.md#sockets)）。

**被满足时。** 卖给你的求购单的飞行员立刻收到款项，你也立刻收到物品，并有一条提示和专属的声音；连续的满足只算一条提示。这些物品和你买的一切一样**不可交易**。求购单会一直为仍然需要的组数保持开放，直到被满足、你取消它或它到期。你可以随时取消，赛季的最后几天也可以：剩余组数的价款全额退回。押金不退，也没有人收到：它被销毁。

**卖给求购单。** 在**求购中**选一张求购单，按**出售**。窗口会列出符合条件的物品，以及每个不符合的物品的原因；用步进器设定组数，**你获得**显示你所得：价格**减去 5% 的税**，买家不付税。**我能满足**标签只显示你能用自己机库里的东西满足的求购单。满足求购单的物品必须可交易（赚来的，不是买的）且为标准，并且不能是已装备的、装在其他物品里的、在运输储藏库里的或带着模块的；用过的 Cloaking CPU、EMP Charge 或 Base CPU 也不行。弹药、火箭和 EMP Charge 像挂单一样要从空间站出售。你不能满足自己的求购单，你正在看的求购单如果被别人满足，会提示“该求购单已不存在。”你要挂单的物品的出售窗口会显示它当前最好的开放求购单，这样你可以直接卖给它。

**上限。** 求购单使用挂单和出售的同一套上限：5 级、挂单位、每日上限，以及两名飞行员之间的上限。被满足的部分计入买家的每日购买上限和卖家的每日出售上限，各用自己的货币，所以当买家或你达到其中之一时，一次满足可能被拒绝。火箭和 EMP Charge 的携带规则会把你订购的数量算进去：你订购的不能超过你能携带的。

**费用。** 买家在发布求购单时按求购单持续的天数付押金，卖家在每次满足时付税。两者都用求购单的货币支付并被**销毁**。赛季最后两天两者都没有。没有人满足的求购单只花掉它的押金，别无他费。

**退款。** 求购单被取消、到期、被管理员取消或随重置结束时，仍然需要的组数的价款会全额退回你的钱包。求购单永远不会自己和挂单撮合：如果你想按价格买一件已挂出的物品，直接买它。

## 上限 {#limits}

每种货币各有自己的每日上限，限制你能卖多少、能买多少，按最近 24 小时计算；还有一个限制两名飞行员之间能流动多少，所以开小号并不是快速转移巨额财富的办法。信用点和 Thulium 永远不会相加：用 Thulium 卖东西的人只会用掉他的 Thulium 上限，别的都不会动。当一次出售会超过你的每日出售上限时，出售窗口会提醒你；当一次购买会超过你的每日购买上限时，市场会这样提示，并让**购买**按钮保持不可用。上限随等级增长，高级会员不会改变其中任何一项。拍品得标不计入。

出售上限是一个**滚动窗口**，而不是在固定时刻重置：每笔出售从发生的那一刻起计入 24 小时，之后从总额中移出，恢复的只是这一笔自己的金额。拍卖行会显示你用了多少：页面标题栏里的一个标签（页面够宽时才显示；你已售出的金额和你的上限，显示你用得更多的那种货币；把鼠标移上去可以看到两种货币，以及你最早的一笔出售何时不再计入），以及出售窗口顶部和向求购单出售窗口顶部的一张卡片（对应你出售所用的货币）。用到上限的 80% 起变为琥珀色，到达上限时变为红色。价值超过你全部上限的挂单会被拒绝。会超过上限的挂单是允许的，但要等较早的出售不再计入后才能成交，而向求购单出售若会超过上限，**出售**按钮会保持等待。少数几种物品，Laser Optics VI 和 Rocket Launcher V，在任何等级都无法出售：它们的最低价超过了最高等级一天能卖出的上限，或两名飞行员之间能流动的上限。它们仍留在出售窗口的列表里，显示为灰色，并附原因：“任何等级都无法出售此物品”。

挂单中的火箭、你领先的拍品中的火箭，以及你携带的火箭，都计入你最多能携带的某种火箭数量：不能通过挂单带上超过商店堆叠上限的火箭。

## 我的挂单与记录 {#my-listings-and-history}

**我的挂单**显示你的挂单位和每个挂单的状态（开放、已售出、已取消、已到期、已退回或已冻结），有**取消**按钮，有把你的价格与其他飞行员对该物品的要价并排比较的**图表按钮**，已结束的挂单有**重新挂单**，当同一物品的其他挂单要价更低时会出现**被压价**标记。到期的挂单会自动回到你的物品栏。**记录**以你最近 30 天的交易开头：你的出售和购买、收入和支出、你付出的费用与税、净结果、最佳成交、平均成交价和交易最多的物品，外加两张折线图：每日收入和累计结果（信用点和 Thulium 一次显示一种）。下面是你卖出、买入和赢得的东西的列表（含税）。游戏会把拍卖行的账本保存 90 天。你的求购单有自己的列表，**我的求购**，显示每张已满足多少、仍被冻结的价款、剩余时间和**取消**；记录会把一次满足显示为普通的出售或购买。

有东西卖出或你的求购单被满足时你会得到通知：一条提示、拍卖行的声音和新的余额，页面关闭时拍卖行的入口上还有一个角标。连续的成交只算一条提示。拍卖行有自己轻柔的声音，你在那里做的或发生在你身上的每件事（挂单、结束、成交、出价、被超过、得标、发布求购单、求购单被满足、卖给求购单）各有一个，并且跟随界面音量。

## 每小时的拍品 {#the-hourly-lots}

拍品是游戏自己的出售：弹药、火箭和 EMP Charge，每小时三个拍品（同时开放十二个），供人出价。它们是以低于商店的价格买到弹药的办法，也是一个销毁渠道：得标出价会被销毁。只有下面一日表里的拍品才会开出（绝不会是 x1 或 x4 弹药、Siphon Battery、商店出售的第 I 档火箭或特殊火箭）。火箭拍品是商店不出售的第 II、III 档火箭。**每个拍品都用信用点出价**，无论商店对这些商品要什么货币：商店以 Thulium 出售的商品的拍品（例如 x2 和 x3 弹药以及 EMP Charge）以该 Thulium 价格折合的信用点价值开出，按每 Thulium 200 信用点折算，所以你一点 Thulium 都没有也可以对任何拍品出价。无论你已经携带了什么，都可以对任何拍品出价：赢得的拍品完整归你，即使它会让你超过商店允许你购买的堆叠上限。

<!-- market-lots:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

- 每个 UTC 整点开启 3 个新拍品，每个都是不同的物品，每个开放 4 小时，所以同时开放 12 个。
- 每个世界都有自己的拍品：Alpha、Beta 和 Gamma 每小时都会各自开启这些拍品，同一时刻的物品各不相同，大小取决于该世界的飞行员。你只能查看、竞拍并赢得所飞行世界的拍品。市场和求购单由三个世界共用。
- 起拍价是商品商店价格的 20%。之后的每次出价必须比最高出价至少高 5%，并且至少多 100 信用点。
- 商店不出售的第 II 或 III 档火箭，起拍价是其价值（制造成本）的 20%。
- 你的出价会立即支付并被冻结。如果有人出价更高，会立即退还给你。
- 在拍品结束前最后 2 分钟 内出价，会把结束时间推迟到出价后 2 分钟，最多 5 次。
- 赢得的东西是用来飞行的，不是用来交易的：永远不可交易。得标出价会被销毁。无人出价的拍品不会售出，也不会让任何人花钱。
- 拍品的大小取决于最近 3 天内看过拍卖行的 5 级及以上飞行员人数：没有人时是表中大小的 10%，达到 30 人及以上则是完整大小，步长为弹药 500、火箭 50、EMP Charge 1。
- 赛季最后 6 小时内不再生成拍品。重置会取消仍在开放的拍品，所有出价都会退还。

<!-- market-lots:end -->

<!-- market-day:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| UTC 整点 | 拍品 | 完整大小 | 完整大小时的起拍价 |
| :--- | :--- | ---: | ---: |
| 00:00 | Scatter II | 450 | 126,180 信用点 |
| 00:00 | Advanced Plasma | 50,000 | 1,000,000 信用点 |
| 00:00 | Ultra Core | 10,000 | 400,000 信用点 |
| 01:00 | Advanced Plasma | 25,000 | 500,000 信用点 |
| 01:00 | Ultra Core | 50,000 | 2,000,000 信用点 |
| 01:00 | Scatter II | 450 | 126,180 信用点 |
| 02:00 | Lancet II | 4,450 | 1,247,780 信用点 |
| 02:00 | Advanced Plasma | 10,000 | 200,000 信用点 |
| 02:00 | EMP Charge | 5 | 100,000 信用点 |
| 03:00 | EMP Charge | 5 | 100,000 信用点 |
| 03:00 | Advanced Plasma | 50,000 | 1,000,000 信用点 |
| 03:00 | Lancet II | 4,450 | 1,247,780 信用点 |
| 04:00 | Ultra Core | 25,000 | 1,000,000 信用点 |
| 04:00 | Advanced Plasma | 25,000 | 500,000 信用点 |
| 04:00 | Rivet II | 4,450 | 1,247,780 信用点 |
| 05:00 | Rivet III | 550 | 495,880 信用点 |
| 05:00 | Advanced Plasma | 25,000 | 500,000 信用点 |
| 05:00 | EMP Charge | 5 | 100,000 信用点 |
| 06:00 | Advanced Plasma | 10,000 | 200,000 信用点 |
| 06:00 | Ultra Core | 50,000 | 2,000,000 信用点 |
| 06:00 | Ember III | 550 | 495,660 信用点 |
| 07:00 | Advanced Plasma | 50,000 | 1,000,000 信用点 |
| 07:00 | Ultra Core | 25,000 | 1,000,000 信用点 |
| 07:00 | Rivet III | 550 | 495,880 信用点 |
| 08:00 | Ember II | 4,450 | 1,247,780 信用点 |
| 08:00 | Advanced Plasma | 10,000 | 200,000 信用点 |
| 08:00 | EMP Charge | 5 | 100,000 信用点 |
| 09:00 | Ultra Core | 50,000 | 2,000,000 信用点 |
| 09:00 | Advanced Plasma | 25,000 | 500,000 信用点 |
| 09:00 | Lancet III | 150 | 135,240 信用点 |
| 10:00 | Scatter III | 550 | 495,880 信用点 |
| 10:00 | Advanced Plasma | 25,000 | 500,000 信用点 |
| 10:00 | EMP Charge | 5 | 100,000 信用点 |
| 11:00 | EMP Charge | 5 | 100,000 信用点 |
| 11:00 | Advanced Plasma | 50,000 | 1,000,000 信用点 |
| 11:00 | Lancet II | 4,450 | 1,247,780 信用点 |
| 12:00 | Advanced Plasma | 50,000 | 1,000,000 信用点 |
| 12:00 | Ultra Core | 25,000 | 1,000,000 信用点 |
| 12:00 | Scatter III | 550 | 495,880 信用点 |
| 13:00 | Lancet III | 150 | 135,240 信用点 |
| 13:00 | Advanced Plasma | 50,000 | 1,000,000 信用点 |
| 13:00 | Ultra Core | 10,000 | 400,000 信用点 |
| 14:00 | Ultra Core | 10,000 | 400,000 信用点 |
| 14:00 | Advanced Plasma | 50,000 | 1,000,000 信用点 |
| 14:00 | Ember II | 4,450 | 1,247,780 信用点 |
| 15:00 | Advanced Plasma | 25,000 | 500,000 信用点 |
| 15:00 | Ultra Core | 50,000 | 2,000,000 信用点 |
| 15:00 | Lancet III | 150 | 135,240 信用点 |
| 16:00 | Ultra Core | 50,000 | 2,000,000 信用点 |
| 16:00 | Advanced Plasma | 10,000 | 200,000 信用点 |
| 16:00 | Ember III | 550 | 495,660 信用点 |
| 17:00 | Rivet II | 4,450 | 1,247,780 信用点 |
| 17:00 | Advanced Plasma | 10,000 | 200,000 信用点 |
| 17:00 | EMP Charge | 5 | 100,000 信用点 |
| 18:00 | Advanced Plasma | 50,000 | 1,000,000 信用点 |
| 18:00 | Ultra Core | 25,000 | 1,000,000 信用点 |
| 18:00 | Scatter III | 550 | 495,880 信用点 |
| 19:00 | Ember III | 550 | 495,660 信用点 |
| 19:00 | Advanced Plasma | 25,000 | 500,000 信用点 |
| 19:00 | EMP Charge | 5 | 100,000 信用点 |
| 20:00 | Ultra Core | 25,000 | 1,000,000 信用点 |
| 20:00 | Advanced Plasma | 25,000 | 500,000 信用点 |
| 20:00 | Rivet II | 4,450 | 1,247,780 信用点 |
| 21:00 | Advanced Plasma | 25,000 | 500,000 信用点 |
| 21:00 | Ultra Core | 25,000 | 1,000,000 信用点 |
| 21:00 | Rivet III | 550 | 495,880 信用点 |
| 22:00 | Advanced Plasma | 10,000 | 200,000 信用点 |
| 22:00 | Ultra Core | 50,000 | 2,000,000 信用点 |
| 22:00 | Scatter II | 450 | 126,180 信用点 |
| 23:00 | EMP Charge | 5 | 100,000 信用点 |
| 23:00 | Advanced Plasma | 50,000 | 1,000,000 信用点 |
| 23:00 | Ember II | 4,450 | 1,247,780 信用点 |

<!-- market-day:end -->

使用拍卖行的飞行员很少时，拍品也很小，这样一小撮飞行员就不会每小时都看到成千上万发弹药；随着看的人变多，拍品会变大。

**用出价上限来出价。** 在出价窗口里打开“自动出价，直到出价上限”，然后输入你最多愿意付的数额。这样拍卖行就会替你出价：它先按拍品接受的最低出价出价，每当有人压过你，它就再出价，每次只比最高价高出最小加价幅度，直到你的出价上限，不会更高。你领先时的出价是刚好压过次高出价上限的最低价，而不是你的出价上限：在以 100 起拍的拍品上，上限分别为 500 和 800 信用点时，上限高的一方以 600 领先，而不是 800。两个上限相同，先设定的获胜。你的出价上限在设定时就会从钱包里全额冻结，所以自动出价不会因为钱不够而失败；拍品结束时你只付得标出价，其余退回；如果有人超过你的上限，全额会立刻退回，并且你会收到通知。在你领先的拍品上，“出价上限”按钮可以随时提高你的上限，也可以把它降到你当前的出价为止。设定出价上限不算出价，但延长规则会把每一次出价都算进去，拍卖行替你做的出价也一样。设定出价上限有自己轻柔的声音，跟随音效音量。

## 赛季与重置 {#the-season-and-the-wipe}

拍卖行跟随赛季（见[重置时间线](/wiki/03-Mechanics/Wipe-Timeline.md)）。最后两天没有费用。从第 30 天起，也就是重置的五分钟倒计时开始时，它关闭：不能挂单、购买、求购或出价，当时结束的拍品会被取消并退还出价，你仍然可以取消自己的挂单。挂单不会持续到赛季结束之后。

重置时，**每个开放的挂单都会回到卖家手中**，成为散件，然后重置会像删除其他散件一样把它们删除（只有你放进[运输储藏库](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-)的东西会留下）：所以想留下的东西，要么卖掉，要么取消后放进储藏库。仍在开放的拍品会被取消，出价会退还。你开放的求购单也会结束：它们仍冻结的价款会全额退回你的钱包，押金则损失。信用点和 Thulium 同样不会被重置，直到[上限](/wiki/03-Mechanics/Wipe-Timeline.md#the-caps)：从拍品出价和求购单退回你钱包的钱，会在应用上限之前计入。

## 拍卖行不能给你的 {#what-the-auction-does-not-give-you}

拍卖行是用来交易你赚来的东西的，它对自己的局限很坦率。

- **卖掉落物不是刷钱的办法。**外星人的原始掉落只有资源，价值只有同一个 5 级狩猎小时击杀所得的 0.4% 到 0.9%。市场给新飞行员的，是他的任务发放而他又用不上的装备（只有一次）、挑战任务的资源、虫群首领的箱子，以及他自己制作的东西。
- **没有经销商。**求购单属于某位飞行员，由他自己的钱担保：拍卖行不会以任何价格向你购买。飞行员写明想买什么、出多少钱的求购单，给卖家一个永远在的买家，也给买材料、在装配站制作装备再卖掉的手工匠一个订购材料的办法；求购单也可能在等卖家，或到期并销毁它的押金。它们不改变第一点。
- **商店的装备不是用来转卖的。**你在商店买的装备不能在拍卖行再次出售：这包括 Quantum Laser I 和 II、Light 和 Basic Shield Core、Engine I 和 II、电池和推进器的第一阶、商店出售的增幅器，以及买来的弹药。一位飞行员手里唯一可交易的 Quantum Laser II，就是任务发放一次的那一个。商店本身会回购你在店里买的、且尚未装备的单位，价格是其标价的一部分（你的 **Commerce** 技能越高，价格略高），其他一概不收：你赚来的、制作的、从其他飞行员那里买的或别人送的，都不会回购。
- **板材来自任务。**市场上的 Velkonite 和 Orvium Reinforced Plate 是挑战任务发放的那些。锻造厂的板材不在其中，否则它们会成为市场上最大的商品。

如果某个挂单看起来不对，请按通常的方式举报：游戏管理员可以搁置挂单、退回挂单、暂停拍卖行，或禁止某位飞行员使用它，每一次这样的操作都会被记录。
