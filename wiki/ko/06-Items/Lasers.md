<!-- wiki-i18n source: 52187091e13a80f2 -->
<!-- wiki-i18n title: 레이저 -->
# 레이저와 탄약 {#lasers-ammo}

<!-- wiki-search: arc amp; focus amp; pulse amp; prism amp; nova amp; apex amp; damage amp 1; crit amp 1; amps; penetration amp; shield penetration -->

SpaceCorps에서 무기는 피해를 입히는 주된 수단입니다.

<!-- item-tree:begin -->
<!-- Generated from server/Data/Seeds/{items,recipes}.json and Resources/Rockets.json by scripts/trees-wiki.sh: don't edit by hand. -->

## 아이템 트리 {#item-tree}

어셈블리에서 만드는 것은 먼저 해당 기술이 필요합니다. 아이템에 마우스를 올리면 연구에 걸리는 시간을 볼 수 있습니다. 기술 트리, 연료, 부스트는 [연구](/wiki/03-Mechanics/Research.md)에 있습니다.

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

## 레이저 {#lasers}

레이저를 함선의 레이저 슬롯에 직접 장착하거나 드론 안에 장착해 공격력을 높이세요.

| 이름 | 희귀도 | 기본 피해량 | 치명타 확률 | 사거리 | 증폭기 슬롯 | 비용 |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Quantum Laser I** | 하급 | 60 | 1% | 600 | 1 | 8,000 크레딧 |
| **Quantum Laser II** | 일반 | 70 | 1% | 700 | 2 | 80,000 크레딧 |
| **Quantum Laser III** | 희귀 | 85 | 10% | 800 | 3 | 제작 전용 |
| **Starfire-III** | 신화 | 140 | 15% | 850 | 3 | 제작 전용 |
| **Helios Beam** | 신화 | 160 | 20% | 900 | 4 | 제작 전용 |

사거리 열은 각 레이저의 고유 사거리입니다. **함선은 장착한 레이저 사거리의 평균**(드론에 장착한 레이저도 포함)을 가장 가까운 정수로 반올림한 거리에서 사격하며, 대상이 그 거리 안에 들어오면 모든 레이저가 사격합니다. Starfire-III 한 개와 Quantum Laser II 두 개를 함께 쓰면 함선의 사거리는 850이 아니라 750이고, Starfire-III 세 개면 850이 유지되며, 레이저가 모두 같으면 달라지는 것이 없습니다. 대장간의 사거리 보너스는 평균을 내기 전에 해당 레이저에 먼저 적용됩니다. 레이저가 없으면 격납고에는 사거리가 표시되지 않고(줄표로 나옵니다) 레이저는 사격할 수 없지만, 로켓은 여전히 각자의 사거리로 발사할 수 있습니다([로켓](/wiki/06-Items/Rockets.md) 참고). 격납고에서는 레이저들의 사거리가 서로 다르면 타일에 “평균 사거리”라고 표시되며, 마우스를 올리면 각 레이저의 사거리가 나열됩니다.

Quantum Laser I, 2에는 고유 치명타 확률이 1% 있으며, 슬롯에 Damage Amp나 Crit Amp를 넣으면 치명타 확률이 더해집니다(Penetration Amp는 아닙니다). 치명타는 떠오르는 피해 숫자에서 다른 색으로 표시됩니다(얼음빛 하늘색에 더 크게, “!”가 붙습니다. [피해와 회복 숫자](/wiki/03-Mechanics/Combat.md#damage-and-heal-numbers) 참고).

레이저도 [소행성](/wiki/03-Mechanics/Asteroid-Mining.md#breaking-one)에 피해를 주지만, 일제 사격이 함선에 주는 피해의 5%뿐입니다(증폭기, 부스터, 탄약, 치명타가 반영되고 그다음 소행성의 장갑이 차감되며, Siphon Battery는 소행성에 피해를 줄 수 없습니다). 소행성을 부수는 데 맞는 도구는 로켓입니다.

### 상위 레이저 3종 제작 {#making-the-top-three-lasers}

**Quantum Laser III**, **Starfire-III**, **Helios Beam**은 **어셈블리**에서만 만들 수 있으며, 각각 한 단계 아래 레이저로 만듭니다. 상점의 Quantum Laser II가 Quantum Laser III가 되고, 그것이 Starfire-III가 되며, 다시 Helios Beam이 됩니다. Quantum Laser III는 더 이상 상점에서 판매하지 않으며, 이미 보유한 파일럿은 계속 가지고 있습니다. 각 제작법에는 [Skylab](/wiki/03-Mechanics/Skylab.md)의 단조소에서 만든 플레이트가 필요하며, Helios Beam에는 Dark Matter Plate 4개와 Ancient Control Unit 1개도 필요합니다.

| 레이저 | 제작 시간 | 필요 재료 |
| :--- | :---: | :--- |
| Quantum Laser III | 1분 | Quantum Laser II 1개, Ship Fragment 10개, Velkonite Reinforced Plate 3개, 1,500 Thulium |
| Starfire-III | 1분 | Quantum Laser III 1개, Ship Fragment 15개, Velkonite Reinforced Plate 8개, Reinforced Hull Plate 1개, 1,500 Thulium, 100,000 크레딧 |
| Helios Beam | 3분 | Starfire-III 1개, Cataclysite 50개, Power Core 2개, Orvium Reinforced Plate 18개, Dark Matter Plate 4개, Ancient Control Unit 1개, Reinforced Hull Plate 4개, 2,000 Thulium |

어셈블리 페이지에는 제작법에 필요한 양과 보유량이 나란히 표시되며, 조립 버튼에는 부족한 것이 표시됩니다. 레시피의 이미지나 이름, 또는 재료에 마우스를 올리면 아이템의 전체 설명과 능력치가 표시됩니다.

**Quantum Laser III는 Quantum Laser II를 재료로 만듭니다.** Quantum Laser II는 상점에서 파는 레이저(80,000 크레딧)입니다. Quantum Laser III는 그것을 소모하므로, 제작법의 Ship Fragment 10개, Velkonite Reinforced Plate 3개, 1,500 Thulium은 상점에서 치른 Quantum Laser II에 더해집니다. 규칙은 아래에 나오는 Starfire-III의 규칙과 같습니다. Quantum Laser III는 소모한 Quantum Laser II의 인챈트 등급과 보너스를 이어받고(공명하는 Quantum Laser II로는 같은 보너스를 가진 공명하는 Quantum Laser III가 만들어집니다), 어느 Quantum Laser II를 쓸지 직접 고르고, 표준보다 높은 등급을 쓰기 전에는 카드가 먼저 묻고, Quantum Laser II는 장착되지 않은 상태여야 합니다. **먼저 함선에서 떼어 내세요**(장착한 증폭기는 인벤토리로 돌아갑니다). 수송 보관함에서도 꺼내야 합니다. 함선에 장착되어 있으면 조립 버튼에 “먼저 Quantum Laser II 해제”라고 표시됩니다.

**Starfire-III는 Quantum Laser III를 재료로 만듭니다.** 먼저 Quantum Laser III를 만들고, Starfire-III가 그것을 소모합니다. Quantum Laser III에 이미 들어간 것은 다시 요구되지 않으므로, 둘을 합친 비용은 3,000 Thulium, 100,000 크레딧, Ship Fragment 25개, Velkonite Reinforced Plate 11개, Reinforced Hull Plate 1개, 그리고 2분에, Quantum Laser III가 소모하는 Quantum Laser II를 더한 것입니다. 이미 Quantum Laser III가 있다면 Starfire-III 자체의 몫만 치르면 됩니다. 규칙은 아래에 나오는 Helios Beam의 규칙과 같습니다. Starfire-III는 소모한 Quantum Laser III의 인챈트 등급과 보너스를 이어받고(공명하는 Quantum Laser III로는 같은 보너스를 가진 공명하는 Starfire-III가 만들어집니다), 어느 Quantum Laser III를 쓸지 직접 고르고, 표준보다 높은 등급을 쓰기 전에는 카드가 먼저 묻고, Quantum Laser III는 장착되지 않은 상태여야 합니다. **먼저 함선에서 떼어 내세요**(장착한 증폭기는 인벤토리로 돌아갑니다). 수송 보관함에서도 꺼내야 합니다. 함선에 장착되어 있으면 조립 버튼에 “먼저 Quantum Laser III 해제”라고 표시됩니다.

**Helios Beam은 Starfire-III를 재료로 만듭니다.** 먼저 Starfire-III를 만들고(재료인 Quantum Laser III까지 합쳐 3,000 Thulium, 100,000 크레딧. Quantum Laser III는 Quantum Laser II를 소모합니다), Helios Beam이 그것을 소모합니다. [Master Drone](/wiki/06-Items/Drones.md)이 Slave Drone을 소모하는 것과 같습니다. Starfire-III에 이미 들어간 것은 다시 요구되지 않으므로, 둘을 합친 비용은 Helios Beam이 단독으로 요구하던 5,000 Thulium, Cataclysite, Power Core, Reinforced Hull Plate에, Orvium 플레이트 20장 대신 18장(Starfire-III의 Velkonite 플레이트 11장이 부족한 2장을 대신합니다)을 더하고, Helios Beam은 계열의 마지막 티어이므로 Dark Matter Plate 4개와 Ancient Control Unit 1개도 더한 것입니다. 이 밖에 치르는 것은 Starfire-III의 100,000 크레딧과 Ship Fragment 25개, 그리고 계열 맨 앞의 Quantum Laser II 1개입니다. 규칙은 [모듈 업그레이드](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)와 같습니다. Helios Beam은 소모한 Starfire-III의 인챈트 등급과 보너스를 이어받고(공명하는 Starfire-III로는 같은 보너스를 가진 공명하는 Helios Beam이 만들어집니다), 여러 개를 보유하면 어느 Starfire-III를 쓸지 직접 고르고, 표준보다 높은 등급을 쓰기 전에는 카드가 먼저 묻습니다. Starfire-III는 장착되지 않은 상태여야 합니다. **먼저 함선에서 떼어 내세요**(장착한 증폭기는 인벤토리로 돌아갑니다). 수송 보관함에서도 꺼내야 합니다. 함선에 장착되어 있으면 조립 버튼에 “먼저 Starfire-III 해제”라고 표시됩니다.

플레이트의 출처는 다음과 같습니다.

- **Velkonite Reinforced Plate**(Quantum Laser III, Starfire-III)는 Velkonite로 단조하며, 단조소 레벨 1에서는 플레이트 1장에 광석 40개가 듭니다. **Orvium Reinforced Plate**(Helios Beam)는 Orvium으로 단조하며, 플레이트 1장에 광석 80개가 듭니다.
- **Dark Matter Plate**(Helios Beam에 4개)는 그 제작법을 연구한 뒤 어셈블리에서 Dark Matter 5개, Velkonite Reinforced Plate 1개, Orvium Reinforced Plate 1개, 250 Thulium으로 압착해 만듭니다. 4개에는 Dark Matter 20개가 들며, [블랙홀](/wiki/03-Mechanics/Black-Hole.md)에서 N.I.K.E. 로켓 평균 10발 분량입니다. 전체 과정은 [Dark Matter와 Dark Matter Plate](/wiki/03-Mechanics/Dark-Matter.md)에 있습니다.
- 광석은 Skylab의 수집기에서만 나옵니다. 레벨 5 Velkonite 수집기는 시간당 Velkonite를 18개 채굴하므로, Quantum Laser III의 플레이트는 채굴에 약 7시간, Starfire-III의 플레이트 11장(Quantum Laser III 단계에 3장, 자체 단계에 8장)은 약 24시간이 걸립니다. 가장 오래 걸리는 것은 Helios Beam입니다. 플레이트 18장에 Orvium 1,440개가 필요하며, 레벨 5 Orvium 수집기로 약 4일이 걸립니다. 여기에 Dark Matter Plate 4개에 들어가는 Orvium 플레이트 4장이 Orvium 320개, 약 23시간을 더합니다.
- 자원 창고는 레벨 1에서 광석을 종류별로 240개까지 보관합니다. 단조소 레벨 1에서 Velkonite 플레이트 6장이나 Orvium 플레이트 3장 분량입니다. 그러므로 그때그때 단조하거나(레벨 1에서 단조소의 배치는 플레이트 최대 10장) 창고를 업그레이드하세요.
- 단조한 플레이트는 함선이 착륙해 있는 동안 수거할 때까지 단조소에서 기다리며, 수거하면 일반 아이템으로 인벤토리에 들어옵니다.

Ship Fragment, Cataclysite, Power Core, Reinforced Hull Plate는 외계인이 드롭합니다. 각 재료의 모든 획득처와 용도는 [자원](/wiki/06-Items/Resources.md) 페이지에 있으며, [Bulwark](/wiki/04-Aliens/Bulwark.md)와 [Goombah](/wiki/04-Aliens/Goombah.md) 페이지의 전리품 목록에서 드롭량을 확인할 수 있습니다.

---

## 레이저 증폭기(Amp) {#laser-amplifiers-amps-}

레이저의 증폭기 슬롯에 직접 끼워 레이저의 특성을 강화합니다. **계열은 세 가지이며 각각 4단계**로, 실드 셀과 같은 방식으로 이름이 붙었습니다. **Damage Amp**는 고정 피해량을 더하고, **Crit Amp**는 치명타 확률, 고정 치명타 피해와 약간의 고정 피해를 더하며, **Penetration Amp**는 대상의 흡수율에서 포인트를 깎습니다([아래](#shield-penetration-of-a-laser-hit)). 이것은 [부스터](/wiki/06-Items/Boosters.md)가 아닙니다. **Laser Damage Booster I**과 **Laser Damage Booster II**는 끼울 것이 없는 시간제 부스터(10시간 동안 레이저 피해량 +10%)입니다.

| 이름 | 희귀도 | 기본 피해량 증가 | 치명타 확률 증가 | 고정 치명타 피해 | 비용 |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Damage Amp I** | 하급 | +12 | +5% | +5 | 10,000 크레딧 |
| **Damage Amp II** | 고급 | +20 | +5% | +8 | 제작 전용 |
| **Damage Amp III** | 희귀 | +30 | +6% | +13 | 제작 전용 |
| **Damage Amp IV** | 영웅 | +45 | +7% | +20 | 제작 전용 |
| **Damage Amp V** | 영원 | +60 | +8% | +27 | 제작 전용 |
| **Crit Amp I** | 하급 | +5 | +10% | +0 | 15,000 크레딧 |
| **Crit Amp II** | 고급 | +10 | +14% | +14 | 제작 전용 |
| **Crit Amp III** | 희귀 | +15 | +17% | +24 | 제작 전용 |
| **Crit Amp IV** | 영웅 | +20 | +20% | +44 | 제작 전용 |
| **Crit Amp V** | 영원 | +25 | +23% | +64 | 제작 전용 |

| 이름 | 희귀도 | 실드 관통 | 비용 |
| :--- | :--- | :---: | :--- |
| **Penetration Amp I** | 하급 | +5.6% | 15,000 크레딧 |
| **Penetration Amp II** | 고급 | +12% | 제작 전용 |
| **Penetration Amp III** | 희귀 | +16% | 제작 전용 |
| **Penetration Amp IV** | 영웅 | +20% | 제작 전용 |
| **Penetration Amp V** | 영원 | +24% | 제작 전용 |

**각 계열의 첫 티어만 팝니다**, 상점에서. 나머지 셋은 [어셈블리](/wiki/06-Items/Overview.md#upgrading-modules)에서 한 티어 아래의 증폭기로 만들며, 먼저 Skylab에서 그 기술을 연구해야 합니다([연구](/wiki/03-Mechanics/Research.md)). 각 단계에는 Thulium, 외계인 드롭, 플레이트(티어 II와 III에는 Skylab에서 만든 Velkonite Reinforced Plate, 티어 IV에는 Dark Matter Plate 4개와 Ancient Control Unit 1개)가 들고, 새 증폭기는 소모한 증폭기의 인챈트 등급과 보너스를 이어받습니다([어셈블리의 모듈 업그레이드](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Penetration 단계에는 결정 렌즈가 더해집니다. 티어 IV 증폭기는 어느 것이나 [Dark Matter Plate](/wiki/03-Mechanics/Dark-Matter.md) 4개를 요구하므로(다른 강화 계열의 마지막 티어도 마찬가지입니다), 티어 IV 증폭기의 기술은 먼저 그 플레이트의 기술을 요구합니다.

| 단계 | Thulium | 시간 | 한 티어 아래 증폭기에 더해 |
| :--- | ---: | ---: | :--- |
| Damage Amp II / Crit Amp II | 500 | 60초 | Cataclysite 20개, Ship Fragment 50개, Velkonite Reinforced Plate 2개 |
| Damage Amp III / Crit Amp III | 2,000 | 60초 | Cataclysite 20개, Power Core 2개, Ship Fragment 50개, Velkonite Reinforced Plate 2개 |
| Damage Amp IV / Crit Amp IV | 2,400 | 60초 | Cataclysite 30개, Power Core 1개, Ancient Control Unit 1개, Dark Matter Plate 4개 |
| Damage Amp V / Crit Amp V | 70,000 | 3600초 | Void Plate 3개, Angler Lure 2개, Dark Matter 15개, Ship Fragment 100개, Reinforced Hull Plate 28개, Cataclysite 100개 |
| Penetration Amp II | 500 | 60초 | Daraxium 20개, Cataclysite 20개, Ship Fragment 50개, Velkonite Reinforced Plate 2개 |
| Penetration Amp III | 2,000 | 60초 | Nyxite 30개, Cataclysite 20개, Power Core 2개, Ship Fragment 50개, Velkonite Reinforced Plate 2개 |
| Penetration Amp IV | 2,400 | 90초 | Quorvium 40개, Cataclysite 30개, Power Core 1개, Ancient Control Unit 1개, Dark Matter Plate 4개 |
| Penetration Amp V | 70,000 | 3600초 | Void Plate 3개, Angler Lure 2개, Dark Matter 15개, Ship Fragment 100개, Reinforced Hull Plate 28개, Cataclysite 60개, Quorvium 100개 |

Helios Beam과 티어 IV 증폭기 4개는 마지막 티어 부품 5개로, Dark Matter Plate 20개, Dark Matter 100개, N.I.K.E. 로켓 평균 50발 분량입니다. 모든 슬롯을 마지막 티어로 채운 Wraith에는 Dark Matter 1,540개가 들어갑니다([Dark Matter와 Dark Matter Plate](/wiki/03-Mechanics/Dark-Matter.md#what-the-last-tier-asks-for)).

### 어느 증폭기를 어디에 쓸까 {#which-amp-goes-where}

피해 증폭기는 어떤 레이저에든 같은 양의 고정 피해를 더합니다. 치명타 증폭기는 자체로 약간의 고정 피해(5~20)를 더하고 레이저가 내는 피해에 치명타 확률로 곱해지므로, 모든 슬롯이 같은 티어일 때 치명타 확률이 쌓일 바탕이 있는 레이저에서만 피해 증폭기를 앞섭니다. **Starfire-III**와 **Helios Beam**에서는 티어 II부터 티어 II에서 약 2~3%, 티어 III에서 5%, 티어 IV에서 8~9% 앞서고, **Quantum Laser III**에서는 티어 III부터 티어 III에서 약 1%, 티어 IV에서 6% 앞섭니다. Quantum Laser III의 티어 II에서는 피해 증폭기가 약 1% 앞서고, **Quantum Laser II**에서는 티어 II부터 피해 증폭기가 약 6% 계속 앞서며, **Quantum Laser I**에서는 7~13% 앞섭니다. 티어 I에서는 어느 레이저에서나 피해 증폭기가 더 낫습니다. **Damage Amp I**이 어디서나 **Crit Amp I**을 앞섭니다. 레이저의 치명타 확률은 100%에서 멈춥니다. Crit Amp III 세 개를 달면 Helios Beam은 자체 확률 20%에서 71%까지, Crit Amp IV 세 개를 달면 80%까지 올라가고, 슬롯 네 개에 모두 Crit Amp IV를 달면 정확히 100%가 됩니다. Penetration Amp는 피해도 치명타 확률도 더하지 않습니다. 실드가 공격의 대부분을 받아 낼 함선을 상대하기 위한 것입니다([아래](#when-is-a-penetration-amp-worth-a-slot)).

같은 증폭기로 채우면 레이저는 항상 바로 아래 레이저보다 강하므로, 더 좋은 증폭기는 더 좋은 레이저의 일부만 메울 수 있습니다. Damage Amp IV 세 개를 단 Quantum Laser III는 Damage Amp I 세 개를 단 Helios Beam보다 피해량이 높지만, Damage Amp III 세 개를 단 Helios Beam보다는 낮고, 단련으로 이 차이가 메워지는 것은 맨 위 등급뿐입니다(승천한 등급으로 단련하고 최고의 보너스를 굴린 Quantum Laser III와 Damage Amp IV는 Damage Amp III을 단 평범한 Helios Beam보다 조금 더 높은 피해를 냅니다. 그보다 낮은 단련 등급은 여전히 못 미칩니다).


---

## 레이저 탄약 {#laser-ammunition}

레이저 일제 사격의 피해를 배가시키는 소모성 배터리입니다.

| 이름 | 희귀도 | 피해 배율 | 실드 관통 | 개당 가격 |
| :--- | :--- | :---: | :---: | :--- |
| **Standard Battery** | 일반 | 1.0x | – | 5 크레딧 |
| **Advanced Plasma** | 희귀 | 2.0x | – | 0.5 Thulium |
| **Ultra Core** | 희귀 | 3.0x | 5% | 1.0 Thulium 또는 제작 |
| **Experimental Fusion Core** | 영웅 | 4.0x | 10% | 제작 전용(더 이상 판매하지 않음) |
| **Siphon Battery** | 희귀 | 1.0x, 실드만 | – | 50 크레딧 |
| **Siphon Battery II** | 희귀 | 0.5x, 실드만, 2배를 빼앗음 | – | 제작 전용 |
| **Antimatter Battery I** | 희귀 | 2.0x | 20% | 제작 전용 |
| **Antimatter Battery II** | 영웅 | 3.0x | 20% | 제작 전용 |
| **Dark Matter Ammo I** | 희귀 | 1.5x~5x, 일제 사격마다 새로 뽑음(평균 3.25x) | – | 제작 전용 |
| **Dark Matter Ammo II** | 영웅 | 6.0x, 1.5초에 1번 일제 사격, 대상의 실드를 흡수 | – | 제작 전용 |

**새 탄약은 어디서 오나요.** 0.5.0부터 Experimental Fusion Core는 더 이상 판매하지 않습니다. Skylab 연구 센터에서 **Military Grade Ammo II**를 연구한 뒤 [어셈블리](/wiki/06-Items/Overview.md#the-production-queue)에서 1,000개씩 직접 제작합니다. Ultra Core는 지금도 구매할 수 있고 제작도 할 수 있습니다(**Military Grade Ammo I**, 연구 30분). 새 탄약 5종은 제작 전용이며, 각각 **Laser Ammo** 계열의 기술 뒤에 있고 바로 아래 단계의 탄약으로 만듭니다. **Siphon Battery II**(Siphon Battery로), **Antimatter Battery I**(Siphon Battery II로)과 **II**(Antimatter Battery I과 약간의 [Dark Matter](/wiki/03-Mechanics/Dark-Matter.md)로), **Dark Matter Ammo I**(원자재와 Dark Matter 1개로)과 **II**(Dark Matter Ammo I과 Dark Matter로)입니다. 한 번 제작하면 1,000개이며 5~15분이 걸리고, 1개당 비용은 대략 그 가치만큼입니다. [탄약 프린터](/wiki/03-Mechanics/Skylab.md)도 연구를 마치면 Ultra Core와 Experimental Fusion Core를 만듭니다.

**실드 관통**은 일제 사격의 매 공격마다 대상의 흡수율에서 차감됩니다. 즉 실드는 대상의 흡수율에서 관통을 뺀 몫을 받습니다([실드 시스템](/wiki/03-Mechanics/Shields.md#shield-penetration) 참고). Penetration Amp와 드론 편대는 탄약의 관통에 더해지며, 그 합계 전체는 [이 페이지 아래](#shield-penetration-of-a-laser-hit)에 있습니다. 91%(가장 좋은 실드에 가장 좋은 셀)인 함선을 상대로 x4 탄약의 10%는 실드가 공격의 81%를, 선체가 19%를 받게 합니다. Antimatter 탄약의 20%라면 실드가 71%, 선체가 29%를 받습니다. 실드에 비해 선체가 작은 함선에 가장 큰 의미가 있으며, 91%인 아주 큰 함선은 어느 쪽이든 똑같이 버팁니다. 외계인에게는 이렇다 할 흡수율 능력치가 없으며(외계인의 실드는 공격의 85%를 받으며, Deep Void에서는 95%를 받습니다), 관통은 거기서도 차감됩니다.

### Siphon Battery

Siphon Battery는 선체를 부수는 대신 실드를 빼앗는 탄약입니다. **대상의 실드에 x1 피해를 직접** 입히고, 같은 양을 최대치까지 **자신의 실드**에 더합니다. 다른 탄약과 마찬가지로 퀵슬롯의 탄약 선택창에서 고르세요(청록색 소용돌이가 그려진 타일입니다). 광선을 쏘지 않습니다. 가늘고 희미한 청록색 탐침이 대상에게 뻗어 나가고, 닿은 자리에서 대상의 실드가 청록색으로 번쩍이며, 빼앗은 실드는 빛나는 청록색 입자(3~10개, 많이 빼앗을수록 더 많이)가 약 0.5초 동안 하나씩 차례로 함선으로 흘러 들어오는 모습으로 눈에 보입니다. 입자가 하나 도착할 때마다 실드가 맥동합니다. 시야에 들어온 모든 파일럿의 Siphon Battery도 누구에게서 빼앗든(외계인, 다른 파일럿, 기업 파일럿의 함선) 똑같이 보입니다.

- **실드 전용**: 선체는 절대 건드리지 않고, 대상의 흡수율로 피해가 나뉘지도 않으며, Siphon Battery로는 아무것도 파괴할 수 없습니다. 피해량은 대상의 실드에 남아 있는 양을 넘지 못합니다.
- **빼앗을 것이 없을 때**: 실드가 남지 않은 대상에게는 아무것도 빼앗지 못하고 얻는 것도 없습니다. 일제 사격은 다른 탄약과 마찬가지로 레이저 1개당 배터리 1개씩 소모됩니다. 탐침과 선체에서 둔하게 깜박이는 빛만 보이고 입자는 나타나지 않습니다.
- **획득**: 자신의 실드는 최대치를 넘지 않으며, 실드를 흡수해도 자신의 실드 재생이 늦춰지지 않습니다.
- **외계인과 파일럿** 모두 빼앗을 실드가 있습니다. 외계인에게서 실드를 빼앗으면 [첫 타격 선점](/wiki/03-Mechanics/Combat.md)에서 공격으로 인정되고, 실드가 없어 빼앗지 못하면 인정되지 않습니다. 반격만 하는 Seeker나 Goombah도 다른 공격과 마찬가지로 깨웁니다.
- **치명타**도 적용됩니다. 치명타 일제 사격은 1.5배를 빼앗으며 숫자도 치명타로 표시됩니다. 입자는 더 크고 밝으며, 대상의 실드는 더 강하게 번쩍입니다.
- [기업 파일럿](/wiki/03-Mechanics/Company-Pilots.md)은 기본 x1 탄약을 사용합니다.

**Siphon Battery II**는 숫자를 뒤집었을 뿐 똑같이 작동합니다. 대상의 실드에서 Siphon Battery(x0.5)의 **절반**만 빼내고, 빼낸 양의 **2배**를 내게 줍니다(탈취량 2.0). 그래서 내 실드는 Siphon Battery 한 번의 일제 사격과 정확히 같은 양을 얻고, 대상은 그 절반만 잃습니다. 제작으로 만들며(연구 **Siphon Battery II**, Siphon Battery 1,000개로), 첫 번째와 마찬가지로 선체는 절대 건드리지 않습니다.

---

## Antimatter와 Dark Matter 탄약 {#antimatter-and-dark-matter-ammo}

**Antimatter Battery I과 II**는 실드를 관통합니다. 각각 **20%**의 관통이 증폭기와 편대의 관통 위에 더해지며, 피해는 x2와 x3입니다. 선체에 비해 실드가 큰 함선을 상대로는 Experimental Fusion Core보다 먼저 선체를 열어 줍니다. 그 밖의 상대에게는 여전히 x4가 더 센 한 방입니다. 한 단계 위가 아니라 하나의 선택입니다.

**Dark Matter Ammo I**은 배율을 **일제 사격마다** 새로 뽑으며, **x1.5에서 x5** 사이 어딘가가 나옵니다(평균 x3.25). 함선 전체가 레이저 수와 관계없이 한 번의 추첨을 공유하므로, 한 번의 일제 사격은 모든 레이저에게 동시에 운이 좋거나 나쁜 사격이 됩니다. 다른 탄약처럼 1초마다 발사됩니다.

**Dark Matter Ammo II**는 **x6**으로 명중하지만 **1.5초에 한 번**만 일제 사격을 하며(초당 피해는 x4와 같음), **실드를 흡수합니다**. 대상의 실드가 실제로 받은 피해의 25%를 내 최대치까지 얻습니다. 명중은 다른 탄약과 똑같이 처리되고(실드가 자기 몫을 받고 선체가 나머지를 받습니다), 실드가 남지 않은 대상에게서는 아무것도 얻지 못합니다. 실드를 얻는 것은 피해를 입은 것이 아니므로 내 실드의 재생을 늦추지 않습니다.

---

## 레이저 공격의 실드 관통 {#shield-penetration-of-a-laser-hit}

레이저 공격은 모두 대상의 흡수율에서 포인트를 깎으며, 그 출처는 최대 세 가지이고 서로 더해집니다. 내 **탄약**(Ultra Core 5%, Experimental Fusion Core 10%, Antimatter Battery 20%), 내 **Penetration Amp**, 그리고 **드론 편대**(Gemini +12%, [드론 편대](/wiki/03-Mechanics/Formations.md))입니다. **합계에는 상한이 없습니다**(직접 로켓도 자신의 관통과 편대의 관통을 같은 방식으로 더합니다: [로켓](/wiki/06-Items/Rockets.md)). 그러면 실드는 대상의 흡수율에서 공격의 관통을 뺀 몫을 받고, 선체가 나머지를 받습니다([실드 시스템](/wiki/03-Mechanics/Shields.md#shield-penetration)).

- **증폭기는 레이저의 평균으로 계산됩니다.** 일제 사격은 한 번의 공격이므로, 게임은 각 레이저의 증폭기 관통을 더하고(드론 안의 레이저도 포함) 치명타 확률과 마찬가지로 각 레이저를 피해량으로 가중해 레이저 전체의 평균을 냅니다. 슬롯이 3개인 모든 레이저에 Penetration Amp IV 3개씩이면 60%(모든 Helios Beam에 4개씩이면 80%), 레이저 13개 중 하나에 Penetration Amp IV 하나면 약 1.5%입니다. Wraith는 레이저 슬롯이 13개이므로 증폭기 슬롯은 3슬롯 레이저면 39개, Helios Beam이면 52개이며, 60%(Helios Beam이면 80%)를 내려면 전부 채워야 합니다.
- **격납고에 표시됩니다.** 격납고의 전투 능력치에는 모든 기체에 표시 중인 구성의 증폭기 수치를 보여 주는 **관통** 타일이 있습니다(Penetration Amp가 없으면 0.0%). 탄약과 편대는 그 수치에 들어 있지 않습니다. 비행 중 **함선** 창에는 아래 줄 끝에 **관통** 칩이 있습니다(자리를 만들기 위해 구성과 속도 칩은 아이콘과 숫자만 보여 줍니다). 레이저 명중의 합계, 곧 증폭기, 착용한 편대, 쏘고 있는 탄약을 바꿀 때마다 더한 값을 보여 주며, 툴팁에 세 가지 내역이 나열됩니다.
- **최강의 레이저는 x4로 82%, Antimatter로 92%가 됩니다(모든 레이저에 증폭기 3개씩일 때).** Experimental Fusion Core(10%), Gemini(12%), 모든 레이저에 Penetration Amp IV 3개(60%)면 합계가 82%입니다. 그 자리에 Antimatter Battery(20%)를 쓰면 92%이며, 피해는 x4 대신 x3입니다. Helios Beam에는 네 번째 슬롯이 있어, 모든 Helios Beam에 Penetration Amp IV 4개를 끼우면 Fusion Core와 Gemini와 합쳐 102%로, 기본으로 가장 좋은 실드(91%)가 가진 것보다도 큽니다.
- **Penetration Amp IV에 붙은 대장간 보너스는 계산에 들어갑니다.** Penetration Amp도 다른 증폭기처럼 단련할 수 있으며, 하나뿐인 보너스가 관통을 곱합니다. 승천한 등급의 보너스(+9%~+15%)는 Penetration Amp IV를 20이 아니라 21.8~23포인트로 만듭니다. 최강의 구성에서 승천한 등급 셋이면 91%가 되며, 그 모든 포인트가 계산에 들어갑니다.

| 레이저 일제 사격 | 탄약 | 증폭기(슬롯 3개) | 편대 | 합계 |
|---|---|---|---|---|
| Experimental Fusion Core 단독 | 10% | – | – | **10%** |
| Fusion Core + Gemini(Penetration Amp 이전의 최강) | 10% | – | 12% | **22%** |
| Fusion Core + 3 Penetration Amp I | 10% | 16.8% | – | **26.8%** |
| Fusion Core + 3 Penetration Amp II | 10% | 36% | – | **46%** |
| Fusion Core + 3 Penetration Amp III | 10% | 48% | – | **58%** |
| Fusion Core + 3 Penetration Amp IV | 10% | 60% | – | **70%** |
| Ultra Core + Penetration Amp IV 3개 + Gemini(평소 쓰는 최강) | 5% | 60% | 12% | **77%** |
| Fusion Core + Penetration Amp IV 3개 + Gemini(최강의 레이저) | 10% | 60% | 12% | **82%** |

그것이 대상의 실드에 하는 일입니다. 각 칸은 공격 중 **실드가 받는 몫 / 선체가 받는 몫**입니다.

| 방어 측(흡수율) | 증폭기 없음 | Fusion Core 단독(10%) | Fusion Core + Gemini(22%) | Fusion Core + 3 Penetration Amp IV(70%) | 최강의 레이저(82%) |
|---|---|---|---|---|---|
| Light Shield Core, 셀 없음(45%) | 45 / 55 | 35 / 65 | 23 / 77 | 0 / 100 | 0 / 100 |
| Heavy Shield Core, 셀 없음(55%) | 55 / 45 | 45 / 55 | 33 / 67 | 0 / 100 | 0 / 100 |
| Light Shield Core + Absorption Shield Cell IV(57%) | 57 / 43 | 47 / 53 | 35 / 65 | 0 / 100 | 0 / 100 |
| Heavy Shield Core + Capacity Shield Cell IV 3개(73%) | 73 / 27 | 63 / 37 | 51 / 49 | 3 / 97 | 0 / 100 |
| 기본으로 가장 좋은 실드(91%) | 91 / 9 | 81 / 19 | 69 / 31 | 21 / 79 | 9 / 91 |
| 가장 좋은 실드, 승천한 등급 대장간(최고 롤)과 시즌 상점 44레벨(109%) | 100 / 0 | 99 / 1 | 87 / 13 | 39 / 61 | 27 / 73 |
| 가장 좋은 실드, 승천한 등급 대장간(최고 롤)과 시즌 상점 최대치(114.7%) | 100 / 0 | 100 / 0 | 93 / 7 | 45 / 55 | 33 / 67 |
| 모든 외계인(85%) | 85 / 15 | 75 / 25 | 63 / 37 | 15 / 85 | 3 / 97 |

최강의 레이저는 가장 좋은 셀을 넣었든 넣지 않았든 모든 실드 코어를 비우며, Capacity 셀 3개를 넣은 Heavy Shield Core도 마찬가지입니다(선체가 공격 전체를 받습니다). 가장 좋은 실드는 공격의 9%를 지킵니다(버프가 있으면 27%). 로켓 단독으로는 실드를 비우지 못하지만(최대 35%), Lancet III나 Rivet III에 Stiletto를 더하면(60%) 비울 수 있습니다.

### Penetration Amp는 언제 슬롯을 쓸 만한가? {#when-is-a-penetration-amp-worth-a-slot}

**Penetration Amp는 흡수율에 맞서며, 흡수율이 높을수록 더 효과적입니다. 선체가 작은 함선을 상대로 약 108%(시즌 상점, 대장간, Rampart 구성)에서는 Penetration 구성이 가장 좋은 일반 구성보다 약 11배 빨리 처치하고, 기본으로 가장 좋은 실드(91%)를 상대로는 Penetration Amp 3개가 같은 티어의 Crit Amp 3개보다 약 43% 적은 시간이 듭니다. 외계인을 상대로는 Gemini를 쓰면 Phantasm이나 Goombah에서 약 11–15%를 얻지만(없으면 아무것도 얻지 못합니다), Seeker, Bulwark, Crystalys에서는 아무것도 얻지 못합니다.**

- **피해는 주지 않습니다.** Helios Beam에서 Penetration Amp IV 3개는 일제 사격당 피해 158(탄약 x1, 무작위와 치명타의 평균)를 내고, Damage Amp IV 3개는 342, Crit Amp IV 3개는 372로, 앞의 것은 절반에 못 미치고, 뒤의 것은 5분의 2를 조금 넘는 정도입니다. 되찾는 것은 실드의 몫이므로 실드에 비해 선체가 작고 흡수율이 높을 때 가장 보람이 있습니다. 큰 선체가 더 오래 버티는 Wraith나 Ironclad를 기본으로 가장 좋은 실드에서 상대하면 최대 32%를 얻고, 실드가 버프로 100%를 넘은 Ironclad는 여전히 평범한 Crit 구성으로 맞서는 것이 최선입니다.
- **외계인.** 그 실드는 공격의 85%(Deep Void의 생물은 95%)에서 내 관통을 뺀 몫을 받는데, 최강의 레이저(82%)를 맞으면 공격의 3%(Deep Void에서는 13%)만 받으므로 외계인에게도 통합니다. Gemini를 쓰면 Phantasm이나 Goombah에는 Penetration Amp가 최선의 구성에 들어갑니다(약 11–15%를 얻습니다). Gemini가 없으면 같은 티어의 Crit Amp 구성이 그 둘을 더 빨리 처치하며, Seeker, Bulwark, Crystalys는 Gemini가 있든 없든 Crit Amp 구성이 더 빨리 처치합니다.
- **비용.** Penetration Amp IV마다 Dark Matter Plate 4개(Dark Matter 20개)가 필요합니다. 티어 IV 증폭기는 모두 같으므로, 52개 슬롯을 모두 채우는 Wraith에는 플레이트 208개, Dark Matter 1,040개가 필요합니다.
