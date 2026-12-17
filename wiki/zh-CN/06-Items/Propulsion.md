<!-- wiki-i18n source: 9ead3d31bf4cc109 -->
<!-- wiki-i18n title: 推进 -->
# 推进与速度 {#propulsion-speed}

推进系统决定你舰船的移动速度和机动性。

## 一分钟了解 {#in-one-minute}

- **引擎产生速度，推进器装在引擎里为它增加速度。** 一台引擎可装一到三个推进器（Engine I 一个，Engine II 两个，Engine III 和 IV 三个），自适应核心也一样（它的等级决定数量）。
- **两个系列，每个五阶。** Impulse Thruster 提供最多的固定速度，Momentum Thruster 提供的固定速度较少，但对速度的倍率更大。两个系列中，每一阶在两项数值上都比下一阶更高。
- **哪个装哪里。** 一般来说，装满三个推进器的 Engine III 或 IV 里装 Momentum，自适应核心里装 Impulse；在较小的引擎里，两者在 I 阶和 II 阶很接近，从 III 阶起 Impulse 领先。数字见[下面的表格](#which-thruster-where)。最快的引擎是装三个 Momentum Thruster V 的 Engine IV，速度为 63.3。
- **如何获得。** 每个系列的 I 阶售价 20,000 信用点。II 到 V 阶在装配站制造，每一阶用低一阶的推进器制成，推进器永远不会更换系列。

<!-- item-tree:begin -->
<!-- Generated from server/Data/Seeds/{items,recipes}.json and Resources/Rockets.json by scripts/trees-wiki.sh: don't edit by hand. -->

## 物品树 {#item-tree}

装配站制造的东西要先有对应的科技；将指针悬停在物品上可看到研究所需的时间。科技树、燃料和加速见 [研究](/wiki/03-Mechanics/Research.md)。

```tree
Engine I | engine, shoddy | buy 20000 Credits | /wiki/06-Items/Propulsion.md#engines
Engine II | engine, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Engine I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#engines
Engine III | engine, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Engine II, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#engines
Engine IV | engine, eternal | craft 18000000 Credits, 180000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Engine III, 300 Ship Fragment, 56 Reinforced Hull Plate, 30 Power Core, 30 Dark Matter, 3 Lurker Fang, 6 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#engines
Impulse Thruster I | thruster, shoddy | buy 20000 Credits | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster I | thruster, shoddy | buy 20000 Credits | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster II | thruster, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Impulse Thruster I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster II | thruster, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Momentum Thruster I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster III | thruster, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Impulse Thruster II, 80 Ship Fragment, 4 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster III | thruster, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Momentum Thruster II, 80 Ship Fragment, 4 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster IV | thruster, epic | craft 4000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Impulse Thruster III, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster IV | thruster, epic | craft 4000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Momentum Thruster III, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster V | thruster, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Impulse Thruster IV, 200 Ship Fragment, 28 Reinforced Hull Plate, 16 Power Core, 15 Dark Matter, 2 Shade Mask, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster V | thruster, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Momentum Thruster IV, 200 Ship Fragment, 28 Reinforced Hull Plate, 16 Power Core, 15 Dark Matter, 2 Shade Mask, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#thrusters

Engine I => Engine II => Engine III => Engine IV
Impulse Thruster I => Impulse Thruster II => Impulse Thruster III => Impulse Thruster IV => Impulse Thruster V
Momentum Thruster I => Momentum Thruster II => Momentum Thruster III => Momentum Thruster IV => Momentum Thruster V
```
<!-- item-tree:end -->

## 引擎 {#engines}

引擎是你舰船推力的主要来源。装在**技能槽位**中的引擎则会给你“特殊效果”列中的 **Afterburner**，它能在十五秒内提供一阵爆发的速度（引擎越多持续越久），且自身不提供任何推力（见[技能](/wiki/03-Mechanics/Abilities.md)）。

| 名称 | 稀有度 | 基础速度 | 速度加成 % | 护盾加成 % | 槽位 | 特殊效果 | 费用 |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **Engine I** | 劣质 | +3.75 | +1.6% | -2% | 1 | Afterburner I | 20,000 信用点 |
| **Engine II** | 普通 | +7.5 | +2.4% | -8% | 2 | Afterburner II | 仅可制造 |
| **Engine III** | 稀有 | +11.25 | +3.2% | -15% | 3 | Afterburner III | 仅可制造 |
| **Engine IV** | 永恒 | +15 | +4% | -15% | 3 | Afterburner IV | 仅可制造 |

**Engine II** 在[装配站](/wiki/06-Items/Overview.md#upgrading-modules)中由一个 Engine I 制成，另需 2,000 Thulium、60 个 Ship Fragment、1 个 Power Core 和 4 块 Velkonite Reinforced Plate。**Engine III** 在装配站中由一个 Engine II 制成，另需 4,000 Thulium、110 个 Ship Fragment、5 个 Power Core、1 个 Ancient Control Unit 和 4 块 Dark Matter Plate（[Dark Matter 与 Dark Matter Plate](/wiki/03-Mechanics/Dark-Matter.md)）。两者都沿用被消耗引擎的附魔等级和加成（[模块升级](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)）。请先把要消耗的引擎从你的舰船上取下（并把其中的推进器取出）：已装备或带有推进器的引擎不会被消耗。**Engine IV** 是 Void-Forged 物品：装配站用一个 Engine III 制造它，需要 Void Plate、Abyssal Core、Dark Matter、180,000 Thulium 和 18,000,000 信用点（[配方](/wiki/06-Items/Overview.md#upgrading-modules)）。

引擎的护盾加成存在于物品数据中，但游戏从未应用过它：引擎不会削弱你的护盾，物品卡片也不显示它。

---

## 推进器 {#thrusters}

推进器嵌入在引擎或自适应核心中，以提升它们的速度输出。推进器分为两个系列，每个系列有五阶：**Impulse Thruster** 提供最多的固定速度，并以较小的倍率略微提升所装引擎的速度，**Momentum Thruster** 提供的固定速度较少，但倍率更大。两个系列中，每一阶的固定速度和倍率都比低一阶更高。装有推进器的引擎（或自适应核心）产生的速度是**它自身的基础速度加上推进器的固定速度提升，再把整体乘上所有推进器的速度倍率之积**（[速度如何计算](/wiki/03-Mechanics/Speed.md)）：装有三个 Momentum Thruster V 的 Engine IV 产生 (15 + 3 x 11.135) x 1.0935 x 1.0935 x 1.0935 = 63.3，装有三个 Impulse Thruster V 的产生 (15 + 3 x 14.025) x 1.02975 x 1.02975 x 1.02975 = 62.3，装有两个 Impulse Thruster IV 的 Adaptive Core II 产生 (0 + 2 x 12.856) x 1.02603 x 1.02603 = 27.1（装两个 Momentum Thruster IV 则为 24.8）。

| 名称 | 稀有度 | 固定速度提升 | 速度倍率 | 费用 |
| :--- | :--- | :---: | :---: | :--- |
| **Impulse Thruster I** | 劣质 | +3.896 | 1.01488x | 20,000 信用点 |
| **Impulse Thruster II** | 普通 | +7.792 | 1.01859x | 仅可制造 |
| **Impulse Thruster III** | 稀有 | +11.688 | 1.02231x | 仅可制造 |
| **Impulse Thruster IV** | 史诗 | +12.856 | 1.02603x | 仅可制造 |
| **Impulse Thruster V** | 永恒 | +14.025 | 1.02975x | 仅可制造 |
| **Momentum Thruster I** | 劣质 | +3.657 | 1.04315x | 20,000 信用点 |
| **Momentum Thruster II** | 普通 | +7.315 | 1.05035x | 仅可制造 |
| **Momentum Thruster III** | 稀有 | +10.16 | 1.06473x | 仅可制造 |
| **Momentum Thruster IV** | 史诗 | +10.647 | 1.07912x | 仅可制造 |
| **Momentum Thruster V** | 永恒 | +11.135 | 1.0935x | 仅可制造 |

### 哪个推进器装哪里 {#which-thruster-where}

Impulse 提供更多固定速度，Momentum 的倍率更大，所以哪个更快，取决于引擎本来就产生多少速度。固定速度在可供相乘的速度很少的地方作用最大：自适应核心（它没有自身速度）以及装有一两个推进器的引擎。倍率则在可供相乘的速度很多的地方作用最大：装满三个推进器的 Engine III 或 IV，在那里 Momentum 每一阶都能获胜。每个槽位都装 IV 阶推进器时，各自产生的速度如下：

| 推进器装在哪里 | 装 Impulse Thruster IV | 装 Momentum Thruster IV | 更快的一方 |
| :--- | :---: | :---: | :--- |
| Engine I，1 个推进器 | 17.0 | 15.5 | Impulse |
| Engine II，2 个推进器 | 35.0 | 33.5 | Impulse |
| Engine III，1 个推进器 | 24.7 | 23.6 | Impulse |
| Engine III，2 个推进器 | 38.9 | 37.9 | Impulse |
| Engine III，3 个推进器 | 53.8 | 54.3 | Momentum |
| Adaptive Core II，2 个推进器 | 27.1 | 24.8 | Impulse |

- **较低的阶。** 从 III 阶起，除装满三个推进器的 Engine III 或 IV 外，其余各处都是 Impulse 领先，领先 0.1 到 3.1。在 I 阶和 II 阶，除装满三个推进器的 Engine III 或 IV 外，两个系列最多相差 1 点：Impulse 在 Engine I 和 Adaptive Core I 或 II 里领先或打平，Momentum 在装一两个推进器的 Engine III 或 IV、装两个的 Engine II 以及 Adaptive Core III 里领先或打平。例外是装满三个推进器的 Engine III 或 IV：Momentum 在每一阶都领先，领先 0.2 到 2.2。
- **最快的引擎。** 装三个 Momentum Thruster V 的 Engine IV：63.3，略高于一个 Impulse 加两个 Momentum Thruster V（63.2）或三个 Impulse（62.3）。

[锻造炉](/wiki/06-Items/Forge.md)为推进器速度倍率附加的加成，作用于超出 1 的部分（1.0935x 加上 +15% 得到 1.1075x）；锻造炉不会给 1.04x 及以下的倍率附加加成：加在 Impulse Thruster 的 1.01488x 到 1.02975x 上，增加的不到 0.005（1.02975x 加上 +15% 得到 1.034x）。Impulse Thruster 有一项加成（固定速度），Momentum Thruster 有两项。

每个系列的 I 阶以 20,000 信用点出售。II 至 V 阶在[装配站](/wiki/06-Items/Overview.md#upgrading-modules)中制成，每一阶都由同系列低一阶的推进器升级而来（Impulse Thruster II 由一个 Impulse Thruster I 制成，III 由 II，IV 由 III），另需 Thulium、掉落物和板：II 阶或 III 阶需要来自你 Skylab 的 4 块 Velkonite Reinforced Plate，IV 阶需要 4 块 Dark Matter Plate 和 1 个 Ancient Control Unit。推进器不会更换系列：Impulse 还是 Momentum，在购买 I 阶时选择。它们都沿用被消耗推进器的附魔等级和加成（[模块升级](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)）。推进器不能装进[技能槽位](/wiki/03-Mechanics/Abilities.md)；它们属于引擎和自适应核心的内部。V 阶属于 Void-Forged：装配站用同系列的 IV 阶推进器制造它，需要 Void Plate、Abyssal Core、Dark Matter、90,000 Thulium 和 9,000,000 信用点。

### 甩开外星人 {#outrunning-aliens}

外星人的飞行速度分别是 120（Seeker）、160（Phantasm）、175（Bulwark）、180（Goombah）和 230（Crystalys）。装了一个 Engine II 和两个推进器的 Ostirion（基础速度 260），装 Impulse Thruster I 时速度为 282.4，装 II 时为 290.8，装 III 时为 299.3，装 IV 时为 302.0，装 V 时为 304.8：每一阶都能甩开 Crystalys，连可以购买的 Impulse Thruster I 也不例外。Momentum Thruster 在这艘舰船上与此相差不到三点（Momentum Thruster I 为 282.7，II 至 V 为 291.2、298.5、300.6、302.7）：两个系列的每一阶都高于 Crystalys，至少高出 52.4。
