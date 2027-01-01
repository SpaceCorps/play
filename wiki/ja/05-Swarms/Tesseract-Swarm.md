<!-- wiki-i18n source: a6cac910afb7b46d -->
<!-- wiki-i18n title: Tesseract の群れ -->
# Tesseract の群れ {#tesseract-swarm}

Tesseract の群れは、巨大な母艦 **Tesseract** 1隻と、攻撃されている間にそれが放つ **Facet** からなります。Tesseract は[危険セクター](/wiki/01-General/Danger-Sectors.md)の `DS-4` の決まった場所にいて、自前の武器は持たず、自分のセクターから出ることはありません。最強のパイロットたちの非常に大きなグループ向けで、船体とシールドは Crystalys をはるかに超え、放っておかれるとすぐに自己修復します。危険セクターは PvP セクターなので、この戦いでは Facet だけでなくライバルが寄ってくることもあります。

## ひと目で {#at-a-glance}

<!-- tesseract-glance:begin -->
<!-- Generated from server/Resources/Swarms.json (and Rockets.json, Values/ranking-config.json, Data/Seeds/items.json) by scripts/swarms-wiki.sh: don't edit by hand. -->

- **場所**：危険セクター `DS-4`
- **数**：各ワールドに1つ
- **出現**：シーズン4日目からワイプまで（ベータとガンマ：シーズン1日目から）
- **リーダー**：Tesseract
- **拠点**：セクターのマップの点 25,900, 11,900 から 2,500 ユニット以内
- **自己修復**：Alpha では毎秒 125,000 HP、船体が先でシールドが後。ダメージを受けない状態が 5秒 続くと始まります
- **配下**：最大 100 体の Facet、リーダーが攻撃されている間 5秒 ごとに 20 体追加
- **配下が来る条件**：リーダーが直近 5秒 以内に攻撃されている間だけ、リーダーから 400 ユニット以内に現れます
- **追跡**：各 Facet は、リーダーから 3,600 ユニット以内の範囲で自分だけの短い飛行を繰り返し、だれも追いません。リーダーを攻撃したパイロットが射程に入ると、そのうち最も近い者を撃ちます。撃つ相手がいないときはリーダーのまわりを飛び続け、最後の攻撃から 20秒 後に去ります
- **リーダー撃破後**：リーダーが撃破されてから1分後に配下は去ります。攻撃している最中でも同じです
- **復活**：リーダー撃破の {{guide:vitals.respawn@Tesseract#1;Tesseract#2;Tesseract#3}} 後、 同じセクター
- **呼び戻し**：[旅人のガイド](/wiki/03-Mechanics/Travelers-Guide.md)のために5回スキャンします（Scanner IIは2回分に数えます）。そのうえで、倒れている間は、そのエントリーから呼び戻せます。呼び出しには、ハンガーから6 Reinforced Hull Plate, 6 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate, 3 Power Core, 2 Ancient Control Unit と 14 Dark Matterが必要で、さらにAlphaでは870,500クレジットと1,741 Thuliumがかかります（Betaでは2倍、Gammaでは3倍）。ボスは呼び出しの1分後に、あなたのワールドのティアで到着します。このセクターは5分の間、再び呼び出せません。誰にも攻撃されないボスは10分後に去り、呼び出しの費用は返されます。攻撃を受けてまだ生きているボスは1時間後に去り、費用は返されません。
- **通知**：そのセクターのパイロットは、リーダーが現れたときと撃破されたときに知らされます。これらはシステムの行です。チャットの**システム**タブに未読数付きで表示され、**全体**タブや**ローカル**タブには出ません。キルフィードに、撃破の功績を得たパイロットの名前が出ます。

<!-- tesseract-glance:end -->

## メンバー {#the-members}

- **Tesseract**：Crystalys の何倍もある立方体の母艦で、暗い鍛鉄に熱を帯びた継ぎ目が光り、頭上に名前が表示されます。攻撃されている間は前面の壁のベイが開き、屋根の上では光る立方体がケージの中で回ります。受け身で、誰にも攻撃されていない間は拠点の範囲内をゆっくり漂い、パイロットに攻撃されるとその場に止まって位置を守ります。何も撃たず、誰も追いません。守りは、その大きさと自己修復、そして放つ Facet です。
- **Facet**：同じ暗い鉄でできた小さく速い艦で、縁は熱を帯びて光り、機首には光るレンズ、そして2枚の浮かぶ翼板があります。Tesseract が攻撃されている間だけ存在します。だれも追いかけません。Tesseract のそばにとどまり、そのまわりのランダムな場所へ短い飛行を自分で繰り返し、Tesseract を攻撃したパイロットが射程に入るたびに、そのうち最も近い者を撃ちます。Tesseract が放っておかれると去ります。どの艦よりも速いので、群れから逃げても無駄ですが、Tesseract から遠く離れているパイロットは撃たれません。

## 戦いの流れ {#how-the-fight-goes}

- **非常に大きなグループで、息を合わせて攻撃しましょう。** Tesseract の船体とシールドは数百万ポイントもあり、強力な艦の大きなグループでも戦いは長引きます。報酬はダメージに応じて分けられるので、その場にいる全員が数に入ります。
- **決して放っておかないこと。** *ひと目で*の一覧の時間のあいだ誰も傷つけないと、その速さでまず船体、次にシールドを修復するので、数秒の中断で長い1分の働きが水の泡になりかねません。完全に修復した Tesseract は、誰に攻撃されたかを忘れます。報酬と戦利品は、それを倒す戦いのダメージで決まります。
- **攻撃のたびに Facet が呼ばれます。** Tesseract が攻撃されている間、数秒ごとにまとまった数の Facet がそのそばに現れ、*ひと目で*の一覧の上限まで増えます。誰も攻撃していなければ新しいものは来ず、すでにいるものは待機して去ります。
- **Facet は Tesseract のまわりを飛び回り、射程内のパイロットを撃ちます。** 最大ダメージのパイロットや特定のパイロットを追うことはありません。各 Facet は、Tesseract を囲む広いリングのランダムな場所へ、あらゆる方向に短い飛行を自分で繰り返し、Tesseract を攻撃したパイロットが射程に入ると、そのうち最も近い者を撃ちます。固まっているグループは、Tesseract のまわりに散らばったグループよりも、同時に射程に入る Facet が少なく、その攻撃も分け合えます。Facet は船体もシールドも小さく、倒すと [Phantasm](/wiki/04-Aliens/Phantasm.md) と同じ報酬が支払われ、さらに近くのパイロットへの一斉射撃を1回減らせます。Tesseract を攻撃していないパイロットは標的になりません。
- **十分に離れていれば撃たれません。** Facet は、Tesseract から*ひと目で*の一覧の距離より遠くへは行きません。その距離と Facet のレーザーの射程の外にいるパイロットは、どれだけダメージを与えていても撃たれません。撃つ相手がいない Facet は Tesseract のまわりを飛び続け、Tesseract が放っておかれると去ります。
- **Beta と Gamma はもっと手強いです。** これらのワールドの群れは強く（[ワールド](/wiki/05-Swarms/Swarms.md#the-worlds)）、Tesseract の自己修復も Facet の一斉射撃も強くなります。
- **危険セクターは PvP です。** ライバルが戦いの最中にグループを攻撃することがあります。残骸のそばには、待ち構えられるコンテナは残りません。戦利品は[プライベートコンテナ](/wiki/03-Mechanics/Cargo.md#private-boxes)に入り、報酬を受け取る陣営で取り分を得たパイロット1人につき1つ置かれ、そのパイロットだけが見て取ることができます。仲間と一緒に行きましょう。
- **Tesseract は戻ってきます。** *ひと目で*の一覧の時間のあと、全快の状態で、元の場所に現れます。

## リーダーの3つの段階 {#the-leaders-three-steps}

<!-- mob-ladder:begin -->
<!-- Generated from server/Resources/MobAbilities.json (and the client's locales/<language>/mobs.toml) by scripts/mob-abilities-wiki.sh: don't edit by hand. -->

その戦いには三つの段階があります([しくみ](/wiki/03-Mechanics/Special-Abilities.md#the-bosses-three-steps))。それぞれ一度だけ起こり、完全に回復すると最初からやり直します。

- **三分の二を切ると**: Facetsが通常の数を超えて20体、まとめて来ます。

<!-- mob-ladder:end -->

## 報酬とドロップ {#rewards-and-drops}

Tesseract の報酬は、その戦いの重さに見合っています。多数の Crystalys を合わせたほどの額で、受けるダメージに対しては最も報酬の高いエイリアンである Crystalys よりも多く支払われます。報酬は、戦ったパイロットの間でダメージに応じて分けられます（[ボス撃破の報酬](/wiki/05-Swarms/Swarms.md#how-a-boss-kill-pays)）。最もダメージを与えたパイロットだけのコンテナはありません。報酬を受け取る陣営で取り分を得たパイロットはそれぞれ、Reinforced Hull Plate、Velkonite Reinforced Plate、Orvium Reinforced Plate、Power Core、Ancient Control Unit、Dark Matter が入った自分専用の[プライベートコンテナ](/wiki/03-Mechanics/Cargo.md#private-boxes)を受け取り、本人だけが見て取ることができます（10分間）。中身は、[Clan Warden](/wiki/03-Mechanics/Clans.md#warden-pay-and-loot) の戦利品と同じく、本人のダメージの取り分で抽選されます。ダメージの5分の1を与えたパイロットは、表の数量の約5分の1を受け取り、グループでは、[取り分を得た](/wiki/03-Mechanics/Cargo.md#personal-crates)パイロットがグループの分を均等に分けます。Dark Matter にはパイロットごとの上限があります。1回の撃破で受け取れるのは、取り分がどれだけ大きくても最大5個で（グループでは、まず各パイロットの分が切り分けられ、上限は各パイロットごとに適用されます）、上限を超えた分は失われ、ほかの人には配られません。Facet は [Phantasm](/wiki/04-Aliens/Phantasm.md) と同じクレジット、Thulium、XP、名誉を支払い、撃破としても数えられます（統計、実績、ドローンと P.E.T. の経験値）が、ドロップはなく、PvE ポイントも加算されません。

## 数値 {#the-numbers}

群れの艦の3つのワールドでの数値です（[ワールド](/wiki/05-Swarms/Swarms.md#the-worlds)）。

<!-- tesseract-members:begin -->
<!-- Generated from server/Resources/Swarms.json (and Rockets.json, Values/ranking-config.json, Data/Seeds/items.json) by scripts/swarms-wiki.sh: don't edit by hand. -->

### Tesseract

土台は Crystalys で、船体はその1,250%です。武器はなく、シールドと速度は独自の値です。

| | Alpha | Beta | Gamma |
| :--- | ---: | ---: | ---: |
| 船体 | {{guide:vitals.hull@Tesseract#1}} | {{guide:vitals.hull@Tesseract#2}} | {{guide:vitals.hull@Tesseract#3}} |
| シールド | {{guide:vitals.shield@Tesseract#1}} | {{guide:vitals.shield@Tesseract#2}} | {{guide:vitals.shield@Tesseract#3}} |
| レーザーのダメージ （毎秒1斉射） | なし | なし | なし |
| 速度 | {{guide:vitals.speed@Tesseract#1}} | {{guide:vitals.speed@Tesseract#2}} | {{guide:vitals.speed@Tesseract#3}} |
| レーザーの射程 | – | – | – |
| 索敵範囲 | 攻撃時のみ | 攻撃時のみ | 攻撃時のみ |
| 毎秒の修復量（5秒 ダメージなしの後、船体が先でシールドが後） | 125,000 | 187,500 | 250,000 |
| クレジット | {{guide:spoils.pay.credits@Tesseract#1}} | {{guide:spoils.pay.credits@Tesseract#2}} | {{guide:spoils.pay.credits@Tesseract#3}} |
| Thulium | {{guide:spoils.pay.thulium@Tesseract#1}} | {{guide:spoils.pay.thulium@Tesseract#2}} | {{guide:spoils.pay.thulium@Tesseract#3}} |
| 経験値（XP） | {{guide:spoils.pay.experience@Tesseract#1}} | {{guide:spoils.pay.experience@Tesseract#2}} | {{guide:spoils.pay.experience@Tesseract#3}} |
| 名誉 | {{guide:spoils.pay.honor@Tesseract#1}} | {{guide:spoils.pay.honor@Tesseract#2}} | {{guide:spoils.pay.honor@Tesseract#3}} |
| 撃破1回あたりの PvE ポイント | 42 | 42 | 42 |

**報酬を受け取る陣営で取り分を得た全パイロットへのドロップ**：それぞれに1つ、本人だけのコンテナ。中身はこの数量の本人の取り分です。

| アイテム |
| :--- |
| {{guide:spoils.box@Tesseract#1;Tesseract#2;Tesseract#3}} |

### Facet

土台は Seeker で、船体はその2,500%、レーザーのダメージはその556%です。シールドと速度と射程は独自の値です。

| | Alpha | Beta | Gamma |
| :--- | ---: | ---: | ---: |
| 船体 | {{guide:vitals.hull@Facet#1}} | {{guide:vitals.hull@Facet#2}} | {{guide:vitals.hull@Facet#3}} |
| シールド | {{guide:vitals.shield@Facet#1}} | {{guide:vitals.shield@Facet#2}} | {{guide:vitals.shield@Facet#3}} |
| レーザーのダメージ （毎秒1斉射） | {{guide:vitals.dps@Facet#1}} | {{guide:vitals.dps@Facet#2}} | {{guide:vitals.dps@Facet#3}} |
| 速度 | {{guide:vitals.speed@Facet#1}} | {{guide:vitals.speed@Facet#2}} | {{guide:vitals.speed@Facet#3}} |
| レーザーの射程 | 900 | 900 | 900 |
| 索敵範囲 | 攻撃時のみ | 攻撃時のみ | 攻撃時のみ |
| クレジット | {{guide:spoils.pay.credits@Facet#1}} | {{guide:spoils.pay.credits@Facet#2}} | {{guide:spoils.pay.credits@Facet#3}} |
| Thulium | {{guide:spoils.pay.thulium@Facet#1}} | {{guide:spoils.pay.thulium@Facet#2}} | {{guide:spoils.pay.thulium@Facet#3}} |
| 経験値（XP） | {{guide:spoils.pay.experience@Facet#1}} | {{guide:spoils.pay.experience@Facet#2}} | {{guide:spoils.pay.experience@Facet#3}} |
| 名誉 | {{guide:spoils.pay.honor@Facet#1}} | {{guide:spoils.pay.honor@Facet#2}} | {{guide:spoils.pay.honor@Facet#3}} |
| 撃破1回あたりの PvE ポイント | 0 | 0 | 0 |

**ドロップ**：なし。撃破で支払われるのはクレジット、Thulium、経験値、名誉だけです。

<!-- tesseract-members:end -->
