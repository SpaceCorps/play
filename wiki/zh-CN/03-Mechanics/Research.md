<!-- wiki-i18n source: 128638b6a3a50853 -->
<!-- wiki-i18n title: 研究 -->
# 研究 {#research}

**研究中心**是你的 [Skylab](/wiki/03-Mechanics/Skylab.md) 的实验室。你向它投入资源，它把资源变成**科研点**，科研点则用来研究**科技**。在[装配站](/wiki/06-Items/Overview.md#upgrading-modules)里制造任何东西，都要先有对应的科技：舰船、激光、推进器和 CPU，在研究完成之前都无法制造。

本页汇集了完整的科技树及每项科技所需的时间、每种资源提供的科研点、Thulium 加速、Dark Matter 规则和新的 CPU。所有数字都直接读取自游戏自身的数据，因此始终与游戏中一致。想看一件物品总共需要什么（先要研究的科技及其时间、它所需的科技，然后是材料和制造），请在[配方书](/wiki/01-General/Recipe-Book.md)中打开该物品。

![The Research view with a technology that needs Dark Matter picked: its Dark Matter row, the Add and Take back buttons, where Dark Matter comes from and the Wiki button](../../img/wiki-img/shots/research-dark-matter.jpg)
![The Research view filtered to the Defence tree: the shield and hull formations, each a technology with its Dark Matter](../../img/wiki-img/shots/research-formations.jpg)
![The Research view of the Skylab with the pointer on Impulse Thruster III: its kind and tier, what it does, its numbers, the four tiers of its family and what Assembly asks to craft it](../../img/wiki-img/shots/research-hover.jpg)
![The Research view with technologies queued behind the running one: the Dark Matter all of them need, what the Research Centre holds and the Add button that gives the rest](../../img/wiki-img/shots/research-queue.jpg)

## 研究中心 {#the-research-centre}

<!-- research-centre:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

- **核心 10 级解锁。** 研究中心是你 [Skylab](/wiki/03-Mechanics/Skylab.md) 的一个模块，建造方式与其他模块相同：从物品栏扣除 25 个 Ship Fragment（舰船须已降落）、25,000 信用点和 500 Thulium。它的界面是 Skylab 页面的**研究**视图。
- **1 到 10 级。** 等级越高，储罐越大，耗电也越多。它不会让研究变快：一项科技在每个等级都花同样的时间。
- **储罐。** 研究中心把科研点存在储罐里，储罐在 1 级可容纳 12 小时 的研究量，每升一级多 25%（见下表）。
- **燃料变成科研点。** 你投入的资源立刻变成科研点，如燃料表所示。研究在其研究时间的每一秒消耗 1 科研点；储罐空了就暂停，等你再次向研究中心投入资源后继续。
- **免费的第一个小时。** 新的研究中心储罐里一开始就有 3,600 科研点，相当于 1 小时 的研究量。
- **一次一项。** 研究中心一次只研究一项科技，但你可以用“加入队列”按钮在它后面再排最多 5 项。前一项完成的那一刻，下一项就会自动开始，你不在线也一样。加入队列不花任何东西：科技在开始时才扣除 Dark Matter，队列里的科技可以免费移除。你可以用队列卡片中每一行上的箭头调整等待中科技的顺序（移到队首、上移一位、下移一位）。正在进行的研究从不移动，会让某项科技排到它所需科技之前的顺序会被拒绝。
- **你不在线时。** 研究按服务器的时钟进行，所以你下线后它仍会继续，直到完成或储罐变空。电力不足或研究中心升级都不会让它停下。
- **电力。** 研究中心在 1 级耗电 25，每升一级多 15%，并且无法关闭。
- **重置后一切保留：** 你的科技、储罐里的科研点、已放入的 Dark Matter、进行中的研究和加速。
- **你已拥有的就是你的。** 研究加入游戏时，每位飞行员都获得了自己当时已拥有的每件物品的科技，以及这些物品所需的科技。之后才到你手上的物品（礼物、兑换码、奖励）不会解锁它的科技，只有一个例外：由兑换码、任务、邀请或管理员给你的 Engine II、Engine III、Adaptive Core II 或 Adaptive Core III，会立刻解锁它的科技以及它所需要的科技。
- **核心低于 10 级时**无法研究，所以在装配站里还不能制造任何新东西。空间站任务会带你把核心升上去。

<!-- research-centre:end -->

**Schematics。** 一个 [Schematics](/wiki/06-Items/Special-Items.md#schematics) 会从正在进行的研究中扣除 24 小时：如果剩余不超过 24 小时，研究会立即完成，更长的则减少 24 小时并继续（250 项科技中有 222 项耗时不超过 24 小时，所以一个就能从头完成它们；其余 28 项需要 2 到 10 个）。研究的费用在开始时已支付，不会退还；被跳过的时间本来会烧掉的科研点留在你的储罐里；研究完成后，队列里的下一项科技立即开始。

**激光增幅器与最后一阶。** II 至 IV 阶的 Damage Amp、Crit Amp 和 Penetration Amp 与其他可制造的东西一样需要研究。增幅器系列推出时持有或排队制作了增幅器的飞行员，获得了这些增幅器各自的科技，以及更低阶的科技。有十三项科技需要另一棵树中的科技，即资源树中 Dark Matter Plate 的科技，因为每条升级链的最后一阶需要四块板和 1 个 Ancient Control Unit：IV 阶的 Damage Amp、Crit Amp 和 Penetration Amp，IV 阶的 Absorption Shield Cell 和 Capacity Shield Cell，IV 阶的 Impulse Thruster 和 Momentum Thruster，以及 Heavy Shield Core、Engine III、Adaptive Core III、Helios Beam、Extra Slots CPU III 和 Base CPU II。以前研究过其中某一项的飞行员会保留它，但要制作它所需的板，需要先研究这块板的科技。下面的树没有为它画箭头，但表格列出了它，游戏里的卡片也会写出它的名字（[Dark Matter 与 Dark Matter Plate](/wiki/03-Mechanics/Dark-Matter.md)）。

在你 Skylab 的**研究**视图里，一项科技告诉你的比下面树中的方框更多。将指针悬停在一项科技上，会弹出一张卡片，写着研究时间和消耗的科研点，下面是该物品**是什么、有什么用**：它的类型和在所属系列中的等级（例如四个 Impulse Thruster 中的第三个）、描述、与机库和商店所示相同的数值（激光的伤害、暴击率和射程，护盾的护盾容量、充能速率和吸收率，推进器的速度提升和速度倍率，火箭的伤害、爆炸半径和射程，无人机编队给予什么、要付出什么代价）、所属系列各等级的小表格，以及研究完成后装配站制造它所需的东西：时间、信用点和 Thulium，以及材料。这样你在研究之前就能看到某个等级能带来什么。点击科技即可选中它：树旁边的卡片会在**开始研究**按钮下方完整显示同样的内容。 有研究在进行时，**加入队列**会取代开始按钮的位置：已排队的科技在树上显示顺序编号，正在进行的研究下方的队列卡片会把它们全部列出，每一项都有一个叉号可以移除。如果下一项无法开始（它所需的 Dark Matter 不在研究中心里，或者储罐已空），队列会等待并说明原因，直到你解决问题并点击**开始队列**。

### 各等级的储罐 {#the-tank-at-every-level}

<!-- research-tank:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| 等级 | 储罐（科研点） | 可容纳的研究量 | … 加速时 | 电力 |
| :--- | ---: | ---: | ---: | ---: |
| 1 | 43,200 | 12 小时 | 6 小时 | 25 |
| 2 | 54,000 | 15 小时 | 7.5 小时 | 28.7 |
| 3 | 67,500 | 18.8 小时 | 9.4 小时 | 33.1 |
| 4 | 84,375 | 23.4 小时 | 11.7 小时 | 38 |
| 5 | 105,469 | 29.3 小时 | 14.6 小时 | 43.7 |
| 6 | 131,836 | 36.6 小时 | 18.3 小时 | 50.3 |
| 7 | 164,795 | 45.8 小时 | 22.9 小时 | 57.8 |
| 8 | 205,994 | 57.2 小时 | 28.6 小时 | 66.5 |
| 9 | 257,492 | 71.5 小时 | 35.8 小时 | 76.5 |
| 10 | 321,865 | 89.4 小时 | 44.7 小时 | 87.9 |

<!-- research-tank:end -->

## 燃料 {#fuel}

你向研究中心投入资源，每个单位立刻变成科研点。获得一个单位越费功夫，它提供的科研点就越多：数值依据的是获得的难度，而不是稀有度标签。矿石是例外：一个单位提供的科研点比采集器开采它所花的秒数更多，所以处于等级中段的采集器一小时产出的矿石大约够两小时的研究。矿石来自你 [Skylab](/wiki/03-Mechanics/Skylab.md#resource-storage) 的资源仓库；其他资源都来自你的物品栏，并且舰船必须已降落。Velkonite Reinforced Plate、Orvium Reinforced Plate、Dark Matter Plate、Dark Matter、信用点和 Thulium 不能当作燃料烧掉；Reinforced Hull Plate 可以。 挖掘机货箱放进你物品栏的 Velkonite 和 Orvium，会通过[矿石舱](/wiki/03-Mechanics/Skylab.md#ore-bay)进入资源仓库。每种燃料的 +1、+10 和最大按钮下面有一个数字输入框：输入确切的单位数，然后点击“投入”或按 Enter 键。研究中心最多接收你持有的数量，并以储罐的剩余空间为限，你输入的数字更大时输入框会告诉你。

<!-- research-fuel:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| 资源 | 稀有度 | 取自 | 每单位科研点 | 1 小时所需数量 |
| :--- | :--- | :--- | ---: | ---: |
| [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) | 普通 | 你的物品栏 | 5 | 720 |
| [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) | 普通 | 你的物品栏 | 5 | 720 |
| [Daraxium](/wiki/06-Items/Resources.md#daraxium) | 普通 | 你的物品栏 | 7 | 515 |
| [Nyxite](/wiki/06-Items/Resources.md#nyxite) | 普通 | 你的物品栏 | 7 | 515 |
| [Quorvium](/wiki/06-Items/Resources.md#quorvium) | 普通 | 你的物品栏 | 8 | 450 |
| [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) | 普通 | 你的物品栏 | 33 | 110 |
| [Power Core](/wiki/06-Items/Resources.md#power-core) | 优秀 | 你的物品栏 | 100 | 36 |
| [Velkonite](/wiki/06-Items/Resources.md#velkonite) | 优秀 | 资源仓库 | 210 | 18 |
| [Orvium](/wiki/06-Items/Resources.md#orvium) | 稀有 | 资源仓库 | 321 | 12 |
| [Ancient Control Unit](/wiki/06-Items/Resources.md#ancient-control-unit) | 稀有 | 你的物品栏 | 650 | 6 |

最后一列是不加速时维持 1 小时研究所需的单位数（向上取整）；加速时需要 2 倍。

<!-- research-fuel:end -->

你的 **Science** 技能会提高你投入的每个单位的科研点，储罐也按同样的数值计算科研点。上表是处于第一级的飞行员的数值。研究中心完成的每项技术都会锻炼该技能。 它还会让你开始的每项研究更早完成，在最高等级时最多快四分之一，消耗的科学点数总量不变。

## Thulium 加速 {#the-thulium-boost}

<!-- research-boost:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

- **5,000 Thulium** 可买一次加速：研究中心将在 **24 小时内以 2 倍速度**研究。
- 它还会让**科研点以 2 倍速度消耗**，所以加速买到的是时间而不是燃料：一项科技无论是否加速，消耗的科研点都一样。
- 加速在你买下的那一刻开始，并按时钟走，不论储罐里有没有燃料，所以请在研究进行时购买。没有任何研究时，研究中心会拒绝购买。
- 加速可以叠加：在另一次加速进行时再买一次，会把它的结束时间延后 24 小时，最多向后叠加到 72 小时。加速属于你的研究中心，而不属于某一项研究。

从研究一开始就加速时，加速对研究时间的影响：

| 研究时间 | 加速后 | 覆盖全程所需加速次数 | Thulium |
| :--- | :--- | ---: | ---: |
| 30 分钟 | 15 分钟 | 1 | 5,000 |
| 1 小时 | 30 分钟 | 1 | 5,000 |
| 2 小时 | 1 小时 | 1 | 5,000 |
| 3 小时 | 1 小时 30 分钟 | 1 | 5,000 |
| 4 小时 | 2 小时 | 1 | 5,000 |
| 6 小时 | 3 小时 | 1 | 5,000 |
| 7 小时 | 3 小时 30 分钟 | 1 | 5,000 |
| 8 小时 | 4 小时 | 1 | 5,000 |
| 10 小时 | 5 小时 | 1 | 5,000 |
| 11 小时 | 5 小时 30 分钟 | 1 | 5,000 |
| 15 小时 | 7 小时 30 分钟 | 1 | 5,000 |
| 16 小时 | 8 小时 | 1 | 5,000 |
| 17 小时 | 8 小时 30 分钟 | 1 | 5,000 |
| 18 小时 | 9 小时 | 1 | 5,000 |
| 1 天 | 12 小时 | 1 | 5,000 |
| 2 天 | 1 天 | 1 | 5,000 |
| 3 天 | 1 天 12 小时 | 2 | 10,000 |
| 4 天 | 2 天 | 2 | 10,000 |
| 7 天 | 3 天 12 小时 | 4 | 20,000 |
| 10 天 | 5 天 | 5 | 25,000 |

<!-- research-boost:end -->

## Dark Matter

科技树顶端的科技还需要 Dark Matter。它来自[黑洞](/wiki/03-Mechanics/Black-Hole.md#dark-matter)：抵达黑洞的 N.I.K.E. 火箭会留下一些；偶尔也会从 [Dormant 虫群](/wiki/05-Swarms/Dormant-Swarm.md)的 Dormant Pulse 身上得到。

<!-- research-dark-matter:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

- 下表中的 44 项科技，每项除科研点外还需要 **10 个 Dark Matter**：开始前把它放入研究中心（取自物品栏，舰船须已降落），研究开始时会取走它。
- **规则：** 稀有度达到 史诗 或更高、且研究耗时 10 小时 或更久的物品。用来产出 Dark Matter 的 N.I.K.E. 永远不需要它。
- **无人机编队**不适用此规则：每项编队研究都需要 Dark Matter，按强度为 5、13 或 20，如下表所示。
- **船体装甲**同样不适用此规则：它的两项研究要求更多，研究一天需要 25 个 Dark Matter，研究两天需要 40 个，如下表所示。
- **取消研究时，**为它放入的 Dark Matter 会退回研究中心。进度和已经消耗的科研点则不会退回。
- **整条队列。** 加入队列不花任何东西，队列中的每项科技在开始时才取走自己那份 Dark Matter，所以请一次性放入整条队列所需的 Dark Matter。“放入”按钮会把研究中心补满，直到队列中科技合计所需的数量（所选科技若还没入队，也算在内），不管第一项自己要多少；队列中的每项科技还会显示研究中心里的 Dark Matter 是否足够。因 Dark Matter 不足而停下的队列，会在你补上缺的那部分的瞬间自动开始。
- 全部加起来共需 694 个 Dark Matter。

| 科技 | 稀有度 | 研究时间 | Dark Matter |
| :--- | :--- | :--- | ---: |
| [Impulse Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | 史诗 | 10 小时 | 10 |
| [Momentum Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | 史诗 | 10 小时 | 10 |
| [Absorption Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | 史诗 | 10 小时 | 10 |
| [Capacity Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | 史诗 | 10 小时 | 10 |
| [Starfire-III](/wiki/06-Items/Lasers.md#lasers) | 神话 | 1 天 | 10 |
| [Helios Beam](/wiki/06-Items/Lasers.md#lasers) | 神话 | 1 天 | 10 |
| [Damage Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | 史诗 | 10 小时 | 10 |
| [Crit Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | 史诗 | 10 小时 | 10 |
| [Ironclad](/wiki/02-Ships/Ironclad.md) | 史诗 | 1 天 | 10 |
| [Storm](/wiki/02-Ships/Storm.md) | 史诗 | 1 天 | 10 |
| [Wraith](/wiki/02-Ships/Wraith.md) | 神话 | 2 天 | 10 |
| [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | 神话 | 1 天 | 10 |
| [N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | 传说 | 1 天 | 10 |
| [Extra Slots CPU III](/wiki/06-Items/Extras.md#extra-slots-cpus) | 史诗 | 1 天 | 10 |
| [Jump CPU](/wiki/06-Items/Extras.md#jump-cpu) | 史诗 | 1 天 | 10 |
| [Testudo Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 史诗 | 10 小时 | 5 |
| [Bodkin Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 史诗 | 1 天 | 13 |
| [Asterism Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 史诗 | 10 小时 | 5 |
| [Gemini Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 神话 | 2 天 | 20 |
| [Adamant Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 史诗 | 10 小时 | 5 |
| [Ballista Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 史诗 | 1 天 | 13 |
| [Stiletto Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 神话 | 2 天 | 20 |
| [Rampart Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 神话 | 2 天 | 20 |
| [Sanctum Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 史诗 | 1 天 | 13 |
| [Shrike Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 史诗 | 10 小时 | 5 |
| [Culler Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 史诗 | 1 天 | 13 |
| [Redoubt Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 史诗 | 1 天 | 13 |
| [Auger Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 史诗 | 1 天 | 13 |
| [Cordon Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 史诗 | 1 天 | 13 |
| [Centurion Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 史诗 | 10 小时 | 5 |
| [Gyre Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 史诗 | 1 天 | 13 |
| [Penetration Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | 史诗 | 10 小时 | 10 |
| [Hull Plating II](/wiki/06-Items/Hull-Plating.md#the-three-platings) | 稀有 | 1 天 | 25 |
| [Hull Plating III](/wiki/06-Items/Hull-Plating.md#the-three-platings) | 史诗 | 2 天 | 40 |
| [Gravitational N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | 神话 | 1 天 | 10 |
| [Miyuki](/wiki/02-Ships/Miyuki.md) | 稀有 | 1 天 | 10 |
| [Miyuki II](/wiki/02-Ships/Miyuki.md) | 稀有 | 1 天 | 10 |
| [Miyuki III](/wiki/02-Ships/Miyuki.md) | 史诗 | 1 天 | 10 |
| [Miyuki IV](/wiki/02-Ships/Miyuki.md) | 史诗 | 2 天 | 10 |
| [Miyuki V](/wiki/02-Ships/Miyuki.md) | 神话 | 2 天 | 10 |
| [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | 神话 | 1 天 | 10 |
| [Void Plate](/wiki/06-Items/Resources.md#void-plate) | 神话 | 1 天 | 10 |
| [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core) | 神话 | 1 天 | 10 |
| [Abyssal Lance](/wiki/06-Items/Lasers.md#lasers) | 永恒 | 2 天 | 10 |
| [Damage Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | 永恒 | 1 天 | 10 |
| [Crit Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | 永恒 | 1 天 | 10 |
| [Penetration Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | 永恒 | 1 天 | 10 |
| [Void Aegis Core](/wiki/06-Items/Shields.md#shield-cores) | 永恒 | 2 天 | 10 |
| [Capacity Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | 永恒 | 1 天 | 10 |
| [Absorption Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | 永恒 | 1 天 | 10 |
| [Hull Plating IV](/wiki/06-Items/Hull-Plating.md#the-three-platings) | 永恒 | 2 天 | 10 |
| [Repair Drone V](/wiki/06-Items/Extras.md#repair-drones) | 永恒 | 1 天 | 10 |
| [Laser Optics VI](/wiki/06-Items/Extras.md#laser-optics) | 永恒 | 3 天 | 10 |
| [Engine IV](/wiki/06-Items/Propulsion.md#engines) | 永恒 | 2 天 | 10 |
| [Impulse Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | 永恒 | 1 天 | 10 |
| [Momentum Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | 永恒 | 1 天 | 10 |
| [Adaptive Core IV](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | 永恒 | 1 天 | 10 |
| [Abyssal Drone](/wiki/06-Items/Drones.md#available-drones) | 永恒 | 3 天 | 10 |
| [Rivet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 永恒 | 10 小时 | 10 |
| [Lancet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 永恒 | 10 小时 | 10 |
| [Ember IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 永恒 | 10 小时 | 10 |
| [Scatter IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 永恒 | 10 小时 | 10 |

<!-- research-dark-matter:end -->

## 科技树 {#the-technology-tree}

每个方框是一项科技：它让你能制造的物品，名字下方是研究时间（时钟），需要 Dark Matter 的还会有 Dark Matter 徽章。箭头从一项科技指向需要它的科技，你要先研究箭头起点的那一项；没有箭头的方框可以立即研究。将指针悬停在方框上，可以看到研究时间、消耗的科研点，以及研究完成后装配站对该物品的要求；点击方框可打开该物品的页面。这些树直接依据游戏自身的数据绘制。其中两棵树 **防御** 和 **打击与机动** 收录了十六种[无人机编队](/wiki/03-Mechanics/Formations.md)。

<!-- research-tree:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

### 推进与速度 {#tree-propulsion}

```tree research
Impulse Thruster II | thruster, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Impulse Thruster I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster III | thruster, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Impulse Thruster II, 80 Ship Fragment, 4 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster IV | thruster, epic | craft 4000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Impulse Thruster III, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster II | thruster, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Momentum Thruster I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster III | thruster, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Momentum Thruster II, 80 Ship Fragment, 4 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster IV | thruster, epic | craft 4000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Momentum Thruster III, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#thrusters
Engine III | engine, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Engine II, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#engines
Engine II | engine, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Engine I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#engines
Adaptive Core II | hybrid-generator, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Adaptive Core I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Adaptive Core III | hybrid-generator, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Adaptive Core II, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-

Impulse Thruster II => Impulse Thruster III => Impulse Thruster IV
Momentum Thruster II => Momentum Thruster III => Momentum Thruster IV
Engine II => Engine III
Adaptive Core II => Adaptive Core III
```

### 护盾与防御 {#tree-shields}

```tree research
Absorption Shield Cell II | shield-cell, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Absorption Shield Cell I, 50 Ship Fragment, 8 Reinforced Hull Plate, 20 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell III | shield-cell, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Absorption Shield Cell II, 50 Ship Fragment, 10 Reinforced Hull Plate, 2 Power Core, 25 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell IV | shield-cell, epic | craft 5000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Absorption Shield Cell III, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell II | shield-cell, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Capacity Shield Cell I, 50 Ship Fragment, 8 Reinforced Hull Plate, 20 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell III | shield-cell, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Capacity Shield Cell II, 50 Ship Fragment, 10 Reinforced Hull Plate, 2 Power Core, 25 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell IV | shield-cell, epic | craft 5000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Capacity Shield Cell III, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cells
Heavy Shield Core | shield, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Basic Shield Core, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cores

Absorption Shield Cell II => Absorption Shield Cell III => Absorption Shield Cell IV
Capacity Shield Cell II => Capacity Shield Cell III => Capacity Shield Cell IV
```

### 激光与弹药 {#tree-lasers}

```tree research
Quantum Laser III | laser, rare | craft 1500 Thulium, 60 s | research 10800 s, 10800 science | 1 Quantum Laser II, 10 Ship Fragment, 3 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#lasers
Starfire-III | laser, mythical | craft 100000 Credits, 1500 Thulium, 60 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Quantum Laser III, 15 Ship Fragment, 1 Reinforced Hull Plate, 8 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#lasers
Helios Beam | laser, mythical | craft 2000 Thulium, 180 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Starfire-III, 4 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 50 Cataclysite, 18 Orvium Reinforced Plate, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#lasers
Damage Amp IV | laser-amp, epic | craft 2400 Thulium, 60 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Damage Amp III, 1 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp IV | laser-amp, epic | craft 2400 Thulium, 60 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Crit Amp III, 1 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Damage Amp II | laser-amp, uncommon | craft 500 Thulium, 60 s | research 1800 s, 1800 science | 1 Damage Amp I, 50 Ship Fragment, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Damage Amp III | laser-amp, rare | craft 2000 Thulium, 60 s | research 10800 s, 10800 science | 1 Damage Amp II, 50 Ship Fragment, 2 Power Core, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp II | laser-amp, uncommon | craft 500 Thulium, 60 s | research 1800 s, 1800 science | 1 Crit Amp I, 50 Ship Fragment, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp III | laser-amp, rare | craft 2000 Thulium, 60 s | research 10800 s, 10800 science | 1 Crit Amp II, 50 Ship Fragment, 2 Power Core, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp II | laser-amp, uncommon | craft 500 Thulium, 60 s | research 1800 s, 1800 science | 1 Penetration Amp I, 50 Ship Fragment, 20 Daraxium, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp III | laser-amp, rare | craft 2000 Thulium, 60 s | research 10800 s, 10800 science | 1 Penetration Amp II, 50 Ship Fragment, 2 Power Core, 30 Nyxite, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp IV | laser-amp, epic | craft 2400 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Penetration Amp III, 1 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 40 Quorvium, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Laser Optics I | extra, uncommon | craft 8000 Thulium, 300 s | research 10800 s, 10800 science | 40 Ship Fragment, 2 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics
Laser Optics II | extra, uncommon | craft 15000 Thulium, 450 s | research 21600 s, 21600 science | 1 Laser Optics I, 80 Ship Fragment, 8 Reinforced Hull Plate, 4 Power Core, 6 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics
Laser Optics III | extra, rare | craft 30000 Thulium, 600 s | research 36000 s, 36000 science | 1 Laser Optics II, 120 Ship Fragment, 10 Reinforced Hull Plate, 6 Power Core, 12 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics
Laser Optics IV | extra, rare | craft 50000 Thulium, 750 s | research 57600 s, 57600 science | 1 Laser Optics III, 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 2 Ancient Control Unit, 14 Velkonite Reinforced Plate, 6 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics
Laser Optics V | extra, rare | craft 75000 Thulium, 900 s | research 86400 s, 86400 science | 1 Laser Optics IV, 240 Ship Fragment, 25 Reinforced Hull Plate, 12 Power Core, 3 Ancient Control Unit, 15 Velkonite Reinforced Plate, 10 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics

Quantum Laser III => Starfire-III => Helios Beam
Damage Amp II => Damage Amp III => Damage Amp IV
Crit Amp II => Crit Amp III => Crit Amp IV
Penetration Amp II => Penetration Amp III => Penetration Amp IV
Laser Optics I => Laser Optics II => Laser Optics III => Laser Optics IV => Laser Optics V
```

### 增益 {#tree-boosters}

```tree research
Laser Damage Booster II | booster, rare | craft 20000 Thulium, 60 s | research 10800 s, 10800 science | 5 Ship Fragment | /wiki/06-Items/Boosters.md#active-boosters
Shield Wall Booster II | booster, rare | craft 15000 Thulium, 60 s | research 10800 s, 10800 science | 5 Ship Fragment | /wiki/06-Items/Boosters.md#active-boosters
Hull Plating Booster II | booster, rare | craft 15000 Thulium, 60 s | research 10800 s, 10800 science | 5 Ship Fragment | /wiki/06-Items/Boosters.md#active-boosters
```

### 无人机 {#tree-drones}

```tree research
Master Drone | drone, rare | craft 1000000 Credits, 50000 Thulium, 60 s | research 36000 s, 36000 science | 1 Slave Drone, 250 Ship Fragment, 2 Ancient Control Unit, 5 Velkonite Reinforced Plate, 5 Orvium Reinforced Plate, 10 Dark Matter Plate | /wiki/06-Items/Drones.md#available-drones
```

### 舰船 {#tree-ships}

```tree research
Paragon | ship, rare | craft 1500 Thulium, 900 s | research 21600 s, 21600 science | 120 Ship Fragment, 20 Reinforced Hull Plate, 5 Power Core | /wiki/02-Ships/Paragon.md
Ironclad | ship, epic | craft 10500 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 500 Ship Fragment, 200 Reinforced Hull Plate, 10 Power Core, 3 Ancient Control Unit | /wiki/02-Ships/Ironclad.md
Storm | ship, epic | craft 15000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 200 Ship Fragment, 35 Reinforced Hull Plate, 20 Power Core, 3 Ancient Control Unit | /wiki/02-Ships/Storm.md
Wraith | ship, mythical | craft 20000 Thulium, 900 s | research 172800 s, 172800 science, 10 Dark Matter | 500 Ship Fragment, 200 Reinforced Hull Plate, 20 Power Core, 3 Ancient Control Unit | /wiki/02-Ships/Wraith.md
Miyuki | ship, rare | craft 6000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 160 Ship Fragment, 25 Reinforced Hull Plate, 10 Power Core, 1 Ancient Control Unit | /wiki/02-Ships/Miyuki.md
Miyuki II | ship, rare | craft 20000 Thulium, 600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Miyuki, 80 Ship Fragment, 8 Reinforced Hull Plate, 4 Power Core, 8 Dark Matter Plate | /wiki/02-Ships/Miyuki.md
Miyuki III | ship, epic | craft 35000 Thulium, 600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Miyuki II, 120 Ship Fragment, 10 Reinforced Hull Plate, 6 Power Core, 1 Ancient Control Unit, 8 Dark Matter Plate | /wiki/02-Ships/Miyuki.md
Miyuki IV | ship, epic | craft 50000 Thulium, 900 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Miyuki III, 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 2 Ancient Control Unit, 8 Dark Matter Plate | /wiki/02-Ships/Miyuki.md
Miyuki V | ship, mythical | craft 75000 Thulium, 900 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Miyuki IV, 240 Ship Fragment, 25 Reinforced Hull Plate, 12 Power Core, 3 Ancient Control Unit, 8 Dark Matter Plate | /wiki/02-Ships/Miyuki.md

Paragon => Ironclad
Paragon => Storm
Paragon => Wraith
Paragon => Miyuki => Miyuki II => Miyuki III => Miyuki IV => Miyuki V
```

### 资源 {#tree-resources}

```tree research
Dark Matter Plate | resource, mythical | craft 250 Thulium, 120 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Velkonite Reinforced Plate, 1 Orvium Reinforced Plate, 5 Dark Matter | /wiki/06-Items/Resources.md#dark-matter-plate
```

### 火箭 {#tree-rockets}

```tree research
N.I.K.E. | rocket, mythical | craft 100000 Credits, 1500 Thulium, 300 s, x5 | research 10800 s, 10800 science | 20 Ship Fragment, 4 Reinforced Hull Plate, 40 Cataclysite | /wiki/06-Items/Rockets.md#the-craft-only-rockets
N.U.K.E. | rocket, legendary | craft 150000 Credits, 3000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 6 Scatter III, 40 Ship Fragment, 10 Reinforced Hull Plate, 4 Power Core, 80 Cataclysite | /wiki/06-Items/Rockets.md#the-craft-only-rockets
Lancet II | rocket, rare | craft 50000 Credits, 200 Thulium, 120 s, x100 | research 1800 s, 1800 science | 100 Lancet I, 5 Ship Fragment, 10 Nyxite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Lancet III | rocket, epic | craft 150000 Credits, 800 Thulium, 300 s, x100 | research 10800 s, 10800 science | 100 Lancet II, 15 Ship Fragment, 2 Reinforced Hull Plate, 20 Nyxite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Rivet II | rocket, rare | craft 50000 Credits, 200 Thulium, 120 s, x100 | research 1800 s, 1800 science | 100 Rivet I, 5 Ship Fragment, 10 Daraxium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Rivet III | rocket, epic | craft 150000 Credits, 800 Thulium, 300 s, x100 | research 10800 s, 10800 science | 100 Rivet II, 15 Ship Fragment, 2 Reinforced Hull Plate, 20 Daraxium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Ember II | rocket, rare | craft 50000 Credits, 200 Thulium, 120 s, x100 | research 1800 s, 1800 science | 100 Ember I, 5 Ship Fragment, 10 Cataclysite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Ember III | rocket, epic | craft 150000 Credits, 800 Thulium, 300 s, x100 | research 10800 s, 10800 science | 100 Ember II, 15 Ship Fragment, 2 Reinforced Hull Plate, 20 Cataclysite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Scatter II | rocket, rare | craft 50000 Credits, 200 Thulium, 120 s, x100 | research 1800 s, 1800 science | 100 Scatter I, 5 Ship Fragment, 10 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Scatter III | rocket, epic | craft 150000 Credits, 800 Thulium, 300 s, x100 | research 10800 s, 10800 science | 100 Scatter II, 15 Ship Fragment, 2 Reinforced Hull Plate, 20 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Freeze Rocket | rocket, epic | craft 50000 Credits, 1000 Thulium, 300 s, x5 | research 14400 s, 14400 science | 10 Ship Fragment, 1 Power Core, 30 Cataclysite | /wiki/06-Items/Rockets.md#the-twelve-rockets
EMP Rocket | rocket, epic | craft 60000 Credits, 1200 Thulium, 300 s, x5 | research 14400 s, 14400 science | 10 Ship Fragment, 2 Power Core, 20 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Shield Breaker | rocket, epic | craft 80000 Credits, 1500 Thulium, 300 s, x5 | research 21600 s, 21600 science | 15 Ship Fragment, 3 Reinforced Hull Plate, 40 Cataclysite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Toxic Rocket | rocket, epic | craft 60000 Credits, 1000 Thulium, 300 s, x5 | research 14400 s, 14400 science | 10 Ship Fragment, 30 Nyxite, 10 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Marking Rocket | rocket, epic | craft 50000 Credits, 800 Thulium, 300 s, x5 | research 14400 s, 14400 science | 10 Ship Fragment, 30 Daraxium, 10 Nyxite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Cooldown Rocket | rocket, legendary | craft 100000 Credits, 2500 Thulium, 600 s, x3 | research 28800 s, 28800 science | 20 Ship Fragment, 3 Power Core, 1 Ancient Control Unit, 40 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Gravitational N.U.K.E. | rocket, mythical | craft 150000 Credits, 3000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 1 N.U.K.E., 4 Power Core, 2 Ancient Control Unit, 40 Quorvium | /wiki/06-Items/Rockets.md#the-craft-only-rockets
Support Rocket | rocket, epic | craft 90000 Credits, 2000 Thulium, 600 s, x3 | research 21600 s, 21600 science | 20 Ship Fragment, 2 Power Core, 40 Nyxite, 20 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Rocket Launcher II | extra, rare | craft 150000 Thulium, 28800 s | research 172800 s, 172800 science | 300 Ship Fragment, 50 Reinforced Hull Plate, 30 Power Core, 5 Ancient Control Unit | /wiki/06-Items/Extras.md
Rocket Launcher III | extra, rare | craft 400000 Thulium, 43200 s | research 345600 s, 345600 science | 1 Rocket Launcher II, 800 Ship Fragment, 120 Reinforced Hull Plate, 80 Power Core, 15 Ancient Control Unit | /wiki/06-Items/Extras.md
Rocket Launcher IV | extra, rare | craft 900000 Thulium, 57600 s | research 604800 s, 604800 science | 1 Rocket Launcher III, 1800 Ship Fragment, 250 Reinforced Hull Plate, 160 Power Core, 30 Ancient Control Unit | /wiki/06-Items/Extras.md
Rocket Launcher V | extra, rare | craft 2000000 Thulium, 86400 s | research 864000 s, 864000 science | 1 Rocket Launcher IV, 4000 Ship Fragment, 500 Reinforced Hull Plate, 300 Power Core, 60 Ancient Control Unit | /wiki/06-Items/Extras.md

Lancet II => Lancet III
Lancet III => Freeze Rocket
Lancet III => EMP Rocket
Lancet III => Toxic Rocket
Lancet III => Marking Rocket
Lancet III => Cooldown Rocket
Rivet II => Rivet III => Shield Breaker
Ember II => Ember III
Scatter II => Scatter III
Scatter III => N.U.K.E. => Gravitational N.U.K.E.
Scatter III => Support Rocket
Rocket Launcher II => Rocket Launcher III => Rocket Launcher IV => Rocket Launcher V
```

### CPU {#tree-cpus}

```tree research
Extra Slots CPU I | extra, uncommon | craft 12000 Thulium, 300 s | research 1800 s, 1800 science | 60 Ship Fragment, 3 Power Core, 6 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#extra-slots-cpus
Extra Slots CPU II | extra, rare | craft 30000 Thulium, 600 s | research 36000 s, 36000 science | 120 Ship Fragment, 10 Reinforced Hull Plate, 6 Power Core, 12 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#extra-slots-cpus
Extra Slots CPU III | extra, epic | craft 75000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 240 Ship Fragment, 25 Reinforced Hull Plate, 12 Power Core, 2 Ancient Control Unit, 6 Orvium Reinforced Plate, 4 Dark Matter Plate | /wiki/06-Items/Extras.md#extra-slots-cpus
Base CPU I | extra, uncommon | craft 8000 Thulium, 300 s | research 10800 s, 10800 science | 40 Ship Fragment, 2 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#base-cpus
Base CPU II | extra, rare | craft 20000 Thulium, 600 s | research 36000 s, 36000 science | 100 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 2 Orvium Reinforced Plate, 4 Dark Matter Plate | /wiki/06-Items/Extras.md#base-cpus
Jump CPU | extra, epic | craft 40000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 200 Ship Fragment, 20 Reinforced Hull Plate, 10 Power Core, 3 Ancient Control Unit, 15 Velkonite Reinforced Plate, 10 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#jump-cpu
Auto-Repair CPU | extra, rare | craft 15000 Thulium, 600 s | research 21600 s, 21600 science | 80 Ship Fragment, 8 Reinforced Hull Plate, 4 Power Core, 6 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#auto-repair-cpu
Energetic Wall II | consumable, rare | craft 600 Thulium, 120 s | research 21600 s, 21600 science | 5 Ship Fragment, 1 Power Core | /wiki/06-Items/Extras.md#energetic-wall
Auto-Rocket CPU | extra, rare | craft 20000 Thulium, 900 s | research 36000 s, 36000 science | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 1 Ancient Control Unit, 8 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#auto-rocket-cpu
Mine II | consumable, rare | craft 200 Thulium, 120 s | research 10800 s, 10800 science | 2 Mine I, 3 Ship Fragment, 1 Power Core | /wiki/06-Items/Extras.md#mine
Mine III | consumable, epic | craft 400 Thulium, 300 s | research 21600 s, 21600 science | 2 Mine II, 8 Ship Fragment, 1 Reinforced Hull Plate, 2 Power Core | /wiki/06-Items/Extras.md#mine
Organic Scanner I | extra, rare | craft 20000 Credits, 10000 Thulium, 600 s | research 1800 s, 1800 science | 60 Ship Fragment, 2 Power Core, 1 Ancient Control Unit, 5 Orvium Reinforced Plate | /wiki/06-Items/Extras.md
Organic Scanner II | extra, epic | craft 50000 Credits, 20000 Thulium, 900 s | research 7200 s, 7200 science | 1 Organic Scanner I, 2 Lurker Fang, 2 Angler Lure, 1 Leviathan Scale | /wiki/06-Items/Extras.md

Extra Slots CPU I => Extra Slots CPU II => Extra Slots CPU III
Base CPU I => Base CPU II => Jump CPU
Mine II => Mine III
Organic Scanner I => Organic Scanner II
```

### 防御 {#tree-defence}

```tree research
Testudo Formation | formation, epic | craft 15000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Adamant Formation | formation, epic | craft 18000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Rampart Formation | formation, mythical | craft 77000 Thulium, 900 s | research 172800 s, 172800 science, 20 Dark Matter | 260 Ship Fragment, 26 Reinforced Hull Plate, 13 Power Core, 2 Ancient Control Unit, 14 Velkonite Reinforced Plate, 30 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Sanctum Formation | formation, epic | craft 40000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Redoubt Formation | formation, epic | craft 42000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Cordon Formation | formation, epic | craft 43000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations

Testudo Formation => Sanctum Formation => Rampart Formation
Adamant Formation => Redoubt Formation => Cordon Formation
```

### 打击与机动 {#tree-strike-mobility}

```tree research
Bodkin Formation | formation, epic | craft 42000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Asterism Formation | formation, epic | craft 14000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Gemini Formation | formation, mythical | craft 76000 Thulium, 900 s | research 172800 s, 172800 science, 20 Dark Matter | 260 Ship Fragment, 26 Reinforced Hull Plate, 13 Power Core, 2 Ancient Control Unit, 14 Velkonite Reinforced Plate, 30 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Ballista Formation | formation, epic | craft 48000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Stiletto Formation | formation, mythical | craft 92000 Thulium, 900 s | research 172800 s, 172800 science, 20 Dark Matter | 260 Ship Fragment, 26 Reinforced Hull Plate, 13 Power Core, 2 Ancient Control Unit, 14 Velkonite Reinforced Plate, 30 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Shrike Formation | formation, epic | craft 17000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Culler Formation | formation, epic | craft 40000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Auger Formation | formation, epic | craft 41000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Centurion Formation | formation, epic | craft 16000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Gyre Formation | formation, epic | craft 40000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations

Asterism Formation => Bodkin Formation => Ballista Formation
Gemini Formation => Stiletto Formation
Centurion Formation => Shrike Formation => Culler Formation
Gyre Formation => Auger Formation
```

### 船体装甲 {#tree-hull-plating}

```tree research
Hull Plating II | hull-plating, rare | craft 2500 Thulium, 300 s | research 86400 s, 86400 science, 25 Dark Matter | 1 Hull Plating I, 150 Ship Fragment, 20 Reinforced Hull Plate, 6 Power Core, 5 Dark Matter Plate | /wiki/06-Items/Hull-Plating.md#the-three-platings
Hull Plating III | hull-plating, epic | craft 4000 Thulium, 600 s | research 172800 s, 172800 science, 40 Dark Matter | 1 Hull Plating II, 300 Ship Fragment, 40 Reinforced Hull Plate, 12 Power Core, 1 Ancient Control Unit, 8 Dark Matter Plate | /wiki/06-Items/Hull-Plating.md#the-three-platings

Hull Plating II => Hull Plating III
```

### P.E.T. {#tree-p-e-t}

```tree research
P.E.T. Station I | extra, common | craft 100000 Credits, 2000 Thulium, 300 s | research 10800 s, 10800 science | 25 Ship Fragment, 2 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md
P.E.T. Station II | extra, uncommon | craft 300000 Credits, 4000 Thulium, 600 s | research 36000 s, 36000 science | 1 P.E.T. Station I, 35 Ship Fragment, 6 Reinforced Hull Plate, 2 Power Core, 4 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate | /wiki/06-Items/Extras.md
P.E.T. Station III | extra, rare | craft 1100000 Credits, 12000 Thulium, 900 s | research 86400 s, 86400 science | 1 P.E.T. Station II, 60 Ship Fragment, 6 Reinforced Hull Plate, 4 Power Core, 2 Ancient Control Unit, 4 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate | /wiki/06-Items/Extras.md

P.E.T. Station I => P.E.T. Station II => P.E.T. Station III
```

### 激光弹药 {#tree-laser-ammo}

```tree research
Ultra Core | ammo, rare | buy 1 Thulium | craft 320 Credits, 687 Thulium, 600 s, x1000 | research 1800 s, 1800 science | 120 Cataclysite, 90 Quorvium, 4 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-ammunition
Experimental Fusion Core | ammo, epic | craft 9058 Credits, 1315 Thulium, 900 s, x1000 | research 14400 s, 14400 science | 140 Cataclysite, 105 Quorvium, 8 Velkonite Reinforced Plate, 1 Orvium Reinforced Plate | /wiki/06-Items/Lasers.md#laser-ammunition
Siphon Battery II | ammo, rare | craft 250 Thulium, 300 s, x1000 | research 3600 s, 3600 science | 1000 Siphon Battery | /wiki/06-Items/Lasers.md#siphon-battery
Antimatter Battery I | ammo, rare | craft 100 Thulium, 600 s, x1000 | research 10800 s, 10800 science | 1000 Siphon Battery II | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo
Antimatter Battery II | ammo, epic | craft 4740 Credits, 75 Thulium, 900 s, x1000 | research 28800 s, 28800 science | 1000 Antimatter Battery I, 3 Dark Matter | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo
Dark Matter Ammo I | ammo, rare | craft 4873 Credits, 987 Thulium, 300 s, x1000 | research 3600 s, 3600 science | 120 Cataclysite, 90 Quorvium, 1 Dark Matter | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo
Dark Matter Ammo II | ammo, epic | craft 200 Thulium, 900 s, x1000 | research 21600 s, 21600 science | 1000 Dark Matter Ammo I, 4 Dark Matter | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo

Ultra Core => Experimental Fusion Core
Siphon Battery II => Antimatter Battery I => Antimatter Battery II
Dark Matter Ammo I => Dark Matter Ammo II
```

### 模块 {#tree-modules}

```tree research
Plating Bar | module, epic | craft 125000 Credits, 750 Thulium, 6000 s | research 54000 s, 20000 science | /wiki/03-Mechanics/Research.md
Shield Block | module, epic | craft 125000 Credits, 750 Thulium, 6000 s | research 54000 s, 20000 science | /wiki/03-Mechanics/Research.md
Absorber T | module, epic | craft 140000 Credits, 840 Thulium, 6720 s | research 61200 s, 22400 science | /wiki/03-Mechanics/Research.md
Shield Pip | module, rare | craft 25000 Credits, 150 Thulium, 1200 s | research 10800 s, 4000 science | /wiki/03-Mechanics/Research.md
Focus Lens | module, epic | craft 135000 Credits, 810 Thulium, 6480 s | research 57600 s, 21600 science | /wiki/03-Mechanics/Research.md
Crit Coil | module, epic | craft 150000 Credits, 900 Thulium, 7200 s | research 64800 s, 24000 science | /wiki/03-Mechanics/Research.md
Penetrator | module, rare | craft 86250 Credits, 518 Thulium, 4140 s | research 36000 s, 13800 science | /wiki/03-Mechanics/Research.md
Drive Line | module, rare | craft 86250 Credits, 518 Thulium, 4140 s | research 36000 s, 13800 science | /wiki/03-Mechanics/Research.md
Loop Engine | module, epic | craft 140000 Credits, 840 Thulium, 6720 s | research 61200 s, 22400 science | /wiki/03-Mechanics/Research.md
Evasion Fin | module, rare | craft 90000 Credits, 540 Thulium, 4320 s | research 39600 s, 14400 science | /wiki/03-Mechanics/Research.md
Flux Cell | module, epic | craft 125000 Credits, 750 Thulium, 6000 s | research 54000 s, 20000 science | /wiki/03-Mechanics/Research.md
Mender | module, epic | craft 150000 Credits, 900 Thulium, 7200 s | research 64800 s, 24000 science | /wiki/03-Mechanics/Research.md
Regen Coil | module, rare | craft 55000 Credits, 330 Thulium, 2640 s | research 25200 s, 8800 science | /wiki/03-Mechanics/Research.md
Aura Bar | module, epic | craft 125000 Credits, 750 Thulium, 6000 s | research 54000 s, 20000 science | /wiki/03-Mechanics/Research.md
```

### Void Forging {#tree-void-forging}

```tree research
Void Alloy | resource, mythical | craft 40000 Credits, 400 Thulium, 300 s | research 86400 s, 86400 science, 10 Dark Matter | 20 Ship Fragment, 7 Reinforced Hull Plate, 2 Velkonite Reinforced Plate, 10 Dark Matter, 3 Revenant Ash | /wiki/06-Items/Resources.md#void-alloy
Void Plate | resource, mythical | craft 100000 Credits, 1000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 14 Reinforced Hull Plate, 4 Power Core, 17 Orvium Reinforced Plate, 3 Dark Matter Plate, 2 Mite Swarm Core, 4 Void Alloy | /wiki/06-Items/Resources.md#void-plate
Abyssal Core | resource, mythical | craft 250000 Credits, 2500 Thulium, 1800 s | research 86400 s, 86400 science, 10 Dark Matter | 10 Power Core, 1 Ancient Control Unit, 2 Lurker Fang, 1 Leviathan Scale, 2 Shade Mask | /wiki/06-Items/Resources.md#abyssal-core
Abyssal Lance | laser, eternal | craft 14000000 Credits, 140000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Helios Beam, 400 Ship Fragment, 112 Reinforced Hull Plate, 40 Power Core, 200 Cataclysite, 40 Dark Matter, 3 Listener Shard, 8 Void Plate, 2 Abyssal Core | /wiki/06-Items/Lasers.md#lasers
Damage Amp V | laser-amp, eternal | craft 7000000 Credits, 70000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Damage Amp IV, 100 Ship Fragment, 28 Reinforced Hull Plate, 100 Cataclysite, 15 Dark Matter, 2 Angler Lure, 3 Void Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp V | laser-amp, eternal | craft 7000000 Credits, 70000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Crit Amp IV, 100 Ship Fragment, 28 Reinforced Hull Plate, 100 Cataclysite, 15 Dark Matter, 2 Angler Lure, 3 Void Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp V | laser-amp, eternal | craft 7000000 Credits, 70000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Penetration Amp IV, 100 Ship Fragment, 28 Reinforced Hull Plate, 60 Cataclysite, 100 Quorvium, 15 Dark Matter, 2 Angler Lure, 3 Void Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Void Aegis Core | shield, eternal | craft 18000000 Credits, 180000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Heavy Shield Core, 300 Ship Fragment, 84 Reinforced Hull Plate, 20 Power Core, 100 Cataclysite, 30 Dark Matter, 5 Revenant Ash, 6 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cores
Capacity Shield Cell V | shield-cell, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Capacity Shield Cell IV, 150 Ship Fragment, 56 Reinforced Hull Plate, 12 Power Core, 80 Cataclysite, 20 Dark Matter, 4 Revenant Ash, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell V | shield-cell, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Absorption Shield Cell IV, 150 Ship Fragment, 56 Reinforced Hull Plate, 12 Power Core, 80 Cataclysite, 20 Dark Matter, 4 Revenant Ash, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cells
Hull Plating IV | hull-plating, eternal | craft 9000000 Credits, 90000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Hull Plating III, 400 Ship Fragment, 140 Reinforced Hull Plate, 30 Power Core, 20 Dark Matter, 2 Leviathan Scale, 5 Void Plate, 1 Abyssal Core | /wiki/06-Items/Hull-Plating.md#the-three-platings
Repair Drone V | extra, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Repair Drone IV, 150 Ship Fragment, 42 Reinforced Hull Plate, 10 Power Core, 10 Dark Matter, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Extras.md#repair-drones
Laser Optics VI | extra, eternal | craft 350000000 Credits, 3500000 Thulium, 14400 s | research 259200 s, 259200 science, 10 Dark Matter | 1 Laser Optics V, 1000 Ship Fragment, 210 Reinforced Hull Plate, 120 Power Core, 56 Orvium Reinforced Plate, 100 Dark Matter, 3 Listener Shard, 20 Void Plate, 3 Abyssal Core | /wiki/06-Items/Extras.md#laser-optics
Engine IV | engine, eternal | craft 18000000 Credits, 180000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Engine III, 300 Ship Fragment, 56 Reinforced Hull Plate, 30 Power Core, 30 Dark Matter, 3 Lurker Fang, 6 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#engines
Impulse Thruster V | thruster, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Impulse Thruster IV, 200 Ship Fragment, 28 Reinforced Hull Plate, 16 Power Core, 15 Dark Matter, 2 Shade Mask, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster V | thruster, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Momentum Thruster IV, 200 Ship Fragment, 28 Reinforced Hull Plate, 16 Power Core, 15 Dark Matter, 2 Shade Mask, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#thrusters
Adaptive Core IV | hybrid-generator, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Adaptive Core III, 200 Ship Fragment, 42 Reinforced Hull Plate, 20 Power Core, 20 Dark Matter, 2 Shade Mask, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Abyssal Drone | drone, eternal | craft 230000000 Credits, 2300000 Thulium, 14400 s | research 259200 s, 259200 science, 10 Dark Matter | 1 Master Drone, 1000 Ship Fragment, 280 Reinforced Hull Plate, 100 Power Core, 100 Dark Matter, 1 Flagship Log, 2 Listener Shard, 15 Void Plate, 4 Abyssal Core | /wiki/06-Items/Drones.md#available-drones
Rivet IV | rocket, eternal | craft 900000 Credits, 9000 Thulium, 600 s, x100 | research 36000 s, 36000 science, 10 Dark Matter | 100 Rivet III, 20 Ship Fragment, 7 Reinforced Hull Plate, 5 Dark Matter, 2 Void Alloy | /wiki/06-Items/Rockets.md#the-twelve-rockets
Lancet IV | rocket, eternal | craft 900000 Credits, 9000 Thulium, 600 s, x100 | research 36000 s, 36000 science, 10 Dark Matter | 100 Lancet III, 20 Ship Fragment, 7 Reinforced Hull Plate, 5 Dark Matter, 2 Void Alloy | /wiki/06-Items/Rockets.md#the-twelve-rockets
Ember IV | rocket, eternal | craft 900000 Credits, 9000 Thulium, 600 s, x100 | research 36000 s, 36000 science, 10 Dark Matter | 100 Ember III, 20 Ship Fragment, 7 Reinforced Hull Plate, 5 Dark Matter, 2 Void Alloy | /wiki/06-Items/Rockets.md#the-twelve-rockets
Scatter IV | rocket, eternal | craft 900000 Credits, 9000 Thulium, 600 s, x100 | research 36000 s, 36000 science, 10 Dark Matter | 100 Scatter III, 20 Ship Fragment, 7 Reinforced Hull Plate, 5 Dark Matter, 2 Void Alloy | /wiki/06-Items/Rockets.md#the-twelve-rockets

Void Alloy => Void Plate
Void Alloy => Abyssal Core
Void Alloy => Rivet IV
Void Alloy => Lancet IV
Void Alloy => Ember IV
Void Alloy => Scatter IV
Void Plate => Abyssal Lance
Void Plate => Damage Amp V
Void Plate => Crit Amp V
Void Plate => Penetration Amp V
Void Plate => Void Aegis Core
Void Plate => Capacity Shield Cell V
Void Plate => Absorption Shield Cell V
Void Plate => Hull Plating IV
Void Plate => Repair Drone V
Void Plate => Laser Optics VI
Void Plate => Engine IV
Void Plate => Impulse Thruster V
Void Plate => Momentum Thruster V
Void Plate => Adaptive Core IV
Void Plate => Abyssal Drone
Abyssal Core => Abyssal Lance
Abyssal Core => Void Aegis Core
Abyssal Core => Capacity Shield Cell V
Abyssal Core => Absorption Shield Cell V
Abyssal Core => Hull Plating IV
Abyssal Core => Repair Drone V
Abyssal Core => Laser Optics VI
Abyssal Core => Engine IV
Abyssal Core => Impulse Thruster V
Abyssal Core => Momentum Thruster V
Abyssal Core => Adaptive Core IV
Abyssal Core => Abyssal Drone
```


<!-- research-tree:end -->

## 舰船设计与装甲槽位 {#ship-technologies}

Skylab 研究视图的“舰船”分类里有两种不是制造的科技。上面的科技树没有包含它们，因为它们开启的是一个槽位或一次改装，而不是一件物品。

- **装甲槽位。** 你制造的四艘舰船的每个[装甲槽位](/wiki/06-Items/Hull-Plating.md#hull-plate-slots)各有一项科技。每项排在前一项之后，第一项排在该舰船自身的科技之后。在游戏中，一艘舰船的槽位是一张卡片，每个槽位一个圆点。
- **舰船设计。** 每种[设计](/wiki/03-Mechanics/Ship-Designs.md)各有一项科技。每项都需要该舰船的科技和 Dark Matter Plate 的科技。

它们各自的时间、Dark Matter 和合计在[舰船设计](/wiki/03-Mechanics/Ship-Designs.md#the-technologies)页面上。

## Skylab 模块 {#module-technologies}

研究视图的 Skylab 分类里还有一种不属于制造的科技：核心十五级解锁的**引擎模块**、**防御模块**和**雷达模块**的各个等级。每一级都有自己的科技，研究之后才能建造该级；每个模块的第一级不需要 Dark Matter，之后每升一级需要的更多。上面的科技树没有列出它们，因为它们开启的是模块的等级，而不是物品。它们的 Dark Matter 要加在上面的合计之上，由[Dark Matter](/wiki/03-Mechanics/Dark-Matter.md)一文汇总。它们的时间和每个模块的作用见[Skylab](/wiki/03-Mechanics/Skylab.md)一文。

## 飞行员 {#pilot-technologies}

研究视图的飞行员分类里有一些不属于制造的科技：它们在装配站里不制造任何东西。大多数是给你的**永久加成**。上面的科技树没有列出它们，因为它们开启的是加成，而不是物品。

- **花费。** 除了科研点和 Dark Matter，加成还需要**信用点和 Thulium**。研究开始时研究中心会全部扣除，如果你在完成前取消，则会全部退还。
- **会保留。** 和你的其他研究一样，这些科技在重置后依然保留，它们的加成也一样。
- **按顺序。** 每一级都需要上一级，高等级会取代低等级：表中列出的是每一级给出的总数，而不是它增加的部分。
- **高效零食**（烤肉串、俄式饺子、汉堡）为你拥有的每艘船增加船体，两套配置都有效。
- **密封后门** 提高每种火箭的携带上限，无论你在哪里购买、制造或交易。
- **挖掘机采矿** 会给你启动的[巨型挖掘机](/wiki/03-Mechanics/Giant-Excavator.md)一份加成，它会一直保留到休息：它放出的每个箱子里的 Thulium 和矿石都相应多放，无论谁启动它之后的运行、加燃料或拾取箱子。挖掘机保留收到的最高加成：更高等级的飞行员会提高它，更低等级永远不会降低它。挖掘机的控制面板会显示加成、赋予者以及这是谁的运行。
- **场论** 提高你的护盾对每次命中所吸收的比例。没有护盾的船得不到任何加成。
- **沉睡的知识** 在研究于研究中心完成时，每一级都会支付重置点数，每次重置之后还会再支付一次（[赚取重置点数](/wiki/03-Mechanics/Wipe-Timeline.md#earning-wipe-points)）。除了上一级，它还需要研究完其他科技的一定比例（飞行员分类的科技计入，“沉睡的知识”这五项不计入），无论你是怎么得到它们的；表中列出了每个比例，以及它对应多少项科技。

<!-- research-pilot:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| 科技 | 效果 | 需先研究 | 研究时间 | Dark Matter | 信用点 | Thulium |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| 高效零食：烤肉串 | 你所有船的船体 +5,000 | – | 10 小时 | 10 | 250,000 | 2,500 |
| 高效零食：俄式饺子 | 你所有船的船体 +10,000 | 高效零食：烤肉串 | 1 天 | 20 | 1,000,000 | 10,000 |
| 高效零食：汉堡 | 你所有船的船体 +15,000 | 高效零食：俄式饺子 | 2 天 | 30 | 3,500,000 | 35,000 |
| 密封后门 I | 火箭携带上限 +25% | – | 6 小时 | 5 | 100,000 | 1,000 |
| 密封后门 II | 火箭携带上限 +50% | 密封后门 I | 10 小时 | 10 | 300,000 | 3,000 |
| 密封后门 III | 火箭携带上限 +100% | 密封后门 II | 1 天 | 15 | 750,000 | 7,500 |
| 密封后门 IV | 火箭携带上限 +150% | 密封后门 III | 2 天 | 25 | 1,750,000 | 17,500 |
| 密封后门 V | 火箭携带上限 +200% | 密封后门 IV | 3 天 | 40 | 3,500,000 | 35,000 |
| 挖掘机采矿 I | 挖掘机产出 +20% | – | 1 天 | 10 | 500,000 | 5,000 |
| 挖掘机采矿 II | 挖掘机产出 +30% | 挖掘机采矿 I | 2 天 | 20 | 1,500,000 | 15,000 |
| 挖掘机采矿 III | 挖掘机产出 +40% | 挖掘机采矿 II | 3 天 | 30 | 4,000,000 | 40,000 |
| 场论 I | 护盾吸收 +4% | – | 1 天 | 20 | 500,000 | 5,000 |
| 场论 II | 护盾吸收 +7% | 场论 I | 2 天 | 40 | 1,500,000 | 15,000 |
| 场论 III | 护盾吸收 +10% | 场论 II | 3 天 | 60 | 5,000,000 | 50,000 |
| 沉睡的知识 I | +50 重置点数 | 其他科技的 20%（30 / 146 项） | 1 小时 | – | – | – |
| 沉睡的知识 II | +50 重置点数 | 沉睡的知识 I; 其他科技的 40%（59 / 146 项） | 1 小时 | – | – | – |
| 沉睡的知识 III | +50 重置点数 | 沉睡的知识 II; 其他科技的 60%（88 / 146 项） | 1 小时 | – | – | – |
| 沉睡的知识 IV | +50 重置点数 | 沉睡的知识 III; 其他科技的 80%（117 / 146 项） | 1 小时 | – | – | – |
| 沉睡的知识 V | +50 重置点数 | 沉睡的知识 IV; 其他科技的 100%（146 / 146 项） | 1 小时 | – | – | – |

<!-- research-pilot:end -->

## 全部科技 {#all-the-technologies}

<!-- research-technologies:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| 科技 | 需先研究 | 类别 | 研究时间 | 科研点 | Dark Matter |
| :--- | :--- | :--- | ---: | ---: | ---: |
| [Impulse Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | – | A | 30 分钟 | 1,800 | – |
| [Impulse Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | [Impulse Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | B | 3 小时 | 10,800 | – |
| [Impulse Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Impulse Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | C | 10 小时 | 36,000 | 10 |
| [Momentum Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | – | A | 30 分钟 | 1,800 | – |
| [Momentum Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | [Momentum Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | B | 3 小时 | 10,800 | – |
| [Momentum Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Momentum Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | C | 10 小时 | 36,000 | 10 |
| [Engine III](/wiki/06-Items/Propulsion.md#engines) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Engine II](/wiki/06-Items/Propulsion.md#engines) | B | 3 小时 | 10,800 | – |
| [Absorption Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | – | A | 30 分钟 | 1,800 | – |
| [Absorption Shield Cell III](/wiki/06-Items/Shields.md#shield-cells) | [Absorption Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | B | 3 小时 | 10,800 | – |
| [Absorption Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | [Absorption Shield Cell III](/wiki/06-Items/Shields.md#shield-cells), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10 小时 | 36,000 | 10 |
| [Capacity Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | – | A | 30 分钟 | 1,800 | – |
| [Capacity Shield Cell III](/wiki/06-Items/Shields.md#shield-cells) | [Capacity Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | B | 3 小时 | 10,800 | – |
| [Capacity Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | [Capacity Shield Cell III](/wiki/06-Items/Shields.md#shield-cells), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10 小时 | 36,000 | 10 |
| [Heavy Shield Core](/wiki/06-Items/Shields.md#shield-cores) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | B | 3 小时 | 10,800 | – |
| [Quantum Laser III](/wiki/06-Items/Lasers.md#lasers) | – | B | 3 小时 | 10,800 | – |
| [Starfire-III](/wiki/06-Items/Lasers.md#lasers) | [Quantum Laser III](/wiki/06-Items/Lasers.md#lasers) | D | 1 天 | 86,400 | 10 |
| [Helios Beam](/wiki/06-Items/Lasers.md#lasers) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Starfire-III](/wiki/06-Items/Lasers.md#lasers) | D | 1 天 | 86,400 | 10 |
| [Damage Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Damage Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | C | 10 小时 | 36,000 | 10 |
| [Crit Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Crit Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | C | 10 小时 | 36,000 | 10 |
| [Laser Damage Booster II](/wiki/06-Items/Boosters.md#active-boosters) | – | B | 3 小时 | 10,800 | – |
| [Shield Wall Booster II](/wiki/06-Items/Boosters.md#active-boosters) | – | B | 3 小时 | 10,800 | – |
| [Hull Plating Booster II](/wiki/06-Items/Boosters.md#active-boosters) | – | B | 3 小时 | 10,800 | – |
| [Master Drone](/wiki/06-Items/Drones.md#available-drones) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10 小时 | 36,000 | – |
| [Paragon](/wiki/02-Ships/Paragon.md) | – | B | 6 小时 | 21,600 | – |
| [Ironclad](/wiki/02-Ships/Ironclad.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 1 天 | 86,400 | 10 |
| [Storm](/wiki/02-Ships/Storm.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 1 天 | 86,400 | 10 |
| [Wraith](/wiki/02-Ships/Wraith.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 2 天 | 172,800 | 10 |
| [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | – | D | 1 天 | 86,400 | 10 |
| [N.I.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | – | B | 3 小时 | 10,800 | – |
| [N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | D | 1 天 | 86,400 | 10 |
| [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | – | A | 30 分钟 | 1,800 | – |
| [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | C | 10 小时 | 36,000 | – |
| [Extra Slots CPU III](/wiki/06-Items/Extras.md#extra-slots-cpus) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | D | 1 天 | 86,400 | 10 |
| [Base CPU I](/wiki/06-Items/Extras.md#base-cpus) | – | B | 3 小时 | 10,800 | – |
| [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | [Base CPU I](/wiki/06-Items/Extras.md#base-cpus), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10 小时 | 36,000 | – |
| [Jump CPU](/wiki/06-Items/Extras.md#jump-cpu) | [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | D | 1 天 | 86,400 | 10 |
| [Auto-Repair CPU](/wiki/06-Items/Extras.md#auto-repair-cpu) | – | B | 6 小时 | 21,600 | – |
| [Testudo Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10 小时 | 36,000 | 5 |
| [Bodkin Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Asterism Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 天 | 86,400 | 13 |
| [Asterism Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10 小时 | 36,000 | 5 |
| [Gemini Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | D | 2 天 | 172,800 | 20 |
| [Adamant Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10 小时 | 36,000 | 5 |
| [Ballista Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Bodkin Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 天 | 86,400 | 13 |
| [Stiletto Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Gemini Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 2 天 | 172,800 | 20 |
| [Rampart Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Sanctum Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 2 天 | 172,800 | 20 |
| [Sanctum Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Testudo Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 天 | 86,400 | 13 |
| [Shrike Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Centurion Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | C | 10 小时 | 36,000 | 5 |
| [Culler Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Shrike Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 天 | 86,400 | 13 |
| [Redoubt Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Adamant Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 天 | 86,400 | 13 |
| [Auger Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Gyre Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 天 | 86,400 | 13 |
| [Cordon Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Redoubt Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 天 | 86,400 | 13 |
| [Centurion Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10 小时 | 36,000 | 5 |
| [Gyre Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | D | 1 天 | 86,400 | 13 |
| [Damage Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | – | A | 30 分钟 | 1,800 | – |
| [Damage Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Damage Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | B | 3 小时 | 10,800 | – |
| [Crit Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | – | A | 30 分钟 | 1,800 | – |
| [Crit Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Crit Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | B | 3 小时 | 10,800 | – |
| [Penetration Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | – | A | 30 分钟 | 1,800 | – |
| [Penetration Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Penetration Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | B | 3 小时 | 10,800 | – |
| [Penetration Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Penetration Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | C | 10 小时 | 36,000 | 10 |
| [Hull Plating II](/wiki/06-Items/Hull-Plating.md#the-three-platings) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | D | 1 天 | 86,400 | 25 |
| [Hull Plating III](/wiki/06-Items/Hull-Plating.md#the-three-platings) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Hull Plating II](/wiki/06-Items/Hull-Plating.md#the-three-platings) | D | 2 天 | 172,800 | 40 |
| [Engine II](/wiki/06-Items/Propulsion.md#engines) | – | A | 30 分钟 | 1,800 | – |
| [Adaptive Core II](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | – | A | 30 分钟 | 1,800 | – |
| [Adaptive Core III](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | [Adaptive Core II](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | B | 3 小时 | 10,800 | – |
| [Energetic Wall II](/wiki/06-Items/Extras.md#energetic-wall) | – | B | 6 小时 | 21,600 | – |
| [P.E.T. Station I](/wiki/06-Items/Extras.md) | – | B | 3 小时 | 10,800 | – |
| [P.E.T. Station II](/wiki/06-Items/Extras.md) | [P.E.T. Station I](/wiki/06-Items/Extras.md) | C | 10 小时 | 36,000 | – |
| [P.E.T. Station III](/wiki/06-Items/Extras.md) | [P.E.T. Station II](/wiki/06-Items/Extras.md) | D | 1 天 | 86,400 | – |
| [Auto-Rocket CPU](/wiki/06-Items/Extras.md#auto-rocket-cpu) | – | C | 10 小时 | 36,000 | – |
| [Ultra Core](/wiki/06-Items/Lasers.md#laser-ammunition) | – | A | 30 分钟 | 1,800 | – |
| [Experimental Fusion Core](/wiki/06-Items/Lasers.md#laser-ammunition) | [Ultra Core](/wiki/06-Items/Lasers.md#laser-ammunition) | B | 4 小时 | 14,400 | – |
| [Siphon Battery II](/wiki/06-Items/Lasers.md#siphon-battery) | – | A | 1 小时 | 3,600 | – |
| [Antimatter Battery I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | [Siphon Battery II](/wiki/06-Items/Lasers.md#siphon-battery) | B | 3 小时 | 10,800 | – |
| [Antimatter Battery II](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | [Antimatter Battery I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | C | 8 小时 | 28,800 | – |
| [Dark Matter Ammo I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | – | A | 1 小时 | 3,600 | – |
| [Dark Matter Ammo II](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | [Dark Matter Ammo I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | B | 6 小时 | 21,600 | – |
| [Lancet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30 分钟 | 1,800 | – |
| [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3 小时 | 10,800 | – |
| [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30 分钟 | 1,800 | – |
| [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3 小时 | 10,800 | – |
| [Ember II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30 分钟 | 1,800 | – |
| [Ember III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Ember II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3 小时 | 10,800 | – |
| [Scatter II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30 分钟 | 1,800 | – |
| [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Scatter II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3 小时 | 10,800 | – |
| [Freeze Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4 小时 | 14,400 | – |
| [EMP Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4 小时 | 14,400 | – |
| [Shield Breaker](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 6 小时 | 21,600 | – |
| [Toxic Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4 小时 | 14,400 | – |
| [Marking Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4 小时 | 14,400 | – |
| [Cooldown Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | C | 8 小时 | 28,800 | – |
| [Gravitational N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | [N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | D | 1 天 | 86,400 | 10 |
| [Support Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 6 小时 | 21,600 | – |
| [Rocket Launcher II](/wiki/06-Items/Extras.md) | – | D | 2 天 | 172,800 | – |
| [Rocket Launcher III](/wiki/06-Items/Extras.md) | [Rocket Launcher II](/wiki/06-Items/Extras.md) | D | 4 天 | 345,600 | – |
| [Rocket Launcher IV](/wiki/06-Items/Extras.md) | [Rocket Launcher III](/wiki/06-Items/Extras.md) | D | 7 天 | 604,800 | – |
| [Rocket Launcher V](/wiki/06-Items/Extras.md) | [Rocket Launcher IV](/wiki/06-Items/Extras.md) | D | 10 天 | 864,000 | – |
| [Mine II](/wiki/06-Items/Extras.md#mine) | – | B | 3 小时 | 10,800 | – |
| [Mine III](/wiki/06-Items/Extras.md#mine) | [Mine II](/wiki/06-Items/Extras.md#mine) | B | 6 小时 | 21,600 | – |
| [Laser Optics I](/wiki/06-Items/Extras.md#laser-optics) | – | B | 3 小时 | 10,800 | – |
| [Laser Optics II](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics I](/wiki/06-Items/Extras.md#laser-optics) | B | 6 小时 | 21,600 | – |
| [Laser Optics III](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics II](/wiki/06-Items/Extras.md#laser-optics) | C | 10 小时 | 36,000 | – |
| [Laser Optics IV](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics III](/wiki/06-Items/Extras.md#laser-optics) | D | 16 小时 | 57,600 | – |
| [Laser Optics V](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics IV](/wiki/06-Items/Extras.md#laser-optics) | D | 1 天 | 86,400 | – |
| [Miyuki](/wiki/02-Ships/Miyuki.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 1 天 | 86,400 | 10 |
| [Miyuki II](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki](/wiki/02-Ships/Miyuki.md) | D | 1 天 | 86,400 | 10 |
| [Miyuki III](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki II](/wiki/02-Ships/Miyuki.md) | D | 1 天 | 86,400 | 10 |
| [Miyuki IV](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki III](/wiki/02-Ships/Miyuki.md) | D | 2 天 | 172,800 | 10 |
| [Miyuki V](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki IV](/wiki/02-Ships/Miyuki.md) | D | 2 天 | 172,800 | 10 |
| [Organic Scanner I](/wiki/06-Items/Extras.md) | – | A | 30 分钟 | 1,800 | – |
| [Organic Scanner II](/wiki/06-Items/Extras.md) | [Organic Scanner I](/wiki/06-Items/Extras.md) | B | 2 小时 | 7,200 | – |
| [Plating Bar](/wiki/03-Mechanics/Research.md) | – | D | 15 小时 | 20,000 | – |
| [Shield Block](/wiki/03-Mechanics/Research.md) | – | D | 15 小时 | 20,000 | – |
| [Absorber T](/wiki/03-Mechanics/Research.md) | – | D | 17 小时 | 22,400 | – |
| [Shield Pip](/wiki/03-Mechanics/Research.md) | – | B | 3 小时 | 4,000 | – |
| [Focus Lens](/wiki/03-Mechanics/Research.md) | – | D | 16 小时 | 21,600 | – |
| [Crit Coil](/wiki/03-Mechanics/Research.md) | – | D | 18 小时 | 24,000 | – |
| [Penetrator](/wiki/03-Mechanics/Research.md) | – | C | 10 小时 | 13,800 | – |
| [Drive Line](/wiki/03-Mechanics/Research.md) | – | C | 10 小时 | 13,800 | – |
| [Loop Engine](/wiki/03-Mechanics/Research.md) | – | D | 17 小时 | 22,400 | – |
| [Evasion Fin](/wiki/03-Mechanics/Research.md) | – | D | 11 小时 | 14,400 | – |
| [Flux Cell](/wiki/03-Mechanics/Research.md) | – | D | 15 小时 | 20,000 | – |
| [Mender](/wiki/03-Mechanics/Research.md) | – | D | 18 小时 | 24,000 | – |
| [Regen Coil](/wiki/03-Mechanics/Research.md) | – | C | 7 小时 | 8,800 | – |
| [Aura Bar](/wiki/03-Mechanics/Research.md) | – | D | 15 小时 | 20,000 | – |
| [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | – | D | 1 天 | 86,400 | 10 |
| [Void Plate](/wiki/06-Items/Resources.md#void-plate) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | D | 1 天 | 86,400 | 10 |
| [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core) | [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | D | 1 天 | 86,400 | 10 |
| [Abyssal Lance](/wiki/06-Items/Lasers.md#lasers) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Helios Beam](/wiki/06-Items/Lasers.md#lasers), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2 天 | 172,800 | 10 |
| [Damage Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Damage Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 天 | 86,400 | 10 |
| [Crit Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Crit Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 天 | 86,400 | 10 |
| [Penetration Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Penetration Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 天 | 86,400 | 10 |
| [Void Aegis Core](/wiki/06-Items/Shields.md#shield-cores) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Heavy Shield Core](/wiki/06-Items/Shields.md#shield-cores), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2 天 | 172,800 | 10 |
| [Capacity Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Capacity Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 天 | 86,400 | 10 |
| [Absorption Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | [Absorption Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells), [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 天 | 86,400 | 10 |
| [Hull Plating IV](/wiki/06-Items/Hull-Plating.md#the-three-platings) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Hull Plating III](/wiki/06-Items/Hull-Plating.md#the-three-platings), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2 天 | 172,800 | 10 |
| [Repair Drone V](/wiki/06-Items/Extras.md#repair-drones) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 天 | 86,400 | 10 |
| [Laser Optics VI](/wiki/06-Items/Extras.md#laser-optics) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Laser Optics V](/wiki/06-Items/Extras.md#laser-optics), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 3 天 | 259,200 | 10 |
| [Engine IV](/wiki/06-Items/Propulsion.md#engines) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Engine III](/wiki/06-Items/Propulsion.md#engines), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2 天 | 172,800 | 10 |
| [Impulse Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Impulse Thruster IV](/wiki/06-Items/Propulsion.md#thrusters), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 天 | 86,400 | 10 |
| [Momentum Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Momentum Thruster IV](/wiki/06-Items/Propulsion.md#thrusters), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 天 | 86,400 | 10 |
| [Adaptive Core IV](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Adaptive Core III](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 天 | 86,400 | 10 |
| [Abyssal Drone](/wiki/06-Items/Drones.md#available-drones) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Master Drone](/wiki/06-Items/Drones.md#available-drones), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 3 天 | 259,200 | 10 |
| [Rivet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10 小时 | 36,000 | 10 |
| [Lancet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10 小时 | 36,000 | 10 |
| [Ember IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Ember III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10 小时 | 36,000 | 10 |
| [Scatter IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10 小时 | 36,000 | 10 |

按研究时间划分的类别：

| 类别 | 研究时间 | 科技数 | 逐项研究合计 | 科研点 | Dark Matter |
| :--- | :--- | ---: | ---: | ---: | ---: |
| A | 30 分钟 至 1 小时 | 18 | 10 小时 | 36,000 | 0 |
| B | 2 小时 至 6 小时 | 39 | 6 天 1 小时 | 515,200 | 0 |
| C | 7 小时 至 10 小时 | 27 | 10 天 23 小时 | 886,000 | 135 |
| D | 11 小时 至 10 天 | 63 | 93 天 5 小时 | 7,696,800 | 559 |
| 全部 |  | 147 | 110 天 15 小时 | 9,134,000 | 694 |

逐项依次研究，整棵科技树共需 110 天 15 小时。若全程开着加速，需要 55 天 7 小时 30 分钟，即 56 次加速和 280,000 Thulium；消耗的科研点相同。

<!-- research-technologies:end -->

## CPU {#the-cpus}

新的 CPU 也在这里研究，然后在装配站制造。同样的表格和说明也在[附加装置](/wiki/06-Items/Extras.md#research-cpus)页面上。

<!-- research-cpus:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| CPU | 研究时间 | 需先研究 | 制造所需 Thulium | 制造时间 |
| :--- | :--- | :--- | ---: | ---: |
| [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | 30 分钟 | – | 12,000 | 5 分钟 |
| [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | 10 小时 | [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | 30,000 | 10 分钟 |
| [Extra Slots CPU III](/wiki/06-Items/Extras.md#extra-slots-cpus) | 1 天 | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | 75,000 | 15 分钟 |
| [Base CPU I](/wiki/06-Items/Extras.md#base-cpus) | 3 小时 | – | 8,000 | 5 分钟 |
| [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | 10 小时 | [Base CPU I](/wiki/06-Items/Extras.md#base-cpus), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | 20,000 | 10 分钟 |
| [Jump CPU](/wiki/06-Items/Extras.md#jump-cpu) | 1 天 | [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | 40,000 | 15 分钟 |
| [Auto-Repair CPU](/wiki/06-Items/Extras.md#auto-repair-cpu) | 6 小时 | – | 15,000 | 10 分钟 |
| [Energetic Wall II](/wiki/06-Items/Extras.md#energetic-wall) | 6 小时 | – | 600 | 2 分钟 |
| [Auto-Rocket CPU](/wiki/06-Items/Extras.md#auto-rocket-cpu) | 10 小时 | – | 20,000 | 15 分钟 |
| [Mine II](/wiki/06-Items/Extras.md#mine) | 3 小时 | – | 200 | 2 分钟 |
| [Mine III](/wiki/06-Items/Extras.md#mine) | 6 小时 | [Mine II](/wiki/06-Items/Extras.md#mine) | 400 | 5 分钟 |
| [Organic Scanner I](/wiki/06-Items/Extras.md) | 30 分钟 | – | 10,000 | 10 分钟 |
| [Organic Scanner II](/wiki/06-Items/Extras.md) | 2 小时 | [Organic Scanner I](/wiki/06-Items/Extras.md) | 20,000 | 15 分钟 |

它们都不在商店出售：先研究科技，再在装配站制造 CPU。将指针悬停在物品树中的 CPU 上，可查看装配站制造它需要什么。

### Extra Slots CPUs

- **作用。** Extra Slots CPU I、II、III 分别为每艘舰船增加 3、5、7 个附加槽位：本来有 3 个的舰船总共是 6、8、10 个，本来有 2 个的舰船总共是 5、7、9 个。更高级的 CPU 会取代前一级：II 不会叠加在 I 之上。
- **安装，而非携带。** Extra Slots CPU 不是物品：你在装配站领取后，它会自动安装到你的 Skylab，对两套配置下的每艘舰船都生效，并且不占用槽位。重置之后它仍然保留。
- **按顺序。** 请依次制造：I 安装后才能制造 II，II 安装后才能制造 III；在此之前，装配站会告诉你应先安装哪一个。三个总共需要 117,000 Thulium：12,000、30,000 和 75,000。

### Jump CPU

- **作用。** 把你的舰船跳跃到你所在世界的任意企业星区，无论是你自己企业的还是其他企业的，包括它们的主星区（`M`、`T` 和 `G`，星区 1 到 4），每次跳跃需要 **500 Thulium**。使用次数没有上限：你只需支付 Thulium。它永远不会通向危险星区（`DS`）或中立星区（`N`）。
- **跳跃。** 按下 JMP 槽位，在星系地图上选择星区并确认，舰船充能 5 秒，然后抵达该星区的一座星门，并像经过任何星门跳跃后一样受到保护。你抵达后，CPU 冷却 30 秒。
- **战斗中不可用。** 开火或被击中后 10 秒内无法启动，充能期间开火或被击中会取消跳跃；这时不会扣费。隐形时不能跳跃。
- **不能从中立星区出发：** 身处中立星区或没有企业的飞行员无法使用。
- 只要你不在战斗中，就可以从危险星区离开。

### Base CPUs

- **作用。** 把你的舰船传送到你所属企业的基地，落在空间站周围的安全区内（`M-1`、`T-1` 或 `G-1`，设有 Mission Control 的星区），不需要 Thulium。你从快捷栏的 BSE 槽位启动它们。
- **战斗中不可用。** 充能 10 秒，两者相同。开火或被击中后 10 秒内、隐形时、或已经在基地的安全区内时都无法启动，充能期间开火或被击中会取消它。

| CPU | 使用次数 | 冷却 |
| :--- | ---: | ---: |
| [Base CPU I](/wiki/06-Items/Extras.md#base-cpus) | 10 | 10 分钟 |
| [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | 25 | 5 分钟 |

- **用完即止，不会重新充能。** 每次使用会消耗该 CPU 的一次使用次数，次数用完的 CPU 就消失了：请制造新的。两个都装备时，更好的那个（II）先被使用。

### Auto-Repair CPU

- **作用。** 只要你本可以手动放出附加槽位里装备的 Repair Drone，它就会自动放出：船体没有满、无人机还没放出，并且距上次被击中已过 10 秒。无需设置任何船体比例。
- 它占用一个自己的附加槽位，如果同一配置的附加槽位里没有 Repair Drone，它什么也不做。它从不放出技能槽位里的 Repair Drone（那是 Emergency Repair 按钮）。
- **如果你手动停下无人机，**CPU 就不再理会它，直到你的船体重新满血，或你自己再次放出无人机。

### Auto-Rocket CPU

- **作用。** 开启期间，当你处于战斗中（你的激光瞄准外星人、敌方飞行员或小行星）时，只要按下“发射火箭”键本可以发射，它就会自动向该目标发射你上一次发射的当前火箭：火箭的计时已就绪，且你还剩一枚。服务器会像检查你的发射一样检查每一次发射。它对小行星和对飞船一样会消耗火箭，所以只采矿时请把它关闭。
- **开关。** 装备在附加装置槽位中，按下它的 ARL 槽位即可开启或关闭。默认关闭，并保持你上次的设置，重新登录后也一样。槽位会显示开启或关闭，CPU 发射时会亮起。
- **它从不做的事。** 它从不自己选目标，不在安全区内或隐形时发射，也从不发射 N.U.K.E. 或 N.I.K.E.。你自己发射的火箭总是有效。如果 3 分钟内没有按键、点击或移动鼠标，它会等你有所操作。
- **火箭用完。** 它只会提醒你一次，等你有了更多火箭就会重新发射。


<!-- research-cpus:end -->
