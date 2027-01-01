<!-- wiki-i18n source: 2f87816823bffe40 -->
<!-- wiki-i18n title: 地下城 -->
# 地下城 {#dungeons}

<!-- wiki-search: dungeon; dungeons; gate; gates; clan gate; clan gates; clan dungeon; summon; warlord; gate warlord; boss; maze; loot zone; chest; card; vote; stage; instance; gate delta; gate epsilon; gate zeta; gate eta; gate theta; gate iota; gate goombah; gate pirate; gate crystalys; portal; clan portal; join; clan gate alerts; clan dungeon window; clan dungeon alerts; dungeon goombah; dungeon pirate; dungeon crystalys; dungeon warlord; 75 percent; three quarters; start room; fog; guards; locked room; boss room; booster; boosters; swarm assist; focus most wanted; zone of chaos; rocket barrage; 地下城; 地下城; 战争领主; 迷宫; 阶段; 战利品区域; 卡牌; 传送门; 战队传送门; 增益; 迷雾; 守卫; 起始房间; 上锁的房间; 虫群支援; 混沌区域; 战队地下城提醒; 战队地下城; 战队地下城提醒; 四分之三; 百分之七十五; radiation donut; donut; 辐射甜甜圈 -->

**地下城**是一座封闭的迷宫，尽头有一名**战争领主**（0.5.2 之前游戏中称它为迷宫之门）。[战队](/wiki/03-Mechanics/Clans.md)的副队长或队长用战队银行的资金开启一座，战队成员随后组成一个[小队](/wiki/03-Mechanics/Groups.md)一同飞入。他们杀穿迷宫里的外星人，开启战利品区域并从每个区域中选一张卡牌，然后击败战争领主。所有人作为同一个小队飞行，而火箭的范围伤害不会放过小队：Ember、Scatter 或 N.U.K.E. 的爆炸，以及 N.U.K.E. 留下的辐射区，都会以其对其他舰船所造成伤害的一半来伤害你和你的小队成员。所以开火前要留意方向（参见[小队](/wiki/03-Mechanics/Groups.md#rules-of-engagement)）。参与战斗的飞行员会在战争领主倒下时，按下方限制获得报酬。地下城位于战队页面的**地下城**标签页。

地下城只与外星人作战：里面无法攻击任何人，包括战队成员。外星人倒下时会支付报酬，就像它们所仿照的游戏中的外星人一样（[外星人的报酬](#what-the-aliens-pay)）。通关报酬来自战争领主，所以想拿到通关报酬，唯一的办法是在它倒下时身处战斗之中。

地下城不是[单人星门](/wiki/03-Mechanics/Solo-Gates.md)。单人星门是只有你一人飞入的竞技场，用你从能量具现器中找到的部件打开；两者的规则、报酬和限制各不相同。

## 概览 {#at-a-glance}

<!-- dungeons-glance:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **开放**：从赛季第 1 天起
- **谁来开启地下城**：副队长或队长，费用从战队银行扣除
- **小队**：战队成员 3 至 10 名，编成一个小队
- **每日地下城数**：每个战队每个 UTC 日 6 座，同一时间只开一座
- **同时存在的地下城**：每个世界 6 座
- **地图**：Gate Delta, Gate Epsilon, Gate Zeta, Gate Eta, Gate Theta, Gate Iota
- **迷宫**：8 种；开启地下城时随机选一种
- **首领房间**：消灭 75% 的 Crystalys 及其 Twin（向上取整），并占领每个战利品区域后开启
- **集合**：10 分钟 用于集合和开始。无人开始的地下城会关闭，费用退回战队银行
- **时间限制**：从开始起 阶段 1: 95 分钟, 阶段 2: 130 分钟, 阶段 3: 165 分钟, 腐化地牢: 200 分钟。时间用完，地下城失败且通关不发放任何报酬
- **无人时**：地下城内 3 分钟 无人则失败
- **战争领主倒下后**：地下城会为城内的飞行员保持开启 2 分钟
- **返回**：离开或被击毁的飞行员可以随时飞回，次数不限，两次之间至少间隔 20 秒

<!-- dungeons-glance:end -->

## 一局的流程 {#how-a-run-goes}

1. **召唤。** 在地下城标签页，[副队长或队长](/wiki/03-Mechanics/Clans.md#hierarchy-roles)选择一个阶段并按下**召唤**。费用从[战队银行](/wiki/03-Mechanics/Clans.md#clan-economy-taxation)扣除，这座地下城会分到上面列表中的一张地图。无人开始的地下城会关闭，费用退回银行。
2. **进入。** 战队成员在飞行时于战队窗口按下**进入**，或通过战队传送门跃迁，或在提醒卡片上按下**加入**（见“进入”）。所有人都降落在起始房间，里面的飞行员就是这座地下城的小队。
3. **开始。** 起始房间是迷宫一端的一个小房间，地下城集结期间它的舱门是关着的。里面没有外星人，所以可以安心等待。当这座地下城等待的每一名飞行员都进入、小队人数也足够时，地下城会**自动开始**。它等待的是在线、未离开、且在已进入的飞行员小队里的战队成员，小队满员时会立刻开始。开启这座地下城的飞行员或一名干部可以按下**开始**，只要人数够，就能带着已在里面的飞行员提前出发。离开的飞行员不再被等待；还没进来就退出了小队或已离线的飞行员也不再被等待。地下城开始后，舱门会永久打开，此后只有原本已在里面的飞行员可以回来。
4. **杀穿迷宫。** 你从迷宫的一端进入，战争领主在另一端的上锁房间里等候。迷宫一片漆黑：你只能看到小队探索过的地方和小队飞船附近。外星人在走廊里成群等候，飞行员一飞进它们所在的那段走廊，那一群就会出现，然后在迷宫里追击小队。
5. **开启战利品区域。** 迷宫中的圆环标记出这些区域。守住一个，小队就会为一张卡牌投票，这张卡牌会与战争领主的报酬一起发放。只有占领每个区域后，战争领主房间的舱门才会打开。
6. **解锁首领房间。** 摧毁迷宫内四分之三的 Crystalys 及其 Twin，并占领每个战利品区域，战争领主房间的舱门就会打开。在此之前，战争领主无法受到伤害。其他外星人会留在原地，你也可以消灭它们。
7. **击败战争领主。** 打破它的护盾和船体，并应对它的技能。它倒下时，这座地下城就通关了。
8. **领取报酬。** 报酬在战争领主倒下的那一刻发放。这座地下城会为里面的飞行员再开放一小会儿，然后关闭。

## 进入 {#entering}

要进入一座地下城，你需要一艘**飞行中的飞船**，所以先点击**开始游戏**，再打开战队窗口，还需要一个里面有足够多战队成员的[小队](/wiki/03-Mechanics/Groups.md)。你还需要达到该阶段要求的**等级**，并且不能已经身处另一座地下城里。地下城的小队有人数上限：满员后，其他人无法再进入。

由副队长或队长开启地下城，战队同一时间只能开一座，且每天不超过规定的次数。战队银行必须有足够的费用。战队只有在通关前一个阶段之后，才能开启下一个阶段。

在地下城里无法更换世界，Jump CPU 和 Base CPU 也无法使用。战队地下城窗口里的**离开**按钮会送你出去。它会先请你确认，但战争领主倒下之后，你会直接离开。离开或被摧毁的飞行员可以再飞回来；**概览**下的列表说明可以回来几次，以及两次之间要等多久。

### 战队传送门与提醒 {#the-clan-portal-and-the-call}

一座地下城开启时，战队会在每家公司的主基地地图（`M-1`、`T-1` 和 `G-1`）上，在空间站安全区稍外的位置获得一个通往它的**传送门**。只有战队的飞行员能看到它：对其他所有人来说它并不存在。它没有自己的安全区。飞到它旁边，像使用其他传送门一样跃迁，它就会按**进入**的规则把你送进地下城里：飞行中的飞船、战队成员足够多的小队、该阶段要求的等级，以及小队里的空位。地下城开始之后，只有原本已在里面的飞行员能使用它。地下城结束时，传送门就消失了。

当你战队的地下城正在集结、而你在别处飞行时，你会收到一条**提醒**：飞行画面顶部的一张卡片，并伴有声音。它会告诉你是谁开启了地下城、里面有多少飞行员，以及这座地下城还会开放多久。按下**加入**会把你送进去，就像“地下城”标签页上的**进入**，你离开这座地下城后，飞船会回到原来的位置。你的小队人数太少时，加入是灰色的。**稍后再说**会隐藏这座地下城的卡片。如果你的小队已经在里面、地下城正在等你，卡片会这样说明。卡片会发给正在飞行的战队飞行员（停靠在空间站的不会收到），并且要达到该阶段要求的等级。你可以在“设置 › 常规 › 小队”中用**战队地下城提醒**关闭这张卡片和它的声音。

### 战队地下城窗口 {#the-clan-dungeon-window}

在地下城里，这一局有自己的窗口，**战队地下城**。它显示已用时间和剩余时间、有多少外星人在飞以及已摧毁多少，小队现在该做什么（探索迷宫、守住区域、找到首领、摧毁四分之三的 Crystalys 及其 Twin 并占领每个战利品区域、击败战争领主），你站在区域里时的占领条，战争领主的技能及其倒计时，以及**离开**按钮。它和其他窗口一样：拖动标题栏移动它，用角落的红灯关闭它。你进入一座地下城时它会自动打开，每座地下城一次：如果你关掉它，它会一直关到下一座地下城。你在地下城里时，工具栏上有一个**战队地下城**按钮。窗口关闭时，战争领主即将开始或正在生效的技能会显示为一条单行条带，带有名称和倒计时。点击条带即可重新打开窗口。 当奖励投票或增益选择仍开着、而它的窗口已关闭时，战队地下城窗口里会有一行对应它，显示倒计时和一个**选择**按钮，点击即可重新打开。

## 阶段 {#the-stages}

一座地下城有一个阶段，阶段就是它的难度。阶段越高，外星人越结实、打得越狠，报酬也越多。表中的倍数是外星人的。伤害指的是它们的激光和火箭。战争领主不遵循这张表：每个阶段它都有自己的数值，见下文。表里还写着一个阶段比第一阶段多派出多少外星人。**费用**在地下城开启时从战队银行扣除。

<!-- dungeons-stages:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| 阶段 | 需求 | 外星人的船体和护盾 | 外星人数量 | 外星人的伤害 | 地下城的价格（信用点，由战队银行支付） |
| :--- | :--- | ---: | ---: | ---: | ---: |
| **阶段 1** | 6 级起 | ×1 | ×1 | ×1 | 500,000 |
| **阶段 2** | 7 级起 | ×1.5 | ×1 | ×1.5 | 1,000,000 |
| **阶段 3** | 8 级起 | ×2 | ×1 | ×2 | 2,000,000 |
| **腐化地牢** | 9 级起 | ×2.5 | ×1 | ×4 | 4,000,000 |

<!-- dungeons-stages:end -->

## 迷宫 {#the-maze}

每座地下城都是一张专属地图上的封闭迷宫，是上面列表中的某一张地图，而迷宫是几种布局之一。迷宫铺满整张地图，从边到边：由房间和走廊组成的网格，墙壁是实心的。飞船无法穿过墙壁，墙壁还会挡住射击，所以它是掩体。陨石从上方落下，墙壁挡不住它。

**房间与舱门。** 你降落的起始房间，以及远端的战争领主房间，各有一道舱门。关闭的舱门对飞船、射击和外星人来说都是一堵墙。起始舱门在地下城开始时打开。战争领主的舱门保持上锁，直到四分之三的 Crystalys 及其 Twin 被摧毁且每个战利品区域都被占领（见[上锁的房间](#the-locked-room)）。两者之间，迷宫里每个战利品区域都有一间战利品房间。

**迷雾。** 迷宫一片漆黑。飞行时，你只能看到小队去过的地方，以及小队每艘飞船周围一小段距离内的墙壁和外星人。只要你们当中有人进入，这个房间就算已探索。小地图也是如此：它是整层楼的地图，随着小队的探索逐渐填满，上面有入口、战争领主的舱门、你们找到的区域，以及找到之后的战争领主。你自己小队的飞行员始终会显示。

## 外星人 {#the-aliens}

四种外星人守卫着迷宫。它们在走廊里成群等候，从不待在房间里，飞行员一飞进它们所在的那段走廊，那一群就会出现。飞行员没去过的地方，地图上什么也没有，所以在你到达之前，墙后迷宫深处不会有任何一群在等你。一群不会等空位：无论已经有多少外星人在外面，它在同一时刻就出现在地图上。一段走廊里只有一群，所以你飞进的那一段只会遇到一群，而不是几群的总和（十人小队的群数比走廊段数多，在那里有一段会有两群，两群会一起出现）。已经出现的一群不会等你：它会在迷宫里追击小队，而一群如果丢失了所有人，就会回到出现的地方并恢复。一群只出现一次：被你摧毁的不会回来，被你飞离的会留在地图上。战利品区域的各波外星人则不同：地下城同一时间只会让一定数量的外星人在空中，这个数量随小队人数增长，所以会超过上限的一波要等空位，而你摧毁一群之后，下一波才能进来。小队越大，遇到的外星人按比例越多，越小则越少，而且每种外星人至少有一个。

<!-- dungeons-population:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| 外星人，按 5 人小队计 | 阶段 1 | 阶段 2 | 阶段 3 | 腐化地牢 |
| :--- | ---: | ---: | ---: | ---: |
| Dungeon Goombah | 156 | 156 | 156 | 156 |
| Dungeon Pirate | 34 | 34 | 34 | 34 |
| Dungeon Crystalys | 34 | 34 | 34 | 34 |
| Dungeon Crystalys Twin | 11 | 11 | 11 | 11 |
| 合计 | 235 | 235 | 235 | 235 |
| 开启首领房间所需 | 34 | 34 | 34 | 34 |
| 战利品区域的一波 | 12 × Dungeon Goombah 和 1 × Dungeon Crystalys | 12 × Dungeon Goombah 和 1 × Dungeon Crystalys | 12 × Dungeon Goombah 和 1 × Dungeon Crystalys | 12 × Dungeon Goombah 和 1 × Dungeon Crystalys |

- **战利品区域的一波会等空位**：小队中每名飞行员有 10 个存活，或总共有 70 个存活时

<!-- dungeons-population:end -->

下面逐种列出。船体和护盾是常规数值乘以该列阶段的倍率。

<!-- dungeons-enemies:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

### Dungeon Goombah

- **外观**：Goombah
- **成群飞行，每群**：6
- **报酬与掉落参照**：Goombah

|  | 阶段 1 | 阶段 2 | 阶段 3 | 腐化地牢 |
| :--- | ---: | ---: | ---: | ---: |
| 船体 | {{guide:vitals.hull@Dungeon Goombah}} | {{guide:vitals.hull*1.5@Dungeon Goombah}} | {{guide:vitals.hull*2@Dungeon Goombah}} | {{guide:vitals.hull*2.5@Dungeon Goombah}} |
| 护盾 | {{guide:vitals.shield@Dungeon Goombah}} | {{guide:vitals.shield*1.5@Dungeon Goombah}} | {{guide:vitals.shield*2@Dungeon Goombah}} | {{guide:vitals.shield*2.5@Dungeon Goombah}} |
| 激光伤害 （每秒一轮齐射） | {{guide:vitals.dps@Dungeon Goombah}} | {{guide:vitals.dps*1.5@Dungeon Goombah}} | {{guide:vitals.dps*2@Dungeon Goombah}} | {{guide:vitals.dps*4@Dungeon Goombah}} |
| 速度 | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} |
| 激光射程 | 800 | 800 | 800 | 800 |
| 仇恨范围 | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} |
| 报酬与掉落，原版的倍数 | ×1 | ×1.5 | ×2 | ×2.5 |
| 每次击毁的信用点 | {{guide:spoils.pay.credits@Goombah#1}} | {{guide:spoils.pay.credits*1.5@Goombah#1}} | {{guide:spoils.pay.credits*2@Goombah#1}} | {{guide:spoils.pay.credits*2.5@Goombah#1}} |
| 每次击毁的Thulium | {{guide:spoils.pay.thulium@Goombah#1}} | {{guide:spoils.pay.thulium*1.5@Goombah#1}} | {{guide:spoils.pay.thulium*2@Goombah#1}} | {{guide:spoils.pay.thulium*2.5@Goombah#1}} |
| 每次击毁的经验值 | {{guide:spoils.pay.experience@Goombah#1}} | {{guide:spoils.pay.experience*1.5@Goombah#1}} | {{guide:spoils.pay.experience*2@Goombah#1}} | {{guide:spoils.pay.experience*2.5@Goombah#1}} |
| 每次击毁的荣誉 | {{guide:spoils.pay.honor@Goombah#1}} | {{guide:spoils.pay.honor*1.5@Goombah#1}} | {{guide:spoils.pay.honor*2@Goombah#1}} | {{guide:spoils.pay.honor*2.5@Goombah#1}} |

### Dungeon Pirate

- **外观**：Pirate Boss
- **成群飞行，每群**：2
- **报酬与掉落参照**：Pirate Boss
- **火箭**：每 5 秒 一枚直射火箭，射程 1,100 单位

|  | 阶段 1 | 阶段 2 | 阶段 3 | 腐化地牢 |
| :--- | ---: | ---: | ---: | ---: |
| 船体 | {{guide:vitals.hull@Dungeon Pirate}} | {{guide:vitals.hull*1.5@Dungeon Pirate}} | {{guide:vitals.hull*2@Dungeon Pirate}} | {{guide:vitals.hull*2.5@Dungeon Pirate}} |
| 护盾 | {{guide:vitals.shield@Dungeon Pirate}} | {{guide:vitals.shield*1.5@Dungeon Pirate}} | {{guide:vitals.shield*2@Dungeon Pirate}} | {{guide:vitals.shield*2.5@Dungeon Pirate}} |
| 激光伤害 （每秒一轮齐射） | {{guide:vitals.dps@Dungeon Pirate}} | {{guide:vitals.dps*1.5@Dungeon Pirate}} | {{guide:vitals.dps*2@Dungeon Pirate}} | {{guide:vitals.dps*4@Dungeon Pirate}} |
| 火箭伤害 | {{guide:behaviour.ability:rocket.damage@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*1.5@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*2@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*4@Dungeon Pirate}} |
| 速度 | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} |
| 激光射程 | 700 | 700 | 700 | 700 |
| 仇恨范围 | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} |
| 报酬与掉落，原版的倍数 | ×1 | ×1.5 | ×2 | ×2.5 |
| 每次击毁的信用点 | {{guide:spoils.pay.credits@Pirate Boss#1}} | {{guide:spoils.pay.credits*1.5@Pirate Boss#1}} | {{guide:spoils.pay.credits*2@Pirate Boss#1}} | {{guide:spoils.pay.credits*2.5@Pirate Boss#1}} |
| 每次击毁的Thulium | {{guide:spoils.pay.thulium@Pirate Boss#1}} | {{guide:spoils.pay.thulium*1.5@Pirate Boss#1}} | {{guide:spoils.pay.thulium*2@Pirate Boss#1}} | {{guide:spoils.pay.thulium*2.5@Pirate Boss#1}} |
| 每次击毁的经验值 | {{guide:spoils.pay.experience@Pirate Boss#1}} | {{guide:spoils.pay.experience*1.5@Pirate Boss#1}} | {{guide:spoils.pay.experience*2@Pirate Boss#1}} | {{guide:spoils.pay.experience*2.5@Pirate Boss#1}} |
| 每次击毁的荣誉 | {{guide:spoils.pay.honor@Pirate Boss#1}} | {{guide:spoils.pay.honor*1.5@Pirate Boss#1}} | {{guide:spoils.pay.honor*2@Pirate Boss#1}} | {{guide:spoils.pay.honor*2.5@Pirate Boss#1}} |

### Dungeon Crystalys

- **外观**：Crystalys
- **成群飞行，每群**：2
- **报酬与掉落参照**：Crystalys

|  | 阶段 1 | 阶段 2 | 阶段 3 | 腐化地牢 |
| :--- | ---: | ---: | ---: | ---: |
| 船体 | {{guide:vitals.hull@Dungeon Crystalys}} | {{guide:vitals.hull*1.5@Dungeon Crystalys}} | {{guide:vitals.hull*2@Dungeon Crystalys}} | {{guide:vitals.hull*2.5@Dungeon Crystalys}} |
| 护盾 | {{guide:vitals.shield@Dungeon Crystalys}} | {{guide:vitals.shield*1.5@Dungeon Crystalys}} | {{guide:vitals.shield*2@Dungeon Crystalys}} | {{guide:vitals.shield*2.5@Dungeon Crystalys}} |
| 激光伤害 （每秒一轮齐射） | {{guide:vitals.dps@Dungeon Crystalys}} | {{guide:vitals.dps*1.5@Dungeon Crystalys}} | {{guide:vitals.dps*2@Dungeon Crystalys}} | {{guide:vitals.dps*4@Dungeon Crystalys}} |
| 速度 | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} |
| 激光射程 | 900 | 900 | 900 | 900 |
| 仇恨范围 | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} |
| 报酬与掉落，原版的倍数 | ×1 | ×1.5 | ×2 | ×2.5 |
| 每次击毁的信用点 | {{guide:spoils.pay.credits@Crystalys#1}} | {{guide:spoils.pay.credits*1.5@Crystalys#1}} | {{guide:spoils.pay.credits*2@Crystalys#1}} | {{guide:spoils.pay.credits*2.5@Crystalys#1}} |
| 每次击毁的Thulium | {{guide:spoils.pay.thulium@Crystalys#1}} | {{guide:spoils.pay.thulium*1.5@Crystalys#1}} | {{guide:spoils.pay.thulium*2@Crystalys#1}} | {{guide:spoils.pay.thulium*2.5@Crystalys#1}} |
| 每次击毁的经验值 | {{guide:spoils.pay.experience@Crystalys#1}} | {{guide:spoils.pay.experience*1.5@Crystalys#1}} | {{guide:spoils.pay.experience*2@Crystalys#1}} | {{guide:spoils.pay.experience*2.5@Crystalys#1}} |
| 每次击毁的荣誉 | {{guide:spoils.pay.honor@Crystalys#1}} | {{guide:spoils.pay.honor*1.5@Crystalys#1}} | {{guide:spoils.pay.honor*2@Crystalys#1}} | {{guide:spoils.pay.honor*2.5@Crystalys#1}} |

### Dungeon Crystalys Twin

- **外观**：Crystalys，体型 1.4 倍
- **成群飞行，每群**：1
- **报酬与掉落参照**：Crystalys

|  | 阶段 1 | 阶段 2 | 阶段 3 | 腐化地牢 |
| :--- | ---: | ---: | ---: | ---: |
| 船体 | {{guide:vitals.hull@Dungeon Crystalys Twin}} | {{guide:vitals.hull*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.hull*2@Dungeon Crystalys Twin}} | {{guide:vitals.hull*2.5@Dungeon Crystalys Twin}} |
| 护盾 | {{guide:vitals.shield@Dungeon Crystalys Twin}} | {{guide:vitals.shield*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.shield*2@Dungeon Crystalys Twin}} | {{guide:vitals.shield*2.5@Dungeon Crystalys Twin}} |
| 激光伤害 （每秒一轮齐射） | {{guide:vitals.dps@Dungeon Crystalys Twin}} | {{guide:vitals.dps*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.dps*2@Dungeon Crystalys Twin}} | {{guide:vitals.dps*4@Dungeon Crystalys Twin}} |
| 速度 | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} |
| 激光射程 | 900 | 900 | 900 | 900 |
| 仇恨范围 | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} |
| 报酬与掉落，原版的倍数 | ×2 | ×3 | ×4 | ×5 |
| 每次击毁的信用点 | {{guide:spoils.pay.credits*2@Crystalys#1}} | {{guide:spoils.pay.credits*3@Crystalys#1}} | {{guide:spoils.pay.credits*4@Crystalys#1}} | {{guide:spoils.pay.credits*5@Crystalys#1}} |
| 每次击毁的Thulium | {{guide:spoils.pay.thulium*2@Crystalys#1}} | {{guide:spoils.pay.thulium*3@Crystalys#1}} | {{guide:spoils.pay.thulium*4@Crystalys#1}} | {{guide:spoils.pay.thulium*5@Crystalys#1}} |
| 每次击毁的经验值 | {{guide:spoils.pay.experience*2@Crystalys#1}} | {{guide:spoils.pay.experience*3@Crystalys#1}} | {{guide:spoils.pay.experience*4@Crystalys#1}} | {{guide:spoils.pay.experience*5@Crystalys#1}} |
| 每次击毁的荣誉 | {{guide:spoils.pay.honor*2@Crystalys#1}} | {{guide:spoils.pay.honor*3@Crystalys#1}} | {{guide:spoils.pay.honor*4@Crystalys#1}} | {{guide:spoils.pay.honor*5@Crystalys#1}} |

<!-- dungeons-enemies:end -->

## 战争领主 {#the-warlord}

战争领主在迷宫远端的房间里等候，它倒下时会支付通关报酬。与其他外星人不同，它本身的击毁不另付报酬。它是一只长到巨大的 Crystalys。它的船体和护盾随小队人数增长：进入的飞行员越多，它就越结实，按比例计算。无论门是关着还是开着，它都不会离开自己的房间：它待在房间的墙壁之内，不会在走廊里追猎。门外的飞行员最多只能把它引到房间的边缘，而它仍会隔着敞开的门，向激光够得到的一切开火。它一次只使用一个技能，顺序随机，每个技能有自己的冷却时间。 从阶段 2 起，它的激光会同时射击两名飞行员：它能看到的最近的两名飞行员各自承受完整的一轮齐射。

<!-- dungeons-boss:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **外观**：Crystalys，体型 3 倍
- **护盾回复**：每秒 3,000，在 15 秒 未受伤后

|  | 阶段 1 | 阶段 2 | 阶段 3 | 腐化地牢 |
| :--- | ---: | ---: | ---: | ---: |
| 船体 | {{guide:vitals.hull@Dungeon Warlord}} | {{guide:vitals.hull*1.5@Dungeon Warlord}} | {{guide:vitals.hull*2.5@Dungeon Warlord}} | {{guide:vitals.hull*3.5@Dungeon Warlord}} |
| 护盾 | {{guide:vitals.shield@Dungeon Warlord}} | {{guide:vitals.shield*1.5@Dungeon Warlord}} | {{guide:vitals.shield*2.5@Dungeon Warlord}} | {{guide:vitals.shield*3.5@Dungeon Warlord}} |
| 激光伤害 （每秒一轮齐射） | {{guide:vitals.dps*0.875~1.125@Dungeon Warlord}} | 对 2 名飞行员各 {{guide:vitals.dps*1.3125~1.6875@Dungeon Warlord}} | 对 2 名飞行员各 {{guide:vitals.dps*1.75~2.25@Dungeon Warlord}} | 对 2 名飞行员各 {{guide:vitals.dps*2.45~3.15@Dungeon Warlord}} |
| 速度 | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} |
| 激光射程 | 1,100 | 1,100 | 1,100 | 1,100 |

上面的船体和护盾按 5 人小队计。它们随小队人数增长：这是战争领主的船体与护盾之和，取决于地下城开始时小队中的飞行员人数。

| 小队中的飞行员 | 阶段 1 | 阶段 2 | 阶段 3 | 腐化地牢 |
| :--- | ---: | ---: | ---: | ---: |
| 3 | {{guide:vitals.hull*0.6@Dungeon Warlord}} + {{guide:vitals.shield*0.6@Dungeon Warlord}} | {{guide:vitals.hull*0.9@Dungeon Warlord}} + {{guide:vitals.shield*0.9@Dungeon Warlord}} | {{guide:vitals.hull*1.5@Dungeon Warlord}} + {{guide:vitals.shield*1.5@Dungeon Warlord}} | {{guide:vitals.hull*2.1@Dungeon Warlord}} + {{guide:vitals.shield*2.1@Dungeon Warlord}} |
| 4 | {{guide:vitals.hull*0.8@Dungeon Warlord}} + {{guide:vitals.shield*0.8@Dungeon Warlord}} | {{guide:vitals.hull*1.2@Dungeon Warlord}} + {{guide:vitals.shield*1.2@Dungeon Warlord}} | {{guide:vitals.hull*2@Dungeon Warlord}} + {{guide:vitals.shield*2@Dungeon Warlord}} | {{guide:vitals.hull*2.8@Dungeon Warlord}} + {{guide:vitals.shield*2.8@Dungeon Warlord}} |
| 5 | {{guide:vitals.hull@Dungeon Warlord}} + {{guide:vitals.shield@Dungeon Warlord}} | {{guide:vitals.hull*1.5@Dungeon Warlord}} + {{guide:vitals.shield*1.5@Dungeon Warlord}} | {{guide:vitals.hull*2.5@Dungeon Warlord}} + {{guide:vitals.shield*2.5@Dungeon Warlord}} | {{guide:vitals.hull*3.5@Dungeon Warlord}} + {{guide:vitals.shield*3.5@Dungeon Warlord}} |
| 6 | {{guide:vitals.hull*1.2@Dungeon Warlord}} + {{guide:vitals.shield*1.2@Dungeon Warlord}} | {{guide:vitals.hull*1.8@Dungeon Warlord}} + {{guide:vitals.shield*1.8@Dungeon Warlord}} | {{guide:vitals.hull*3@Dungeon Warlord}} + {{guide:vitals.shield*3@Dungeon Warlord}} | {{guide:vitals.hull*4.2@Dungeon Warlord}} + {{guide:vitals.shield*4.2@Dungeon Warlord}} |
| 7 | {{guide:vitals.hull*1.4@Dungeon Warlord}} + {{guide:vitals.shield*1.4@Dungeon Warlord}} | {{guide:vitals.hull*2.1@Dungeon Warlord}} + {{guide:vitals.shield*2.1@Dungeon Warlord}} | {{guide:vitals.hull*3.5@Dungeon Warlord}} + {{guide:vitals.shield*3.5@Dungeon Warlord}} | {{guide:vitals.hull*4.9@Dungeon Warlord}} + {{guide:vitals.shield*4.9@Dungeon Warlord}} |
| 8 | {{guide:vitals.hull*1.6@Dungeon Warlord}} + {{guide:vitals.shield*1.6@Dungeon Warlord}} | {{guide:vitals.hull*2.4@Dungeon Warlord}} + {{guide:vitals.shield*2.4@Dungeon Warlord}} | {{guide:vitals.hull*4@Dungeon Warlord}} + {{guide:vitals.shield*4@Dungeon Warlord}} | {{guide:vitals.hull*5.6@Dungeon Warlord}} + {{guide:vitals.shield*5.6@Dungeon Warlord}} |
| 9 | {{guide:vitals.hull*1.8@Dungeon Warlord}} + {{guide:vitals.shield*1.8@Dungeon Warlord}} | {{guide:vitals.hull*2.7@Dungeon Warlord}} + {{guide:vitals.shield*2.7@Dungeon Warlord}} | {{guide:vitals.hull*4.5@Dungeon Warlord}} + {{guide:vitals.shield*4.5@Dungeon Warlord}} | {{guide:vitals.hull*6.3@Dungeon Warlord}} + {{guide:vitals.shield*6.3@Dungeon Warlord}} |
| 10 | {{guide:vitals.hull*2@Dungeon Warlord}} + {{guide:vitals.shield*2@Dungeon Warlord}} | {{guide:vitals.hull*3@Dungeon Warlord}} + {{guide:vitals.shield*3@Dungeon Warlord}} | {{guide:vitals.hull*5@Dungeon Warlord}} + {{guide:vitals.shield*5@Dungeon Warlord}} | {{guide:vitals.hull*7@Dungeon Warlord}} + {{guide:vitals.shield*7@Dungeon Warlord}} |

<!-- dungeons-boss:end -->

### 上锁的房间 {#the-locked-room}

战争领主房间的舱门从地下城开启那一刻起就是关着的，关着的时候战争领主无法受到伤害：激光、火箭和爆炸都碰不到它，它也不会使用任何技能。当创建这座地下城时一同生成的 **Crystalys 及其 Twin 中有四分之三**被摧毁后（向上取整；上面的外星人表按 5 人小队计算，最后一行写明需要多少），舱门会永久打开。舱门还会等待战利品区域：**必须占领迷宫中的每个战利品区域**，当区域的据守进度条填满且投票开启时，该区域即算占领（见[战利品区域](#loot-zones)）。只有两个条件都满足，舱门才会打开。计入的是迷宫各群中的 Crystalys 和 Twin，无论是谁摧毁的。一群只有在飞行员飞进它所在的那段走廊时才会出现，所以小队必须找到足够多的群才能打开舱门。其他外星人、战利品区域的波次、战争领主召唤的 Goombah 和战争领主本身都不计入开门条件。

战队地下城窗口会数出还要摧毁多少个它们才能打开房间，并用一个标签说明战争领主无法受到伤害，房间解锁时会有一条消息告诉你。尚未出现的一群整群都算，所以小队必须在迷宫里找到 Crystalys 及其 Twin，并飞进它们所在的走廊。**其他外星人不会在舱门打开时消失。**它们留在迷宫里，飞行员飞进它们所在的走廊时出现，并且可以像以前一样被摧毁，所以愿意的小队可以在与战争领主交战前把它们全部消灭：窗口里的外星人计数会一直数到创建这座地下城时的全部外星人，一个不剩时显示为满。它们倒下时会支付报酬（[外星人的报酬](#what-the-aliens-pay)），战争领主倒下时仍活着的外星人会随地下城一起消失。在小地图上，舱门上锁时是一条红线，打开时是一条绿线。地下城从来不是陷阱：舱门一直关着的地下城，仍然会在时间限制到时结束，管理员也可以为卡住的地下城解锁房间。窗口除了统计尚待摧毁的外星人，也统计尚待占领的战利品区域，小地图上舱门的提示会说明它在等待什么。

### 它的技能 {#its-abilities}

- 生命窃取光环的**红色圆环**会伤害里面的每一名飞行员，并用这些伤害治疗战争领主。护盾吸收也有一个红色圆环：它会抽干里面飞行员的护盾，并给战争领主的护盾充能。两种情况下，都要离开圆环，或者躲到墙后。
- 陨石坠落的**琥珀色圆环**显示片刻之后陨石将落在哪里。保持移动，在落下前离开圆环。
- **集火头号通缉犯**会用金色括号标记对战争领主造成伤害最多的飞行员的飞船，在持续期间，战争领主每秒会向他多打一发。它的瞄准不会改变：它仍然射击它能看到的最近的飞行员，所以如果被标记的飞行员同时也是最近的那位，两种都会承受。多出的一发需要畅通的视线和战争领主的激光射程，所以一堵墙或一段距离就能救他。还没有人造成伤害时，它不会开始。
- **火箭齐射**会向战争领主能看到的每一名飞行员发射一枚追踪火箭，持续期间每隔几秒再来一轮。路上的墙壁会挡住火箭。一个圆环显示火箭在追踪哪名飞行员。EMP Charge 或隐形可以甩掉它们。
- **虫群支援**是战争领主召唤它的 Goombah。只要它们还活着，战争领主就无法受到伤害，也不会开火或使用其他技能。把它们全部摧毁：横幅会数出还剩多少。如果过了一分钟，战争领主又能受到伤害，剩下的 Goombah 会留下来继续战斗。它们不计入首领房间的开启，也不会支付任何东西。
- **混沌区域**是地面上围绕战争领主的一个紫色圆环，持续期间它会跟着战争领主走到哪里。圆环里的任何人都无法攻击，不管是激光还是火箭，不过维修、隐形和飞行仍然有效，战争领主和它的外星人照常开火。圆环在生效前片刻出现：离开圆环并待在外面，因为它会跟着战争领主。圆环外的飞行员仍可以开火，只要武器够得着。
- **幻影之枪**会让战争领主消失一秒。它会在自己房间的另一处回来，并带着三个自己的幻象。幻象存活期间，会用战争领主一半的齐射威力射击它能看到的最近的飞行员，并且每秒治疗战争领主的船体和护盾（具体数字见能力表）。幻象有自己的船体：消灭它们才能停止治疗。它们不会支付任何东西，战争领主倒下时它们会一起消失。幻象存活时，战争领主也可以被消灭。
- **辐射甜甜圈**会在战争领主开始这项能力时所站位置的周围点亮三个辐射圆环，从战争领主向外依次亮起，两个圆环之间相隔一到两秒。每个圆环在亮起前一刻会显示它的两条边缘，然后持续几秒直接灼烧圈内每一名飞行员的船体（时间和每秒的船体比例见能力表）。一个圆环不会在下一个圆环亮起时熄灭：两个圆环，在较高阶段甚至三个圆环，可以同时灼烧。战争领主周围的空洞、圆环之间的地面和最后一个圆环之外的地面都是安全的：请待在那里，并在圆环亮起前离开圆环。墙挡不住辐射，隐形也无法让飞行员免受辐射；辐射防护会降低剂量。

<!-- dungeons-abilities:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| 技能 | 预备 | 持续时间 | 冷却 | 圆环半径（单位） | 战争领主最多回复 |
| :--- | ---: | :--- | ---: | ---: | :--- |
| **生命窃取光环** | 2 秒 | 15 秒 | 2 分钟 | 900 | 船体和护盾的 8% |
| **陨石坠落** | 1.5 秒 | 3 轮，间隔 4 秒 | 2 分钟 | 546 | – |
| **集火头号通缉犯** | 1 秒 | 20 秒 | 2 分钟 | – | – |
| **火箭齐射** | 1.5 秒 | 45 秒 | 2 分钟 | – | – |
| **护盾吸收** | 2 秒 | 15 秒 | 2 分钟 | 900 | 护盾的 6% |
| **虫群支援** | 2 秒 | 最多 1 分钟 | 3 分钟 | – | – |
| **混沌区域** | 2 秒 | 15 秒 | 2 分钟 | 900 | – |
| **幻影之枪** | 1.5 秒 | 1 秒 | 2 分钟 | – | – |
| **辐射甜甜圈** | 1 秒 | 最多 10 秒 | 75 秒 | 2,150 | – |

| 技能 | 阶段 1 | 阶段 2 | 阶段 3 | 腐化地牢 |
| :--- | :--- | :--- | :--- | :--- |
| **生命窃取光环** | 每秒 {{guide:behaviour.ability:lifesteal.drainPerSec@Dungeon Warlord}} | 每秒 {{guide:behaviour.ability:lifesteal.drainPerSec*1.25@Dungeon Warlord}} | 每秒 {{guide:behaviour.ability:lifesteal.drainPerSec*1.5@Dungeon Warlord}} | 每秒 {{guide:behaviour.ability:lifesteal.drainPerSec*1.75@Dungeon Warlord}} |
| **陨石坠落** | 每轮 6 颗陨石，每颗 {{guide:behaviour.ability:meteor.damage@Dungeon Warlord}} | 每轮 8 颗陨石，每颗 {{guide:behaviour.ability:meteor.damage*1.25@Dungeon Warlord}} | 每轮 10 颗陨石，每颗 {{guide:behaviour.ability:meteor.damage*1.5@Dungeon Warlord}} | 每轮 12 颗陨石，每颗 {{guide:behaviour.ability:meteor.damage*1.75@Dungeon Warlord}} |
| **集火头号通缉犯** | 对造成伤害最多的飞行员每发额外炮弹 {{guide:vitals.dps*1.3125~1.6875@Dungeon Warlord}}，每 1 秒 一发 | 对造成伤害最多的飞行员每发额外炮弹 {{guide:vitals.dps*1.96875~2.53125@Dungeon Warlord}}，每 1 秒 一发 | 对造成伤害最多的飞行员每发额外炮弹 {{guide:vitals.dps*2.625~3.375@Dungeon Warlord}}，每 1 秒 一发 | 对造成伤害最多的飞行员每发额外炮弹 {{guide:vitals.dps*3.675~4.725@Dungeon Warlord}}，每 1 秒 一发 |
| **火箭齐射** | 每枚火箭 {{guide:behaviour.ability:barrage.damageMin@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage@Dungeon Warlord}}，射向每名飞行员，每 15 秒 一枚 | 每枚火箭 {{guide:behaviour.ability:barrage.damageMin*1.25@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.25@Dungeon Warlord}}，射向每名飞行员，每 15 秒 一枚 | 每枚火箭 {{guide:behaviour.ability:barrage.damageMin*1.5@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.5@Dungeon Warlord}}，射向每名飞行员，每 15 秒 一枚 | 每枚火箭 {{guide:behaviour.ability:barrage.damageMin*1.75@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.75@Dungeon Warlord}}，射向每名飞行员，每 15 秒 一枚 |
| **护盾吸收** | 每秒 {{guide:behaviour.ability:absorb.drainPerSec@Dungeon Warlord}} 护盾 | 每秒 {{guide:behaviour.ability:absorb.drainPerSec*1.25@Dungeon Warlord}} 护盾 | 每秒 {{guide:behaviour.ability:absorb.drainPerSec*1.5@Dungeon Warlord}} 护盾 | 每秒 {{guide:behaviour.ability:absorb.drainPerSec*1.75@Dungeon Warlord}} 护盾 |
| **虫群支援** | 12 个 Goombah | 18 个 Goombah | 24 个 Goombah | 30 个 Goombah |
| **混沌区域** | 圆环内的飞行员无法攻击 | 圆环内的飞行员无法攻击 | 圆环内的飞行员无法攻击 | 圆环内的飞行员无法攻击 |
| **幻影之枪** | 3 个幻象；每个幻象发射战争领主齐射的 50%，存活期间每秒为战争领主恢复 50,000 船体和 50,000 护盾 | 3 个幻象；每个幻象发射战争领主齐射的 50%，存活期间每秒为战争领主恢复 50,000 船体和 50,000 护盾 | 3 个幻象；每个幻象发射战争领主齐射的 50%，存活期间每秒为战争领主恢复 50,000 船体和 50,000 护盾 | 3 个幻象；每个幻象发射战争领主齐射的 50%，存活期间每秒为战争领主恢复 50,000 船体和 50,000 护盾 |
| **辐射甜甜圈** | 3 个圆环，依次点亮；每个圆环灼烧 2 秒，每秒夺走飞行员船体的 8% | 3 个圆环，依次点亮；每个圆环灼烧 3 秒，每秒夺走飞行员船体的 8% | 3 个圆环，依次点亮；每个圆环灼烧 4.5 秒，每秒夺走飞行员船体的 8% | 3 个圆环，依次点亮；每个圆环灼烧 6 秒，每秒夺走飞行员船体的 8% |

<!-- dungeons-abilities:end -->

### 它的三个阶段 {#its-three-steps}

<!-- mob-ladder:begin -->
<!-- Generated from server/Resources/MobAbilities.json (and the client's locales/<language>/mobs.toml) by scripts/mob-abilities-wiki.sh: don't edit by hand. -->

Warlord 有三个阶段（[运作方式](/wiki/03-Mechanics/Special-Abilities.md#the-bosses-three-steps)）；每个只发生一次。

- **低于三分之二时**: 它的能力之间的间隔降到 4 秒，等待时间降到 ×0.75。
- **低于三分之一时**: 间隔降到 2 秒，等待时间降到 ×0.5，伤害升到 ×1.25；它会施放一次免费的 Meteor 齐射，它的 Swarm 回归的间隔绝不短于 120 秒。
- **每个阶段有一次暂停。** 阶段开始时，Warlord 在 3 秒 内不会受伤。

<!-- mob-ladder:end -->

## 战利品区域 {#loot-zones}

迷宫地面上的圆环会在小队找到每个战利品区域之后把它标出来。在圆环里站一会儿，区域就会苏醒，一波外星人会朝它扑来。然后小队必须**守住**这个区域：让一名飞行员留在里面，直到进度条填满。圆环里的飞行员越多，进度条填得越快：进度条旁边的数字说明快了几倍，下面的表给出了用时。圆环里有足够多的外星人会让进度条停住（下面的列表说明了多少个），里面没有人时它会倒退，所以先清掉这一波。区域打开时，小队会看到三张不同的卡牌，并**投票**选一张。一个区域只会打开一次，它的那一波不会再来。 投票是屏幕右侧一个单独的小窗口，每个奖励一行：图片、名称、你能得到的数量和得票数。把鼠标放在一行上可以读到它是什么、谁能得到它，点击一行就为它投票（点击另一行可以改票）。窗口在每次投票时自动打开，不会挡住战斗，所以小队选择时你可以继续飞行。你可以把它拖到想要的位置，也可以用红灯关闭；战队地下城窗口里的**选择**按钮会重新打开它。窗口关闭期间，你的票仍然有效，倒计时也照常进行。

<!-- dungeons-zones:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **战利品区域**：每座迷宫 6 个
- **半径**：450 单位
- **唤醒**：在圆环内站立 2 秒
- **守住**：让一名飞行员在圆环内停留 30 秒。圆环内有 3 个或更多外星人时进度条停止，里面没人时进度条倒退
- **选择**：小队有 45 秒 投票。所有在场飞行员都投票，或某张卡牌获得过半选票时，投票会提前结束

圆环内的飞行员越多，守住区域越快。守住一个区域所需的时间：

| 圆环内的飞行员 | 守住区域所需时间 |
| :--- | ---: |
| 1 | 30 秒 |
| 2 | 20 秒 |
| 3 | 15 秒 |
| 4 | 12 秒 |
| 5 人或更多 | 10 秒 |

<!-- dungeons-zones:end -->

### 增益 {#boosters}

在阶段 2 和 3，小队通过摧毁地下城的外星人来获得增益。每摧毁外星人的十分之一就会掉落一个增益：摧毁十分之一时，然后是十分之二，依此类推直到全部摧毁，一共十次掉落。创建这座地下城时一同生成的每一个外星人都会计入，无论是谁摧毁的（这与战队地下城窗口里已摧毁外星人的计数相同）；战利品区域的波次和战争领主召唤的外星人不计入，所以区域不会带来增益。每次掉落时，每名飞行员会获得半分钟的窗口，从游戏随机抽出的三种增益中为自己挑选一个临时增益。增益共有五种：**伤害**（你的激光打得更狠）、**生命值**（你的飞船能承受更多船体）、**护盾**（你的护盾能承受更多）、**速度**（你的飞船飞得更快）和**护盾充能**（你的护盾恢复得更快）。按一张卡牌即可选择。如果你没有及时回应，游戏会替你选择生命值；如果生命值不在这三种之中，则选第一种。一次选择在阶段 3 值 3%，在阶段 2 值 1.5%，所以十次选择无论是哪些种类，在阶段 3 最多叠加到百分之三十，在阶段 2 最多叠加到百分之十五。阶段 1 没有增益。 三个增益是一个单独的小窗口里的三行，和奖励投票一样：每次掉落时它会在屏幕右侧自动打开，半分钟是它的倒计时。把鼠标放在一行上可以读到这一类增益的作用和你已有的数量。你可以拖动窗口、用红灯关闭它，或用战队地下城窗口里的**选择**按钮重新打开。

第十次掉落随最后一个外星人而来。在与战争领主战斗之前摧毁了所有外星人的小队，会获得全部十次掉落；打开战争领主的房间后继续前进的小队，只获得到那时为止已摧毁外星人所对应的掉落，剩下的外星人会留下来，仍然可以摧毁。与战争领主的战斗一旦开始，就不再掉落增益。

增益会持续到这座地下城通关。如果你离开这座地下城或被摧毁，就会失去增益，再飞回来时会拿回它们。战队地下城窗口下方的标签会列出你拥有的增益。

### 卡牌 {#the-cards}

卡牌从下面的卡池里逐张抽取。几率是一张卡牌在一次抽取中的几率。每张卡牌都会发给每一名获得报酬的飞行员，装备卡牌也一样：有多份的卡牌给每人那么多份，装备卡牌则给每人各一件专门为其锻造的装备。没有获得报酬的飞行员也拿不到卡牌，在失败的地下城里开启的区域不会支付任何东西。

<!-- dungeons-cards:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| 卡牌 | 阶段 1 | 阶段 2 | 阶段 3 | 腐化地牢 | 几率 | 发给谁 |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Thulium | 4,000 | 6,000 | 10,000 | 10,000 | 23.9% | 每名获得报酬的飞行员 |
| Velkonite Reinforced Plate | 10 | 15 | 25 | 25 | 13.65% | 每名获得报酬的飞行员 |
| Velkonite | 200 | 300 | 500 | 500 | 13.65% | 每名获得报酬的飞行员 |
| Orvium | 200 | 300 | 500 | 500 | 13.65% | 每名获得报酬的飞行员 |
| Ultra Core | 5,000 | 7,500 | 12,500 | 12,500 | 11.4% | 每名获得报酬的飞行员 |
| Experimental Fusion Core | 3,000 | 4,500 | 7,500 | 7,500 | 9.1% | 每名获得报酬的飞行员 |
| Dark Matter | 10 | 16 | 24 | 24 | 9.1% | 每名获得报酬的飞行员 |
| Dark Matter Plate | 4 | 6 | 8 | 8 | 4.55% | 每名获得报酬的飞行员 |
| Starfire-III | – | – | 1 | 1 | 0.07% | 每名获得报酬的飞行员 |
| Helios Beam | – | – | 1 | 1 | 0.07% | 每名获得报酬的飞行员 |
| Engine III | – | – | 1 | 1 | 0.07% | 每名获得报酬的飞行员 |
| Adaptive Core III | – | – | 1 | 1 | 0.07% | 每名获得报酬的飞行员 |
| Heavy Shield Core | – | – | 1 | 1 | 0.07% | 每名获得报酬的飞行员 |
| Momentum Thruster IV | – | – | 1 | 1 | 0.07% | 每名获得报酬的飞行员 |
| Impulse Thruster IV | – | – | 1 | 1 | 0.07% | 每名获得报酬的飞行员 |
| Hull Plating II | – | – | 1 | 1 | 0.07% | 每名获得报酬的飞行员 |
| Hull Plating III | – | – | 1 | 1 | 0.07% | 每名获得报酬的飞行员 |
| Damage Amp IV | – | – | 1 | 1 | 0.07% | 每名获得报酬的飞行员 |
| Crit Amp IV | – | – | 1 | 1 | 0.07% | 每名获得报酬的飞行员 |
| Penetration Amp IV | – | – | 1 | 1 | 0.07% | 每名获得报酬的飞行员 |
| Capacity Shield Cell IV | – | – | 1 | 1 | 0.08% | 每名获得报酬的飞行员 |
| Absorption Shield Cell IV | – | – | 1 | 1 | 0.08% | 每名获得报酬的飞行员 |

- **装备**：只有一份的卡牌是装备：合计占全部卡牌的 1%

<!-- dungeons-cards:end -->

只有一份的卡牌是**装备**，而且只有阶段 3 的地下城才会提供。装备在发放时为每名获得报酬的飞行员各自锻造：每人都会以与你在装配站制造的装备相同的几率抽取自己的[附魔等级](/wiki/06-Items/Overview.md#item-enchants)，所以大多数是标准，而更高的等级，最高到升华、带有额外加成的，是罕见的收获。每件装备的[完整度](/wiki/06-Items/Forge.md#integrity-and-fractures)也会像制作出来的装备一样随机取值。

## 报酬 {#pay}

战争领主倒下时，每名应得报酬的飞行员都会就这次通关获得一次报酬。小队选出的卡牌会加在该阶段的报酬之上。没有世界倍率：每个世界的报酬都相同。

**Orvium Reinforced Plates** 以及锻造炉的 **Echo Shard** 和 **Lattice Shard** 不是投票中的卡牌。它们是该阶段报酬的一部分，每名获得报酬的飞行员每通关一次获得一次。**Heartshard** 的发放方式不同：表格下方的一行说明了方式。 通关所支付的物品不可交易：你无法[在拍卖行出售它们](/wiki/03-Mechanics/Auction.md#marketable-items)。

<!-- dungeons-pay:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| 阶段 | 荣誉 | 经验值 | 信用点 | Thulium | x4 弹药 | Orvium Reinforced Plates | Echo Shards | Lattice Shards | PvE 积分 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **阶段 1** | 25,000 | 600,000 | 5,000,000 | 8,000 | 4,000 | 5 | 24 | 10 | 850 |
| **阶段 2** | 50,000 | 1,500,000 | 10,000,000 | 18,000 | 9,000 | 10 | 16 | 12 | 2,000 |
| **阶段 3** | 100,000 | 2,400,000 | 17,500,000 | 30,000 | 15,000 | 15 | 16 | 14 | 3,400 |
| **腐化地牢** | 200,000 | 3,300,000 | 25,000,000 | 42,000 | 21,000 | 20 | 16 | 16 | 5,300 |

- **Heartshard**：本赛季每个阶段首次获得奖励的通关获得1个，之后每次获得奖励的通关有5%的几率再获得1个。

<!-- dungeons-pay:end -->

### 谁能获得报酬 {#who-is-paid}

这些规则决定谁能获得**通关报酬**。即使没有任何报酬，一局也会完整打完，结果画面会告诉你原因。你不会因为已经拿过某个阶段的报酬而被拒绝入场：那一局的通关本身只是不支付东西而已，你伤害过的外星人仍会向你支付（[外星人的报酬](#what-the-aliens-pay)）。外星人按同样的规则逐次击毁判断，只是不要求战斗份额，也不受两项限制约束。

<!-- dungeons-rules:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **一天**：每个阶段每个 UTC 日向飞行员支付一次：以战争领主倒下的那一天为准
- **一周**：每个 UTC 周（周一至周日），飞行员最多可就 14 次阶段通关获得报酬
- **地下城内时间**：累计至少 2 分钟
- **战斗参与**：至少满足其一：对战争领主的船体和护盾造成了 0.1%; 击毁了地下城内的 10 个外星人; 在对战争领主的战斗中为其他飞行员治疗了 50,000

<!-- dungeons-rules:end -->

### 一天和一周的价值 {#what-a-day-and-a-week-are-worth}

一名飞行员一天通关能拿到的报酬，以及在限制允许的最佳一周里能拿到的报酬（外星人的报酬另算在这之上）。最后一列是报酬为你的 [PvE 积分](/wiki/03-Mechanics/Ranks.md#how-you-earn-pve-points)增加的数值。

<!-- dungeons-totals:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| 每名飞行员的报酬 | 荣誉 | 经验值 | 信用点 | Thulium | x4 弹药 | Orvium Reinforced Plates | Echo Shards | Lattice Shards | PvE 积分 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 一天，每个阶段各一次 | 375,000 | 7,800,000 | 57,500,000 | 98,000 | 49,000 | 50 | 72 | 52 | 11,550 |
| 最佳的一周：7 × 腐化地牢 和 7 × 阶段 3 | 2,100,000 | 39,900,000 | 297,500,000 | 504,000 | 252,000 | 245 | 224 | 210 | 60,900 |

获得报酬的通关所得的经验值和荣誉会计入你的 PvE 积分：每 1,000 点经验值得 1 分，每 100 点荣誉也得 1 分。

<!-- dungeons-totals:end -->

### 外星人的报酬 {#what-the-aliens-pay}

地下城的每个外星人倒下时都会支付报酬并掉落战利品，就像它所仿照的游戏中的外星人一样：Dungeon Goombah 如同 [Goombah](/wiki/04-Aliens/Goombah.md)，Dungeon Crystalys 及其 Twin 如同 [Crystalys](/wiki/04-Aliens/Crystalys.md)，Dungeon Pirate 如同 Pirate Boss（见 [Pirate 虫群](/wiki/05-Swarms/Pirate-Swarm.md)）。击毁一次所支付和掉落的，是原版的数量**乘以两者船体与护盾之和的比值**：与原版同样坚固的外星人支付与原版相同的报酬，坚固两倍的支付两倍，每种物品也掉落两倍，依此类推。每种外星人的比值和各阶段击毁一次的报酬，见[外星人](#the-aliens)下各类外星人的小节。

- **谁获得报酬。** 伤害过该外星人的飞行员，按各自造成的伤害分配，与虫群中的外星人相同：只是擦伤它的飞行员或小队什么也得不到，小队按一个整体获得报酬，小队内部靠近残骸且最近开过火的成员按等级分摊所得。没有伤害过该外星人的飞行员，飞得再近也得不到它的报酬，没有任何飞行员伤害过的外星人不向任何人支付。已离开或在内时间不够的飞行员，得不到外星人的报酬，他的那一份归其他人。今天已领过该阶段的报酬，或已用完本周全部付费通关的飞行员，同样能得到外星人的报酬，按原版的标准（见**限制**），而且这绝不会减少上述规则会支付报酬的飞行员的所得。击毁不要求战斗份额：伤害过该外星人就是份额。如果小队中造成伤害最多的成员已被摧毁或不在地图上，则由靠近残骸且最近开过火的成员在没有他的情况下分摊。
- **支付什么。** 信用点、Thulium、经验和荣誉，每次击毁支付一次。报酬是原版在 Alpha 中支付的数额，在每个世界都一样：地下城没有世界倍率。你的增益、编队和战队加成与任何击毁一样生效，经验也和通关的经验一样计入你的 [PvE 积分](/wiki/03-Mechanics/Ranks.md#how-you-earn-pve-points)。
- **战利品。** 按原版的几率抽取，但 Echo Shard 的几率是原版的两倍，并且一次掉落两个，然后每个数量都乘以该比值（不足一个单位的小数部分是多掉一个的几率）。它以箱子形式掉在残骸处，先归造成最多伤害的飞行员及其战队，之后地图上的任何人都能拿，再之后就消失。如果造成伤害最多的飞行员所在[小队](/wiki/03-Mechanics/Groups.md)中有两名或更多[赚到份额](/wiki/03-Mechanics/Cargo.md#personal-crates)且能领取的飞行员，战利品改为平均分进[个人货箱](/wiki/03-Mechanics/Cargo.md#personal-crates)，每人一个，起初仅归其本人，之后地图上任何人都可拾取。未赚到份额或在内时间不足的队员没有货箱；当按上述规则领酬的飞行员也伤害过该外星人时，受每日或每周上限限制的飞行员同样没有（见**上限**）。其他小队和单独飞行的飞行员按自己的份额获得报酬，但不会从这批战利品中得到货箱。地图一次只能容纳一定数量的箱子，所以边打边捡；地下城关闭时留在地图上的东西会随之消失。与通关的物品不同，这些是外星人的普通掉落：只要物品可交易，就可以[在拍卖行出售](/wiki/03-Mechanics/Auction.md#marketable-items)。
- **不支付报酬的。** 战争领主不支付击毁报酬，只支付通关报酬。它召唤的 Goombah 不支付任何报酬，因为只要战斗持续，召唤就会反复出现。不过，和其他 Dungeon Goombah 一样，它们会计入[任务](/wiki/03-Mechanics/Quests.md#where-it-counts)。
- **不算游戏中的击毁。** 地下城中的击毁不计入成就、击毁计数、重置点数、击毁的 PvE 积分、无人机或 P.E.T.。对任务而言，它只在两种情况下计入（[计入范围](/wiki/03-Mechanics/Quests.md#where-it-counts)）：要求地下城自身外星人（例如 Dungeon Goombah）的步骤；以及没有指明星区的击杀步骤，这时 Dungeon Goombah 算作 Goombah，Dungeon Crystalys 及其 Twin 算作 Crystalys。
- **限制。** 上面的每日和每周限制拦住的是**通关**的报酬和地下城为其外星人设定的专属标准，而不是外星人的报酬。今天已领过该阶段的报酬，或已用完本周全部付费通关的飞行员，对他伤害过的每个外星人，仍能得到原版所支付的报酬：不乘船体与护盾的比值（Twin 和后面阶段的外星人比原版更坚固，所以付给这样的飞行员的比付给其他人的少），没有 Echo Shard 加成，也没有世界倍率，这里对所有人都一样。他的那一份，是他在他自己和上述规则会支付报酬的飞行员所造成的全部伤害中所占的份额：五分之一的伤害就是原版报酬的五分之一，而且和任何地方一样，低于二十分之一的份额什么也得不到。这份报酬是在其他飞行员所得之外另付的，他们的那一份不变。如果只有这样的飞行员伤害过该外星人，他们按伤害分摊它的全部报酬，战利品则和这里的其他外星人一样掉落：归造成最多伤害的飞行员的箱子，或者在他所在的小队内，给每名[赚到份额](/wiki/03-Mechanics/Cargo.md#personal-crates)的飞行员一个个人货箱；如果上述规则会支付报酬的飞行员也伤害过它，战利品归他，他们只得到报酬。没有通关的地下城按上文支付击毁的报酬，通关本身什么也不支付。

## 战队银行的奖励 {#clan-bank-reward}

战队在一个赛季里首次通关某个阶段时，战队银行也会获得报酬，是信用点而不是 Thulium。战队必须足够老，并且那一局必须有足够多的飞行员获得报酬。银行在一个赛季里每个阶段获得一次报酬。

<!-- dungeons-clan:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| 阶段 | 战队银行获得的信用点 |
| :--- | ---: |
| **阶段 1** | 10,000,000 |
| **阶段 2** | 20,000,000 |
| **阶段 3** | 30,000,000 |
| **腐化地牢** | 40,000,000 |

- **战队年龄**：至少 3 天
- **获得报酬的飞行员**：地下城内至少 3 人

<!-- dungeons-clan:end -->

## 小贴士 {#tips}

- 先清掉区域的那一波，再去守这个区域；外星人冲进来时，就在圆环里战斗。
- 把整个小队带到一个区域：圆环里的飞行员越多，守住它就越快。
- 在迷宫里寻找 Crystalys 及其 Twin，并占领每个战利品区域：其中四分之三死亡且每个区域都被占领时，战争领主的舱门才会打开，在此之前不会。其他外星人可以先放着，也可以一并消灭。
- 利用墙壁：激光穿不过去，战争领主光环的红色圆环会在墙边停住，墙壁也能挡住战争领主的火箭。
- 为火箭齐射留一个 EMP Charge。
- 战争领主召唤它的 Goombah 时，先把它们摧毁：它们没消失前，战争领主无法受到伤害。在混沌区域里，开火前先离开圆环。
- 留意战队地下城窗口里的时钟。时间用完时，地下城会失败，通关也不会支付任何东西。
