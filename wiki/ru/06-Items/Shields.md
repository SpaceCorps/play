<!-- wiki-i18n source: ebe3cc8a0d83df4c -->
<!-- wiki-i18n title: Щиты -->
# Щиты и защита {#shields-defense}

Защитные модули дают ёмкость щита, поглощают урон и восстанавливают вашу защиту.

<!-- item-tree:begin -->
<!-- Generated from server/Data/Seeds/{items,recipes}.json and Resources/Rockets.json by scripts/trees-wiki.sh: don't edit by hand. -->

## Дерево предметов {#item-tree}

То, что создаёт Сборочный цех, сначала требует своей технологии; наведите курсор на предмет, чтобы увидеть, сколько длится её исследование. Дерево технологий, топливо и буст: [Исследования](/wiki/03-Mechanics/Research.md).

```tree
Light Shield Core | shield, shoddy | buy 20000 Credits | /wiki/06-Items/Shields.md#shield-cores
Basic Shield Core | shield, common | buy 2000 Thulium | /wiki/06-Items/Shields.md#shield-cores
Heavy Shield Core | shield, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Basic Shield Core, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cores
Void Aegis Core | shield, eternal | craft 18000000 Credits, 180000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Heavy Shield Core, 300 Ship Fragment, 84 Reinforced Hull Plate, 20 Power Core, 100 Cataclysite, 30 Dark Matter, 5 Revenant Ash, 6 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cores
Adaptive Core I | hybrid-generator, shoddy | buy 100000 Credits | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Adaptive Core II | hybrid-generator, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Adaptive Core I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Adaptive Core III | hybrid-generator, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Adaptive Core II, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Adaptive Core IV | hybrid-generator, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Adaptive Core III, 200 Ship Fragment, 42 Reinforced Hull Plate, 20 Power Core, 20 Dark Matter, 2 Shade Mask, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Absorption Shield Cell I | shield-cell, shoddy | buy 30000 Credits | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell I | shield-cell, shoddy | buy 30000 Credits | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell II | shield-cell, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Absorption Shield Cell I, 50 Ship Fragment, 8 Reinforced Hull Plate, 20 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell II | shield-cell, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Capacity Shield Cell I, 50 Ship Fragment, 8 Reinforced Hull Plate, 20 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell III | shield-cell, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Absorption Shield Cell II, 50 Ship Fragment, 10 Reinforced Hull Plate, 2 Power Core, 25 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell III | shield-cell, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Capacity Shield Cell II, 50 Ship Fragment, 10 Reinforced Hull Plate, 2 Power Core, 25 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell IV | shield-cell, epic | craft 5000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Absorption Shield Cell III, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell IV | shield-cell, epic | craft 5000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Capacity Shield Cell III, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell V | shield-cell, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Capacity Shield Cell IV, 150 Ship Fragment, 56 Reinforced Hull Plate, 12 Power Core, 80 Cataclysite, 20 Dark Matter, 4 Revenant Ash, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell V | shield-cell, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Absorption Shield Cell IV, 150 Ship Fragment, 56 Reinforced Hull Plate, 12 Power Core, 80 Cataclysite, 20 Dark Matter, 4 Revenant Ash, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cells

Light Shield Core -> Basic Shield Core => Heavy Shield Core => Void Aegis Core
Adaptive Core I => Adaptive Core II => Adaptive Core III => Adaptive Core IV
Absorption Shield Cell I => Absorption Shield Cell II => Absorption Shield Cell III => Absorption Shield Cell IV => Absorption Shield Cell V
Capacity Shield Cell I => Capacity Shield Cell II => Capacity Shield Cell III => Capacity Shield Cell IV => Capacity Shield Cell V
```
<!-- item-tree:end -->

## Щиты {#shield-cores}

Устанавливайте щиты, чтобы создавать активные защитные барьеры, в слоты генераторов вашего корабля или на ваших [дронах](/wiki/03-Mechanics/Drones.md) (слот дрона считается основным слотом). Учтите, что тяжёлые щиты снижают вашу скорость. Щит в **слоте способности** вместо этого даёт вам **Shield Surge** из колонки «Особый эффект» — восстановление щита в течение десяти секунд — и сам защиты не добавляет (см. [Способности](/wiki/03-Mechanics/Abilities.md)).

| Название | Редкость | Ёмкость | Восстановление | Поглощение | Щит, % | Скорость, % | Слоты ячеек | Особый эффект | Цена |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Light Shield Core** | Ветхий | 10 000 | 333/с | 45% | +5% | -1% | 1 | Shield Surge I | 20 000 кредитов |
| **Basic Shield Core** | Обычный | 15 000 | 500/с | 50% | +10% | -3% | 2 | Shield Surge II | 2 000 Thulium |
| **Heavy Shield Core** | Редкий | 25 000 | 833/с | 55% | +20% | -5% | 3 | Shield Surge III | Только крафт |
| **Void Aegis Core** | Вечный | 35 000 | 1 166/с | 60% | +30% | -5% | 3 | Shield Surge III | Только крафт |

**Heavy Shield Core** создаётся в [Сборочном цехе](/wiki/06-Items/Overview.md#upgrading-modules) из Basic Shield Core за 4 000 Thulium, 30 Cataclysite, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit и 4 Dark Matter Plate ([Dark Matter и Dark Matter Plate](/wiki/03-Mechanics/Dark-Matter.md)). Он сохраняет уровень зачарования и бонусы израсходованного щита ([Улучшение модулей](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Сначала снимите Basic Shield Core с корабля (и извлеките из него ячейки): щит, который установлен или в который вложены ячейки, не расходуется.

**Поглощение** — это доля каждого попадания, которую принимают ваши щиты; остальное получает корпус. Сам по себе щит даёт **от 45 до 55%**, а остальное добавляют его ячейки: лучший щит с лучшими ячейками (Heavy Shield Core с тремя ячейками Absorption Shield Cell IV) даёт **91%** — это максимум, который есть у корабля без дополнительных усилений. Сверх этого добавляют три постоянных бонуса: Shield Absorbance Boost из магазина сезона (+0,1 пункта за уровень, 100 уровней, по 25 очков вайпа каждый), бонусы поглощения из Кузницы и исследование группы «Пилот» Field Theory (+4, +7 или +10 пунктов). Источники очков вайпа (до 1 105 за вайп, они начинаются заново при каждом вайпе) покупают в первый вайп 44 из этих 100 уровней (+4,4 пункта), что вместе с полностью выкованным комплектом уровня «Вознесённый» даёт около **106%**, а с Field Theory III — около **116%**. Но значение не ограничено 100%: *пробитие щита* атакующего вычитается из него, поэтому всё, что у корабля выше 100%, — запас против пробития. См. [Механика щитов](/wiki/03-Mechanics/Shields.md#2-shield-absorbance-damage-split-).

---

## Гибридные генераторы (адаптивные ядра) {#hybrid-generators-adaptive-cores-}

Адаптивные ядра работают как гибридные генераторы, сочетая возможности щита и двигателя. В их слоты можно вкладывать и ускорители, и ячейки щита (по одному модулю на слот, любого из двух видов). Их бонусы щита и скорости учитываются так же, как у щита или двигателя (четыре лучших, умноженные на долю слота). У них нет поглощения: они не меняют поглощение вашего корабля, а ячейки в них добавляют только ёмкость и восстановление. Долю попадания принимают только щиты, поэтому для ячеек в адаптивном ядре на корабле нужен ещё и щит.

| Название | Редкость | Бонус щита, % | Бонус скорости, % | Слоты | Особый эффект | Цена |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **Adaptive Core I** | Ветхий | +4% | +1,29% | 1 | — | 100 000 кредитов |
| **Adaptive Core II** | Обычный | +6,4% | +2,14% | 2 | — | Только крафт |
| **Adaptive Core III** | Редкий | +8% | +2,57% | 3 | — | Только крафт |
| **Adaptive Core IV** | Вечный | +9,6% | +3% | 3 | — | Только крафт |

**Adaptive Core II** создаётся в [Сборочном цехе](/wiki/06-Items/Overview.md#upgrading-modules) из Adaptive Core I за 2 000 Thulium, 60 Ship Fragment, 1 Power Core и 4 Velkonite Reinforced Plate. **Adaptive Core III** создаётся там же из Adaptive Core II за 4 000 Thulium, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit и 4 Dark Matter Plate ([Dark Matter и Dark Matter Plate](/wiki/03-Mechanics/Dark-Matter.md)). Каждый сохраняет уровень зачарования и бонусы израсходованного ядра ([Улучшение модулей](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Сначала снимите с корабля ядро, которое пойдёт в расход (и извлеките из него ускорители и ячейки): ядро, которое установлено или в которое вложены модули, не расходуется. **Adaptive Core IV** — предмет Void-Forged: Сборочный цех делает его из Adaptive Core III за Void Plate, Abyssal Core, Dark Matter, 140 000 Thulium и 14 000 000 кредитов ([рецепт](/wiki/06-Items/Overview.md#upgrading-modules)).

---

## Ячейки щита {#shield-cells}

Ячейки щита вкладываются в щиты или адаптивные ядра (столько, сколько у ядра слотов), чтобы усилить это ядро. В щите они повышают и его поглощение — в пунктах, а с ним и долю каждого попадания, которую принимают ваши щиты. Существует два семейства по пять ступеней: ячейки **Capacity Shield Cell** дают больше всего щита и восстановления, ячейки **Absorption Shield Cell** — больше всего поглощения (на каждой ступени вдвое больше поглощения и вдвое меньше щита и восстановления, чем у Capacity той же ступени). Capacity помогает кораблю, у которого исход боя решает щит, Absorption — кораблю, у которого его решает корпус. Если все слоты ядра заполнены одинаковыми ячейками, то Light Shield Core (1 слот) даёт от 48 до 57%, Basic Shield Core (2 слота) — от 56 до 74%, а Heavy Shield Core (3 слота) — от 64 до 91%, от ячеек Capacity ступени I до ячеек Absorption ступени IV. Если снять ядро или израсходовать его как донора при объединении в [Кузнице](/wiki/06-Items/Forge.md), его ячейки возвращаются в инвентарь.

| Название | Редкость | Бонус к ёмкости | Бонус восстановления | Бонус к поглощению | Цена |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Capacity Shield Cell I** | Ветхий | +4 000 | +250/с | +3% | 30 000 кредитов |
| **Capacity Shield Cell II** | Обычный | +8 000 | +500/с | +4% | Только крафт |
| **Capacity Shield Cell III** | Редкий | +12 000 | +750/с | +5% | Только крафт |
| **Capacity Shield Cell IV** | Эпический | +16 000 | +1 000/с | +6% | Только крафт |
| **Capacity Shield Cell V** | Вечный | +20 000 | +1 250/с | +7% | Только крафт |
| **Absorption Shield Cell I** | Ветхий | +2 000 | +125/с | +6% | 30 000 кредитов |
| **Absorption Shield Cell II** | Обычный | +4 000 | +250/с | +8% | Только крафт |
| **Absorption Shield Cell III** | Редкий | +6 000 | +375/с | +10% | Только крафт |
| **Absorption Shield Cell IV** | Эпический | +8 000 | +500/с | +12% | Только крафт |
| **Absorption Shield Cell V** | Вечный | +10 000 | +625/с | +14% | Только крафт |

Ступень I каждого семейства продаётся за 30 000 кредитов. Ступени II–IV создаются в [Сборочном цехе](/wiki/06-Items/Overview.md#upgrading-modules), каждая из ячейки того же семейства ступенью ниже (Capacity Shield Cell II из Capacity Shield Cell I, III из II, IV из III) за Thulium, добычу с пришельцев и пластины: 4 Velkonite Reinforced Plate из вашего Skylab для ступени II или III и 4 Dark Matter Plate и Ancient Control Unit для ступени IV. Ячейка никогда не меняет семейство: Capacity или Absorption вы выбираете, когда покупаете ступень I. Новая ячейка сохраняет уровень зачарования и бонусы израсходованной ячейки ([Улучшение модулей](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Ячейки не подходят для [слота способности](/wiki/03-Mechanics/Abilities.md): их место — внутри щитов и адаптивных ядер.
