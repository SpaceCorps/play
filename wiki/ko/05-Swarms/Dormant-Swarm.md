<!-- wiki-i18n source: fcba1b51b68a9123 -->
<!-- wiki-i18n title: Dormant 무리 -->
# Dormant 무리 {#dormant-swarm}

Dormant 무리는 **Dormant Force**와 그 **Dormant Pulse**로 이루어진 함선 집단으로, 먼저 싸움을 걸지는 않지만 깨어나면 매우 강하게 때립니다. 월드마다 위험 섹터에 하나뿐입니다([Deep Void](/wiki/03-Mechanics/Deep-Void.md#the-dormant-swarms-visit)에는 하루에 한 번 오는 별도의 방문이 있습니다). 위험 섹터를 하나씩 옮겨 다니며, 무리 중에서 가장 힘든 전투와 가장 풍부한 전리품을 가진, 최강 함선들의 대규모 그룹을 위한 싸움입니다. 시즌 11일차부터는 `DS-4`의 [Dormant Swamp](/wiki/03-Mechanics/Dormant-Swamp.md)에서 시작하고, 더 일찍 돌아오며, 보상이 두 배입니다(*한눈에 보기* 목록 참고).

## 한눈에 보기 {#at-a-glance}

<!-- dormant-glance:begin -->
<!-- Generated from server/Resources/Swarms.json (and Rockets.json, Values/ranking-config.json, Data/Seeds/items.json) by scripts/swarms-wiki.sh: don't edit by hand. -->

- **위치**: 위험 섹터 `DS-1`, `DS-2`, `DS-3`, `DS-4`. 서로 사이를 비행합니다
- **개수**: 월드마다 하나
- **출현**: 시즌 4일차부터 초기화까지(베타와 감마: 시즌 1일차부터)
- **리더**: Dormant Force
- **부하**: 2 × Dormant Pulse, 리더와 함께 비행
- **부하가 머무는 범위**: 리더로부터 700유닛 이내
- **리더 격파 후**: Dormant Pulse가 리더를 이어받음
- **리더 격파 후**: 리더가 격파되고 30초 뒤에 부하는 사라집니다. 공격 중이어도 마찬가지입니다
- **이동**: 한 맵에 8~15분 동안 머문 뒤 다른 위험 섹터의 게이트로 날아갑니다. 위험 섹터 밖으로 나가는 게이트는 절대 쓰지 않고, 블랙홀의 고리 안으로도 들어가지 않습니다
- **복귀**: 무리 전체가 격파되고 {{guide:vitals.respawn@Dormant Force#1;Dormant Force#2;Dormant Force#3}} 뒤, 무작위 위험 섹터에서
- **다시 부르기**: [여행자 안내서](/wiki/03-Mechanics/Travelers-Guide.md)를 위해 5번 스캔하세요(Scanner II는 두 번으로 칩니다). 그다음 쓰러져 있는 동안 그 항목에서 다시 부를 수 있습니다. 호출 비용: 격납고의 2,590 Ultra Core, 2,590 Experimental Fusion Core와 2 Dark Matter, 그리고 Alpha 기준 389,000 크레딧과 778 Thulium(Beta는 2배, Gamma는 3배). 무리는 호출 1분 후에 호출한 위험 섹터에 도착하며, 그 섹터는 5분 동안 다시 호출할 수 없습니다. 시즌 11일차부터는 `DS-4`의 [Dormant Swamp](/wiki/03-Mechanics/Dormant-Swamp.md)에서만 호출할 수 있으며, 호출 비용은 크레딧과 Thulium이 ×2가 됩니다(재료는 그대로입니다). 아무도 건드리지 않은 보스는 10분 후에 떠나며 호출 비용은 돌려받습니다. 공격받았지만 아직 살아 있는 보스는 1시간 후에 떠나며 호출 비용은 돌려받지 못합니다.
- **시즌 11일차부터**: 무작위 위험 섹터 대신 `DS-4`의 [Dormant Swamp](/wiki/03-Mechanics/Dormant-Swamp.md)에 나타나고, 무리 전체가 격파되고 약 30분 뒤에 돌아오며, 모든 함선의 보상이 ×2가 됩니다(크레딧, Thulium, XP, 명예. 드랍은 그대로입니다)
- **알림**: 월드 전체의 파일럿에게 무리가 나타날 때와 격파될 때 알려 줍니다. 이 줄들은 시스템 줄입니다. 채팅의 **시스템** 탭에 읽지 않은 줄 수와 함께 표시되고, **전체** 탭이나 **지역** 탭에는 나오지 않습니다. 위험 섹터 맵과 은하 지도에 표시가 뜹니다. 킬 피드에 처치 공로를 인정받은 파일럿의 이름이 나옵니다.

<!-- dormant-glance:end -->

## 구성원 {#the-members}

- **Dormant Force**: 온전한 힘의 Wraith로, 레이저가 일반적인 장비의 3배로 강하게 때립니다. 무리를 이끌고, 공격받기 전까지는 비공격적이며, 처음 공격한 파일럿에게 **직선 로켓**을 발사합니다.
- **Dormant Pulse**: 온전한 힘의 Paragon으로, 같은 종류의 무거운 레이저를 가지며, 레이저 한 발의 위력은 Force의 두 배입니다. 자체 로켓도 가집니다. Pulse는 Force보다 레이저 수가 적어서 일제 사격 전체는 Force보다 크지만 두 배는 아닙니다(수치는 아래에 있습니다). Pulse는 Force 가까이에서 비행하며, Force가 격파되면 그중 하나가 리더를 이어받습니다.

모두 비공격적이어서 먼저 파일럿을 쫓지 않습니다. 하나를 공격하면 그 가까이 있는 나머지가 처음 공격한 파일럿을 상대로 전투에 합류합니다.

## 전투의 흐름 {#how-the-fight-goes}

- **찾으세요.** 나타나면 월드 전체에 알려지고, 위험 섹터 맵과 은하 지도에 표시가 뜹니다. *한눈에 보기* 목록의 시간 동안 한 맵에 머문 뒤 다른 위험 섹터의 게이트로 날아가 점프합니다. 위험 섹터 밖으로 나가는 게이트는 절대 쓰지 않고, 블랙홀의 고리 안으로도 들어가지 않습니다. 가장 느린 함선의 속도로 비행하며, 파일럿처럼 공격받는 동안에는 점프를 시작하거나 끝내지 않습니다. 시즌 11일차부터는 먼저 [Dormant Swamp](/wiki/03-Mechanics/Dormant-Swamp.md) 구역 바로 바깥에 나타나므로 그룹이 늪의 포대가 닿지 않는 곳에서 기다릴 수 있고, 그다음 `DS-4`의 게이트로 날아갑니다.
- **혼자서도, 소수로도 쓰러뜨릴 수 없습니다.** 레벨 8 파일럿 여덟 명이 Paragon을 타고 x2 또는 x4 탄약을 쓰면 Alpha에서 약 1분 만에 격파하며, 잃는 함선은 많아야 한 척입니다. Paragon 한 척은 격파당하고, x2 탄약으로는 세 척이나 네 척도 마찬가지입니다. Beta와 Gamma의 무리는 더 강하므로([월드](/wiki/05-Swarms/Swarms.md#the-worlds)) 그 월드에서는 더 큰 그룹이 필요합니다.
- **승부는 레이저가 가릅니다.** 합치면 로켓 없이도 1분이 안 되어 Paragon을 격파할 수 있고, 최고의 실드를 갖춘 Paragon도 2분이 안 되어 격파합니다. 가진 최고의 실드로 피해를 빠르게 입히세요.
- **한 척씩.** 각 함선은 자체 선체와 자체 보상이 있으므로 Force나 Pulse가 먼저 격파될 수 있습니다. 무리는 전체가 격파되었을 때만 교체되며, *한눈에 보기* 목록의 시간이 지난 뒤입니다.

## 대장의 세 단계 {#the-leaders-three-steps}

<!-- mob-ladder:begin -->
<!-- Generated from server/Resources/MobAbilities.json (and the client's locales/<language>/mobs.toml) by scripts/mob-abilities-wiki.sh: don't edit by hand. -->

이 전투에는 세 단계가 있습니다([작동 방식](/wiki/03-Mechanics/Special-Abilities.md#the-bosses-three-steps)). 각각 한 번씩만 일어납니다.

- **시작 시**: Dormant Pulses 중 하나라도 살아 있는 동안 모든 공격의 70%만 받습니다.
- **삼분의 이 아래**: Dormant Pulses이(가) 15초 동안 2.5초마다 로켓을 쏩니다.
- **삼분의 일 아래**: Dormant Pulses이(가) 모두 살아 있는 동안 6초 동안 매초 선체의 5%만큼 회복시켜 줍니다.

<!-- mob-ladder:end -->

## 보상과 전리품 {#rewards-and-drops}

각 함선은 입은 피해량에 따라 따로 보상을 지급하며([보스 처치 보상](/wiki/05-Swarms/Swarms.md#how-a-boss-kill-pays)), 각각 가장 많은 피해를 입힌 파일럿을 위한 상자를 떨어뜨립니다. **Force의 상자**가 상품으로, 대량의 x3과 x4 탄약, 한 종류의 영웅 등급 로켓, 그리고 가끔 N.I.K.E.나 N.U.K.E.가 들어 있습니다. **Pulse**는 Ancient Control Unit, Power Core, Dark Matter를 떨어뜨릴 수 있습니다. 이 무리와 1분 싸우면 가장 보상이 큰 외계인인 Crystalys와 1분 싸우는 것보다 보상이 많습니다. 시즌 11일차부터 모든 함선의 보상이 두 배입니다(*한눈에 보기* 목록 참고). 상자는 그대로입니다.

## 수치 {#the-numbers}

무리 함선의 세 월드에서의 수치입니다([월드](/wiki/05-Swarms/Swarms.md#the-worlds)). 표의 크레딧, Thulium, XP, 명예는 시즌 11일차 이전의 보상이며, 그날부터는 처치 한 번의 보상이 두 배입니다.

<!-- dormant-members:begin -->
<!-- Generated from server/Resources/Swarms.json (and Rockets.json, Values/ranking-config.json, Data/Seeds/items.json) by scripts/swarms-wiki.sh: don't edit by hand. -->

### Dormant Force

바탕은 Wraith이며, 선체는 그 100%, 레이저 피해량은 그 300%입니다. 속도와 사거리는 바탕이 된 함선의 것입니다. 5초마다 직선 로켓을 한 발 발사합니다: [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets).

| | Alpha | Beta | Gamma |
| :--- | ---: | ---: | ---: |
| 선체 | {{guide:vitals.hull@Dormant Force#1}} | {{guide:vitals.hull@Dormant Force#2}} | {{guide:vitals.hull@Dormant Force#3}} |
| 실드 | {{guide:vitals.shield@Dormant Force#1}} | {{guide:vitals.shield@Dormant Force#2}} | {{guide:vitals.shield@Dormant Force#3}} |
| 레이저 피해량(초당 일제 사격 1회) | {{guide:vitals.dps@Dormant Force#1}} | {{guide:vitals.dps@Dormant Force#2}} | {{guide:vitals.dps@Dormant Force#3}} |
| 속도 | {{guide:vitals.speed@Dormant Force#1}} | {{guide:vitals.speed@Dormant Force#2}} | {{guide:vitals.speed@Dormant Force#3}} |
| 레이저 사거리 | 800 | 800 | 800 |
| 어그로 반경 | 공격받을 때만 | 공격받을 때만 | 공격받을 때만 |
| 로켓 피해량(최대) | {{guide:behaviour.ability:rocket.damage@Dormant Force#1}} | {{guide:behaviour.ability:rocket.damage@Dormant Force#2}} | {{guide:behaviour.ability:rocket.damage@Dormant Force#3}} |
| 크레딧 | {{guide:spoils.pay.credits@Dormant Force#1}} | {{guide:spoils.pay.credits@Dormant Force#2}} | {{guide:spoils.pay.credits@Dormant Force#3}} |
| Thulium | {{guide:spoils.pay.thulium@Dormant Force#1}} | {{guide:spoils.pay.thulium@Dormant Force#2}} | {{guide:spoils.pay.thulium@Dormant Force#3}} |
| 경험치(XP) | {{guide:spoils.pay.experience@Dormant Force#1}} | {{guide:spoils.pay.experience@Dormant Force#2}} | {{guide:spoils.pay.experience@Dormant Force#3}} |
| 명예 | {{guide:spoils.pay.honor@Dormant Force#1}} | {{guide:spoils.pay.honor@Dormant Force#2}} | {{guide:spoils.pay.honor@Dormant Force#3}} |
| 처치당 PvE 포인트 | 25 | 25 | 25 |

**전리품**: 가장 많은 피해를 입힌 파일럿을 위한 상자 하나.

| 아이템 |
| :--- |
| {{guide:spoils.box@Dormant Force#1;Dormant Force#2;Dormant Force#3}} |

### Dormant Pulse

바탕은 Paragon이며, 선체는 그 100%, 레이저 피해량은 그 600%입니다. 속도와 사거리는 바탕이 된 함선의 것입니다. 5초마다 직선 로켓을 한 발 발사합니다: [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets).

| | Alpha | Beta | Gamma |
| :--- | ---: | ---: | ---: |
| 선체 | {{guide:vitals.hull@Dormant Pulse#1}} | {{guide:vitals.hull@Dormant Pulse#2}} | {{guide:vitals.hull@Dormant Pulse#3}} |
| 실드 | {{guide:vitals.shield@Dormant Pulse#1}} | {{guide:vitals.shield@Dormant Pulse#2}} | {{guide:vitals.shield@Dormant Pulse#3}} |
| 레이저 피해량(초당 일제 사격 1회) | {{guide:vitals.dps@Dormant Pulse#1}} | {{guide:vitals.dps@Dormant Pulse#2}} | {{guide:vitals.dps@Dormant Pulse#3}} |
| 속도 | {{guide:vitals.speed@Dormant Pulse#1}} | {{guide:vitals.speed@Dormant Pulse#2}} | {{guide:vitals.speed@Dormant Pulse#3}} |
| 레이저 사거리 | 800 | 800 | 800 |
| 어그로 반경 | 공격받을 때만 | 공격받을 때만 | 공격받을 때만 |
| 로켓 피해량(최대) | {{guide:behaviour.ability:rocket.damage@Dormant Pulse#1}} | {{guide:behaviour.ability:rocket.damage@Dormant Pulse#2}} | {{guide:behaviour.ability:rocket.damage@Dormant Pulse#3}} |
| 크레딧 | {{guide:spoils.pay.credits@Dormant Pulse#1}} | {{guide:spoils.pay.credits@Dormant Pulse#2}} | {{guide:spoils.pay.credits@Dormant Pulse#3}} |
| Thulium | {{guide:spoils.pay.thulium@Dormant Pulse#1}} | {{guide:spoils.pay.thulium@Dormant Pulse#2}} | {{guide:spoils.pay.thulium@Dormant Pulse#3}} |
| 경험치(XP) | {{guide:spoils.pay.experience@Dormant Pulse#1}} | {{guide:spoils.pay.experience@Dormant Pulse#2}} | {{guide:spoils.pay.experience@Dormant Pulse#3}} |
| 명예 | {{guide:spoils.pay.honor@Dormant Pulse#1}} | {{guide:spoils.pay.honor@Dormant Pulse#2}} | {{guide:spoils.pay.honor@Dormant Pulse#3}} |
| 처치당 PvE 포인트 | 11 | 11 | 11 |

**전리품**: 가장 많은 피해를 입힌 파일럿을 위한 상자 하나.

| 아이템 |
| :--- |
| {{guide:spoils.box@Dormant Pulse#1;Dormant Pulse#2;Dormant Pulse#3}} |

<!-- dormant-members:end -->
