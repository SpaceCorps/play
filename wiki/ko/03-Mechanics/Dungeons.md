<!-- wiki-i18n source: 2f87816823bffe40 -->
<!-- wiki-i18n title: 던전 -->
# 던전 {#dungeons}

<!-- wiki-search: dungeon; dungeons; gate; gates; clan gate; clan gates; clan dungeon; summon; warlord; gate warlord; boss; maze; loot zone; chest; card; vote; stage; instance; gate delta; gate epsilon; gate zeta; gate eta; gate theta; gate iota; gate goombah; gate pirate; gate crystalys; portal; clan portal; join; clan gate alerts; clan dungeon window; clan dungeon alerts; dungeon goombah; dungeon pirate; dungeon crystalys; dungeon warlord; 75 percent; three quarters; start room; fog; guards; locked room; boss room; booster; boosters; swarm assist; focus most wanted; zone of chaos; rocket barrage; 던전; 던전; 워로드; 미로; 스테이지; 전리품 구역; 카드; 포털; 클랜 포털; 부스터; 안개; 수호자; 시작 방; 잠긴 방; 무리 지원; 혼돈의 구역; 클랜 던전 알림; 클랜 던전; 클랜 던전 알림; 4분의 3; 75퍼센트; radiation donut; donut; 방사선 도넛 -->

**던전**은 끝에 **워로드**가 기다리는 닫힌 미로입니다(0.5.2 이전에는 게임에서 게이트라고 불렀습니다). [클랜](/wiki/03-Mechanics/Clans.md)의 부리더나 리더가 던전을 열고 클랜 은행에서 비용을 내면, 클랜원들이 하나의 [그룹](/wiki/03-Mechanics/Groups.md)으로 함께 날아 들어갑니다. 미로의 외계인을 뚫고 나아가며, 전리품 구역을 열어 구역마다 카드를 하나씩 고르고, 워로드를 쓰러뜨립니다. 모두 하나의 그룹으로 날아가며, 로켓의 범위 피해는 그룹에도 닿습니다. Ember, Scatter, N.U.K.E.의 폭발과 N.U.K.E.가 남기는 방사선 구역은 당신과 그룹원에게 다른 함선이 받는 피해의 절반을 줍니다. 어디로 쏘는지 주의하세요([그룹](/wiki/03-Mechanics/Groups.md#rules-of-engagement) 참고). 전투에 참여한 파일럿은 워로드가 쓰러질 때 아래 한도 안에서 보상을 받습니다. 던전은 클랜 페이지의 **던전** 탭에 있습니다.

던전은 외계인하고만 싸우는 곳입니다. 안에서는 클랜원을 포함해 누구도 공격할 수 없습니다. 외계인은 모델이 된 게임 속 외계인처럼, 쓰러질 때 보상을 지급합니다([외계인이 지급하는 보상](#what-the-aliens-pay)). 클리어 보상은 워로드의 것이므로, 클리어 보상을 받는 유일한 방법은 워로드가 쓰러질 때 전투에 참여하고 있는 것입니다.

던전은 [솔로 게이트](/wiki/03-Mechanics/Solo-Gates.md)가 아닙니다. 솔로 게이트는 나만 날아 들어가는 경기장으로, 에너지 물질화 장치로 찾은 부품으로 엽니다. 둘은 규칙, 보상, 제한이 따로 있습니다.

## 한눈에 보기 {#at-a-glance}

<!-- dungeons-glance:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **개방**: 시즌 1일째부터
- **던전을 여는 사람**: 부리더 또는 리더. 가격은 클랜 은행에서 나갑니다
- **그룹**: 클랜원 3~10명, 한 그룹으로
- **하루 던전 수**: 클랜당 UTC 하루 6개, 한 번에 하나만 열림
- **동시 던전 수**: 한 월드에 6개
- **맵**: Gate Delta, Gate Epsilon, Gate Zeta, Gate Eta, Gate Theta, Gate Iota
- **미로**: 8가지. 던전을 열 때 하나가 선택됩니다
- **보스 방**: Crystalys와 그 Twin의 75%를 파괴(올림)하고 모든 전리품 구역을 점령하면 열립니다
- **집결**: 모이고 시작하는 데 10분. 아무도 시작하지 않은 던전은 닫히고, 비용은 클랜 은행으로 돌아갑니다
- **제한 시간**: 시작부터 스테이지 1: 95분, 스테이지 2: 130분, 스테이지 3: 165분, 타락한 던전: 200분. 시간이 다 되면 던전은 실패하고 클리어 보상은 지급되지 않습니다
- **비었을 때**: 3분 동안 안에 아무도 없는 던전은 실패합니다
- **워로드가 쓰러진 뒤**: 던전은 안에 있는 파일럿을 위해 2분 동안 열려 있습니다
- **재입장**: 나갔거나 격추된 파일럿은 20초 이상의 간격을 두면 횟수 제한 없이 다시 들어올 수 있습니다

<!-- dungeons-glance:end -->

## 진행 방식 {#how-a-run-goes}

1. **소환.** 던전 탭에서 [부리더나 리더](/wiki/03-Mechanics/Clans.md#hierarchy-roles)가 스테이지를 고르고 **소환**을 누릅니다. 비용은 [클랜 은행](/wiki/03-Mechanics/Clans.md#clan-economy-taxation)에서 나가며, 던전은 위 목록의 맵 중 하나를 받습니다. 아무도 시작하지 않은 던전은 닫히고, 비용은 은행으로 돌아갑니다.
2. **입장.** 클랜원은 비행 중에 클랜 창에서 **입장**을 누르거나, 클랜 포털로 점프하거나, 알림 카드에서 **참가**를 누릅니다(입장하기 참고). 모두 시작 방에 도착하며, 안에 있는 파일럿이 던전의 그룹이 됩니다.
3. **시작.** 시작 방은 미로의 한쪽 끝에 있는 작은 방이고, 던전이 모이는 동안 문이 닫혀 있습니다. 안에는 외계인이 없어서 안전하게 기다릴 수 있습니다. 던전이 기다리는 파일럿이 모두 안에 들어오고 그룹이 충분히 크면 던전은 **저절로 시작**됩니다. 기다리는 대상은 접속 중이고, 자리를 비우지 않았고, 들어온 파일럿의 그룹에 있는 클랜원이며, 그룹이 가득 차면 곧바로 시작합니다. 던전을 연 파일럿이나 임원은 **시작**을 눌러서 안에 있는 파일럿이 충분하다면 그들만으로 더 일찍 시작할 수 있습니다. 떠난 파일럿은 더 이상 기다리지 않습니다. 아직 들어오지 않았는데 그룹을 나갔거나 접속을 끊은 파일럿도 마찬가지입니다. 던전이 시작되면 문이 영구히 열리고, 그 뒤에는 이미 안에 있던 파일럿만 돌아올 수 있습니다.
4. **미로를 뚫고 나아가기.** 미로의 한쪽 끝으로 들어가면 반대쪽 끝의 잠긴 방에서 워로드가 기다립니다. 미로는 어둡습니다. 그룹이 탐색한 곳과 그룹의 기체 가까이만 보입니다. 외계인은 복도에서 무리를 지어 기다리고 있고, 무리는 파일럿이 그 무리가 있는 복도 구간으로 날아든 순간 나타나 미로를 가로질러 그룹을 쫓아옵니다.
5. **전리품 구역 열기.** 미로 안의 고리가 구역을 표시합니다. 하나를 지켜 내면 그룹이 카드에 투표하고, 그 카드는 워로드의 보상과 함께 지급됩니다. 모든 구역을 점령해야 워로드 방의 문이 열립니다.
6. **보스 방 잠금 해제.** 미로의 Crystalys와 그 Twin의 4분의 3을 파괴하고 모든 전리품 구역을 점령하면 워로드 방의 문이 열립니다. 그때까지 워로드는 피해를 입지 않습니다. 나머지 외계인은 그대로 남아 있으며, 그들도 파괴할 수 있습니다.
7. **워로드 쓰러뜨리기.** 실드와 선체를 부수고, 능력에 대응하세요. 워로드가 쓰러지면 던전이 클리어됩니다.
8. **보상 받기.** 보상은 워로드가 쓰러지는 순간에 지급됩니다. 던전은 안에 있는 파일럿을 위해 잠시 더 열려 있다가 닫힙니다.

## 입장하기 {#entering}

던전에 들어가려면 **비행 중인 기체**가 필요합니다. 먼저 **플레이**를 누른 뒤 클랜 창을 여세요. 그리고 클랜원이 충분히 모인 [그룹](/wiki/03-Mechanics/Groups.md)이 필요합니다. 스테이지가 요구하는 **레벨**도 필요하고, 이미 다른 던전 안에 있으면 안 됩니다. 던전의 그룹에는 인원 제한이 있어서, 가득 차면 아무도 더 들어올 수 없습니다.

던전은 부리더나 리더가 열며, 클랜은 한 번에 하나만, 하루에 열 수 있는 수까지만 열 수 있습니다. 클랜 은행에 비용이 있어야 합니다. 클랜은 바로 앞 스테이지를 클리어한 뒤에야 다음 스테이지를 열 수 있습니다.

던전 안에서는 월드를 바꿀 수 없고, Jump CPU와 Base CPU는 작동하지 않습니다. 클랜 던전 창의 **나가기** 버튼은 밖으로 내보냅니다. 먼저 확인을 묻지만, 워로드가 이미 쓰러졌다면 바로 나갑니다. 나갔거나 파괴된 파일럿은 다시 들어올 수 있습니다. 몇 번까지 가능한지, 두 번 사이에 얼마나 기다려야 하는지는 **한눈에 보기** 아래 목록에 나옵니다.

### 클랜 포털과 알림 {#the-clan-portal-and-the-call}

던전이 열리면 클랜은 각 기업의 본거지 맵(`M-1`, `T-1`, `G-1`)에서, 정거장의 안전 구역에서 조금 떨어진 곳에 그 던전용 **포털**을 얻습니다. 클랜 파일럿만 볼 수 있고, 다른 사람에게는 없는 것과 같습니다. 포털에는 자체 안전 구역이 없습니다. 가까이 날아가 다른 포털처럼 점프하면 **입장**의 규칙에 따라 던전으로 들어갑니다. 비행 중인 기체, 클랜원이 충분한 그룹, 스테이지가 요구하는 레벨, 그리고 그룹의 빈자리가 필요합니다. 던전이 시작된 뒤에는 이미 안에 있던 파일럿만 쓸 수 있습니다. 던전이 끝나면 포털은 사라집니다.

클랜의 던전이 모이는 중인데 다른 곳을 날고 있으면 **알림**이 옵니다. 비행 화면 위쪽의 카드와 소리입니다. 누가 던전을 열었는지, 안에 파일럿이 몇 명 있는지, 던전이 얼마나 더 열려 있는지 알려 줍니다. **참가**를 누르면 던전 탭의 **입장**처럼 안으로 날아가고, 던전을 나가면 기체는 원래 있던 곳으로 돌아옵니다. 그룹이 너무 작은 동안에는 참가가 회색입니다. **나중에**를 누르면 그 던전의 카드가 숨겨집니다. 그룹이 이미 안에 있고 던전이 당신을 기다리고 있으면 카드에 그렇게 적힙니다. 카드는 비행 중인 클랜 파일럿(정거장에 도킹한 파일럿에게는 가지 않습니다)에게, 스테이지가 요구하는 레벨을 가진 경우에만 갑니다. 카드와 소리는 설정 › 일반 › 그룹의 **클랜 던전 알림**으로 끌 수 있습니다.

### 클랜 던전 창 {#the-clan-dungeon-window}

던전 안에서는 진행에 전용 창인 **클랜 던전**가 있습니다. 지난 시간과 남은 시간, 날고 있는 외계인 수와 파괴한 수, 그룹이 지금 해야 할 일(미로 탐색, 구역 지키기, 보스 찾기, Crystalys와 그 Twin의 4분의 3 파괴 및 모든 전리품 구역 점령, 워로드 처치), 구역 안에 있는 동안의 유지 막대, 워로드의 능력과 그 카운트다운, 그리고 **나가기** 버튼을 보여 줍니다. 다른 창과 같은 창입니다. 제목 표시줄을 끌어 옮기고, 모서리의 붉은 불로 닫습니다. 던전에 들어가면 저절로 열리며, 던전마다 한 번입니다. 닫으면 다음 던전까지 닫힌 채로 있습니다. 던전 안에 있는 동안 도구 모음에 **클랜 던전** 버튼이 있습니다. 창이 닫혀 있는 동안, 곧 시작되거나 작동 중인 워로드의 능력은 이름과 카운트다운이 적힌 한 줄 띠로 나타납니다. 띠를 클릭하면 창이 다시 열립니다. 보상 투표나 부스터 선택이 열려 있는데 그 창이 닫혀 있으면, 클랜 던전 창에 그것을 위한 줄이 생기며 카운트다운과 창을 다시 여는 **선택** 버튼이 표시됩니다.

## 스테이지 {#the-stages}

던전에는 스테이지가 있고, 스테이지가 난이도입니다. 높은 스테이지일수록 외계인이 더 단단하고 더 세게 때리며, 보상도 더 많습니다. 표의 배수는 외계인의 것입니다. 피해는 그들의 레이저와 로켓을 뜻합니다. 워로드는 표를 따르지 않고 스테이지마다 자기만의 수치가 있으며, 아래에 있습니다. 표에는 스테이지가 첫 스테이지에 비해 외계인을 몇 배나 보내는지도 나와 있습니다. **가격**은 던전이 열릴 때 클랜 은행에서 빠져나갑니다.

<!-- dungeons-stages:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| 스테이지 | 요구 조건 | 외계인의 선체와 실드 | 외계인의 수 | 외계인의 피해 | 던전 가격(크레딧, 클랜 은행에서) |
| :--- | :--- | ---: | ---: | ---: | ---: |
| **스테이지 1** | 레벨 6 이상 | ×1 | ×1 | ×1 | 500,000 |
| **스테이지 2** | 레벨 7 이상 | ×1.5 | ×1 | ×1.5 | 1,000,000 |
| **스테이지 3** | 레벨 8 이상 | ×2 | ×1 | ×2 | 2,000,000 |
| **타락한 던전** | 레벨 9 이상 | ×2.5 | ×1 | ×4 | 4,000,000 |

<!-- dungeons-stages:end -->

## 미로 {#the-maze}

각 던전은 자기 맵에 있는 닫힌 미로이고, 위 목록의 맵 중 하나이며, 미로는 여러 배치 중 하나입니다. 미로는 맵 전체를 끝에서 끝까지 채웁니다. 단단한 벽으로 된 방과 복도의 격자입니다. 기체는 벽을 지나갈 수 없고, 벽은 총탄도 막으므로 엄폐물입니다. 운석은 위에서 떨어지며, 벽은 운석을 막지 못합니다.

**방과 문.** 착륙하는 시작 방과 반대쪽 끝의 워로드 방에는 각각 문이 하나씩 있습니다. 닫힌 문은 기체, 총탄, 외계인 모두에게 벽입니다. 시작 문은 던전이 시작되면 열립니다. 워로드의 문은 Crystalys와 그 Twin의 4분의 3이 파괴되고 모든 전리품 구역이 점령될 때까지 잠겨 있습니다([잠긴 방](#the-locked-room) 참고). 그 사이에 미로에는 전리품 구역마다 전리품 방이 하나씩 있습니다.

**안개.** 미로는 어둡습니다. 비행 중에 벽과 외계인은 그룹이 지나간 곳과, 그룹의 각 기체 주변 가까운 곳에서만 보입니다. 일행 중 한 명이 들어가면 그 방은 탐색된 것으로 칩니다. 미니맵도 같습니다. 그룹이 탐색하는 대로 채워지는 층 전체의 지도로, 입구, 워로드의 문, 찾아낸 구역, 그리고 찾아낸 뒤의 워로드가 표시됩니다. 같은 그룹의 파일럿은 항상 표시됩니다.

## 외계인 {#the-aliens}

네 종류의 외계인이 미로를 지킵니다. 이들은 복도에서 무리를 지어 기다리며, 방에 있는 일은 없고, 파일럿이 무리가 있는 복도 구간으로 날아든 순간 무리가 나타납니다. 파일럿이 가 본 적 없는 곳에는 지도에 아무것도 없으므로, 당신이 도착하기 전에 벽 너머 미로 깊은 곳에 무리가 서 있는 일은 없습니다. 무리는 자리를 기다리지 않습니다. 이미 몇 마리가 나와 있든 같은 순간에 지도 위에 나타납니다. 복도 구간 하나에는 무리 하나만 있으므로, 날아든 구간에서 만나는 것은 무리 하나이지 여러 무리의 합이 아닙니다(열 명의 그룹은 구간보다 무리가 많아서, 그곳에서는 한 구간에 무리 둘이 있고 둘 다 나옵니다). 나온 무리는 기다려 주지 않고 미로를 가로질러 그룹을 쫓으며, 모두를 놓친 무리는 나온 곳으로 돌아가 회복합니다. 무리는 한 번만 나옵니다. 파괴한 무리는 돌아오지 않고, 날아서 떠난 무리는 지도 위에 남습니다. 전리품 구역의 물결은 다릅니다. 던전은 한 번에 공중에 둘 수 있는 외계인 수에 한도가 있고, 이 수는 그룹의 크기에 따라 늘어나므로, 그 한도를 넘게 되는 물결은 자리를 기다리고, 파괴한 무리가 있으면 다음 물결이 들어옵니다. 그룹이 클수록 외계인을 비례해서 더 많이 만나고, 작으면 덜 만나지만, 외계인 종류가 하나 아래로 내려가는 일은 없습니다.

<!-- dungeons-population:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| 외계인, 5명 그룹 기준 | 스테이지 1 | 스테이지 2 | 스테이지 3 | 타락한 던전 |
| :--- | ---: | ---: | ---: | ---: |
| Dungeon Goombah | 156 | 156 | 156 | 156 |
| Dungeon Pirate | 34 | 34 | 34 | 34 |
| Dungeon Crystalys | 34 | 34 | 34 | 34 |
| Dungeon Crystalys Twin | 11 | 11 | 11 | 11 |
| 합계 | 235 | 235 | 235 | 235 |
| 보스 방을 열려면 | 34 | 34 | 34 | 34 |
| 전리품 구역의 물결 | 12 × Dungeon Goombah와 1 × Dungeon Crystalys | 12 × Dungeon Goombah와 1 × Dungeon Crystalys | 12 × Dungeon Goombah와 1 × Dungeon Crystalys | 12 × Dungeon Goombah와 1 × Dungeon Crystalys |

- **전리품 구역의 물결이 자리를 기다리는 때**: 그룹의 파일럿 1명당 10마리, 또는 전체 70마리가 살아 있을 때

<!-- dungeons-population:end -->

종류별 수치입니다. 선체와 실드는 평소 값에 해당 열의 스테이지 배율을 곱한 값입니다.

<!-- dungeons-enemies:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

### Dungeon Goombah

- **외형**: Goombah
- **무리 규모**: 6
- **보상과 전리품 기준**: Goombah

|  | 스테이지 1 | 스테이지 2 | 스테이지 3 | 타락한 던전 |
| :--- | ---: | ---: | ---: | ---: |
| 선체 | {{guide:vitals.hull@Dungeon Goombah}} | {{guide:vitals.hull*1.5@Dungeon Goombah}} | {{guide:vitals.hull*2@Dungeon Goombah}} | {{guide:vitals.hull*2.5@Dungeon Goombah}} |
| 실드 | {{guide:vitals.shield@Dungeon Goombah}} | {{guide:vitals.shield*1.5@Dungeon Goombah}} | {{guide:vitals.shield*2@Dungeon Goombah}} | {{guide:vitals.shield*2.5@Dungeon Goombah}} |
| 레이저 피해량(초당 일제 사격 1회) | {{guide:vitals.dps@Dungeon Goombah}} | {{guide:vitals.dps*1.5@Dungeon Goombah}} | {{guide:vitals.dps*2@Dungeon Goombah}} | {{guide:vitals.dps*4@Dungeon Goombah}} |
| 속도 | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} |
| 레이저 사거리 | 800 | 800 | 800 | 800 |
| 어그로 반경 | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} |
| 보상과 전리품 (원본 대비 배수) | ×1 | ×1.5 | ×2 | ×2.5 |
| 격파당 크레딧 | {{guide:spoils.pay.credits@Goombah#1}} | {{guide:spoils.pay.credits*1.5@Goombah#1}} | {{guide:spoils.pay.credits*2@Goombah#1}} | {{guide:spoils.pay.credits*2.5@Goombah#1}} |
| 격파당 Thulium | {{guide:spoils.pay.thulium@Goombah#1}} | {{guide:spoils.pay.thulium*1.5@Goombah#1}} | {{guide:spoils.pay.thulium*2@Goombah#1}} | {{guide:spoils.pay.thulium*2.5@Goombah#1}} |
| 격파당 경험치 | {{guide:spoils.pay.experience@Goombah#1}} | {{guide:spoils.pay.experience*1.5@Goombah#1}} | {{guide:spoils.pay.experience*2@Goombah#1}} | {{guide:spoils.pay.experience*2.5@Goombah#1}} |
| 격파당 명예 | {{guide:spoils.pay.honor@Goombah#1}} | {{guide:spoils.pay.honor*1.5@Goombah#1}} | {{guide:spoils.pay.honor*2@Goombah#1}} | {{guide:spoils.pay.honor*2.5@Goombah#1}} |

### Dungeon Pirate

- **외형**: Pirate Boss
- **무리 규모**: 2
- **보상과 전리품 기준**: Pirate Boss
- **로켓**: 5초마다 직선 로켓 1발, 사거리 1,100 유닛

|  | 스테이지 1 | 스테이지 2 | 스테이지 3 | 타락한 던전 |
| :--- | ---: | ---: | ---: | ---: |
| 선체 | {{guide:vitals.hull@Dungeon Pirate}} | {{guide:vitals.hull*1.5@Dungeon Pirate}} | {{guide:vitals.hull*2@Dungeon Pirate}} | {{guide:vitals.hull*2.5@Dungeon Pirate}} |
| 실드 | {{guide:vitals.shield@Dungeon Pirate}} | {{guide:vitals.shield*1.5@Dungeon Pirate}} | {{guide:vitals.shield*2@Dungeon Pirate}} | {{guide:vitals.shield*2.5@Dungeon Pirate}} |
| 레이저 피해량(초당 일제 사격 1회) | {{guide:vitals.dps@Dungeon Pirate}} | {{guide:vitals.dps*1.5@Dungeon Pirate}} | {{guide:vitals.dps*2@Dungeon Pirate}} | {{guide:vitals.dps*4@Dungeon Pirate}} |
| 로켓 피해 | {{guide:behaviour.ability:rocket.damage@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*1.5@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*2@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*4@Dungeon Pirate}} |
| 속도 | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} |
| 레이저 사거리 | 700 | 700 | 700 | 700 |
| 어그로 반경 | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} |
| 보상과 전리품 (원본 대비 배수) | ×1 | ×1.5 | ×2 | ×2.5 |
| 격파당 크레딧 | {{guide:spoils.pay.credits@Pirate Boss#1}} | {{guide:spoils.pay.credits*1.5@Pirate Boss#1}} | {{guide:spoils.pay.credits*2@Pirate Boss#1}} | {{guide:spoils.pay.credits*2.5@Pirate Boss#1}} |
| 격파당 Thulium | {{guide:spoils.pay.thulium@Pirate Boss#1}} | {{guide:spoils.pay.thulium*1.5@Pirate Boss#1}} | {{guide:spoils.pay.thulium*2@Pirate Boss#1}} | {{guide:spoils.pay.thulium*2.5@Pirate Boss#1}} |
| 격파당 경험치 | {{guide:spoils.pay.experience@Pirate Boss#1}} | {{guide:spoils.pay.experience*1.5@Pirate Boss#1}} | {{guide:spoils.pay.experience*2@Pirate Boss#1}} | {{guide:spoils.pay.experience*2.5@Pirate Boss#1}} |
| 격파당 명예 | {{guide:spoils.pay.honor@Pirate Boss#1}} | {{guide:spoils.pay.honor*1.5@Pirate Boss#1}} | {{guide:spoils.pay.honor*2@Pirate Boss#1}} | {{guide:spoils.pay.honor*2.5@Pirate Boss#1}} |

### Dungeon Crystalys

- **외형**: Crystalys
- **무리 규모**: 2
- **보상과 전리품 기준**: Crystalys

|  | 스테이지 1 | 스테이지 2 | 스테이지 3 | 타락한 던전 |
| :--- | ---: | ---: | ---: | ---: |
| 선체 | {{guide:vitals.hull@Dungeon Crystalys}} | {{guide:vitals.hull*1.5@Dungeon Crystalys}} | {{guide:vitals.hull*2@Dungeon Crystalys}} | {{guide:vitals.hull*2.5@Dungeon Crystalys}} |
| 실드 | {{guide:vitals.shield@Dungeon Crystalys}} | {{guide:vitals.shield*1.5@Dungeon Crystalys}} | {{guide:vitals.shield*2@Dungeon Crystalys}} | {{guide:vitals.shield*2.5@Dungeon Crystalys}} |
| 레이저 피해량(초당 일제 사격 1회) | {{guide:vitals.dps@Dungeon Crystalys}} | {{guide:vitals.dps*1.5@Dungeon Crystalys}} | {{guide:vitals.dps*2@Dungeon Crystalys}} | {{guide:vitals.dps*4@Dungeon Crystalys}} |
| 속도 | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} |
| 레이저 사거리 | 900 | 900 | 900 | 900 |
| 어그로 반경 | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} |
| 보상과 전리품 (원본 대비 배수) | ×1 | ×1.5 | ×2 | ×2.5 |
| 격파당 크레딧 | {{guide:spoils.pay.credits@Crystalys#1}} | {{guide:spoils.pay.credits*1.5@Crystalys#1}} | {{guide:spoils.pay.credits*2@Crystalys#1}} | {{guide:spoils.pay.credits*2.5@Crystalys#1}} |
| 격파당 Thulium | {{guide:spoils.pay.thulium@Crystalys#1}} | {{guide:spoils.pay.thulium*1.5@Crystalys#1}} | {{guide:spoils.pay.thulium*2@Crystalys#1}} | {{guide:spoils.pay.thulium*2.5@Crystalys#1}} |
| 격파당 경험치 | {{guide:spoils.pay.experience@Crystalys#1}} | {{guide:spoils.pay.experience*1.5@Crystalys#1}} | {{guide:spoils.pay.experience*2@Crystalys#1}} | {{guide:spoils.pay.experience*2.5@Crystalys#1}} |
| 격파당 명예 | {{guide:spoils.pay.honor@Crystalys#1}} | {{guide:spoils.pay.honor*1.5@Crystalys#1}} | {{guide:spoils.pay.honor*2@Crystalys#1}} | {{guide:spoils.pay.honor*2.5@Crystalys#1}} |

### Dungeon Crystalys Twin

- **외형**: Crystalys, 1.4배 크기
- **무리 규모**: 1
- **보상과 전리품 기준**: Crystalys

|  | 스테이지 1 | 스테이지 2 | 스테이지 3 | 타락한 던전 |
| :--- | ---: | ---: | ---: | ---: |
| 선체 | {{guide:vitals.hull@Dungeon Crystalys Twin}} | {{guide:vitals.hull*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.hull*2@Dungeon Crystalys Twin}} | {{guide:vitals.hull*2.5@Dungeon Crystalys Twin}} |
| 실드 | {{guide:vitals.shield@Dungeon Crystalys Twin}} | {{guide:vitals.shield*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.shield*2@Dungeon Crystalys Twin}} | {{guide:vitals.shield*2.5@Dungeon Crystalys Twin}} |
| 레이저 피해량(초당 일제 사격 1회) | {{guide:vitals.dps@Dungeon Crystalys Twin}} | {{guide:vitals.dps*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.dps*2@Dungeon Crystalys Twin}} | {{guide:vitals.dps*4@Dungeon Crystalys Twin}} |
| 속도 | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} |
| 레이저 사거리 | 900 | 900 | 900 | 900 |
| 어그로 반경 | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} |
| 보상과 전리품 (원본 대비 배수) | ×2 | ×3 | ×4 | ×5 |
| 격파당 크레딧 | {{guide:spoils.pay.credits*2@Crystalys#1}} | {{guide:spoils.pay.credits*3@Crystalys#1}} | {{guide:spoils.pay.credits*4@Crystalys#1}} | {{guide:spoils.pay.credits*5@Crystalys#1}} |
| 격파당 Thulium | {{guide:spoils.pay.thulium*2@Crystalys#1}} | {{guide:spoils.pay.thulium*3@Crystalys#1}} | {{guide:spoils.pay.thulium*4@Crystalys#1}} | {{guide:spoils.pay.thulium*5@Crystalys#1}} |
| 격파당 경험치 | {{guide:spoils.pay.experience*2@Crystalys#1}} | {{guide:spoils.pay.experience*3@Crystalys#1}} | {{guide:spoils.pay.experience*4@Crystalys#1}} | {{guide:spoils.pay.experience*5@Crystalys#1}} |
| 격파당 명예 | {{guide:spoils.pay.honor*2@Crystalys#1}} | {{guide:spoils.pay.honor*3@Crystalys#1}} | {{guide:spoils.pay.honor*4@Crystalys#1}} | {{guide:spoils.pay.honor*5@Crystalys#1}} |

<!-- dungeons-enemies:end -->

## 워로드 {#the-warlord}

워로드는 미로 반대쪽 끝의 방에서 기다리며, 쓰러지면 클리어 보상이 지급됩니다. 다른 외계인과 달리 처치 자체의 보상은 없습니다. 거대하게 자란 Crystalys입니다. 선체와 실드는 그룹의 크기에 따라 커지며, 들어오는 파일럿이 많을수록 비례해서 더 단단합니다. 문이 닫혀 있든 열려 있든 자기 방을 떠나지 않습니다. 방의 벽 안에 머물며 복도로 쫓아다니지 않습니다. 밖에 있는 파일럿은 워로드를 방의 가장자리까지만 끌어낼 수 있고, 열린 문 너머로도 레이저가 닿는 것은 무엇이든 쏩니다. 능력을 무작위 순서로 하나씩 사용하고, 각 능력에는 자체 재사용 대기 시간이 있습니다. 스테이지 2부터는 레이저가 파일럿 두 명을 동시에 쏩니다. 보이는 가장 가까운 두 명이 각각 일제 사격 한 번을 고스란히 맞습니다.

<!-- dungeons-boss:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **외형**: Crystalys, 3배 크기
- **실드 충전**: 초당 3,000, 피해를 입지 않은 채 15초 지난 뒤

|  | 스테이지 1 | 스테이지 2 | 스테이지 3 | 타락한 던전 |
| :--- | ---: | ---: | ---: | ---: |
| 선체 | {{guide:vitals.hull@Dungeon Warlord}} | {{guide:vitals.hull*1.5@Dungeon Warlord}} | {{guide:vitals.hull*2.5@Dungeon Warlord}} | {{guide:vitals.hull*3.5@Dungeon Warlord}} |
| 실드 | {{guide:vitals.shield@Dungeon Warlord}} | {{guide:vitals.shield*1.5@Dungeon Warlord}} | {{guide:vitals.shield*2.5@Dungeon Warlord}} | {{guide:vitals.shield*3.5@Dungeon Warlord}} |
| 레이저 피해량(초당 일제 사격 1회) | {{guide:vitals.dps*0.875~1.125@Dungeon Warlord}} | 파일럿 2명 각각에게 {{guide:vitals.dps*1.3125~1.6875@Dungeon Warlord}} | 파일럿 2명 각각에게 {{guide:vitals.dps*1.75~2.25@Dungeon Warlord}} | 파일럿 2명 각각에게 {{guide:vitals.dps*2.45~3.15@Dungeon Warlord}} |
| 속도 | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} |
| 레이저 사거리 | 1,100 | 1,100 | 1,100 | 1,100 |

위의 선체와 실드는 5명 그룹 기준입니다. 그룹과 함께 커집니다. 이는 던전이 시작될 때 그룹의 파일럿 수에 따른 워로드의 선체와 실드를 합친 값입니다.

| 그룹의 파일럿 수 | 스테이지 1 | 스테이지 2 | 스테이지 3 | 타락한 던전 |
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

### 잠긴 방 {#the-locked-room}

워로드 방의 문은 던전이 열린 순간부터 닫혀 있으며, 닫혀 있는 동안 워로드는 피해를 입지 않습니다. 레이저도 로켓도 폭발도 닿지 않고, 능력도 사용하지 않습니다. 던전을 만들 때 함께 만들어진 **Crystalys와 그 Twin의 4분의 3**이 파괴되면(올림. 위의 외계인 표는 5인 그룹을 기준으로 세며, 마지막 줄이 필요한 수를 알려 줍니다) 문이 영구히 열립니다. 문은 전리품 구역도 기다립니다. **미로의 모든 전리품 구역을 점령**해야 하며, 구역은 점령 막대가 가득 차고 투표가 열리면 점령된 것으로 칩니다([전리품 구역](#loot-zones) 참고). 문은 두 조건이 모두 갖춰져야 열립니다. 세는 것은 미로의 무리에 있는 Crystalys와 Twin이며, 누가 파괴하든 셉니다. 무리는 파일럿이 그 복도 구간으로 날아든 뒤에야 나타나므로, 문을 열려면 그룹이 충분한 수의 무리를 찾아내야 합니다. 나머지 외계인, 전리품 구역의 물결, 워로드가 부르는 Goombah, 워로드 자신은 문의 조건에 세지 않습니다.

클랜 던전 창은 방을 열기 위해 파괴해야 할 것이 몇 마리 더 남았는지 세고, 칩으로 워로드가 피해를 입지 않는다고 알려 주며, 방의 잠금이 풀리면 메시지로 알려 줍니다. 아직 나오지 않은 무리는 통째로 세므로 그룹은 미로에서 Crystalys와 그 Twin을 찾아 그 복도 구간으로 날아가야 합니다. **나머지 외계인은 문이 열려도 사라지지 않습니다.** 미로에 남아 있고, 파일럿이 그 복도 구간으로 날아들면 나오며, 전과 같이 파괴할 수 있으므로, 원하는 그룹은 워로드와 싸우기 전에 모두 파괴할 수 있습니다. 창의 외계인 수는 던전을 만들 때의 모든 외계인까지 계속 세며, 하나도 남지 않으면 가득 찬 것으로 표시됩니다. 쓰러질 때 보상을 지급하며([외계인이 지급하는 보상](#what-the-aliens-pay)), 워로드가 쓰러질 때 아직 살아 있는 것은 던전과 함께 사라집니다. 미니맵에서 문은 잠겨 있는 동안 붉은 선이고, 열리면 초록 선입니다. 던전은 결코 함정이 아닙니다. 문이 닫힌 채로 남은 던전도 제한 시간이 되면 끝나며, 관리자는 막힌 던전의 방 잠금을 풀 수 있습니다. 창이 파괴해야 할 외계인의 남은 수와 함께 점령해야 할 전리품 구역의 남은 수도 세어 주며, 미니맵의 문 툴팁은 문이 무엇을 기다리는지 알려 줍니다.

### 워로드의 능력 {#its-abilities}

- 생명력 흡수 오라의 **붉은 고리**는 안에 있는 모든 파일럿에게 피해를 주고, 그 피해로 워로드를 회복시킵니다. 실드 흡수에도 붉은 고리가 있습니다. 안에 있는 파일럿의 실드를 빨아들여 워로드의 실드를 채웁니다. 두 경우 모두 고리 밖으로 나가거나 벽 뒤에 서세요.
- 운석 낙하의 **호박색 고리**는 잠시 뒤에 운석이 떨어질 위치를 보여 줍니다. 계속 움직이면서 떨어지기 전에 고리 밖으로 나가세요.
- **현상범 집중 공격**은 워로드에게 가장 많은 피해를 준 파일럿의 기체에 금색 괄호 표시를 하고, 지속되는 동안 워로드가 매초 그 파일럿에게 추가 탄을 한 발 더 쏩니다. 조준은 바뀌지 않아서, 보이는 가장 가까운 파일럿을 계속 쏘므로, 표시된 파일럿이 가장 가까운 파일럿이기도 하면 둘 다 맞습니다. 추가 탄에는 가로막힌 데 없는 시선과 워로드 레이저의 사거리가 필요하므로, 벽이나 약간의 거리가 있으면 피할 수 있습니다. 아무도 피해를 주지 않았다면 시작되지 않습니다.
- **로켓 연발**은 워로드가 볼 수 있는 모든 파일럿에게 유도 로켓을 한 발씩 쏘고, 지속되는 동안 몇 초마다 한 차례 더 쏩니다. 중간에 벽이 있으면 로켓이 막힙니다. 고리가 로켓이 어느 파일럿을 쫓는지 보여 줍니다. EMP Charge나 은폐로 떨쳐 낼 수 있습니다.
- **무리 지원**은 워로드가 Goombah를 부르는 능력입니다. Goombah가 살아 있는 동안 워로드는 피해를 입지 않고, 사격도 다른 능력도 쓰지 않습니다. 모두 파괴하세요. 배너가 남은 수를 셉니다. 1분이 지나면 워로드는 다시 피해를 입고, 남은 Goombah는 계속 남아 싸웁니다. 보스 방을 여는 데 세지 않으며 아무것도 지급하지 않습니다.
- **혼돈의 구역**은 워로드 주위의 바닥에 생기는 보라색 고리이며, 지속되는 동안 워로드가 가는 곳이면 어디든 따라갑니다. 고리 안에서는 누구도 레이저로도 로켓으로도 공격할 수 없지만, 수리, 은폐, 비행은 계속 됩니다. 워로드와 그 외계인은 평소처럼 쏩니다. 고리는 효과가 나타나기 잠깐 전에 보입니다. 고리에서 벗어나 밖에 머무르세요. 고리는 워로드를 따라갑니다. 고리 밖의 파일럿은 무기가 닿는 곳까지는 계속 쏠 수 있습니다.
- **팬텀 랜스**는 워로드를 1초 동안 사라지게 합니다. 워로드는 방의 다른 곳에 자신의 환영 3개와 함께 돌아옵니다. 환영이 살아 있는 동안 환영은 보이는 가장 가까운 파일럿을 워로드 일제 사격의 절반 위력으로 쏘고, 매초 워로드의 선체와 실드를 회복시킵니다(수치는 능력 표에 있습니다). 환영에게는 자체 선체가 있으니, 회복을 멈추려면 환영을 파괴하세요. 환영은 아무것도 지급하지 않으며, 워로드가 쓰러지면 함께 사라집니다. 환영이 살아 있어도 워로드는 파괴할 수 있습니다.
- **방사선 도넛**은 워로드가 이 능력을 시작했을 때 서 있던 곳 둘레에 방사선 고리 3개를 워로드에서 바깥쪽으로 차례로 켭니다. 두 고리 사이에는 1~2초가 있습니다. 각 고리는 켜지기 직전에 양쪽 가장자리를 보여 주고, 켜지면 안에 있는 파일럿을 몇 초 동안 선체에서 곧바로 태웁니다(시간과 초당 선체 비율은 능력 표에 있습니다). 고리는 다음 고리가 켜져도 꺼지지 않습니다. 고리 두 개가, 높은 스테이지에서는 세 개 모두가 동시에 타오를 수 있습니다. 워로드 주위의 구멍, 고리 사이의 바닥, 마지막 고리 바깥의 바닥은 안전합니다. 그곳에 머물고, 고리가 켜지기 전에 고리에서 벗어나세요. 벽은 방사선을 막지 못하고 은폐도 막아 주지 못하며, 방사선 기술은 피폭량을 줄입니다.

<!-- dungeons-abilities:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| 능력 | 준비 | 지속 시간 | 재사용 대기 | 고리 반경(유닛) | 워로드가 되찾는 최대량 |
| :--- | ---: | :--- | ---: | ---: | :--- |
| **생명력 흡수 오라** | 2초 | 15초 | 2분 | 900 | 선체와 실드의 8% |
| **운석 낙하** | 1.5초 | 3회 일제 공격, 4초 간격 | 2분 | 546 | – |
| **현상범 집중 공격** | 1초 | 20초 | 2분 | – | – |
| **로켓 연발** | 1.5초 | 45초 | 2분 | – | – |
| **실드 흡수** | 2초 | 15초 | 2분 | 900 | 실드의 6% |
| **무리 지원** | 2초 | 최대 1분 | 3분 | – | – |
| **혼돈의 구역** | 2초 | 15초 | 2분 | 900 | – |
| **팬텀 랜스** | 1.5초 | 1초 | 2분 | – | – |
| **방사선 도넛** | 1초 | 최대 10초 | 75초 | 2,150 | – |

| 능력 | 스테이지 1 | 스테이지 2 | 스테이지 3 | 타락한 던전 |
| :--- | :--- | :--- | :--- | :--- |
| **생명력 흡수 오라** | 초당 {{guide:behaviour.ability:lifesteal.drainPerSec@Dungeon Warlord}} | 초당 {{guide:behaviour.ability:lifesteal.drainPerSec*1.25@Dungeon Warlord}} | 초당 {{guide:behaviour.ability:lifesteal.drainPerSec*1.5@Dungeon Warlord}} | 초당 {{guide:behaviour.ability:lifesteal.drainPerSec*1.75@Dungeon Warlord}} |
| **운석 낙하** | 한 번에 운석 6개, 각 {{guide:behaviour.ability:meteor.damage@Dungeon Warlord}} | 한 번에 운석 8개, 각 {{guide:behaviour.ability:meteor.damage*1.25@Dungeon Warlord}} | 한 번에 운석 10개, 각 {{guide:behaviour.ability:meteor.damage*1.5@Dungeon Warlord}} | 한 번에 운석 12개, 각 {{guide:behaviour.ability:meteor.damage*1.75@Dungeon Warlord}} |
| **현상범 집중 공격** | 피해를 가장 많이 준 파일럿에게 추가 탄환 1발당 {{guide:vitals.dps*1.3125~1.6875@Dungeon Warlord}}, 1초마다 1발 | 피해를 가장 많이 준 파일럿에게 추가 탄환 1발당 {{guide:vitals.dps*1.96875~2.53125@Dungeon Warlord}}, 1초마다 1발 | 피해를 가장 많이 준 파일럿에게 추가 탄환 1발당 {{guide:vitals.dps*2.625~3.375@Dungeon Warlord}}, 1초마다 1발 | 피해를 가장 많이 준 파일럿에게 추가 탄환 1발당 {{guide:vitals.dps*3.675~4.725@Dungeon Warlord}}, 1초마다 1발 |
| **로켓 연발** | 모든 파일럿에게 로켓 1발당 {{guide:behaviour.ability:barrage.damageMin@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage@Dungeon Warlord}}, 15초마다 1발 | 모든 파일럿에게 로켓 1발당 {{guide:behaviour.ability:barrage.damageMin*1.25@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.25@Dungeon Warlord}}, 15초마다 1발 | 모든 파일럿에게 로켓 1발당 {{guide:behaviour.ability:barrage.damageMin*1.5@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.5@Dungeon Warlord}}, 15초마다 1발 | 모든 파일럿에게 로켓 1발당 {{guide:behaviour.ability:barrage.damageMin*1.75@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.75@Dungeon Warlord}}, 15초마다 1발 |
| **실드 흡수** | 초당 실드 {{guide:behaviour.ability:absorb.drainPerSec@Dungeon Warlord}} | 초당 실드 {{guide:behaviour.ability:absorb.drainPerSec*1.25@Dungeon Warlord}} | 초당 실드 {{guide:behaviour.ability:absorb.drainPerSec*1.5@Dungeon Warlord}} | 초당 실드 {{guide:behaviour.ability:absorb.drainPerSec*1.75@Dungeon Warlord}} |
| **무리 지원** | Goombah 12마리 | Goombah 18마리 | Goombah 24마리 | Goombah 30마리 |
| **혼돈의 구역** | 고리 안의 파일럿은 공격할 수 없습니다 | 고리 안의 파일럿은 공격할 수 없습니다 | 고리 안의 파일럿은 공격할 수 없습니다 | 고리 안의 파일럿은 공격할 수 없습니다 |
| **팬텀 랜스** | 환영 3개. 환영은 각각 워로드 일제 사격의 50%를 쏘며, 살아 있는 동안 워로드를 초당 선체 50,000, 실드 50,000만큼 회복시킵니다 | 환영 3개. 환영은 각각 워로드 일제 사격의 50%를 쏘며, 살아 있는 동안 워로드를 초당 선체 50,000, 실드 50,000만큼 회복시킵니다 | 환영 3개. 환영은 각각 워로드 일제 사격의 50%를 쏘며, 살아 있는 동안 워로드를 초당 선체 50,000, 실드 50,000만큼 회복시킵니다 | 환영 3개. 환영은 각각 워로드 일제 사격의 50%를 쏘며, 살아 있는 동안 워로드를 초당 선체 50,000, 실드 50,000만큼 회복시킵니다 |
| **방사선 도넛** | 고리 3개를 차례로 점등. 각 고리는 2초 동안 타오르며 초당 파일럿 선체의 8%를 앗아갑니다 | 고리 3개를 차례로 점등. 각 고리는 3초 동안 타오르며 초당 파일럿 선체의 8%를 앗아갑니다 | 고리 3개를 차례로 점등. 각 고리는 4.5초 동안 타오르며 초당 파일럿 선체의 8%를 앗아갑니다 | 고리 3개를 차례로 점등. 각 고리는 6초 동안 타오르며 초당 파일럿 선체의 8%를 앗아갑니다 |

<!-- dungeons-abilities:end -->

### 세 단계 {#its-three-steps}

<!-- mob-ladder:begin -->
<!-- Generated from server/Resources/MobAbilities.json (and the client's locales/<language>/mobs.toml) by scripts/mob-abilities-wiki.sh: don't edit by hand. -->

Warlord에게는 세 단계가 있습니다([작동 방식](/wiki/03-Mechanics/Special-Abilities.md#the-bosses-three-steps)). 각각 한 번씩만 일어납니다.

- **삼분의 이 아래**: 능력 사이의 간격이 4초로, 대기 시간이 ×0.75로 줄어듭니다.
- **삼분의 일 아래**: 간격이 2초로, 대기 시간이 ×0.5로 줄고 피해가 ×1.25로 오릅니다. 공짜 메테오 일제 사격을 한 번 쓰며, 스웜은 120초보다 짧은 간격으로는 돌아오지 않습니다.
- **단계마다 잠깐 멈춤.** 단계가 시작될 때 Warlord는 3초 동안 피해를 입지 않습니다.

<!-- mob-ladder:end -->

## 전리품 구역 {#loot-zones}

미로 바닥의 고리는 그룹이 찾아낸 전리품 구역을 표시합니다. 고리 안에 잠시 서 있으면 구역이 깨어나고, 외계인 물결이 구역을 향해 옵니다. 그러면 그룹은 구역을 **지켜야** 합니다. 막대가 찰 때까지 파일럿 한 명을 안에 두세요. 고리 안의 파일럿이 많을수록 막대가 빨리 찹니다. 막대 옆의 숫자가 몇 배 빠른지 알려 주고, 아래 표에 시간이 있습니다. 고리 안에 외계인이 충분히 있으면 막대가 멈추고(아래 목록에 수가 나와 있습니다), 안에 아무도 없는 동안에는 되돌아가므로, 먼저 물결을 정리하세요. 구역이 열리면 그룹은 서로 다른 카드 3장을 보고 한 장에 **투표**합니다. 구역은 한 번만 열리고, 그 물결은 다시 오지 않습니다. 투표는 화면 오른쪽에 있는 전용 작은 창이며, 보상마다 한 줄씩 있습니다. 그림, 이름, 받는 수량, 득표 수가 표시됩니다. 줄 위에 포인터를 올리면 그것이 무엇이고 누가 받는지 읽을 수 있고, 줄을 누르면 그 보상에 투표합니다(다른 줄을 누르면 투표를 바꿉니다). 이 창은 투표마다 저절로 열리며 전투를 가리지 않으므로, 그룹이 고르는 동안에도 계속 날 수 있습니다. 원하는 곳으로 끌어 옮기거나 붉은 불로 닫으세요. 클랜 던전 창의 **선택** 버튼이 다시 엽니다. 창이 닫혀 있는 동안에도 내 표는 계속 유효하고 카운트다운도 계속 흐릅니다.

<!-- dungeons-zones:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **전리품 구역**: 미로마다 6곳
- **반경**: 450 유닛
- **깨우기**: 고리 안에 2초 동안 서 있기
- **확보**: 30초 동안 파일럿을 안에 두세요. 고리 안에 외계인이 3마리 이상 있는 동안은 멈추고, 안에 아무도 없는 동안은 줄어듭니다
- **선택**: 그룹은 투표에 45초이 주어집니다. 자리에 있는 모든 파일럿이 투표하거나 한 카드가 과반 득표를 하면 더 일찍 끝납니다

고리 안에 파일럿이 많을수록 구역을 더 빨리 확보합니다. 구역을 확보하는 데 걸리는 시간:

| 고리 안의 파일럿 수 | 구역 확보 시간 |
| :--- | ---: |
| 1 | 30초 |
| 2 | 20초 |
| 3 | 15초 |
| 4 | 12초 |
| 5명 이상 | 10초 |

<!-- dungeons-zones:end -->

### 부스터 {#boosters}

스테이지 2와 3에서는 그룹이 던전의 외계인을 파괴하며 부스터를 얻습니다. 부스터는 외계인의 십분의 일을 파괴할 때마다 하나씩 떨어집니다. 십분의 일이 파괴되었을 때, 십분의 이가 파괴되었을 때, 그렇게 전부 파괴될 때까지, 모두 열 번입니다. 던전을 만들 때 함께 만들어진 외계인은 모두 세며, 누가 파괴하든 상관없습니다(클랜 던전 창의 파괴한 외계인 수와 같습니다). 전리품 구역의 물결과 워로드가 부르는 외계인은 세지 않으므로, 구역에서는 부스터가 나오지 않습니다. 떨어질 때마다 각 파일럿은 게임이 다섯 가지 중에서 무작위로 뽑은 세 가지 중에서 자신을 위한 임시 부스터를 고를 1분의 절반 동안의 창을 얻습니다. 종류는 다섯 가지입니다. **피해량**(레이저가 더 세게 맞음), **내구도**(기체의 선체가 더 늘어남), **실드**(실드가 더 늘어남), **속도**(기체가 더 빨리 날아감), **실드 재충전**(실드가 더 빨리 차오름). 카드를 눌러 고르세요. 제때 답하지 않으면 게임이 내구도를 대신 고르며, 내구도가 세 가지 안에 없으면 첫 번째를 고릅니다. 한 번의 선택은 스테이지 3에서 3%, 스테이지 2에서 1.5%의 가치이므로, 열 번의 선택은 종류와 관계없이 스테이지 3에서 최대 삼십 퍼센트, 스테이지 2에서 십오 퍼센트까지 쌓입니다. 스테이지 1에는 부스터가 없습니다. 세 가지 부스터는 보상 투표처럼 전용 작은 창의 줄입니다. 떨어질 때마다 화면 오른쪽에서 저절로 열리며, 1분의 절반이 그 카운트다운입니다. 줄 위에 포인터를 올리면 그 종류가 하는 일과 이미 가진 양을 읽을 수 있습니다. 창을 끌어 옮기거나, 붉은 불로 닫거나, 클랜 던전 창의 **선택** 버튼으로 다시 여세요.

열 번째 드롭은 마지막 외계인과 함께 옵니다. 워로드와 싸우기 전에 모든 외계인을 파괴한 그룹은 열 번을 모두 얻고, 워로드의 방을 열고 그대로 나아간 그룹은 그때까지 파괴한 외계인만큼의 드롭을 얻으며, 남은 외계인은 그대로 남아 계속 파괴할 수 있습니다. 워로드와의 전투가 시작된 뒤에는 더 이상 부스터가 떨어지지 않습니다.

부스터는 던전을 클리어할 때까지 지속됩니다. 던전을 나가거나 파괴되면 부스터를 잃고, 다시 들어오면 돌려받습니다. 클랜 던전 창 아래의 칩에 가진 것이 나열됩니다.

### 카드 {#the-cards}

카드는 아래 풀에서 하나씩 뽑힙니다. 확률은 한 번 뽑을 때 그 카드가 나올 확률입니다. 모든 카드는 장비 카드도 포함해 보상을 받는 모든 파일럿에게 갑니다. 여러 장이 있는 카드는 각자에게 그 장수만큼, 한 장뿐인 장비 카드는 각자에게 그를 위해 단조된 장비가 하나씩 주어집니다. 보상을 받지 못한 파일럿은 카드도 받지 못하며, 실패한 던전에서 연 구역은 아무것도 지급하지 않습니다.

<!-- dungeons-cards:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| 카드 | 스테이지 1 | 스테이지 2 | 스테이지 3 | 타락한 던전 | 확률 | 받는 사람 |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Thulium | 4,000 | 6,000 | 10,000 | 10,000 | 23.9% | 보상을 받은 모든 파일럿 |
| Velkonite Reinforced Plate | 10 | 15 | 25 | 25 | 13.65% | 보상을 받은 모든 파일럿 |
| Velkonite | 200 | 300 | 500 | 500 | 13.65% | 보상을 받은 모든 파일럿 |
| Orvium | 200 | 300 | 500 | 500 | 13.65% | 보상을 받은 모든 파일럿 |
| Ultra Core | 5,000 | 7,500 | 12,500 | 12,500 | 11.4% | 보상을 받은 모든 파일럿 |
| Experimental Fusion Core | 3,000 | 4,500 | 7,500 | 7,500 | 9.1% | 보상을 받은 모든 파일럿 |
| Dark Matter | 10 | 16 | 24 | 24 | 9.1% | 보상을 받은 모든 파일럿 |
| Dark Matter Plate | 4 | 6 | 8 | 8 | 4.55% | 보상을 받은 모든 파일럿 |
| Starfire-III | – | – | 1 | 1 | 0.07% | 보상을 받은 모든 파일럿 |
| Helios Beam | – | – | 1 | 1 | 0.07% | 보상을 받은 모든 파일럿 |
| Engine III | – | – | 1 | 1 | 0.07% | 보상을 받은 모든 파일럿 |
| Adaptive Core III | – | – | 1 | 1 | 0.07% | 보상을 받은 모든 파일럿 |
| Heavy Shield Core | – | – | 1 | 1 | 0.07% | 보상을 받은 모든 파일럿 |
| Momentum Thruster IV | – | – | 1 | 1 | 0.07% | 보상을 받은 모든 파일럿 |
| Impulse Thruster IV | – | – | 1 | 1 | 0.07% | 보상을 받은 모든 파일럿 |
| Hull Plating II | – | – | 1 | 1 | 0.07% | 보상을 받은 모든 파일럿 |
| Hull Plating III | – | – | 1 | 1 | 0.07% | 보상을 받은 모든 파일럿 |
| Damage Amp IV | – | – | 1 | 1 | 0.07% | 보상을 받은 모든 파일럿 |
| Crit Amp IV | – | – | 1 | 1 | 0.07% | 보상을 받은 모든 파일럿 |
| Penetration Amp IV | – | – | 1 | 1 | 0.07% | 보상을 받은 모든 파일럿 |
| Capacity Shield Cell IV | – | – | 1 | 1 | 0.08% | 보상을 받은 모든 파일럿 |
| Absorption Shield Cell IV | – | – | 1 | 1 | 0.08% | 보상을 받은 모든 파일럿 |

- **장비**: 사본이 하나뿐인 카드는 장비이며, 합쳐서 전체 카드의 1%입니다

<!-- dungeons-cards:end -->

카드가 한 장뿐인 것은 **장비**이며, 스테이지 3 던전만 제공할 수 있습니다. 장비는 보상을 받는 파일럿마다 지급될 때 단조됩니다. 각자 어셈블리에서 만든 장비와 같은 확률로 자신의 [인챈트 등급](/wiki/06-Items/Overview.md#item-enchants)을 뽑으므로 대부분 표준으로 나오고, 버프가 붙은 높은 등급(최대 승천한)은 드문 횡재입니다. 각 장비는 [내구도](/wiki/06-Items/Forge.md#integrity-and-fractures)도 제작한 장비와 같은 방식으로 굴립니다.

## 보상 {#pay}

워로드가 쓰러지면, 보상을 받을 자격이 있는 파일럿은 모두 클리어당 한 번 보상을 받습니다. 그룹이 고른 카드는 스테이지 보상에 더해집니다. 월드 배율은 없으며, 보상은 어느 월드에서나 같습니다.

**Orvium Reinforced Plates**와 대장간의 **Echo Shard**, **Lattice Shard**는 투표 카드가 아닙니다. 스테이지 보상의 일부이며, 보상을 받는 파일럿은 모두 클리어에 대해 한 번 받습니다. **Heartshard**는 지급 방식이 다릅니다. 표 아래의 줄에 방법이 나와 있습니다. 클리어가 지급하는 아이템은 거래할 수 없으며, [경매장에서 팔](/wiki/03-Mechanics/Auction.md#marketable-items) 수 없습니다.

<!-- dungeons-pay:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| 스테이지 | 명예 | 경험치 | 크레딧 | Thulium | x4 탄약 | Orvium Reinforced Plates | Echo Shards | Lattice Shards | PvE 포인트 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **스테이지 1** | 25,000 | 600,000 | 5,000,000 | 8,000 | 4,000 | 5 | 24 | 10 | 850 |
| **스테이지 2** | 50,000 | 1,500,000 | 10,000,000 | 18,000 | 9,000 | 10 | 16 | 12 | 2,000 |
| **스테이지 3** | 100,000 | 2,400,000 | 17,500,000 | 30,000 | 15,000 | 15 | 16 | 14 | 3,400 |
| **타락한 던전** | 200,000 | 3,300,000 | 25,000,000 | 42,000 | 21,000 | 20 | 16 | 16 | 5,300 |

- **Heartshard**: 시즌 중 각 단계를 처음 보상받고 클리어할 때 1개, 보상받고 클리어할 때마다 5% 확률로 1개 추가.

<!-- dungeons-pay:end -->

### 보상을 받는 조건 {#who-is-paid}

이 규칙은 **클리어 보상**을 누가 받는지 정합니다. 보상이 없어도 클리어는 끝까지 진행되며, 결과 화면이 이유를 알려 줍니다. 그 스테이지의 보상을 이미 받았다는 이유로 입장이 거부되는 일은 없습니다. 그 클리어 자체가 아무것도 지급하지 않을 뿐이며, 피해를 입힌 외계인은 여전히 보상을 지급합니다([외계인이 지급하는 보상](#what-the-aliens-pay)). 외계인의 보상에도 전투 기여도와 두 가지 한도를 제외한 같은 규칙이 처치할 때마다 적용됩니다.

<!-- dungeons-rules:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **하루**: 스테이지는 UTC 하루에 한 번 파일럿에게 보상을 지급합니다. 워로드가 쓰러진 날 기준입니다
- **한 주**: 파일럿은 UTC 한 주(월요일~일요일)에 스테이지 클리어를 최대 14번까지 보상받습니다
- **안에 머문 시간**: 합계 최소 2분
- **전투 기여**: 다음 중 하나 이상: 워로드의 선체와 실드의 0.1%에 해당하는 피해를 입혔다; 던전의 외계인 10마리를 격파했다; 워로드와의 전투 중 다른 파일럿을 50,000만큼 치료했다

<!-- dungeons-rules:end -->

### 하루와 한 주의 가치 {#what-a-day-and-a-week-are-worth}

파일럿이 클리어로 하루 동안 받을 수 있는 양과, 한도가 허용하는 가장 좋은 한 주 동안 받을 수 있는 양입니다(외계인의 보상은 여기에 더해집니다). 마지막 열은 보상이 내 [PvE 포인트](/wiki/03-Mechanics/Ranks.md#how-you-earn-pve-points)에 더해 주는 값입니다.

<!-- dungeons-totals:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| 파일럿별 보상 | 명예 | 경험치 | 크레딧 | Thulium | x4 탄약 | Orvium Reinforced Plates | Echo Shards | Lattice Shards | PvE 포인트 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 하루, 각 스테이지 한 번씩 | 375,000 | 7,800,000 | 57,500,000 | 98,000 | 49,000 | 50 | 72 | 52 | 11,550 |
| 가장 좋은 한 주: 7 × 타락한 던전와 7 × 스테이지 3 | 2,100,000 | 39,900,000 | 297,500,000 | 504,000 | 252,000 | 245 | 224 | 210 | 60,900 |

보상을 받은 클리어의 경험치와 명예는 PvE 포인트에 반영됩니다. 경험치 1,000마다 1포인트, 명예 100마다 1포인트입니다.

<!-- dungeons-totals:end -->

### 외계인이 지급하는 보상 {#what-the-aliens-pay}

던전의 모든 외계인은 모델이 된 게임 속 외계인처럼, 쓰러질 때 보상을 지급하고 전리품을 떨어뜨립니다. Dungeon Goombah는 [Goombah](/wiki/04-Aliens/Goombah.md)와, Dungeon Crystalys와 그 Twin은 [Crystalys](/wiki/04-Aliens/Crystalys.md)와, Dungeon Pirate는 Pirate Boss([Pirate 무리](/wiki/05-Swarms/Pirate-Swarm.md))와 같습니다. 처치 한 번이 지급하고 떨어뜨리는 것은 원본의 것에 **선체와 실드를 합친 비율을 곱한** 값입니다. 원본만큼 단단한 외계인은 원본이 지급하는 만큼 지급하고, 두 배로 단단한 외계인은 두 배를 지급하며 아이템마다 두 배를 떨어뜨리는 식입니다. 비율과 각 스테이지에서 처치 한 번의 보상은 [외계인](#the-aliens) 아래의 외계인 종류별 항목에 나와 있습니다.

- **누가 받는가.** 외계인에게 피해를 입힌 파일럿이, 입힌 피해에 따라 받습니다. 무리의 외계인과 같은 방식입니다. 스치기만 한 파일럿이나 그룹은 아무것도 받지 못하고, 그룹은 하나로 취급되며, 그룹 안에서는 잔해 근처에 있고 최근에 사격한 멤버들이 지급액을 레벨에 따라 나눕니다. 그 외계인에게 피해를 입히지 않은 파일럿은 아무리 가까이 날았어도 아무것도 받지 못하고, 어떤 파일럿도 피해를 입히지 못한 외계인은 누구에게도 보상을 지급하지 않습니다. 떠난 파일럿과 충분히 오래 안에 있지 않은 파일럿은 외계인에 대한 보상을 받지 못하고, 그 몫은 다른 파일럿이 가져갑니다. 오늘 이미 그 스테이지의 보상을 받은 파일럿이나 이번 주의 보상 클리어를 모두 받은 파일럿은 외계인에 대한 보상도 원본이 지급하는 수준으로 받으며(**한도** 참조), 이는 위 규칙으로 보상을 받는 파일럿의 몫을 전혀 줄이지 않습니다. 처치에는 전투 기여도를 요구하지 않습니다. 그 외계인에게 피해를 입힌 것이 곧 기여입니다. 그룹에서 가장 많은 피해를 입힌 멤버가 파괴되었거나 맵에 없다면, 잔해 근처에 있고 최근에 사격한 멤버들이 그를 빼고 나눕니다.
- **무엇이 지급되는가.** 크레딧, Thulium, 경험치, 명예가 처치당 한 번 지급됩니다. 보상은 원본이 Alpha에서 지급하는 값이며, 어느 월드에서나 같습니다. 던전에는 월드 배율이 없습니다. 부스터, 편대, 클랜 보너스는 일반 처치와 똑같이 적용되고, 경험치는 클리어의 경험치처럼 [PvE 포인트](/wiki/03-Mechanics/Ranks.md#how-you-earn-pve-points)에 포함됩니다.
- **전리품.** 원본의 확률로 굴리되 Echo Shard만 확률이 두 배이고 한 번에 두 개씩 나오며, 그 뒤 모든 수량에 비율을 곱합니다(1개 미만의 소수는 하나 더 받을 확률이 됩니다). 잔해 위치에 상자로 떨어지며, 처음에는 가장 많은 피해를 입힌 파일럿과 그의 클랜의 것이고, 이후에는 맵의 누구나 가져갈 수 있으며, 그다음에는 사라집니다. 가장 많은 피해를 준 파일럿의 [그룹](/wiki/03-Mechanics/Groups.md)에 [몫을 얻고](/wiki/03-Mechanics/Cargo.md#personal-crates) 받을 수 있는 파일럿이 두 명 이상이면, 전리품은 대신 [개인 상자](/wiki/03-Mechanics/Cargo.md#personal-crates)에 똑같이 나뉩니다. 각자 하나씩이며 처음에는 그 파일럿만, 나중에는 맵의 누구나 가져갈 수 있습니다. 몫을 얻지 못했거나 안에 머문 시간이 부족한 그룹원은 상자를 받지 않으며, 위 규칙으로 보상받는 파일럿도 외계인에게 피해를 준 경우 일일 또는 주간 제한에 걸린 파일럿도 마찬가지입니다(**제한** 참조). 다른 그룹과 혼자 비행하는 파일럿은 자기 몫의 보상을 받지만 이 전리품의 상자는 받지 않습니다. 맵에는 동시에 일정 수의 상자만 둘 수 있으니 진행하면서 주워 두세요. 던전이 닫힐 때 맵에 남아 있는 것은 던전과 함께 사라집니다. 클리어가 지급하는 아이템과 달리 외계인의 일반 드롭이므로, 아이템이 거래 가능하면 [경매장에서 팔](/wiki/03-Mechanics/Auction.md#marketable-items) 수 있습니다.
- **보상을 주지 않는 것.** 워로드는 처치 보상을 지급하지 않고 클리어 보상만 지급합니다. 워로드가 부르는 Goombah는 아무것도 지급하지 않습니다. 전투가 이어지는 동안 호출이 계속 반복되기 때문입니다. 그래도 다른 Dungeon Goombah와 마찬가지로 [미션](/wiki/03-Mechanics/Quests.md#where-it-counts)에는 집계됩니다.
- **게임의 처치가 아닙니다.** 던전에서의 처치는 도전 과제, 처치 수, 초기화 포인트, 처치로 얻는 PvE 포인트, 드론, P.E.T.에 포함되지 않습니다. 퀘스트에는 두 가지 경우에만 집계됩니다([집계되는 곳](/wiki/03-Mechanics/Quests.md#where-it-counts)). Dungeon Goombah처럼 던전 자체의 외계인을 요구하는 단계, 그리고 섹터를 지정하지 않는 처치 단계입니다. 후자에서는 Dungeon Goombah가 Goombah로, Dungeon Crystalys와 그 Twin이 Crystalys로 집계됩니다.
- **한도.** 위의 하루와 한 주 한도는 **클리어**의 보상과 외계인에 대한 던전 자체의 지급 수준을 막을 뿐, 외계인의 보상 자체는 막지 않습니다. 오늘 이미 그 스테이지의 보상을 받았거나 이번 주의 보상 클리어를 모두 받은 파일럿도 피해를 입힌 외계인마다 원본이 지급하는 만큼을 여전히 받습니다. 다만 선체와 실드의 비율은 곱하지 않고(Twin과 이후 스테이지의 외계인은 원본보다 단단하므로 이런 파일럿에게는 다른 파일럿보다 적게 지급됩니다), Echo Shard 보너스도, 여기서는 모두에게 없는 월드 배율도 없습니다. 그의 몫은 그와 위 규칙으로 보상을 받는 파일럿들이 입힌 전체 피해 중 그가 입힌 피해의 비율이며, 5분의 1이면 원본 보상의 5분의 1이고, 어디서나 그렇듯 5% 미만의 비율은 아무것도 아닙니다. 이는 다른 파일럿이 받는 보상에 더해 지급되며, 다른 파일럿의 몫은 바뀌지 않습니다. 그런 파일럿만 외계인에게 피해를 입혔다면 보상 전부를 피해에 따라 나눠 갖고, 전리품은 여기의 다른 모든 외계인의 경우와 같이 놓입니다. 가장 많은 피해를 입힌 파일럿의 상자이거나, 그의 그룹 안에서는 [몫을 얻은](/wiki/03-Mechanics/Cargo.md#personal-crates) 파일럿마다 하나씩의 개별 상자입니다. 위 규칙으로 보상을 받는 파일럿도 피해를 입혔다면 전리품은 그의 것이고 그들에게는 보상만 돌아갑니다. 클리어되지 않은 던전은 처치 보상을 위와 같이 지급하고 클리어 보상은 지급하지 않습니다.

## 클랜 은행 보상 {#clan-bank-reward}

클랜이 한 시즌에 어떤 스테이지를 처음 클리어하면 클랜 은행도 보상을 받습니다. Thulium이 아니라 크레딧입니다. 클랜은 충분히 오래되어야 하고, 그 클리어에서 충분한 수의 파일럿이 보상을 받아야 합니다. 은행은 한 시즌에 스테이지마다 한 번 보상을 받습니다.

<!-- dungeons-clan:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| 스테이지 | 클랜 은행으로 가는 크레딧 |
| :--- | ---: |
| **스테이지 1** | 10,000,000 |
| **스테이지 2** | 20,000,000 |
| **스테이지 3** | 30,000,000 |
| **타락한 던전** | 40,000,000 |

- **클랜 나이**: 최소 3일
- **보상을 받은 파일럿**: 던전 안에 최소 3명

<!-- dungeons-clan:end -->

## 팁 {#tips}

- 구역을 지키기 전에 그 구역의 물결을 먼저 처리하고, 외계인이 들어오면 고리 안에서 싸우세요.
- 그룹 전체를 구역으로 데려가세요. 고리 안의 파일럿이 많을수록 더 빨리 지켜집니다.
- 미로에서 Crystalys와 그 Twin을 찾고 모든 전리품 구역을 점령하세요. 워로드의 문은 그중 4분의 3이 죽고 모든 전리품 구역이 점령되면 열리며, 그 전에는 열리지 않습니다. 나머지 외계인은 나중에 두거나 함께 파괴해도 됩니다.
- 벽을 활용하세요. 레이저는 벽을 통과하지 못하고, 워로드 오라의 붉은 고리는 벽에서 멈추며, 벽은 워로드의 로켓도 막습니다.
- 로켓 연발에 대비해 EMP Charge를 아껴 두세요.
- 워로드가 Goombah를 부르면 먼저 그것들을 파괴하세요. 사라질 때까지 워로드는 피해를 입지 않습니다. 혼돈의 구역에서는 쏘기 전에 고리에서 벗어나세요.
- 클랜 던전 창의 시계를 확인하세요. 시간이 다 되면 던전은 실패하고 클리어 보상은 지급되지 않습니다.
