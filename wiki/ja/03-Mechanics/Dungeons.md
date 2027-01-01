<!-- wiki-i18n source: 2f87816823bffe40 -->
<!-- wiki-i18n title: ダンジョン -->
# ダンジョン {#dungeons}

<!-- wiki-search: dungeon; dungeons; gate; gates; clan gate; clan gates; clan dungeon; summon; warlord; gate warlord; boss; maze; loot zone; chest; card; vote; stage; instance; gate delta; gate epsilon; gate zeta; gate eta; gate theta; gate iota; gate goombah; gate pirate; gate crystalys; portal; clan portal; join; clan gate alerts; clan dungeon window; clan dungeon alerts; dungeon goombah; dungeon pirate; dungeon crystalys; dungeon warlord; 75 percent; three quarters; start room; fog; guards; locked room; boss room; booster; boosters; swarm assist; focus most wanted; zone of chaos; rocket barrage; ダンジョン; ダンジョン; ウォーロード; 迷路; ステージ; 戦利品ゾーン; カード; ポータル; クランポータル; ブースター; 霧; 番人; スタートルーム; 施錠された部屋; 群れの支援; カオスゾーン; クランのダンジョン通知; クランダンジョン; クランダンジョン通知; 4分の3; 75パーセント; radiation donut; donut; 放射線ドーナツ -->

**ダンジョン**は、最奥に**ウォーロード**が待つ、閉ざされた迷路です（0.5.2より前は、ゲーム内でゲートと呼ばれていました）。[クラン](/wiki/03-Mechanics/Clans.md)の副リーダーまたはリーダーがダンジョンを開き、クランバンクから代金を支払うと、クランのメンバーが1つの[グループ](/wiki/03-Mechanics/Groups.md)として一緒に飛び込みます。迷路のエイリアンを突破し、戦利品ゾーンを開いてそれぞれからカードを1枚選び、ウォーロードを倒します。全員が1つのグループとして飛ぶため、ロケットの範囲ダメージはグループにも及びます。Ember、Scatter、N.U.K.E. の爆発と、N.U.K.E. が残す放射線ゾーンは、あなたとグループのメンバーに、他の艦に与える量の半分のダメージを与えます。どこへ撃つか注意してください（[グループ](/wiki/03-Mechanics/Groups.md#rules-of-engagement)を参照）。戦闘に参加したパイロットには、ウォーロードを倒した時点で、後述の上限の範囲内で報酬が支払われます。ダンジョンはクランページの**ダンジョン**タブにあります。

ダンジョンはエイリアンだけと戦う場所です。中ではクランの仲間を含め、誰も攻撃できません。エイリアンは、モデルとなったゲーム内のエイリアンと同じように、倒れたときに報酬を支払います（[エイリアンの報酬](#what-the-aliens-pay)）。クリアの報酬はウォーロードのものなので、それを受け取る唯一の方法は、ウォーロードが倒れるときに戦闘に参加していることです。

ダンジョンは[ソロゲート](/wiki/03-Mechanics/Solo-Gates.md)とは別物です。ソロゲートは自分だけが飛び込むアリーナで、エネルギーマテリアライザーで見つけたパーツで開きます。ルール、報酬、制限はそれぞれ別です。

## 概要 {#at-a-glance}

<!-- dungeons-glance:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **開放**：シーズン 1 日目から
- **ダンジョンを開けられる人**：副リーダーまたはリーダー。代金はクランバンクから支払われる
- **グループ**：クランのメンバー3～10人、1つのグループで
- **1日のダンジョン数**：1クランにつきUTCの1日あたり6回、同時に開けられるのは1つ
- **同時に存在するダンジョン**：1つのワールドに6つ
- **マップ**：Gate Delta, Gate Epsilon, Gate Zeta, Gate Eta, Gate Theta, Gate Iota
- **迷路**：8種類。ダンジョンを開くときに1つが選ばれる
- **ボスルーム**：CrystalysとそのTwinの75%を倒し（端数は切り上げ）、すべての戦利品ゾーンを制圧すると開く
- **集合**：集合と開始まで10分。誰も開始しなかったダンジョンは閉じ、代金はクランバンクに戻る
- **制限時間**：開始からステージ1: 95分, ステージ2: 130分, ステージ3: 165分, 汚染ダンジョン: 200分。時間切れになるとダンジョンは失敗し、クリア報酬は支払われない
- **無人**：3分の間、中に誰もいないダンジョンは失敗する
- **ウォーロード撃破後**：ダンジョンは、中にいるパイロットのために2分開いたままになる
- **再入場**：退出した、または撃破されたパイロットは、20秒以上の間隔を空ければ何度でも戻ってこられる

<!-- dungeons-glance:end -->

## 挑戦の流れ {#how-a-run-goes}

1. **召喚。** ダンジョンタブで、[副リーダーまたはリーダー](/wiki/03-Mechanics/Clans.md#hierarchy-roles)がステージを選び、**召喚**を押します。代金は[クランバンク](/wiki/03-Mechanics/Clans.md#clan-economy-taxation)から引かれ、ダンジョンには上の一覧のマップのどれかが割り当てられます。誰も開始しなかったダンジョンは閉じ、代金はバンクに戻ります。
2. **入る。** クランのメンバーは、飛行中にクランウィンドウで**入る**を押すか、クランポータルでジャンプするか、通知カードの**参加**を押します（「入るには」を参照）。全員がスタートルームに着き、中にいるパイロットがダンジョンのグループになります。
3. **開始。** スタートルームは迷路の一方の端にある小さな部屋で、ダンジョンが集まっている間、その扉は閉じています。中にエイリアンはいないので、安全に待てます。ダンジョンが待っているパイロット全員が中にそろい、グループが十分な人数になると、ダンジョンは**自動で開始**します。待つのは、オンラインで離席しておらず、中に入ったパイロットのグループにいるクランのメンバーで、グループが満員になるとすぐに開始します。ダンジョンを開いたパイロットか役員は、**開始**を押して、中にいるパイロットだけで、人数が足りていれば早く始められます。離れたパイロットは、もう待たれません。まだ中に入っておらず、グループを抜けた、またはオフラインになったパイロットも、同じく待たれません。ダンジョンが開始すると扉は開いたままになり、その後に戻れるのは、すでに中にいたパイロットだけです。
4. **迷路を突破する。** 迷路の一方の端から入ると、反対の端で、施錠された部屋でウォーロードが待っています。迷路は暗く、見えるのはグループが探索した場所と、グループの船の近くだけです。エイリアンは通路で群れになって待っていて、パイロットが群れのいる通路の区画に飛び込んだ瞬間に群れが出てきて、迷路の中でグループを追い回します。
5. **戦利品ゾーンを開く。** 迷路の中のリングがゾーンを示します。ゾーンを守り切ると、グループはカードに投票し、そのカードはウォーロードの報酬と一緒に支払われます。ウォーロードの部屋の扉は、すべてのゾーンを制圧するまで開きません。
6. **ボス部屋の施錠を解く。** 迷路のCrystalysとそのTwinの4分の3を倒し、すべての戦利品ゾーンを制圧すると、ウォーロードの部屋の扉が開きます。それまで、ウォーロードにダメージは通りません。ほかのエイリアンはそのまま残り、そちらも倒せます。
7. **ウォーロードを倒す。** シールドと船体を削り、アビリティに対処します。倒れるとダンジョンはクリアです。
8. **報酬を受け取る。** 報酬はウォーロードが倒れた瞬間に支払われます。ダンジョンは中にいるパイロットのために少しの間開いたままになり、その後閉じます。

## 入るには {#entering}

ダンジョンに入るには、**飛行中の船**が必要です。まず**プレイ**を押してからクランウィンドウを開いてください。さらに、クランのメンバーが十分にそろった[グループ](/wiki/03-Mechanics/Groups.md)も必要です。ステージが求める**レベル**を満たしている必要があり、すでに別のダンジョンの中にいてはいけません。ダンジョンのパーティには人数の上限があり、満員になると誰も入れません。

ダンジョンを開くのは副リーダーかリーダーで、クランが同時に開けるのは1つだけ、1日に開ける数にも上限があります。クランバンクに代金が必要です。クランは、1つ前のステージをクリアして初めて次のステージを開けます。

ダンジョンの中ではワールドを変更できず、Jump CPU と Base CPU は動作しません。クランダンジョンウィンドウの**退出**ボタンで外に出られます。先に確認を求められますが、ウォーロードがすでに倒れていれば、確認なしですぐに出られます。退出したパイロットや撃破されたパイロットは、再び飛び込めます。何回まで戻れるか、戻る間にどれだけ待つかは、**概要**の一覧に書かれています。

### クランポータルと通知 {#the-clan-portal-and-the-call}

ダンジョンが開かれると、クランはそのダンジョン用の**ポータル**を、各企業のホームマップ（`M-1`、`T-1`、`G-1`）の、ステーションのセーフゾーンから少し離れた場所に受け取ります。見えるのはクランのパイロットだけで、ほかの人にはそこにありません。専用のセーフゾーンはありません。近くまで飛んで、ほかのポータルと同じようにジャンプすると、**入る**の規則に従ってダンジョンの中へ運ばれます。つまり、飛行中の船、クランのメンバーが十分にいるグループ、ステージのレベル、そしてグループの空きが必要です。ダンジョンが開始したあとは、すでに中にいたパイロットだけが使えます。ポータルは、ダンジョンが終わると消えます。

クランのダンジョンが集まっていて、あなたが別の場所を飛んでいるとき、**通知**が届きます。飛行画面の上部のカードと、音です。誰がダンジョンを開いたか、中に何人のパイロットがいるか、ダンジョンがあとどれくらい開いているかが書かれています。**参加**を押すと、ダンジョンタブの**入る**と同じように中へ飛べて、ダンジョンを出ると船は元の場所に戻ります。グループの人数が足りないうちは、参加は灰色です。**今はしない**を押すと、そのダンジョンのカードは隠れます。グループがすでに中にいてダンジョンがあなたを待っているときは、カードにそう書かれます。カードが届くのは、飛行中のクランのパイロット（ステーションにドックしている人には届きません）で、ステージが求めるレベルを満たしている人です。カードと音は、設定 › 一般 › グループの**クランのダンジョン通知**でオフにできます。

### クランダンジョンウィンドウ {#the-clan-dungeon-window}

ダンジョンの中では、挑戦に専用のウィンドウ**クランダンジョン**があります。経過した時間と残り時間、飛んでいるエイリアンの数と撃破した数、グループが今すべきこと（迷路を探索する、ゾーンを守る、ボスを見つける、CrystalysとそのTwinの4分の3を倒してすべての戦利品ゾーンを制圧する、ウォーロードを倒す）、ゾーンにいる間の維持バー、ウォーロードのアビリティとそのカウントダウン、そして**退出**ボタンが表示されます。ほかのウィンドウと同じウィンドウです。タイトルバーでドラッグでき、隅の赤いライトで閉じられます。ダンジョンに入ると自動で開き、ダンジョンごとに1回だけです。閉じると、次のダンジョンまで閉じたままです。ダンジョンの中にいる間は、ツールバーに**クランダンジョン**ボタンがあります。ウィンドウを閉じている間、まもなく始まる、または作動中のウォーロードのアビリティは、名前とカウントダウンの付いた1行の帯として表示されます。帯をクリックするとウィンドウがもう一度開きます。 報酬の投票やブースターの選択が開いていて、そのウィンドウが閉じている間は、クランダンジョンウィンドウにその行があり、カウントダウンと、もう一度開く**選ぶ**ボタンが表示されます。

## ステージ {#the-stages}

ダンジョンにはステージがあり、ステージが難易度です。ステージが高いほどエイリアンは頑丈で強く攻撃し、報酬も増えます。表の倍率はエイリアンのものです。ダメージとは、そのレーザーとロケットのことです。ウォーロードは表に従わず、ステージごとに独自の数値があり、さらに下にあります。表には、ステージが最初のステージと比べて何倍のエイリアンを送り出すかも書かれています。**代金**は、ダンジョンが開かれるときにクランバンクから引かれます。

<!-- dungeons-stages:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| ステージ | 必要条件 | エイリアンの船体とシールド | エイリアンの数 | エイリアンのダメージ | ダンジョンの価格（クレジット、クランバンクから） |
| :--- | :--- | ---: | ---: | ---: | ---: |
| **ステージ1** | レベル6以上 | ×1 | ×1 | ×1 | 500,000 |
| **ステージ2** | レベル7以上 | ×1.5 | ×1 | ×1.5 | 1,000,000 |
| **ステージ3** | レベル8以上 | ×2 | ×1 | ×2 | 2,000,000 |
| **汚染ダンジョン** | レベル9以上 | ×2.5 | ×1 | ×4 | 4,000,000 |

<!-- dungeons-stages:end -->

## 迷路 {#the-maze}

各ダンジョンは専用のマップにある閉じた迷路で、上の一覧のマップのどれかであり、迷路は数種類のレイアウトのひとつです。迷路はマップ全体を端から端まで埋めます。頑丈な壁で仕切られた部屋と通路の格子です。船は壁を通り抜けられず、壁は弾も防ぐので、遮蔽物になります。メテオは上から落ちてくるので、壁では止まりません。

**部屋と扉。** 着地するスタートルームと、反対の端にあるウォーロードの部屋には、それぞれ扉があります。閉じた扉は、船にも弾にもエイリアンにも壁です。スタートの扉は、ダンジョンが開始すると開きます。ウォーロードの扉は、CrystalysとそのTwinの4分の3が倒され、すべての戦利品ゾーンが制圧されるまで施錠されたままです（[施錠された部屋](#the-locked-room)を参照）。その間にある迷路には、戦利品ゾーンごとに戦利品の部屋があります。

**霧。** 迷路は暗いです。飛行中に見える壁とエイリアンは、グループが通った場所と、グループの各船のすぐ周りだけです。仲間のひとりが入ると、その部屋は探索済みになります。ミニマップも同じです。グループが探索するにつれて埋まっていくフロア全体の地図で、入口、ウォーロードの扉、見つけたゾーン、そして見つけたあとのウォーロードが表示されます。自分のグループのパイロットは常に表示されます。

## エイリアン {#the-aliens}

4種類のエイリアンが迷路を守っています。通路で群れになって待っていて、部屋にいることはなく、パイロットが群れのいる通路の区画に飛び込んだ瞬間に群れが出てきます。パイロットが一度も行っていない場所にはマップ上に何もないので、あなたがたどり着く前に、壁の向こうの迷路の奥に群れが立っていることはありません。群れは空きを待ちません。すでに何体が出ていても、同じ瞬間にマップ上に現れます。通路の1つの区画にいる群れは1つだけなので、飛び込んだ区画で出会うのは1つの群れで、複数の群れの合計ではありません（十人のグループでは群れの数が区画の数より多く、その場合は1つの区画に2つの群れがいて、両方とも出てきます）。出てきた群れはあなたを待たず、迷路の中でグループを追い回します。全員を見失った群れは、出てきた場所に戻って回復します。群れが出てくるのは1回だけです。倒した群れは戻らず、飛び去って離れた群れはマップ上に残ります。戦利品ゾーンの波は別です。ダンジョンが同時に空中に出すエイリアンの数には上限があり、その数はグループの人数に応じて増えます。そのため、上限を超える波は空きを待ち、倒した群れの分だけ次の波が入れます。グループが大きいほどエイリアンは比例して増え、小さいほど減りますが、各種類のエイリアンが1体を下回ることはありません。

<!-- dungeons-population:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| エイリアン（5人のグループの場合） | ステージ1 | ステージ2 | ステージ3 | 汚染ダンジョン |
| :--- | ---: | ---: | ---: | ---: |
| Dungeon Goombah | 156 | 156 | 156 | 156 |
| Dungeon Pirate | 34 | 34 | 34 | 34 |
| Dungeon Crystalys | 34 | 34 | 34 | 34 |
| Dungeon Crystalys Twin | 11 | 11 | 11 | 11 |
| 合計 | 235 | 235 | 235 | 235 |
| ボスルームを開くのに必要な数 | 34 | 34 | 34 | 34 |
| 戦利品ゾーンの波 | 12 × Dungeon Goombah と 1 × Dungeon Crystalys | 12 × Dungeon Goombah と 1 × Dungeon Crystalys | 12 × Dungeon Goombah と 1 × Dungeon Crystalys | 12 × Dungeon Goombah と 1 × Dungeon Crystalys |

- **戦利品ゾーンの波が空きを待つ条件**：グループのパイロット1人あたり10体、または合計70体が生きているとき

<!-- dungeons-population:end -->

種類ごとの数値です。船体とシールドは、通常の値に列のステージの倍率を掛けたものです。

<!-- dungeons-enemies:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

### Dungeon Goombah

- **見た目**：Goombah
- **群れの規模**：6
- **報酬と戦利品の基準**：Goombah

|  | ステージ1 | ステージ2 | ステージ3 | 汚染ダンジョン |
| :--- | ---: | ---: | ---: | ---: |
| 船体 | {{guide:vitals.hull@Dungeon Goombah}} | {{guide:vitals.hull*1.5@Dungeon Goombah}} | {{guide:vitals.hull*2@Dungeon Goombah}} | {{guide:vitals.hull*2.5@Dungeon Goombah}} |
| シールド | {{guide:vitals.shield@Dungeon Goombah}} | {{guide:vitals.shield*1.5@Dungeon Goombah}} | {{guide:vitals.shield*2@Dungeon Goombah}} | {{guide:vitals.shield*2.5@Dungeon Goombah}} |
| レーザーのダメージ （毎秒1斉射） | {{guide:vitals.dps@Dungeon Goombah}} | {{guide:vitals.dps*1.5@Dungeon Goombah}} | {{guide:vitals.dps*2@Dungeon Goombah}} | {{guide:vitals.dps*4@Dungeon Goombah}} |
| 速度 | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} |
| レーザーの射程 | 800 | 800 | 800 | 800 |
| 索敵範囲 | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} |
| 報酬と戦利品（元の何倍か） | ×1 | ×1.5 | ×2 | ×2.5 |
| 撃破ごとのクレジット | {{guide:spoils.pay.credits@Goombah#1}} | {{guide:spoils.pay.credits*1.5@Goombah#1}} | {{guide:spoils.pay.credits*2@Goombah#1}} | {{guide:spoils.pay.credits*2.5@Goombah#1}} |
| 撃破ごとのThulium | {{guide:spoils.pay.thulium@Goombah#1}} | {{guide:spoils.pay.thulium*1.5@Goombah#1}} | {{guide:spoils.pay.thulium*2@Goombah#1}} | {{guide:spoils.pay.thulium*2.5@Goombah#1}} |
| 撃破ごとの経験値 | {{guide:spoils.pay.experience@Goombah#1}} | {{guide:spoils.pay.experience*1.5@Goombah#1}} | {{guide:spoils.pay.experience*2@Goombah#1}} | {{guide:spoils.pay.experience*2.5@Goombah#1}} |
| 撃破ごとの名誉 | {{guide:spoils.pay.honor@Goombah#1}} | {{guide:spoils.pay.honor*1.5@Goombah#1}} | {{guide:spoils.pay.honor*2@Goombah#1}} | {{guide:spoils.pay.honor*2.5@Goombah#1}} |

### Dungeon Pirate

- **見た目**：Pirate Boss
- **群れの規模**：2
- **報酬と戦利品の基準**：Pirate Boss
- **ロケット**：5秒ごとに直進ロケット1発、射程1,100ユニット

|  | ステージ1 | ステージ2 | ステージ3 | 汚染ダンジョン |
| :--- | ---: | ---: | ---: | ---: |
| 船体 | {{guide:vitals.hull@Dungeon Pirate}} | {{guide:vitals.hull*1.5@Dungeon Pirate}} | {{guide:vitals.hull*2@Dungeon Pirate}} | {{guide:vitals.hull*2.5@Dungeon Pirate}} |
| シールド | {{guide:vitals.shield@Dungeon Pirate}} | {{guide:vitals.shield*1.5@Dungeon Pirate}} | {{guide:vitals.shield*2@Dungeon Pirate}} | {{guide:vitals.shield*2.5@Dungeon Pirate}} |
| レーザーのダメージ （毎秒1斉射） | {{guide:vitals.dps@Dungeon Pirate}} | {{guide:vitals.dps*1.5@Dungeon Pirate}} | {{guide:vitals.dps*2@Dungeon Pirate}} | {{guide:vitals.dps*4@Dungeon Pirate}} |
| ロケットのダメージ | {{guide:behaviour.ability:rocket.damage@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*1.5@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*2@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*4@Dungeon Pirate}} |
| 速度 | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} |
| レーザーの射程 | 700 | 700 | 700 | 700 |
| 索敵範囲 | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} |
| 報酬と戦利品（元の何倍か） | ×1 | ×1.5 | ×2 | ×2.5 |
| 撃破ごとのクレジット | {{guide:spoils.pay.credits@Pirate Boss#1}} | {{guide:spoils.pay.credits*1.5@Pirate Boss#1}} | {{guide:spoils.pay.credits*2@Pirate Boss#1}} | {{guide:spoils.pay.credits*2.5@Pirate Boss#1}} |
| 撃破ごとのThulium | {{guide:spoils.pay.thulium@Pirate Boss#1}} | {{guide:spoils.pay.thulium*1.5@Pirate Boss#1}} | {{guide:spoils.pay.thulium*2@Pirate Boss#1}} | {{guide:spoils.pay.thulium*2.5@Pirate Boss#1}} |
| 撃破ごとの経験値 | {{guide:spoils.pay.experience@Pirate Boss#1}} | {{guide:spoils.pay.experience*1.5@Pirate Boss#1}} | {{guide:spoils.pay.experience*2@Pirate Boss#1}} | {{guide:spoils.pay.experience*2.5@Pirate Boss#1}} |
| 撃破ごとの名誉 | {{guide:spoils.pay.honor@Pirate Boss#1}} | {{guide:spoils.pay.honor*1.5@Pirate Boss#1}} | {{guide:spoils.pay.honor*2@Pirate Boss#1}} | {{guide:spoils.pay.honor*2.5@Pirate Boss#1}} |

### Dungeon Crystalys

- **見た目**：Crystalys
- **群れの規模**：2
- **報酬と戦利品の基準**：Crystalys

|  | ステージ1 | ステージ2 | ステージ3 | 汚染ダンジョン |
| :--- | ---: | ---: | ---: | ---: |
| 船体 | {{guide:vitals.hull@Dungeon Crystalys}} | {{guide:vitals.hull*1.5@Dungeon Crystalys}} | {{guide:vitals.hull*2@Dungeon Crystalys}} | {{guide:vitals.hull*2.5@Dungeon Crystalys}} |
| シールド | {{guide:vitals.shield@Dungeon Crystalys}} | {{guide:vitals.shield*1.5@Dungeon Crystalys}} | {{guide:vitals.shield*2@Dungeon Crystalys}} | {{guide:vitals.shield*2.5@Dungeon Crystalys}} |
| レーザーのダメージ （毎秒1斉射） | {{guide:vitals.dps@Dungeon Crystalys}} | {{guide:vitals.dps*1.5@Dungeon Crystalys}} | {{guide:vitals.dps*2@Dungeon Crystalys}} | {{guide:vitals.dps*4@Dungeon Crystalys}} |
| 速度 | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} |
| レーザーの射程 | 900 | 900 | 900 | 900 |
| 索敵範囲 | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} |
| 報酬と戦利品（元の何倍か） | ×1 | ×1.5 | ×2 | ×2.5 |
| 撃破ごとのクレジット | {{guide:spoils.pay.credits@Crystalys#1}} | {{guide:spoils.pay.credits*1.5@Crystalys#1}} | {{guide:spoils.pay.credits*2@Crystalys#1}} | {{guide:spoils.pay.credits*2.5@Crystalys#1}} |
| 撃破ごとのThulium | {{guide:spoils.pay.thulium@Crystalys#1}} | {{guide:spoils.pay.thulium*1.5@Crystalys#1}} | {{guide:spoils.pay.thulium*2@Crystalys#1}} | {{guide:spoils.pay.thulium*2.5@Crystalys#1}} |
| 撃破ごとの経験値 | {{guide:spoils.pay.experience@Crystalys#1}} | {{guide:spoils.pay.experience*1.5@Crystalys#1}} | {{guide:spoils.pay.experience*2@Crystalys#1}} | {{guide:spoils.pay.experience*2.5@Crystalys#1}} |
| 撃破ごとの名誉 | {{guide:spoils.pay.honor@Crystalys#1}} | {{guide:spoils.pay.honor*1.5@Crystalys#1}} | {{guide:spoils.pay.honor*2@Crystalys#1}} | {{guide:spoils.pay.honor*2.5@Crystalys#1}} |

### Dungeon Crystalys Twin

- **見た目**：Crystalys（1.4倍の大きさ）
- **群れの規模**：1
- **報酬と戦利品の基準**：Crystalys

|  | ステージ1 | ステージ2 | ステージ3 | 汚染ダンジョン |
| :--- | ---: | ---: | ---: | ---: |
| 船体 | {{guide:vitals.hull@Dungeon Crystalys Twin}} | {{guide:vitals.hull*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.hull*2@Dungeon Crystalys Twin}} | {{guide:vitals.hull*2.5@Dungeon Crystalys Twin}} |
| シールド | {{guide:vitals.shield@Dungeon Crystalys Twin}} | {{guide:vitals.shield*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.shield*2@Dungeon Crystalys Twin}} | {{guide:vitals.shield*2.5@Dungeon Crystalys Twin}} |
| レーザーのダメージ （毎秒1斉射） | {{guide:vitals.dps@Dungeon Crystalys Twin}} | {{guide:vitals.dps*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.dps*2@Dungeon Crystalys Twin}} | {{guide:vitals.dps*4@Dungeon Crystalys Twin}} |
| 速度 | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} |
| レーザーの射程 | 900 | 900 | 900 | 900 |
| 索敵範囲 | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} |
| 報酬と戦利品（元の何倍か） | ×2 | ×3 | ×4 | ×5 |
| 撃破ごとのクレジット | {{guide:spoils.pay.credits*2@Crystalys#1}} | {{guide:spoils.pay.credits*3@Crystalys#1}} | {{guide:spoils.pay.credits*4@Crystalys#1}} | {{guide:spoils.pay.credits*5@Crystalys#1}} |
| 撃破ごとのThulium | {{guide:spoils.pay.thulium*2@Crystalys#1}} | {{guide:spoils.pay.thulium*3@Crystalys#1}} | {{guide:spoils.pay.thulium*4@Crystalys#1}} | {{guide:spoils.pay.thulium*5@Crystalys#1}} |
| 撃破ごとの経験値 | {{guide:spoils.pay.experience*2@Crystalys#1}} | {{guide:spoils.pay.experience*3@Crystalys#1}} | {{guide:spoils.pay.experience*4@Crystalys#1}} | {{guide:spoils.pay.experience*5@Crystalys#1}} |
| 撃破ごとの名誉 | {{guide:spoils.pay.honor*2@Crystalys#1}} | {{guide:spoils.pay.honor*3@Crystalys#1}} | {{guide:spoils.pay.honor*4@Crystalys#1}} | {{guide:spoils.pay.honor*5@Crystalys#1}} |

<!-- dungeons-enemies:end -->

## ウォーロード {#the-warlord}

ウォーロードは迷路の反対の端にある部屋で待っていて、倒れるとクリアの報酬が支払われます。ほかのエイリアンと違い、撃破そのものの報酬はありません。巨大に育った Crystalys です。船体とシールドはグループの人数に応じて大きくなり、入るパイロットが多いほど、比例して頑丈になります。扉が閉じていても開いていても、部屋から出ることはありません。部屋の壁の中にとどまり、通路を追い回すことはありません。外にいるパイロットは、部屋の端までしか引き寄せられず、開いた扉越しにも、レーザーが届くものなら何でも撃ちます。アビリティをランダムな順番に1つずつ使い、それぞれに独自のクールダウンがあります。 ステージ2からは、そのレーザーが2人のパイロットを同時に撃ちます。見えているいちばん近い2人が、それぞれ1斉射をまるごと受けます。

<!-- dungeons-boss:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **見た目**：Crystalys（3倍の大きさ）
- **シールド回復**：毎秒3,000、ダメージを受けない状態が15秒続いた後

|  | ステージ1 | ステージ2 | ステージ3 | 汚染ダンジョン |
| :--- | ---: | ---: | ---: | ---: |
| 船体 | {{guide:vitals.hull@Dungeon Warlord}} | {{guide:vitals.hull*1.5@Dungeon Warlord}} | {{guide:vitals.hull*2.5@Dungeon Warlord}} | {{guide:vitals.hull*3.5@Dungeon Warlord}} |
| シールド | {{guide:vitals.shield@Dungeon Warlord}} | {{guide:vitals.shield*1.5@Dungeon Warlord}} | {{guide:vitals.shield*2.5@Dungeon Warlord}} | {{guide:vitals.shield*3.5@Dungeon Warlord}} |
| レーザーのダメージ （毎秒1斉射） | {{guide:vitals.dps*0.875~1.125@Dungeon Warlord}} | 2人のパイロットそれぞれに{{guide:vitals.dps*1.3125~1.6875@Dungeon Warlord}} | 2人のパイロットそれぞれに{{guide:vitals.dps*1.75~2.25@Dungeon Warlord}} | 2人のパイロットそれぞれに{{guide:vitals.dps*2.45~3.15@Dungeon Warlord}} |
| 速度 | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} |
| レーザーの射程 | 1,100 | 1,100 | 1,100 | 1,100 |

上の船体とシールドは5人のグループの場合の値です。グループの人数に応じて増え、これはダンジョン開始時のグループのパイロット数に応じたウォーロードの船体とシールドの合計です。

| グループのパイロット数 | ステージ1 | ステージ2 | ステージ3 | 汚染ダンジョン |
| :--- | ---: | ---: | ---: | ---: |
| 3 | {{guide:vitals.hull*0.6@Dungeon Warlord}} + {{guide:vitals.shield*0.6@Dungeon Warlord}} | {{guide:vitals.hull*0.9@Dungeon Warlord}} + {{guide:vitals.shield*0.9@Dungeon Warlord}} | {{guide:vitals.hull*1.5@Dungeon Warlord}} + {{guide:vitals.shield*1.5@Dungeon Warlord}} | {{guide:vitals.hull*2.1@Dungeon Warlord}} + {{guide:vitals.shield*2.1@Dungeon Warlord}} |
| 4 | {{guide:vitals.hull*0.8@Dungeon Warlord}} + {{guide:vitals.shield*0.8@Dungeon Warlord}} | {{guide:vitals.hull*1.2@Dungeon Warlord}} + {{guide:vitals.shield*1.2@Dungeon Warlord}} | {{guide:vitals.hull*2@Dungeon Warlord}} + {{guide:vitals.shield*2@Dungeon Warlord}} | {{guide:vitals.hull*2.8@Dungeon Warlord}} + {{guide:vitals.shield*2.8@Dungeon Warlord}} |
| 5 | {{guide:vitals.hull@Dungeon Warlord}} + {{guide:vitals.shield@Dungeon Warlord}} | {{guide:vitals.hull*1.5@Dungeon Warlord}} + {{guide:vitals.shield*1.5@Dungeon Warlord}} | {{guide:vitals.hull*2.5@Dungeon Warlord}} + {{guide:vitals.shield*2.5@Dungeon Warlord}} | {{guide:vitals.hull*3.5@Dungeon Warlord}} + {{guide:vitals.shield*3.5@Dungeon Warlord}} |
| 6 | {{guide:vitals.hull*1.2@Dungeon Warlord}} + {{guide:vitals.shield*1.2@Dungeon Warlord}} | {{guide:vitals.hull*1.8@Dungeon Warlord}} + {{guide:vitals.shield*1.8@Dungeon Warlord}} | {{guide:vitals.hull*3@Dungeon Warlord}} + {{guide:vitals.shield*3@Dungeon Warlord}} | {{guide:vitals.hull*4.2@Dungeon Warlord}} + {{guide:vitals.shield*4.2@Dungeon Warlord}} |
| 7 | {{guide:vitals.hull*1.4@Dungeon Warlord}} + {{guide:vitals.shield*1.4@Dungeon Warlord}} | {{guide:vitals.hull*2.1@Dungeon Warlord}} + {{guide:vitals.shield*2.1@Dungeon Warlord}} | {{guide:vitals.hull*3.5@Dungeon Warlord}} + {{guide:vitals.shield*3.5@Dungeon Warlord}} | {{guide:vitals.hull*4.9@Dungeon Warlord}} + {{guide:vitals.shield*4.9@Dungeon Warlord}} |
| 8 | {{guide:vitals.hull*1.6@Dungeon Warlord}} + {{guide:vitals.shield*1.6@Dungeon Warlord}} | {{guide:vitals.hull*2.4@Dungeon Warlord}} + {{guide:vitals.shield*2.4@Dungeon Warlord}} | {{guide:vitals.hull*4@Dungeon Warlord}} + {{guide:vitals.shield*4@Dungeon Warlord}} | {{guide:vitals.hull*5.6@Dungeon Warlord}} + {{guide:vitals.shield*5.6@Dungeon Warlord}} |
| 9 | {{guide:vitals.hull*1.8@Dungeon Warlord}} + {{guide:vitals.shield*1.8@Dungeon Warlord}} | {{guide:vitals.hull*2.7@Dungeon Warlord}} + {{guide:vitals.shield*2.7@Dungeon Warlord}} | {{guide:vitals.hull*4.5@Dungeon Warlord}} + {{guide:vitals.shield*4.5@Dungeon Warlord}} | {{guide:vitals.hull*6.3@Dungeon Warlord}} + {{guide:vitals.shield*6.3@Dungeon Warlord}} |
| 10 | {{guide:vitals.hull*2@Dungeon Warlord}} + {{guide:vitals.shield*2@Dungeon Warlord}} | {{guide:vitals.hull*3@Dungeon Warlord}} + {{guide:vitals.shield*3@Dungeon Warlord}} | {{guide:vitals.hull*5@Dungeon Warlord}} + {{guide:vitals.shield*5@Dungeon Warlord}} | {{guide:vitals.hull*7@Dungeon Warlord}} + {{guide:vitals.shield*7@Dungeon Warlord}} |

<!-- dungeons-boss:end -->

### 施錠された部屋 {#the-locked-room}

ウォーロードの部屋の扉は、ダンジョンが開かれた瞬間から閉じていて、閉じている間はウォーロードにダメージは通りません。レーザーもロケットも爆発も届かず、アビリティも使いません。ダンジョンの生成時に作られた**CrystalysとそのTwinの4分の3**が倒されると（端数は切り上げ。上のエイリアンの表は5人のグループの場合を数えていて、最後の行が必要な数を示します）、扉は開いたままになります。扉は戦利品ゾーンも待ちます。**迷路のすべての戦利品ゾーンを制圧**しなければならず、ゾーンはホールドのバーが満ちて投票が開いた時点で制圧済みになります（[戦利品ゾーン](#loot-zones)を参照）。扉が開くのは、この両方がそろったときだけです。数えるのは、迷路の群れにいるCrystalysとTwinで、誰が倒しても数えます。群れはパイロットがその通路の区画に飛び込んで初めて出てくるので、扉を開けるには、グループが十分な数の群れを見つけなければなりません。ほかのエイリアン、戦利品ゾーンの波、ウォーロードが呼ぶ Goombah、ウォーロード自身は、扉の条件には数えません。

クランダンジョンウィンドウは部屋を開くためにあと何体を倒す必要があるかを数え、チップでウォーロードにダメージが通らないことを伝え、部屋の施錠が解けるとメッセージでお知らせします。まだ出てきていない群れは丸ごと数えられるので、グループは迷路でCrystalysとそのTwinを見つけ、その通路の区画に飛び込まなければなりません。**ほかのエイリアンは、扉が開いても消えません。**迷路に残り、パイロットがその通路の区画に飛び込むと出てきて、これまでどおり倒せます。ですから、望むグループはウォーロードと戦う前にすべて倒せます。ウィンドウのエイリアン数は、ダンジョンが作られたすべてのエイリアンまで数え続け、1体も残っていなければ満了になります。倒れたときに報酬を支払います（[エイリアンの報酬](#what-the-aliens-pay)）。ウォーロードが倒れたときにまだ生きているものはダンジョンとともに消えます。ミニマップでは、扉は施錠中は赤い線、開いているときは緑の線です。ダンジョンが罠になることはありません。扉が閉じたままのダンジョンも、制限時間で終わります。また、管理者は、行き詰まったダンジョンの部屋の施錠を解くことができます。ウィンドウは、倒すべきエイリアンの残りに加えて、制圧すべき戦利品ゾーンの残りも数え、ミニマップの扉のヒントは、扉が何を待っているかを示します。

### アビリティ {#its-abilities}

- ライフスティール オーラの**赤いリング**は、中にいるすべてのパイロットにダメージを与え、そのダメージでウォーロードを回復します。シールド吸収にも赤いリングがあり、中にいるパイロットのシールドを吸い取って、ウォーロードのシールドを充電します。どちらも、リングから出るか、壁の陰に入ってください。
- メテオ落下の**琥珀色のリング**は、少し後にメテオが落ちる場所を示します。動き続けて、落ちる前にリングから出てください。
- **お尋ね者への集中攻撃**は、ウォーロードに最も多くのダメージを与えたパイロットの船に金色のかぎ括弧を付け、続いている間、ウォーロードは毎秒その相手にもう1発撃ちます。狙いは変わらず、見えるいちばん近いパイロットを撃ち続けるので、印を付けられたパイロットがいちばん近い相手でもあれば、両方を受けます。追加の1発には遮るもののない射線とウォーロードのレーザーの射程が必要なので、壁か少しの距離があれば助かります。まだ誰もダメージを与えていない間は始まりません。
- **ロケット弾幕**は、ウォーロードに見えているすべてのパイロットに誘導ロケットを1発ずつ撃ち、続いている間は数秒おきにもう一巡します。途中の壁はロケットを止めます。リングが、ロケットがどのパイロットを追っているかを示します。EMP Charge やステルスで振り切れます。
- **群れの支援**は、ウォーロードが Goombah を呼ぶアビリティです。Goombah が生きている間、ウォーロードにはダメージが通らず、撃たず、ほかのアビリティも使いません。すべて倒してください。バナーが残りの数を数えます。1分が過ぎると、ウォーロードにまたダメージが通るようになり、残った Goombah はその場に残って戦い続けます。ボス部屋のために数えられず、何も支払いません。
- **カオスゾーン**は、ウォーロードの周りの地面にある紫のリングで、続いている間はウォーロードの行く先どこへでもついていきます。リングの中では誰も、レーザーでもロケットでも攻撃できませんが、修理、ステルス、飛行は使えます。ウォーロードとそのエイリアンはいつも通り撃ってきます。リングは効果が出る少し前に現れます。リングから出て、外にとどまってください。リングはウォーロードを追いかけます。リングの外のパイロットは、武器が届く範囲なら撃てます。
- **ファントムランス**は、ウォーロードを1秒間消します。ウォーロードは部屋の別の場所に、自分の幻影3体とともに戻ってきます。幻影が生きている間、幻影は見えているいちばん近いパイロットをウォーロードの斉射の半分の威力で撃ち、毎秒ウォーロードの船体とシールドを回復します（数値は能力の表にあります）。幻影には専用の船体があります。回復を止めるには幻影を破壊してください。幻影は報酬を支払わず、ウォーロードが倒れると一緒に消えます。幻影が生きている間でも、ウォーロードは破壊できます。
- **放射線ドーナツ**は、ウォーロードがこの能力を始めたときに立っていた場所の周りに、放射線のリングを3つ、ウォーロードから外側へ順に点灯させます。2つのリングの間には1〜2秒あります。各リングは点灯する少し前に両方の縁を示し、点灯すると中にいるパイロットを数秒間、船体から直接焼きます（時間と毎秒の船体の割合は能力の表にあります）。リングは次のリングが点灯しても消えません。2つのリング、そして高いステージでは3つすべてが同時に燃えることがあります。ウォーロードの周りの穴、リングの間の地面、最後のリングの外の地面は安全です。そこにとどまり、リングが点灯する前にリングから出てください。壁は放射線を止めず、ステルスでも防げません。放射線技術は線量を減らします。

<!-- dungeons-abilities:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| アビリティ | 予備動作 | 持続時間 | クールダウン | リングの半径（ユニット） | ウォーロードの最大回復量 |
| :--- | ---: | :--- | ---: | ---: | :--- |
| **ライフスティール オーラ** | 2秒 | 15秒 | 2分 | 900 | 船体とシールドの8% |
| **メテオ落下** | 1.5秒 | 3斉射、4秒間隔 | 2分 | 546 | – |
| **お尋ね者への集中攻撃** | 1秒 | 20秒 | 2分 | – | – |
| **ロケット弾幕** | 1.5秒 | 45秒 | 2分 | – | – |
| **シールド吸収** | 2秒 | 15秒 | 2分 | 900 | シールドの6% |
| **群れの支援** | 2秒 | 最大1分 | 3分 | – | – |
| **カオスゾーン** | 2秒 | 15秒 | 2分 | 900 | – |
| **ファントムランス** | 1.5秒 | 1秒 | 2分 | – | – |
| **放射線ドーナツ** | 1秒 | 最大10秒 | 75秒 | 2,150 | – |

| アビリティ | ステージ1 | ステージ2 | ステージ3 | 汚染ダンジョン |
| :--- | :--- | :--- | :--- | :--- |
| **ライフスティール オーラ** | 毎秒{{guide:behaviour.ability:lifesteal.drainPerSec@Dungeon Warlord}} | 毎秒{{guide:behaviour.ability:lifesteal.drainPerSec*1.25@Dungeon Warlord}} | 毎秒{{guide:behaviour.ability:lifesteal.drainPerSec*1.5@Dungeon Warlord}} | 毎秒{{guide:behaviour.ability:lifesteal.drainPerSec*1.75@Dungeon Warlord}} |
| **メテオ落下** | 1斉射につきメテオ6発、各{{guide:behaviour.ability:meteor.damage@Dungeon Warlord}} | 1斉射につきメテオ8発、各{{guide:behaviour.ability:meteor.damage*1.25@Dungeon Warlord}} | 1斉射につきメテオ10発、各{{guide:behaviour.ability:meteor.damage*1.5@Dungeon Warlord}} | 1斉射につきメテオ12発、各{{guide:behaviour.ability:meteor.damage*1.75@Dungeon Warlord}} |
| **お尋ね者への集中攻撃** | 最も多くダメージを与えたパイロットへの追加弾は1発あたり{{guide:vitals.dps*1.3125~1.6875@Dungeon Warlord}}、1秒ごとに1発 | 最も多くダメージを与えたパイロットへの追加弾は1発あたり{{guide:vitals.dps*1.96875~2.53125@Dungeon Warlord}}、1秒ごとに1発 | 最も多くダメージを与えたパイロットへの追加弾は1発あたり{{guide:vitals.dps*2.625~3.375@Dungeon Warlord}}、1秒ごとに1発 | 最も多くダメージを与えたパイロットへの追加弾は1発あたり{{guide:vitals.dps*3.675~4.725@Dungeon Warlord}}、1秒ごとに1発 |
| **ロケット弾幕** | 各パイロットにロケット1発{{guide:behaviour.ability:barrage.damageMin@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage@Dungeon Warlord}}、15秒ごとに1発 | 各パイロットにロケット1発{{guide:behaviour.ability:barrage.damageMin*1.25@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.25@Dungeon Warlord}}、15秒ごとに1発 | 各パイロットにロケット1発{{guide:behaviour.ability:barrage.damageMin*1.5@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.5@Dungeon Warlord}}、15秒ごとに1発 | 各パイロットにロケット1発{{guide:behaviour.ability:barrage.damageMin*1.75@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.75@Dungeon Warlord}}、15秒ごとに1発 |
| **シールド吸収** | 毎秒シールド{{guide:behaviour.ability:absorb.drainPerSec@Dungeon Warlord}} | 毎秒シールド{{guide:behaviour.ability:absorb.drainPerSec*1.25@Dungeon Warlord}} | 毎秒シールド{{guide:behaviour.ability:absorb.drainPerSec*1.5@Dungeon Warlord}} | 毎秒シールド{{guide:behaviour.ability:absorb.drainPerSec*1.75@Dungeon Warlord}} |
| **群れの支援** | Goombah 12体 | Goombah 18体 | Goombah 24体 | Goombah 30体 |
| **カオスゾーン** | リング内のパイロットは攻撃できません | リング内のパイロットは攻撃できません | リング内のパイロットは攻撃できません | リング内のパイロットは攻撃できません |
| **ファントムランス** | 幻影3体。各幻影はウォーロードの斉射の50%を撃ち、生きている間はウォーロードを毎秒、船体50,000・シールド50,000回復します | 幻影3体。各幻影はウォーロードの斉射の50%を撃ち、生きている間はウォーロードを毎秒、船体50,000・シールド50,000回復します | 幻影3体。各幻影はウォーロードの斉射の50%を撃ち、生きている間はウォーロードを毎秒、船体50,000・シールド50,000回復します | 幻影3体。各幻影はウォーロードの斉射の50%を撃ち、生きている間はウォーロードを毎秒、船体50,000・シールド50,000回復します |
| **放射線ドーナツ** | リング3個を順に点灯。各リングは2秒燃え、毎秒パイロットの船体の8%を奪います | リング3個を順に点灯。各リングは3秒燃え、毎秒パイロットの船体の8%を奪います | リング3個を順に点灯。各リングは4.5秒燃え、毎秒パイロットの船体の8%を奪います | リング3個を順に点灯。各リングは6秒燃え、毎秒パイロットの船体の8%を奪います |

<!-- dungeons-abilities:end -->

### その3つの段階 {#its-three-steps}

<!-- mob-ladder:begin -->
<!-- Generated from server/Resources/MobAbilities.json (and the client's locales/<language>/mobs.toml) by scripts/mob-abilities-wiki.sh: don't edit by hand. -->

Warlord には三つの段階があります([しくみ](/wiki/03-Mechanics/Special-Abilities.md#the-bosses-three-steps))。それぞれ一度だけ起こります。

- **三分の二を切ると**: 能力と能力の間隔が4秒に、待機時間が×0.75になります。
- **三分の一を切ると**: 間隔が2秒に、待機時間が×0.5になり、ダメージが×1.25になります。無料のMeteor一斉射撃を一度行い、Swarmは120秒より短い間隔では戻りません。
- **段階ごとの小休止。** 段階が始まると、Warlord は3秒の間ダメージを受けません。

<!-- mob-ladder:end -->

## 戦利品ゾーン {#loot-zones}

迷路の床のリングは、グループが見つけた戦利品ゾーンを示します。リングの中にしばらく立つとゾーンが目を覚まし、エイリアンの波が向かってきます。そこでグループはゾーンを**守る**必要があります。バーがいっぱいになるまで、パイロットを中に残してください。リングの中のパイロットが多いほど、バーは速く埋まります。バーの横の数字が何倍速いかを示し、下の表に所要時間があります。リングの中に十分な数のエイリアンがいるとバーが止まり（下の一覧に数があります）、誰も中にいない間は戻っていくので、先に波を片付けましょう。ゾーンが開くと、グループは3枚の異なるカードを見て、1枚に**投票**します。ゾーンが開くのは1回だけで、その波は二度と来ません。 投票は画面の右側にある専用の小さなウィンドウで、報酬ごとに1行あります。画像、名前、もらえる数、得票数が並びます。行にポインターを合わせると、それが何で、誰がもらえるかが読めます。行を押すとその報酬に投票でき、別の行を押すと投票を変えられます。ウィンドウは投票のたびに自動で開き、戦闘をさえぎらないので、グループが選んでいる間も飛び続けられます。好きな場所へドラッグするか、赤いライトで閉じてください。クランダンジョンウィンドウの**選ぶ**ボタンでもう一度開けます。ウィンドウを閉じている間も、あなたの票は有効で、カウントダウンも進みます。

<!-- dungeons-zones:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **戦利品ゾーン**：どの迷路にも6か所
- **半径**：450ユニット
- **起動**：2秒の間リングの中に立つ
- **確保**：30秒の間、パイロットをリングの中に留める。リング内にエイリアンが3体以上いる間は進行が止まり、誰もいない間は戻っていく
- **選択**：グループの投票時間は45秒。居合わせた全パイロットが投票するか、1枚のカードが過半数の票を得ると早く終わる

リングの中のパイロットが多いほど、ゾーンは速く確保できます。ゾーンの確保にかかる時間：

| リング内のパイロット数 | ゾーンの確保にかかる時間 |
| :--- | ---: |
| 1 | 30秒 |
| 2 | 20秒 |
| 3 | 15秒 |
| 4 | 12秒 |
| 5人以上 | 10秒 |

<!-- dungeons-zones:end -->

### ブースター {#boosters}

ステージ2と3では、ダンジョンのエイリアンを倒すことでグループがブースターを得ます。ブースターはエイリアン全体の十分の一を倒すごとに落ちます。十分の一を倒したとき、次に十分の二、と続けてすべてを倒すときまで、合わせて十回です。ダンジョンの生成時に作られたエイリアンはすべて数えられ、誰が倒しても構いません（クランダンジョンウィンドウの、倒したエイリアンの数と同じです）。戦利品ゾーンの波とウォーロードが呼ぶエイリアンは数えられないので、ゾーンからブースターは出ません。落ちるたびに、各パイロットは、ゲームが5つの中からランダムに引いた3つの中から自分用の一時的なブースターを選ぶための、1分の半分の時間のウィンドウを得ます。種類は次の5つです。**ダメージ**（レーザーが強く当たる）、**HP**（船の船体が増える）、**シールド**（船のシールドが増える）、**速度**（船が速く飛ぶ）、**シールドリチャージ**（シールドが速く回復する）。カードを押して選んでください。時間内に答えないと、ゲームがHPを選びます。HPが3つの中にないときは、最初の1つを選びます。1回の選択はステージ3で3%、ステージ2で1.5%の価値があるので、十回の選択は、種類にかかわらず、ステージ3で最大三十パーセント、ステージ2で十五パーセントまで積み上がります。ステージ1にはブースターがありません。 3つのブースターは、報酬の投票と同じように、専用の小さなウィンドウの行です。ドロップのたびに画面の右側で自動的に開き、三十秒がそのカウントダウンです。行にポインターを合わせると、その種類の効果と、すでに持っている量が読めます。ウィンドウはドラッグでき、赤いライトで閉じられ、クランダンジョンウィンドウの**選ぶ**ボタンでもう一度開けます。

十回目のドロップは最後のエイリアンとともに来ます。ウォーロードと戦う前にすべてのエイリアンを倒したグループは十回すべてを得ます。ウォーロードの部屋を開けてそのまま進んだグループは、それまでに倒したエイリアンの分のドロップを得て、残ったエイリアンはその場に残り、まだ倒すことができます。ウォーロードとの戦いが始まったあとは、ブースターはもう落ちません。

ブースターは、ダンジョンがクリアされるまで続きます。ダンジョンを出たり撃破されたりするとブースターを失い、再び飛び込むと戻ってきます。クランダンジョンウィンドウの下のチップに、持っているものが並びます。

### カード {#the-cards}

カードは、下のプールから1枚ずつ引かれます。確率は、1回の抽選でのそのカードの確率です。カードはすべて、報酬を受け取るすべてのパイロットに渡されます。装備カードも同じで、複数枚あるカードは全員にその枚数が、1枚だけの装備カードは全員に、その人のために鍛造された装備が1つずつ渡されます。報酬を受け取れないパイロットはカードも受け取れず、失敗したダンジョンで開いたゾーンは何も支払いません。

<!-- dungeons-cards:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| カード | ステージ1 | ステージ2 | ステージ3 | 汚染ダンジョン | 確率 | 受け取る人 |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Thulium | 4,000 | 6,000 | 10,000 | 10,000 | 23.9% | 報酬を受けた全パイロット |
| Velkonite Reinforced Plate | 10 | 15 | 25 | 25 | 13.65% | 報酬を受けた全パイロット |
| Velkonite | 200 | 300 | 500 | 500 | 13.65% | 報酬を受けた全パイロット |
| Orvium | 200 | 300 | 500 | 500 | 13.65% | 報酬を受けた全パイロット |
| Ultra Core | 5,000 | 7,500 | 12,500 | 12,500 | 11.4% | 報酬を受けた全パイロット |
| Experimental Fusion Core | 3,000 | 4,500 | 7,500 | 7,500 | 9.1% | 報酬を受けた全パイロット |
| Dark Matter | 10 | 16 | 24 | 24 | 9.1% | 報酬を受けた全パイロット |
| Dark Matter Plate | 4 | 6 | 8 | 8 | 4.55% | 報酬を受けた全パイロット |
| Starfire-III | – | – | 1 | 1 | 0.07% | 報酬を受けた全パイロット |
| Helios Beam | – | – | 1 | 1 | 0.07% | 報酬を受けた全パイロット |
| Engine III | – | – | 1 | 1 | 0.07% | 報酬を受けた全パイロット |
| Adaptive Core III | – | – | 1 | 1 | 0.07% | 報酬を受けた全パイロット |
| Heavy Shield Core | – | – | 1 | 1 | 0.07% | 報酬を受けた全パイロット |
| Momentum Thruster IV | – | – | 1 | 1 | 0.07% | 報酬を受けた全パイロット |
| Impulse Thruster IV | – | – | 1 | 1 | 0.07% | 報酬を受けた全パイロット |
| Hull Plating II | – | – | 1 | 1 | 0.07% | 報酬を受けた全パイロット |
| Hull Plating III | – | – | 1 | 1 | 0.07% | 報酬を受けた全パイロット |
| Damage Amp IV | – | – | 1 | 1 | 0.07% | 報酬を受けた全パイロット |
| Crit Amp IV | – | – | 1 | 1 | 0.07% | 報酬を受けた全パイロット |
| Penetration Amp IV | – | – | 1 | 1 | 0.07% | 報酬を受けた全パイロット |
| Capacity Shield Cell IV | – | – | 1 | 1 | 0.08% | 報酬を受けた全パイロット |
| Absorption Shield Cell IV | – | – | 1 | 1 | 0.08% | 報酬を受けた全パイロット |

- **装備品**：1枚だけのカードは装備品で、合わせてカード全体の1%

<!-- dungeons-cards:end -->

コピーが1枚だけのカードは**装備**で、ステージ3のダンジョンだけが出せます。装備は、報酬を受け取る各パイロットのために、支払われるときに鍛造されます。パイロットごとに、アセンブリで作った装備と同じ確率で[エンチャントの段階](/wiki/06-Items/Overview.md#item-enchants)を抽選するので、ほとんどは標準になり、バフ付きの上位の段階（最高は昇華）は、まれな掘り出し物です。各装備は[完全度](/wiki/06-Items/Forge.md#integrity-and-fractures)も、製作した装備と同じように抽選されます。

## 報酬 {#pay}

ウォーロードが倒れると、報酬に値するパイロットは全員、クリアにつき1回だけ報酬を受け取ります。グループが選んだカードは、ステージの報酬に加えて支払われます。ワールド倍率はなく、報酬はどのワールドでも同じです。

**Orvium Reinforced Plates** と鍛冶場の **Echo Shard**、**Lattice Shard** は投票のカードではありません。ステージの報酬の一部で、報酬を受け取るパイロットは全員、クリアにつき1回受け取ります。**Heartshard** は支払われ方が異なります。表の下の行に書かれています。 クリアが支払うアイテムは出品できません。[オークションで売る](/wiki/03-Mechanics/Auction.md#marketable-items)ことはできません。

<!-- dungeons-pay:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| ステージ | 名誉 | 経験値 | クレジット | Thulium | x4弾薬 | Orvium Reinforced Plates | Echo Shards | Lattice Shards | PvE ポイント |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **ステージ1** | 25,000 | 600,000 | 5,000,000 | 8,000 | 4,000 | 5 | 24 | 10 | 850 |
| **ステージ2** | 50,000 | 1,500,000 | 10,000,000 | 18,000 | 9,000 | 10 | 16 | 12 | 2,000 |
| **ステージ3** | 100,000 | 2,400,000 | 17,500,000 | 30,000 | 15,000 | 15 | 16 | 14 | 3,400 |
| **汚染ダンジョン** | 200,000 | 3,300,000 | 25,000,000 | 42,000 | 21,000 | 20 | 16 | 16 | 5,300 |

- **Heartshard**：シーズン中に各ステージを初めて報酬付きでクリアしたときに1個、さらに報酬付きでクリアするたびに5%の確率で1個。

<!-- dungeons-pay:end -->

### 報酬を受け取れる条件 {#who-is-paid}

これらのルールは、**クリアの報酬**を誰が受け取るかを決めます。報酬が出なくてもクリアは最後まで遊べ、結果画面が理由を教えてくれます。そのステージの報酬をすでに受け取っていても、入場が断られることはありません。そのクリア自体が何も支払わないだけで、あなたがダメージを与えたエイリアンは引き続き報酬を支払います（[エイリアンの報酬](#what-the-aliens-pay)）。エイリアンの報酬も、戦闘への貢献と2つの制限を除いて、撃破ごとに同じルールで判断されます。

<!-- dungeons-rules:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **1日**：ステージの報酬は、UTCの1日につき1回、パイロットに支払われる。ウォーロードが倒れた日が対象
- **1週間**：パイロットが報酬を受け取れるのは、UTCの1週間（月曜〜日曜）につき最大14回のステージクリアまで
- **中にいる時間**：合計で2分以上
- **戦闘への貢献**：次のうち少なくとも1つ：ウォーロードの船体とシールドの0.1%を削った; ダンジョンのエイリアンを10体撃破した; ウォーロードとの戦闘中に他のパイロットを50,000回復した

<!-- dungeons-rules:end -->

### 1日と1週間の価値 {#what-a-day-and-a-week-are-worth}

パイロットがクリアで1日に受け取れる量と、上限の範囲で最良の1週間に受け取れる量です（エイリアンの報酬はこれに加わります）。最後の列は、報酬があなたの [PvE ポイント](/wiki/03-Mechanics/Ranks.md#how-you-earn-pve-points)に加える分です。

<!-- dungeons-totals:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| パイロットごとの報酬 | 名誉 | 経験値 | クレジット | Thulium | x4弾薬 | Orvium Reinforced Plates | Echo Shards | Lattice Shards | PvE ポイント |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1日、各ステージを1回ずつ | 375,000 | 7,800,000 | 57,500,000 | 98,000 | 49,000 | 50 | 72 | 52 | 11,550 |
| 最高の週：7 × 汚染ダンジョン と 7 × ステージ3 | 2,100,000 | 39,900,000 | 297,500,000 | 504,000 | 252,000 | 245 | 224 | 210 | 60,900 |

報酬を受けたクリアの経験値と名誉は PvE ポイントに加算されます。経験値1,000ごとに1ポイント、名誉100ごとに1ポイントです。

<!-- dungeons-totals:end -->

### エイリアンの報酬 {#what-the-aliens-pay}

ダンジョンのエイリアンはどれも、モデルとなったゲーム内のエイリアンと同じように、倒れると報酬を支払い、戦利品を落とします。Dungeon Goombah は [Goombah](/wiki/04-Aliens/Goombah.md) と、Dungeon Crystalys とその Twin は [Crystalys](/wiki/04-Aliens/Crystalys.md) と、Dungeon Pirate は Pirate Boss（[Pirate の群れ](/wiki/05-Swarms/Pirate-Swarm.md)）と同じです。撃破で支払われる報酬と落ちる戦利品は、元のエイリアンのものに**船体とシールドを合わせた比率を掛けた**ものです。元と同じ頑丈さのエイリアンは元と同じ報酬を支払い、2倍頑丈なエイリアンは報酬も各アイテムの量も2倍になり、以下同様です。比率と各ステージでの撃破1回の報酬は、[エイリアン](#the-aliens)の下にある各種類のセクションに載っています。

- **誰が報酬を受け取るか。** エイリアンにダメージを与えたパイロットです。与えたダメージに応じて、群れのエイリアンと同じ方式で分けられます。かすった程度のパイロットやグループは何も受け取れず、グループは1つとして扱われ、グループ内では残骸の近くにいて最近撃ったメンバーが、レベルに応じて報酬を分け合います。そのエイリアンにダメージを与えていないパイロットは、どれだけ近くを飛んでいても何も受け取れず、誰もダメージを与えていないエイリアンは誰にも報酬を支払いません。退出した、または滞在時間が足りないパイロットは、エイリアンの報酬を受け取れず、その分は他のパイロットのものになります。今日すでにそのステージの報酬を受け取った、または今週の報酬付きクリアをすべて使い切ったパイロットは、エイリアンの報酬も元のエイリアンと同じ水準で受け取り（**制限**を参照）、それが上のルールで報酬が出るパイロットの取り分を減らすことはありません。撃破では戦闘への貢献は求められません。そのエイリアンにダメージを与えたことが貢献です。グループで最もダメージを与えたメンバーが撃破された、またはマップにいない場合は、残骸の近くにいて最近撃ったメンバーが、その人を除いて報酬を分け合います。
- **何が支払われるか。** クレジット、Thulium、経験値、名誉が、撃破ごとに1回です。報酬は、元のエイリアンが Alpha で支払う額で、どのワールドでも同じです。ダンジョンにワールド倍率はありません。あなたのブースター、編成、クランのボーナスは通常の撃破と同じように効き、経験値はクリアの経験値と同じく [PvE ポイント](/wiki/03-Mechanics/Ranks.md#how-you-earn-pve-points)に数えられます。
- **戦利品。** 元のエイリアンの確率で抽選しますが、Echo Shard だけは確率が2倍で、2個ずつ落ちます。その後すべての数量に比率を掛けます（1個に満たない端数は、もう1個もらえる確率になります）。残骸の場所に箱として落ち、最初は最もダメージを与えたパイロットとそのクランのもの、その後はマップ上の誰でも取れるようになり、やがて消えます。最も多くダメージを与えたパイロットの[グループ](/wiki/03-Mechanics/Groups.md)に、[取り分を得て](/wiki/03-Mechanics/Cargo.md#personal-crates)受け取れるパイロットが2人以上いる場合、戦利品は代わりに[個人クレート](/wiki/03-Mechanics/Cargo.md#personal-crates)に均等に分けられます。1人に1つずつで、最初はそのパイロット専用、後でマップ上の誰でも取れます。取り分を得ていないメンバーや、中にいる時間が足りないメンバーにはクレートがありません。上のルールで支払われるパイロットもエイリアンにダメージを与えた場合、1日や1週間の上限で除かれるパイロットも同様です（**上限**を参照）。ほかのグループや単独で飛んでいるパイロットは自分の取り分の報酬を受け取りますが、この戦利品のコンテナはありません。マップに同時に置ける箱の数には限りがあるので、進みながら拾いましょう。ダンジョンが閉じるときにマップに残っているものは、ダンジョンとともに消えます。クリアのアイテムと違い、これはエイリアンの通常のドロップなので、アイテムが取引可能であれば[オークションで売る](/wiki/03-Mechanics/Auction.md#marketable-items)ことができます。
- **報酬を出さないもの。** ウォーロードは撃破の報酬を支払わず、クリアの報酬だけを支払います。ウォーロードが呼ぶ Goombah は何も支払いません。戦闘が続く限り、呼び出しが繰り返されるためです。それでも、他の Dungeon Goombah と同じように[ミッション](/wiki/03-Mechanics/Quests.md#where-it-counts)にはカウントされます。
- **ゲームの撃破にはなりません。** ダンジョンでの撃破は、実績、撃破数、ワイプポイント、撃破によるPvEポイント、ドローン、P.E.T.には数えられません。クエストに数えられるのは、次の二つの場合だけです（[カウントされる場所](/wiki/03-Mechanics/Quests.md#where-it-counts)）。Dungeon Goombah など、ダンジョン自身のエイリアンを求めるステップと、セクターを指定しない撃破ステップです。後者では、Dungeon Goombah は Goombah として、Dungeon Crystalys とその Twin は Crystalys として数えられます。
- **制限。** 上の1日と1週間の制限が止めるのは**クリア**の報酬と、エイリアンに対するダンジョン独自の水準であり、エイリアンの報酬ではありません。今日すでにそのステージの報酬を受け取った、または今週の報酬付きクリアをすべて使い切ったパイロットも、ダメージを与えたエイリアンごとに元のエイリアンが支払う報酬を受け取ります。ただし、船体とシールドの比率は掛からず（Twin と後のステージのエイリアンは元より頑丈なので、そのパイロットには他のパイロットより少なく支払われます）、Echo Shard のボーナスも、ここでは誰にもないワールド倍率もありません。取り分は、そのパイロットと、上のルールで報酬が出るパイロットが与えた全ダメージに対する彼のダメージの割合で、5分の1なら元の報酬の5分の1であり、どこでもそうであるように、5%に満たない割合は何も得られません。これは他のパイロットが受け取る報酬に上乗せして支払われ、他のパイロットの取り分は変わりません。そうしたパイロットだけがエイリアンにダメージを与えた場合、その報酬の全部をダメージに応じて分け合い、戦利品はここでのどのエイリアンとも同じように落ちます。最もダメージを与えたパイロットの箱か、そのグループ内では、[取り分を得た](/wiki/03-Mechanics/Cargo.md#personal-crates)各パイロットの個人用コンテナです。上のルールで報酬が出るパイロットもダメージを与えた場合は、戦利品はそのパイロットのもので、彼らが得るのは報酬だけです。クリアされなかったダンジョンは、撃破の報酬を上のとおり支払い、クリアの報酬は支払いません。

## クランバンクの報酬 {#clan-bank-reward}

クランがシーズン中に初めてステージをクリアしたとき、クランバンクにも報酬が支払われます。Thulium ではなくクレジットです。クランは十分に古く、そのクリアで十分な数のパイロットが報酬を受け取っている必要があります。バンクが報酬を受け取るのは、シーズンごとにステージごと1回です。

<!-- dungeons-clan:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| ステージ | クランバンクへのクレジット |
| :--- | ---: |
| **ステージ1** | 10,000,000 |
| **ステージ2** | 20,000,000 |
| **ステージ3** | 30,000,000 |
| **汚染ダンジョン** | 40,000,000 |

- **クランの年齢**：3日以上
- **報酬を受けたパイロット**：ダンジョン内に3人以上

<!-- dungeons-clan:end -->

## コツ {#tips}

- ゾーンを守る前に、そのゾーンの波を片付けましょう。エイリアンが入ってきたら、リングの中で戦います。
- グループ全員をゾーンに連れていきましょう。リングの中のパイロットが多いほど、速く守れます。
- 迷路でCrystalysとそのTwinを探し、すべての戦利品ゾーンを制圧しましょう。ウォーロードの扉は、その4分の3が倒され、すべての戦利品ゾーンが制圧されると開き、それより前には開きません。ほかのエイリアンは後回しでも、倒してもかまいません。
- 壁を使いましょう。レーザーは壁を通らず、ウォーロードのオーラの赤いリングは壁で止まり、壁はウォーロードのロケットも止めます。
- ロケット弾幕のために EMP Charge を取っておきましょう。
- ウォーロードが Goombah を呼んだら、先にそれを倒しましょう。いなくなるまで、ウォーロードにダメージは通りません。カオスゾーンでは、撃つ前にリングから出ましょう。
- クランダンジョンウィンドウの時計に注意してください。時間切れになるとダンジョンは失敗し、クリア報酬は支払われません。
