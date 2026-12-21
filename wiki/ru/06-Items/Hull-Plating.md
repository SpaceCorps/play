<!-- wiki-i18n source: f50f59f1a70ee092 -->
<!-- wiki-i18n title: Броня корпуса -->
# Броня корпуса {#hull-plating}

<!-- wiki-search: hull plate; hull plate slot; hull plate slots; plate slot; plate; armour; armor; hpl; броня; слот брони; пластина корпуса -->

Изучение роя Dormant показало прогресс в технологии брони. С этой технологией корабли могут улучшать свой корпус: **броня корпуса** — это броня, которая устанавливается в слот пластины корпуса корабля (или Abyssal Drone) и добавляет очки корпуса. Это не Hull Plating **Booster** со страницы [Бустеры](/wiki/06-Items/Boosters.md): тот — временный бонус.

![The Hull plates card of the Hangar: the slots researched hold Hull Plating, the others show a padlock](../../img/wiki-img/shots/hull-plates.jpg)

<!-- item-tree:begin -->
<!-- Generated from server/Data/Seeds/{items,recipes}.json and Resources/Rockets.json by scripts/trees-wiki.sh: don't edit by hand. -->

## Дерево предметов {#item-tree}

То, что создаёт Сборочный цех, сначала требует своей технологии; наведите курсор на предмет, чтобы увидеть, сколько длится её исследование. Дерево технологий, топливо и буст: [Исследования](/wiki/03-Mechanics/Research.md).

```tree
Hull Plating I | hull-plating, uncommon | buy 5000 Thulium | /wiki/06-Items/Hull-Plating.md#the-three-platings
Hull Plating II | hull-plating, rare | craft 2500 Thulium, 300 s | research 86400 s, 86400 science, 25 Dark Matter | 1 Hull Plating I, 150 Ship Fragment, 20 Reinforced Hull Plate, 6 Power Core, 5 Dark Matter Plate | /wiki/06-Items/Hull-Plating.md#the-three-platings
Hull Plating III | hull-plating, epic | craft 4000 Thulium, 600 s | research 172800 s, 172800 science, 40 Dark Matter | 1 Hull Plating II, 300 Ship Fragment, 40 Reinforced Hull Plate, 12 Power Core, 1 Ancient Control Unit, 8 Dark Matter Plate | /wiki/06-Items/Hull-Plating.md#the-three-platings
Hull Plating IV | hull-plating, eternal | craft 9000000 Credits, 90000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Hull Plating III, 400 Ship Fragment, 140 Reinforced Hull Plate, 30 Power Core, 20 Dark Matter, 2 Leviathan Scale, 5 Void Plate, 1 Abyssal Core | /wiki/06-Items/Hull-Plating.md#the-three-platings

Hull Plating I => Hull Plating II => Hull Plating III => Hull Plating IV
```
<!-- item-tree:end -->

## Три вида брони {#the-three-platings}

| Предмет | Добавляет к корпусу | Откуда берётся |
| :--- | ---: | :--- |
| **Hull Plating I** | 7 000 | Магазин, 5 000 Thulium |
| **Hull Plating II** | 14 000 | Сборочный цех, из Hull Plating I |
| **Hull Plating III** | 20 000 | Сборочный цех, из Hull Plating II |

Hull Plating I покупается. **II и III — улучшения**: Сборочный цех расходует одну броню ступенью ниже (свободную, из вашего инвентаря) и требует Thulium, материалы и **Dark Matter Plate** — 5 для II и 8 для III, тогда как последняя ступень любой другой детали снаряжения требует 4 и одну Ancient Control Unit. Каждой нужна сначала своя технология, в дереве Hull Plating на странице [Исследования](/wiki/03-Mechanics/Research.md#tree-hull-plating): 1 день и 25 Dark Matter для II, 2 дня и 40 для III, сверх технологии самой Dark Matter Plate. Дерево выше показывает цены, материалы и время.

[Кузница](/wiki/06-Items/Forge.md) принимает любую броню, а улучшение сохраняет уровень ковки и бонус израсходованной брони. У брони одна характеристика — корпус, поэтому она несёт один бонус, от +2% до +15% в зависимости от уровня: Hull Plating III уровня «Вознесённый» добавляет до 23 000. На [Аукционе](/wiki/03-Mechanics/Auction.md) можно выставить Hull Plating II и III, но никогда Hull Plating I — её продаёт магазин.

## Слоты брони {#hull-plate-slots}

Броня корпуса подходит только в **слоты брони** — отдельный вид слотов, который есть у каждого корабля, помимо слотов лазеров, генераторов, устройств, способностей и дронов (у Abyssal Drone он тоже есть, см. список ниже). Больше всего их у кораблей, производимых в Сборочном цехе: у четырёх из таблицы и у [Miyuki](/wiki/02-Ships/Miyuki.md), у которой их от 5 до 9, на один больше с каждым уровнем:

| Корабль | Слоты брони | Полный комплект Hull Plating III добавляет |
| :--- | ---: | ---: |
| **Paragon** | 5 | 100 000 |
| **Storm** | 8 | 160 000 |
| **Ironclad** | 15 | 300 000 |
| **Wraith** | 10 | 200 000 |

- **На созданном корабле сначала все закрыты.** Слот открывается, когда вы исследуете его в Skylab: по одной технологии на каждый слот, 1 час и 10 Dark Matter, по порядку, начиная с первого. В окне [Исследования](/wiki/03-Mechanics/Research.md#ship-technologies) слоты корабля показаны одной карточкой с точкой на каждый слот.
- **У четырёх кораблей Магазина их три, открытых с самого начала.** У Protos, Kitefin, Ostirion и Nomad по 3 слота брони, и исследовать ничего не нужно: они открыты с первого полёта. Полный комплект Hull Plating III добавляет каждому 60 000.
- **Вид корабля, а не один корабль.** Слоты, которые вы открыли для Paragon, открыты и на каждом варианте Paragon ([Варианты кораблей](/wiki/03-Mechanics/Ship-Designs.md)). Технология остаётся с вами навсегда: вайп её сохраняет.
- **Обе конфигурации делят их.** Броня принадлежит кораблю: смена конфигурации оставляет её на месте, и ангар показывает в обеих одну и ту же.
- **Любое сочетание.** В слот подходит любая броня корпуса, и две одинаковые — не проблема.
- **Дрон тоже может нести броню.** У [Abyssal Drone](/wiki/03-Mechanics/Drones.md#abyssal-drone) есть третий слот, помимо двух для лазера или щита, в который можно поставить только броню. Это не один из собственных слотов корабля: исследование не нужно, он работает на корабле, у которого своих слотов нет, а броня добавляет свой корпус кораблю, на котором установлен дрон.
- **Ваша доля корпуса сохраняется.** Установка или снятие брони сохраняет ту долю корпуса, что у вас есть, так что броня никогда не лечит и никогда не ранит вас.
- **Как и любое снаряжение**, броню устанавливают и снимают в ангаре или в его окне из безопасной зоны, но никогда в открытом космосе. Слот, который вы не исследовали, броню не принимает.

В ангаре слоты показывает карточка **Броня корпуса**. В открытый слот броню кладут перетаскиванием, как в любой слот; закрытый показывает замок, а щелчок открывает исследования Skylab. Плитка рядом с остальными характеристиками складывает то, что дают установленные плиты.

## Как складывается корпус {#how-the-hull-adds-up}

Броня добавляет свой корпус к собственному корпусу корабля, и ангар вместе с окном корабля показывают большее число. Корпус корабля плюс его броня проходит затем через те же множители, что и всегда: [Hull Plating Booster](/wiki/06-Items/Boosters.md) и [построение дронов](/wiki/03-Mechanics/Formations.md), которое вы носите. Вариант, меняющий корпус (у BUCKY его на 25% больше), меняет собственный корпус корабля, а броня прибавляется сверху. Броня в слоте Abyssal Drone добавляет свой корпус так же, сверх собственной брони корабля.

## Hull Plating или Hull Plating Booster? {#hull-plating-or-booster}

Два предмета делят одно имя. **Броня корпуса** (эта страница) — защита: плита, которая стоит в слоте брони корабля и добавляет свой корпус, пока установлена. **Hull Plating Booster** — временный бонус со страницы [Бустеры](/wiki/06-Items/Boosters.md): +10% к максимальным очкам корпуса на 10 часов на любом корабле, которым вы управляете, и устанавливать его никуда не нужно. Они складываются: сначала идёт броня, а 10% бустера берутся от суммы.
