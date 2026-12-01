<!-- wiki-i18n source: bc2ee37a4b3a8b2f -->
<!-- wiki-i18n title: Dormant Swamp -->
# Dormant Swamp

<!-- wiki-search: swamp; dormant swamp; base; turret; turrets; nike turret; laser turret; inert mass; unwakened; the unwakened; slumbering void; void; dormant lance; ds-4; болото; турель; турели; орудие; орудия -->

Давным-давно в середине галактики жила развитая цивилизация. Она строила из фиолетово-чёрного кристалла со светящимися лиловыми прожилками и по неизвестной причине рухнула. **Dormant Swamp** — её форпост, в левом верхнем углу `DS-4`. С 11-го дня сезона он оживает: орудия в центре стреляют по каждому кораблю, который они видят, его охраняют **Inert Mass**, а в самой середине спит **Unwakened**. В маскировке можно долететь до Unwakened. С тех пор как открылся [Deep Void](/wiki/03-Mechanics/Deep-Void.md), орудия и Unwakened можно уничтожить, а первое за сезон убийство Unwakened в каждом мире открывает Threshold этого мира. В саму базу войти нельзя, взять её на абордаж тоже, и торговать с ней нельзя.

Болото — ещё и место, где с 11-го дня появляется [Рой Dormant](/wiki/05-Swarms/Dormant-Swarm.md), а вокруг него патрулируют **Slumbering Void**. Те же Void волнами приходят к [гигантским экскаваторам](/wiki/03-Mechanics/Giant-Excavator.md#the-slumbering-voids). Секторы описаны в [Опасные секторы](/wiki/01-General/Danger-Sectors.md).

![Flying in towards the Dormant Swamp: the amber notice ring and, inside it, the red ring of the zone the guns reach](../../img/wiki-img/shots/swamp-rings.jpg)

## Кратко {#at-a-glance}

<!-- swamp-glance:begin -->
<!-- Generated from server/Resources/Excavator.json and DormantSwamp.json (and Rockets.json, Values/ranking-config.json) by scripts/dormant-wiki.sh: don't edit by hand. -->

- **Где**: Левый верхний угол `DS-4`: середина в точке 5 000 / 5 000
- **Появляется**: С 11-го дня сезона и до вайпа
- **Зона**: 4 300 ед. вокруг середины: дальше всего достают орудия
- **Предупреждение**: Корабль, пересёкший кольцо в 4 800 ед. от середины, получает системную строку
- **Маскировка**: Ни одно орудие никогда не видит корабль в маскировке или в окне EMP
- **Пришельцы**: Inert Mass: 5, они держатся в пределах 2 400 ед. от середины. Unwakened спит в середине. Slumbering Void: 2, они патрулируют на расстоянии от 4 600 до 6 500 ед. от середины.
- **Рой Dormant**: Он появляется в точке 9 417 / 6 606, в 4 700 ед. от середины и за пределами зоны
- **Скалы**: Астероидов нет ближе 4 900 ед. к середине

<!-- swamp-glance:end -->

## Орудия {#the-guns}

Турели болота стреляют по **ближайшему кораблю, который они видят**, в пределах своей дальности и ни по какому другому: зона — это круг, до которого достаёт самая дальнобойная из них. Это не корабли, но с открытием Deep Void у каждой турели есть очки прочности: щёлкните по турели, чтобы стрелять в неё из лазеров, а ракета, разорвавшаяся рядом, тоже её повреждает. Полоса прочности турели видна, только пока вы выбрали её целью, как и у пришельца. Уничтоженная турель взрывается, как пришелец, и исчезает с карты, пока Unwakened не вернётся. Их выстрелы настоящие, а мир масштабирует их урон так же, как оружие любого пришельца.

<!-- swamp-guns:begin -->
<!-- Generated from server/Resources/Excavator.json and DormantSwamp.json (and Rockets.json, Values/ranking-config.json) by scripts/dormant-wiki.sh: don't edit by hand. -->

Урон выстрела в каждом мире:

| Орудие | Место | Стреляет каждые | Дальность (ед.) | Alpha | Beta | Gamma |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| Турель [N.I.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | 5 000 / 4 400 | 2 с | 3 640 | 75 000 | 112 500 | 150 000 |
| Турель [N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | 5 000 / 4 400 | 5 с | 1 080 | 50 000 | 75 000 | 100 000 |
| Лазерная турель × 2 | 3 600 / 5 200; 6 400 / 5 200 | 1 с | 2 500 | 45 000–55 000 | 67 500–82 500 | 90 000–110 000 |

- Ракета запускается с 82% дальности, которую та же ракета имеет в руках пилота, чтобы долететь; лазерная турель стреляет раз в секунду, а её урон выбирается случайно в указанном диапазоне.
- Пробитие щита у N.I.K.E. — 35%, оно вычитается из поглощения щита.
- Ракета N.I.K.E. турели быстрее ракеты пилота на 25% и летит дальше в 2×: 1 250 ед. в секунду, 8 910 ед. всего, поэтому корабль, который уходит от неё, преследуется очень далеко.
- N.U.K.E. взрывается в радиусе 1 013 ед., сильнее всего в середине.
- Ракета N.U.K.E. турели быстрее ракеты пилота на 25% и летит дальше в 2×: 375 ед. в секунду, 2 640 ед. всего, поэтому корабль, который уходит от неё, преследуется очень далеко.

<!-- swamp-guns:end -->

- **Из-за пределов зоны никто не стреляет,** а внутри корабль уничтожается за секунды: чем ближе он к центру, тем больше орудий подключается, и даже Wraith с лучшими щитами не выдержит. Но ракета, уже находящаяся в воздухе, летит дальше, а ракеты турели летят быстрее и дальше ракет пилота: просто бежать от такой по прямой бесполезно.
- **Маскировка пропускает внутрь.** Ни одна турель никогда не видит корабль в маскировке или в окне EMP, на любом расстоянии. Взрыв, нацеленный на видимый корабль и разорвавшийся рядом с кораблём в маскировке, всё равно его повреждает и снимает его маскировку.
- **Они стреляют только по пилотам,** никогда по пришельцам, пилотам корпораций или рою, а защита корабля, только что вернувшегося после уничтожения, действует и против них.
- **Кольцо предупреждения.** Корабль, пересёкший кольцо за пределами зоны, получает системную строку: турели стреляют по каждому кораблю, который видят, а в центре что-то спит. Снова его предупредят, только когда он выйдет из кольца и вернётся.
- **Выбраться.** Если вас там уничтожат, вернуться на месте нельзя (Опасный сектор предлагает только базу и ближайший портал), а если вы войдёте в игру внутри зоны, вас поместят снаружи. Курс, выбранный щелчком, огибает зону, а всплывающее сообщение предупреждает, если выбранное место внутри.

## Пришельцы {#the-aliens}

Здесь живут три пришельца утраченной цивилизации, у каждого свои числа. Им платят, как боссу роя: **по нанесённому урону**, каждому пилоту, нанёсшему не меньше доли, указанной в [Рои](/wiki/05-Swarms/Swarms.md#the-rules-of-every-swarm), а контейнер достаётся пилоту, нанёсшему больше всех урона. Их убийства прибавляются к вашим очкам PvE-звания, как убийства кораблей роя, пропорционально награде ([Звания](/wiki/03-Mechanics/Ranks.md#how-you-earn-pve-points)). Щит каждого поглощает {{guide:vitals.absorbance@Slumbering Void;Inert Mass;The Unwakened}} каждого попадания, пока держится ([Щиты](/wiki/03-Mechanics/Shields.md)).

- **Slumbering Void.** Стремительный охотник, самый быстрый пришелец в игре (быстрее, чем Storm с Afterburner III). Некоторые всегда патрулируют окрестности болота, а другие приходят волнами к экскаваторам. Он агрессивен, охотится на ближайшего пилота, которого видит, и никогда не видит корабль в маскировке.
- **Inert Mass.** Мёртвая громада с лиловыми трещинами размером с небольшую станцию. Они держатся на определённом расстоянии от середины болота и пока его не покидают. Она стреляет **Dormant Lance**: управляемыми ракетами огромной дальности, которые преследуют корабль, пока он не уйдёт в маскировку, не откроет окно EMP, не войдёт в безопасное кольцо, не прыгнет или не погибнет. Она быстрее любого корабля, поэтому помогают только эти разрывы. Астероид на пути Dormant Lance останавливает её, а Lance повреждает этот астероид своим уроном (за это никому не платят); поэтому скала защищает от Inert Mass лишь на несколько попаданий.
- **Unwakened.** Монолит, спящий в середине болота, самая большая вещь на любой карте, настолько медленный, что никогда не догонит корабль. Каждый корабль в его ауре горит, **в маскировке или нет**, и он **отвечает огнём**: пилот, который стрелял в него или в одно из его орудий, получает по одному лазерному залпу в секунду (каждый выпадает случайно от 80 до 100 % его залпа: Alpha {{guide:vitals.dps@The Unwakened}}, Beta {{guide:vitals.dps*1.5@The Unwakened}}, Gamma {{guide:vitals.dps*2@The Unwakened}}), пока находится в пределах {{guide:vitals.aggro@The Unwakened}} единиц, и до десяти секунд после своего последнего выстрела. Ни в кого другого он не стреляет и никогда не стреляет в корабль в маскировке. С открытием [Deep Void](/wiki/03-Mechanics/Deep-Void.md) его можно уничтожить: он платит по нанесённому урону, возвращается примерно через день после гибели, а первое убийство в сезоне открывает Threshold своего мира. **Радиационная техника** пилота снижает этот ожог до 0,40 от него на 100-м уровне.

<!-- swamp-members:begin -->
<!-- Generated from server/Resources/Excavator.json and DormantSwamp.json (and Rockets.json, Values/ranking-config.json) by scripts/dormant-wiki.sh: don't edit by hand. -->

### Slumbering Void

Slumbering Void: 2, они патрулируют на расстоянии от 4 600 до 6 500 ед. от середины болота; уничтоженный возвращается через {{guide:vitals.respawn@Slumbering Void}}. Волны экскаватора приводят ещё таких же пришельцев.

| | Alpha | Beta | Gamma |
| :--- | ---: | ---: | ---: |
| Корпус | {{guide:vitals.hull@Slumbering Void}} | {{guide:vitals.hull*1.5@Slumbering Void}} | {{guide:vitals.hull*2@Slumbering Void}} |
| Щит | {{guide:vitals.shield@Slumbering Void}} | {{guide:vitals.shield*1.5@Slumbering Void}} | {{guide:vitals.shield*2@Slumbering Void}} |
| Поглощение щита | {{guide:vitals.absorbance@Slumbering Void}} | {{guide:vitals.absorbance@Slumbering Void}} | {{guide:vitals.absorbance@Slumbering Void}} |
| Урон лазеров (залп в секунду) | {{guide:vitals.dps@Slumbering Void}} | {{guide:vitals.dps*1.5@Slumbering Void}} | {{guide:vitals.dps*2@Slumbering Void}} |
| Скорость | {{guide:vitals.speed@Slumbering Void}} | {{guide:vitals.speed@Slumbering Void}} | {{guide:vitals.speed@Slumbering Void}} |
| Дальность лазеров | 800 | 800 | 800 |
| Радиус агрессии | {{guide:vitals.aggro@Slumbering Void}} | {{guide:vitals.aggro@Slumbering Void}} | {{guide:vitals.aggro@Slumbering Void}} |
| Кредиты | {{guide:spoils.pay.credits@Slumbering Void}} | {{guide:spoils.pay.credits*2@Slumbering Void}} | {{guide:spoils.pay.credits*3@Slumbering Void}} |
| Thulium | {{guide:spoils.pay.thulium@Slumbering Void}} | {{guide:spoils.pay.thulium*2@Slumbering Void}} | {{guide:spoils.pay.thulium*3@Slumbering Void}} |
| Опыт (XP) | {{guide:spoils.pay.experience@Slumbering Void}} | {{guide:spoils.pay.experience*2@Slumbering Void}} | {{guide:spoils.pay.experience*3@Slumbering Void}} |
| Честь | {{guide:spoils.pay.honor@Slumbering Void}} | {{guide:spoils.pay.honor*2@Slumbering Void}} | {{guide:spoils.pay.honor*3@Slumbering Void}} |
| Очки PvE за убийство | 10 | 10 | 10 |

**Добыча**: один контейнер, для пилота, нанёсшего больше всех урона.

| Предмет |
| :--- |
| {{guide:spoils.box@Slumbering Void}} |

### Inert Mass

Inert Mass: 5, они стоят в пределах 2 400 ед. от середины; уничтоженная возвращается через {{guide:vitals.respawn@Inert Mass}}. Каждые 6 с выпускает управляемую [Dormant Lance](/wiki/06-Items/Rockets.md#the-craft-only-rockets) по ближайшему видимому кораблю: скорость 750, дальность полёта 5 250 ед., пробивание 40%.

| | Alpha | Beta | Gamma |
| :--- | ---: | ---: | ---: |
| Корпус | {{guide:vitals.hull@Inert Mass}} | {{guide:vitals.hull*1.5@Inert Mass}} | {{guide:vitals.hull*2@Inert Mass}} |
| Щит | {{guide:vitals.shield@Inert Mass}} | {{guide:vitals.shield*1.5@Inert Mass}} | {{guide:vitals.shield*2@Inert Mass}} |
| Поглощение щита | {{guide:vitals.absorbance@Inert Mass}} | {{guide:vitals.absorbance@Inert Mass}} | {{guide:vitals.absorbance@Inert Mass}} |
| Урон одной Dormant Lance | {{guide:behaviour.ability:rocket.damageMin@Inert Mass}}–{{guide:behaviour.ability:rocket.damage@Inert Mass}} | {{guide:behaviour.ability:rocket.damageMin*1.5@Inert Mass}}–{{guide:behaviour.ability:rocket.damage*1.5@Inert Mass}} | {{guide:behaviour.ability:rocket.damageMin*2@Inert Mass}}–{{guide:behaviour.ability:rocket.damage*2@Inert Mass}} |
| Скорость | {{guide:vitals.speed@Inert Mass}} | {{guide:vitals.speed@Inert Mass}} | {{guide:vitals.speed@Inert Mass}} |
| Дальность ракет | 5 000 | 5 000 | 5 000 |
| Радиус агрессии | {{guide:vitals.aggro@Inert Mass}} | {{guide:vitals.aggro@Inert Mass}} | {{guide:vitals.aggro@Inert Mass}} |
| Кредиты | {{guide:spoils.pay.credits@Inert Mass}} | {{guide:spoils.pay.credits*2@Inert Mass}} | {{guide:spoils.pay.credits*3@Inert Mass}} |
| Thulium | {{guide:spoils.pay.thulium@Inert Mass}} | {{guide:spoils.pay.thulium*2@Inert Mass}} | {{guide:spoils.pay.thulium*3@Inert Mass}} |
| Опыт (XP) | {{guide:spoils.pay.experience@Inert Mass}} | {{guide:spoils.pay.experience*2@Inert Mass}} | {{guide:spoils.pay.experience*3@Inert Mass}} |
| Честь | {{guide:spoils.pay.honor@Inert Mass}} | {{guide:spoils.pay.honor*2@Inert Mass}} | {{guide:spoils.pay.honor*3@Inert Mass}} |
| Очки PvE за убийство | 15 | 15 | 15 |

**Добыча**: один контейнер, для пилота, нанёсшего больше всех урона.

| Предмет |
| :--- |
| {{guide:spoils.box@Inert Mass}} |

### The Unwakened

Он один, в середине болота и больше нигде; после уничтожения возвращается через {{guide:vitals.respawn@The Unwakened}}. С открытием Deep Void его можно уничтожить, и, как и другие пришельцы здесь, он платит по нанесённому урону.

| | Alpha | Beta | Gamma |
| :--- | ---: | ---: | ---: |
| Корпус | {{guide:vitals.hull@The Unwakened}} | {{guide:vitals.hull*1.5@The Unwakened}} | {{guide:vitals.hull*2@The Unwakened}} |
| Щит | {{guide:vitals.shield@The Unwakened}} | {{guide:vitals.shield*1.5@The Unwakened}} | {{guide:vitals.shield*2@The Unwakened}} |
| Поглощение щита | {{guide:vitals.absorbance@The Unwakened}} | {{guide:vitals.absorbance@The Unwakened}} | {{guide:vitals.absorbance@The Unwakened}} |
| Урон ауры в секунду каждому кораблю внутри | {{guide:behaviour.ability:aura.damagePerSecond@The Unwakened}} | {{guide:behaviour.ability:aura.damagePerSecond*1.5@The Unwakened}} | {{guide:behaviour.ability:aura.damagePerSecond*2@The Unwakened}} |
| Радиус ауры | 700 | 700 | 700 |
| Скорость | {{guide:vitals.speed@The Unwakened}} | {{guide:vitals.speed@The Unwakened}} | {{guide:vitals.speed@The Unwakened}} |
| Радиус агрессии | {{guide:vitals.aggro@The Unwakened}} | {{guide:vitals.aggro@The Unwakened}} | {{guide:vitals.aggro@The Unwakened}} |
| Кредиты | {{guide:spoils.pay.credits@The Unwakened}} | {{guide:spoils.pay.credits*2@The Unwakened}} | {{guide:spoils.pay.credits*3@The Unwakened}} |
| Thulium | {{guide:spoils.pay.thulium@The Unwakened}} | {{guide:spoils.pay.thulium*2@The Unwakened}} | {{guide:spoils.pay.thulium*3@The Unwakened}} |
| Опыт (XP) | {{guide:spoils.pay.experience@The Unwakened}} | {{guide:spoils.pay.experience*2@The Unwakened}} | {{guide:spoils.pay.experience*3@The Unwakened}} |
| Честь | {{guide:spoils.pay.honor@The Unwakened}} | {{guide:spoils.pay.honor*2@The Unwakened}} | {{guide:spoils.pay.honor*3@The Unwakened}} |
| Очки PvE за убийство | 112 | 112 | 112 |

**Добыча**: один контейнер, для пилота, нанёсшего больше всех урона.

| Предмет |
| :--- |
| {{guide:spoils.box@The Unwakened}} |

<!-- swamp-members:end -->

## С открытием Deep Void {#with-the-deep-void}

Что Deep Void изменил здесь, коротко:

- **Unwakened можно уничтожить.** Он больше не неуязвим: как и другие пришельцы здесь, он платит по нанесённому урону и возвращается примерно через день после гибели. Он отвечает огнём пилоту, который стреляет в него или в одно из его орудий.
- **Орудия можно уничтожить.** У каждого из трёх орудий (ракетной турели, которая стреляет и N.I.K.E., и N.U.K.E., и двух лазерных турелей) теперь есть очки прочности, и лазеры и ракеты их повреждают. Полоса прочности орудия видна, только пока вы выбрали его целью; уничтоженное орудие взрывается и не действует, пока Unwakened не вернётся.
- **Первое убийство открывает Threshold.** В каждом мире первое за сезон убийство Unwakened открывает Threshold этого мира в противоположном углу `DS-4`, где начинается [Deep Void](/wiki/03-Mechanics/Deep-Void.md).

## Что здесь делать {#what-to-do-here}

- **Первое убийство открывает путь.** Первое за сезон убийство Unwakened открывает Threshold его мира, а с ним и путь в [Deep Void](/wiki/03-Mechanics/Deep-Void.md); внутри зоны орудия уничтожают корабль за секунды. Вне зоны патрульные Void в кольце вокруг зоны — первая линия болота и место, где группа может сражаться без орудий.
- **Против Void используйте пробивание.** Большой щит Void поглощает {{guide:vitals.absorbance@Slumbering Void;Inert Mass;The Unwakened}} попадания и почти не важен: корпус за ним мал. Чем больше пробивание щита у ваших лазеров, тем скорее он падёт ([Лазеры и боеприпасы](/wiki/06-Items/Lasers.md)).
- **Держитесь подальше от Lance.** Inert Mass видит далеко, а от Lance не убежать: разорвите захват маскировкой, EMP, безопасным кольцом или прыжком, либо уйдите из зоны досягаемости. Mass — долгий бой даже для большой группы сильнейших кораблей.
- **Рой Dormant** теперь появляется сразу за зоной, так что группа может ждать его без орудий. См. [Рой Dormant](/wiki/05-Swarms/Dormant-Swarm.md).

## Что ещё почитать {#where-to-read-more}

- [Опасные секторы](/wiki/01-General/Danger-Sectors.md): что изменилось на 11-й день.
- [Гигантский экскаватор](/wiki/03-Mechanics/Giant-Excavator.md): волны Slumbering Void и то, что они охраняют.
- [Рои](/wiki/05-Swarms/Swarms.md) и [Рой Dormant](/wiki/05-Swarms/Dormant-Swarm.md): как платит убийство босса.
- [Ракеты](/wiki/06-Items/Rockets.md#the-craft-only-rockets): N.I.K.E. и N.U.K.E., которые стреляет турель.
- [Чёрная дыра](/wiki/03-Mechanics/Black-Hole.md): другая опасность `DS-4`.
- [Груз](/wiki/03-Mechanics/Cargo.md): контейнеры, которые роняют пришельцы.
