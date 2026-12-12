<!-- wiki-i18n source: 2aa05cb06886fabf -->
<!-- wiki-i18n title: Davidski -->
# Davidski

Davidski 是一位会飞的商人。他是一艘和平的 NPC 飞船，每天出现一次，时间无人通知，并巡逻一个[危险星区](/wiki/01-General/Danger-Sectors.md)，拥有游戏里最好的装备，并以商店价格的许多倍出售[拍卖行](/wiki/03-Mechanics/Auction.md)里列出的所有物品，库存永不枯竭。他不属于任何企业，不在任何排行榜上，也从不先开火。你可以在拍卖行向他购买，也可以在太空中与他战斗。

## 他在哪里 {#where-he-is}

- **每天一次，不作通知**：在每个[世界](/wiki/03-Mechanics/Wipe-Timeline.md#worlds-alpha-beta-and-gamma)里，他每个 UTC 日出现一次，时刻在 00:00 到 20:00 UTC 之间，每个世界、每一天都不同。没有人会收到通知：聊天里没有，游戏日志里没有，也没有任何提示。他会一直飞行，直到被击毁或当天结束。
- **每天一个危险星区**：他按 `DS-1`、`DS-2`、`DS-3` 的顺序轮流飞行，每天一个，在每个世界里他都在同一个星区拥有自己的飞船。
- **如何找到他**：靠自己去找。只有身在他所飞行星区的飞行员才能看到他：他的名字是金色的，前面有一个商店图标；小地图把他画成圆环中的金色圆点。银河地图不会显示他。拍卖行里他的某一行的详情只会告诉你他今天是否出现：**今天在飞行**、**今天未出现**或**今天已被击毁**。在哪里、什么时候，它们从不透露。
- **当天结束时**，如果一分钟内没有人命中他，他就会离开。战斗绝不会被午夜打断：15 分钟后，无论发生什么，他都会离开。第二天的 Davidski 会在第二天的时刻出现在下一个星区。
- **重置之后**他的飞船会重新生成，但他这一天的状态会被记住：如果他已经出现且没有被击毁，就会立刻回来；如果已被击毁，则要到第二天才会再出现。

## 他的飞船 {#his-ship}

一艘涂成金色的 **Ironclad TITANIC**，保持 TITANIC 自身的尺寸，配备每种部件中最好的，并锻造至升华：

| 部分 | 物品 |
|---|---|
| 激光 | 10 把 Helios Beam，每把装有 Damage Amp IV、Crit Amp IV 和 Penetration Amp IV |
| 护盾与引擎 | 11 个 Heavy Shield Core 和 4 个 Adaptive Core，每个装有 Capacity 和 Absorption Shield Cell IV，或 Impulse 和 Momentum Thruster IV |
| 附件 | Repair Drone IV、Auto-Repair CPU 和 Base CPU II |
| 船体 | 15 块 Hull Plating III |

在 Alpha 强度下，他拥有 **{{guide:vitals.hull@Davidski}} 船体**、**{{guide:vitals.shield@Davidski}} 护盾**（15 秒未被命中后每秒恢复 {{guide:vitals.shieldRecharge@Davidski}}）、{{guide:vitals.absorbance@Davidski}} 吸收率、速度 {{guide:vitals.speed@Davidski}}、射程 945，以及每秒 **{{guide:vitals.dps@Davidski}}** 的齐射。Beta 是这些数值的 1.5 倍，Gamma 是 2 倍，和所有外星人一样。

## 与他战斗 {#fighting-him}

- **他是和平的。** 他沿着自己的路线飞行，不攻击任何人。处于安全环内的飞行员，或处于隐身状态的飞行员，都不是他的目标。
- **他会还击。** 谁伤了他，谁就成为他的目标：他会飞向能够到达的第一个攻击者，打出齐射，并在最后一次被命中十秒后放弃追击。不管他一分半钟，他就会恢复如初（护盾 15 秒后恢复，船体从最后一次被命中 30 秒后开始每秒恢复 2%）。
- **主动向他开火。** 双击不会对他开火，和企业飞行员的飞船一样：先选中他，再使用攻击键或弹药槽位。
- **企业飞行员不会介入**：和所有虫群飞船一样，他与他们无关。
- **冬季活动期间，他是Santa Davidski。** 他的飞船是带白色镶边的红色，四头驯鹿与他同行。在他或其中一头被击中之前，它们不会攻击任何人；被击中后，四头会一起扑向第一个开火的飞行员。驯鹿不给奖励也不掉落物品，他自己的奖励和上限不变。单独一名飞行员无法赢下这场战斗：请带上队伍。

### 被击毁 {#destroyed}

他像 Boss 一样支付奖励，按每位飞行员造成的伤害分配（低于 5% 伤害的份额什么也得不到，和任何虫群 Boss 一样），并为造成最多伤害的飞行员留下一个[货箱](/wiki/03-Mechanics/Cargo.md)：

| | Alpha | Beta | Gamma |
|---|---:|---:|---:|
| 信用点 | {{guide:spoils.pay.credits@Davidski}} | {{guide:spoils.pay.credits*2@Davidski}} | {{guide:spoils.pay.credits*3@Davidski}} |
| Thulium | {{guide:spoils.pay.thulium@Davidski}} | {{guide:spoils.pay.thulium*2@Davidski}} | {{guide:spoils.pay.thulium*3@Davidski}} |
| 经验 | {{guide:spoils.pay.experience@Davidski}} | {{guide:spoils.pay.experience*2@Davidski}} | {{guide:spoils.pay.experience*3@Davidski}} |
| 荣誉 | {{guide:spoils.pay.honor@Davidski}} | {{guide:spoils.pay.honor*2@Davidski}} | {{guide:spoils.pay.honor*3@Davidski}} |

| 它的箱子 |
|---|
| {{guide:spoils.box@Davidski}} |

一次击毁**不会给你的 PvE 排行增加积分**（他不在任何排行榜上，见下文）；它支付的经验和其他经验一样计算，并以 Davidski 的名字记入你的击毁统计。

- **他每天最多被击毁一次。** 被击毁后，他要到下一个 UTC 日才会再出现，在那天的时刻以满船体回来。他被击毁的消息不会通知任何人；与他交战的飞行员只会看到自己的报酬。
- **他最多为每名飞行员的每天两次击毁、为每个世界的每天八次击毁支付报酬**（UTC）。每个世界每天只有一个 Davidski，这些上限很少起作用；超出之后你会收到通知，击毁没有报酬。

## 向他购买 {#buying-from-him}

他的存货就在拍卖行的**市场**列表里，排在飞行员的挂单之后：拍卖行列出的 84 种物品，每种一行信用点、一行 Thulium（共 168 行），价格按一组计，带有他金色的名字、**NPC** 徽章，数量和剩余时间处是无穷符号。市场的搜索、分类以及附魔和货币筛选会像对待任何挂单一样缩小他的行（他的物品是标准品质），列表的每一种排序都把它们放在最后一个飞行员挂单之后（按价格时，它们彼此之间从最便宜排到最贵）。选一行可以看详情并**购买**；购买交给他，而不是飞行员。价格如下：

- 商店出售的物品，**信用点价格为商店价格的 100 倍，Thulium 价格为 40 倍**；以一种货币标出的商店价格，按每 Thulium 200 信用点折算成另一种货币。Repair Drone I（商店价 5,000 信用点）为 500,000 信用点或 1,000 Thulium，Quantum Laser I 为 800,000 信用点或 1,600 Thulium，火箭每枚 50,000 到 100,000 信用点。两种价格价值并不相同：按每 Thulium 200 信用点算，1,000 Thulium 只相当于 200,000 信用点。
- 商店不出售的装备是他的最后手段：**信用点价格为参考价值的 200 倍，Thulium 价格为 80 倍**，并且至少是获取它的其他最便宜途径（自己制造，或其他飞行员的价格）的 50 倍。Quantum Laser III 为 84,966,000 信用点或 169,932 Thulium，Helios Beam 为 682,192,400 信用点或 1,364,388 Thulium，Hull Plating III 为 1,271,074,400 信用点或 2,542,152 Thulium。这些行带有一个小的**最后手段**徽章，下面的稀有资源也一样。
- **制造所用的稀有资源，两种货币的价格都要再乘以 1,000**：即配方作为材料使用的资源（Ship Fragment、Cataclysite、Power Core、Quorvium、Daraxium、Nyxite、Reinforced Hull Plate、Velkonite Reinforced Plate、Orvium Reinforced Plate 和 Dark Matter），以及 Experimental Fusion Core。Power Core 为 20,000,000 信用点或 40,000 Thulium，十个一组的 Quorvium 为 16,000,000 信用点或 32,000 Thulium，Experimental Fusion Core 为 44,000,000 信用点或 88,000 Thulium，Velkonite Reinforced Plate 为 1,491,000,000 信用点或 2,982,000 Thulium，Orvium Reinforced Plate 为 4,558,200,000 信用点或 9,118,000 Thulium。商店出售的其余一切（其他弹药、火箭、低阶装备）仍按第一条的价格。把鼠标指向稀有资源的价格，会出现说明。
- **库存永不枯竭。** 一次购买最多 1,000 组（不可堆叠的物品为 25 件），火箭可携带至其堆叠上限，和别处一样。
- **没有每日限额。** 拍卖行的每日购买限额和两名飞行员之间的限额，针对的是飞行员向飞行员购买；他不是任何人，也没有东西转移给任何人。没有税和押金：你付出的钱会从游戏中消失。
- **你得到的是普通物品**：不是[可交易](/wiki/03-Mechanics/Auction.md#marketable-items)的，所以不能为其他飞行员上架。
- **拍卖行的规则依然适用**：5 级、暂停、封禁和拍卖行的关闭日。无论他是否在飞行，他的行都一样，也没有可取消或可竞价的东西。

## 排行榜 {#rankings}

他**不在任何排行榜上**。排行榜页面的**名人堂**只列出飞行员，每个世界的 PvE 和 PvP 两张表都是如此，资料页中的名次也只计算飞行员。

- **击毁他不计 PvE 积分。** 排行榜页面 PvE 积分旁边的列表不显示他，[军衔](/wiki/03-Mechanics/Ranks.md)表里也没有他的一行。击毁所支付的经验和其他经验一样计算，所以你的等级和随之而来的积分，会像任何一次击毁之后一样上升。
- **他没有排行行，也没有资料页。** 他没有账号，也不会占走任何飞行员的名次：各张表和资料页中的名次，与没有他时完全相同。
- **他不属于任何企业**，所以不在决定[军衔](/wiki/03-Mechanics/Ranks.md)的任何企业阶梯上，也不会戴上王冠。
