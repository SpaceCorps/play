<!-- wiki-i18n source: a6cac910afb7b46d -->
<!-- wiki-i18n title: Tesseract 무리 -->
# Tesseract 무리 {#tesseract-swarm}

Tesseract 무리는 거대한 모함 한 척인 **Tesseract**와, 공격받는 동안 그것이 내놓는 **Facet**으로 이루어집니다. Tesseract는 [위험 섹터](/wiki/01-General/Danger-Sectors.md)인 `DS-4`의 정해진 자리에 머물고, 자기 무기는 없으며, 자기 섹터를 벗어나지 않습니다. 최강 파일럿들의 매우 큰 그룹을 위한 상대로, 선체와 실드가 Crystalys를 훨씬 능가하고 내버려 두면 곧바로 스스로 수리합니다. 위험 섹터는 PvP 섹터이므로 이 전투에는 Facet뿐 아니라 라이벌도 모여들 수 있습니다.

## 한눈에 보기 {#at-a-glance}

<!-- tesseract-glance:begin -->
<!-- Generated from server/Resources/Swarms.json (and Rockets.json, Values/ranking-config.json, Data/Seeds/items.json) by scripts/swarms-wiki.sh: don't edit by hand. -->

- **위치**: 위험 섹터 `DS-4`
- **개수**: 월드마다 하나
- **출현**: 시즌 4일차부터 초기화까지(베타와 감마: 시즌 1일차부터)
- **리더**: Tesseract
- **거점**: 섹터 맵의 25,900, 11,900 지점에서 2,500유닛 이내
- **재생**: Alpha에서 초당 125,000 HP, 선체가 먼저고 그다음 실드이며, 5초 동안 피해가 없으면 시작됩니다
- **부하**: 최대 100 × Facet, 리더가 공격받는 동안 5초마다 20기 추가
- **부하가 오는 조건**: 리더가 최근 5초 안에 공격받은 동안에만, 리더로부터 400유닛 이내에 나타납니다
- **추격자**: Facet마다 리더로부터 3,600유닛 이내에서 자기만의 짧은 비행을 반복하며 아무도 쫓지 않습니다. 리더를 공격한 파일럿이 사정거리 안에 들어오면 그중 가장 가까운 파일럿을 쏩니다. 쏠 상대가 없으면 리더 주위를 계속 날다가 마지막 공격 20초 뒤에 떠납니다
- **리더 격파 후**: 리더가 격파되고 1분 뒤에 부하는 사라집니다. 공격 중이어도 마찬가지입니다
- **복귀**: 리더가 격파되고 {{guide:vitals.respawn@Tesseract#1;Tesseract#2;Tesseract#3}} 뒤, 같은 섹터에서
- **다시 부르기**: [여행자 안내서](/wiki/03-Mechanics/Travelers-Guide.md)를 위해 5번 스캔하세요(Scanner II는 두 번으로 칩니다). 그다음 쓰러져 있는 동안 그 항목에서 다시 부를 수 있습니다. 호출 비용: 격납고의 6 Reinforced Hull Plate, 6 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate, 3 Power Core, 2 Ancient Control Unit와 14 Dark Matter, 그리고 Alpha 기준 870,500 크레딧과 1,741 Thulium(Beta는 2배, Gamma는 3배). 보스는 호출 1분 후에 당신의 월드 등급으로 도착하며, 이 섹터는 5분 동안 다시 호출할 수 없습니다. 아무도 건드리지 않은 보스는 10분 후에 떠나며 호출 비용은 돌려받습니다. 공격받았지만 아직 살아 있는 보스는 1시간 후에 떠나며 호출 비용은 돌려받지 못합니다.
- **알림**: 해당 섹터의 파일럿에게 리더가 나타날 때와 격파될 때 알려 줍니다. 이 줄들은 시스템 줄입니다. 채팅의 **시스템** 탭에 읽지 않은 줄 수와 함께 표시되고, **전체** 탭이나 **지역** 탭에는 나오지 않습니다. 킬 피드에 처치 공로를 인정받은 파일럿의 이름이 나옵니다.

<!-- tesseract-glance:end -->

## 구성원 {#the-members}

- **Tesseract**: Crystalys의 몇 배나 되는 정육면체 모함으로, 어두운 단조 철에 달아오른 이음매가 빛나며 머리 위에 이름이 표시됩니다. 공격받는 동안에는 앞쪽 벽의 격납고가 열리고, 지붕 위에서는 빛나는 정육면체가 격자 틀 안에서 돕니다. 수동적이어서 아무도 피해를 주지 않는 동안에는 자기 구역 안에서 천천히 떠돌고, 파일럿이 공격하면 그 자리에 멈춰 위치를 지킵니다. 아무것도 쏘지 않고 누구도 쫓지 않으며, 방어는 크기와 자가 수리, 그리고 내놓는 Facet입니다.
- **Facet**: 같은 어두운 철로 만든 작고 빠른 함선으로, 가장자리가 달아올라 빛나고 선수에는 밝은 렌즈가, 양옆에는 떠 있는 날개판 두 장이 있습니다. Tesseract가 공격받는 동안에만 존재합니다. 누구도 쫓지 않습니다. Tesseract 곁에 머무르며 그 주위의 무작위 지점으로 짧은 비행을 스스로 반복하고, Tesseract를 공격한 파일럿이 사정거리 안에 들어오면 그중 가장 가까운 파일럿을 쏩니다. Tesseract가 내버려지면 떠납니다. 어떤 함선보다 빨라서 무리에게서 도망쳐도 소용없지만, Tesseract에서 멀리 떨어져 있는 파일럿은 절대 공격받지 않습니다.

## 전투의 흐름 {#how-the-fight-goes}

- **아주 큰 그룹을 데려가 함께 공격하세요.** Tesseract의 선체와 실드는 수백만 포인트의 덩어리여서 강한 함선의 큰 그룹이라도 전투가 오래 걸리고, 보상은 피해량에 따라 나뉘므로 그 자리에 있는 모든 파일럿이 계산됩니다.
- **절대 내버려 두지 마세요.** *한눈에 보기* 목록의 시간 동안 아무도 피해를 주지 않으면 그 속도로 선체를 먼저, 그다음 실드를 수리하므로, 몇 초의 공백이 긴 1분의 수고를 되돌릴 수 있습니다. 완전히 수리된 Tesseract는 누가 피해를 줬는지 잊습니다. 보상과 전리품은 그것을 쓰러뜨리는 전투의 피해량으로 정해집니다.
- **공격할 때마다 Facet이 불려 옵니다.** Tesseract가 공격받는 동안 몇 초마다 한 무리의 Facet이 근처에 도착하며, *한눈에 보기* 목록의 상한까지 늘어납니다. 아무도 공격하지 않으면 오지 않고, 이미 있는 것들은 기다리다가 떠납니다.
- **Facet은 Tesseract 주위를 날아다니며 사정거리 안의 파일럿을 쏩니다.** 가장 많은 피해를 준 파일럿이나 특정 파일럿을 쫓지 않습니다. 각 Facet은 Tesseract를 둘러싼 넓은 고리의 무작위 지점으로 모든 방향에서 짧은 비행을 스스로 반복하고, Tesseract를 공격한 파일럿이 사정거리 안에 들어오면 그중 가장 가까운 파일럿을 쏩니다. 뭉쳐 있는 그룹은 Tesseract 주위에 흩어진 그룹보다 한 번에 사정거리 안에 드는 Facet이 적고 그 사격을 나눠 맞습니다. Facet은 선체와 실드가 적고 격추하면 [Phantasm](/wiki/04-Aliens/Phantasm.md)과 같은 보상을 주고, 근처 파일럿이 맞을 일제 사격을 하나 줄여 줍니다. Tesseract를 공격하지 않은 파일럿은 목표가 아닙니다.
- **충분히 멀리 떨어져 있으면 내버려 둡니다.** Facet은 Tesseract에서 *한눈에 보기* 목록의 거리보다 멀리는 가지 않습니다. 그 거리와 Facet 레이저의 사정거리 바깥에 있는 파일럿은 아무리 많은 피해를 입혔어도 공격받지 않습니다. 쏠 상대가 없는 Facet은 계속 Tesseract 주위를 날다가 Tesseract가 내버려지면 떠납니다.
- **Beta와 Gamma는 더 어렵습니다.** 그 월드의 무리는 더 강하며([월드](/wiki/05-Swarms/Swarms.md#the-worlds)), Tesseract의 자가 수리와 Facet의 일제 사격도 그만큼 강해집니다.
- **위험 섹터는 PvP입니다.** 라이벌이 전투 한가운데에서 그룹을 공격할 수 있습니다. 잔해 옆에는 라이벌이 기다릴 만한 상자가 남지 않습니다. 전리품은 [개인 상자](/wiki/03-Mechanics/Cargo.md#private-boxes)에 놓이며, 보상을 받는 진영에서 몫을 얻은 파일럿마다 하나씩 주어지고 그 파일럿만 보고 가져갈 수 있습니다. 동료와 함께 가세요.
- **Tesseract는 다시 나타납니다.** *한눈에 보기* 목록의 시간이 지나면 완전한 상태로 제자리에 돌아옵니다.

## 대장의 세 단계 {#the-leaders-three-steps}

<!-- mob-ladder:begin -->
<!-- Generated from server/Resources/MobAbilities.json (and the client's locales/<language>/mobs.toml) by scripts/mob-abilities-wiki.sh: don't edit by hand. -->

이 전투에는 세 단계가 있습니다([작동 방식](/wiki/03-Mechanics/Special-Abilities.md#the-bosses-three-steps)). 각각 한 번씩만 일어나며, 완전히 회복하면 처음부터 다시 시작합니다.

- **삼분의 이 아래**: Facets이(가) 평소 수를 넘어 20마리 한꺼번에 도착합니다.

<!-- mob-ladder:end -->

## 보상과 전리품 {#rewards-and-drops}

Tesseract의 보상은 그 전투의 무게에 걸맞습니다. 수많은 Crystalys를 합친 만큼이며, 받는 피해에 비해서는 가장 보상이 큰 외계인인 Crystalys보다 더 많습니다. 보상은 싸운 파일럿들 사이에서 피해량에 따라 나뉩니다([보스 처치 보상](/wiki/05-Swarms/Swarms.md#how-a-boss-kill-pays)). 가장 많은 피해를 입힌 파일럿을 위한 상자는 없습니다. 보상을 받는 진영에서 몫을 얻은 파일럿마다 Reinforced Hull Plate, Velkonite Reinforced Plate, Orvium Reinforced Plate, Power Core, Ancient Control Unit, Dark Matter가 든 자신만의 [개인 상자](/wiki/03-Mechanics/Cargo.md#private-boxes)를 받으며, 본인만 보고 가져갈 수 있고 10분 동안 남아 있습니다. 내용물은 [Clan Warden](/wiki/03-Mechanics/Clans.md#warden-pay-and-loot)의 전리품처럼 본인의 피해 몫으로 굴립니다. 피해의 5분의 1을 입힌 파일럿은 표에 있는 수량의 약 5분의 1을 받고, 그룹에서는 [몫을 얻은](/wiki/03-Mechanics/Cargo.md#personal-crates) 파일럿들이 그룹 몫을 똑같이 나눕니다. Dark Matter에는 파일럿별 상한이 있습니다. 한 번의 처치에서 받는 양은 몫이 아무리 커도 최대 5개이며(그룹에서는 먼저 각 파일럿의 몫을 떼어 내고, 상한은 각 파일럿에게 따로 적용됩니다), 상한을 넘는 양은 사라지고 다른 사람에게 나눠 주지 않습니다. Facet은 [Phantasm](/wiki/04-Aliens/Phantasm.md)과 같은 크레딧, Thulium, XP, 명예를 지급하고 처치로도 집계되지만(통계, 도전 과제, 드론과 P.E.T.의 경험치), 전리품은 없으며 PvE 포인트도 더하지 않습니다.

## 수치 {#the-numbers}

무리 함선의 세 월드에서의 수치입니다([월드](/wiki/05-Swarms/Swarms.md#the-worlds)).

<!-- tesseract-members:begin -->
<!-- Generated from server/Resources/Swarms.json (and Rockets.json, Values/ranking-config.json, Data/Seeds/items.json) by scripts/swarms-wiki.sh: don't edit by hand. -->

### Tesseract

바탕은 Crystalys이며, 선체는 그 1,250%입니다. 무기는 없고, 실드와 속도는 자체 값입니다.

| | Alpha | Beta | Gamma |
| :--- | ---: | ---: | ---: |
| 선체 | {{guide:vitals.hull@Tesseract#1}} | {{guide:vitals.hull@Tesseract#2}} | {{guide:vitals.hull@Tesseract#3}} |
| 실드 | {{guide:vitals.shield@Tesseract#1}} | {{guide:vitals.shield@Tesseract#2}} | {{guide:vitals.shield@Tesseract#3}} |
| 레이저 피해량(초당 일제 사격 1회) | 없음 | 없음 | 없음 |
| 속도 | {{guide:vitals.speed@Tesseract#1}} | {{guide:vitals.speed@Tesseract#2}} | {{guide:vitals.speed@Tesseract#3}} |
| 레이저 사거리 | – | – | – |
| 어그로 반경 | 공격받을 때만 | 공격받을 때만 | 공격받을 때만 |
| 5초 동안 피해가 없으면 초당 수리(선체 먼저, 그다음 실드) | 125,000 | 187,500 | 250,000 |
| 크레딧 | {{guide:spoils.pay.credits@Tesseract#1}} | {{guide:spoils.pay.credits@Tesseract#2}} | {{guide:spoils.pay.credits@Tesseract#3}} |
| Thulium | {{guide:spoils.pay.thulium@Tesseract#1}} | {{guide:spoils.pay.thulium@Tesseract#2}} | {{guide:spoils.pay.thulium@Tesseract#3}} |
| 경험치(XP) | {{guide:spoils.pay.experience@Tesseract#1}} | {{guide:spoils.pay.experience@Tesseract#2}} | {{guide:spoils.pay.experience@Tesseract#3}} |
| 명예 | {{guide:spoils.pay.honor@Tesseract#1}} | {{guide:spoils.pay.honor@Tesseract#2}} | {{guide:spoils.pay.honor@Tesseract#3}} |
| 처치당 PvE 포인트 | 42 | 42 | 42 |

**보상을 받는 진영에서 몫을 얻은 모든 파일럿을 위한 전리품**: 각자 상자 하나씩, 본인만 볼 수 있고, 이 수량 중 본인 몫이 들어 있습니다.

| 아이템 |
| :--- |
| {{guide:spoils.box@Tesseract#1;Tesseract#2;Tesseract#3}} |

### Facet

바탕은 Seeker이며, 선체는 그 2,500%, 레이저 피해량은 그 556%입니다. 실드와 속도와 사거리는 자체 값입니다.

| | Alpha | Beta | Gamma |
| :--- | ---: | ---: | ---: |
| 선체 | {{guide:vitals.hull@Facet#1}} | {{guide:vitals.hull@Facet#2}} | {{guide:vitals.hull@Facet#3}} |
| 실드 | {{guide:vitals.shield@Facet#1}} | {{guide:vitals.shield@Facet#2}} | {{guide:vitals.shield@Facet#3}} |
| 레이저 피해량(초당 일제 사격 1회) | {{guide:vitals.dps@Facet#1}} | {{guide:vitals.dps@Facet#2}} | {{guide:vitals.dps@Facet#3}} |
| 속도 | {{guide:vitals.speed@Facet#1}} | {{guide:vitals.speed@Facet#2}} | {{guide:vitals.speed@Facet#3}} |
| 레이저 사거리 | 900 | 900 | 900 |
| 어그로 반경 | 공격받을 때만 | 공격받을 때만 | 공격받을 때만 |
| 크레딧 | {{guide:spoils.pay.credits@Facet#1}} | {{guide:spoils.pay.credits@Facet#2}} | {{guide:spoils.pay.credits@Facet#3}} |
| Thulium | {{guide:spoils.pay.thulium@Facet#1}} | {{guide:spoils.pay.thulium@Facet#2}} | {{guide:spoils.pay.thulium@Facet#3}} |
| 경험치(XP) | {{guide:spoils.pay.experience@Facet#1}} | {{guide:spoils.pay.experience@Facet#2}} | {{guide:spoils.pay.experience@Facet#3}} |
| 명예 | {{guide:spoils.pay.honor@Facet#1}} | {{guide:spoils.pay.honor@Facet#2}} | {{guide:spoils.pay.honor@Facet#3}} |
| 처치당 PvE 포인트 | 0 | 0 | 0 |

**전리품**: 없음. 처치로 지급되는 것은 크레딧, Thulium, 경험치, 명예뿐입니다.

<!-- tesseract-members:end -->
