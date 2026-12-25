<!-- wiki-i18n source: a038c547db7f7f49 -->
<!-- wiki-i18n title: 소행성 채굴 -->
# 소행성 채굴 {#asteroid-mining}

**소행성**은 기업 섹터와 위험 섹터의 비행 평면에 놓여 있는 커다란 바위입니다. 제자리에 머물며 공격하지도 않습니다. 소행성이 떨어지는 곳은 Deep Void의 [`DV-2`](/wiki/03-Mechanics/Deep-Void.md#the-falling-asteroids)뿐입니다. **로켓**이나 **레이저**로 부수면 크레딧, Thulium, 광석이 든 작은 **조각**으로 터지며, [화물](/wiki/03-Mechanics/Cargo.md)처럼 주울 수 있습니다. 이 일에 맞는 도구는 로켓입니다. 레이저도 소행성에 피해를 주지만 함선에 주는 피해의 5%뿐이고, 드론은 아무 영향도 주지 못합니다. 하나 더, 나 대신 소행성을 부수는 것이 있습니다. 도킹 중인 **Mole** P.E.T.입니다([아래](#the-mole-pet)).

채굴은 사냥과는 다른 일이지, 사냥을 대신하는 일이 아닙니다. 경험치와 명예와 랭킹 포인트를 주지 않으며, 쏘는 로켓에는 크레딧이나 Thulium가 듭니다. 대신 크레딧과 Thulium, 싸우지 않고 [대장간](/wiki/06-Items/Forge.md)과 제작에 쓰는 광석, 그리고 [그룹](/wiki/03-Mechanics/Groups.md)이 나눌 수 있는 일을 얻습니다. 벌이는 좋습니다. 게임 자체의 모델로는, 알맞은 소행성을 알맞은 로켓으로 캐는 1시간이 로켓값을 뺀 뒤에도 자신의 레벨에서 가장 좋은 사냥 1시간의 약 2.6~6.8배입니다. 하루 한도는 없습니다. 회수한 조각은 모두 전액 지급되므로, 하루를 좌우하는 것은 섹터에 있는 소행성의 수와 그것이 다시 자라는 속도입니다.

![An asteroid of tier 5 selected: the Target window gives its tier, its hull, what it breaks into and the Cluster Chunks (P.E.T. parts) it can leave](../../img/wiki-img/shots/rock-target.jpg)

## 소행성이란 {#what-an-asteroid-is}

- **함선과 같은 높이.** 소행성은 비행 평면에 놓여 있고, 그 위를 지나가는 모든 함선, 로켓, 조각의 뒤에 그려지며, 제자리에 머뭅니다. 소행성은 단단해서 함선이 안으로 들어갈 수 없고, 사격도 통과하지 못하며, 외계인은 소행성을 돌아서 갑니다(다음 항목과 [엄폐](#cover) 참고). 소행성은 실제 비율대로 그려지므로 Motherlode와 Prism Cluster는 납작하지 않고 높이 솟아 있습니다. 맵 멀리 뒤쪽의 흐릿한 바위는 배경일 뿐이라 맞힐 수 없고 안에 든 것도 없습니다.
- **단단함.** 소행성은 단단합니다. 부수거나 돌아서 날아가세요. 함선은 어떤 소행성 안으로도 들어갈 수 없습니다. 소행성 너머의 지점으로 가라고 명령하면 함선은 자기 속도로 명령이 있는 쪽을 따라 돌아서 가고, 소행성 안쪽의 지점으로 가라고 명령하면 그곳을 향해 날아가 내 쪽 가장자리에서 멈춥니다. 함선의 중심은 소행성 가장자리에서 함선 자신의 반경과 4유닛 떨어진 곳에서 멈추므로, 그려진 선체가 소행성에 닿는 일은 없고, 두 소행성 사이의 틈은 그 틈에 들어가는 함선만 지나갈 수 있습니다. 소행성이 놓인 함선은 가장 짧은 길로 날아 나오며 그로 인한 피해는 없습니다. 상자와 조각은 함선이 아니므로 있는 자리에서 둥실거립니다.
- **종류와 계열.** 모든 소행성은 [종류](#the-kinds)에 나오는 종류 중 하나이며, 각 종류는 성질을 알려 주는 계열에 속합니다. 소행성의 빛은 안에 든 것을 알려 줍니다. 땅 위의 **단일 링**은 보통 소행성, **이중 링**은 장갑이 있는 소행성, **점선 링**은 부서지기 쉬운 소행성입니다.
- **미니맵.** 섹터의 모든 소행성은 종류의 색을 띤 작은 육각형으로 표시되며, 맞기 전에는 속이 비어 있다가 맞은 뒤에는 채워집니다. 조각은 작은 동그란 점입니다.
- **대상 창.** 소행성을 클릭하면 선택됩니다. 선택한 소행성 위의 원은 그 주위를 날아다녀도 소행성에 그대로 남습니다. 빈 공간이나 소행성 바로 옆을 클릭하면 함선만 움직이고, Esc나 대상 창의 X로 선택을 해제합니다. 창에는 이름, 계열과 크기, 선체, **장갑**·**폭발** 표시, 손에 든 로켓으로 대략 몇 발이 드는지와 레이저 일제 사격이 대략 몇 회 드는지, 내 월드에서 부서지면 무엇이 나오는지, 누가 피해를 얼마나 입혔는지가 나옵니다. 소행성을 선택해도 함선이나 외계인 대상은 바뀌지 않으므로, 레이저의 락온은 그대로 유지됩니다.

## 소행성 부수기 {#breaking-one}

1. **조준하기.** 소행성을 클릭해 선택하면 유도 로켓(Lancet, Ember)이 그 소행성으로 날아갑니다. 소행성을 선택하지 않았다면, 유도 로켓은 함선과 외계인도 선택하지 않았을 때에만 커서 아래의 소행성으로 날아가므로, 소행성 옆에서 싸우는 사냥꾼은 계속 외계인을 쏠 수 있습니다(소행성 가장자리 바로 바깥도 해당하며, 미니맵의 육각형도 마찬가지입니다). 직선 로켓(Rivet, Scatter)은 선택한 소행성을 무시합니다. 어떤 표적에든 그렇듯 커서 쪽으로 날아가며, 커서가 소행성 위에 있으면(소행성의 그림이나 바닥의 고리 위, 여유 없이) 소행성의 중심으로 날아갑니다. 갈 소행성이 없는 로켓은 일반 로켓이지만, 길에 있는 소행성은 여전히 그 로켓을 막습니다([엄폐](#cover)).
2. **발사하기.** 상점의 [로켓](/wiki/06-Items/Rockets.md#the-twelve-rockets) 열두 종 중 어느 것이든 되고, N.U.K.E.도 됩니다. 유도 로켓은 소행성이 락온 범위 안에 있어야 하며(소행성의 중심까지 잰 거리), 로켓은 중심으로 날아갑니다. 직선 로켓은 소행성까지의 사거리를 따질 필요가 없습니다. 커서 아래의 지점으로 날아가고, 어떤 표적에든 그렇듯 그 지점이 비행 거리보다 멀면 못 미쳐 떨어집니다. 커서가 소행성 위에 있으면 중심으로 가므로 커서가 소행성의 어디에 있든 상관없고, 커서가 소행성 옆에 있으면 그곳으로 날아가며 소행성이 길에 있을 때에만 소행성을 깹니다. [N.I.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets)는 소행성에 피해를 줄 수 없습니다.
3. **계속 쏘기.** 모든 로켓이 재충전 타이머 하나를 함께 쓰고, 로켓은 값 그대로 비용이 듭니다. 로켓이 이 일의 밑천입니다.

- **소행성을 겨냥한 유도 로켓은 그 소행성으로 날아갑니다.** 길에 있는 함선은 모두 지나치며, 길에서 처음 만나는 다른 소행성이 대신 그 로켓을 받습니다([엄폐](#cover)). 직선 로켓은 일반 로켓입니다. 경로에 있는 함선이 먼저 맞고, 경로에 있는 소행성은 로켓을 막습니다. 범위 로켓의 폭발은 어디서나처럼 닿는 모든 함선에 여전히 피해를 주지만, 그 안의 다른 소행성은 아무 피해도 입지 않습니다.
- **레이저는 조금 효과가 있고, 드론은 아무 효과가 없습니다.** 소행성을 선택한 뒤 더블클릭하거나 공격 키 또는 탄약 슬롯을 누르면, 소행성의 중심이 레이저 사거리 안에 있는 동안 레이저가 초당 한 번 발사되고 함선을 쏠 때와 같이 탄약을 소모합니다. 더블클릭은 언제나 소행성을 쏘며, 공격 키와 탄약 슬롯은 선택한 함선이나 외계인이 없을 때 소행성을 쏩니다. Siphon 탄약은 실드를 빼앗을 뿐이라 소행성에 피해를 줄 수 없으므로 그 명령은 거부됩니다.
- **함선이 소행성을 향합니다.** 레이저가 사거리 안의 소행성을 쏘는 동안 함선은 어느 쪽으로 날아가든, 공격하는 외계인에게 하듯 그 소행성을 향해 돕니다.
- **피해.** 로켓은 자체 굴림값을 소행성의 선체에서 깎으며, [드론 편대](/wiki/03-Mechanics/Formations.md)의 로켓 보너스는 함선에 쏠 때와 똑같이 반영됩니다(Ballista의 +55%도). 레이저, 증폭기, 부스터, 탄약은 로켓의 굴림값을 바꾸지 않습니다. 레이저 일제 사격은 방어막이 없는 함선에 주었을 피해의 5%를 깎으며, 증폭기, 부스터, 탄약, 치명타, 편대가 반영됩니다. 보너스가 먼저이고, **장갑이 있는** 소행성은 그다음에 명중할 때마다 장갑 수치만큼 깎으며, 범위 폭발은 **부서지기 쉬운** 수정 소행성에 더 큰 피해를 줍니다(수치는 「규칙」과 「종류」에 있습니다). 소행성에는 실드가 없고 회복도 하지 않습니다. 깎아 둔 바위는 누군가 부술 때까지 깎인 채로 남습니다.
- **몇 발.** 각 종류는 특정 로켓에 맞춰 만들어졌고, 「종류」에 대략 몇 발이 드는지 나와 있습니다. 대상 창과 마우스를 올렸을 때 나오는 카드는 손에 든 로켓을 기준으로, 그리고 그 옆에 레이저 일제 사격이 대략 몇 회 드는지도 알려 줍니다. 더 강한 월드는 선체가 더 큽니다(「월드」). 다른 사람이 소행성을 부수는 순간 비행 중이던 내 로켓은 일반 로켓으로 계속 날아가며 헛되이 사라집니다.

## 엄폐 {#cover}

소행성은 엄폐물입니다. **사격이 가는 길의 첫 번째 소행성이 그 사격을 받습니다.** 파일럿, 외계인 또는 다른 소행성을 향해 쏜 레이저 일제 사격, 로켓, 범위 로켓의 폭발은 쏜 쪽에서 목표까지 이은 직선 위의 첫 소행성에 막힙니다. 목표는 아무 피해도 입지 않고, 소행성이 명중을 받습니다. 그래서 소행성 뒤에 숨어 파일럿과 외계인 모두를 피할 수 있습니다. 락온은 사격이 아니므로 막히지 않습니다. 소행성 뒤의 파일럿에게 락온할 수는 있지만, 레이저는 소행성에 맞습니다. [Energetic Wall](/wiki/06-Items/Extras.md#energetic-wall)도 어느 쪽에서 쏘든 사격을 같은 방식으로 막습니다.

- **안에서.** 함선은 소행성 안으로 날아들지 않습니다. 이 항목은 소행성이 놓인 함선이 밖으로 날아 나오는 동안에만 해당합니다. 그 함선의 중심은 소행성 안에 있고, 어디를 겨냥하든 모든 사격이 그 소행성에 맞습니다.
- **막히는 것.** 파일럿, 외계인(무리 함선, Clan Warden, Slumbering Void), 기업 파일럿의 모든 레이저 일제 사격과 로켓이며, N.U.K.E.도 포함됩니다. 소행성 위를 날아 넘는 것은 둘입니다. [N.I.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets)와 Dormant Swamp의 포입니다. Venom 같은 능력과 블랙홀은 사격이 아닙니다.
- **소행성이 받는 것.** 로켓은 로켓이 깎는 만큼 깎고, 레이저 일제 사격은 레이저가 소행성에서 깎는 만큼, 즉 함선에 주었을 피해의 5%에서 소행성의 장갑을 뺀 만큼 깎습니다. 이는 소행성에 입힌 다른 피해와 똑같이 계산되므로, 사격으로 소행성을 부순 파일럿은 그만큼 보상을 받습니다([조각을 받는 사람](#who-gets-the-chunks)). 외계인은 소행성을 향해 쏘지 않으며, 소행성에 막힌 외계인의 로켓도 소행성에서 아무것도 깎지 못합니다. 보상을 줄 사람이 없기 때문입니다. 유일한 예외는 [Dormant Swamp](/wiki/03-Mechanics/Dormant-Swamp.md)의 Inert Mass입니다. 그 Dormant Lance는 맞힌 소행성에 자신의 피해량만큼 피해를 입히며, 그로 인해 보상을 받는 사람은 없습니다.
- **사선.** 소행성은 그려진 모습을 딱 감싸는 원이며, 로켓은 함선에 닿을 때처럼 가장자리 몇 유닛 앞에서 닿습니다. 소행성 뒤에 있거나 중심이 소행성 안에 있는 목표는 가려지고, 정확히 가장자리 위에 있는 목표는 가려지지 않습니다. 사선 옆, 목표 뒤, 쏜 쪽 뒤에 있는 소행성은 방해가 되지 않습니다.
- **소모는 평소처럼.** 소행성에 막힌 사격도 다른 사격과 똑같이 탄약, 로켓, 타이머를 소모합니다.
- **외계인은 돌아서 갑니다.** 외계인은 소행성 안으로 날아들지 않습니다. 무엇을 하든 소행성을 돌아가며, 소행성이 놓인 자리에 있던 외계인은 그 밖으로 날아 나옵니다. 소행성 뒤에 숨어도 당신을 쫓는 외계인은 가만히 서서 소행성을 쏘지 않고, 당신에게 가는 사선이 트인 자리까지 소행성을 돌아 날아가 거기서 쏩니다. 소행성을 당신과 외계인 사이에 두면 외계인은 계속 맴돕니다. 회사 파일럿도 똑같이 합니다. 당신 자신의 함선도 외계인처럼 소행성을 돌아서 갑니다(위를 참고).

## 부서진 뒤 남는 것 {#what-a-break-leaves}

소행성이 부서지는 순간에는 아무것도 지급되지 않습니다. 잔해로 터지면서 **조각** 몇 개를 흩뿌립니다. 크레딧은 작은 금덩이, Thulium는 연보라색 수정, 광석은 거친 돌입니다. 조각은 잔해에서 떠올라 다른 [상자](/wiki/03-Mechanics/Cargo.md)처럼 둥실거리며, 하나를 클릭하면 함선이 날아가고 다른 상자와 마찬가지로 짧은 채널링으로 회수합니다([회수](/wiki/03-Mechanics/Cargo.md#collecting)). 광석은 격납고 인벤토리로, 크레딧과 Thulium는 계정으로 들어가고, 토스트 알림이 얻은 것을 알려 줍니다.

큰 소행성일수록 조각이 더 많이 남습니다(「종류」의 돈 조각 열: 크레딧과 Thulium는 그 수만큼의 조각으로 나뉘고, 광석은 하나 더 있습니다). 회수한 뒤에는 근처 소행성의 내가 가져갈 수 있는 다음 조각으로 함선이 저절로 이어서 갑니다. 내가 이동 명령을 내리면 멈춥니다.

바위가 부서질 때 **Cluster Chunk**가 통째로 남을 수 있으며, 가장 많은 피해를 준 파티의 광석 덩어리에 들어갑니다. **Regular Cluster Chunk**는 티어 1부터, **Mythical Cluster Chunk**는 티어 3부터, **Legendary Cluster Chunk**는 티어 4부터 나오고, Motherlode가 가장 자주 줍니다. 확률은 [자원](/wiki/06-Items/Resources.md#regular-cluster-chunk)에 있습니다. 행운은 이를 바꾸지 않으며 P.E.T.의 행운도 마찬가지입니다. Orvium Reinforced Plate와 함께 격납고의 요람에서 [P.E.T.](/wiki/03-Mechanics/Pets.md)가 됩니다.

## 조각을 받는 사람 {#who-gets-the-chunks}

소행성은 함께 하는 일입니다. 몇 명의 파일럿이든 로켓, 레이저, 또는 Mole의 펄스로 때릴 수 있고, 조각은 누가 먼저 또는 마지막에 쐈는지가 아니라 각자 입힌 피해에 따라 돌아갑니다. 대상 창의 피해 줄에 누가 얼마나 입혔는지와, 내가 오기 전에 입힌 피해가 나옵니다. 부서질 때의 크레딧과 Thulium는 한 번만 추첨해 피해에 따라 나누고, 광석은 피해를 가장 많이 입힌 파일럿들이 나누며, 희귀한 획득물은 가장 많이 입힌 파일럿에게 갑니다. 「규칙」의 비율에 못 미친 파일럿은 아무것도 받지 못하며, 게임 로그가 그렇게 알려 줍니다. 조각은 지급받는 파일럿마다 따로 놓입니다. 한동안은 그 파일럿만 가져갈 수 있고 클랜원은 가져갈 수 없으며, 이후 모두에게 열립니다.

## Mole P.E.T. {#the-mole-pet}

도킹 중인 **Mole**([P.E.T.](/wiki/03-Mechanics/Pets.md#the-mole)의 한 타입)은 비행하는 동안 당신을 위해 일합니다. 3초마다 함선에서 함선 길이의 약 5.5배 안의 가장 가까운 소행성에 펄스를 주고, 부서지면 다음 것을 잡습니다. 그 펄스는 내 이름으로 소행성의 피해에 기록되므로, 파괴는 내가 로켓으로 부쉈을 때와 똑같이 지급됩니다. 조각, 발견물, Cluster Chunk의 확률, 내 소행성 미션입니다.

- **얼마나 부수는가.** 정점의 Mole(레벨 20 전설)은 가장 좋은 로켓 Rivet III로 겨누는 파일럿과 최소한 같은 수의 소행성을 한 시간에 부수고, 낮은 등급과 레벨은 그보다 적게 부숩니다([표](/wiki/03-Mechanics/Pets.md#how-strong)). 탄약도 로켓도 쓰지 않습니다. 레이저, 로켓, 앰프, 부스터, 편대, P.E.T.의 피해량은 펄스를 바꾸지 않으며, 장갑은 로켓을 늦추듯 펄스를 늦춥니다.
- **어떤 소행성.** 닿는 거리 안에서 가장 가깝고, 다른 소행성이나 Energetic Wall이 가리지 않는 것입니다. 로켓으로 피해를 줄 수 있는 소행성은 모두 해당합니다. Motherlode도, 잔해(Cache Pod, Scrap Hulk, Derelict Hulk, Derelict Cruiser)도, 다른 파일럿들이 피해를 준 소행성도 포함되며, 이때 청크는 언제나처럼 준 피해에 따라 나뉩니다. 배경에 떠다니는 잔해는 장식일 뿐 소행성이 아닙니다. 안전 지대 안, 은폐 중, 점프 중, 함선이 파괴된 동안에는 일하지 않습니다.
- **자체 한도 없음.** Mole은 비행하는 시간마다 키를 만지든 말든 일하며(가만히 있는 함선은 표적입니다), 일일 한도에 걸려 멈추는 일은 없습니다. 자체 한도도, 월드의 한도도 없습니다. 남는 것은 모두에게 똑같이 적용되는 제약, 곧 닿는 범위 안의 소행성과 그것이 다시 자라는 속도입니다. Mole이 부순 조각도 당신의 조각처럼 전액 지급됩니다.
- **모든 Mole이 일합니다.** 0.4.27부터 Station에 있는 모든 Mole이 각자의 드론과 빔으로 일하므로, 닿는 범위에 충분히 있는 한 Mole이 많을수록 더 많은 소행성을 부숩니다. 0.5.0부터는 당신의 Mole들이 같은 소행성에서 일할 수 있습니다. 각자 가장 가까운 소행성을 고르므로, 닿는 범위에 소행성이 하나뿐이면 Mole 다섯이 모두 그것에 달라붙어 더 빨리 부숩니다. 소행성을 부순 펄스 뒤에 도착하는 펄스는 사라지므로, 작은 소행성은 선체 수치가 말하는 것보다 Mole의 일을 조금 더 듭니다.

## 규칙 {#the-rules}

<!-- asteroids-rules:begin -->
<!-- Generated from server/Resources/Asteroids.json (and Rockets.json, Pets.json) by scripts/asteroids-wiki.sh: don't edit by hand. -->

- 소행성에 가한 피해의 5% 이상을 입힌 파일럿은 입힌 피해에 비례해 그 조각의 몫을 받습니다. 아무도 5%에 이르지 못하면 가장 많이 입힌 파일럿이 전부 받습니다.
- [그룹](/wiki/03-Mechanics/Groups.md#sharing-kills)은 파일럿 한 명으로 계산되며, 그 몫은 가까이에서 쏘는 그룹원끼리 레벨에 따라 나뉩니다.
- 부서질 때의 조각은 30초 동안 그 조각이 놓인 대상 파일럿만 가져갈 수 있고, 그 파일럿의 클랜원도 가져갈 수 없습니다. 그 뒤에는 맵의 누구나 가져갈 수 있습니다. 아무도 가져가지 않은 조각은 3분 뒤에 사라집니다.
- 한 맵에는 조각이 최대 36개 놓이며, 맵이 담을 수 있는 상자 64개 한도 안에 들어갑니다. 조각이 외계인의 상자를 밀어내는 일은 없고, 그 상자가 조각을 밀어내는 일도 없습니다. 맵에 조각을 놓을 자리가 없으면, 그 조각을 받을 파일럿에게 곧바로 지급됩니다.
- 크레딧과 Thulium는 소행성이 부서질 때가 아니라 조각을 회수할 때 지급됩니다. 받을 수 있는 양에는 하루 한도가 없습니다. 조각은 하루에 몇 개를 회수하든 크레딧과 Thulium을 전액 지급합니다.
- 보상은 모두에게 같습니다. 프리미엄 보너스, 시즌 상점 부스트, 클랜 부스트, Loot Luck, 부스터 어느 것도 크레딧, Thulium, 획득물을 바꾸지 않습니다. [Resource Magnet Booster](/wiki/06-Items/Boosters.md)는 다른 상자와 마찬가지로, 광석 조각을 회수할 때 그 안의 자원을 늘려 줍니다.
- 장갑은 명중할 때마다 자기 수치만큼 깎지만, 명중 피해의 20% 이상은 항상 통과합니다.
- 범위 폭발은 부서지기 쉬운 소행성에 다른 소행성보다 1.6배의 피해를 줍니다.
- 소행성은 안전 링의 가장자리에서 1,550 유닛 안, 블랙홀의 중심에서 5,000 유닛 안, 맵 가장자리에서 600 유닛 안에는 서지 않으며, 파일럿에게서 1,200 유닛 안에는 나타나지 않습니다.
- 부서진 뒤에는 같은 종류의 소행성이 그 섹터 줄에 적힌 시간이 지나 맵의 다른 곳에서 자랍니다. 시간은 앞뒤로 25% 정도 어긋납니다.
- Motherlode: 어느 섹터에서든 약 1시간 뒤에 돌아옵니다.

<!-- asteroids-rules:end -->

## 월드 {#the-worlds}

Alpha, Beta, Gamma 각 월드에는 같은 자리에 자기만의 소행성이 있습니다([월드](/wiki/03-Mechanics/Wipe-Timeline.md#worlds-alpha-beta-and-gamma)). 그래서 내 월드에서 부순 소행성은 다른 월드에서는 부서지지 않은 채입니다. 더 큰 월드일수록 선체와 보상이 더 큽니다.

<!-- asteroids-worlds:begin -->
<!-- Generated from server/Resources/Asteroids.json (and Rockets.json, Pets.json) by scripts/asteroids-wiki.sh: don't edit by hand. -->

| 월드 | 선체 | 보상 배율 |
| :--- | ---: | ---: |
| **Alpha** | ×1 | ×1 |
| **Beta** | ×1.5 | ×2 |
| **Gamma** | ×2 | ×3 |

아래 표는 Alpha 소행성의 수치입니다. **선체**는 모든 소행성의 선체에 곱해지는 월드의 배율이고, **보상 배율**은 부서질 때의 크레딧과 Thulium에 곱해지는 배율입니다. 광석과 희귀한 획득물은 어느 월드에서나 같습니다. 조각은 전액 지급됩니다. 하루 한도는 없습니다.

<!-- asteroids-worlds:end -->

## 있는 곳 {#where-they-are}

세 기업의 본거지 섹터와 위험 섹터에는 모두 소행성이 있으며, 섹터마다 구성이 다릅니다. 대개 그 링의 종류이고, 한 단계 위나 아래 링에서 온 손님이 한두 종류 섞입니다. 어떤 게이트도 이어지지 않는 중립 섹터에는 없습니다. 위험 섹터의 소행성은 표에 적힌 시즌 일차부터 나타나는데, Alpha에서는 PvP가 열리는 날이고([첫 접촉](/wiki/03-Mechanics/Wipe-Timeline.md)) Beta와 Gamma에서는 첫날부터입니다. 나머지는 첫날부터 있습니다. 부서진 뒤에는 그 섹터 줄에 적힌 시간이 지나면 같은 종류의 새 소행성이 자랍니다. 시즌 첫날부터 빛나는 펄서 가까이에는 소행성이 없고, 시즌 11일차부터는 거대 굴착기와 Dormant Swamp 중심 가까이에도 없으며([위험 섹터](/wiki/01-General/Danger-Sectors.md#where-everything-is)), 이벤트 2가 시작될 때 그곳에 있던 바위는 사라집니다. Beta와 Gamma에서는 거대 굴착기 주변의 고리도 첫날부터 비워 둡니다.

**Deep Void의 `DV-2`는 다릅니다.** 그곳에서는 소행성이 밤낮으로 북쪽에서 블랙홀로 떨어지며, 다시 자라나는 소행성대는 없습니다. 대부분은 안에 아무것도 없는 회색 Cinder이고, 몇 종류만 보상이 있으며 선체와 보상은 모두에게 Gamma의 것입니다. 함선은 그 소행성을 돌아가지 않습니다. 부딪히면 선체나 실드를 잃고, 아무도 보상을 받지 못합니다. [DV-2, Event Horizon](/wiki/03-Mechanics/Deep-Void.md#dv-2-event-horizon)을 참고하세요.

<!-- asteroids-maps:begin -->
<!-- Generated from server/Resources/Asteroids.json (and Rockets.json, Pets.json) by scripts/asteroids-wiki.sh: don't edit by hand. -->

| 섹터 | 소행성 | 시작 일차 | 복귀 | 종류 |
| :--- | ---: | ---: | ---: | :--- |
| `M-1` | 12 | 1 | 2분 | 3 × Pebble, 3 × Cobble, 2 × Glimmer, 2 × Cache Pod, 2 × Ironhide |
| `T-1` | 12 | 1 | 2분 | 3 × Rime, 3 × Cache Pod, 2 × Cobble, 2 × Pebble, 2 × Dark Chondrite |
| `G-1` | 12 | 1 | 2분 | 4 × Glimmer, 2 × Pebble, 2 × Rime, 2 × Cobble, 2 × Nyx Geode |
| `M-2` | 14 | 1 | 3분 | 4 × Ironhide, 3 × Dark Chondrite, 3 × Scrap Hulk, 2 × Vein Rock, 1 × Cobble, 1 × Pebble |
| `T-2` | 14 | 1 | 3분 | 4 × Scrap Hulk, 3 × Dark Chondrite, 3 × Vein Rock, 2 × Nyx Geode, 2 × Rime |
| `G-2` | 14 | 1 | 3분 | 4 × Nyx Geode, 3 × Vein Rock, 3 × Dark Chondrite, 2 × Ironhide, 2 × Glimmer |
| `M-3` | 16 | 1 | 5분 | 3 × Plateback, 3 × Slag Block, 3 × Lode Rock, 3 × Cataclast, 2 × Derelict Hulk, 2 × Cataclysite Mass |
| `T-3` | 16 | 1 | 5분 | 3 × Derelict Hulk, 3 × Slag Block, 3 × Cataclast, 3 × Lode Rock, 2 × Thulium Geode, 2 × Derelict Cruiser |
| `G-3` | 16 | 1 | 5분 | 4 × Cataclast, 3 × Slag Block, 3 × Thulium Geode, 2 × Plateback, 2 × Lode Rock, 2 × Quorvium Boulder |
| `M-4` | 18 | 1 | 5분 | 4 × Anvil, 4 × Cataclysite Mass, 4 × Quorvium Boulder, 2 × Derelict Cruiser, 2 × Vault Rock, 2 × Plateback |
| `T-4` | 18 | 1 | 5분 | 4 × Derelict Cruiser, 4 × Quorvium Boulder, 4 × Cataclysite Mass, 2 × Thulium Cluster, 2 × Vault Rock, 2 × Thulium Geode |
| `G-4` | 18 | 1 | 5분 | 5 × Quorvium Boulder, 3 × Cataclysite Mass, 3 × Anvil, 3 × Lode Rock, 2 × Thulium Cluster, 2 × Vault Rock |
| `DS-1` | 24 | 4(베타와 감마에서는 1) | 5분 | 8 × Rich Lode, 6 × Prism Cluster, 4 × Ancient Husk, 3 × Star Crystal, 2 × Vault Rock, 1 × Motherlode |
| `DS-2` | 24 | 4(베타와 감마에서는 1) | 5분 | 7 × Rich Lode, 7 × Ancient Husk, 3 × Star Crystal, 3 × Anvil, 3 × Derelict Cruiser, 1 × Motherlode |
| `DS-3` | 24 | 4(베타와 감마에서는 1) | 5분 | 9 × Prism Cluster, 5 × Rich Lode, 4 × Star Crystal, 3 × Quorvium Boulder, 2 × Cataclysite Mass, 1 × Motherlode |
| `DS-4` | 24 | 4(베타와 감마에서는 1) | 5분 | 9 × Rich Lode, 5 × Prism Cluster, 4 × Ancient Husk, 3 × Cataclysite Mass, 2 × Derelict Cruiser, 1 × Motherlode |

<!-- asteroids-maps:end -->

## 종류 {#the-kinds}

<!-- asteroids-kinds:begin -->
<!-- Generated from server/Resources/Asteroids.json (and Rockets.json, Pets.json) by scripts/asteroids-wiki.sh: don't edit by hand. -->

### 티어와 P.E.T. 부품 {#tiers-and-pet-parts}

소행성의 **티어**는 그 종류가 속한 섹터 링을 뜻합니다. 티어 1~4는 세 기업의 섹터 x-1~x-4이고, 티어 5는 위험 섹터입니다. 티어는 크기에 따라 올라갑니다. 소행성이 클수록 티어가 높습니다. 하지만 둘이 같지는 않아서, 대부분의 티어에는 두 가지 크기가 있으며 표에 나와 있습니다. 대상 창과 마우스를 올렸을 때 나오는 카드에는 소행성의 계열, 크기, 티어가 표시됩니다.

티어는 별도의 전리품도 결정합니다. **P.E.T. 부품**은 [P.E.T.](/wiki/03-Mechanics/Pets.md) 요람이 받는 Cluster Chunk입니다. 표에는 부서진 소행성이 각 등급을 남길 확률이 나와 있습니다(대시: 절대 없음). 등급마다 소행성 하나가 부서질 때 한 번씩 굴리며, 피해를 가장 많이 입힌 파일럿이 청크를 통째로 받고, 행운은 확률을 바꾸지 않습니다. Motherlode는 확률이 따로 있습니다. 소행성을 선택하면 대상 창에 그 종류의 P.E.T. 부품이 나열됩니다.

| 티어 | 섹터 | 크기 | 종류 | [Regular Cluster Chunk](/wiki/06-Items/Resources.md#regular-cluster-chunk) | [Mythical Cluster Chunk](/wiki/06-Items/Resources.md#mythical-cluster-chunk) | [Legendary Cluster Chunk](/wiki/06-Items/Resources.md#legendary-cluster-chunk) |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: |
| 1 | `x-1` | 극소, 소형 | Pebble, Cobble, Glimmer, Rime, Cache Pod | 0.5% | – | – |
| 2 | `x-2` | 소형, 중형 | Dark Chondrite, Ironhide, Vein Rock, Nyx Geode, Scrap Hulk | 1% | – | – |
| 3 | `x-3` | 중형 | Slag Block, Plateback, Cataclast, Lode Rock, Derelict Hulk, Thulium Geode | 2.5% | 0.35% | – |
| 4 | `x-4` | 중형, 대형 | Quorvium Boulder, Cataclysite Mass, Anvil, Derelict Cruiser, Thulium Cluster, Vault Rock | 5% | 0.5% | 0.1% |
| 5 | 위험 섹터 | 대형 | Rich Lode, Prism Cluster, Ancient Husk, Star Crystal | 10% | 1% | 0.5% |
| 5 | 위험 섹터 | 초대형 | Motherlode | 20% | 5% | 3% |

소행성은 8개 계열에 27가지 종류가 있습니다. **대응 로켓**은 그 종류에 맞춰 균형이 잡힌 로켓과, Alpha에서 부수는 데 대략 몇 발이 드는지입니다. **획득물**은 부서질 때 추첨되어 그 조각들이 나누어 갖는 광석과 희귀한 획득물입니다. 퍼센트는 그 줄의 확률이고, 다른 줄은 항상 나옵니다. 크레딧과 Thulium는 부서질 때의 Alpha 기준 양입니다.

### 암석 {#stone}

평범한 바위: 장갑도 약점도 없습니다.

| 종류 | 선체 | 크기 | 티어 | 특성 | 돈 조각 | 대응 로켓 | 크레딧 | Thulium | 획득물 | 출현 위치 |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Pebble** | 11,500 | 극소 | 1 | – | 1 | [Rivet I](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 3발 | 9,000–14,850 | 29% 확률로 3개 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3 (42%) | `M-1`, `T-1`, `G-1`, `M-2` |
| **Cobble** | 11,500 | 소형 | 1 | – | 1 | [Rivet I](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 3발 | 7,200–12,000 | 28% 확률로 3개 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3–6 (87%) | `M-1`, `T-1`, `G-1`, `M-2` |
| **Dark Chondrite** | 12,000 | 소형 | 2 | – | 1 | [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 2발 | 7,050–11,850 | 64% 확률로 3개 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3–9 (86%), [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3 (70%); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (2%) | `T-1`, `M-2`, `T-2`, `G-2` |
| **Vein Rock** | 18,000 | 소형 | 2 | – | 1 | [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 3발 | 13,350–22,350 | 50% 확률로 3–9개 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3 (83%), [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3 (34%); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (2%) | `M-2`, `T-2`, `G-2` |
| **Slag Block** | 24,000 | 중형 | 3 | – | 2 | [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 4발 | 18,600–31,050 | 50% 확률로 3–9개 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3 (68%), [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 3 (89%); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1.5%) | `M-3`, `T-3`, `G-3` |
| **Cataclast** | 36,000 | 중형 | 3 | – | 2 | [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 5발 | 22,350–37,200 | 50% 확률로 6–15개 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 6–12, [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–15; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1.5%) | `M-3`, `T-3`, `G-3` |
| **Lode Rock** | 52,000 | 중형 | 3 | – | 2 | [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 7발 | 34,950–58,200 | 50% 확률로 18–39개 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 6–12, [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–18; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1.5%) | `M-3`, `T-3`, `G-3`, `G-4` |
| **Cataclysite Mass** | 72,000 | 대형 | 4 | – | 2 | [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 7발 | 44,700–74,550 | 50% 확률로 18–45개 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 12–21, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–15 (97%); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3%) | `M-3`, `M-4`, `T-4`, `G-4`, `DS-3`, `DS-4` |
| **Rich Lode** | 80,000 | 대형 | 5 | – | 3 | [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 8발 | 61,800–102,900 | 50% 확률로 39–90개 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–18, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–12 (95%); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (8%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (5%) | `DS-1`, `DS-2`, `DS-3`, `DS-4` |

### 얼음 {#ice}

얼어붙은 바위: 장갑도 약점도 없습니다.

| 종류 | 선체 | 크기 | 티어 | 특성 | 돈 조각 | 대응 로켓 | 크레딧 | Thulium | 획득물 | 출현 위치 |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Rime** | 12,000 | 소형 | 1 | – | 1 | [Rivet I](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 3발 | 8,250–13,650 | 54% 확률로 3개 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3 (97%) | `T-1`, `G-1`, `T-2` |

### 수정 {#crystal}

부서지기 쉬움: 범위 폭발이 수정 소행성에는 직격보다 더 큰 피해를 줍니다.

| 종류 | 선체 | 크기 | 티어 | 특성 | 돈 조각 | 대응 로켓 | 크레딧 | Thulium | 획득물 | 출현 위치 |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Glimmer** | 12,500 | 극소 | 1 | 폭발 ×1.6 | 1 | [Rivet I](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 3발 | 8,550–14,250 | 57% 확률로 3개 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3–6 (67%) | `M-1`, `G-1`, `G-2` |
| **Nyx Geode** | 26,000 | 중형 | 2 | 폭발 ×1.6 | 2 | [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 4발 | 16,650–27,750 | 50% 확률로 9–21개 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3–15 (89%), [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3–6 (73%); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (2%) | `G-1`, `T-2`, `G-2` |
| **Quorvium Boulder** | 48,000 | 중형 | 4 | 폭발 ×1.6 | 2 | [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 5발 | 29,850–49,650 | 50% 확률로 12–30개 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–15, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–9 (97%); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3%) | `G-3`, `M-4`, `T-4`, `G-4`, `DS-3` |
| **Prism Cluster** | 100,000 | 대형 | 5 | 폭발 ×1.6 | 3 | [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 10발 | 71,550–119,400 | 50% 확률로 27–60개 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 18–33, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 9–15; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (8%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (5%) | `DS-1`, `DS-3`, `DS-4` |

### 잔해 {#salvage}

잔해와 포드: Ship Fragment가 들어 있습니다.

| 종류 | 선체 | 크기 | 티어 | 특성 | 돈 조각 | 대응 로켓 | 크레딧 | Thulium | 획득물 | 출현 위치 |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Cache Pod** | 14,000 | 극소 | 1 | – | 1 | [Rivet I](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 3발 | 9,000–14,850 | 29% 확률로 3개 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3 (79%), [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 3–6 (76%) | `M-1`, `T-1` |
| **Scrap Hulk** | 20,000 | 소형 | 2 | – | 1 | [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 3발 | 12,150–20,400 | 91% 확률로 3개 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3–6 (96%), [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3 (59%), [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 3–12 (96%); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (2%) | `M-2`, `T-2` |
| **Derelict Hulk** | 52,000 | 중형 | 3 | – | 2 | [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 7발 | 33,150–55,200 | 50% 확률로 9–18개 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3–12 (92%), [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 6–12, [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 21–39; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1.5%) | `M-3`, `T-3` |
| **Derelict Cruiser** | 72,000 | 대형 | 4 | – | 2 | [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 7발 | 46,050–76,800 | 50% 확률로 18–39개 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 3–15 (95%), [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–6 (97%), [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 15–30; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3%) | `T-3`, `M-4`, `T-4`, `DS-2`, `DS-4` |

### 철 {#iron}

장갑이 있음: 명중할 때마다 장갑 때문에 피해가 줄어, 선체에서 짐작하는 것보다 더 강한 로켓이 필요합니다.

| 종류 | 선체 | 크기 | 티어 | 특성 | 돈 조각 | 대응 로켓 | 크레딧 | Thulium | 획득물 | 출현 위치 |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Ironhide** | 14,000 | 소형 | 2 | 장갑 500 | 1 | [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 3발 | 13,050–21,750 | 98% 확률로 3개 | [Daraxium](/wiki/06-Items/Resources.md#daraxium) 3 (81%), [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3 (33%); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (2%) | `M-1`, `M-2`, `G-2` |
| **Plateback** | 36,000 | 중형 | 3 | 장갑 1,500 | 2 | [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 7발 | 29,700–49,650 | 50% 확률로 6–18개 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3–12 (82%), [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 3–15 (90%), [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 18–36; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1.5%) | `M-3`, `G-3`, `M-4` |
| **Anvil** | 80,000 | 대형 | 4 | 장갑 3,000 | 2 | [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 11발 | 70,650–117,750 | 50% 확률로 24–60개 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–18, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–12 (89%), [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) 24–48; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3%) | `M-4`, `G-4`, `DS-2` |

### 보물 {#treasure}

최고의 지급자: 모두 자기 링의 평균적인 소행성보다 더 많은 크레딧과 Thulium를 지급합니다.

| 종류 | 선체 | 크기 | 티어 | 특성 | 돈 조각 | 대응 로켓 | 크레딧 | Thulium | 획득물 | 출현 위치 |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Thulium Geode** | 66,000 | 중형 | 3 | 폭발 ×1.6 | 2 | [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 9발 | 42,450–70,800 | 72–168 | [Nyxite](/wiki/06-Items/Resources.md#nyxite) 3–15 (97%), [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–15; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1 (4%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (1.5%) | `T-3`, `G-3`, `T-4` |
| **Thulium Cluster** | 100,000 | 대형 | 4 | – | 2 | [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 10발 | 62,100–103,500 | 42–99 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 9–15, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–12 (81%); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3%) | `T-4`, `G-4` |
| **Vault Rock** | 130,000 | 대형 | 4 | – | 3 | [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 13발 | 101,250–168,900 | 50% 확률로 36–84개 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 6–12, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 3–9 (84%); [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (6%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (3%) | `M-4`, `T-4`, `G-4`, `DS-1` |
| **Star Crystal** | 150,000 | 대형 | 5 | 폭발 ×1.6 | 3 | [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 15발 | 109,500–182,550 | 60–141 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 12–24, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 6–12; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (8%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (5%) | `DS-1`, `DS-2`, `DS-3` |

### 유물 {#relic}

죽은 무리 함선의 껍데기: 장갑이 있고 희귀한 획득물이 풍부합니다.

| 종류 | 선체 | 크기 | 티어 | 특성 | 돈 조각 | 대응 로켓 | 크레딧 | Thulium | 획득물 | 출현 위치 |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Ancient Husk** | 120,000 | 대형 | 5 | 장갑 2,000 | 3 | [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 15발 | 103,950–173,250 | 50% 확률로 51–117개 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 15–30, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 9–15; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (16%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (10%) | `DS-1`, `DS-2`, `DS-4` |

### 타이탄 {#titan}

가장 큰 소행성으로, 그룹을 위한 바위입니다.

| 종류 | 선체 | 크기 | 티어 | 특성 | 돈 조각 | 대응 로켓 | 크레딧 | Thulium | 획득물 | 출현 위치 |
| :--- | ---: | :--- | ---: | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| **Motherlode** | 450,000 | 초대형 | 5 | – | 3 | [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) 약 43발 | 348,900–581,400 | 165–381 | [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) 51–96, [Quorvium](/wiki/06-Items/Resources.md#quorvium) 27–48; [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) 1–2 (8%), [Power Core](/wiki/06-Items/Resources.md#power-core) 1 (5%) | `DS-1`, `DS-2`, `DS-3`, `DS-4` |

<!-- asteroids-kinds:end -->

## 주지 않는 것 {#what-it-does-not-give}

소행성은 처치가 아닙니다. 부수어도 경험치, 명예, 처치 수, PvE·PvP 포인트, 랭킹, [초기화 포인트](/wiki/03-Mechanics/Wipe-Timeline.md#earning-wipe-points), 드론 경험치, [미션](/wiki/03-Mechanics/Quests.md) 진행도는 각 레벨의 [소행성 미션](/wiki/03-Mechanics/Quests.md#levels)을 빼고 얻지 못합니다. 시즌 상점의 부스트도 적용되지 않습니다. 얻는 것은 표에 있는 것, 곧 크레딧, Thulium, 광석이며, [자원](/wiki/06-Items/Resources.md) 페이지가 외계인의 드롭과 함께 나열합니다.

## 팁 {#tips}

- **그 종류에 맞는 로켓으로 시작하세요.** 더 약한 로켓으로도 소행성을 부술 수 있지만 로켓과 타이머가 더 듭니다. 더 강한 로켓은 빠르지만, 남은 선체를 넘어선 피해는 사라지고 로켓의 비용은 무엇을 맞히든 같습니다.
- **수정에는 폭발을, 철에는 힘을.** Scatter나 Ember는 부서지기 쉬운 소행성에 맞는 로켓이고, 장갑이 있는 소행성은 명중할 때마다 장갑 수치만큼 깎이므로 선체에서 짐작하는 것보다 더 강한 로켓이 필요합니다.
- **로켓 사이에는 레이저를 쓰세요.** 레이저는 초당 한 번 발사하고 로켓이 아니라 탄약을 쓰지만, 일제 사격 한 번은 함선에 주는 피해의 5%뿐입니다. 로켓을 보태는 것이지 대신하는 것이 아닙니다.
- **공급을 살피세요.** 조각에는 하루 한도가 없지만, 한 섹터에 있는 소행성은 정해진 수뿐이고 하나가 부서지면 한참 뒤에야 다시 자랍니다. 붐비는 섹터에서는 파일럿마다 몫이 줄어드니 한산한 섹터로 옮기세요.
- **큰 것은 함께 부수세요.** 소행성 Motherlode는 그룹을 위한 바위입니다. 그룹은 파일럿 한 명으로 계산되며, 그 몫은 가까이에서 쏘는 그룹원끼리 레벨에 따라 나뉩니다. Mole도 이를 채굴합니다.
- **섹터를 살피세요.** 소행성은 반격하지 않지만, 그 주변 섹터에는 여전히 외계인이 있고 위험 섹터에는 다른 파일럿도 있습니다.
- **활용하되 조심하세요.** 나와 라이벌 또는 외계인 사이에 있는 소행성은 서로의 레이저를 막아 줍니다. 내가 채굴 중인 소행성 너머로 나를 쏘는 라이벌은 그 소행성에 피해를 주며, 다른 파일럿과 마찬가지로 입힌 피해에 따라 보상을 받습니다.
