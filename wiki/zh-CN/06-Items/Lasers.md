<!-- wiki-i18n source: 52187091e13a80f2 -->
<!-- wiki-i18n title: 激光 -->
# 激光与弹药 {#lasers-ammo}

<!-- wiki-search: arc amp; focus amp; pulse amp; prism amp; nova amp; apex amp; damage amp 1; crit amp 1; amps; penetration amp; shield penetration -->

武器是 SpaceCorps 中造成伤害的主要手段。

<!-- item-tree:begin -->
<!-- Generated from server/Data/Seeds/{items,recipes}.json and Resources/Rockets.json by scripts/trees-wiki.sh: don't edit by hand. -->

## 物品树 {#item-tree}

装配站制造的东西要先有对应的科技；将指针悬停在物品上可看到研究所需的时间。科技树、燃料和加速见 [研究](/wiki/03-Mechanics/Research.md)。

```tree
Quantum Laser I | laser, shoddy | buy 8000 Credits | /wiki/06-Items/Lasers.md#lasers
Quantum Laser II | laser, common | buy 80000 Credits | /wiki/06-Items/Lasers.md#lasers
Quantum Laser III | laser, rare | craft 1500 Thulium, 60 s | research 10800 s, 10800 science | 1 Quantum Laser II, 10 Ship Fragment, 3 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#lasers
Starfire-III | laser, mythical | craft 100000 Credits, 1500 Thulium, 60 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Quantum Laser III, 15 Ship Fragment, 1 Reinforced Hull Plate, 8 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#lasers
Helios Beam | laser, mythical | craft 2000 Thulium, 180 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Starfire-III, 4 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 50 Cataclysite, 18 Orvium Reinforced Plate, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#lasers
Abyssal Lance | laser, eternal | craft 14000000 Credits, 140000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Helios Beam, 400 Ship Fragment, 112 Reinforced Hull Plate, 40 Power Core, 200 Cataclysite, 40 Dark Matter, 3 Listener Shard, 8 Void Plate, 2 Abyssal Core | /wiki/06-Items/Lasers.md#lasers
Damage Amp I | laser-amp, shoddy | buy 10000 Credits | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp I | laser-amp, shoddy | buy 15000 Credits | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp I | laser-amp, shoddy | buy 15000 Credits | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Damage Amp II | laser-amp, uncommon | craft 500 Thulium, 60 s | research 1800 s, 1800 science | 1 Damage Amp I, 50 Ship Fragment, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp II | laser-amp, uncommon | craft 500 Thulium, 60 s | research 1800 s, 1800 science | 1 Crit Amp I, 50 Ship Fragment, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp II | laser-amp, uncommon | craft 500 Thulium, 60 s | research 1800 s, 1800 science | 1 Penetration Amp I, 50 Ship Fragment, 20 Daraxium, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Damage Amp III | laser-amp, rare | craft 2000 Thulium, 60 s | research 10800 s, 10800 science | 1 Damage Amp II, 50 Ship Fragment, 2 Power Core, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp III | laser-amp, rare | craft 2000 Thulium, 60 s | research 10800 s, 10800 science | 1 Crit Amp II, 50 Ship Fragment, 2 Power Core, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp III | laser-amp, rare | craft 2000 Thulium, 60 s | research 10800 s, 10800 science | 1 Penetration Amp II, 50 Ship Fragment, 2 Power Core, 30 Nyxite, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Damage Amp IV | laser-amp, epic | craft 2400 Thulium, 60 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Damage Amp III, 1 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp IV | laser-amp, epic | craft 2400 Thulium, 60 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Crit Amp III, 1 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp IV | laser-amp, epic | craft 2400 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Penetration Amp III, 1 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 40 Quorvium, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Damage Amp V | laser-amp, eternal | craft 7000000 Credits, 70000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Damage Amp IV, 100 Ship Fragment, 28 Reinforced Hull Plate, 100 Cataclysite, 15 Dark Matter, 2 Angler Lure, 3 Void Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp V | laser-amp, eternal | craft 7000000 Credits, 70000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Crit Amp IV, 100 Ship Fragment, 28 Reinforced Hull Plate, 100 Cataclysite, 15 Dark Matter, 2 Angler Lure, 3 Void Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp V | laser-amp, eternal | craft 7000000 Credits, 70000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Penetration Amp IV, 100 Ship Fragment, 28 Reinforced Hull Plate, 60 Cataclysite, 100 Quorvium, 15 Dark Matter, 2 Angler Lure, 3 Void Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Standard Battery | ammo, common | buy 5 Credits | /wiki/06-Items/Lasers.md#laser-ammunition
Siphon Battery II | ammo, rare | craft 250 Thulium, 300 s, x1000 | research 3600 s, 3600 science | 1000 Siphon Battery | /wiki/06-Items/Lasers.md#siphon-battery
Antimatter Battery I | ammo, rare | craft 100 Thulium, 600 s, x1000 | research 10800 s, 10800 science | 1000 Siphon Battery II | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo
Dark Matter Ammo I | ammo, rare | craft 4873 Credits, 987 Thulium, 300 s, x1000 | research 3600 s, 3600 science | 120 Cataclysite, 90 Quorvium, 1 Dark Matter | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo
Advanced Plasma | ammo, rare | buy 0.5 Thulium | /wiki/06-Items/Lasers.md#laser-ammunition
Ultra Core | ammo, rare | buy 1 Thulium | craft 320 Credits, 687 Thulium, 600 s, x1000 | research 1800 s, 1800 science | 120 Cataclysite, 90 Quorvium, 4 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-ammunition
Siphon Battery | ammo, rare | buy 50 Credits | /wiki/06-Items/Lasers.md#siphon-battery
Experimental Fusion Core | ammo, epic | craft 9058 Credits, 1315 Thulium, 900 s, x1000 | research 14400 s, 14400 science | 140 Cataclysite, 105 Quorvium, 8 Velkonite Reinforced Plate, 1 Orvium Reinforced Plate | /wiki/06-Items/Lasers.md#laser-ammunition
Antimatter Battery II | ammo, epic | craft 4740 Credits, 75 Thulium, 900 s, x1000 | research 28800 s, 28800 science | 1000 Antimatter Battery I, 3 Dark Matter | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo
Dark Matter Ammo II | ammo, epic | craft 200 Thulium, 900 s, x1000 | research 21600 s, 21600 science | 1000 Dark Matter Ammo I, 4 Dark Matter | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo

Quantum Laser I -> Quantum Laser II => Quantum Laser III => Starfire-III => Helios Beam => Abyssal Lance
Damage Amp I => Damage Amp II => Damage Amp III => Damage Amp IV => Damage Amp V
Crit Amp I => Crit Amp II => Crit Amp III => Crit Amp IV => Crit Amp V
Penetration Amp I => Penetration Amp II => Penetration Amp III => Penetration Amp IV => Penetration Amp V
Standard Battery -> Advanced Plasma -> Ultra Core -> Experimental Fusion Core
Dark Matter Ammo I => Dark Matter Ammo II
Siphon Battery => Siphon Battery II => Antimatter Battery I => Antimatter Battery II
```
<!-- item-tree:end -->

## 激光 {#lasers}

把激光直接装备在舰船的激光槽位上，或装在无人机中，以提升你的进攻能力。

| 名称 | 稀有度 | 基础伤害 | 暴击率 | 射程 | 增幅器槽位 | 费用 |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Quantum Laser I** | 劣质 | 60 | 1% | 600 | 1 | 8,000 信用点 |
| **Quantum Laser II** | 普通 | 70 | 1% | 700 | 2 | 80,000 信用点 |
| **Quantum Laser III** | 稀有 | 85 | 10% | 800 | 3 | 仅可制造 |
| **Starfire-III** | 神话 | 140 | 15% | 850 | 3 | 仅可制造 |
| **Helios Beam** | 神话 | 160 | 20% | 900 | 4 | 仅可制造 |

“射程”一列是每把激光自己的射程。**你的舰船以所有激光射程的平均值开火**（无人机中的激光也计入），四舍五入取整，目标一进入这个距离，每把激光就会开火。一把 Starfire-III 加两把 Quantum Laser II，舰船的射程是 750，而不是 850；三把 Starfire-III 则保持 850，而全都相同的激光不会带来任何变化。锻造炉的射程加成会在取平均值之前先计入其所在的那把激光。没有激光时，机库不显示射程（只有一条短横线），激光无法开火，但你的火箭仍然可以，每枚各有自己的射程（见[火箭](/wiki/06-Items/Rockets.md)）。在机库中，当你的激光射程不一致时，对应的图块会写着“平均射程”，把鼠标悬停在上面会列出每把激光的射程。

Quantum Laser I 和 II 自身有 1% 的暴击率：装在它们槽位中的 Damage Amp 或 Crit Amp 会在此基础上增加（Penetration Amp 不会）。暴击在飘出的伤害数字中以不同的颜色显示（冰青色、更大，并带有“!”；见[伤害与治疗数字](/wiki/03-Mechanics/Combat.md#damage-and-heal-numbers)）。

激光也能伤害[小行星](/wiki/03-Mechanics/Asteroid-Mining.md#breaking-one)，但只有一轮齐射对飞船伤害的 5%（你的增幅器、增益、弹药和暴击都会计入，之后再扣除小行星的装甲；Siphon Battery 无法伤害小行星）。击碎小行星要靠火箭。

### 制造顶级的三把激光 {#making-the-top-three-lasers}

**Quantum Laser III**、**Starfire-III** 和 **Helios Beam** 只能在**装配站**制造，每一把都由低一级的激光制成：商店里的 Quantum Laser II 变成 Quantum Laser III，再变成 Starfire-III，最后变成 Helios Beam。Quantum Laser III 已不再在商店出售；已经拥有一把的飞行员可以继续保留。每个配方都需要来自 [Skylab](/wiki/03-Mechanics/Skylab.md) 锻造厂的强化板，Helios Beam 还需要 4 块 Dark Matter Plate 和 1 个 Ancient Control Unit：

| 激光 | 制造时间 | 所需材料 |
| :--- | :---: | :--- |
| Quantum Laser III | 1 分钟 | 1 把 Quantum Laser II、10 个 Ship Fragment、3 块 Velkonite Reinforced Plate、1,500 Thulium |
| Starfire-III | 1 分钟 | 1 把 Quantum Laser III、15 个 Ship Fragment、8 块 Velkonite Reinforced Plate、1 块 Reinforced Hull Plate、1,500 Thulium、100,000 信用点 |
| Helios Beam | 3 分钟 | 1 把 Starfire-III、50 个 Cataclysite、2 个 Power Core、18 块 Orvium Reinforced Plate、4 块 Dark Matter Plate、1 个 Ancient Control Unit、4 块 Reinforced Hull Plate、2,000 Thulium |

装配站页面会把你拥有的数量与配方所需的数量对照显示，“组装”按钮则会说明你缺少什么。 把鼠标指向配方的图片或名称，或其中的某种材料，就会显示该物品的完整描述和属性。

**Quantum Laser III 由一把 Quantum Laser II 制成。** Quantum Laser II 是商店里的激光（80,000 信用点），Quantum Laser III 会把它消耗掉，所以配方里的 10 个 Ship Fragment、3 块 Velkonite Reinforced Plate 和 1,500 Thulium，要加在你在商店为 Quantum Laser II 付的钱之上。规则与下面 Starfire-III 的相同：Quantum Laser III 沿用被它消耗的 Quantum Laser II 的附魔等级和加成（共鸣·Quantum Laser II 制成带有相同加成的共鸣·Quantum Laser III）；由你选择用哪一把 Quantum Laser II，使用高于标准等级的一把之前，配方卡片会先询问，而且 Quantum Laser II 必须是未使用状态：**请先把它从你的舰船上取下**（嵌入其中的增幅器会回到你的物品栏），并把它从运输储藏库中取出。当它装在舰船上时，“组装”按钮会显示“请先取下 Quantum Laser II”。

**Starfire-III 由一把 Quantum Laser III 制成。** 你要先制造 Quantum Laser III，Starfire-III 会把它消耗掉。Quantum Laser III 已经花掉的东西不会再被要求一次，所以两者合计的花费是 3,000 Thulium、100,000 信用点、25 个 Ship Fragment、11 块 Velkonite Reinforced Plate、1 块 Reinforced Hull Plate，以及 2 分钟，再加上 Quantum Laser III 所消耗的那把 Quantum Laser II。如果你已经有一把 Quantum Laser III，只需支付 Starfire-III 自己的那一部分。规则与下面 Helios Beam 的相同：Starfire-III 沿用被它消耗的 Quantum Laser III 的附魔等级和加成（共鸣·Quantum Laser III 制成带有相同加成的共鸣·Starfire-III）；由你选择用哪一把 Quantum Laser III，使用高于标准等级的一把之前，配方卡片会先询问，而且 Quantum Laser III 必须是未使用状态：**请先把它从你的舰船上取下**（嵌入其中的增幅器会回到你的物品栏），并把它从运输储藏库中取出。当它装在舰船上时，“组装”按钮会显示“请先取下 Quantum Laser III”。

**Helios Beam 由一把 Starfire-III 制成。** 你要先制造 Starfire-III（连同它的 Quantum Laser III 共 3,000 Thulium 和 100,000 信用点，而 Quantum Laser III 又会消耗一把 Quantum Laser II），Helios Beam 会把它消耗掉，就像 [Master Drone](/wiki/06-Items/Drones.md) 会消耗一台 Slave Drone 一样。Starfire-III 已经花掉的东西不会再被要求一次，所以两者合计的花费是 Helios Beam 单独制造时所需的 5,000 Thulium、Cataclysite、Power Core 和 Reinforced Hull Plate，以及 18 块 Orvium 强化板而不是 20 块（Starfire-III 的十一块 Velkonite 强化板顶替了缺少的两块），另外，由于 Helios Beam 是所在升级链的最后一阶，还要 4 块 Dark Matter Plate 和 1 个 Ancient Control Unit；此外你还要付 Starfire-III 的 100,000 信用点和 25 个 Ship Fragment，以及升级链最开头的那一把 Quantum Laser II。规则与[模块升级](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)相同：Helios Beam 沿用被它消耗的 Starfire-III 的附魔等级和加成（共鸣·Starfire-III 制成带有相同加成的共鸣·Helios Beam）；当你持有多把 Starfire-III 时，由你选择用哪一把，使用高于标准等级的一把之前，配方卡片会先询问。Starfire-III 必须是未使用状态：**请先把它从你的舰船上取下**（嵌入其中的增幅器会回到你的物品栏），并把它从运输储藏库中取出。当它装在舰船上时，“组装”按钮会显示“请先取下 Starfire-III”。

强化板从哪里来：

- **Velkonite Reinforced Plate**（Quantum Laser III 和 Starfire-III 所需）由 Velkonite 锻造而成，锻造厂 1 级时每块板 40 个矿石。**Orvium Reinforced Plate**（Helios Beam 所需）由 Orvium 锻造而成，每块板 80 个矿石。
- **Dark Matter Plate**（Helios Beam 需要 4 块）在研究了它的配方之后，由装配站用 5 个 Dark Matter、1 块 Velkonite Reinforced Plate、1 块 Orvium Reinforced Plate 和 250 Thulium 压制而成。4 块共需 20 个 Dark Matter，平均相当于 10 枚来自[黑洞](/wiki/03-Mechanics/Black-Hole.md)的 N.I.K.E. 火箭：整个流程见 [Dark Matter 与 Dark Matter Plate](/wiki/03-Mechanics/Dark-Matter.md)。
- 矿石只来自你 Skylab 的采集器。5 级的 Velkonite 采集器每小时开采 18 个 Velkonite，所以制造一把 Quantum Laser III 的强化板需要大约 7 小时的开采，Starfire-III 的十一块板（三块在它的 Quantum Laser III 中，八块在它自己的一步中）则需要大约 24 小时。Helios Beam 是耗时最长的：它的 18 块板需要 1,440 个 Orvium，5 级 Orvium 采集器大约要开采 4 天，它的 4 块 Dark Matter Plate 里多出的 4 块 Orvium 板还要再加 320 个 Orvium，大约 23 小时。
- 资源仓库 1 级时每种矿石最多容纳 240 个：锻造厂 1 级时可做 6 块 Velkonite 板或 3 块 Orvium 板。所以请边开采边锻造（锻造厂 1 级时一批最多是 10 块板），或者升级仓库。
- 锻造出的强化板会留在锻造厂中，等你在舰船降落时收取，收取后作为普通物品进入你的物品栏。

Ship Fragment、Cataclysite、Power Core 和 Reinforced Hull Plate 由外星人掉落；每种材料的全部来源和用途见[资源](/wiki/06-Items/Resources.md)页面；[Bulwark](/wiki/04-Aliens/Bulwark.md) 和 [Goombah](/wiki/04-Aliens/Goombah.md) 页面上的战利品列表则显示了具体数量。

---

## 激光增幅器（Amp） {#laser-amplifiers-amps-}

把它们直接装入激光的槽位，以增强激光的特性。共有**三个系列，每个四阶**，命名方式和护盾电池一样：**Damage Amp** 增加固定数值的伤害，**Crit Amp** 增加暴击率、固定暴击伤害和少量固定伤害，**Penetration Amp** 则从目标的吸收率中扣除点数（[见下文](#shield-penetration-of-a-laser-hit)）。它们不是[增益](/wiki/06-Items/Boosters.md)：**Laser Damage Booster I** 和 **Laser Damage Booster II** 是有时限的增益（10 小时内 +10% 激光伤害），没有东西可装。

| 名称 | 稀有度 | 基础伤害提升 | 暴击率提升 | 固定暴击伤害 | 费用 |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Damage Amp I** | 劣质 | +12 | +5% | +5 | 10,000 信用点 |
| **Damage Amp II** | 优秀 | +20 | +5% | +8 | 仅可制造 |
| **Damage Amp III** | 稀有 | +30 | +6% | +13 | 仅可制造 |
| **Damage Amp IV** | 史诗 | +45 | +7% | +20 | 仅可制造 |
| **Damage Amp V** | 永恒 | +60 | +8% | +27 | 仅可制造 |
| **Crit Amp I** | 劣质 | +5 | +10% | +0 | 15,000 信用点 |
| **Crit Amp II** | 优秀 | +10 | +14% | +14 | 仅可制造 |
| **Crit Amp III** | 稀有 | +15 | +17% | +24 | 仅可制造 |
| **Crit Amp IV** | 史诗 | +20 | +20% | +44 | 仅可制造 |
| **Crit Amp V** | 永恒 | +25 | +23% | +64 | 仅可制造 |

| 名称 | 稀有度 | 护盾穿透 | 费用 |
| :--- | :--- | :---: | :--- |
| **Penetration Amp I** | 劣质 | +5.6% | 15,000 信用点 |
| **Penetration Amp II** | 优秀 | +12% | 仅可制造 |
| **Penetration Amp III** | 稀有 | +16% | 仅可制造 |
| **Penetration Amp IV** | 史诗 | +20% | 仅可制造 |
| **Penetration Amp V** | 永恒 | +24% | 仅可制造 |

**每个系列只出售第一阶**，在商店购买。其余三阶在[装配站](/wiki/06-Items/Overview.md#upgrading-modules)中用低一阶的增幅器制作，前提是你已在 Skylab 研究了它们的科技（[研究](/wiki/03-Mechanics/Research.md)）。每一步需要 Thulium、外星人的掉落物和板（II、III 阶用来自你 Skylab 的 Velkonite Reinforced Plate，IV 阶用 4 块 Dark Matter Plate 和 1 个 Ancient Control Unit），新增幅器沿用被消耗增幅器的附魔等级和加成（[模块升级](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)）。Penetration 的几步会加入晶体透镜。每个 IV 阶增幅器都需要 4 块 [Dark Matter Plate](/wiki/03-Mechanics/Dark-Matter.md)（其他升级链的最后一阶也一样），所以 IV 阶增幅器的科技要先研究那块板的科技。

| 步骤 | Thulium | 用时 | 除低一阶的增幅器外 |
| :--- | ---: | ---: | :--- |
| Damage Amp II / Crit Amp II | 500 | 60 秒 | 20 个 Cataclysite、50 个 Ship Fragment、2 块 Velkonite Reinforced Plate |
| Damage Amp III / Crit Amp III | 2,000 | 60 秒 | 20 个 Cataclysite、2 个 Power Core、50 个 Ship Fragment、2 块 Velkonite Reinforced Plate |
| Damage Amp IV / Crit Amp IV | 2,400 | 60 秒 | 30 个 Cataclysite、1 个 Power Core、1 个 Ancient Control Unit、4 块 Dark Matter Plate |
| Damage Amp V / Crit Amp V | 70,000 | 3600 秒 | 3 块 Void Plate、2 个 Angler Lure、15 个 Dark Matter、100 个 Ship Fragment、28 块 Reinforced Hull Plate、100 个 Cataclysite |
| Penetration Amp II | 500 | 60 秒 | 20 个 Daraxium、20 个 Cataclysite、50 个 Ship Fragment、2 块 Velkonite Reinforced Plate |
| Penetration Amp III | 2,000 | 60 秒 | 30 个 Nyxite、20 个 Cataclysite、2 个 Power Core、50 个 Ship Fragment、2 块 Velkonite Reinforced Plate |
| Penetration Amp IV | 2,400 | 90 秒 | 40 个 Quorvium、30 个 Cataclysite、1 个 Power Core、1 个 Ancient Control Unit、4 块 Dark Matter Plate |
| Penetration Amp V | 70,000 | 3600 秒 | 3 块 Void Plate、2 个 Angler Lure、15 个 Dark Matter、100 个 Ship Fragment、28 块 Reinforced Hull Plate、60 个 Cataclysite、100 个 Quorvium |

一把带有 4 个 IV 阶增幅器的 Helios Beam 含有 5 件最后一阶的部件：20 块 Dark Matter Plate、100 个 Dark Matter，平均相当于 50 枚 N.I.K.E. 火箭。每个槽位都是最后一阶的 Wraith 含有 1,540 个 Dark Matter（[Dark Matter 与 Dark Matter Plate](/wiki/03-Mechanics/Dark-Matter.md#what-the-last-tier-asks-for)）。

### 哪种增幅器装在哪里 {#which-amp-goes-where}

伤害增幅器给任何激光增加的固定伤害都一样。暴击增幅器自带少量固定伤害（5 到 20），还会用暴击率放大激光本来的输出，所以每个槽位阶数相同时，它只在有暴击率可乘的激光上胜过伤害增幅器：从 II 阶起在 **Starfire-III** 和 **Helios Beam** 上，II 阶约领先 2% 到 3%，III 阶 5%，IV 阶 8% 到 9%；从 III 阶起在 **Quantum Laser III** 上，III 阶约领先 1%，IV 阶 6%。在 Quantum Laser III 上，II 阶时伤害增幅器领先约 1%；在 **Quantum Laser II** 上，从 II 阶起伤害增幅器始终领先约 6%；在 **Quantum Laser I** 上领先 7% 到 13%；而 I 阶时它在每把激光上都更好：**Damage Amp I** 处处胜过 **Crit Amp I**。激光的暴击率上限是 100%：三个 Crit Amp III 能把本身有 20% 的 Helios Beam 推到 71%，三个 Crit Amp IV 推到 80%，四个槽位各装一个 Crit Amp IV 则正好是 100%。Penetration Amp 既不增加伤害也不增加暴击率：它是给那些护盾本会承受你大部分命中的舰船用的（[见下文](#when-is-a-penetration-amp-worth-a-slot)）。

装上同样的增幅器时，一把激光总是比低一级的那把更强，所以更好的增幅器只能弥补更好激光的一部分：装了三个 Damage Amp IV 的 Quantum Laser III，输出高于装了三个 Damage Amp I 的 Helios Beam，但低于装了三个 Damage Amp III 的 Helios Beam，而且锻造只在最高阶才能弥补这个差距（锻造到升华的 Quantum Laser III 和 Damage Amp IV，随机到最佳数值时，会略高于装着 Damage Amp III 的普通 Helios Beam；更低的锻造阶数仍然不及它）。


---

## 激光弹药 {#laser-ammunition}

可消耗的电池，成倍提升你激光齐射的伤害：

| 名称 | 稀有度 | 伤害倍率 | 护盾穿透 | 每发价格 |
| :--- | :--- | :---: | :---: | :--- |
| **Standard Battery** | 普通 | 1.0x | – | 5 信用点 |
| **Advanced Plasma** | 稀有 | 2.0x | – | 0.5 Thulium |
| **Ultra Core** | 稀有 | 3.0x | 5% | 1.0 Thulium，或自行制造 |
| **Experimental Fusion Core** | 史诗 | 4.0x | 10% | 仅可制造（不再出售） |
| **Siphon Battery** | 稀有 | 1.0x，仅作用于护盾 | – | 50 信用点 |
| **Siphon Battery II** | 稀有 | 0.5x，仅作用于护盾，吸取量为两倍 | – | 仅可制造 |
| **Antimatter Battery I** | 稀有 | 2.0x | 20% | 仅可制造 |
| **Antimatter Battery II** | 史诗 | 3.0x | 20% | 仅可制造 |
| **Dark Matter Ammo I** | 稀有 | 1.5x 到 5x，每次齐射重新抽取（平均 3.25x） | – | 仅可制造 |
| **Dark Matter Ammo II** | 史诗 | 6.0x，每 1.5 秒一次齐射，吸取目标的护盾 | – | 仅可制造 |

**新弹药从哪里来。** 自 0.5.0 起，Experimental Fusion Core 不再出售：你需要在 Skylab 的研究中心研究 **Military Grade Ammo II** 之后，在[装配站](/wiki/06-Items/Overview.md#the-production-queue)自行制造，每次 1,000 个。Ultra Core 仍然可以购买，也可以制造（**Military Grade Ammo I**，研究 30 分钟）。五种新弹药只能制造，每一种都位于 **Laser Ammo** 系列的一项科技之后，并且都由下一级的弹药制成：**Siphon Battery II**（由 Siphon Battery 制成）、**Antimatter Battery I**（由 Siphon Battery II 制成）和 **II**（由 Antimatter Battery I 和少量 [Dark Matter](/wiki/03-Mechanics/Dark-Matter.md) 制成）、**Dark Matter Ammo I**（由原材料和一个 Dark Matter 制成）和 **II**（由 Dark Matter Ammo I 和 Dark Matter 制成）。一次制造是 1,000 个，耗时 5 到 15 分钟，每个的成本大致等于它的价值。[弹药打印机](/wiki/03-Mechanics/Skylab.md)在你研究之后，也能制造 Ultra Core 和 Experimental Fusion Core。

**护盾穿透**会在你齐射的每一次命中中，从目标的吸收率里扣除：护盾承受的是目标的吸收率减去穿透后的份额（见[护盾机制](/wiki/03-Mechanics/Shields.md#shield-penetration)）。你的 Penetration Amp 和无人机编队会加到弹药的穿透上，完整的总和在[本页下方](#shield-penetration-of-a-laser-hit)。对付吸收率为 91% 的舰船（最强的护盾配最强的电池），x4 弹药的 10% 会让护盾只承受 81% 的伤害，船体承受 19%，而 Antimatter 弹药的 20% 会让护盾承受 71%，船体承受 29%。它对付船体相对护盾较小的舰船时最有价值；而一艘吸收率 91% 的超大型舰船，无论有没有穿透，撑住的程度都没有区别。外星人没有值得一提的吸收率属性（它们的护盾承受一次命中的 85%，在 Deep Void 中是 95%），穿透同样会从中扣除。

### Siphon Battery

Siphon Battery 是用来偷取护盾而不是打穿船体的弹药。它对**目标的护盾直接造成 x1 伤害**，并把同样的数值加到**你自己的护盾**上，最高不超过你的护盾上限。像其他弹药一样，在快捷栏的弹药选择器中选择它（它是带有青绿色漩涡的那个图块）。它不会发射光束：一道纤细、微弱的青绿色探针射向目标，目标的护盾在探针命中处泛起青绿色闪光，而你吸走的护盾会化作发光的青绿色能量包，肉眼可见地流回你的舰船（三到十个，吸取量越大越多），在大约半秒内一个接一个地到达。每个到达的能量包都会让你的护盾脉动一下。视野内任何飞行员使用的 Siphon Battery 你都能看到同样的效果，无论它吸取的是谁：外星人、其他飞行员，还是企业飞行员的舰船。

- **仅作用于护盾**：船体绝不会受到影响，目标的吸收率不会对伤害进行分摊，Siphon Battery 永远无法摧毁任何东西。它的伤害以目标护盾剩余的量为上限。
- **无物可吸**：对付没有护盾的目标，它什么也吸不到，也什么都给不了你。这一轮齐射仍然会消耗弹药，每把激光一块电池，和所有弹药一样。你只会看到探针和船体上一道暗淡的闪烁，没有能量包。
- **获得**：你的护盾绝不会超过上限，而且吸入护盾不会推迟你自己的护盾再生。
- **外星人和飞行员**一样都有护盾可吸。从外星人身上吸走护盾，算作一次命中，计入[首击归属](/wiki/03-Mechanics/Combat.md)；没找到护盾的则不算。它也会像任何其他命中一样唤醒只会还击的 Seeker 或 Goombah。
- **暴击**同样有效：暴击的齐射吸取量是 1.5 倍，其数字会以暴击的样式显示。它的能量包更大更亮，目标的护盾闪光也更强烈。
- [企业飞行员](/wiki/03-Mechanics/Company-Pilots.md)使用标准 x1 弹药开火。

**Siphon Battery II** 的原理相同，只是数字倒过来：它从目标护盾中吸取的量只有 Siphon Battery（x0.5）的**一半**，却会给你所吸取量的**两倍**（吸取系数 2.0），所以你的护盾恰好增加 Siphon Battery 一次齐射所给的量，而目标只损失一半。它需要制造（研究 **Siphon Battery II**，由 1,000 个 Siphon Battery 制成），并且和第一种一样，绝不会碰到船体。

---

## Antimatter 与 Dark Matter 弹药 {#antimatter-and-dark-matter-ammo}

**Antimatter Battery I 和 II** 能穿透护盾：各自提供 **20%** 穿透，叠加在你的增幅器和编队之上，伤害为 x2 和 x3。面对护盾相对船体较大的舰船，它们比 Experimental Fusion Core 更早打开船体；面对其他一切，x4 仍然是更重的一击。它们是一种选择，而不是更高的一级。

**Dark Matter Ammo I** 的倍率**每次齐射都重新抽取**，落在 **x1.5 到 x5** 之间的某处（平均 x3.25）。整艘舰船共用一次抽取，无论有多少把激光，所以一次齐射对所有激光来说同时走运或不走运。它和所有弹药一样每秒开火一次。

**Dark Matter Ammo II** 以 **x6** 命中，但**每 1.5 秒才齐射一次**（每秒伤害与 x4 相同），并且会**吸取护盾**：你获得目标护盾实际承受伤害的 25%，最高不超过你的上限。命中和其他命中一样结算（护盾承受自己的份额，船体承受其余部分），没有护盾的目标什么也不会给你。获得护盾不算受到伤害，所以不会推迟你自己护盾的恢复。

---

## 激光命中的护盾穿透 {#shield-penetration-of-a-laser-hit}

每一次激光命中都会从目标的吸收率中扣除点数，来源最多三个，彼此相加：你的**弹药**（Ultra Core 5%，Experimental Fusion Core 10%，Antimatter Battery 20%）、你的 **Penetration Amp**，以及**无人机编队**（Gemini +12%；[无人机编队](/wiki/03-Mechanics/Formations.md)）。**总和没有上限**（直接火箭也以同样的方式把自己的穿透和编队的穿透相加：[火箭](/wiki/06-Items/Rockets.md)）。然后护盾承受目标吸收率减去该次命中穿透后的份额，船体承受其余部分（[护盾机制](/wiki/03-Mechanics/Shields.md#shield-penetration)）。

- **你的增幅器按你所有激光的平均值计算。** 一次齐射就是一次命中，所以游戏会把每把激光上增幅器的穿透相加（无人机里的激光也计入），再对你所有的激光取平均，每把按其伤害加权，和暴击率的算法一样。每把三槽激光上三个 Penetration Amp IV 是 60%（每把 Helios Beam 上四个是 80%）；十三把激光里只有一把装一个 Penetration Amp IV 约是 1.5%。Wraith 有 13 个激光槽位，所以三槽激光对应 39 个增幅槽位，Helios Beam 对应 52 个，要凑到 60%（Helios Beam 为 80%）必须把它们全部装满。
- **机库会显示它。** 机库的战斗属性中，每艘飞船都有一个显示所示配置的激光增幅器数值的**穿透**图块（没有 Penetration Amp 时为 0.0%）；弹药和编队不计入其中。飞行中的**舰船**窗口在下方一行的末尾有一个**穿透**标签（为腾出位置，配置和速度标签只显示一个图标和一个数字），显示激光命中的总穿透：你的增幅器、所穿戴的编队和所用的弹药相加，一换就更新，它的悬停提示会列出这三部分。
- **最强的激光用 x4 是 82%，用 Antimatter 是 92%（每把激光上装三个增幅器）。** Experimental Fusion Core（10%）、Gemini（12%）和每把激光上三个 Penetration Amp IV（60%）加起来是 82%；换成一块 Antimatter Battery（20%）则是 92%，伤害为 x3 而不是 x4。Helios Beam 有第四个槽位：每把 Helios Beam 上装四个 Penetration Amp IV，加上 Fusion Core 和 Gemini，是 102%，比出厂最好的护盾（91%）能给出的还多。
- **Penetration Amp IV 上的锻造加成会计入。** Penetration Amp 和其他增幅器一样可以锻造，它唯一的一条加成会成倍提高穿透：一条升华级加成（+9% 至 +15%）会让 Penetration Amp IV 达到 21.8 至 23 点，而不是 20 点。在最强的配置里，三个升华级的加起来是 91%，每一点都会计入。

| 激光齐射 | 弹药 | 增幅器（3 个槽位） | 编队 | 合计 |
|---|---|---|---|---|
| 仅 Experimental Fusion Core | 10% | – | – | **10%** |
| Fusion Core + Gemini（Penetration Amp 出现之前的最强） | 10% | – | 12% | **22%** |
| Fusion Core + 3 Penetration Amp I | 10% | 16.8% | – | **26.8%** |
| Fusion Core + 3 Penetration Amp II | 10% | 36% | – | **46%** |
| Fusion Core + 3 Penetration Amp III | 10% | 48% | – | **58%** |
| Fusion Core + 3 Penetration Amp IV | 10% | 60% | – | **70%** |
| Ultra Core + 3 个 Penetration Amp IV + Gemini（日常最强） | 5% | 60% | 12% | **77%** |
| Fusion Core + 3 个 Penetration Amp IV + Gemini（最强的激光） | 10% | 60% | 12% | **82%** |

这对目标的护盾意味着什么：每个格子是一次命中中**护盾承受的份额 / 船体承受的份额**。

| 防守方（吸收率） | 无增幅器 | 仅 Fusion Core（10%） | Fusion Core + Gemini（22%） | Fusion Core + 3 个 Penetration Amp IV（70%） | 最强的激光（82%） |
|---|---|---|---|---|---|
| Light Shield Core，无电池（45%） | 45 / 55 | 35 / 65 | 23 / 77 | 0 / 100 | 0 / 100 |
| Heavy Shield Core，无电池（55%） | 55 / 45 | 45 / 55 | 33 / 67 | 0 / 100 | 0 / 100 |
| Light Shield Core + Absorption Shield Cell IV（57%） | 57 / 43 | 47 / 53 | 35 / 65 | 0 / 100 | 0 / 100 |
| Heavy Shield Core + 3 个 Capacity Shield Cell IV（73%） | 73 / 27 | 63 / 37 | 51 / 49 | 3 / 97 | 0 / 100 |
| 出厂最好的护盾（91%） | 91 / 9 | 81 / 19 | 69 / 31 | 21 / 79 | 9 / 91 |
| 最好的护盾，升华锻造（最高掷值）加 44 级赛季商店（109%） | 100 / 0 | 99 / 1 | 87 / 13 | 39 / 61 | 27 / 73 |
| 最好的护盾，升华锻造（最高掷值）加赛季商店上限（114.7%） | 100 / 0 | 100 / 0 | 93 / 7 | 45 / 55 | 33 / 67 |
| 任何外星人（85%） | 85 / 15 | 75 / 25 | 63 / 37 | 15 / 85 | 3 / 97 |

最强的激光会打空每一种护盾核心，不管配最好的电池还是不配，带三个 Capacity 电池的 Heavy Shield Core 也一样（船体承受整次命中）；最好的护盾保留每次命中的 9%（有加成时是 27%）。单独的火箭永远打不空护盾（最高 35%），但 Lancet III 或 Rivet III 配上 Stiletto（60%）就能打空。

### 什么时候值得为 Penetration Amp 腾一个槽位？ {#when-is-a-penetration-amp-worth-a-slot}

**Penetration Amp 能克制吸收率，吸收率越高越有用：面对船体较小的舰船，在约 108%（赛季商店、锻造炉和 Rampart 的配置）时，Penetration 配置击杀速度约为最好的普通配置的 11 倍；面对出厂最好的护盾（91%），三个 Penetration Amp 比三个同阶的 Crit Amp 约少用 43% 的时间。面对外星人，装备 Gemini 时对 Phantasm 或 Goombah 约多出 11–15%（不装则毫无收益），对 Seeker、Bulwark 或 Crystalys 则始终毫无收益。**

- **它不提供伤害。** 在 Helios Beam 上，三个 Penetration Amp IV 每次齐射只有 158 点伤害（弹药 x1，随机波动和暴击的平均值），而三个 Damage Amp IV 是 342，三个 Crit Amp IV 是 372：不到前者的一半，后者的五分之二多一点。它夺回的是护盾的份额，所以在船体相对护盾较小、吸收率较高的时候最划算；面对出厂最好护盾的 Wraith 或 Ironclad，它们庞大的船体撑得更久，最多多出 32%，而护盾被加成提到 100% 以上的 Ironclad，仍然最适合用普通的 Crit 组合来对付。
- **外星人。** 它们的护盾承受命中的 85%（Deep Void 的生物为 95%）减去你的穿透，而最好的激光（82%）只给它们留下命中的 3%（在 Deep Void 中为 13%），所以对它们也有效：装备 Gemini 时，面对 Phantasm 或 Goombah，Penetration Amp 在最佳配置里（收益约 11–15%）。不装 Gemini 时，同阶的 Crit Amp 组合杀这两种更快；面对 Seeker、Bulwark 或 Crystalys，无论装不装 Gemini，都是 Crit Amp 组合更快。
- **代价。** 每个 Penetration Amp IV 需要 4 块 Dark Matter Plate（20 个 Dark Matter），每个 IV 阶增幅器都一样，所以装满 52 个槽位的 Wraith 需要 208 块板，共 1,040 个 Dark Matter。
