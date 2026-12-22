<!-- wiki-i18n source: 52187091e13a80f2 -->
<!-- wiki-i18n title: レーザー -->
# レーザーと弾薬 {#lasers-ammo}

<!-- wiki-search: arc amp; focus amp; pulse amp; prism amp; nova amp; apex amp; damage amp 1; crit amp 1; amps; penetration amp; shield penetration -->

武器は、SpaceCorps でダメージを与える主な手段です。

<!-- item-tree:begin -->
<!-- Generated from server/Data/Seeds/{items,recipes}.json and Resources/Rockets.json by scripts/trees-wiki.sh: don't edit by hand. -->

## アイテムツリー {#item-tree}

アセンブリで作れるものは、先にその技術が必要です。アイテムにカーソルを合わせると、研究にかかる時間が分かります。技術ツリー、燃料、ブーストは [研究](/wiki/03-Mechanics/Research.md) を参照してください。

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

## レーザー {#lasers}

レーザーは、艦のレーザースロットに直接装備するか、ドローンに装備して、攻撃力を高めます。

| 名前 | レアリティ | 基本ダメージ | クリティカル率 | 射程 | アンプスロット | コスト |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Quantum Laser I** | 粗悪 | 60 | 1% | 600 | 1 | 8,000クレジット |
| **Quantum Laser II** | コモン | 70 | 1% | 700 | 2 | 80,000クレジット |
| **Quantum Laser III** | レア | 85 | 10% | 800 | 3 | 製作専用 |
| **Starfire-III** | ミシカル | 140 | 15% | 850 | 3 | 製作専用 |
| **Helios Beam** | ミシカル | 160 | 20% | 900 | 4 | 製作専用 |

射程の列は、各レーザー自身の射程です。**艦は、搭載しているレーザーの射程の平均で射撃します**（ドローンのレーザーも数えます）。平均はユニット単位で四捨五入され、ターゲットがその距離の内側に入ると、すべてのレーザーが撃ちます。Starfire-III 1基と Quantum Laser II を2基載せた艦の射程は、850ではなく750になります。Starfire-III を3基載せれば850のままで、同じレーザーだけなら何も変わりません。鍛冶場の射程ボーナスは、平均を取る前に、そのレーザー自身に反映されます。レーザーがないとハンガーには射程が表示されず（ダッシュになります）、レーザーは射撃できませんが、ロケットは撃てます。ロケットにはそれぞれ固有の射程があります（[ロケット](/wiki/06-Items/Rockets.md)を参照）。ハンガーでは、レーザーの射程が異なる場合、タイルに「平均射程」と表示され、カーソルを合わせると各レーザーの射程が一覧で表示されます。

Quantum Laser I と II には、固有のクリティカル率が1%あります。スロットに Damage Amp か Crit Amp を入れると、クリティカル率が上乗せされます（Penetration Amp では上乗せされません）。クリティカルヒットは、浮かび上がるダメージの数字では別の色で表示されます（氷のような水色で、より大きく、「!」が付きます。[ダメージと回復の数字](/wiki/03-Mechanics/Combat.md#damage-and-heal-numbers)を参照）。

レーザーは[小惑星](/wiki/03-Mechanics/Asteroid-Mining.md#breaking-one)にもダメージを与えますが、船に与える斉射ダメージの5%だけです（アンプ、ブースター、弾薬、クリティカルヒットは計算に含まれ、そのあとで小惑星の装甲が引かれます。Siphon Battery は小惑星にダメージを与えられません）。小惑星を壊すのに向いた道具はロケットです。

### 上位3種のレーザーの製作 {#making-the-top-three-lasers}

**Quantum Laser III**、**Starfire-III**、**Helios Beam** は、**アセンブリ**でのみ製作できます。どれも1つ下のレーザーから作ります。ショップの Quantum Laser II が Quantum Laser III に、それが Starfire-III に、さらに Helios Beam になります。Quantum Laser III はショップではもう販売されていませんが、すでに持っているパイロットはそのまま使えます。どのレシピも、[Skylab](/wiki/03-Mechanics/Skylab.md) の鍛造所で作るプレートを必要とし、Helios Beam はさらに Dark Matter Plate 4枚と Ancient Control Unit 1個を必要とします。

| レーザー | 製作時間 | 必要なもの |
| :--- | :---: | :--- |
| Quantum Laser III | 1分 | Quantum Laser II 1基、Ship Fragment 10個、Velkonite Reinforced Plate 3枚、1,500 Thulium |
| Starfire-III | 1分 | Quantum Laser III 1基、Ship Fragment 15個、Velkonite Reinforced Plate 8枚、Reinforced Hull Plate 1枚、1,500 Thulium、100,000クレジット |
| Helios Beam | 3分 | Starfire-III 1基、Cataclysite 50個、Power Core 2個、Orvium Reinforced Plate 18枚、Dark Matter Plate 4枚、Ancient Control Unit 1個、Reinforced Hull Plate 4枚、2,000 Thulium |

アセンブリのページには、所持しているものとレシピに必要なものが並べて表示され、「製作」ボタンには足りないものが表示されます。 レシピの画像や名前、またはその材料にカーソルを合わせると、アイテムの説明全文とステータスが表示されます。

**Quantum Laser III は Quantum Laser II から作ります。**Quantum Laser II はショップのレーザー（80,000クレジット）で、Quantum Laser III はそれを消費します。そのため、レシピの Ship Fragment 10個、Velkonite Reinforced Plate 3枚、1,500 Thulium は、ショップで支払う Quantum Laser II に上乗せされます。ルールは、下の Starfire-III と同じです。Quantum Laser III は、消費した Quantum Laser II のエンチャント段階とボーナスを引き継ぎます（共鳴の Quantum Laser II からは、同じボーナスが付いた共鳴の Quantum Laser III ができます）。どの Quantum Laser II を使うかは選べ、標準より上の段階のものを使うときは、カードが先に確認します。Quantum Laser II は外れた状態でなければなりません。**先に艦から外し**（装着していたアンプはインベントリに戻ります）、トランスポートキャッシュからも取り出してください。艦に装備されているときは、「製作」ボタンに「先にQuantum Laser IIを外してください」と表示されます。

**Starfire-III は Quantum Laser III から作ります。**まず Quantum Laser III を作り、Starfire-III はそれを消費します。Quantum Laser III がすでに使ったものは、改めて要求されません。そのため、2つを合わせたコストは、3,000 Thulium、100,000クレジット、Ship Fragment 25個、Velkonite Reinforced Plate 11枚、Reinforced Hull Plate 1枚、そして2分に、Quantum Laser III が消費する Quantum Laser II を加えたものです。すでに Quantum Laser III を持っているなら、支払うのは Starfire-III 自身の分だけです。ルールは、下の Helios Beam と同じです。Starfire-III は、消費した Quantum Laser III のエンチャント段階とボーナスを引き継ぎます（共鳴の Quantum Laser III からは、同じボーナスが付いた共鳴の Starfire-III ができます）。どの Quantum Laser III を使うかは選べ、標準より上の段階のものを使うときは、カードが先に確認します。Quantum Laser III は外れた状態でなければなりません。**先に艦から外し**（装着していたアンプはインベントリに戻ります）、トランスポートキャッシュからも取り出してください。艦に装備されているときは、「製作」ボタンに「先にQuantum Laser IIIを外してください」と表示されます。

**Helios Beam は Starfire-III から作ります。**まず Starfire-III を作り（Quantum Laser III を含めて3,000 Thulium と100,000クレジット。Quantum Laser III は Quantum Laser II を消費します）、Helios Beam はそれを消費します。[Master Drone](/wiki/06-Items/Drones.md) が Slave Drone を消費するのと同じです。Starfire-III がすでに使ったものは、改めて要求されません。そのため、2つを合わせたコストは、Helios Beam が単独で要求していた5,000 Thulium、Cataclysite、Power Core、Reinforced Hull Plate と、20枚ではなく18枚の Orvium プレート（Starfire-III の Velkonite プレート11枚が、不足する2枚の代わりになります）、そして Helios Beam は系統の最終ティアなので Dark Matter Plate 4枚と Ancient Control Unit 1個です。これ以外にかかるのは、Starfire-III の100,000クレジットと Ship Fragment 25個、そして系統の最初にある Quantum Laser II 1基です。ルールは[モジュールの強化](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)と同じです。Helios Beam は、消費した Starfire-III のエンチャント段階とボーナスを引き継ぎます（共鳴の Starfire-III からは、同じボーナスが付いた共鳴の Helios Beam ができます）。複数持っている場合はどの Starfire-III を使うか選べ、標準より上の段階のものを使うときは、カードが先に確認します。Starfire-III は外れた状態でなければなりません。**先に艦から外し**（装着していたアンプはインベントリに戻ります）、トランスポートキャッシュからも取り出してください。艦に装備されているときは、「製作」ボタンに「先にStarfire-IIIを外してください」と表示されます。

プレートの入手元：

- **Velkonite Reinforced Plate**（Quantum Laser III と Starfire-III）は Velkonite から鍛造され、鍛造所レベル1ではプレート1枚につき鉱石40個です。**Orvium Reinforced Plate**（Helios Beam）は Orvium から鍛造され、プレート1枚につき鉱石80個です。
- **Dark Matter Plate**（Helios Beam に4枚）は、レシピを研究したあと、アセンブリで Dark Matter 5個、Velkonite Reinforced Plate 1枚、Orvium Reinforced Plate 1枚、250 Thulium から圧縮して作ります。4枚で Dark Matter 20個、[ブラックホール](/wiki/03-Mechanics/Black-Hole.md)の N.I.K.E. ロケット平均10発分です。全体の流れは [Dark Matter と Dark Matter Plate](/wiki/03-Mechanics/Dark-Matter.md) にあります。
- 鉱石は、Skylab のコレクターからのみ手に入ります。レベル5の Velkonite コレクターは1時間に18個の Velkonite を採掘するため、Quantum Laser III のプレートには約7時間分、Starfire-III のプレート11枚（Quantum Laser III に3枚、自身の工程に8枚）には約24時間分の採掘が必要です。Helios Beam は長丁場です。18枚のプレートには Orvium 1,440個が必要で、レベル5の Orvium コレクターで約4日かかります。さらに、4枚の Dark Matter Plate に入る Orvium プレート4枚ぶんで Orvium 320個、約23時間が加わります。
- 資源貯蔵庫はレベル 1 で各鉱石を240個まで保管できます。鍛造所レベル 1 なら、Velkonite プレート6枚、または Orvium プレート3枚分です。そのため、こまめに鍛造する（鍛造所の1バッチは、レベル 1 で最大10枚）か、貯蔵庫をアップグレードしてください。
- 鍛造したプレートは、艦が着陸している間に回収するまで鍛造所で待機し、回収すると通常のアイテムとしてインベントリに入ります。

Ship Fragment、Cataclysite、Power Core、Reinforced Hull Plate はエイリアンからドロップします。各素材の入手元と使い道はすべて[資源](/wiki/06-Items/Resources.md)のページにあり、どれだけ出るかは、[Bulwark](/wiki/04-Aliens/Bulwark.md) と [Goombah](/wiki/04-Aliens/Goombah.md) のページのドロップ一覧で分かります。

---

## レーザーアンプ（アンプ） {#laser-amplifiers-amps-}

レーザーのスロットに直接装着して、その性能を高めます。系統は3つあり、それぞれ4段階で、シールドセルと同じように名付けられています。**Damage Amp** は固定値のダメージを加え、**Crit Amp** はクリティカル率と固定のクリティカルダメージに加えて少しだけ固定ダメージを加え、**Penetration Amp** はターゲットの吸収率からポイントを差し引きます（[下記](#shield-penetration-of-a-laser-hit)）。これらは[ブースター](/wiki/06-Items/Boosters.md)ではありません。**Laser Damage Booster I** と **Laser Damage Booster II** は、装着するものがない時間制のブースター（10時間のあいだレーザーダメージ +10%）です。

| 名前 | レアリティ | 基本ダメージブースト | クリティカル率ブースト | 固定クリティカルダメージ | コスト |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Damage Amp I** | 粗悪 | +12 | +5% | +5 | 10,000クレジット |
| **Damage Amp II** | アンコモン | +20 | +5% | +8 | 製作専用 |
| **Damage Amp III** | レア | +30 | +6% | +13 | 製作専用 |
| **Damage Amp IV** | エピック | +45 | +7% | +20 | 製作専用 |
| **Damage Amp V** | エターナル | +60 | +8% | +27 | 製作専用 |
| **Crit Amp I** | 粗悪 | +5 | +10% | +0 | 15,000クレジット |
| **Crit Amp II** | アンコモン | +10 | +14% | +14 | 製作専用 |
| **Crit Amp III** | レア | +15 | +17% | +24 | 製作専用 |
| **Crit Amp IV** | エピック | +20 | +20% | +44 | 製作専用 |
| **Crit Amp V** | エターナル | +25 | +23% | +64 | 製作専用 |

| 名前 | レアリティ | シールド貫通 | コスト |
| :--- | :--- | :---: | :--- |
| **Penetration Amp I** | 粗悪 | +5.6% | 15,000クレジット |
| **Penetration Amp II** | アンコモン | +12% | 製作専用 |
| **Penetration Amp III** | レア | +16% | 製作専用 |
| **Penetration Amp IV** | エピック | +20% | 製作専用 |
| **Penetration Amp V** | エターナル | +24% | 製作専用 |

**売られているのは各系統の最初のティアだけ**で、ショップで買えます。残りの3つは、[アセンブリ](/wiki/06-Items/Overview.md#upgrading-modules)で1つ下のティアのアンプから作ります。先に Skylab でその技術を研究しておく必要があります（[研究](/wiki/03-Mechanics/Research.md)）。各ステップには、Thulium、エイリアンのドロップ品、そしてプレート（ティアIIとIIIは Skylab で作る Velkonite Reinforced Plate、ティアIVは Dark Matter Plate 4枚と Ancient Control Unit 1個）が必要で、新しいアンプは消費したアンプのエンチャント段階とボーナスを引き継ぎます（[アセンブリでのモジュールの強化](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)）。Penetration のステップには結晶のレンズが加わります。ティアIVのアンプはどれも [Dark Matter Plate](/wiki/03-Mechanics/Dark-Matter.md) を4枚要求する（ほかの強化系統の最終ティアも同じ）ため、ティアIVのアンプの技術は、先にそのプレートの技術を必要とします。

| ステップ | Thulium | 所要時間 | 1つ下のティアのアンプに加えて |
| :--- | ---: | ---: | :--- |
| Damage Amp II / Crit Amp II | 500 | 60秒 | Cataclysite 20個、Ship Fragment 50個、Velkonite Reinforced Plate 2枚 |
| Damage Amp III / Crit Amp III | 2,000 | 60秒 | Cataclysite 20個、Power Core 2個、Ship Fragment 50個、Velkonite Reinforced Plate 2枚 |
| Damage Amp IV / Crit Amp IV | 2,400 | 60秒 | Cataclysite 30個、Power Core 1個、Ancient Control Unit 1個、Dark Matter Plate 4枚 |
| Damage Amp V / Crit Amp V | 70,000 | 3600秒 | Void Plate 3枚、Angler Lure 2個、Dark Matter 15個、Ship Fragment 100個、Reinforced Hull Plate 28枚、Cataclysite 100個 |
| Penetration Amp II | 500 | 60秒 | Daraxium 20個、Cataclysite 20個、Ship Fragment 50個、Velkonite Reinforced Plate 2枚 |
| Penetration Amp III | 2,000 | 60秒 | Nyxite 30個、Cataclysite 20個、Power Core 2個、Ship Fragment 50個、Velkonite Reinforced Plate 2枚 |
| Penetration Amp IV | 2,400 | 90秒 | Quorvium 40個、Cataclysite 30個、Power Core 1個、Ancient Control Unit 1個、Dark Matter Plate 4枚 |
| Penetration Amp V | 70,000 | 3600秒 | Void Plate 3枚、Angler Lure 2個、Dark Matter 15個、Ship Fragment 100個、Reinforced Hull Plate 28枚、Cataclysite 60個、Quorvium 100個 |

Helios Beam とティアIVのアンプ4つの組は、最終ティアの部品5つで、Dark Matter Plate 20枚、Dark Matter 100個、N.I.K.E. ロケット平均50発分です。すべてのスロットを最終ティアにした Wraith には Dark Matter 1,540個が入っています（[Dark Matter と Dark Matter Plate](/wiki/03-Mechanics/Dark-Matter.md#what-the-last-tier-asks-for)）。

### どのアンプをどこに載せるか {#which-amp-goes-where}

ダメージアンプは、どのレーザーにも同じ固定ダメージを加えます。クリティカルアンプは、固有の少しの固定ダメージ（5～20）を加え、さらにレーザーが出すダメージをクリティカル率で増幅するので、全スロットが同じティアなら、クリティカル率の土台があるレーザーでしかダメージアンプを上回りません。**Starfire-III** と **Helios Beam** ではティアII以上で、ティアIIで約2～3%、ティアIIIで5%、ティアIVで8～9%上回り、**Quantum Laser III** ではティアIII以上で、ティアIIIで約1%、ティアIVで6%上回ります。Quantum Laser III のティアIIではダメージアンプが約1%上回り、**Quantum Laser II** ではティアII以上でダメージアンプが約6%上回り続け、**Quantum Laser I** では7～13%上回ります。ティアIではどのレーザーでもダメージアンプが優れます。**Damage Amp I** はどこでも **Crit Amp I** に勝ちます。レーザーのクリティカル率は100%で頭打ちです。Crit Amp III を3個載せた Helios Beam は（自前の20%に加えて）71%、Crit Amp IV を3個なら80%、スロット4つすべてに Crit Amp IV を載せるとちょうど100%になります。Penetration Amp はダメージもクリティカル率も加えません。シールドが命中の大半を受け止めてしまう艦に対するものです（[下記](#when-is-a-penetration-amp-worth-a-slot)）。

同じアンプを載せた場合、レーザーは常に1つ下のレーザーより強くなります。そのため、良いアンプは良いレーザーの一部しか埋め合わせられません。Damage Amp IV を3個載せた Quantum Laser III のダメージは、Damage Amp I を3個載せた Helios Beam を上回りますが、Damage Amp III を3個載せた Helios Beam には及びません。鍛造でこの差が埋まるのは最上位だけです（昇華まで鍛えた Quantum Laser III と Damage Amp IV が最高の値を引くと、Damage Amp III を載せた標準の Helios Beam をわずかに上回ります。それより低い鍛造ティアでは届きません）。


---

## レーザー弾薬 {#laser-ammunition}

レーザーの斉射のダメージを倍化させる、消耗品のバッテリーです。

| 名前 | レアリティ | ダメージ倍率 | シールド貫通 | 1個あたりの価格 |
| :--- | :--- | :---: | :---: | :--- |
| **Standard Battery** | コモン | 1.0倍 | – | 5クレジット |
| **Advanced Plasma** | レア | 2.0倍 | – | 0.5 Thulium |
| **Ultra Core** | レア | 3.0倍 | 5% | 1.0 Thulium、または製作 |
| **Experimental Fusion Core** | エピック | 4.0倍 | 10% | 製作専用（販売終了） |
| **Siphon Battery** | レア | 1.0倍（シールドのみ） | – | 50クレジット |
| **Siphon Battery II** | レア | 0.5倍（シールドのみ、奪う量は2倍） | – | 製作専用 |
| **Antimatter Battery I** | レア | 2.0倍 | 20% | 製作専用 |
| **Antimatter Battery II** | エピック | 3.0倍 | 20% | 製作専用 |
| **Dark Matter Ammo I** | レア | 1.5倍～5倍、斉射のたびに抽選（平均3.25倍） | – | 製作専用 |
| **Dark Matter Ammo II** | エピック | 6.0倍、1.5秒に1回の斉射、ターゲットのシールドを吸い取る | – | 製作専用 |

**新しい弾薬の入手元。** 0.5.0 から Experimental Fusion Core は販売されなくなりました。Skylab の研究センターで **Military Grade Ammo II** を研究したあと、[アセンブリ](/wiki/06-Items/Overview.md#the-production-queue)で 1,000 個ずつ製作します。Ultra Core は引き続き購入でき、製作もできます（**Military Grade Ammo I**、研究時間30分）。新しい弾薬5種は製作専用で、それぞれ **Laser Ammo** ファミリーの技術の先にあり、1つ下の弾薬から作ります。**Siphon Battery II**（Siphon Battery から）、**Antimatter Battery I**（Siphon Battery II から）と **II**（Antimatter Battery I と少量の [Dark Matter](/wiki/03-Mechanics/Dark-Matter.md) から）、**Dark Matter Ammo I**（素材と Dark Matter 1個から）と **II**（Dark Matter Ammo I と Dark Matter から）です。1回の製作は1,000個、5～15分で、1個あたりのコストはおおよそその価値と同じです。[弾薬プリンター](/wiki/03-Mechanics/Skylab.md)も、研究を済ませれば Ultra Core と Experimental Fusion Core を作れます。

**シールド貫通**は、斉射の各命中で、ターゲットの吸収率から差し引かれます。シールドが受けるのは、ターゲットの吸収率から貫通を引いた割合です（[シールドの仕組み](/wiki/03-Mechanics/Shields.md#shield-penetration)を参照）。Penetration Amp とドローン編成は弾薬の貫通に加わり、その合計の全体は[このページの下](#shield-penetration-of-a-laser-hit)にあります。吸収率91%（最高のシールドに最高のセル）の艦に対して、貫通10%の x4 弾薬を使うと、シールドが受ける割合は攻撃の81%、船体が受ける割合は19%になります。貫通20%の Antimatter 弾薬なら、シールドが71%、船体が29%になります。シールドに比べて船体が小さい艦に対して最も効果があり、吸収率91%の非常に大きな艦は、どちらの弾薬でも持ちこたえる程度は変わりません。エイリアンには語るほどの吸収率のステータスはなく（シールドが攻撃の85%を受け、Deep Void では95%です）、貫通はそこからも差し引かれます。

### Siphon Battery

Siphon Battery は、船体を壊す代わりにシールドを奪うための弾薬です。**ターゲットのシールドに直接 x1 のダメージ**を与え、同じ量を**自分のシールド**に加えます（最大値まで）。ほかの弾薬と同じように、ホットバーの弾薬の選択画面で選びます（青緑の渦のタイルです）。ビームは出しません。細くかすかな青緑のプローブがターゲットへ飛び、当たった場所でターゲットのシールドが青緑に輝き、奪ったシールドは、光る青緑のパケット（3～10個、多く奪うほど多くなります）となって、約0.5秒かけて1つずつ、自分の艦へ流れ込む様子が見えます。パケットが届くたびに、自分のシールドが脈打ちます。視界内にいるどのパイロットの Siphon Battery でも、誰から奪う場合でも、同じ演出が見えます。相手がエイリアン、ほかのパイロット、企業パイロットの艦でも同じです。

- **シールドのみ**：船体には一切触れず、ターゲットの吸収率でダメージが分割されることもなく、Siphon Battery で何かを破壊することはできません。ダメージは、ターゲットのシールドに残っている量が上限です。
- **奪うものがない場合**：シールドが残っていないターゲットからは、何も奪えず、何も得られません。それでも、ほかの弾薬と同じようにレーザー1基につきバッテリー1個を消費し、斉射は行われます。見えるのはプローブと船体の鈍い明滅だけで、パケットは出ません。
- **獲得**：自分のシールドが最大値を超えることはなく、シールドを取り込んでも、自分のシールドのリチャージが遅れることはありません。
- **エイリアンもパイロットも**、奪えるシールドを持っています。エイリアンからシールドを奪うと、[最初の攻撃による権利](/wiki/03-Mechanics/Combat.md)の判定では命中として数えられますが、シールドが残っていなければ数えられません。また、反撃しかしない Seeker や Goombah も、ほかの命中と同じように目を覚まして反撃します。
- **クリティカルヒット**も有効です。クリティカルの斉射は1.5倍の量を奪い、その数字はクリティカルヒットとして表示されます。パケットはより大きく明るくなり、ターゲットのシールドもより強く輝きます。
- [企業パイロット](/wiki/03-Mechanics/Company-Pilots.md)は、標準の x1 弾薬を使います。

**Siphon Battery II** は数字を裏返しただけで、同じように働きます。ターゲットのシールドから奪う量は Siphon Battery の**半分**（x0.5）ですが、奪った量の**2倍**があなたに入る（奪取量2.0）ので、あなたのシールドは Siphon Battery の斉射1回と同じだけ増え、ターゲットが失う量はその半分で済みます。製作で作る弾薬（研究 **Siphon Battery II**、Siphon Battery 1,000個から）で、1つ目と同じく船体には一切触れません。

---

## Antimatter と Dark Matter の弾薬 {#antimatter-and-dark-matter-ammo}

**Antimatter Battery I と II** はシールドを貫通します。それぞれ貫通 **20%** で、Amp と編成の分に上乗せされ、ダメージは x2 と x3 です。船体に比べてシールドが大きい艦に対しては、Experimental Fusion Core より早く船体を開けます。それ以外の相手には、やはり x4 のほうが重い一撃です。これは上位互換ではなく、選択肢の一つです。

**Dark Matter Ammo I** は倍率を**斉射のたびに**抽選し、**x1.5 から x5** のどこかになります（平均 x3.25）。艦全体で抽選は1回だけで、レーザーの数に関係なく、その斉射は全レーザーにとって当たりか外れかが同時に決まります。ほかの弾薬と同じく毎秒発射します。

**Dark Matter Ammo II** は **x6** で命中しますが、斉射は **1.5秒に1回**だけです（1秒あたりのダメージは x4 と同じ）。さらに**シールドを吸い取ります**。ターゲットのシールドが実際に受けたダメージの 25% を、あなたの上限まで獲得します。命中はほかの弾薬と同じように処理され（シールドが自分の分を受け、船体が残りを受けます）、シールドが残っていないターゲットからは何も得られません。シールドを得ることは被ダメージではないので、自分のシールドの回復を遅らせることはありません。

---

## レーザーの命中のシールド貫通 {#shield-penetration-of-a-laser-hit}

レーザーの命中はどれも、ターゲットの吸収率からポイントを差し引きます。差し引くものは最大3つあり、足し合わされます。あなたの**弾薬**（Ultra Core 5%、Experimental Fusion Core 10%、Antimatter Battery 20%）、あなたの **Penetration Amp**、そして**ドローン編成**（Gemini +12%、[ドローン編成](/wiki/03-Mechanics/Formations.md)）です。**合計に上限はありません**（直撃ロケットも、自身の貫通と編成の貫通を同じように足します：[ロケット](/wiki/06-Items/Rockets.md)）。シールドは、ターゲットの吸収率から命中の貫通を引いた割合を受け、残りを船体が受けます（[シールドの仕組み](/wiki/03-Mechanics/Shields.md#shield-penetration)）。

- **アンプはレーザーの平均として数えられます。** 斉射は1回の命中なので、ゲームは各レーザーのアンプの貫通を足し合わせ（ドローンの中のレーザーも数えます）、クリティカル率と同じように、ダメージで重みを付けてレーザー全体の平均を取ります。スロットが3つのレーザーそれぞれに Penetration Amp IV を3つずつ載せれば60%（Helios Beam に4つずつ載せれば80%）、13本のレーザーのうち1本に Penetration Amp IV を1つ載せても約1.5%です。Wraith のレーザースロットは13個で、アンプスロットは3スロットのレーザーなら39個、Helios Beam なら52個あり、60%（Helios Beam なら80%）にするにはそのすべてを埋める必要があります。
- **ハンガーに表示されます。** ハンガーの戦闘ステータスには、どの機体でも、表示中の構成のレーザーアンプの値を示す**貫通**タイルがあります（Penetration Amp がなければ0.0%）。弾薬と編成はそこに含まれません。飛行中の**艦船**ウィンドウには、下の行の端に**貫通**チップがあります（場所を空けるため、構成と速度のチップはアイコンと数字だけを表示します）。レーザーの命中の合計、つまりアンプ、装着中の編成、撃っている弾薬を、切り替えるたびに足し合わせた値を示し、ツールチップに3つの内訳が並びます。
- **最強のレーザーは x4 で82%、Antimatter で92%になります（どちらも各レーザーにアンプ3つの場合）。** Experimental Fusion Core（10%）、Gemini（12%）、各レーザーに Penetration Amp IV を3つ（60%）で、合計は82%です。その代わりに Antimatter Battery（20%）を使うと92%になり、ダメージは x4 ではなく x3 です。Helios Beam には4つ目のスロットがあり、各 Helios Beam に Penetration Amp IV を4つ載せると、Fusion Core と Gemini を合わせて102%になり、標準で最高のシールドの吸収率（91%）を上回ります。
- **Penetration Amp IV への鍛冶場のボーナスは効きます。** Penetration Amp も、ほかのアンプと同じように鍛造できます。ステータスは1つだけで、そのボーナスが貫通を倍化します。「昇華」のボーナス（+9%～+15%）なら、Penetration Amp IV は20ではなく21.8～23ポイントになります。最強の構成では、「昇華」が3つなら合計は91%になり、そのすべてのポイントが効きます。

| レーザーの斉射 | 弾薬 | アンプ（3スロット） | 編成 | 合計 |
|---|---|---|---|---|
| Experimental Fusion Core のみ | 10% | – | – | **10%** |
| Fusion Core + Gemini（Penetration Amp 以前の最強） | 10% | – | 12% | **22%** |
| Fusion Core + 3 Penetration Amp I | 10% | 16.8% | – | **26.8%** |
| Fusion Core + 3 Penetration Amp II | 10% | 36% | – | **46%** |
| Fusion Core + 3 Penetration Amp III | 10% | 48% | – | **58%** |
| Fusion Core + 3 Penetration Amp IV | 10% | 60% | – | **70%** |
| Ultra Core + Penetration Amp IV 3つ + Gemini（普段使いの最強） | 5% | 60% | 12% | **77%** |
| Fusion Core + Penetration Amp IV 3つ + Gemini（最強のレーザー） | 10% | 60% | 12% | **82%** |

それがターゲットのシールドに何をするか。各マスは、命中のうち**シールドが受ける割合 / 船体が受ける割合**です。

| 防御側（吸収率） | アンプなし | Fusion Core のみ（10%） | Fusion Core + Gemini（22%） | Fusion Core + 3 Penetration Amp IV（70%） | 最強のレーザー（82%） |
|---|---|---|---|---|---|
| Light Shield Core、セルなし（45%） | 45 / 55 | 35 / 65 | 23 / 77 | 0 / 100 | 0 / 100 |
| Heavy Shield Core、セルなし（55%） | 55 / 45 | 45 / 55 | 33 / 67 | 0 / 100 | 0 / 100 |
| Light Shield Core + Absorption Shield Cell IV（57%） | 57 / 43 | 47 / 53 | 35 / 65 | 0 / 100 | 0 / 100 |
| Heavy Shield Core + Capacity Shield Cell IV 3つ（73%） | 73 / 27 | 63 / 37 | 51 / 49 | 3 / 97 | 0 / 100 |
| 標準で最高のシールド（91%） | 91 / 9 | 81 / 19 | 69 / 31 | 21 / 79 | 9 / 91 |
| 最高のシールド、「昇華」の鍛冶場（最高の引き）とシーズンストア44レベル（109%） | 100 / 0 | 99 / 1 | 87 / 13 | 39 / 61 | 27 / 73 |
| 最高のシールド、「昇華」の鍛冶場（最高の引き）とシーズンストアの上限（114.7%） | 100 / 0 | 100 / 0 | 93 / 7 | 45 / 55 | 33 / 67 |
| どのエイリアンでも（85%） | 85 / 15 | 75 / 25 | 63 / 37 | 15 / 85 | 3 / 97 |

最強のレーザーは、最良のセルを入れてもセルがなくても、どのシールドコアも空にします。Capacity セル3つの Heavy Shield Core も同様です（船体が命中を丸ごと受けます）。最高のシールドが保つのは命中の9%です（バフがあれば27%）。ロケット単体がシールドを空にすることはありません（最大35%）が、Lancet III か Rivet III に Stiletto を合わせた場合（60%）は空になります。

### Penetration Amp は、スロットを使う価値がいつあるのか？ {#when-is-a-penetration-amp-worth-a-slot}

**Penetration Amp は吸収率に対抗し、吸収率が高いほど効きます。船体の小さい船に対して約108%（シーズンストア、鍛冶場、Rampart の構成）では、Penetration 構成が最良の通常構成より約11倍速く倒し、標準で最高のシールド（91%）に対しては、Penetration Amp 3つが同じティアの Crit Amp 3つより約43%短い時間で済みます。エイリアンに対しては、Gemini を使えば Phantasm や Goombah で約11–15%得られますが（Gemini なしでは何も得られません）、Seeker、Bulwark、Crystalys では何も得られません。**

- **ダメージは与えません。** Helios Beam では、Penetration Amp IV を3つ載せると1回の斉射で158ダメージ（弾薬x1、ダメージの振れ幅とクリティカルの平均）です。Damage Amp IV を3つなら342、Crit Amp IV を3つなら372で、前者の半分に届かず、後者の5分の2を少し上回る程度です。取り戻すのはシールドの割合なので、シールドに比べて船体が小さく、吸収率が高い場合に最も見合います。標準で最高のシールドを積んだ、大きな船体が長く持ちこたえる Wraith や Ironclad に対しては、得られるのは最大32%です。シールドがバフで100%を超えた Ironclad には、素朴な Crit の組み合わせで当たるのが今でも最善です。
- **エイリアン。** そのシールドは命中の85%（Deep Void の生物は95%）からあなたの貫通を引いた分を受けますが、最強のレーザー（82%）が相手なら、受けるのは命中の3%（Deep Void では13%）だけなので、エイリアンにも効きます。Gemini を装備していれば、Phantasm や Goombah には Penetration Amp が最良の構成に入ります（約11–15%得られます）。Gemini がなければ、この両者は同じティアの Crit Amp の組み合わせのほうが速く倒せます。Seeker、Bulwark、Crystalys に対しては、Gemini があってもなくても Crit Amp のほうが速く倒せます。
- **コスト。** Penetration Amp IV 1つにつき Dark Matter Plate が4枚（Dark Matter 20個）必要です。ティアIVのアンプはどれも同じなので、52スロットすべてを埋める Wraith には、プレート208枚、Dark Matter 1,040個が必要です。
