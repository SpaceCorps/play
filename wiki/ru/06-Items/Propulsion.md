<!-- wiki-i18n source: 9ead3d31bf4cc109 -->
<!-- wiki-i18n title: Двигательные системы -->
# Двигательные системы и скорость {#propulsion-speed}

Двигательные системы определяют скорость движения вашего корабля и его маневренность.

## За одну минуту {#in-one-minute}

- **Двигатели создают скорость, ускорители вставляются в них и добавляют к ней.** В двигатель входит от одного до трёх ускорителей (в Engine I — один, в Engine II — два, в Engine III и Engine IV — три), и в адаптивное ядро тоже (сколько именно, зависит от его ступени).
- **Два семейства по пять ступеней.** Impulse Thruster дают больше всего фиксированной скорости. Momentum Thruster дают меньше фиксированной скорости, но сильнее умножают скорость. В обоих семействах каждая ступень лучше предыдущей по обоим числам.
- **Что куда.** Как правило, ставьте Momentum в полный Engine III или IV (три ускорителя), а Impulse — в адаптивное ядро; в двигателях поменьше на ступенях I и II они близки, а начиная со ступени III Impulse впереди. Числа есть в [таблице ниже](#which-thruster-where). Самый быстрый двигатель — Engine IV с тремя Momentum Thruster V — даёт 63,3.
- **Где их взять.** Ступень I каждого семейства стоит 20 000 кредитов. Ступени II–V создаются в Сборочном цехе, каждая из предыдущей, а ускоритель никогда не меняет семейство.

<!-- item-tree:begin -->
<!-- Generated from server/Data/Seeds/{items,recipes}.json and Resources/Rockets.json by scripts/trees-wiki.sh: don't edit by hand. -->

## Дерево предметов {#item-tree}

То, что создаёт Сборочный цех, сначала требует своей технологии; наведите курсор на предмет, чтобы увидеть, сколько длится её исследование. Дерево технологий, топливо и буст: [Исследования](/wiki/03-Mechanics/Research.md).

```tree
Engine I | engine, shoddy | buy 20000 Credits | /wiki/06-Items/Propulsion.md#engines
Engine II | engine, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Engine I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#engines
Engine III | engine, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Engine II, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#engines
Engine IV | engine, eternal | craft 18000000 Credits, 180000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Engine III, 300 Ship Fragment, 56 Reinforced Hull Plate, 30 Power Core, 30 Dark Matter, 3 Lurker Fang, 6 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#engines
Impulse Thruster I | thruster, shoddy | buy 20000 Credits | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster I | thruster, shoddy | buy 20000 Credits | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster II | thruster, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Impulse Thruster I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster II | thruster, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Momentum Thruster I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster III | thruster, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Impulse Thruster II, 80 Ship Fragment, 4 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster III | thruster, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Momentum Thruster II, 80 Ship Fragment, 4 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster IV | thruster, epic | craft 4000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Impulse Thruster III, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster IV | thruster, epic | craft 4000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Momentum Thruster III, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster V | thruster, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Impulse Thruster IV, 200 Ship Fragment, 28 Reinforced Hull Plate, 16 Power Core, 15 Dark Matter, 2 Shade Mask, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster V | thruster, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Momentum Thruster IV, 200 Ship Fragment, 28 Reinforced Hull Plate, 16 Power Core, 15 Dark Matter, 2 Shade Mask, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#thrusters

Engine I => Engine II => Engine III => Engine IV
Impulse Thruster I => Impulse Thruster II => Impulse Thruster III => Impulse Thruster IV => Impulse Thruster V
Momentum Thruster I => Momentum Thruster II => Momentum Thruster III => Momentum Thruster IV => Momentum Thruster V
```
<!-- item-tree:end -->

## Двигатели {#engines}

Двигатели — основной источник тяги вашего корабля. Двигатель в **слоте способности** вместо этого даёт вам **Afterburner** из колонки «Особый эффект» — рывок скорости на пятнадцать секунд (дольше, если двигателей больше) — и сам тяги не добавляет (см. [Способности](/wiki/03-Mechanics/Abilities.md)).

| Название | Редкость | Базовая скорость | Бонус скорости, % | Бонус щита, % | Слоты | Особый эффект | Цена |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **Engine I** | Ветхий | +3,75 | +1,6% | -2% | 1 | Afterburner I | 20 000 кредитов |
| **Engine II** | Обычный | +7,5 | +2,4% | -8% | 2 | Afterburner II | Только крафт |
| **Engine III** | Редкий | +11,25 | +3,2% | -15% | 3 | Afterburner III | Только крафт |
| **Engine IV** | Вечный | +15 | +4% | -15% | 3 | Afterburner IV | Только крафт |

**Engine II** создаётся в [Сборочном цехе](/wiki/06-Items/Overview.md#upgrading-modules) из Engine I за 2 000 Thulium, 60 Ship Fragment, 1 Power Core и 4 Velkonite Reinforced Plate. **Engine III** создаётся там же из Engine II за 4 000 Thulium, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit и 4 Dark Matter Plate ([Dark Matter и Dark Matter Plate](/wiki/03-Mechanics/Dark-Matter.md)). Каждый сохраняет уровень зачарования и бонусы израсходованного двигателя ([Улучшение модулей](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Сначала снимите с корабля двигатель, который пойдёт в расход (и извлеките из него ускорители): двигатель, который установлен или в который вложены ускорители, не расходуется. **Engine IV** — предмет Void-Forged: Сборочный цех делает его из Engine III за Void Plate, Abyssal Core, Dark Matter, 180 000 Thulium и 18 000 000 кредитов ([рецепт](/wiki/06-Items/Overview.md#upgrading-modules)).

Бонус щита у двигателей записан в данных предметов, но игра его никогда не применяла: двигатели не ослабляют ваши щиты, а в карточках предметов его нет.

---

## Ускорители {#thrusters}

Ускорители вкладываются в двигатели или адаптивные ядра и увеличивают создаваемую ими скорость. Существует два семейства по пять ступеней: **Impulse Thruster** дают больше всего фиксированной скорости и немного умножают скорость двигателя, в котором стоят, **Momentum Thruster** — меньше фиксированной скорости, но умножают её сильнее. В обоих семействах каждая ступень лучше предыдущей — и по фиксированной скорости, и по множителю. Двигатель (или адаптивное ядро) с ускорителями создаёт **собственную базовую скорость плюс фиксированные прибавки к скорости от ускорителей, и всё это — умноженное на множители скорости ускорителей, перемноженные между собой** ([как считается скорость](/wiki/03-Mechanics/Speed.md)): Engine IV с тремя Momentum Thruster V создаёт (15 + 3 x 11,135) x 1,0935 x 1,0935 x 1,0935 = 63,3, с тремя Impulse Thruster V — (15 + 3 x 14,025) x 1,02975 x 1,02975 x 1,02975 = 62,3, а Adaptive Core II с двумя Impulse Thruster IV — (0 + 2 x 12,856) x 1,02603 x 1,02603 = 27,1 (24,8 с двумя Momentum Thruster IV).

| Название | Редкость | Фикс. бонус к скорости | Множитель скорости | Цена |
| :--- | :--- | :---: | :---: | :--- |
| **Impulse Thruster I** | Ветхий | +3,896 | 1,01488x | 20 000 кредитов |
| **Impulse Thruster II** | Обычный | +7,792 | 1,01859x | Только крафт |
| **Impulse Thruster III** | Редкий | +11,688 | 1,02231x | Только крафт |
| **Impulse Thruster IV** | Эпический | +12,856 | 1,02603x | Только крафт |
| **Impulse Thruster V** | Вечный | +14,025 | 1,02975x | Только крафт |
| **Momentum Thruster I** | Ветхий | +3,657 | 1,04315x | 20 000 кредитов |
| **Momentum Thruster II** | Обычный | +7,315 | 1,05035x | Только крафт |
| **Momentum Thruster III** | Редкий | +10,16 | 1,06473x | Только крафт |
| **Momentum Thruster IV** | Эпический | +10,647 | 1,07912x | Только крафт |
| **Momentum Thruster V** | Вечный | +11,135 | 1,0935x | Только крафт |

### Какой ускоритель куда {#which-thruster-where}

Impulse даёт больше фиксированной скорости, Momentum сильнее умножает, поэтому то, какое семейство быстрее, зависит от того, сколько скорости двигатель уже создаёт. Фиксированная скорость важнее всего там, где умножать почти нечего: в адаптивном ядре (у него нет собственной скорости) и в двигателе с одним или двумя ускорителями. Множитель важнее всего в полном Engine III или IV, где умножать есть что, и там Momentum выигрывает на всех ступенях. Скорость, которую каждое семейство создаёт с ускорителями ступени IV во всех слотах:

| Где стоят ускорители | С Impulse Thruster IV | С Momentum Thruster IV | Быстрее |
| :--- | :---: | :---: | :--- |
| Engine I, 1 ускоритель | 17,0 | 15,5 | Impulse |
| Engine II, 2 ускорителя | 35,0 | 33,5 | Impulse |
| Engine III, 1 ускоритель | 24,7 | 23,6 | Impulse |
| Engine III, 2 ускорителя | 38,9 | 37,9 | Impulse |
| Engine III, 3 ускорителя | 53,8 | 54,3 | Momentum |
| Adaptive Core II, 2 ускорителя | 27,1 | 24,8 | Impulse |

- **Низшие ступени.** Начиная со ступени III Impulse впереди везде, кроме полного Engine III или IV, — на 0,1–3,1. На ступенях I и II семейства отличаются не больше чем на пункт, если не считать полный Engine III или IV: Impulse впереди или вровень в Engine I и в Adaptive Core I или II, Momentum впереди или вровень в Engine III или IV с одним или двумя ускорителями, в Engine II с двумя и в Adaptive Core III. Исключение — полный Engine III или IV: там Momentum впереди на всех ступенях — на 0,2–2,2.
- **Самый быстрый двигатель.** Engine IV с тремя Momentum Thruster V: 63,3, немного больше, чем с одним Impulse и двумя Momentum Thruster V (63,2) или тремя Impulse (62,3).

Бонус к множителю скорости ускорителя из [Кузницы](/wiki/06-Items/Forge.md) увеличивает часть выше 1 (бонус +15% к 1,0935x даёт 1,1075x), а на множитель 1,04x и ниже Кузница бонус не выдаёт: на 1,01488x–1,02975x у Impulse Thruster он добавил бы меньше 0,005 (+15% к 1,02975x даёт 1,034x). Impulse Thruster несёт один бонус (фиксированную скорость), Momentum Thruster — два.

Ступень I каждого семейства продаётся за 20 000 кредитов. Ступени II–V создаются в [Сборочном цехе](/wiki/06-Items/Overview.md#upgrading-modules), каждая из ускорителя того же семейства ступенью ниже (Impulse Thruster II из Impulse Thruster I, III из II, IV из III) за Thulium, добычу с пришельцев и пластины: 4 Velkonite Reinforced Plate из вашего Skylab для ступени II или III и 4 Dark Matter Plate и Ancient Control Unit для ступени IV. Ускоритель никогда не меняет семейство: Impulse или Momentum вы выбираете, когда покупаете ступень I. Каждый из них сохраняет уровень зачарования и бонусы израсходованного ускорителя ([Улучшение модулей](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Ускорители не подходят для [слота способности](/wiki/03-Mechanics/Abilities.md): их место — внутри двигателей и адаптивных ядер. Ступень V — это Void-Forged: Сборочный цех делает её из ускорителя ступени IV того же семейства за Void Plate, Abyssal Core, Dark Matter, 90 000 Thulium и 9 000 000 кредитов.

### Как оторваться от пришельцев {#outrunning-aliens}

Пришельцы летают со скоростью 120 (Seeker), 160 (Phantasm), 175 (Bulwark), 180 (Goombah) и 230 (Crystalys). Ostirion (базовая скорость 260) с одним Engine II и двумя ускорителями летит со скоростью 282,4 с Impulse Thruster I, 290,8 со II, 299,3 с III, 302,0 с IV и 304,8 с V: любая ступень обгоняет Crystalys, даже Impulse Thruster I, который можно купить. Momentum Thruster на этом корабле летят в пределах трёх пунктов от этого (282,7 с Momentum Thruster I; затем 291,2, 298,5, 300,6 и 302,7 со II–V): любая ступень обоих семейств быстрее Crystalys, не менее чем на 52,4.
