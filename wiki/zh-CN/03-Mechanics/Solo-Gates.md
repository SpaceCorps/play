<!-- wiki-i18n source: 74bb4fdfd85c5479 -->
<!-- wiki-i18n title: 单人星门 -->
# 单人星门 {#solo-gates}

<!-- wiki-search: solo gates; solo gate; gate; gates; galaxy gates; rift; rifts; alpha rift; beta breach; gamma foundry; delta siege; omega vault; chrono gate; chrono-gate; materializer; energy materializer; scan; spin; gate part; gate parts; guarantee; pity; consolation; wave; waves; nuke wave; skip; boss; lives; resume; abandon; speedrun; no death; challenge; achievement; thulium cap; davidski's nightmare; nightmare; evil davidski; angry davidski; evil ships; golden ships; 单人星门; 星门; 星系之门; 部件; 星门部件; 能量具现器; 扫描; 保底; 波次; 生命; 继续; 放弃; 无死亡; 挑战; 成就; Thulium 上限; evil 飞船; 金色飞船; 暴怒的 davidski -->

**单人星门**是星系之门中由你独自飞入的五座星门：**Alpha Rift**、**Beta Breach**、**Gamma Foundry**、**Delta Siege** 和 **Omega Vault**。每一座都是一个空旷的专属竞技场，外星人的波次一波接一波地向你袭来，最后有一个 Boss 在等着。**Davidski's Nightmare** 是与这五座星门分开的第六座星门：它的波次不是外星人，而是**Evil 飞船**，即游戏中向你飞来的飞船，它也是建造起来最贵的星门。你用星门的**部件**建造它，部件通过用 Thulium 扫描能量具现器来寻找，通关会发放信用点、Thulium、经验值、荣誉、矿石、装甲板和弹药。

单人星门不是[战队地下城](/wiki/03-Mechanics/Dungeons.md)。地下城是战队为一个小队开启的迷宫，尽头有一名战争领主；单人星门是只有你一个人的竞技场，其他人无法与你一同进入。两者的规则、报酬和限制各自独立。星系之门页面里还有 **Chrono-Gate**，它不是用来飞入的地方，而是为重置打开你的[运输储藏库](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-)的星门：它的部件用同样的扫描来寻找。

## 概览 {#at-a-glance}

<!-- solo-glance:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

- **星门**：7：Chrono-Gate 和 6 座单人星门，Alpha Rift, Beta Breach, Gamma Foundry, Delta Siege, Omega Vault 和 Davidski's Nightmare
- **扫描**：每次扫描 100 Thulium，一次最多 1, 5, 10, 100或1,000 次扫描
- **部件几率**：每次扫描 13%，无论扫描哪个类别。部件属于该类别的某一座星门，各座星门几率均等：Chrono-Gate 独占全部，Alpha Rift, Beta Breach 和 Gamma Foundry 各得 4.33%，Delta Siege 和 Omega Vault 各得 6.5%。Chrono-Gate 完成后，它的类别中没有可扫描的东西了
- **保底**：连续 24 次扫描没有部件后，几率会随每次扫描上升，在 47 次之后，下一次扫描必定找到一个。任何一座星门的部件都会让计数重新开始
- **生命**：每次尝试 3；每次死亡损失一条
- **倒计时**：每一波之前 5 秒，第一波和 Boss 那一波也一样。一波没有计时器，一局也没有
- **竞技场**：8,000 × 6,000 单位的开阔空间，没有岩石，里面只有你一个人。一个世界有 16 个这样的空间，全部被占用时你无法进入
- **同时存活的外星人**：同一时间一波最多有 60 个存活，可选波次为 250 个。其余的等待空位
- **Boss**：Boss 在切换阶段时 3 秒 内无法被伤害
- **Thulium 上限**：星门返还的数额不超过你在扫描上花费的 Thulium 的 50%。其余部分会被截断，结果会告诉你截断了多少

<!-- solo-glance:end -->

## 寻找星门部件 {#finding-gate-parts}

打开**星系之门**页面，扫描能量具现器。每次扫描用 Thulium 支付，至多找到一个部件。先选一个**类别**：**Chrono-Gate**、**Alpha–Gamma**（Alpha Rift、Beta Breach 和 Gamma Foundry）、**Delta–Omega**（Delta Siege 和 Omega Vault）或自成一类的 **Davidski's Nightmare**。每个类别找到部件的几率相同，部件属于所选类别中的某一座星门，各座星门几率均等。建造一座星门需要它的一定数量的部件，部件在你使用之前一直属于你。没有找到部件的扫描不会白费：它会发放一份奖品（[见下](#a-spin-without-a-part)）。每次扫描都要付费。Chrono-Gate 完成后，它的选项会被锁定，因为其中已没有可找的东西，另外两个类别保持自己的几率，所以单人星门的部件无论有没有它，花费都一样。

表格给出每座星门所需的部件数，以及扫描该星门所在类别时**含保底**的平均花费（一次扫描就是一次抽奖，所以运气好的飞行员花得少，运气差的花得多，最多到保底所允许的最长连续扫描次数）。

<!-- solo-parts:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| 星门 | 完成所需部件 | 每次扫描的部件几率 | 平均扫描次数 | 平均 Thulium |
| :--- | ---: | ---: | ---: | ---: |
| **Chrono-Gate** | 13 | 13% | 99 | 9,851 |
| **Alpha Rift** | 14 | 4.33% | 318 | 31,825 |
| **Beta Breach** | 33 | 4.33% | 750 | 75,016 |
| **Gamma Foundry** | 68 | 4.33% | 1,546 | 154,579 |
| **Delta Siege** | 96 | 6.5% | 1,455 | 145,486 |
| **Omega Vault** | 119 | 6.5% | 1,803 | 180,343 |
| **Davidski's Nightmare** | 238 | 13% | 1,803 | 180,343 |

<!-- solo-parts:end -->

Chrono-Gate 的部件会在重置时归零，你每个赛季都要重新找。**单人星门的部件会保留**，保底的计数以及你在扫描上的花费和星门返还金额的记录也会保留；重置不会带走其中任何一项（[星门与重置](#gates-and-the-wipe)）。

### 没有部件的扫描 {#a-spin-without-a-part}

大多数扫描找不到部件。每一次都会发放一份奖品，按下面的几率抽取：第二档倍率或更高的激光弹药、第二档或第三档的火箭堆，以及偶尔出现的[特殊物品](/wiki/06-Items/Special-Items.md)或[容器](/wiki/06-Items/Containers.md)。无法发放的奖品（比如特殊物品或容器被关闭）会在同一次抽取中变成一堆弹药或火箭，所以一次扫描绝不会比它的表格少发。奖品的价值明显低于一次扫描的花费：星门是 Thulium 的消耗口。

<!-- solo-prizes:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| 奖励 | 每次扫描的几率 |
| :--- | ---: |
| 一个容器：Chroma Archive | 0.01% |
| 一件特殊物品：Magic Hammer | 0.2% |
| 一件特殊物品：Schematics | 0.2% |
| 一件特殊物品：Philosopher's Stone | 0.2% |
| 一件特殊物品：Forger's Seal | 0.2% |
| 一件特殊物品：Workforce Contract | 0.2% |
| 一件特殊物品：Tinkerer's Badge | 0.1% |
| 激光弹药：Advanced Plasma ×75 | 12.88% |
| 激光弹药：Antimatter Battery I ×62 | 8.59% |
| 激光弹药：Ultra Core ×40 | 8.59% |
| 激光弹药：Antimatter Battery II ×29 | 4.29% |
| 激光弹药：Dark Matter Ammo I ×31 | 4.29% |
| 激光弹药：Experimental Fusion Core ×17 | 2.15% |
| 激光弹药：Dark Matter Ammo II ×17 | 2.15% |
| 火箭：Lancet II ×4 | 8.59% |
| 火箭：Rivet II ×4 | 8.59% |
| 火箭：Ember II ×4 | 8.59% |
| 火箭：Scatter II ×4 | 8.59% |
| 火箭：Lancet III ×1 | 2.15% |
| 火箭：Rivet III ×1 | 2.15% |
| 火箭：Ember III ×1 | 2.15% |
| 火箭：Scatter III ×1 | 2.15% |

<!-- solo-prizes:end -->

## 进入 {#going-in}

你在星系之门页面**建造**星门，再通过它的传送门**跃迁进入**。建造可以在空间站里进行，飞船停靠即可，飞行中也可以：点击工具栏里的星门按钮打开**星系之门窗口**，就能像在页面上一样扫描、建造星门并选择目的地。需要：

- 星门的部件：它们在**你建造时一次性**扣除，被拒绝的建造不会扣除任何东西；
- 这座星门还没有建好：所有星门可以同时建好，每座各有一个传送门，你一次只玩一座；已建好的星门要先通过它的传送门进入或放弃，才能再次建造；
- 你在主服务器上（星门只在主服务器上建造：在区域服务器上你要先返回基地）。

建好的星门以一个以它命名的传送门的形式立在你的**主星区**（`M-1`、`T-1` 或 `G-1`，取决于你的企业），星系之门页面会告诉你它在哪里。**点击开始游戏，飞到传送门并跃迁**，和穿过任何传送门一样。进入时你的世界里必须有空闲的裂隙：每个世界有一定数量的裂隙，全部被占用时你需要等待。你只会看到**自己的**星门：同一星区内其他飞行员星门的传送门不会显示给你。你可以让**五座星门同时建好**，每座都有自己的传送门，你一次只玩一座：**你在竞技场内时，你的传送门一个也不会立着**，出来之后它们会回来。

**在区域服务器上（Singapore、US East）。**建好的星门在那里同样可以游玩。你的星门的传送门在区域服务器上和在主服务器上一样立在你的主星区，你到达时会收到提示。**跃迁穿过它，你会进入那台服务器的一个竞技场**，延迟是那台服务器的，而不是主服务器的。区域服务器每个世界只有**两个竞技场**，主服务器则多得多：两个都被占用时你需要等待，就像在主服务器上等待空闲的裂隙一样。保管你的一局、你的零件和你的报酬的，仍然只有主服务器一处：主服务器数完这一局后，报酬才会进入你的钱包，通常在结束后几秒，**飞行窗口里的钱包会在你停靠时同步**。上一局数完之后，你才能进入下一局。你留在竞技场里的一局可以通过传送门再次进入；想放弃它，就在竞技场里或在基地放弃。如果区域服务器的竞技场被关闭，它的传送门会改为把你送回主服务器，你在那里按上文所述进入你的星门。区域服务器上还有哪些内容可用，请见[服务器](/wiki/03-Mechanics/Servers.md)。

你独自降落在一个空旷竞技场的中央。里面没有人能攻击你，Jump CPU 和 Base CPU 也无法使用。

## 一局如何进行 {#how-a-run-goes}

1. **每一波之前都有倒计时**，第一波和 Boss 那一波也一样。一波没有计时器，一局也没有：需要多久就多久。
2. **一波**会出现在你周围的圆环上，并以星门的节奏向你飞来。同一时间只有一定数量存活，其余的等待空位。它的最后一个外星人死亡时结束。
3. **你的进度会在每一波之后保存。**如果你离开，正在进行的一波会在你回来时整波重新开始。
4. **可选波次**是一大波 Seeker，Delta Siege 和 Omega Vault 各有一个。倒计时期间你可以跳过它：跳过后算作已完成，**不发放任何东西**。如果你打这一波，它的击杀与任何一波的击杀一样发放。
5. **最后一波是 Boss。**它随着船体下降而切换阶段，并且每次切换时有片刻无法被伤害。Boss 死亡后这一局即通关，奖励立即发放。

**生命。**一次死亡损失一条生命，并和其他死亡一样把你送回基地；这一局会等你，计时不会走。只要这一局开启而你在竞技场之外，**你每座已建星门的传送门都立在你的主星区**，通过其中任何一个跃迁会像**继续**一样带着你剩下的生命回到保存的那一波，并且不需要新的部件。你的最后一条生命用完时，这次尝试结束，但这一局会停在最后通过的那一波保持开启，重新进入会补满你的生命。**离开**、下线或切换世界会暂停这一局，且不损失生命。服务器重启也会让你的这一局保持开启。**放弃**会放弃这一局：它的部件作废，你已击杀的外星人按当前情况发放。**继续**只能从飞行中的舰船使用：死亡之后，结果界面上的继续按钮会等待，并附一行说明原因，直到你重生。重生的舰船以受限的船体返回，所以当你的船体低于一半时，结果界面会提醒你；**继续**仍会让你以当前状态返回。你基地的维修舰会在其光环范围内为你修复。

每个世界面对的都是同一座星门：外星人的强度和报酬不取决于你所在的世界。

### 波次 {#the-waves}

外星人就是游戏里的那些（Seeker、Phantasm、Bulwark、Goombah 和 Crystalys），由星门调得更硬或更软。**Davidski's Nightmare** 的波次则是 **Evil 飞船**：飞行员能驾驶的每种船体各一艘，涂装与 Dormant 虫群相同。小型船体先来，每一波都会带来更多、更大的飞船，直到 Boss 之前的最后一波。Evil 飞船带着飞行员飞船所带的东西：激光、每隔几秒向你发射一枚的**火箭**，以及在没有东西击中它时修复其船体的**维修无人机**，所以你放着不管的飞船会自己恢复。预计时间是星门为处于激光技术起始等级的飞行员设计的耗时（[飞行员专长](/wiki/03-Mechanics/Pilot-Skills.md)）；把激光技术升上去的飞行员会更快完成。

有些波次会带来一支**虫群**：游戏中的 Boss NPC（Boss Seeker、Boss Phantasm、Boss Goombah 或 Boss Crystalys）带着它的护卫，作为一个整体发起攻击。虫群的每艘飞船都属于它所在的波次，最后一艘被击毁时这一波才结束。它们的报酬和该波次的其他飞船一样，数值见[外星人表](#the-aliens)。**Boss NPC 会像在游戏的星区里一样掉落战利品**：矿石、装甲板、弹药和火箭（每个会掉落什么，见[虫群的页面](/wiki/05-Swarms/Swarms.md)）。星门里没有需要拾取的箱子：战利品随奖励一起直接进入你的背包，并且和奖励一样每局只有一次。它的护卫无论在星门还是在星区都不掉落任何东西，既不会为 Boss 治疗，也不会再回来。下面的表格说明了每个星门的哪些波次会带来虫群。

<!-- solo-waves:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| 星门 | 波次数（含 Boss 那一波） | 各波中的外星人 | Boss NPC 与虫群 | Boss | 预计时间 |
| :--- | ---: | :--- | :--- | :--- | :--- |
| **Alpha Rift** | 10 | 44 Seeker, 140 Phantasm | 第 5 波：1 Seeker Swarm, 1 Phantasm Swarm | Enhanced Phantasm | 10 到 15 分钟 |
| **Beta Breach** | 14 | 64 Seeker, 158 Phantasm, 80 Bulwark, 20 Goombah | 第 4 波：2 Seeker Swarm; 第 9 波：1 Phantasm Swarm | Enhanced Bulwark | 15 到 25 分钟 |
| **Gamma Foundry** | 18 | 78 Phantasm, 117 Bulwark, 91 Goombah, 8 Crystalys | 第 4 波：1 Phantasm Swarm; 第 9 波：1 Goombah Swarm; 第 14 波：1 Goombah Swarm | Elite Crystalys | 25 到 35 分钟 |
| **Delta Siege** | 22 | 250 Seeker, 200 Phantasm, 141 Bulwark, 130 Goombah, 12 Crystalys | 第 5 波：2 Phantasm Swarm; 第 10 波：2 Goombah Swarm; 第 15 波：1 Goombah Swarm; 第 20 波：1 Crystalys Swarm | Siege Construct | 35 到 45 分钟 |
| **Omega Vault** | 26 | 250 Seeker, 236 Phantasm, 170 Bulwark, 174 Goombah, 25 Crystalys | 第 6 波：1 Goombah Swarm; 第 11 波：2 Goombah Swarm; 第 16 波：1 Crystalys Swarm; 第 22 波：1 Phantasm Swarm | Omega Guardian | 50 到 60 分钟 |
| **Davidski's Nightmare** | 13 | 50 Evil Protos, 66 Evil Kitefin, 31 Evil Ostirion, 19 Evil Nomad, 22 Evil Paragon, 7 Evil Storm, 8 Evil Wraith, 2 Evil Ironclad |  | Evil Davidski | 45 到 60 分钟 |

- **Delta Siege**：第 18 波（250 Seeker）是可选的：倒计时期间你可以跳过它，它不发放任何东西
- **Omega Vault**：第 17 波（250 Seeker）是可选的：倒计时期间你可以跳过它，它不发放任何东西; 第 22 到 24 波是精英波，船体、护盾和伤害为 ×1.5

<!-- solo-waves:end -->

### Boss {#the-bosses}

Boss 是放大了的外星人飞船，有自己的船体、护盾和齐射，星门或世界的任何设置都不会改变它们。当 Boss 的船体降到表格中的数值时，一个阶段开始：它的护盾可能被重新设定，它的齐射或全部伤害会改变，并且它可能发动一个招式。每个招式都会预告：一个圆圈、一个圆环或你飞船上的标记会在落下前片刻显示。Boss 召唤的外星人不发放也不掉落任何东西。已经开始的招式在 Boss 切换阶段时不会被取消，会按预告落下。圆圈、圆环或陨石即使在隐形期间或 EMP 窗口期内也会命中你，而且命中会使隐形结束；只有重生保护能让你免受伤害。

**Evil Davidski** 是 Davidski's Nightmare 的 Boss，驾驶 Davidski 自己那艘颜色更深的金色 Ironclad。他发射 Dormant Lance，这是会在很远的距离上追着你的制导火箭，并用陨石、一个圆环和他召唤的 Evil 飞船作战。船体降到三分之一时他会变成**暴怒的 DAVIDSKI**：他的主题曲响起，伤害更高，**游戏中每种飞船的一艘金色飞船**会出现在他周围。只要有任何一艘金色飞船存活，他就完全无法受到伤害：你的激光和火箭无法锁定他，你做的任何事都碰不到他的船体或护盾，所以要先杀出一条路穿过它们。最后一艘倒下后，保护就永久消失。每一波开始时他都会在自己的窗口里嘲讽你。击杀他算作一次击杀 Davidski，适用于需要击杀他的任务，在星门里和在危险星区一样。未更新的游戏不会显示这座星门。

<!-- solo-bosses:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Boss | 星门 | 船体 | 护盾 | 激光齐射 |
| :--- | :--- | ---: | ---: | ---: |
| **Enhanced Phantasm** | Alpha Rift | {{guide:vitals.hull@Enhanced Phantasm}} | {{guide:vitals.shield@Enhanced Phantasm}} | {{guide:vitals.dps*0.9007633587786259~1.099236641221374@Enhanced Phantasm}} |
| **Enhanced Bulwark** | Beta Breach | {{guide:vitals.hull@Enhanced Bulwark}} | {{guide:vitals.shield@Enhanced Bulwark}} | {{guide:vitals.dps*0.9019607843137255~1.0980392156862746@Enhanced Bulwark}} |
| **Elite Crystalys** | Gamma Foundry | {{guide:vitals.hull@Elite Crystalys}} | {{guide:vitals.shield@Elite Crystalys}} | {{guide:vitals.dps*0.896551724137931~1.103448275862069@Elite Crystalys}} |
| **Siege Construct** | Delta Siege | {{guide:vitals.hull@Siege Construct}} | {{guide:vitals.shield@Siege Construct}} | {{guide:vitals.dps*0.8974358974358975~1.1025641025641026@Siege Construct}} |
| **Omega Guardian** | Omega Vault | {{guide:vitals.hull@Omega Guardian}} | {{guide:vitals.shield@Omega Guardian}} | {{guide:vitals.dps*0.896551724137931~1.103448275862069@Omega Guardian}} |
| **Evil Davidski** | Davidski's Nightmare | {{guide:vitals.hull@Evil Davidski}} | {{guide:vitals.shield@Evil Davidski}} | {{guide:vitals.dps*0.896551724137931~1.103448275862069@Evil Davidski}} |

| Boss | 阶段 | 剩余船体 | 它会做什么 |
| :--- | :--- | :--- | :--- |
| **Enhanced Phantasm** | Enhanced Phantasm | 100% 到 66% | 它只开火。 |
|  | Reinforced | 66% 到 33% | 它的护盾被设为 Boss 自身护盾的 ×1。每 10 分钟 召唤 4 个 Phantasm，最多同时存活 4 个；它们不发放也不掉落任何东西。 |
|  | Second attack | 33% 到 0% | 它的齐射为 ×1.3。每 30 秒，一次 {{guide:behaviour.ability:phases.ringBlast@Enhanced Phantasm}} 的爆炸会击中 Boss 周围 500 单位内的一切；圆环在落下前 2 秒 显示。 |
| **Enhanced Bulwark** | Shielded | 100% 到 66% | 它的护盾被设为 Boss 自身护盾的 ×4。 |
|  | Rocket barrage | 66% 到 33% | 它向你发射 4 枚 Dormant Lance 火箭，每枚 {{guide:behaviour.ability:phases.rocketBarrage@Enhanced Bulwark}}，每隔 0.5 秒 一枚，每 30 秒 一轮齐射。 |
|  | Second attack | 33% 到 0% | 它的齐射为 ×1.3。每 10 分钟 召唤 4 个 Phantasm，最多同时存活 4 个；它们不发放也不掉落任何东西。 |
| **Elite Crystalys** | Elite | 100% 到 66% | 它只开火。 |
|  | Renewed shield | 66% 到 33% | 它的护盾被设为 Boss 自身护盾的 ×1。 |
|  | Reinforced | 33% 到 0% | 它的护盾被设为 Boss 自身护盾的 ×2。每 10 分钟 召唤 10 个 Goombah，最多同时存活 10 个；它们不发放也不掉落任何东西。 |
| **Siege Construct** | Siege Construct | 100% 到 66% | 每 1 分钟 降下 3 轮、每轮 8 颗的陨石，每颗对落点 420 单位内的一切造成 {{guide:behaviour.ability:phases.meteors@Siege Construct}}，其中 50% 瞄准你；每个圆圈在落下前 3 秒 显示。 |
|  | Rocket barrage | 66% 到 33% | 每 1 分钟 降下 3 轮、每轮 8 颗的陨石，每颗对落点 420 单位内的一切造成 {{guide:behaviour.ability:phases.meteors2@Siege Construct}}，其中 50% 瞄准你；每个圆圈在落下前 3 秒 显示。它向你发射 6 枚 Dormant Lance 火箭，每枚 {{guide:behaviour.ability:phases.rocketBarrage@Siege Construct}}，每隔 0.5 秒 一枚，每 1 分钟 一轮齐射。 |
|  | Frenzy | 33% 到 0% | 每 30 秒 降下 3 轮、每轮 8 颗的陨石，每颗对落点 420 单位内的一切造成 {{guide:behaviour.ability:phases.meteors3@Siege Construct}}，其中 50% 瞄准你；每个圆圈在落下前 3 秒 显示。它向你发射 6 枚 Dormant Lance 火箭，每枚 {{guide:behaviour.ability:phases.rocketBarrage2@Siege Construct}}，每隔 0.5 秒 一枚，每 30 秒 一轮齐射。 |
| **Omega Guardian** | Shield Fortress | 100% 到 66% | 它的护盾被设为 Boss 自身护盾的 ×1.5。每 40 秒 召唤 6 个 Bulwark，最多同时存活 12 个；它们不发放也不掉落任何东西。 |
|  | Swarm Protocol | 66% 到 33% | 每 25 秒 召唤 12 个 Phantasm，最多同时存活 24 个；它们不发放也不掉落任何东西。每 30 秒，一次 {{guide:behaviour.ability:phases.ringBlast@Omega Guardian}} 的爆炸会击中 Boss 周围 700 单位内的一切；圆环在落下前 2 秒 显示。 |
|  | Overload | 33% 到 0% | 它的护盾被设为 Boss 自身护盾的 ×0.1。它的全部伤害为 ×2.5。在该阶段持续 2 分钟 之后，它的全部伤害再 ×2。每 25 秒，一次 {{guide:behaviour.ability:phases.ringBlast2@Omega Guardian}} 的爆炸会击中 Boss 周围 700 单位内的一切；圆环在落下前 2 秒 显示。 |
| **Evil Davidski** | Evil Davidski | 100% 到 66% | 它只开火。 |
|  | Davidski attacks | 66% 到 33% | 它向你发射 6 枚 Dormant Lance 火箭，每枚 {{guide:behaviour.ability:phases.rocketBarrage@Evil Davidski}}，每隔 0.5 秒 一枚，每 30 秒 一轮齐射。每 1 分钟 降下 2 轮、每轮 8 颗的陨石，每颗对落点 400 单位内的一切造成 {{guide:behaviour.ability:phases.meteors@Evil Davidski}}，其中 50% 瞄准你；每个圆圈在落下前 3 秒 显示。每 40 秒 召唤 5 个 Evil Protos，最多同时存活 10 个；它们不发放也不掉落任何东西。 |
|  | Angry | 33% 到 0% | 它的护盾被设为 Boss 自身护盾的 ×0.5。它的全部伤害为 ×1.5。在该阶段持续 8 分钟 之后，它的全部伤害再 ×2。它向你发射 6 枚 Dormant Lance 火箭，每枚 {{guide:behaviour.ability:phases.rocketBarrage2@Evil Davidski}}，每隔 0.4 秒 一枚，每 30 秒 一轮齐射。每 1 分钟 降下 3 轮、每轮 8 颗的陨石，每颗对落点 420 单位内的一切造成 {{guide:behaviour.ability:phases.meteors2@Evil Davidski}}，其中 50% 瞄准你；每个圆圈在落下前 3 秒 显示。每 45 秒，一次 {{guide:behaviour.ability:phases.ringBlast@Evil Davidski}} 的爆炸会击中 Boss 周围 700 单位内的一切；圆环在落下前 2 秒 显示。每 40 秒 召唤 3 个 Evil Kitefin，最多同时存活 6 个；它们不发放也不掉落任何东西。 |

<!-- solo-bosses:end -->

## 通关发放什么 {#what-a-clear-pays}

通关会在 Boss 死亡的那一刻**一次性**发放它的表格：信用点、Thulium、经验值和荣誉、矿石、装甲板和 Power Core，以及弹药。经验值和荣誉会像地下城的一样计入你的 PvE 排名积分。

<!-- solo-pay:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| 星门 | 信用点 | Thulium | 经验值 | 荣誉 |
| :--- | ---: | ---: | ---: | ---: |
| **Alpha Rift** | 450,000 | 5,000 | 70,000 | 1,000 |
| **Beta Breach** | 1,500,000 | 12,000 | 180,000 | 2,500 |
| **Gamma Foundry** | 4,000,000 | 25,000 | 400,000 | 5,500 |
| **Delta Siege** | 8,000,000 | 40,000 | 800,000 | 10,000 |
| **Omega Vault** | 15,000,000 | 60,000 | 1,500,000 | 20,000 |
| **Davidski's Nightmare** | 15,000,000 | 60,000 | 1,500,000 | 20,000 |

- **Alpha Rift**：Ship Fragment ×300, Nyxite ×300, Daraxium ×400, Echo Shard ×4, Lattice Shard ×6；弹药：Advanced Plasma ×15,000, Ultra Core ×3,750, Experimental Fusion Core ×15,000
- **Beta Breach**：Ship Fragment ×700, Nyxite ×750, Daraxium ×800, Cataclysite ×400, Quorvium ×100, Echo Shard ×9, Lattice Shard ×13；弹药：Advanced Plasma ×37,500, Ultra Core ×15,000, Experimental Fusion Core ×22,500
- **Gamma Foundry**：Ship Fragment ×1,150, Nyxite ×1,000, Cataclysite ×900, Quorvium ×400, Power Core ×15, Echo Shard ×18, Lattice Shard ×27；弹药：Advanced Plasma ×22,500, Ultra Core ×45,000, Experimental Fusion Core ×37,500
- **Delta Siege**：Ship Fragment ×2,000, Nyxite ×1,750, Cataclysite ×1,500, Quorvium ×1,000, Reinforced Hull Plate ×70, Power Core ×40, Ancient Control Unit ×3, Echo Shard ×29, Lattice Shard ×44；弹药：Advanced Plasma ×30,000, Ultra Core ×67,500, Experimental Fusion Core ×56,250
- **Omega Vault**：Ship Fragment ×3,250, Nyxite ×2,750, Cataclysite ×2,250, Quorvium ×1,600, Reinforced Hull Plate ×150, Power Core ×80, Ancient Control Unit ×10, Echo Shard ×34, Lattice Shard ×54；弹药：Advanced Plasma ×37,500, Ultra Core ×75,000, Experimental Fusion Core ×75,000
- **Davidski's Nightmare**：Ship Fragment ×3,250, Nyxite ×2,750, Cataclysite ×2,250, Quorvium ×1,600, Reinforced Hull Plate ×150, Power Core ×80, Ancient Control Unit ×10, Echo Shard ×34, Lattice Shard ×54；弹药：Advanced Plasma ×37,500, Ultra Core ×75,000, Experimental Fusion Core ×75,000
- **Heartshard**：本赛季每个星门首次通关获得1个，之后每次通关有5%的几率再获得1个。

<!-- solo-pay:end -->

**Thulium 会被截断到一个上限。**星门返还的数额不得超过你在扫描上花费的 Thulium 的一定份额，按你所有的星门和所有的扫描合计（该份额见最上方的列表）。通关及其外星人超出该份额而本应发放的部分会被截断，结果界面会告诉你截断了多少。信用点、经验值、荣誉、矿石、装甲板和弹药永远不会被截断。

### 外星人 {#the-aliens}

你在星门中击杀的每个外星人，无论你在哪个世界飞行，都按它在 Alpha 的数字发放：世界倍率、增益和高级会员加成都不会改变它们。一波对它的外星人每局**只发放一次**，不管你离开再回来多少次。奖励在这一局每一段结束时到账：当你离开、死亡、生命用尽、放弃或通关时。只有重置，以及你在星门内时服务器重启，才会让一段中的击杀得不到发放（这一局仍保持开启，但那一段的击杀会丢失）。星门中的击杀会在发生的当下计入**没有指明星区**的[任务](/wiki/03-Mechanics/Quests.md#where-it-counts)（例如挑战任务线中的大型猎杀）（一波对这些任务每局**只计一次**，就像它只发放一次一样）。[重置点数里程碑](/wiki/03-Mechanics/Wipe-Timeline.md#earning-wipe-points)的五种外星人（Seeker、Phantasm、Bulwark、Goombah 和 Crystalys）也会像地图上的同样击杀一样计入重置点数，一波每局**只计一次**：Boss Seeker、Seeker Slave 和星门的最后一个 Boss 和在地图上一样不属于这五种。星门中的击杀不计入成就计数器、击杀播报，也不计入你的无人机和 P.E.T. 的经验值。但它们会计入你的击杀统计和 PvE 排名积分：每个外星人在奖励到账时按自己的名字计数（Boss Seeker 和 Seeker Slave 也一样），得分与地图上的同一种外星人相同，一波每局**只计一次**。它们发放的经验值和荣誉也像通关的经验值和荣誉一样计入积分。Davidski's Nightmare 的 Evil 战舰和星门的最后一个 Boss 不提供击杀积分。外星人的战利品随奖励一起直接进入你的背包。

<!-- solo-kills:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| 外星人 | 信用点 | Thulium | 经验值 | 荣誉 |
| :--- | ---: | ---: | ---: | ---: |
| **Seeker** | {{guide:spoils.pay.credits@Seeker#1}} | {{guide:spoils.pay.thulium@Seeker#1}} | {{guide:spoils.pay.experience@Seeker#1}} | {{guide:spoils.pay.honor@Seeker#1}} |
| **Phantasm** | {{guide:spoils.pay.credits@Phantasm#1}} | {{guide:spoils.pay.thulium@Phantasm#1}} | {{guide:spoils.pay.experience@Phantasm#1}} | {{guide:spoils.pay.honor@Phantasm#1}} |
| **Bulwark** | {{guide:spoils.pay.credits@Bulwark#1}} | {{guide:spoils.pay.thulium@Bulwark#1}} | {{guide:spoils.pay.experience@Bulwark#1}} | {{guide:spoils.pay.honor@Bulwark#1}} |
| **Goombah** | {{guide:spoils.pay.credits@Goombah#1}} | {{guide:spoils.pay.thulium@Goombah#1}} | {{guide:spoils.pay.experience@Goombah#1}} | {{guide:spoils.pay.honor@Goombah#1}} |
| **Crystalys** | {{guide:spoils.pay.credits@Crystalys#1}} | {{guide:spoils.pay.thulium@Crystalys#1}} | {{guide:spoils.pay.experience@Crystalys#1}} | {{guide:spoils.pay.honor@Crystalys#1}} |
| **Boss Seeker** | {{guide:spoils.pay.credits@Boss Seeker#1}} | {{guide:spoils.pay.thulium@Boss Seeker#1}} | {{guide:spoils.pay.experience@Boss Seeker#1}} | {{guide:spoils.pay.honor@Boss Seeker#1}} |
| **Seeker Slave** | {{guide:spoils.pay.credits@Seeker Slave#1}} | {{guide:spoils.pay.thulium@Seeker Slave#1}} | {{guide:spoils.pay.experience@Seeker Slave#1}} | {{guide:spoils.pay.honor@Seeker Slave#1}} |
| **Boss Phantasm** | {{guide:spoils.pay.credits@Boss Phantasm#1}} | {{guide:spoils.pay.thulium@Boss Phantasm#1}} | {{guide:spoils.pay.experience@Boss Phantasm#1}} | {{guide:spoils.pay.honor@Boss Phantasm#1}} |
| **Phantasm Guard** | {{guide:spoils.pay.credits@Phantasm Guard#1}} | {{guide:spoils.pay.thulium@Phantasm Guard#1}} | {{guide:spoils.pay.experience@Phantasm Guard#1}} | {{guide:spoils.pay.honor@Phantasm Guard#1}} |
| **Boss Goombah** | {{guide:spoils.pay.credits@Boss Goombah#1}} | {{guide:spoils.pay.thulium@Boss Goombah#1}} | {{guide:spoils.pay.experience@Boss Goombah#1}} | {{guide:spoils.pay.honor@Boss Goombah#1}} |
| **Goombah Guard** | {{guide:spoils.pay.credits@Goombah Guard#1}} | {{guide:spoils.pay.thulium@Goombah Guard#1}} | {{guide:spoils.pay.experience@Goombah Guard#1}} | {{guide:spoils.pay.honor@Goombah Guard#1}} |
| **Boss Crystalys** | {{guide:spoils.pay.credits@Boss Crystalys#1}} | {{guide:spoils.pay.thulium@Boss Crystalys#1}} | {{guide:spoils.pay.experience@Boss Crystalys#1}} | {{guide:spoils.pay.honor@Boss Crystalys#1}} |
| **Crystalys Guard** | {{guide:spoils.pay.credits@Crystalys Guard#1}} | {{guide:spoils.pay.thulium@Crystalys Guard#1}} | {{guide:spoils.pay.experience@Crystalys Guard#1}} | {{guide:spoils.pay.honor@Crystalys Guard#1}} |
| **Evil Protos** | {{guide:spoils.pay.credits@Evil Protos}} | {{guide:spoils.pay.thulium@Evil Protos}} | {{guide:spoils.pay.experience@Evil Protos}} | {{guide:spoils.pay.honor@Evil Protos}} |
| **Evil Kitefin** | {{guide:spoils.pay.credits@Evil Kitefin}} | {{guide:spoils.pay.thulium@Evil Kitefin}} | {{guide:spoils.pay.experience@Evil Kitefin}} | {{guide:spoils.pay.honor@Evil Kitefin}} |
| **Evil Ostirion** | {{guide:spoils.pay.credits@Evil Ostirion}} | {{guide:spoils.pay.thulium@Evil Ostirion}} | {{guide:spoils.pay.experience@Evil Ostirion}} | {{guide:spoils.pay.honor@Evil Ostirion}} |
| **Evil Nomad** | {{guide:spoils.pay.credits@Evil Nomad}} | {{guide:spoils.pay.thulium@Evil Nomad}} | {{guide:spoils.pay.experience@Evil Nomad}} | {{guide:spoils.pay.honor@Evil Nomad}} |
| **Evil Paragon** | {{guide:spoils.pay.credits@Evil Paragon}} | {{guide:spoils.pay.thulium@Evil Paragon}} | {{guide:spoils.pay.experience@Evil Paragon}} | {{guide:spoils.pay.honor@Evil Paragon}} |
| **Evil Storm** | {{guide:spoils.pay.credits@Evil Storm}} | {{guide:spoils.pay.thulium@Evil Storm}} | {{guide:spoils.pay.experience@Evil Storm}} | {{guide:spoils.pay.honor@Evil Storm}} |
| **Evil Wraith** | {{guide:spoils.pay.credits@Evil Wraith}} | {{guide:spoils.pay.thulium@Evil Wraith}} | {{guide:spoils.pay.experience@Evil Wraith}} | {{guide:spoils.pay.honor@Evil Wraith}} |
| **Evil Ironclad** | {{guide:spoils.pay.credits@Evil Ironclad}} | {{guide:spoils.pay.thulium@Evil Ironclad}} | {{guide:spoils.pay.experience@Evil Ironclad}} | {{guide:spoils.pay.honor@Evil Ironclad}} |

| 星门 | 信用点 | Thulium | 经验值 | 荣誉 |
| :--- | ---: | ---: | ---: | ---: |
| **Alpha Rift** | 514,000 | 2,099 | 55,296 | 1,018 |
| **Beta Breach** | 1,298,500 | 5,939 | 187,744 | 2,470 |
| **Gamma Foundry** | 3,064,500 | 13,693 | 541,944 | 4,696 |
| **Delta Siege** | 5,239,625 | 22,338 | 882,676 | 7,850 |
| **Omega Vault** | 7,088,125 | 29,196 | 1,196,828 | 10,022 |
| **Davidski's Nightmare** | 7,081,950 | 29,124 | 1,196,445 | 9,968 |

<!-- solo-kills:end -->

## 挑战与成就 {#challenges-and-achievements}

有两个可选挑战，任何一次通关都可以完成，每个发放一项成就，**不发放 Thulium**。**无死亡**通关是指在整局中、在你每一次进入加起来的范围内，一次也没有死亡的通关。**速通**是在星门最短的预计时间内通关，按你在竞技场内度过的时间计算。其余六项成就分别是通关每一座星门，以及五座全部通关：

<!-- solo-achievements:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

- **裂隙关闭**（普通）：单人通关 Alpha Rift。
- **缺口封堵**（优秀）：单人通关 Beta Breach。
- **铸造厂停工**（稀有）：单人通关 Gamma Foundry。
- **围攻告破**（稀有）：单人攻破 Delta Siege。
- **金库破解**（史诗）：单人破解 Omega Vault。
- **星门守护者**（传说）：通关全部五座单人星门：Alpha、Beta、Gamma、Delta 和 Omega。
- **毫发无伤**（稀有）：不损失任何一条生命，通关一座单人星门。
- **与时间赛跑**（稀有）：在最短时间内通关一座单人星门：从 Alpha 到 Omega 依次为 10、15、25、35 或 50 分钟。

<!-- solo-achievements:end -->

## 来自星门的物品 {#items-from-a-gate}

星门给你的东西是**可交易**的：矿石、装甲板、Power Core、弹药和外星人的战利品，可以像掉落物或任务奖励一样在[拍卖行](/wiki/03-Mechanics/Auction.md)挂单，例外情况与任何物品相同。没有部件的扫描所发放的奖品则不行：它们来自扫描，而不是来自星门。

## 星门与重置 {#gates-and-the-wipe}

- **重置会结束任何未结束的对局**，并把它的部件还给你。对局不会延续到下个赛季。
- **重置后保留：**五座单人星门的部件、保底的计数，以及你在扫描上的花费和星门返还金额的记录，所以 Thulium 的上限会跨赛季延续。成就永远属于你。
- **重置时丢失：**Chrono-Gate 的部件，和以前一样。你的扫描会把它们重新买回来。
- **删除账号**会删除部件、计数和记录。
