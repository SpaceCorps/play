<!-- wiki-i18n source: 128638b6a3a50853 -->
<!-- wiki-i18n title: 연구 -->
# 연구 {#research}

**연구 센터**는 [Skylab](/wiki/03-Mechanics/Skylab.md)의 실험실입니다. 자원을 넣으면 **과학**으로 바뀌고, 그 과학이 **기술**을 연구합니다. [어셈블리](/wiki/06-Items/Overview.md#upgrading-modules)에서 하는 제작은 모두 먼저 해당 기술이 필요합니다. 함선, 레이저, 추진기, CPU는 연구가 끝나기 전에는 만들 수 없습니다.

이 페이지에는 기술 트리 전체와 각 기술의 소요 시간, 자원별 과학량, Thulium 부스트, Dark Matter 규칙, 새로운 CPU가 모여 있습니다. 수치는 게임 자체 데이터에서 읽어 오므로 언제나 게임 속 수치와 같습니다. 아이템 하나에 모두 합쳐 무엇이 필요한지 보려면(먼저 연구할 기술과 그 시간, 필요한 기술, 그다음 재료와 제작) 아이템을 [레시피북](/wiki/01-General/Recipe-Book.md)에서 여세요.

![The Research view with a technology that needs Dark Matter picked: its Dark Matter row, the Add and Take back buttons, where Dark Matter comes from and the Wiki button](../../img/wiki-img/shots/research-dark-matter.jpg)
![The Research view filtered to the Defence tree: the shield and hull formations, each a technology with its Dark Matter](../../img/wiki-img/shots/research-formations.jpg)
![The Research view of the Skylab with the pointer on Impulse Thruster III: its kind and tier, what it does, its numbers, the four tiers of its family and what Assembly asks to craft it](../../img/wiki-img/shots/research-hover.jpg)
![The Research view with technologies queued behind the running one: the Dark Matter all of them need, what the Research Centre holds and the Add button that gives the rest](../../img/wiki-img/shots/research-queue.jpg)

## 연구 센터 {#the-research-centre}

<!-- research-centre:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

- **코어 레벨 10에서 열립니다.** 연구 센터는 [Skylab](/wiki/03-Mechanics/Skylab.md)의 모듈이며 다른 모듈처럼 건설합니다. 인벤토리의 Ship Fragment 25개(함선이 착륙한 상태), 크레딧 25,000, Thulium 500이 필요합니다. 화면은 Skylab 페이지의 **연구** 보기입니다.
- **레벨 1~10.** 레벨이 높을수록 탱크가 커지고 전력을 더 씁니다. 연구가 빨라지지는 않습니다. 기술은 어느 레벨에서나 같은 시간이 걸립니다.
- **탱크.** 연구 센터는 과학을 탱크에 보관합니다. 탱크는 레벨 1에서 12시간 분량의 연구를 담고, 레벨이 오를 때마다 25%씩 더 담습니다(아래 표).
- **연료가 과학으로.** 넣은 자원은 즉시 과학이 됩니다(연료 표 참고). 연구는 소요 시간 1초마다 과학 1을 태웁니다. 탱크가 비면 기다렸다가, 센터에 다시 넣으면 이어서 진행됩니다.
- **첫 1시간은 무료.** 새 연구 센터는 탱크에 과학 3,600(연구 1시간 분량)를 담은 채 시작합니다.
- **한 번에 하나.** 연구 센터는 한 번에 기술 하나만 연구하지만, 대기열에 추가 버튼으로 그 뒤에 최대 5개까지 더 세워 둘 수 있습니다. 각 기술은 앞의 연구가 끝나는 순간 자리를 비워도 저절로 시작됩니다. 대기열에 추가해도 아무것도 지불하지 않습니다. 기술은 시작할 때 Dark Matter를 쓰고, 대기열에 있는 기술은 무료로 뺄 수 있습니다. 대기 중인 기술은 대기열 카드의 각 줄에 있는 화살표로 순서를 바꿀 수 있습니다(맨 위로, 한 칸 위로, 한 칸 아래로). 진행 중인 연구는 절대 움직이지 않으며, 기술을 그것이 필요로 하는 기술보다 앞에 두는 순서는 거부됩니다.
- **자리를 비운 동안.** 연구는 서버의 시계로 진행되므로 로그아웃해도 계속되며, 끝나거나 탱크가 빌 때까지 이어집니다. 전력 부족이나 연구 센터 업그레이드로는 멈추지 않습니다.
- **전력.** 연구 센터는 레벨 1에서 25를 쓰고 레벨이 오를 때마다 15%씩 더 쓰며, 끌 수 없습니다.
- **초기화해도 모두 남습니다:** 기술, 탱크의 과학, 넣어 둔 Dark Matter, 진행 중인 연구, 부스트.
- **가진 것은 내 것입니다.** 연구가 게임에 들어올 때, 모든 파일럿은 이미 가지고 있던 아이템 각각의 기술과 그것에 필요했던 기술을 받았습니다. 나중에 얻은 아이템(선물, 코드, 보상)은 그 기술을 열어 주지 않습니다. 단 한 가지 예외가 있습니다. 코드, 퀘스트, 초대 또는 관리자가 준 Engine II, Engine III, Adaptive Core II, Adaptive Core III는 그 기술과 그것에 필요한 기술을 바로 열어 줍니다.
- **코어 레벨 10 미만**에서는 연구할 수 없으므로 어셈블리에서 새로운 것을 아직 만들 수 없습니다. 정거장 미션이 코어를 올리도록 안내해 줍니다.

<!-- research-centre:end -->

**Schematics.** [Schematics](/wiki/06-Items/Special-Items.md#schematics)는 진행 중인 연구에서 24시간을 줄여 줍니다. 남은 시간이 24시간 이하면 즉시 완료되고, 더 긴 연구는 24시간이 줄어든 채 계속됩니다(기술 250개 중 222개는 24시간 이하이므로 하나로 처음부터 완료할 수 있고, 나머지 28개는 2~10개가 필요합니다). 연구에 든 비용은 시작할 때 이미 지불되어 돌려받지 못하고, 건너뛴 시간이 태웠을 과학 포인트는 탱크에 남으며, 연구가 끝나면 대기열의 다음 기술이 바로 시작됩니다.

**레이저 증폭기와 마지막 티어.** 티어 II~IV의 Damage Amp, Crit Amp, Penetration Amp는 다른 제작품과 똑같이 연구합니다. 증폭기 계열이 나왔을 때 증폭기를 가지고 있었거나 제작 대기 중이던 파일럿은 그 증폭기 각각의 기술과 그 아래 티어의 기술을 받았습니다. 다른 트리의 기술을 필요로 하는 기술은 13개입니다. 자원 트리에 있는 Dark Matter Plate의 기술입니다. 모든 강화 계열의 마지막 티어가 플레이트 4개와 Ancient Control Unit 1개를 요구하기 때문이며, 티어 IV의 Damage Amp, Crit Amp, Penetration Amp, 티어 IV의 Absorption Shield Cell, Capacity Shield Cell, 티어 IV의 Impulse Thruster, Momentum Thruster, 그리고 Heavy Shield Core, Engine III, Adaptive Core III, Helios Beam, Extra Slots CPU III, Base CPU II가 여기에 해당합니다. 이미 그중 하나를 연구했다면 그 기술은 그대로 남지만, 거기에 필요한 플레이트를 만들려면 Dark Matter Plate의 기술이 필요합니다. 아래 트리에는 그것을 위한 화살표가 그려지지 않지만, 표에는 나와 있고 게임 안의 카드에도 이름이 나옵니다([Dark Matter와 Dark Matter Plate](/wiki/03-Mechanics/Dark-Matter.md)).

Skylab의 **연구** 보기에서는 기술이 아래 트리의 상자보다 더 많은 것을 알려 줍니다. 기술에 마우스를 올리면 연구 시간과 소모되는 과학이 적힌 카드가 열리고, 그 아래에 그 아이템이 **무엇이며 무엇을 하는지**가 표시됩니다. 종류와 계열 안에서의 등급(예: Impulse Thruster 네 개 중 세 번째), 설명, 격납고와 상점이 보여 주는 것과 같은 수치(레이저의 피해, 치명타 확률, 사거리, 실드의 실드 용량, 재충전 속도, 흡수율, 추진기의 속도 증가와 속도 배율, 로켓의 피해, 폭발 반경, 사거리, 드론 편대가 주는 것과 치르는 대가), 같은 계열의 등급별 작은 표, 그리고 연구 후 어셈블리가 제작에 요구하는 것(시간, 크레딧과 Thulium, 재료)이 나옵니다. 그래서 연구하기 전에 그 등급이 무엇을 주는지 볼 수 있습니다. 기술을 클릭하면 선택되고, 트리 옆의 카드가 같은 내용을 전부 **연구 시작** 버튼 아래에 보여 줍니다. 연구가 진행되는 동안에는 시작 버튼 자리에 **대기열에 추가**가 나옵니다. 대기열에 있는 기술은 트리에 순서 번호가 표시되고, 진행 중인 연구 아래의 대기열 카드에 모두 나열되며 각각 X 표시로 뺄 수 있습니다. 다음 기술이 시작되지 못하면(필요한 Dark Matter가 센터에 없거나 탱크가 비었을 때) 대기열은 기다리며 이유를 알려 주고, 그 문제를 해결한 뒤 **대기열 시작**을 누를 때까지 멈춰 있습니다.

### 레벨별 탱크 {#the-tank-at-every-level}

<!-- research-tank:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| 레벨 | 탱크(과학) | 담을 수 있는 연구 시간 | … 부스트 시 | 전력 |
| :--- | ---: | ---: | ---: | ---: |
| 1 | 43,200 | 12시간 | 6시간 | 25 |
| 2 | 54,000 | 15시간 | 7.5시간 | 28.7 |
| 3 | 67,500 | 18.8시간 | 9.4시간 | 33.1 |
| 4 | 84,375 | 23.4시간 | 11.7시간 | 38 |
| 5 | 105,469 | 29.3시간 | 14.6시간 | 43.7 |
| 6 | 131,836 | 36.6시간 | 18.3시간 | 50.3 |
| 7 | 164,795 | 45.8시간 | 22.9시간 | 57.8 |
| 8 | 205,994 | 57.2시간 | 28.6시간 | 66.5 |
| 9 | 257,492 | 71.5시간 | 35.8시간 | 76.5 |
| 10 | 321,865 | 89.4시간 | 44.7시간 | 87.9 |

<!-- research-tank:end -->

## 연료 {#fuel}

연구 센터에 자원을 넣으면 한 개씩 즉시 과학으로 바뀝니다. 얻기 힘든 자원일수록 더 많은 과학을 줍니다. 수치는 희귀도 표시가 아니라 얻기 어려운 정도를 따릅니다. 광석은 예외입니다. 한 개가 주는 과학은 수집기가 그것을 캐는 데 걸리는 초 수보다 많으므로, 레벨의 중간쯤에 있는 수집기의 한 시간분 광석이 연구 약 두 시간을 감당합니다. 광석은 [Skylab](/wiki/03-Mechanics/Skylab.md#resource-storage)의 자원 창고에서, 그 밖의 자원은 인벤토리에서 가져오며, 함선이 착륙해 있어야 합니다. Velkonite Reinforced Plate, Orvium Reinforced Plate, Dark Matter Plate, Dark Matter, 크레딧, Thulium은 태울 수 없지만 Reinforced Hull Plate는 태울 수 있습니다. 굴착기의 상자가 인벤토리에 넣어 준 Velkonite와 Orvium은 [광석 베이](/wiki/03-Mechanics/Skylab.md#ore-bay)를 거쳐 자원 창고로 들어갑니다. 각 연료의 +1, +10, 최대 버튼 아래에는 숫자 입력란이 있습니다. 투입할 정확한 개수를 입력하고 투입 버튼이나 Enter 키를 누르세요. 센터는 가진 수량까지, 탱크에 여유가 있는 만큼만 받으며, 입력한 수가 그보다 크면 입력란이 알려 줍니다.

<!-- research-fuel:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| 자원 | 희귀도 | 가져오는 곳 | 1개당 과학 | 1시간에 필요한 수 |
| :--- | :--- | :--- | ---: | ---: |
| [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) | 일반 | 인벤토리 | 5 | 720 |
| [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) | 일반 | 인벤토리 | 5 | 720 |
| [Daraxium](/wiki/06-Items/Resources.md#daraxium) | 일반 | 인벤토리 | 7 | 515 |
| [Nyxite](/wiki/06-Items/Resources.md#nyxite) | 일반 | 인벤토리 | 7 | 515 |
| [Quorvium](/wiki/06-Items/Resources.md#quorvium) | 일반 | 인벤토리 | 8 | 450 |
| [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) | 일반 | 인벤토리 | 33 | 110 |
| [Power Core](/wiki/06-Items/Resources.md#power-core) | 고급 | 인벤토리 | 100 | 36 |
| [Velkonite](/wiki/06-Items/Resources.md#velkonite) | 고급 | 자원 창고 | 210 | 18 |
| [Orvium](/wiki/06-Items/Resources.md#orvium) | 희귀 | 자원 창고 | 321 | 12 |
| [Ancient Control Unit](/wiki/06-Items/Resources.md#ancient-control-unit) | 희귀 | 인벤토리 | 650 | 6 |

마지막 열은 부스트 없이 연구 1시간을 돌리는 데 필요한 개수이며 올림한 값입니다. 부스트를 쓰면 2배가 필요합니다.

<!-- research-fuel:end -->

스킬 **Science**는 투입한 유닛마다의 과학을 늘리고, 탱크도 같은 수치로 과학을 셉니다. 위 표는 첫 레벨 파일럿의 수치입니다. 연구 센터가 완료하는 기술은 모두 이 스킬을 단련합니다. 또한 시작하는 모든 연구가 더 빨리 끝나며, 마지막 레벨에서는 최대 4분의 1만큼 빨라집니다. 쓰는 과학 포인트의 총량은 같습니다.

## Thulium 부스트 {#the-thulium-boost}

<!-- research-boost:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

- **5,000 Thulium**으로 부스트 하나를 삽니다. 연구 센터가 **24시간 동안 2배 빠르게** 연구합니다.
- 과학도 **2배 빠르게 타므로**, 부스트가 사는 것은 시간이지 연료가 아닙니다. 기술이 태우는 과학은 부스트가 있든 없든 같습니다.
- 부스트는 산 순간 시작되어 탱크에 연료가 있든 없든 시계대로 흘러가므로, 연구가 진행 중일 때 사세요. 아무것도 연구하지 않을 때는 센터가 거절합니다.
- 부스트는 쌓입니다. 다른 부스트가 진행 중일 때 하나 더 사면 그 끝이 24시간 늘어나며, 최대 72시간 앞까지 쌓을 수 있습니다. 부스트는 개별 연구가 아니라 내 연구 센터에 속합니다.

연구 처음부터 부스트를 걸었을 때 연구 시간이 어떻게 되는지:

| 연구 시간 | 부스트 시 | 전체에 필요한 부스트 | Thulium |
| :--- | :--- | ---: | ---: |
| 30분 | 15분 | 1 | 5,000 |
| 1시간 | 30분 | 1 | 5,000 |
| 2시간 | 1시간 | 1 | 5,000 |
| 3시간 | 1시간 30분 | 1 | 5,000 |
| 4시간 | 2시간 | 1 | 5,000 |
| 6시간 | 3시간 | 1 | 5,000 |
| 7시간 | 3시간 30분 | 1 | 5,000 |
| 8시간 | 4시간 | 1 | 5,000 |
| 10시간 | 5시간 | 1 | 5,000 |
| 11시간 | 5시간 30분 | 1 | 5,000 |
| 15시간 | 7시간 30분 | 1 | 5,000 |
| 16시간 | 8시간 | 1 | 5,000 |
| 17시간 | 8시간 30분 | 1 | 5,000 |
| 18시간 | 9시간 | 1 | 5,000 |
| 1일 | 12시간 | 1 | 5,000 |
| 2일 | 1일 | 1 | 5,000 |
| 3일 | 1일 12시간 | 2 | 10,000 |
| 4일 | 2일 | 2 | 10,000 |
| 7일 | 3일 12시간 | 4 | 20,000 |
| 10일 | 5일 | 5 | 25,000 |

<!-- research-boost:end -->

## Dark Matter

기술 트리 맨 위의 기술에는 Dark Matter도 필요합니다. Dark Matter는 [블랙홀](/wiki/03-Mechanics/Black-Hole.md#dark-matter)에서 나오는데, 블랙홀에 닿은 N.I.K.E. 로켓이 얼마간 남기고 가며, 가끔 [Dormant 무리](/wiki/05-Swarms/Dormant-Swarm.md)의 Dormant Pulse에게서도 나옵니다.

<!-- research-dark-matter:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

- 아래 표의 기술 44개 각각에 과학과는 별도로 **Dark Matter 10개**가 필요합니다. 시작 전에 연구 센터에 넣어 두세요(인벤토리에서, 함선이 착륙한 상태). 연구는 시작할 때 그것을 가져갑니다.
- **규칙:** 희귀도가 영웅 이상이면서 연구에 10시간 이상 걸리는 아이템. Dark Matter를 만드는 N.I.K.E.에는 결코 필요하지 않습니다.
- **드론 편대**는 이 규칙에서 제외됩니다. 모든 편대 연구는 강도에 따라 Dark Matter 5, 13 또는 20개를 요구합니다(표 참고).
- **선체 장갑**도 이 규칙에서 제외됩니다. 두 연구는 더 많이 요구하여, 하루짜리 연구는 Dark Matter 25개, 이틀짜리 연구는 40개입니다(표 참고).
- **연구를 취소하면** 그 연구를 위해 넣어 둔 Dark Matter는 센터로 돌아옵니다. 진행도와 이미 태운 과학은 돌아오지 않습니다.
- **대기열 전체.** 대기열에 추가해도 아무것도 지불하지 않고, 대기열의 각 기술은 시작할 때 자기 몫의 Dark Matter를 가져가므로, 대기열 전체에 필요한 Dark Matter를 한꺼번에 넣어 두세요. 추가 버튼은 첫 번째 기술이 얼마를 필요로 하든, 대기열의 기술이 모두 합쳐 쓰는 양(선택한 기술이 아직 대기열에 없다면 그 몫도)까지 연구 센터를 채우고, 대기열의 각 기술은 센터의 Dark Matter로 충당되는지 보여 줍니다. Dark Matter가 부족해 멈춘 대기열은 모자란 만큼을 추가하는 순간 저절로 시작됩니다.
- 전부 합치면 Dark Matter 694개가 필요합니다.

| 기술 | 희귀도 | 연구 시간 | Dark Matter |
| :--- | :--- | :--- | ---: |
| [Impulse Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | 영웅 | 10시간 | 10 |
| [Momentum Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | 영웅 | 10시간 | 10 |
| [Absorption Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | 영웅 | 10시간 | 10 |
| [Capacity Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | 영웅 | 10시간 | 10 |
| [Starfire-III](/wiki/06-Items/Lasers.md#lasers) | 신화 | 1일 | 10 |
| [Helios Beam](/wiki/06-Items/Lasers.md#lasers) | 신화 | 1일 | 10 |
| [Damage Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | 영웅 | 10시간 | 10 |
| [Crit Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | 영웅 | 10시간 | 10 |
| [Ironclad](/wiki/02-Ships/Ironclad.md) | 영웅 | 1일 | 10 |
| [Storm](/wiki/02-Ships/Storm.md) | 영웅 | 1일 | 10 |
| [Wraith](/wiki/02-Ships/Wraith.md) | 신화 | 2일 | 10 |
| [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | 신화 | 1일 | 10 |
| [N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | 전설 | 1일 | 10 |
| [Extra Slots CPU III](/wiki/06-Items/Extras.md#extra-slots-cpus) | 영웅 | 1일 | 10 |
| [Jump CPU](/wiki/06-Items/Extras.md#jump-cpu) | 영웅 | 1일 | 10 |
| [Testudo Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 영웅 | 10시간 | 5 |
| [Bodkin Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 영웅 | 1일 | 13 |
| [Asterism Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 영웅 | 10시간 | 5 |
| [Gemini Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 신화 | 2일 | 20 |
| [Adamant Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 영웅 | 10시간 | 5 |
| [Ballista Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 영웅 | 1일 | 13 |
| [Stiletto Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 신화 | 2일 | 20 |
| [Rampart Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 신화 | 2일 | 20 |
| [Sanctum Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 영웅 | 1일 | 13 |
| [Shrike Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 영웅 | 10시간 | 5 |
| [Culler Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 영웅 | 1일 | 13 |
| [Redoubt Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 영웅 | 1일 | 13 |
| [Auger Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 영웅 | 1일 | 13 |
| [Cordon Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 영웅 | 1일 | 13 |
| [Centurion Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 영웅 | 10시간 | 5 |
| [Gyre Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | 영웅 | 1일 | 13 |
| [Penetration Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | 영웅 | 10시간 | 10 |
| [Hull Plating II](/wiki/06-Items/Hull-Plating.md#the-three-platings) | 희귀 | 1일 | 25 |
| [Hull Plating III](/wiki/06-Items/Hull-Plating.md#the-three-platings) | 영웅 | 2일 | 40 |
| [Gravitational N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | 신화 | 1일 | 10 |
| [Miyuki](/wiki/02-Ships/Miyuki.md) | 희귀 | 1일 | 10 |
| [Miyuki II](/wiki/02-Ships/Miyuki.md) | 희귀 | 1일 | 10 |
| [Miyuki III](/wiki/02-Ships/Miyuki.md) | 영웅 | 1일 | 10 |
| [Miyuki IV](/wiki/02-Ships/Miyuki.md) | 영웅 | 2일 | 10 |
| [Miyuki V](/wiki/02-Ships/Miyuki.md) | 신화 | 2일 | 10 |
| [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | 신화 | 1일 | 10 |
| [Void Plate](/wiki/06-Items/Resources.md#void-plate) | 신화 | 1일 | 10 |
| [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core) | 신화 | 1일 | 10 |
| [Abyssal Lance](/wiki/06-Items/Lasers.md#lasers) | 영원 | 2일 | 10 |
| [Damage Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | 영원 | 1일 | 10 |
| [Crit Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | 영원 | 1일 | 10 |
| [Penetration Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | 영원 | 1일 | 10 |
| [Void Aegis Core](/wiki/06-Items/Shields.md#shield-cores) | 영원 | 2일 | 10 |
| [Capacity Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | 영원 | 1일 | 10 |
| [Absorption Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | 영원 | 1일 | 10 |
| [Hull Plating IV](/wiki/06-Items/Hull-Plating.md#the-three-platings) | 영원 | 2일 | 10 |
| [Repair Drone V](/wiki/06-Items/Extras.md#repair-drones) | 영원 | 1일 | 10 |
| [Laser Optics VI](/wiki/06-Items/Extras.md#laser-optics) | 영원 | 3일 | 10 |
| [Engine IV](/wiki/06-Items/Propulsion.md#engines) | 영원 | 2일 | 10 |
| [Impulse Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | 영원 | 1일 | 10 |
| [Momentum Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | 영원 | 1일 | 10 |
| [Adaptive Core IV](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | 영원 | 1일 | 10 |
| [Abyssal Drone](/wiki/06-Items/Drones.md#available-drones) | 영원 | 3일 | 10 |
| [Rivet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 영원 | 10시간 | 10 |
| [Lancet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 영원 | 10시간 | 10 |
| [Ember IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 영원 | 10시간 | 10 |
| [Scatter IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | 영원 | 10시간 | 10 |

<!-- research-dark-matter:end -->

## 기술 트리 {#the-technology-tree}

각 상자는 기술 하나입니다. 그 기술로 만들 수 있게 되는 아이템이며, 이름 아래에 연구 시간(시계)이, Dark Matter가 필요한 곳에는 Dark Matter 배지가 표시됩니다. 화살표는 어떤 기술에서 그것을 필요로 하는 기술로 이어지며, 먼저 연구하는 쪽은 화살표가 시작되는 기술입니다. 화살표가 없는 상자는 바로 연구할 수 있습니다. 상자에 마우스를 올리면 연구 시간, 소모되는 과학, 연구 후 어셈블리가 그 아이템에 요구하는 것이 표시되고, 클릭하면 아이템 페이지가 열립니다. 트리는 게임 자체 데이터로 그려집니다. 트리 중 **방어**와 **공격·기동** 두 개에는 16종의 [드론 편대](/wiki/03-Mechanics/Formations.md)가 들어 있습니다.

<!-- research-tree:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

### 추진 장치와 속도 {#tree-propulsion}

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

### 실드와 방어 {#tree-shields}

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

### 레이저와 탄약 {#tree-lasers}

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

### 부스터 {#tree-boosters}

```tree research
Laser Damage Booster II | booster, rare | craft 20000 Thulium, 60 s | research 10800 s, 10800 science | 5 Ship Fragment | /wiki/06-Items/Boosters.md#active-boosters
Shield Wall Booster II | booster, rare | craft 15000 Thulium, 60 s | research 10800 s, 10800 science | 5 Ship Fragment | /wiki/06-Items/Boosters.md#active-boosters
Hull Plating Booster II | booster, rare | craft 15000 Thulium, 60 s | research 10800 s, 10800 science | 5 Ship Fragment | /wiki/06-Items/Boosters.md#active-boosters
```

### 드론 {#tree-drones}

```tree research
Master Drone | drone, rare | craft 1000000 Credits, 50000 Thulium, 60 s | research 36000 s, 36000 science | 1 Slave Drone, 250 Ship Fragment, 2 Ancient Control Unit, 5 Velkonite Reinforced Plate, 5 Orvium Reinforced Plate, 10 Dark Matter Plate | /wiki/06-Items/Drones.md#available-drones
```

### 함선 {#tree-ships}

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

### 자원 {#tree-resources}

```tree research
Dark Matter Plate | resource, mythical | craft 250 Thulium, 120 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Velkonite Reinforced Plate, 1 Orvium Reinforced Plate, 5 Dark Matter | /wiki/06-Items/Resources.md#dark-matter-plate
```

### 로켓 {#tree-rockets}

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

### 방어 {#tree-defence}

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

### 공격·기동 {#tree-strike-mobility}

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

### 선체 장갑 {#tree-hull-plating}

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

### 레이저 탄약 {#tree-laser-ammo}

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

### 모듈 {#tree-modules}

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

## 함선 디자인과 장갑 슬롯 {#ship-technologies}

Skylab 연구 화면의 함선 계열에는 제작이 아닌 두 종류의 기술이 있습니다. 위의 트리에는 들어 있지 않습니다. 이 기술이 여는 것은 아이템이 아니라 슬롯이나 개조이기 때문입니다.

- **장갑 슬롯.** 제작하는 네 함선의 [장갑 슬롯](/wiki/06-Items/Hull-Plating.md#hull-plate-slots) 하나마다 기술이 하나씩 있습니다. 모두 앞의 기술 다음에 옵니다. 첫 번째는 함선 자체의 기술 다음입니다. 게임에서는 함선의 슬롯이 슬롯마다 점이 하나씩 붙은 카드 한 장입니다.
- **함선 디자인.** [디자인](/wiki/03-Mechanics/Ship-Designs.md) 하나마다 기술이 하나씩 있습니다. 모두 그 함선의 기술과 Dark Matter Plate의 기술이 필요합니다.

각 기술의 시간, Dark Matter, 합계는 [함선 디자인](/wiki/03-Mechanics/Ship-Designs.md#the-technologies) 페이지에 있습니다.

## Skylab 모듈 {#module-technologies}

연구 화면의 Skylab 계열에는 제작이 아닌 기술이 하나 더 있습니다. 코어 레벨 15가 해금하는 **엔진 모듈**, **방어 모듈**, **레이더 모듈**의 각 레벨입니다. 레벨마다 전용 기술이 있고, 그 기술을 연구한 뒤에야 해당 레벨을 지을 수 있습니다. 각 모듈의 첫 레벨은 Dark Matter가 필요 없고, 이후에는 레벨이 오를수록 더 많이 필요합니다. 위의 트리에는 이들이 빠져 있습니다. 이들이 여는 것은 아이템이 아니라 모듈의 레벨이기 때문입니다. 이들의 Dark Matter는 위의 합계에 더해지며, [Dark Matter](/wiki/03-Mechanics/Dark-Matter.md) 문서가 합산합니다. 소요 시간과 각 모듈이 하는 일은 [Skylab](/wiki/03-Mechanics/Skylab.md) 문서에 있습니다.

## 파일럿 {#pilot-technologies}

연구 화면의 파일럿 계열에는 제작이 아닌 기술이 있습니다. 어셈블리에서 아무것도 만들지 않습니다. 대부분은 당신을 위한 **영구 강화**입니다. 위의 트리에는 이들이 빠져 있습니다. 이들이 여는 것은 아이템이 아니라 강화이기 때문입니다.

- **비용.** 강화는 과학과 Dark Matter 외에 **크레딧과 Thulium**도 요구합니다. 연구 센터는 연구를 시작할 때 모두 가져가고, 끝나기 전에 취소하면 모두 돌려줍니다.
- **유지됩니다.** 다른 연구와 마찬가지로 이 기술들은 초기화 후에도 유지되며, 강화도 함께 유지됩니다.
- **순서대로.** 각 레벨은 이전 레벨이 필요하고, 높은 레벨이 낮은 레벨을 대체합니다. 표에는 각 레벨이 주는 합계가 나오며, 더해지는 양이 아닙니다.
- **효율적인 간식**(케밥, 펠메니, 버거)는 보유한 모든 함선에 두 구성 모두 선체를 더해 줍니다.
- **봉인된 뒷문**은 어디서 사고, 만들고, 거래하든 모든 로켓의 소지 한도를 늘려 줍니다.
- **굴착기 채굴**은 당신이 가동한 [거대 굴착기](/wiki/03-Mechanics/Giant-Excavator.md)에 쉬기 전까지 유지되는 비율을 줍니다. 굴착기가 놓는 모든 상자에 Thulium과 광석이 그만큼 더 담깁니다. 이후 누가 가동을 시작하든, 연료를 넣든, 상자를 줍든 같습니다. 굴착기는 받은 비율 중 가장 높은 것을 유지합니다. 더 높은 단계의 파일럿은 그것을 올리고, 낮은 단계는 절대 내리지 않습니다. 굴착기의 제어 패널은 비율과 준 파일럿, 누구의 가동인지를 보여 줍니다.
- **장 이론**은 피격 시 실드가 흡수하는 비율을 늘려 줍니다. 실드가 없는 함선은 효과가 없습니다.
- **잠든 지식**은 연구가 센터에서 끝날 때 레벨마다 초기화 포인트를 지급하고, 초기화 뒤에도 다시 지급합니다([초기화 포인트 획득](/wiki/03-Mechanics/Wipe-Timeline.md#earning-wipe-points)). 이전 레벨 외에, 다른 기술을 일정 비율 연구해 두어야 합니다(파일럿 계열의 기술은 포함되고 다섯 개의 잠든 지식은 포함되지 않으며, 얻은 방법은 상관없습니다). 표에는 각 비율과 그것이 몇 개의 기술인지가 나옵니다.

<!-- research-pilot:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| 기술 | 효과 | 먼저 필요한 기술 | 연구 시간 | Dark Matter | 크레딧 | Thulium |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| 효율적인 간식: 케밥 | 모든 함선의 선체 +5,000 | – | 10시간 | 10 | 250,000 | 2,500 |
| 효율적인 간식: 펠메니 | 모든 함선의 선체 +10,000 | 효율적인 간식: 케밥 | 1일 | 20 | 1,000,000 | 10,000 |
| 효율적인 간식: 버거 | 모든 함선의 선체 +15,000 | 효율적인 간식: 펠메니 | 2일 | 30 | 3,500,000 | 35,000 |
| 봉인된 뒷문 I | 로켓 소지 한도 +25% | – | 6시간 | 5 | 100,000 | 1,000 |
| 봉인된 뒷문 II | 로켓 소지 한도 +50% | 봉인된 뒷문 I | 10시간 | 10 | 300,000 | 3,000 |
| 봉인된 뒷문 III | 로켓 소지 한도 +100% | 봉인된 뒷문 II | 1일 | 15 | 750,000 | 7,500 |
| 봉인된 뒷문 IV | 로켓 소지 한도 +150% | 봉인된 뒷문 III | 2일 | 25 | 1,750,000 | 17,500 |
| 봉인된 뒷문 V | 로켓 소지 한도 +200% | 봉인된 뒷문 IV | 3일 | 40 | 3,500,000 | 35,000 |
| 굴착기 채굴 I | 굴착기 산출 +20% | – | 1일 | 10 | 500,000 | 5,000 |
| 굴착기 채굴 II | 굴착기 산출 +30% | 굴착기 채굴 I | 2일 | 20 | 1,500,000 | 15,000 |
| 굴착기 채굴 III | 굴착기 산출 +40% | 굴착기 채굴 II | 3일 | 30 | 4,000,000 | 40,000 |
| 장 이론 I | 실드 흡수 +4% | – | 1일 | 20 | 500,000 | 5,000 |
| 장 이론 II | 실드 흡수 +7% | 장 이론 I | 2일 | 40 | 1,500,000 | 15,000 |
| 장 이론 III | 실드 흡수 +10% | 장 이론 II | 3일 | 60 | 5,000,000 | 50,000 |
| 잠든 지식 I | 초기화 포인트 +50 | 다른 기술의 20%(30/146개) | 1시간 | – | – | – |
| 잠든 지식 II | 초기화 포인트 +50 | 잠든 지식 I; 다른 기술의 40%(59/146개) | 1시간 | – | – | – |
| 잠든 지식 III | 초기화 포인트 +50 | 잠든 지식 II; 다른 기술의 60%(88/146개) | 1시간 | – | – | – |
| 잠든 지식 IV | 초기화 포인트 +50 | 잠든 지식 III; 다른 기술의 80%(117/146개) | 1시간 | – | – | – |
| 잠든 지식 V | 초기화 포인트 +50 | 잠든 지식 IV; 다른 기술의 100%(146/146개) | 1시간 | – | – | – |

<!-- research-pilot:end -->

## 모든 기술 {#all-the-technologies}

<!-- research-technologies:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| 기술 | 먼저 필요한 기술 | 등급 | 연구 시간 | 과학 | Dark Matter |
| :--- | :--- | :--- | ---: | ---: | ---: |
| [Impulse Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | – | A | 30분 | 1,800 | – |
| [Impulse Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | [Impulse Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | B | 3시간 | 10,800 | – |
| [Impulse Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Impulse Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | C | 10시간 | 36,000 | 10 |
| [Momentum Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | – | A | 30분 | 1,800 | – |
| [Momentum Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | [Momentum Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | B | 3시간 | 10,800 | – |
| [Momentum Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Momentum Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | C | 10시간 | 36,000 | 10 |
| [Engine III](/wiki/06-Items/Propulsion.md#engines) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Engine II](/wiki/06-Items/Propulsion.md#engines) | B | 3시간 | 10,800 | – |
| [Absorption Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | – | A | 30분 | 1,800 | – |
| [Absorption Shield Cell III](/wiki/06-Items/Shields.md#shield-cells) | [Absorption Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | B | 3시간 | 10,800 | – |
| [Absorption Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | [Absorption Shield Cell III](/wiki/06-Items/Shields.md#shield-cells), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10시간 | 36,000 | 10 |
| [Capacity Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | – | A | 30분 | 1,800 | – |
| [Capacity Shield Cell III](/wiki/06-Items/Shields.md#shield-cells) | [Capacity Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | B | 3시간 | 10,800 | – |
| [Capacity Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | [Capacity Shield Cell III](/wiki/06-Items/Shields.md#shield-cells), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10시간 | 36,000 | 10 |
| [Heavy Shield Core](/wiki/06-Items/Shields.md#shield-cores) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | B | 3시간 | 10,800 | – |
| [Quantum Laser III](/wiki/06-Items/Lasers.md#lasers) | – | B | 3시간 | 10,800 | – |
| [Starfire-III](/wiki/06-Items/Lasers.md#lasers) | [Quantum Laser III](/wiki/06-Items/Lasers.md#lasers) | D | 1일 | 86,400 | 10 |
| [Helios Beam](/wiki/06-Items/Lasers.md#lasers) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Starfire-III](/wiki/06-Items/Lasers.md#lasers) | D | 1일 | 86,400 | 10 |
| [Damage Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Damage Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | C | 10시간 | 36,000 | 10 |
| [Crit Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Crit Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | C | 10시간 | 36,000 | 10 |
| [Laser Damage Booster II](/wiki/06-Items/Boosters.md#active-boosters) | – | B | 3시간 | 10,800 | – |
| [Shield Wall Booster II](/wiki/06-Items/Boosters.md#active-boosters) | – | B | 3시간 | 10,800 | – |
| [Hull Plating Booster II](/wiki/06-Items/Boosters.md#active-boosters) | – | B | 3시간 | 10,800 | – |
| [Master Drone](/wiki/06-Items/Drones.md#available-drones) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10시간 | 36,000 | – |
| [Paragon](/wiki/02-Ships/Paragon.md) | – | B | 6시간 | 21,600 | – |
| [Ironclad](/wiki/02-Ships/Ironclad.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 1일 | 86,400 | 10 |
| [Storm](/wiki/02-Ships/Storm.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 1일 | 86,400 | 10 |
| [Wraith](/wiki/02-Ships/Wraith.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 2일 | 172,800 | 10 |
| [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | – | D | 1일 | 86,400 | 10 |
| [N.I.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | – | B | 3시간 | 10,800 | – |
| [N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | D | 1일 | 86,400 | 10 |
| [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | – | A | 30분 | 1,800 | – |
| [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | C | 10시간 | 36,000 | – |
| [Extra Slots CPU III](/wiki/06-Items/Extras.md#extra-slots-cpus) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | D | 1일 | 86,400 | 10 |
| [Base CPU I](/wiki/06-Items/Extras.md#base-cpus) | – | B | 3시간 | 10,800 | – |
| [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | [Base CPU I](/wiki/06-Items/Extras.md#base-cpus), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10시간 | 36,000 | – |
| [Jump CPU](/wiki/06-Items/Extras.md#jump-cpu) | [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | D | 1일 | 86,400 | 10 |
| [Auto-Repair CPU](/wiki/06-Items/Extras.md#auto-repair-cpu) | – | B | 6시간 | 21,600 | – |
| [Testudo Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10시간 | 36,000 | 5 |
| [Bodkin Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Asterism Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1일 | 86,400 | 13 |
| [Asterism Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10시간 | 36,000 | 5 |
| [Gemini Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | D | 2일 | 172,800 | 20 |
| [Adamant Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10시간 | 36,000 | 5 |
| [Ballista Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Bodkin Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1일 | 86,400 | 13 |
| [Stiletto Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Gemini Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 2일 | 172,800 | 20 |
| [Rampart Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Sanctum Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 2일 | 172,800 | 20 |
| [Sanctum Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Testudo Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1일 | 86,400 | 13 |
| [Shrike Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Centurion Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | C | 10시간 | 36,000 | 5 |
| [Culler Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Shrike Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1일 | 86,400 | 13 |
| [Redoubt Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Adamant Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1일 | 86,400 | 13 |
| [Auger Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Gyre Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1일 | 86,400 | 13 |
| [Cordon Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Redoubt Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1일 | 86,400 | 13 |
| [Centurion Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10시간 | 36,000 | 5 |
| [Gyre Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | D | 1일 | 86,400 | 13 |
| [Damage Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | – | A | 30분 | 1,800 | – |
| [Damage Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Damage Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | B | 3시간 | 10,800 | – |
| [Crit Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | – | A | 30분 | 1,800 | – |
| [Crit Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Crit Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | B | 3시간 | 10,800 | – |
| [Penetration Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | – | A | 30분 | 1,800 | – |
| [Penetration Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Penetration Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | B | 3시간 | 10,800 | – |
| [Penetration Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Penetration Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | C | 10시간 | 36,000 | 10 |
| [Hull Plating II](/wiki/06-Items/Hull-Plating.md#the-three-platings) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | D | 1일 | 86,400 | 25 |
| [Hull Plating III](/wiki/06-Items/Hull-Plating.md#the-three-platings) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Hull Plating II](/wiki/06-Items/Hull-Plating.md#the-three-platings) | D | 2일 | 172,800 | 40 |
| [Engine II](/wiki/06-Items/Propulsion.md#engines) | – | A | 30분 | 1,800 | – |
| [Adaptive Core II](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | – | A | 30분 | 1,800 | – |
| [Adaptive Core III](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | [Adaptive Core II](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | B | 3시간 | 10,800 | – |
| [Energetic Wall II](/wiki/06-Items/Extras.md#energetic-wall) | – | B | 6시간 | 21,600 | – |
| [P.E.T. Station I](/wiki/06-Items/Extras.md) | – | B | 3시간 | 10,800 | – |
| [P.E.T. Station II](/wiki/06-Items/Extras.md) | [P.E.T. Station I](/wiki/06-Items/Extras.md) | C | 10시간 | 36,000 | – |
| [P.E.T. Station III](/wiki/06-Items/Extras.md) | [P.E.T. Station II](/wiki/06-Items/Extras.md) | D | 1일 | 86,400 | – |
| [Auto-Rocket CPU](/wiki/06-Items/Extras.md#auto-rocket-cpu) | – | C | 10시간 | 36,000 | – |
| [Ultra Core](/wiki/06-Items/Lasers.md#laser-ammunition) | – | A | 30분 | 1,800 | – |
| [Experimental Fusion Core](/wiki/06-Items/Lasers.md#laser-ammunition) | [Ultra Core](/wiki/06-Items/Lasers.md#laser-ammunition) | B | 4시간 | 14,400 | – |
| [Siphon Battery II](/wiki/06-Items/Lasers.md#siphon-battery) | – | A | 1시간 | 3,600 | – |
| [Antimatter Battery I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | [Siphon Battery II](/wiki/06-Items/Lasers.md#siphon-battery) | B | 3시간 | 10,800 | – |
| [Antimatter Battery II](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | [Antimatter Battery I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | C | 8시간 | 28,800 | – |
| [Dark Matter Ammo I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | – | A | 1시간 | 3,600 | – |
| [Dark Matter Ammo II](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | [Dark Matter Ammo I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | B | 6시간 | 21,600 | – |
| [Lancet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30분 | 1,800 | – |
| [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3시간 | 10,800 | – |
| [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30분 | 1,800 | – |
| [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3시간 | 10,800 | – |
| [Ember II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30분 | 1,800 | – |
| [Ember III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Ember II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3시간 | 10,800 | – |
| [Scatter II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30분 | 1,800 | – |
| [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Scatter II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3시간 | 10,800 | – |
| [Freeze Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4시간 | 14,400 | – |
| [EMP Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4시간 | 14,400 | – |
| [Shield Breaker](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 6시간 | 21,600 | – |
| [Toxic Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4시간 | 14,400 | – |
| [Marking Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4시간 | 14,400 | – |
| [Cooldown Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | C | 8시간 | 28,800 | – |
| [Gravitational N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | [N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | D | 1일 | 86,400 | 10 |
| [Support Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 6시간 | 21,600 | – |
| [Rocket Launcher II](/wiki/06-Items/Extras.md) | – | D | 2일 | 172,800 | – |
| [Rocket Launcher III](/wiki/06-Items/Extras.md) | [Rocket Launcher II](/wiki/06-Items/Extras.md) | D | 4일 | 345,600 | – |
| [Rocket Launcher IV](/wiki/06-Items/Extras.md) | [Rocket Launcher III](/wiki/06-Items/Extras.md) | D | 7일 | 604,800 | – |
| [Rocket Launcher V](/wiki/06-Items/Extras.md) | [Rocket Launcher IV](/wiki/06-Items/Extras.md) | D | 10일 | 864,000 | – |
| [Mine II](/wiki/06-Items/Extras.md#mine) | – | B | 3시간 | 10,800 | – |
| [Mine III](/wiki/06-Items/Extras.md#mine) | [Mine II](/wiki/06-Items/Extras.md#mine) | B | 6시간 | 21,600 | – |
| [Laser Optics I](/wiki/06-Items/Extras.md#laser-optics) | – | B | 3시간 | 10,800 | – |
| [Laser Optics II](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics I](/wiki/06-Items/Extras.md#laser-optics) | B | 6시간 | 21,600 | – |
| [Laser Optics III](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics II](/wiki/06-Items/Extras.md#laser-optics) | C | 10시간 | 36,000 | – |
| [Laser Optics IV](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics III](/wiki/06-Items/Extras.md#laser-optics) | D | 16시간 | 57,600 | – |
| [Laser Optics V](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics IV](/wiki/06-Items/Extras.md#laser-optics) | D | 1일 | 86,400 | – |
| [Miyuki](/wiki/02-Ships/Miyuki.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 1일 | 86,400 | 10 |
| [Miyuki II](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki](/wiki/02-Ships/Miyuki.md) | D | 1일 | 86,400 | 10 |
| [Miyuki III](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki II](/wiki/02-Ships/Miyuki.md) | D | 1일 | 86,400 | 10 |
| [Miyuki IV](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki III](/wiki/02-Ships/Miyuki.md) | D | 2일 | 172,800 | 10 |
| [Miyuki V](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki IV](/wiki/02-Ships/Miyuki.md) | D | 2일 | 172,800 | 10 |
| [Organic Scanner I](/wiki/06-Items/Extras.md) | – | A | 30분 | 1,800 | – |
| [Organic Scanner II](/wiki/06-Items/Extras.md) | [Organic Scanner I](/wiki/06-Items/Extras.md) | B | 2시간 | 7,200 | – |
| [Plating Bar](/wiki/03-Mechanics/Research.md) | – | D | 15시간 | 20,000 | – |
| [Shield Block](/wiki/03-Mechanics/Research.md) | – | D | 15시간 | 20,000 | – |
| [Absorber T](/wiki/03-Mechanics/Research.md) | – | D | 17시간 | 22,400 | – |
| [Shield Pip](/wiki/03-Mechanics/Research.md) | – | B | 3시간 | 4,000 | – |
| [Focus Lens](/wiki/03-Mechanics/Research.md) | – | D | 16시간 | 21,600 | – |
| [Crit Coil](/wiki/03-Mechanics/Research.md) | – | D | 18시간 | 24,000 | – |
| [Penetrator](/wiki/03-Mechanics/Research.md) | – | C | 10시간 | 13,800 | – |
| [Drive Line](/wiki/03-Mechanics/Research.md) | – | C | 10시간 | 13,800 | – |
| [Loop Engine](/wiki/03-Mechanics/Research.md) | – | D | 17시간 | 22,400 | – |
| [Evasion Fin](/wiki/03-Mechanics/Research.md) | – | D | 11시간 | 14,400 | – |
| [Flux Cell](/wiki/03-Mechanics/Research.md) | – | D | 15시간 | 20,000 | – |
| [Mender](/wiki/03-Mechanics/Research.md) | – | D | 18시간 | 24,000 | – |
| [Regen Coil](/wiki/03-Mechanics/Research.md) | – | C | 7시간 | 8,800 | – |
| [Aura Bar](/wiki/03-Mechanics/Research.md) | – | D | 15시간 | 20,000 | – |
| [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | – | D | 1일 | 86,400 | 10 |
| [Void Plate](/wiki/06-Items/Resources.md#void-plate) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | D | 1일 | 86,400 | 10 |
| [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core) | [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | D | 1일 | 86,400 | 10 |
| [Abyssal Lance](/wiki/06-Items/Lasers.md#lasers) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Helios Beam](/wiki/06-Items/Lasers.md#lasers), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2일 | 172,800 | 10 |
| [Damage Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Damage Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1일 | 86,400 | 10 |
| [Crit Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Crit Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1일 | 86,400 | 10 |
| [Penetration Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Penetration Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1일 | 86,400 | 10 |
| [Void Aegis Core](/wiki/06-Items/Shields.md#shield-cores) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Heavy Shield Core](/wiki/06-Items/Shields.md#shield-cores), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2일 | 172,800 | 10 |
| [Capacity Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Capacity Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1일 | 86,400 | 10 |
| [Absorption Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | [Absorption Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells), [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1일 | 86,400 | 10 |
| [Hull Plating IV](/wiki/06-Items/Hull-Plating.md#the-three-platings) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Hull Plating III](/wiki/06-Items/Hull-Plating.md#the-three-platings), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2일 | 172,800 | 10 |
| [Repair Drone V](/wiki/06-Items/Extras.md#repair-drones) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1일 | 86,400 | 10 |
| [Laser Optics VI](/wiki/06-Items/Extras.md#laser-optics) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Laser Optics V](/wiki/06-Items/Extras.md#laser-optics), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 3일 | 259,200 | 10 |
| [Engine IV](/wiki/06-Items/Propulsion.md#engines) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Engine III](/wiki/06-Items/Propulsion.md#engines), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2일 | 172,800 | 10 |
| [Impulse Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Impulse Thruster IV](/wiki/06-Items/Propulsion.md#thrusters), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1일 | 86,400 | 10 |
| [Momentum Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Momentum Thruster IV](/wiki/06-Items/Propulsion.md#thrusters), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1일 | 86,400 | 10 |
| [Adaptive Core IV](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Adaptive Core III](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1일 | 86,400 | 10 |
| [Abyssal Drone](/wiki/06-Items/Drones.md#available-drones) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Master Drone](/wiki/06-Items/Drones.md#available-drones), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 3일 | 259,200 | 10 |
| [Rivet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10시간 | 36,000 | 10 |
| [Lancet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10시간 | 36,000 | 10 |
| [Ember IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Ember III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10시간 | 36,000 | 10 |
| [Scatter IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10시간 | 36,000 | 10 |

연구 시간별 등급:

| 등급 | 연구 시간 | 기술 수 | 차례로 연구한 합계 | 과학 | Dark Matter |
| :--- | :--- | ---: | ---: | ---: | ---: |
| A | 30분~1시간 | 18 | 10시간 | 36,000 | 0 |
| B | 2시간~6시간 | 39 | 6일 1시간 | 515,200 | 0 |
| C | 7시간~10시간 | 27 | 10일 23시간 | 886,000 | 135 |
| D | 11시간~10일 | 63 | 93일 5시간 | 7,696,800 | 559 |
| 전체 |  | 147 | 110일 15시간 | 9,134,000 | 694 |

하나씩 차례로 연구하면 트리 전체에 110일 15시간이 걸립니다. 부스트를 계속 켜 두면 55일 7시간 30분이 걸리며, 부스트 56개와 Thulium 280,000이 듭니다. 과학은 같습니다.

<!-- research-technologies:end -->

## CPU {#the-cpus}

새 CPU도 여기서 연구한 다음 어셈블리에서 제작합니다. 같은 표와 설명이 [부가 장비](/wiki/06-Items/Extras.md#research-cpus) 페이지에도 있습니다.

<!-- research-cpus:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| CPU | 연구 시간 | 먼저 필요한 기술 | 제작에 필요한 Thulium | 제작 시간 |
| :--- | :--- | :--- | ---: | ---: |
| [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | 30분 | – | 12,000 | 5분 |
| [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | 10시간 | [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | 30,000 | 10분 |
| [Extra Slots CPU III](/wiki/06-Items/Extras.md#extra-slots-cpus) | 1일 | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | 75,000 | 15분 |
| [Base CPU I](/wiki/06-Items/Extras.md#base-cpus) | 3시간 | – | 8,000 | 5분 |
| [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | 10시간 | [Base CPU I](/wiki/06-Items/Extras.md#base-cpus), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | 20,000 | 10분 |
| [Jump CPU](/wiki/06-Items/Extras.md#jump-cpu) | 1일 | [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | 40,000 | 15분 |
| [Auto-Repair CPU](/wiki/06-Items/Extras.md#auto-repair-cpu) | 6시간 | – | 15,000 | 10분 |
| [Energetic Wall II](/wiki/06-Items/Extras.md#energetic-wall) | 6시간 | – | 600 | 2분 |
| [Auto-Rocket CPU](/wiki/06-Items/Extras.md#auto-rocket-cpu) | 10시간 | – | 20,000 | 15분 |
| [Mine II](/wiki/06-Items/Extras.md#mine) | 3시간 | – | 200 | 2분 |
| [Mine III](/wiki/06-Items/Extras.md#mine) | 6시간 | [Mine II](/wiki/06-Items/Extras.md#mine) | 400 | 5분 |
| [Organic Scanner I](/wiki/06-Items/Extras.md) | 30분 | – | 10,000 | 10분 |
| [Organic Scanner II](/wiki/06-Items/Extras.md) | 2시간 | [Organic Scanner I](/wiki/06-Items/Extras.md) | 20,000 | 15분 |

어느 것도 상점에서 팔지 않습니다. 기술을 연구한 뒤 어셈블리에서 CPU를 제작합니다. 트리에서 CPU에 마우스를 올리면 어셈블리가 무엇을 요구하는지 볼 수 있습니다.

### Extra Slots CPUs

- **기능.** Extra Slots CPU I·II·III은 모든 함선의 부가 슬롯을 3개, 5개, 7개 늘려 줍니다. 함선이 원래 3개를 가졌다면 총 6개, 8개, 10개이고, 2개를 가졌다면 5개, 7개, 9개입니다. 상위 CPU는 하위 CPU를 대체합니다. II가 I에 더해지지는 않습니다.
- **장착이 아니라 설치.** Extra Slots CPU는 아이템이 아닙니다. 어셈블리에서 받으면 Skylab에 설치되어 두 구성 모두의 모든 함선에 적용되고, 슬롯을 차지하지 않습니다. 초기화 후에도 남습니다.
- **순서대로.** 하나씩 차례로 제작하세요. II는 I이 설치된 뒤에, III은 II가 설치된 뒤에만 제작할 수 있으며, 그때까지는 어셈블리가 먼저 설치할 것을 알려 줍니다. 셋을 합치면 Thulium 117,000이 듭니다: 12,000, 30,000, 75,000.

### Jump CPU

- **기능.** 함선을 내 월드의 어느 기업 섹터(내 기업의 섹터든 다른 기업의 섹터든, 기지 섹터도 포함. `M`, `T`, `G`의 섹터 1~4)로든 점프시키며, 1회당 **Thulium 500**이 듭니다. 사용 횟수 제한은 없고 Thulium만 내면 됩니다. 위험 섹터(`DS`)나 중립 섹터(`N`)로는 가지 못합니다.
- **점프.** JMP 슬롯을 누르고 항성계 지도에서 섹터를 골라 확정하면, 함선이 5초 동안 충전한 뒤 그 섹터의 게이트에 도착하며, 일반 게이트 점프 후와 같은 보호를 받습니다. 도착 후 CPU는 30초 동안 재사용 대기에 들어갑니다.
- **전투 중에는 불가.** 발사하거나 피격당한 뒤 10초 이내에는 시작할 수 없고, 충전 중 발사하거나 피격당하면 점프가 취소됩니다. 이때는 아무것도 지불하지 않습니다. 은폐 중에는 점프할 수 없습니다.
- **중립 섹터에서는 불가:** 중립 섹터에 있거나 기업에 소속되지 않은 파일럿은 쓸 수 없습니다.
- 전투 중이 아니면 위험 섹터에서 떠날 수 있습니다.

### Base CPUs

- **기능.** 함선을 소속 기업의 기지에 있는 정거장 주변 안전 지대(`M-1`, `T-1`, `G-1`, Mission Control이 있는 섹터)로 순간이동시킵니다. Thulium은 들지 않습니다. 퀵슬롯의 BSE 슬롯에서 시작합니다.
- **전투 중에는 불가.** 충전은 10초이며 둘 다 같습니다. 발사하거나 피격당한 뒤 10초 이내, 은폐 중, 이미 기지의 안전 지대 안에 있을 때는 시작할 수 없고, 충전 중 발사하거나 피격당하면 취소됩니다.

| CPU | 사용 횟수 | 재사용 대기 |
| :--- | ---: | ---: |
| [Base CPU I](/wiki/06-Items/Extras.md#base-cpus) | 10 | 10분 |
| [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | 25 | 5분 |

- **소모형, 재충전 없음.** 사용할 때마다 CPU의 사용 횟수가 하나씩 줄고, 횟수가 다 떨어진 CPU는 사라집니다. 새로 제작하세요. 둘 다 장착했다면 상위인 II부터 사용됩니다.

### Auto-Repair CPU

- **기능.** 직접 출격시킬 수 있는 상황이 될 때마다, 부가 슬롯에 장착한 Repair Drone을 자동으로 출격시킵니다. 선체가 가득 차지 않았고, 드론이 이미 나와 있지 않으며, 마지막 피격 후 10초가 지났을 때입니다. 선체 기준치를 설정할 필요는 없습니다.
- 전용 부가 슬롯을 하나 차지하며, 같은 구성의 부가 슬롯에 Repair Drone이 없으면 아무것도 하지 않습니다. 능력 슬롯에 있는 Repair Drone은 내보내지 않습니다(그것은 Emergency Repair 버튼입니다).
- **드론을 직접 멈추면** 선체가 다시 가득 차거나 직접 드론을 출격시킬 때까지 CPU는 건드리지 않습니다.

### Auto-Rocket CPU

- **기능.** ON인 동안 전투 중(레이저가 외계인, 적 파일럿 또는 소행성을 겨누고 있을 때)에는, 로켓 발사 키를 눌러 쓸 수 있는 상황이 될 때마다 마지막에 쏜 로켓을 그 대상에게 자동으로 발사합니다. 조건은 로켓 타이머가 끝났고 그 로켓이 하나 이상 남아 있는 것입니다. 서버는 내가 쏠 때와 똑같이 발사마다 확인합니다. 소행성에도 함선과 똑같이 로켓을 쓰므로, 채굴만 할 때는 OFF로 두세요.
- **스위치.** 부가 장비 슬롯에 장착하고 ARL 슬롯을 눌러 ON과 OFF를 전환하세요. 처음엔 OFF이며, 다시 로그인해도 마지막으로 둔 상태 그대로입니다. 슬롯에 ON 또는 OFF가 표시되고 CPU가 발사할 때 빛납니다.
- **절대 하지 않는 것.** 대상을 스스로 고르지 않고, 안전 지대 안이나 은폐 중에는 쏘지 않으며, N.U.K.E.와 N.I.K.E.도 쏘지 않습니다. 내가 직접 쏜 로켓은 언제나 작동합니다. 3분 동안 키 입력, 클릭, 마우스 이동이 없으면 내가 무언가 할 때까지 대기합니다.
- **로켓이 없을 때.** 한 번만 알려 주고, 로켓이 생기면 곧바로 다시 발사합니다.


<!-- research-cpus:end -->
