<!-- wiki-i18n source: a038c547db7f7f49 -->
<!-- wiki-i18n title: 小行星采矿 -->
# 小行星采矿 {#asteroid-mining}

**小行星**是躺在企业星区和危险星区飞行平面上的大块岩石。它们停在原地，也从不开火。只有在 Deep Void 的 [`DV-2`](/wiki/03-Mechanics/Deep-Void.md#the-falling-asteroids)，小行星才会坠落。用**火箭**或**激光**击碎一颗，它就会炸成含有信用点、Thulium 和矿石的小**碎块**，你可以像拾取[货物](/wiki/03-Mechanics/Cargo.md)一样捡起它们。火箭才是干这件事的工具：激光也能伤害小行星，但只有对飞船伤害的 5%，无人机则对它毫无作用。还有一样东西能替你击碎小行星：已对接的 **Mole** P.E.T.（见[下文](#the-mole-pet)）。

采矿和狩猎是两种不同的工作，前者替代不了后者：它不给经验值、荣誉或排名点数，而且你发射的火箭要花费信用点或 Thulium。它给你的是信用点和 Thulium、不用战斗就能得到的[锻造炉](/wiki/06-Items/Forge.md)和制造所需的矿石，以及一份[小队](/wiki/03-Mechanics/Groups.md)可以分着做的工作。它报酬丰厚：按游戏自己的模型，在合适的小行星上用合适的火箭采一小时，扣除火箭成本后，大约相当于你等级上最佳狩猎一小时的 2.6 到 6.8 倍。它没有每日上限：你拾取的每一块碎块都会全额支付，所以限制你一天收入的是星区里有多少小行星，以及它们多快重新长出来。

![An asteroid of tier 5 selected: the Target window gives its tier, its hull, what it breaks into and the Cluster Chunks (P.E.T. parts) it can leave](../../img/wiki-img/shots/rock-target.jpg)

## 什么是小行星 {#what-an-asteroid-is}

- **与舰船同高。** 小行星躺在飞行平面上，画在每艘从上方飞过的舰船、火箭和碎块后面，并留在原地。它是实心的：你的舰船进不去，射击也穿不过去，外星人会绕开它（见下一条和[掩体](#cover)）。每颗小行星都按真实比例绘制，所以 Motherlode 和 Prism Cluster 是高高耸立的，而不是被压扁的。地图远处后方暗淡的岩石只是背景：打不到它们，里面也什么都没有。
- **实心。** 小行星是实心的：把它们击碎，或者绕着飞。你的舰船进不了任何一颗。让它飞向小行星另一侧的位置时，它会以自己的速度，从你的命令所在的一侧绕过去；让它飞向小行星内部的位置时，它会飞过去，停在你这一侧的边缘。舰船的中心停在距小行星边缘一个舰船半径加 4 个单位的地方，所以画出来的船体永远碰不到它，两颗小行星之间的缝隙也只有放得下的舰船才飞得过去。被放了小行星的舰船会走最短的路飞出来，不会因此受到伤害。货箱和碎块不是舰船：它们就在原地浮动。
- **一个种类和一个系列。** 每颗小行星都是[种类](#the-kinds)中的一种，每个种类属于一个说明它性质的系列。小行星的光芒说明它里面有什么。地面上的**单环**标记普通小行星，**双环**标记有装甲的，**虚线环**标记易碎的。
- **在小地图上。** 星区里的每颗小行星都是一个与其种类同色的小六边形，被击中前是空心的，之后变成实心；碎块是小圆点。
- **目标窗口。** 点击一颗小行星即可选中它。选中小行星上的圆圈会在你绕着它飞行时一直留在它身上：点击空白处或紧挨着小行星的地方，只会让你的舰船飞过去，按 Esc 或目标窗口里的叉号则会松开它。窗口显示它的名称、系列和大小、船体、**装甲**和**爆炸**徽章、你手中这种火箭大约需要多少枚以及你的激光大约需要多少轮齐射、它在你的世界里碎裂后会留下什么，以及谁造成了多少伤害。选中小行星不会改变你舰船或外星人的目标，所以你的激光保持锁定。

## 击碎一颗小行星 {#breaking-one}

1. **瞄准它。** 点击小行星将其选中：制导火箭（Lancet、Ember）随后会飞向它。没有选中小行星时，制导火箭只有在你也没有选中舰船或外星人时，才会飞向光标下的小行星，所以在小行星旁战斗的猎手会继续朝外星人开火（小行星边缘外一小段也算，小地图上它的六边形同样算）。直射火箭（Rivet、Scatter）会无视你选中的小行星：它和对付任何目标时一样飞向光标；光标落在小行星上时（它的图像或地面上的环，不留余量），则飞向小行星的中心。没有小行星可飞的火箭就是普通火箭，但路上的小行星仍会拦住它（见[掩体](#cover)）。
2. **发射。** 商店的十二种[火箭](/wiki/06-Items/Rockets.md#the-twelve-rockets)都可以用，N.U.K.E. 也可以。制导火箭需要小行星位于其锁定范围内（量到小行星的中心），并飞向中心。直射火箭不需要检查到小行星的射程：它飞向光标下的那个点，和对付任何目标时一样，如果那个点比它的飞行距离更远，它就会落在半途。光标落在小行星上时它飞向中心，所以光标在小行星的哪个位置都没有关系；光标在小行星旁边时它飞向那里，只有小行星正好挡在路上才会击碎它。[N.I.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) 无法伤害小行星。
3. **继续发射。** 所有火箭共用同一个重新装填计时器，每枚火箭花多少就是多少：火箭就是这份工作的成本。

- **瞄准小行星的制导火箭会飞向它。** 它会越过路上所有的舰船，而路上遇到的第一颗其他小行星会代替它挨这一击（见[掩体](#cover)）。直射火箭就是普通火箭：它线路上的舰船先挨打，线路上的小行星则拦住它。范围火箭的爆炸仍会像在别处一样伤害它波及的每艘舰船；爆炸范围内的其他小行星不受影响。
- **激光只能造成少量伤害，无人机毫无作用。** 选中小行星后，双击它，或按攻击键，或按弹药槽位：只要它的中心在你的激光射程内，你的激光就会每秒向它开火一次，并像对飞船开火那样消耗弹药。双击总是向小行星开火；攻击键和弹药槽位则在没有选中飞船或外星人时才这样做。Siphon 弹药只会吸取护盾，所以无法伤害小行星，这样的命令会被拒绝。
- **你的舰船会朝向它。** 只要你的激光在射程内朝小行星开火，无论舰船往哪个方向飞，它都会像对付你攻击的外星人那样转向小行星。
- **伤害。** 火箭从小行星的船体上扣除它自己的随机值，你的[无人机编队](/wiki/03-Mechanics/Formations.md)的火箭加成与对飞船时一样计入（Ballista 的 +55% 也一样）；你的激光、增幅器、增益道具和弹药不会改变火箭的随机值。一轮激光齐射扣除它对没有护盾的飞船所造成伤害的 5%，并计入你的增幅器、增益道具、弹药、暴击和编队。加成先算：**有装甲**的小行星随后每次命中都会扣除装甲的点数，范围爆炸对**易碎**的水晶小行星伤害更大（数字见“规则”和“种类”）。小行星没有护盾，也不会自愈：你打伤的岩石会一直带着伤，直到有人把它击碎。
- **需要几枚。** 每个种类都是为某一种火箭设计的，“种类”会写出大约需要多少枚才能击碎；目标窗口和悬停卡片会按你手中的火箭告诉你，并在旁边告诉你大约需要多少轮激光齐射。更强的世界意味着更大的船体（“世界”）。当别人击碎小行星时，你正在飞行中的火箭会作为普通火箭继续飞行，白白浪费。

## 掩体 {#cover}

小行星就是掩体。**射击路线上的第一颗小行星会承受这次射击。** 朝飞行员、外星人或另一颗小行星发射的激光齐射、火箭或范围火箭的爆炸，会被射手到目标之间直线上的第一颗小行星拦住：目标不受任何伤害，命中由小行星承受。所以你可以躲在小行星后面，躲开飞行员，也躲开外星人。锁定不是射击，不会被拦住：你可以锁定小行星后面的飞行员，但你的激光会打在小行星上。[Energetic Wall](/wiki/06-Items/Extras.md#energetic-wall) 也会以同样的方式拦住来自任一侧的射击。

- **从内部。** 舰船不会飞进小行星：这只适用于被放了小行星的舰船，在它飞出来的时候。它的中心在小行星内部，无论瞄向哪里，每次射击都会打在那颗小行星上。
- **什么会被拦住。** 飞行员、外星人（虫群飞船、Clan Warden、Slumbering Void）和企业飞行员的每次激光齐射和每枚火箭，包括 N.U.K.E.。有两样东西会从小行星上方飞过：[N.I.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) 和 Dormant Swamp 的炮。Venom 之类的技能和黑洞都不是射击。
- **小行星承受什么。** 火箭扣除火箭本该扣除的量；激光齐射扣除激光对小行星造成的量，即对飞船伤害的 5%，再减去小行星的装甲。它和其他对小行星造成的伤害一样计算，所以用射击击碎小行星的飞行员会因此获得报酬（见[谁拿到碎块](#who-gets-the-chunks)）。外星人从不向小行星开火，被小行星拦住的外星人火箭也不会从它身上扣除任何东西：没有人可付报酬。唯一的例外是 [Dormant Swamp](/wiki/03-Mechanics/Dormant-Swamp.md) 的 Inert Mass：它的 Dormant Lance 会按自身的伤害损伤它击中的小行星，而没有人为此获得报酬。
- **射线。** 小行星就是恰好围住它画出形状的那个圆，火箭会在离边缘几个单位处碰到它，就像碰到飞船一样。目标在小行星后面，或者中心在小行星内部，就被遮住了；恰好在边缘上则没有。小行星在射线旁边、目标后面或射手后面，都不碍事。
- **消耗照旧。** 被小行星拦住的射击，和任何射击一样消耗弹药、火箭和冷却时间。
- **外星人会绕行。** 外星人从不会飞进小行星：无论在做什么它都会绕开，而被放在小行星里的外星人会飞出来。如果你躲在小行星后面，追着你的外星人不会停下来朝小行星开火：它会绕着小行星飞到一个通向你的视线畅通的位置，然后从那里开火。让小行星一直挡在你和它之间，它就会不停地绕圈。公司的飞行员也一样。你自己的飞船也会像外星人一样绕开小行星（见上文）。

## 击碎之后留下什么 {#what-a-break-leaves}

小行星碎裂的那一刻不会支付任何东西。它炸成碎屑，抛出几块**碎块**：信用点是小金块，Thulium 是薰衣草色的水晶，矿石是粗糙的石头。它们从碎屑里漂出来，像任何[货箱](/wiki/03-Mechanics/Cargo.md)一样上下浮动：点击一块，你的舰船就会飞过去，拾取要走它短短的一段读条，和任何货箱一样（[拾取](/wiki/03-Mechanics/Cargo.md#collecting)）。矿石进入你的机库物品栏，信用点和 Thulium 进入你的账户，弹出的提示会告诉你得到了什么。

更大的小行星会留下更多块（“种类”里的“钱币碎块”一列：信用点和 Thulium 会分成这么多块，矿石再多一块）。拾取之后，你的舰船会自己前往附近小行星上你可以拿的下一块碎块；你下达任何移动命令都会让它停下。

击碎时还可能整块留下一个 **Cluster Chunk**，放进造成最多伤害的队伍的矿石块里：**Regular Cluster Chunk** 从等级 1 起，**Mythical Cluster Chunk** 从等级 3 起，**Legendary Cluster Chunk** 从等级 4 起，Motherlode 最常给出。概率见[资源](/wiki/06-Items/Resources.md#regular-cluster-chunk)。幸运不会改变它们，P.E.T. 的幸运也一样。配上一块 Orvium Reinforced Plate，一个 chunk 就能在机库的摇篮里变成 [P.E.T.](/wiki/03-Mechanics/Pets.md)。

## 谁拿到碎块 {#who-gets-the-chunks}

小行星是共同的工作：任意数量的飞行员都可以用火箭、激光或 Mole 的脉冲击打它，碎块按每个人造成的伤害分配，而不是看谁先开火或最后开火。目标窗口的伤害栏会显示谁造成了多少，以及你到来之前已经造成了多少。一次击碎的信用点和 Thulium 只抽取一次，按伤害分配；矿石由造成伤害最多的几名飞行员分，稀有产出归造成伤害最多的那一位。造成的伤害不到“规则”里那个比例的飞行员什么也拿不到，游戏日志会这样告诉他。碎块会为每位获得报酬的飞行员各放一份。在一段时间内只有这位飞行员能拿，他的战队成员不能；之后对所有人开放。

## Mole P.E.T. {#the-mole-pet}

已对接的 **Mole**（[P.E.T.](/wiki/03-Mechanics/Pets.md#the-mole) 的一种类型）会在你飞行时为你工作：每 3 秒给你飞船约五个半船长以内最近的小行星一次脉冲，直到击碎，然后接着下一颗。它的脉冲以你的名义记入小行星受到的伤害，所以击碎给你的报酬就像你用火箭击碎的一样：碎块、发现物、Cluster Chunk 的几率和你的小行星任务。

- **能击碎多少。** 顶级的 Mole（20 级的传说）每小时击碎的小行星至少和用最好的火箭 Rivet III 打它们的飞行员一样多，较低的品级和等级则更少（[见表](/wiki/03-Mechanics/Pets.md#how-strong)）。它不消耗弹药，也不消耗火箭。你的激光、火箭、增幅器、增益道具、编队和 P.E.T. 的伤害都不会改变一次脉冲，而装甲拖慢脉冲就像拖慢火箭一样。
- **哪些小行星。** 范围内最近的、没有被别的小行星或 Energetic Wall 遮挡的。火箭能打伤的小行星都算：Motherlode 和残骸（Cache Pod、Scrap Hulk、Derelict Hulk、Derelict Cruiser）也算，别的飞行员打过的小行星也算，这时 chunk 照旧按伤害分配。你看到漂在背景里的残骸只是布景，不是小行星。在安全区里、隐形时、你跳跃时和你的飞船被摧毁时它不工作。
- **没有自己的上限。** Mole 在你飞行的每个小时都工作，不管你有没有碰键盘（闲置的飞船是靶子），没有任何每日上限会让它停下，无论是它自己的还是世界的。留下来的是对所有人都一样的限制：它够得着的小行星，以及它们多快重新长出来。它的碎块和你的一样全额支付。
- **每一只 Mole 都工作。** 自 0.4.27 起，你的 Station 里的每一只 Mole 都会工作，各有自己的无人机和光束，所以只要射程内的小行星足够，Mole 越多击碎的小行星越多。自 0.5.0 起，你的 Mole 可以处理同一颗小行星：每一只都选最近的那颗，所以射程内只有一颗小行星时，五只 Mole 全都围着它干活，更早把它击碎。在击碎小行星的那一次脉冲之后到达的脉冲会作废，所以较小的小行星花掉的 Mole 工作量，会比它的船体数值所示的略多一点。

## 规则 {#the-rules}

<!-- asteroids-rules:begin -->
<!-- Generated from server/Resources/Asteroids.json (and Rockets.json, Pets.json) by scripts/asteroids-wiki.sh: don't edit by hand. -->

- 对一颗小行星造成了至少 5% 伤害的飞行员，按造成的伤害比例分得它的碎块。若无人达到 5%，造成伤害最多的飞行员拿走全部。
- [小队](/wiki/03-Mechanics/Groups.md#sharing-kills)算作一名飞行员，它的份额按等级分给附近正在开火的队友。
- 一次击碎产生的碎块在 30 秒内只有放置它们的那位飞行员能拿，他的战队成员也不行。之后地图上的任何人都可以拿。无人拾取的碎块在 3 分钟后消失。
- 一张地图最多容纳 36 块碎块，包含在它能容纳的 64 个货箱之内：碎块不会挤走外星人的货箱，那些货箱也不会挤走碎块。当地图上没有地方放碎块时，它原本属于的那位飞行员会立刻拿到报酬。
- 信用点和 Thulium 在拾取碎块时支付，而不是在小行星碎裂时。能拿到的数量没有每日上限：每一块碎块都会全额支付它的信用点和 Thulium，不管你一天拾取多少块。
- 报酬对所有人都一样：没有任何高级会员加成、赛季商店增益、战队增益、Loot Luck 或增益道具会改变信用点、Thulium 或产出。[Resource Magnet Booster](/wiki/06-Items/Boosters.md) 会在你拾取矿石碎块时增加其中的资源，和对任何货箱一样。
- 装甲会从每次命中中扣掉它的点数，但一次命中至少有 20% 总会穿过。
- 范围爆炸对易碎的小行星造成的伤害是对其他小行星的 1.6 倍。
- 小行星从不出现在离安全环边缘 1,550 单位、离黑洞中心 5,000 单位或离地图边缘 600 单位以内的地方，也从不出现在离任何飞行员 1,200 单位以内的地方。
- 击碎之后，同种类的小行星会在地图上的另一处，经过该星区那一行所写的时间后重新长出来，前后浮动 25%。
- Motherlode 无论在哪个星区，都会在 约 1 小时后回来。

<!-- asteroids-rules:end -->

## 世界 {#the-worlds}

每个世界，Alpha、Beta 和 Gamma，在相同的位置都有各自的小行星（[世界](/wiki/03-Mechanics/Wipe-Timeline.md#worlds-alpha-beta-and-gamma)），所以你在自己世界里击碎的小行星，在别的世界里并没有被击碎。更大的世界意味着更大的船体和更高的报酬。

<!-- asteroids-worlds:begin -->
<!-- Generated from server/Resources/Asteroids.json (and Rockets.json, Pets.json) by scripts/asteroids-wiki.sh: don't edit by hand. -->

| 世界 | 船体 | 奖励倍率 |
| :--- | ---: | ---: |
| **Alpha** | ×1 | ×1 |
| **Beta** | ×1.5 | ×2 |
| **Gamma** | ×2 | ×3 |

下面的表给出的是 Alpha 小行星的数字。**船体**是世界对每颗小行星船体的倍率，**奖励倍率**是它对一次击碎的信用点和 Thulium 的倍率；矿石和稀有产出在每个世界里都一样。碎块全额支付：没有每日上限。

<!-- asteroids-worlds:end -->

## 它们在哪里 {#where-they-are}

三个企业的所有母星区和危险星区都有小行星，各有自己的组合：主要是它所在环的种类，再加上一两种来自上一环或下一环的“客人”。没有传送门通往的中立星区没有小行星。危险星区的小行星从表中的赛季日开始出现：在 Alpha 是 PvP 开启的那一天（[初次接触](/wiki/03-Mechanics/Wipe-Timeline.md)），在 Beta 和 Gamma 是第一天；其余的从第一天起就有。击碎之后，同种类的新小行星会在该星区那一行所写的时间后重新长出来。从赛季第一天起闪耀的脉冲星附近没有小行星；从赛季第 11 天起，巨型挖掘机和 Dormant Swamp 中心附近也没有小行星（[危险星区](/wiki/01-General/Danger-Sectors.md#where-everything-is)），活动 2 开始时在那里的岩石会消失。在 Beta 和 Gamma，巨型挖掘机周围的圈子同样从第一天起就保持空旷。

**Deep Void 的 `DV-2` 不一样。** 那里的小行星日夜不停地从北边落入黑洞，也没有会重新长出的小行星带。大多数是灰色的 Cinder，里面什么也没有；少数几种有报酬，船体和报酬对所有人都按 Gamma 计算。你的舰船不会绕开它们：被撞上会损失船体或护盾，而且谁也拿不到报酬。见 [DV-2, Event Horizon](/wiki/03-Mechanics/Deep-Void.md#dv-2-event-horizon)。

<!-- asteroids-maps:begin -->
<!-- Generated from server/Resources/Asteroids.json (and Rockets.json, Pets.json) by scripts/asteroids-wiki.sh: don't edit by hand. -->

| 星区 | 小行星 | 起始日 | 回归 | 种类 |
| :--- | ---: | ---: | ---: | :--- |
| `M-1` | 12 | 1 | 2 分钟 | 3 × Pebble, 3 × Cobble, 2 × Glimmer, 2 × Cache Pod, 2 × Ironhide |
| `T-1` | 12 | 1 | 2 分钟 | 3 × Rime, 3 × Cache Pod, 2 × Cobble, 2 × Pebble, 2 × Dark Chondrite |
| `G-1` | 12 | 1 | 2 分钟 | 4 × Glimmer, 2 × Pebble, 2 × Rime, 2 × Cobble, 2 × Nyx Geode |
| `M-2` | 14 | 1 | 3 分钟 | 4 × Ironhide, 3 × Dark Chondrite, 3 × Scrap Hulk, 2 × Vein Rock, 1 × Cobble, 1 × Pebble |
| `T-2` | 14 | 1 | 3 分钟 | 4 × Scrap Hulk, 3 × Dark Chondrite, 3 × Vein Rock, 2 × Nyx Geode, 2 × Rime |
| `G-2` | 14 | 1 | 3 分钟 | 4 × Nyx Geode, 3 × Vein Rock, 3 × Dark Chondrite, 2 × Ironhide, 2 × Glimmer |
| `M-3` | 16 | 1 | 5 分钟 | 3 × Plateback, 3 × Slag Block, 3 × Lode Rock, 3 × Cataclast, 2 × Derelict Hulk, 2 × Cataclysite Mass |
| `T-3` | 16 | 1 | 5 分钟 | 3 × Derelict Hulk, 3 × Slag Block, 3 × Cataclast, 3 × Lode Rock, 2 × Thulium Geode, 2 × Derelict Cruiser |
| `G-3` | 16 | 1 | 5 分钟 | 4 × Cataclast, 3 × Slag Block, 3 × Thulium Geode, 2 × Plateback, 2 × Lode Rock, 2 × Quorvium Boulder |
| `M-4` | 18 | 1 | 5 分钟 | 4 × Anvil, 4 × Cataclysite Mass, 4 × Quorvium Boulder, 2 × Derelict Cruiser, 2 × Vault Rock, 2 × Plateback |
| `T-4` | 18 | 1 | 5 分钟 | 4 × Derelict Cruiser, 4 × Quorvium Boulder, 4 × Cataclysite Mass, 2 × Thulium Cluster, 2 × Vault Rock, 2 × Thulium Geode |
| `G-4` | 18 | 1 | 5 分钟 | 5 × Quorvium Boulder, 3 × Cataclysite Mass, 3 × Anvil, 3 × Lode Rock, 2 × Thulium Cluster, 2 × Vault Rock |
| `DS-1` | 24 | 4（Beta 和 Gamma 为 1） | 5 分钟 | 8 × Rich Lode, 6 × Prism Cluster, 4 × Ancient Husk, 3 × Star Crystal, 2 × Vault Rock, 1 × Motherlode |
| `DS-2` | 24 | 4（Beta 和 Gamma 为 1） | 5 分钟 | 7 × Rich Lode, 7 × Ancient Husk, 3 × Star Crystal, 3 × Anvil, 3 × Derelict Cruiser, 1 × Motherlode |
| `DS-3` | 24 | 4（Beta 和 Gamma 为 1） | 5 分钟 | 9 × Prism Cluster, 5 × Rich Lode, 4 × Star Crystal, 3 × Quorvium Boulder, 2 × Cataclysite Mass, 1 × Motherlode |
| `DS-4` | 24 | 4（Beta 和 Gamma 为 1） | 5 分钟 | 9 × Rich Lode, 5 × Prism Cluster, 4 × Ancient Husk, 3 × Cataclysite Mass, 2 × Derelict Cruiser, 1 × Motherlode |

<!-- asteroids-maps:end -->

## 种类 {#the-kinds}

<!-- asteroids-kinds:begin -->
<!-- Generated from server/Resources/Asteroids.json (and Rockets.json, Pets.json) by scripts/asteroids-wiki.sh: don't edit by hand. -->

### 等级与 P.E.T. 部件 {#tiers-and-pet-parts}

小行星的**等级**是它所属种类所在的星区环：等级 1 到 4 是三个企业的 x-1 到 x-4 星区，等级 5 是危险星区。等级随大小升高：小行星越大，等级越高。但两者并不相同：大多数等级包含两种大小，表中已列出。目标窗口和悬停卡片会显示小行星的系列、大小和等级。

等级还决定另一种收获：**P.E.T. 部件**，即由 [P.E.T.](/wiki/03-Mechanics/Pets.md) 摇篮接收的 Cluster Chunk。表中给出被击碎的小行星留下每一种（普通、神话、传说）的概率（破折号：永远不会）。每一种在每颗被击碎的小行星上各掷一次，造成伤害最多的飞行员整块获得，幸运不会改变概率。Motherlode 有自己的概率。选中一颗小行星，目标窗口就会列出它所属种类的 P.E.T. 部件。

| 等级 | 星区 | 大小 | 种类 | [Regular Cluster Chunk](/wiki/06-Items/Resources.md#regular-cluster-chunk) | [Mythical Cluster Chunk](/wiki/06-Items/Resources.md#mythical-cluster-chunk) | [Legendary Cluster Chunk](/wiki/06-Items/Resources.md#legendary-cluster-chunk) |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: |
| 1 | `x-1` | 极小, 小型 | Pebble, Cobble, Glimmer, Rime, Cache Pod | 0.5% | – | – |
| 2 | `x-2` | 小型, 中型 | Dark Chondrite, Ironhide, Vein Rock, Nyx Geode, Scrap Hulk | 1% | – | – |
| 3 | `x-3` | 中型 | Slag Block, Plateback, Cataclast, Lode Rock, Derelict Hulk, Thulium Geode | 2.5% | 0.35% | – |
| 4 | `x-4` | 中型, 大型 | Quorvium Boulder, Cataclysite Mass, Anvil, Derelict Cruiser, Thulium Cluster, Vault Rock | 5% | 0.5% | 0.1% |
| 5 | 危险星区 | 大型 | Rich Lode, Prism Cluster, Ancient Husk, Star Crystal | 10% | 1% | 0.5% |
| 5 | 危险星区 | 巨型 | Motherlode | 20% | 5% | 3% |

小行星共有 27 种，分属 8 个系列。**针对火箭**写出该种类是按哪种火箭平衡的，以及在 Alpha 里大约需要多少枚才能击碎。**产出**是一次击碎抽取出的矿石和稀有产出，由它的碎块分着拿：百分比是那一行的几率，其他行一定会出。信用点和 Thulium 是一次击碎的 Alpha 数额。

### 岩石 {#stone}

普通岩石：没有装甲，也没有弱点。

| 种类 | 船体 | 大小 | 等级 | 特性 | 钱币碎块 | 针对火箭 | 信用点 | Thulium | 产出 | 出现位置 |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Pebble** | 11,500 | 极小 | 1 | – | 1 | 约 3 ⁠枚 [Rivet I](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 9,000–14,850 | 29%：3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3 (42%) | `M-1`, `T-1`, `G-1`, `M-2` |
| **Cobble** | 11,500 | 小型 | 1 | – | 1 | 约 3 ⁠枚 [Rivet I](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 7,200–12,000 | 28%：3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3–6 (87%) | `M-1`, `T-1`, `G-1`, `M-2` |
| **Dark Chondrite** | 12,000 | 小型 | 2 | – | 1 | 约 2 ⁠枚 [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 7,050–11,850 | 64%：3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3–9 (86%), [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3 (70%); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (2%) | `T-1`, `M-2`, `T-2`, `G-2` |
| **Vein Rock** | 18,000 | 小型 | 2 | – | 1 | 约 3 ⁠枚 [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 13,350–22,350 | 50%：3–9 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3 (83%), [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3 (34%); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (2%) | `M-2`, `T-2`, `G-2` |
| **Slag Block** | 24,000 | 中型 | 3 | – | 2 | 约 4 ⁠枚 [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 18,600–31,050 | 50%：3–9 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3 (68%), [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 3 (89%); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1.5%) | `M-3`, `T-3`, `G-3` |
| **Cataclast** | 36,000 | 中型 | 3 | – | 2 | 约 5 ⁠枚 [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 22,350–37,200 | 50%：6–15 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 6–12, [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–15; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1.5%) | `M-3`, `T-3`, `G-3` |
| **Lode Rock** | 52,000 | 中型 | 3 | – | 2 | 约 7 ⁠枚 [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 34,950–58,200 | 50%：18–39 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 6–12, [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–18; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1.5%) | `M-3`, `T-3`, `G-3`, `G-4` |
| **Cataclysite Mass** | 72,000 | 大型 | 4 | – | 2 | 约 7 ⁠枚 [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 44,700–74,550 | 50%：18–45 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 12–21, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–15 (97%); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3%) | `M-3`, `M-4`, `T-4`, `G-4`, `DS-3`, `DS-4` |
| **Rich Lode** | 80,000 | 大型 | 5 | – | 3 | 约 8 ⁠枚 [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 61,800–102,900 | 50%：39–90 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–18, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–12 (95%); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (8%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (5%) | `DS-1`, `DS-2`, `DS-3`, `DS-4` |

### 冰 {#ice}

冻结的岩石：没有装甲，也没有弱点。

| 种类 | 船体 | 大小 | 等级 | 特性 | 钱币碎块 | 针对火箭 | 信用点 | Thulium | 产出 | 出现位置 |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Rime** | 12,000 | 小型 | 1 | – | 1 | 约 3 ⁠枚 [Rivet I](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 8,250–13,650 | 54%：3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3 (97%) | `T-1`, `G-1`, `T-2` |

### 水晶 {#crystal}

易碎：范围爆炸对水晶小行星造成的伤害比直接命中更大。

| 种类 | 船体 | 大小 | 等级 | 特性 | 钱币碎块 | 针对火箭 | 信用点 | Thulium | 产出 | 出现位置 |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Glimmer** | 12,500 | 极小 | 1 | 爆炸 ×1.6 | 1 | 约 3 ⁠枚 [Rivet I](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 8,550–14,250 | 57%：3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3–6 (67%) | `M-1`, `G-1`, `G-2` |
| **Nyx Geode** | 26,000 | 中型 | 2 | 爆炸 ×1.6 | 2 | 约 4 ⁠枚 [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 16,650–27,750 | 50%：9–21 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3–15 (89%), [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3–6 (73%); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (2%) | `G-1`, `T-2`, `G-2` |
| **Quorvium Boulder** | 48,000 | 中型 | 4 | 爆炸 ×1.6 | 2 | 约 5 ⁠枚 [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 29,850–49,650 | 50%：12–30 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–15, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–9 (97%); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3%) | `G-3`, `M-4`, `T-4`, `G-4`, `DS-3` |
| **Prism Cluster** | 100,000 | 大型 | 5 | 爆炸 ×1.6 | 3 | 约 10 ⁠枚 [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 71,550–119,400 | 50%：27–60 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 18–33, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 9–15; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (8%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (5%) | `DS-1`, `DS-3`, `DS-4` |

### 残骸 {#salvage}

残骸和吊舱：里面有 Ship Fragment。

| 种类 | 船体 | 大小 | 等级 | 特性 | 钱币碎块 | 针对火箭 | 信用点 | Thulium | 产出 | 出现位置 |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Cache Pod** | 14,000 | 极小 | 1 | – | 1 | 约 3 ⁠枚 [Rivet I](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 9,000–14,850 | 29%：3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3 (79%), [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 3–6 (76%) | `M-1`, `T-1` |
| **Scrap Hulk** | 20,000 | 小型 | 2 | – | 1 | 约 3 ⁠枚 [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 12,150–20,400 | 91%：3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3–6 (96%), [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3 (59%), [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 3–12 (96%); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (2%) | `M-2`, `T-2` |
| **Derelict Hulk** | 52,000 | 中型 | 3 | – | 2 | 约 7 ⁠枚 [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 33,150–55,200 | 50%：9–18 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3–12 (92%), [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 6–12, [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 21–39; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1.5%) | `M-3`, `T-3` |
| **Derelict Cruiser** | 72,000 | 大型 | 4 | – | 2 | 约 7 ⁠枚 [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 46,050–76,800 | 50%：18–39 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 3–15 (95%), [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–6 (97%), [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 15–30; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3%) | `T-3`, `M-4`, `T-4`, `DS-2`, `DS-4` |

### 铁 {#iron}

有装甲：每次命中都会因装甲损失点数，所以它们需要比船体所暗示的更强的火箭。

| 种类 | 船体 | 大小 | 等级 | 特性 | 钱币碎块 | 针对火箭 | 信用点 | Thulium | 产出 | 出现位置 |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Ironhide** | 14,000 | 小型 | 2 | 装甲 500 | 1 | 约 3 ⁠枚 [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 13,050–21,750 | 98%：3 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3 (81%), [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3 (33%); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (2%) | `M-1`, `M-2`, `G-2` |
| **Plateback** | 36,000 | 中型 | 3 | 装甲 1,500 | 2 | 约 7 ⁠枚 [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 29,700–49,650 | 50%：6–18 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3–12 (82%), [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 3–15 (90%), [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 18–36; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1.5%) | `M-3`, `G-3`, `M-4` |
| **Anvil** | 80,000 | 大型 | 4 | 装甲 3,000 | 2 | 约 11 ⁠枚 [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 70,650–117,750 | 50%：24–60 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–18, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–12 (89%), [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 24–48; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3%) | `M-4`, `G-4`, `DS-2` |

### 宝藏 {#treasure}

出手最大方的：每一种支付的信用点和 Thulium 都比它所在环的平均小行星更多。

| 种类 | 船体 | 大小 | 等级 | 特性 | 钱币碎块 | 针对火箭 | 信用点 | Thulium | 产出 | 出现位置 |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Thulium Geode** | 66,000 | 中型 | 3 | 爆炸 ×1.6 | 2 | 约 9 ⁠枚 [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 42,450–70,800 | 72–168 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3–15 (97%), [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–15; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1.5%) | `T-3`, `G-3`, `T-4` |
| **Thulium Cluster** | 100,000 | 大型 | 4 | – | 2 | 约 10 ⁠枚 [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 62,100–103,500 | 42–99 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–15, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–12 (81%); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3%) | `T-4`, `G-4` |
| **Vault Rock** | 130,000 | 大型 | 4 | – | 3 | 约 13 ⁠枚 [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 101,250–168,900 | 50%：36–84 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 6–12, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–9 (84%); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3%) | `M-4`, `T-4`, `G-4`, `DS-1` |
| **Star Crystal** | 150,000 | 大型 | 5 | 爆炸 ×1.6 | 3 | 约 15 ⁠枚 [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 109,500–182,550 | 60–141 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 12–24, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 6–12; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (8%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (5%) | `DS-1`, `DS-2`, `DS-3` |

### 遗物 {#relic}

一艘死去的虫群舰船的外壳：有装甲，稀有产出丰富。

| 种类 | 船体 | 大小 | 等级 | 特性 | 钱币碎块 | 针对火箭 | 信用点 | Thulium | 产出 | 出现位置 |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Ancient Husk** | 120,000 | 大型 | 5 | 装甲 2,000 | 3 | 约 15 ⁠枚 [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 103,950–173,250 | 50%：51–117 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 15–30, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 9–15; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (16%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (10%) | `DS-1`, `DS-2`, `DS-4` |

### 泰坦 {#titan}

最大的一种，给小队打的岩石。

| 种类 | 船体 | 大小 | 等级 | 特性 | 钱币碎块 | 针对火箭 | 信用点 | Thulium | 产出 | 出现位置 |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Motherlode** | 450,000 | 巨型 | 5 | – | 3 | 约 43 ⁠枚 [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 348,900–581,400 | 165–381 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 51–96, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 27–48; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (8%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (5%) | `DS-1`, `DS-2`, `DS-3`, `DS-4` |

<!-- asteroids-kinds:end -->

## 它不给什么 {#what-it-does-not-give}

小行星不算击杀。击碎它不会给经验值、荣誉、击杀数、PvE 或 PvP 点数、排名、[重置点数](/wiki/03-Mechanics/Wipe-Timeline.md#earning-wipe-points)、无人机经验值，也不推进任何[任务](/wiki/03-Mechanics/Quests.md)，每个等级的[小行星任务](/wiki/03-Mechanics/Quests.md#levels)除外。赛季商店的增益也对它无效。它给的是表里写的东西：信用点、Thulium 和矿石，[资源](/wiki/06-Items/Resources.md)页面把它们和外星人的掉落一起列了出来。

## 小贴士 {#tips}

- **先用这个种类所针对的火箭。** 较弱的火箭也能击碎小行星，但需要更多火箭和更多计时器时间。更强的更快，但一次命中超出剩余船体的那部分伤害会浪费，而且无论打中什么，一枚火箭的花费都一样。
- **水晶用爆炸，铁用力量。** Scatter 或 Ember 是对付易碎小行星的火箭，有装甲的则需要比它船体所暗示的更强的火箭，因为装甲会从每次命中中扣掉它的点数。
- **让激光在两发火箭之间工作。** 它们每秒开火一次，消耗的是弹药而不是火箭，但一轮齐射只有对飞船伤害的 5%：它们是对火箭的补充，而不是替代。
- **留意供给。** 碎块没有每日上限，但一个星区的小行星数量有限，每一颗都要过一会儿才会重新长出来；在拥挤的星区里每位飞行员分到的更少，所以换到清静一点的星区吧。
- **大的一起打。** 小行星 Motherlode 是给小队打的岩石：小队算作一名飞行员，它的份额按等级分给附近正在开火的队友。Mole 也会处理它，替驾驶它的飞行员工作。
- **留意星区。** 小行星不会还击，但它们周围的星区里仍有外星人，危险星区里还有其他飞行员。
- **善用它们，也要提防。** 你和对手或外星人之间的小行星会让双方的激光互相够不到。隔着你正在开采的小行星朝你开火的对手会伤到它，并像其他飞行员一样按所造成的伤害获得报酬。
