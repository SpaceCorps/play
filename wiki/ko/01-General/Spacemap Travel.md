<!-- wiki-i18n source: e47ac2bfd2c3b6af -->
<!-- wiki-i18n title: 스페이스맵 이동 -->
# 스페이스맵 이동 {#spacemap-travel}

스페이스맵은 SpaceCorps 우주를 누비는 데 쓰는 항법 인터페이스입니다. 각 기업은 우주의 한 구역을 장악하고 있으며, 이 구역들은 안전한 탐험과 위험한 PvP 교전을 모두 가능하게 하는 특정한 구조로 배치되어 있습니다.

![Galaxy Gates](../../img/wiki-img/shots/gates.jpg)
![Sector DS-1 as the game draws it](../../img/wiki-img/shots/sector-DS-1.jpg)
![Sector DS-2 as the game draws it](../../img/wiki-img/shots/sector-DS-2.jpg)
![Sector DS-3 as the game draws it](../../img/wiki-img/shots/sector-DS-3.jpg)
![Sector DS-4 as the game draws it](../../img/wiki-img/shots/sector-DS-4.jpg)
![Sector G-1 as the game draws it](../../img/wiki-img/shots/sector-G-1.jpg)
![Sector G-2 as the game draws it](../../img/wiki-img/shots/sector-G-2.jpg)
![Sector G-3 as the game draws it](../../img/wiki-img/shots/sector-G-3.jpg)
![Sector G-4 as the game draws it](../../img/wiki-img/shots/sector-G-4.jpg)
![Sector M-1 as the game draws it](../../img/wiki-img/shots/sector-M-1.jpg)
![Sector M-2 as the game draws it](../../img/wiki-img/shots/sector-M-2.jpg)
![Sector M-3 as the game draws it](../../img/wiki-img/shots/sector-M-3.jpg)
![Sector M-4 as the game draws it](../../img/wiki-img/shots/sector-M-4.jpg)
![Sector T-1 as the game draws it](../../img/wiki-img/shots/sector-T-1.jpg)
![Sector T-2 as the game draws it](../../img/wiki-img/shots/sector-T-2.jpg)
![Sector T-3 as the game draws it](../../img/wiki-img/shots/sector-T-3.jpg)
![Sector T-4 as the game draws it](../../img/wiki-img/shots/sector-T-4.jpg)
![The Star System map: the sectors, the PvP sectors, the gates and the company routes, with the portal ring that joins each company's x-4 sector to the next company's x-3 sector](../../img/wiki-img/shots/star-system.jpg)

## 우주의 구조 {#the-universe-structure}

우주는 세 개의 주요 기업 구역(Mars, Terra, Galactic)과 중앙 PvP 구역으로 이루어져 있습니다.

- **x-1 (본거지)**: 각 기업의 시작 맵(M-1, T-1, G-1)입니다. 가장 안전한 구역입니다.
- **x-2 -> x-3**: 갈수록 더 강한 외계인이 나타나는 확장 구역입니다.
- **x-4 (경계)**: PvP 섹터로 향하는 관문이자 다른 기업의 `x-3`으로 향하는 관문입니다(아래의 링). 한가운데에 Mission Control 정거장이 있습니다.
- **DS-x (위험 섹터)**: 모든 기업을 잇는 중앙 PvP 구역으로, DS-1부터 DS-4까지입니다. 시즌 첫날부터 DS-1~DS-3에는 각각 펄서가 있고, 시즌 11일차부터는 그 옆에 거대 굴착기와 Dormant Swamp도 있습니다([위험 섹터](/wiki/01-General/Danger-Sectors.md)). Beta와 Gamma에서는 거대 굴착기가 시즌 첫날부터 서 있습니다.

정거장이 있는 곳은 본거지(`x-1`)와 경계(`x-4`)뿐입니다. **Mission Control**은 거기서 열리며, 미션 수락과 보상 수령도 정거장에서 1,600유닛 이내에서 합니다. 본거지 정거장에는 그 반경의 안전 지대가 있습니다. 섹터 한가운데에 있는 경계 정거장에는 안전 지대가 **없습니다**. Mission Control 지점일 뿐이며, 그곳의 파일럿도 공격받을 수 있습니다. 이곳은 본거지 도시의 한 구획에 불과한 작은 전초기지로, 관제탑, 레이더 돔, 착륙장, 통신 마스트가 있는 육각형 데크 하나로 이루어져 있습니다. 위험 섹터에는 `DS-1`을 포함해 정거장이 없습니다. 그곳의 안전 지대는 점프 게이트 주위의 660유닛 링뿐이며 Mission Control도 열 수 없으니, 미션은 정거장까지 날아가서 확인하세요.

Alpha, Beta, Gamma의 각 [월드](/wiki/03-Mechanics/Wipe-Timeline.md#worlds-alpha-beta-and-gamma)에는 이 맵 전체의 사본이 따로 있으며, 파일럿끼리 싸울 수 있는 곳은 월드에 따라 달라집니다. Alpha에서는 `x-4`와 `DS-x`에서만, Beta에서는 `x-1`을 제외한 모든 곳에서, Gamma에서는 모든 곳에서 가능합니다. 은하 지도는 내 월드의 규칙에 따라 섹터에 색을 입혀 보여 줍니다.

## 시각화 {#visualization}

아래의 은하 지도는 알려진 우주의 배치를 실시간으로 보여 줍니다. 게임에서는 이 지도가 **항성계** 창입니다.

```spacemap

```

[Jump CPU](/wiki/06-Items/Extras.md#jump-cpu)를 장착하면 이 지도에서 목적지도 고를 수 있습니다. 퀵슬롯의 CPU 슬롯(**JMP**)을 누르면 항성계 창이 선택 모드로 열립니다. CPU가 데려다줄 수 있는 섹터는 밝게 표시되고, 내가 있는 섹터와 위험 섹터는 어둡게 표시됩니다. 밝은 섹터에 포인터를 올리면 가격을 볼 수 있고, 클릭한 뒤 지도가 물으면 점프를 확정합니다(500 Thulium).

**Deep Void.** 항성계 창 위쪽의 스위치로 **일반** 맵과 **Deep Void** 맵을 바꿔 볼 수 있습니다. `DV-1`은 한 번 가 보기 전까지 `???`로 표시되며, 들어가는 방법에 대한 힌트가 나옵니다. 신호, `DS-4`에 있는 자기 월드의 Void Gate, 그리고 한 번 비행한 뒤에는 탐사한 비율입니다. 이 맵의 어떤 포털도 그곳으로 이어지지 않습니다. 들어가는 길은 Void Gate뿐입니다([Deep Void](/wiki/03-Mechanics/Deep-Void.md)). `DV-2`는 잃어버린 원정대의 마지막 단계인 *마지막 기록*을 완료할 때까지 `???`로 표시되며, 그곳으로 가는 포털은 `DV-1`에 있습니다.

## 이동 방법 {#how-to-travel}

스페이스맵 이동은 **점프 게이트**(포털)를 통해 이루어집니다. [Jump CPU](/wiki/06-Items/Extras.md#jump-cpu)는 또 하나의 방법으로, 게이트가 필요 없습니다(이 페이지 끝 참고).

1. **포털 찾기**: 포털은 보통 맵의 모서리나 가장자리에 있습니다.
2. **항법**: 포털 구조물 가까이로 함선을 몰고 가세요.
3. **작동**: 포털에서 500유닛 이내에서 **'J'** 키(기본값)를 누르거나 포털 위에 떠 있는 **점프 아이콘**을 클릭해 점프를 시작합니다. 범위 안에서는 아이콘이 키와 똑같이 점프를 시작하고, 범위 밖에서는 아이콘이 흐리게 표시되며 클릭하면 기체가 포털까지 날아간 뒤 도착하는 즉시 점프가 시작됩니다(다른 명령을 내리면 취소됩니다).
4. **기다리기**: 점프에는 **3초가 걸립니다**. 그동안 퀵슬롯 위의 막대(“점프 중…”)가 차오르고, 포털은 충전되면서 점점 더 밝게 빛납니다. 내가 점프할 때는 다른 파일럿에게도 포털의 같은 충전 모습이 보입니다. 함선은 계속 날 수 있지만, 시간이 다 될 때까지 포털에서 500유닛 이내에 머물러야 합니다. 범위를 벗어나면 점프가 취소됩니다(“포털이 너무 멀어 점프할 수 없습니다.” 메시지와 함께 막대가 붉게 변합니다). 점프하는 동안 **'J'** 키를 다시 누르면 아무 일도 일어나지 않고, 이미 점프 중이라는 안내만 표시됩니다.
5. **목적지**: 목적지 맵에서 대응하는 포털 앞에 도착합니다.

### 공격받는 중의 점프 {#jumping-under-fire}

- **위험 섹터 밖에서는** 외계인이든 다른 파일럿이든 공격을 받아도 점프가 중단되지 **않습니다**. 점프는 그대로 완료됩니다.
- **위험 섹터(`DS-1`~`DS-4`)** 안에서는 공격을 받는 동안 점프로 빠져나갈 수 없습니다. 파일럿이나 외계인이 최근 **10초** 안에 내 함선(실드든 선체든)을 타격했다면 점프가 시작되지 않으며(“공격을 받고 있습니다: 위험 섹터에서는 점프로 빠져나갈 수 없습니다.”), 점프 중에 타격을 받으면 점프가 취소됩니다(막대가 붉게 변하고 게임이 이유를 알려 줍니다). 블랙홀 방사선으로 입는 피해는 공격이 아니며, 안전 지대가 막아 낸 사격도 마찬가지입니다. 출발한 맵에서 받은 타격은 포털을 지나서까지 따라오지 않으므로, 도착할 때는 깨끗한 상태입니다.
- 한 번에 한 가지 일만 할 수 있습니다. 점프하는 동안에는 [화물 상자](/wiki/03-Mechanics/Cargo.md)를 회수할 수 없고, 점프를 시작하면 이미 시작한 회수는 포기됩니다.
- 점프 도중에 게임을 종료하거나 기지로 귀환하면 점프가 취소되어 도착하지 않습니다.
- **CPU의 워프는 포털 점프처럼 충전됩니다.** Jump CPU는 5초, Base CPU는 10초가 걸리며 퀵슬롯 위에 막대가 나타납니다. 내가 사격하거나 공격을 받으면 어느 섹터에서든 워프가 취소되며(아무것도 지불되거나 소모되지 않습니다), 사격하거나 공격을 받고 나서 10초 안에는 어느 CPU도 시작되지 않습니다. CPU의 슬롯을 다시 누르면 직접 취소할 수 있습니다.

### 점프 연결 {#jump-links}

- **기업 순환로**: 세 기업(Mars, Terra, Galactic) 모두 배치가 같습니다. 연결은 `1 <-> 2 <-> 3`, `2 <-> 4`, `3 <-> 4`로 이어집니다. 이렇게 보조 맵(`x-2`와 `x-3`)과 경계 맵(`x-4`) 사이에 순환로가 형성되며, `x-1`은 `x-2`에만 연결된 안전한 진입 지점의 꼬리 역할을 합니다. 시작 맵에는 포털이 하나뿐입니다.
- **위험 섹터 진입 게이트**: 각 기업의 경계 맵(`x-4`)은 자기 기업의 위험 섹터와 직접 연결됩니다:
  - `M-4`는 `DS-1`에 연결됩니다
  - `T-4`는 `DS-2`에 연결됩니다
  - `G-4`는 `DS-3`에 연결됩니다
- **링**: 각 기업의 경계 맵(`x-4`)에는 게이트가 하나 더 있어 **다음 기업**의 `x-3`으로 이어지며, 모든 `x-3`에는 돌아오는 게이트가 있습니다. 이 세 연결은 위험 섹터를 둘러싸는 링을 이루므로, 모든 기업에 나가는 길 하나와 들어오는 길 하나가 있습니다:
  - `M-4`는 Terra의 `T-3`에 연결됩니다
  - `T-4`는 Galactic의 `G-3`에 연결됩니다
  - `G-4`는 Mars의 `M-3`에 연결됩니다

  링은 어느 기업 소속이든 모든 파일럿에게 열려 있습니다. PvP 구역을 가로지르지 않고 기업의 맵 사이를 오가는 두 번째 길입니다. 링 게이트는 그 맵의 다른 게이트들과 떨어진 자기만의 구석에 서 있고, 주위에는 평소와 같은 660유닛의 안전 지대가 있으며, 점프는 다른 게이트에서와 똑같이 이루어집니다. 건너편에서 공격받을 수 있는지는 다른 곳과 마찬가지로 월드에 따라 다릅니다. Alpha에서는 `T-3`은 PvP 섹터가 아니지만 `T-4`는 PvP 섹터이고, Beta에서는 둘 다 PvP 섹터이며, Gamma에서는 모든 섹터가 PvP 섹터입니다.
- **침공 경로(기업 간 이동)**: 게이트를 통해 다른 기업의 영역에 들어가는 길은 두 가지입니다. 짧은 길은 링입니다. Mars 파일럿은 `M-4`에서 링 게이트를 지나 Terra의 `T-3`으로 들어가(Mars 본거지에서 점프 세 번, `M-1` → `M-2` → `M-4` → `T-3`) 거기서 `T-4`나 `T-2`로 나아갑니다. Galactic의 `G-4`는 같은 방식으로 Mars의 `M-3`으로, Terra의 `T-4`는 Galactic의 `G-3`으로 이어집니다. 긴 길은 PvP 구역을 가로지릅니다. `M-4`에서 위험 섹터 `DS-1`로 날아가 점프 게이트를 넘어 `DS-2`로 간 뒤, `T-4`를 통해 Terra 영역으로 들어갑니다. Galactic에 가려면 `DS-3`로 가는 점프 게이트를 넘어 `G-4`를 통해 들어갑니다.
- **위험 섹터 삼각형**: `DS-1`, `DS-2`, `DS-3`는 서로 모두 연결되어 있습니다. 각각 한 기업의 게이트가 있으며(`DS-1`에는 Mars, `DS-2`에는 Terra, `DS-3`에는 Galactic), `DS-4`에는 없습니다.
- **중앙 핵심부**: 바깥쪽 위험 섹터 세 곳(`DS-1`, `DS-2`, `DS-3`)은 모두 중앙 맵 **`DS-4`**(우주에서 가장 위험하고 보상이 큰 PvP 구역)에 직접 연결됩니다. 정중앙에는 **블랙홀**이 걸려 있습니다. 포털과 포털 사이의 항로는 멀리 비켜 있지만, 안으로 날아든 함선은 먼저 방사선을, 다음에 인력을 느끼고, 사건의 지평선에서 파괴됩니다. [블랙홀](/wiki/03-Mechanics/Black-Hole.md)을 참고하세요. 시즌 11일차부터 `DS-4`의 왼쪽 위 모서리에는 [Dormant Swamp](/wiki/03-Mechanics/Dormant-Swamp.md)가 있으며, 그 포대는 보이는 모든 함선을 쏩니다.

### Jump CPU {#the-jump-cpu}

[Jump CPU](/wiki/06-Items/Extras.md#jump-cpu)는 게이트 없이 함선을 내 월드의 어느 기업 섹터로든 보내며, 1회에 Thulium 500이 듭니다. 적의 본거지 섹터도 포함됩니다. 위험 섹터로는 가지 못하고, 전투 중에는 시작되지 않으며, 먼저 Skylab의 연구 센터에서 연구해야 합니다([연구](/wiki/03-Mechanics/Research.md)). [Base CPU](/wiki/06-Items/Extras.md#base-cpus)는 같은 방식으로 기지로 돌려보냅니다. 워프 CPU, 즉 Jump CPU와 Base CPU는 미션 아이템을 운반하는 동안에는 사용할 수 없습니다("미션 아이템을 운반하는 중에는 워프 CPU를 사용할 수 없습니다."). 게이트로 돌아가세요([미션 아이템](/wiki/03-Mechanics/Quests.md#quest-items)).
