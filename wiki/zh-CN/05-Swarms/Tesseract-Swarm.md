<!-- wiki-i18n source: a6cac910afb7b46d -->
<!-- wiki-i18n title: Tesseract 虫群 -->
# Tesseract 虫群 {#tesseract-swarm}

Tesseract 虫群是一艘巨大的母舰 **Tesseract**，以及它在被击中期间放出的 **Facet**。Tesseract 待在[危险星区](/wiki/01-General/Danger-Sectors.md) `DS-4` 的固定位置，没有自己的武器，也从不离开自己的星区。它为最强飞行员组成的超大型小队而设：船体和护盾远超 Crystalys，一旦无人理会就会自行修复。危险星区是 PvP 星区，所以这场战斗除了 Facet 之外，还可能引来对手。

## 一览 {#at-a-glance}

<!-- tesseract-glance:begin -->
<!-- Generated from server/Resources/Swarms.json (and Rockets.json, Values/ranking-config.json, Data/Seeds/items.json) by scripts/swarms-wiki.sh: don't edit by hand. -->

- **位置**：危险星区 `DS-4`
- **数量**：每个世界一个
- **出现**：从赛季第 4 天起，直到重置（Beta 和 Gamma：从赛季第 1 天起）
- **头领**：Tesseract
- **驻地**：星区地图上点 25,900, 11,900 周围 2,500 单位以内
- **再生**：Alpha 中每秒 125,000 HP，先船体后护盾，在 5 秒 没有受到伤害之后开始
- **随从**：最多 100 × Facet，头领被击中期间每 5 秒 再来 20 个
- **随从出现条件**：仅在头领最近 5 秒 内被击中时，出现在距它 400 单位以内
- **追猎者**：每个 Facet 都在头领周围、距头领 3,600 单位以内自行飞行，不追击任何人。只要击中过头领的飞行员进入射程，它就向其中最近的一个开火。没有目标时，它会继续绕着头领飞行，并在最后一次命中后 20 秒 离去
- **头领被击毁后**：头领被击毁后 1 分钟，随从会离开，即使它们正在攻击
- **回归**：头领 被击毁 {{guide:vitals.respawn@Tesseract#1;Tesseract#2;Tesseract#3}} 后， 在同一星区
- **召回**：先为 [旅行者指南](/wiki/03-Mechanics/Travelers-Guide.md) 扫描它 5 次（Scanner II 算两次），之后可在它死亡期间从该条目召回。一次召回需要从你的机库取出 6 Reinforced Hull Plate, 6 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate, 3 Power Core, 2 Ancient Control Unit 和 14 Dark Matter，在 Alpha 还需 870,500 信用点和 1,741 Thulium（Beta 为 2 倍，Gamma 为 3 倍）。首领在呼叫 1 分钟 后到达，难度为你所在世界的等级；该星区在 5 分钟 内不能再次召回。无人触碰的首领会在 10 分钟 后离开，召回费用会退还。被击中且仍然存活的首领会在 1 小时 后离开，召回费用不退还。
- **通知**：该星区的飞行员会被告知头领何时出现、何时被击毁。这些是系统行：它们显示在聊天的**系统**标签页中，带有未读计数，不会出现在**全球**或**本地**标签页里。击杀播报会写明获得这次击杀功劳的飞行员。

<!-- tesseract-glance:end -->

## 成员 {#the-members}

- **Tesseract**：比 Crystalys 大许多倍的立方体母舰，由暗色锻铁制成，接缝处炽红发光，头顶显示名字。它被击中时，前壁的舱口会打开，屋顶的笼架里有一枚发光的立方体在旋转。它是被动的：没人伤害它时，它在自己的区域内缓缓漂移；一旦有飞行员击中它，它就停下来守住位置。它不开火，也不追击任何人；它的防御是体型、自我修复和它放出的 Facet。
- **Facet**：由同样的暗色铁制成的小型快速舰船，边缘炽红发光，机头有一枚发亮的透镜，两侧有两块悬浮的翼板。它只在 Tesseract 被击中期间存在。它不追击任何人：留在 Tesseract 附近，朝它周围的随机地点自行飞出短程航线，只要有击中过 Tesseract 的飞行员进入射程，就向其中最近的一个开火。Tesseract 无人理会时便离去。它比任何舰船都快，所以逃离虫群没有用，但远离 Tesseract 的飞行员根本不会被它攻击。

## 战斗过程 {#how-the-fight-goes}

- **带上超大型小队，一起出手。** Tesseract 的船体和护盾是数百万点的血池，所以即使是强力舰船组成的大队，战斗也很漫长；奖励按伤害分配：在场的每个飞行员都算数。
- **永远不要放过它。** 只要在*一览*列表给出的时间内没人伤害它，它就会按那个速度先修复船体、再修复护盾，所以几秒钟的停顿就可能毁掉长长一分钟的努力。完全修复的 Tesseract 会忘掉是谁伤害过它：奖励和战利品按击毁它的那场战斗的伤害来算。
- **每次命中都会召来 Facet。** Tesseract 被击中期间，每隔几秒就有一批 Facet 出现在它附近，最多到*一览*列表给出的上限。没人击中它时不会再来，已经在场的会等待并离去。
- **Facet 在 Tesseract 周围飞行，向射程内的人开火。** 它们不追击伤害最高的人，也不追击任何一名飞行员：每个 Facet 都朝 Tesseract 周围一大圈内的随机地点、向各个方向自行飞出短程航线，只要有击中过 Tesseract 的飞行员进入射程，就向其中最近的一个开火。紧靠在一起的队伍同一时间处于射程内的 Facet 更少，还能分摊它们的火力，而分散在 Tesseract 四周的队伍则不然。Facet 的船体和护盾很少，击落一个的奖励与 [Phantasm](/wiki/04-Aliens/Phantasm.md) 相同，还能替附近的飞行员挡掉一轮齐射。没有击中过 Tesseract 的飞行员不是它们的目标。
- **离得足够远的人会被放过。** Facet 不会离开 Tesseract 超过*一览*列表所给的距离；待在这个距离和 Facet 激光射程之外的飞行员，无论造成过多少伤害，都不会被攻击。没有目标的 Facet 会继续在 Tesseract 周围飞行，Tesseract 无人理会时便离去。
- **Beta 和 Gamma 更难。** 这些世界的虫群更强（[世界](/wiki/05-Swarms/Swarms.md#the-worlds)），Tesseract 的自我修复和每个 Facet 的齐射也是如此。
- **危险星区是 PvP。** 对手可能在战斗中途攻击你们的队伍。残骸旁没有货箱可供他守候：战利品放在[私人货箱](/wiki/03-Mechanics/Cargo.md#private-boxes)中，拿到报酬的一方里每名赚到份额的飞行员一个，只有那名飞行员看得见、拿得到。别一个人去。
- **Tesseract 会回来。** 过了*一览*列表给出的时间，它会满状态地回到原来的位置。

## 首领的三个阶段 {#the-leaders-three-steps}

<!-- mob-ladder:begin -->
<!-- Generated from server/Resources/MobAbilities.json (and the client's locales/<language>/mobs.toml) by scripts/mob-abilities-wiki.sh: don't edit by hand. -->

这场战斗有三个阶段（[运作方式](/wiki/03-Mechanics/Special-Abilities.md#the-bosses-three-steps)）；每个只发生一次，完全修复后会从头开始。

- **低于三分之二时**: 在通常数量之外，一次再来 20 个Facets。

<!-- mob-ladder:end -->

## 奖励与掉落 {#rewards-and-drops}

Tesseract 的奖励与这场战斗的分量相称：相当于许多 Crystalys 的总和，而就它承受的伤害而言，比报酬最高的外星人 Crystalys 更高。奖励按伤害在与它战斗的飞行员之间分配（[Boss 击杀如何支付奖励](/wiki/05-Swarms/Swarms.md#how-a-boss-kill-pays)）。没有给伤害最多者的货箱。拿到报酬的一方里，每名赚到份额的飞行员都会得到自己的一个[私人货箱](/wiki/03-Mechanics/Cargo.md#private-boxes)，只有他自己看得见、拿得到，保留 10 分钟，里面有 Reinforced Hull Plate、Velkonite Reinforced Plate、Orvium Reinforced Plate、Power Core、Ancient Control Unit 和 Dark Matter。它按他的伤害份额掷出，和 [Clan Warden](/wiki/03-Mechanics/Clans.md#warden-pay-and-loot) 的战利品一样：造成五分之一伤害的人，大约得到表中数量的五分之一；在队伍里，[赚到份额](/wiki/03-Mechanics/Cargo.md#personal-crates)的飞行员平分队伍的部分。Dark Matter 对每名飞行员有上限：一次击杀他最多得到 5 个，无论他的份额多大（在队伍里先划出每名飞行员的部分，上限按每名飞行员各自计算），超出上限的部分会丢失，不会分给别人。Facet 支付的信用点、Thulium、XP 和荣誉与 [Phantasm](/wiki/04-Aliens/Phantasm.md) 相同，它的击杀也会被计入（统计、成就，以及无人机和 P.E.T. 的经验），但不掉落东西，也不增加 PvE 点数。

## 数值 {#the-numbers}

虫群舰船在三个世界中的数值（[世界](/wiki/05-Swarms/Swarms.md#the-worlds)）。

<!-- tesseract-members:begin -->
<!-- Generated from server/Resources/Swarms.json (and Rockets.json, Values/ranking-config.json, Data/Seeds/items.json) by scripts/swarms-wiki.sh: don't edit by hand. -->

### Tesseract

基于 Crystalys，拥有其 1,250% 的船体；没有武器，护盾和速度为自己的数值。

| | Alpha | Beta | Gamma |
| :--- | ---: | ---: | ---: |
| 船体 | {{guide:vitals.hull@Tesseract#1}} | {{guide:vitals.hull@Tesseract#2}} | {{guide:vitals.hull@Tesseract#3}} |
| 护盾 | {{guide:vitals.shield@Tesseract#1}} | {{guide:vitals.shield@Tesseract#2}} | {{guide:vitals.shield@Tesseract#3}} |
| 激光伤害 （每秒一轮齐射） | 无 | 无 | 无 |
| 速度 | {{guide:vitals.speed@Tesseract#1}} | {{guide:vitals.speed@Tesseract#2}} | {{guide:vitals.speed@Tesseract#3}} |
| 激光射程 | – | – | – |
| 仇恨范围 | 被攻击时 | 被攻击时 | 被攻击时 |
| 每秒修复（5 秒 没有受到伤害之后；先船体后护盾） | 125,000 | 187,500 | 250,000 |
| 信用点 | {{guide:spoils.pay.credits@Tesseract#1}} | {{guide:spoils.pay.credits@Tesseract#2}} | {{guide:spoils.pay.credits@Tesseract#3}} |
| Thulium | {{guide:spoils.pay.thulium@Tesseract#1}} | {{guide:spoils.pay.thulium@Tesseract#2}} | {{guide:spoils.pay.thulium@Tesseract#3}} |
| 经验值（XP） | {{guide:spoils.pay.experience@Tesseract#1}} | {{guide:spoils.pay.experience@Tesseract#2}} | {{guide:spoils.pay.experience@Tesseract#3}} |
| 荣誉 | {{guide:spoils.pay.honor@Tesseract#1}} | {{guide:spoils.pay.honor@Tesseract#2}} | {{guide:spoils.pay.honor@Tesseract#3}} |
| 每次击杀的 PvE 积分 | 42 | 42 | 42 |

**拿到报酬的一方里每名赚到份额的飞行员的掉落**：每人一个货箱，只属于他，装有这些数量中他的份额。

| 物品 |
| :--- |
| {{guide:spoils.box@Tesseract#1;Tesseract#2;Tesseract#3}} |

### Facet

基于 Seeker，拥有其 2,500% 的船体和 556% 的激光伤害；护盾、速度和射程为自己的数值。

| | Alpha | Beta | Gamma |
| :--- | ---: | ---: | ---: |
| 船体 | {{guide:vitals.hull@Facet#1}} | {{guide:vitals.hull@Facet#2}} | {{guide:vitals.hull@Facet#3}} |
| 护盾 | {{guide:vitals.shield@Facet#1}} | {{guide:vitals.shield@Facet#2}} | {{guide:vitals.shield@Facet#3}} |
| 激光伤害 （每秒一轮齐射） | {{guide:vitals.dps@Facet#1}} | {{guide:vitals.dps@Facet#2}} | {{guide:vitals.dps@Facet#3}} |
| 速度 | {{guide:vitals.speed@Facet#1}} | {{guide:vitals.speed@Facet#2}} | {{guide:vitals.speed@Facet#3}} |
| 激光射程 | 900 | 900 | 900 |
| 仇恨范围 | 被攻击时 | 被攻击时 | 被攻击时 |
| 信用点 | {{guide:spoils.pay.credits@Facet#1}} | {{guide:spoils.pay.credits@Facet#2}} | {{guide:spoils.pay.credits@Facet#3}} |
| Thulium | {{guide:spoils.pay.thulium@Facet#1}} | {{guide:spoils.pay.thulium@Facet#2}} | {{guide:spoils.pay.thulium@Facet#3}} |
| 经验值（XP） | {{guide:spoils.pay.experience@Facet#1}} | {{guide:spoils.pay.experience@Facet#2}} | {{guide:spoils.pay.experience@Facet#3}} |
| 荣誉 | {{guide:spoils.pay.honor@Facet#1}} | {{guide:spoils.pay.honor@Facet#2}} | {{guide:spoils.pay.honor@Facet#3}} |
| 每次击杀的 PvE 积分 | 0 | 0 | 0 |

**掉落**：无。击杀只支付信用点、Thulium、经验值和荣誉。

<!-- tesseract-members:end -->
