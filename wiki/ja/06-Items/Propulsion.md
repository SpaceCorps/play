<!-- wiki-i18n source: 9ead3d31bf4cc109 -->
<!-- wiki-i18n title: 推進装置 -->
# 推進装置と速度 {#propulsion-speed}

推進装置は、艦の移動速度と機動性を決めます。

## 1分でわかる要点 {#in-one-minute}

- **エンジンは速度を生み、スラスターはその中に入って速度を上乗せします。** エンジンには1～3基のスラスターを装着でき（Engine I は1基、Engine II は2基、Engine III と IV は3基）、アダプティブコアも同様です（ティアで基数が決まります）。
- **5ティアずつの2つの系統。** Impulse Thruster は固定の速度加算が最も大きく、Momentum Thruster は固定の加算が小さい代わりに速度への倍率が大きくなります。どちらの系統も、ティアが上がるごとに、両方の数値が1つ下のティアより高くなります。
- **どれをどこに。** 目安として、スラスターを3基載せた Engine III・IV には Momentum を、アダプティブコアには Impulse を入れます。小さいエンジンでは、ティアIとIIでは両者が近く、ティアIII以降は Impulse が上回ります。数値は[下の表](#which-thruster-where)にあります。最速のエンジンは Momentum Thruster V を3基載せた Engine IV で、63.3になります。
- **入手方法。** 各系統のティアIは20,000クレジットで販売されています。ティアII～Vはアセンブリで、1つ下のティアから作ります。スラスターが系統を変えることはありません。

<!-- item-tree:begin -->
<!-- Generated from server/Data/Seeds/{items,recipes}.json and Resources/Rockets.json by scripts/trees-wiki.sh: don't edit by hand. -->

## アイテムツリー {#item-tree}

アセンブリで作れるものは、先にその技術が必要です。アイテムにカーソルを合わせると、研究にかかる時間が分かります。技術ツリー、燃料、ブーストは [研究](/wiki/03-Mechanics/Research.md) を参照してください。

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

## エンジン {#engines}

エンジンは艦の主な推進力です。**アビリティスロット**に入れたエンジンは、それ自体の推力を生まない代わりに、「特殊効果」列の **Afterburner** を使えるようにします。Afterburner は15秒間の加速で、エンジンを重ねるとさらに長くなります（[アビリティ](/wiki/03-Mechanics/Abilities.md)を参照）。

| 名前 | レアリティ | 基本速度 | 速度ボーナス% | シールドボーナス% | スロット | 特殊効果 | コスト |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **Engine I** | 粗悪 | +3.75 | +1.6% | -2% | 1 | Afterburner I | 20,000クレジット |
| **Engine II** | コモン | +7.5 | +2.4% | -8% | 2 | Afterburner II | 製作専用 |
| **Engine III** | レア | +11.25 | +3.2% | -15% | 3 | Afterburner III | 製作専用 |
| **Engine IV** | エターナル | +15 | +4% | -15% | 3 | Afterburner IV | 製作専用 |

**Engine II** は、[アセンブリ](/wiki/06-Items/Overview.md#upgrading-modules)で Engine I から作ります。2,000 Thulium、Ship Fragment 60個、Power Core 1個、Velkonite Reinforced Plate 4枚が必要です。**Engine III** は、同じくアセンブリで Engine II から作ります。4,000 Thulium、Ship Fragment 110個、Power Core 5個、Ancient Control Unit 1個、そして Dark Matter Plate 4枚（[Dark Matter と Dark Matter Plate](/wiki/03-Mechanics/Dark-Matter.md)）が必要です。どちらも、消費したエンジンのエンチャント段階とボーナスが引き継がれます（[アセンブリでの部品の強化](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)）。先に、消費するエンジンを艦から外してください（中のスラスターも取り出します）。装備されたままのエンジンや、スラスターが入ったままのエンジンは消費されません。**Engine IV** は Void-Forged のアイテムです。アセンブリで Engine III から作り、Void Plate、Abyssal Core、Dark Matter のほか、180,000 Thulium と 18,000,000 クレジットがかかります（[レシピ](/wiki/06-Items/Overview.md#upgrading-modules)）。

エンジンのシールドボーナスはアイテムデータに含まれていますが、ゲームで適用されたことは一度もありません。エンジンがシールドを弱めることはなく、アイテムカードにもこの値は表示されません。

---

## スラスター {#thrusters}

スラスターはエンジンまたはアダプティブコアの中に装着して、その速度を高めます。スラスターには、5ティアずつの2つの系統があります。**Impulse Thruster** は固定の速度加算が最も大きく、装着したエンジンの速度にもわずかな倍率をかけます。**Momentum Thruster** は固定の加算が小さい代わりに、その倍率がより大きくなります。どちらの系統も、ティアが上がるごとに、固定速度も倍率も1つ下のティアより高くなります。スラスターを載せたエンジン（またはアダプティブコア）が生み出す速度は、**自身の基本速度にスラスターの固定速度ブーストを足し、その全体にスラスターの速度倍率をすべて掛け合わせたもの**です（[速度の計算方法](/wiki/03-Mechanics/Speed.md)）。Momentum Thruster V を3基載せた Engine IV は (15 + 3 x 11.135) x 1.0935 x 1.0935 x 1.0935 = 63.3、Impulse Thruster V を3基載せると (15 + 3 x 14.025) x 1.02975 x 1.02975 x 1.02975 = 62.3、Impulse Thruster IV を2基載せた Adaptive Core II は (0 + 2 x 12.856) x 1.02603 x 1.02603 = 27.1（Momentum Thruster IV 2基なら 24.8）になります。

| 名前 | レアリティ | 固定速度ブースト | 速度倍率 | コスト |
| :--- | :--- | :---: | :---: | :--- |
| **Impulse Thruster I** | 粗悪 | +3.896 | 1.01488倍 | 20,000クレジット |
| **Impulse Thruster II** | コモン | +7.792 | 1.01859倍 | 製作専用 |
| **Impulse Thruster III** | レア | +11.688 | 1.02231倍 | 製作専用 |
| **Impulse Thruster IV** | エピック | +12.856 | 1.02603倍 | 製作専用 |
| **Impulse Thruster V** | エターナル | +14.025 | 1.02975倍 | 製作専用 |
| **Momentum Thruster I** | 粗悪 | +3.657 | 1.04315倍 | 20,000クレジット |
| **Momentum Thruster II** | コモン | +7.315 | 1.05035倍 | 製作専用 |
| **Momentum Thruster III** | レア | +10.16 | 1.06473倍 | 製作専用 |
| **Momentum Thruster IV** | エピック | +10.647 | 1.07912倍 | 製作専用 |
| **Momentum Thruster V** | エターナル | +11.135 | 1.0935倍 | 製作専用 |

### どのスラスターをどこに {#which-thruster-where}

Impulse は固定の速度加算が大きく、Momentum は倍率が大きいので、どちらが速いかは、エンジンがもともと生み出している速度によって決まります。固定の加算が最も効くのは、掛け合わせる速度が少ない場所、つまりアダプティブコア（自前の速度を持ちません）と、スラスターが1～2基のエンジンです。倍率が最も効くのは、掛け合わせる速度が大きい、スラスターを3基載せた Engine III・IV で、そこではどのティアでも Momentum が勝ちます。どの場所でも、すべてのスロットにティアIVのスラスターを入れたときの速度は次のとおりです。

| スラスターを載せる場所 | Impulse Thruster IV の場合 | Momentum Thruster IV の場合 | より速い方 |
| :--- | :---: | :---: | :--- |
| Engine I、スラスター1基 | 17.0 | 15.5 | Impulse |
| Engine II、スラスター2基 | 35.0 | 33.5 | Impulse |
| Engine III、スラスター1基 | 24.7 | 23.6 | Impulse |
| Engine III、スラスター2基 | 38.9 | 37.9 | Impulse |
| Engine III、スラスター3基 | 53.8 | 54.3 | Momentum |
| Adaptive Core II、スラスター2基 | 27.1 | 24.8 | Impulse |

- **低いティア。** ティアIII以降は、スラスターを3基載せた Engine III・IV を除くどの場所でも Impulse が0.1～3.1上回ります。ティアIとIIでは、3基載せた Engine III・IV を除けば両系統の差は最大でも1ポイントです。Impulse が上回る（または並ぶ）のは Engine I とアダプティブコア I・II で、Momentum が上回る（または並ぶ）のはスラスター1～2基の Engine III・IV、2基の Engine II、アダプティブコア III です。例外はスラスターを3基載せた Engine III・IV で、ここではどのティアでも Momentum が0.2～2.2上回ります。
- **最速のエンジン。** Momentum Thruster V を3基載せた Engine IV です。63.3で、Impulse 1基と Momentum Thruster V 2基（63.2）や Impulse 3基（62.3）をわずかに上回ります。

[鍛冶場](/wiki/06-Items/Forge.md)でスラスターの速度倍率に付くボーナスは、1を超える部分を伸ばします（1.0935倍に +15% のボーナスが付くと1.1075倍）。倍率が1.04倍以下の場合、鍛冶場はその倍率にボーナスを付けません。Impulse Thruster の1.01488倍～1.02975倍に付けても、増えるのは0.005未満です（1.02975倍に +15% で1.034倍）。Impulse Thruster が持てるボーナスは1つ（固定の速度）、Momentum Thruster は2つです。

各系統のティアIは20,000クレジットで販売されています。ティアII～Vは[アセンブリ](/wiki/06-Items/Overview.md#upgrading-modules)で、同じ系統の1つ下のティアのスラスターから作ります（Impulse Thruster I から Impulse Thruster II、II から III、III から IV）。Thulium、ドロップ品、そしてプレートが必要です。ティアIIとIIIには Skylab で作る Velkonite Reinforced Plate（どちらも4枚）、ティアIVには Dark Matter Plate 4枚と Ancient Control Unit 1個です。スラスターが系統を変えることはありません。Impulse にするか Momentum にするかは、ティアIを買うときに選びます。いずれも、消費したスラスターのエンチャント段階とボーナスが引き継がれます（[アセンブリでの部品の強化](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)）。スラスターは[アビリティスロット](/wiki/03-Mechanics/Abilities.md)には装着できません。エンジンとアダプティブコアの中に装着するものです。ティアVは Void-Forged で、アセンブリで同じ系統のティアIVのスラスターから作ります。Void Plate、Abyssal Core、Dark Matter のほか、90,000 Thulium と 9,000,000 クレジットがかかります。

### エイリアンを振り切る {#outrunning-aliens}

エイリアンの速度は、Seeker が120、Phantasm が160、Bulwark が175、Goombah が180、Crystalys が230です。Engine II 1基とスラスター2基を載せた Ostirion（基本速度260）の速度は、Impulse Thruster I で282.4、II で290.8、III で299.3、IV で302.0、V で304.8です。どのティアでも Crystalys を振り切れます。購入できるティアIでも同じです。Momentum Thruster の速度はそこから3以内に収まります（Momentum Thruster I で282.7、II から V は291.2、298.5、300.6、302.7）。どちらの系統もすべてのティアが Crystalys を上回り、その差は最低でも52.4です。
