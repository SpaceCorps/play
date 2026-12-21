<!-- wiki-i18n source: 333893c071e1675e -->
<!-- wiki-i18n title: Исследования -->
# Исследования {#research}

**Исследовательский центр** — лаборатория вашего [Skylab](/wiki/03-Mechanics/Skylab.md). Вы подаёте в него ресурсы, он превращает их в **науку**, а наука исследует **технологии**. Любое создание в [Сборочном цехе](/wiki/06-Items/Overview.md#upgrading-modules) сначала требует своей технологии: корабль, лазер, ускоритель или CPU нельзя создать, пока они не исследованы.

На этой странице собраны полное дерево технологий с временем каждой, наука, которую даёт каждый ресурс, буст Thulium, правило для Dark Matter и новые CPU. Числа читаются из данных самой игры, поэтому всегда совпадают с игровыми. Чтобы увидеть, что нужно предмету в целом (сначала технология, которую нужно изучить, со временем и технологиями, которые ей нужны, затем материалы и крафт), откройте предмет в [Книге рецептов](/wiki/01-General/Recipe-Book.md).

![The Research view with a technology that needs Dark Matter picked: its Dark Matter row, the Add and Take back buttons, where Dark Matter comes from and the Wiki button](../../img/wiki-img/shots/research-dark-matter.jpg)
![The Research view filtered to the Defence tree: the shield and hull formations, each a technology with its Dark Matter](../../img/wiki-img/shots/research-formations.jpg)
![The Research view of the Skylab with the pointer on Impulse Thruster III: its kind and tier, what it does, its numbers, the four tiers of its family and what Assembly asks to craft it](../../img/wiki-img/shots/research-hover.jpg)
![The Research view with technologies queued behind the running one: the Dark Matter all of them need, what the Research Centre holds and the Add button that gives the rest](../../img/wiki-img/shots/research-queue.jpg)

## Исследовательский центр {#the-research-centre}

<!-- research-centre:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

- **Открывается с ядра 10-го уровня.** Исследовательский центр — модуль вашего [Skylab](/wiki/03-Mechanics/Skylab.md), он строится как остальные: 25 Ship Fragment из инвентаря (корабль должен стоять на посадке), 25 000 кредитов и 500 Thulium. Его экран — вид **Исследования** на странице Skylab.
- **Уровни с 1-го по 10-й.** Более высокий уровень даёт бак побольше и потребляет больше энергии. Исследование он не ускоряет: технология занимает одно и то же время на любом уровне.
- **Бак.** Центр хранит науку в баке, который на 1-м уровне вмещает 12 ч исследования, а с каждым уровнем — на 25% больше (см. таблицу ниже).
- **От топлива к науке.** Поданный ресурс сразу становится наукой, как показывает таблица топлива. Исследование сжигает науку: 1 за каждую секунду своего времени; при пустом баке оно ждёт и продолжается, когда вы снова подадите ресурсы в центр.
- **Первый час бесплатно.** Новый центр начинает с 3 600 науки в баке, это 1 ч исследования.
- **По одному.** Центр исследует только одну технологию за раз, но кнопкой «В очередь» за ней можно выстроить ещё до 5. Каждая начнётся сама в тот момент, когда закончится предыдущая, даже если вас нет. За постановку в очередь ничего не платится: технология забирает Dark Matter при старте, а технологию из очереди можно убрать бесплатно. Порядок ожидающих можно менять стрелками в их строках на карточке очереди: в начало, на одну позицию выше, на одну позицию ниже. Идущее исследование никогда не сдвигается, а порядок, при котором технология окажется раньше той, что ей нужна, отклоняется.
- **Пока вас нет.** Исследование идёт по часам сервера, поэтому продолжается после выхода из игры, пока не завершится или не опустеет бак. Нехватка энергии и улучшение центра его не останавливают.
- **Энергия.** Центр потребляет 25 на 1-м уровне и на 15% больше с каждым уровнем и не отключается.
- **Вайп сохраняет всё:** ваши технологии, науку в баке, вложенную Dark Matter, идущее исследование и буст.
- **Что у вас есть, то ваше.** Когда исследования появились в игре, каждый пилот получил технологию каждого предмета, который у него уже был, и технологии, нужные для них. Предмет, который попадёт к вам позже (подарок, код, награда), свою технологию не открывает, за одним исключением: Engine II, Engine III, Adaptive Core II или Adaptive Core III, которые вам дали код, задание, приглашение или администратор, сразу открывают свою технологию и нужные для неё.
- **Ниже 10-го уровня ядра** исследовать нельзя, так что в Сборочном цехе пока ничего нового не создать. Миссии станции помогут поднять ядро.

<!-- research-centre:end -->

**Schematics.** [Schematics](/wiki/06-Items/Special-Items.md#schematics) убирают 24 часа из идущего исследования: если осталось не более 24 часов, оно завершается мгновенно, а более длинное теряет 24 часа и продолжается (220 из 248 технологий занимают не более 24 часов, так что один Schematics завершает их с самого начала; остальным 28 нужно от 2 до 10). То, что стоило исследование, было оплачено в начале и не возвращается, наука, которую сожгло бы пропущенное время, остаётся в вашем баке, а когда исследование завершено, следующая технология из вашей очереди начинается сразу.

**Лазерные усилители и последняя ступень.** Damage, Crit и Penetration Amp ступеней II–IV исследуются, как и всё остальное, что создаётся. Пилоты, у которых к выходу линеек усилителей были усилители или они стояли в очереди, получили технологию каждого из них и технологии ступеней ниже. Тринадцати технологиям нужна технология из другого дерева — пластины Dark Matter Plate, из дерева «Ресурсы», потому что последняя ступень каждой цепочки улучшений требует четыре пластины и одну Ancient Control Unit: Damage, Crit и Penetration Amp ступени IV, Absorption и Capacity Shield Cell ступени IV, Impulse и Momentum Thruster ступени IV, Heavy Shield Core, Engine III, Adaptive Core III, Helios Beam, Extra Slots CPU III и Base CPU II. Пилот, который изучил одну из них раньше, сохраняет её, но чтобы делать нужные ей пластины, ему нужна технология пластины. Дерево ниже не рисует для неё стрелку, но таблица её перечисляет, а карточка в игре называет ([Dark Matter и Dark Matter Plate](/wiki/03-Mechanics/Dark-Matter.md)).

На экране **Исследования** вашего Skylab технология говорит больше, чем блок в деревьях ниже. Наведите курсор на технологию, и откроется карточка с временем исследования и сжигаемой наукой, а под ними — чем предмет **является и что делает**: его вид и уровень в семействе (например, третий из четырёх Impulse Thruster), описание, его показатели в том виде, как их показывают Ангар и магазин (урон, шанс крита и дальность лазера, ёмкость, восстановление и поглощение щита, бонус к скорости и множитель ускорителя, урон, радиус взрыва и дальность ракеты, что даёт построение дронов и чего оно вам стоит), небольшая таблица уровней его семейства и то, что Сборочный цех потом потребует для создания: время, кредиты и Thulium, а также материалы. Так вы видите, что даёт уровень, ещё до его исследования. Щёлкните по технологии, чтобы выбрать её: карточка рядом с деревом показывает то же самое целиком, под кнопкой **Начать исследование**. Пока идёт исследование, вместо кнопки запуска стоит **В очередь**: поставленная в очередь технология показывает свой порядковый номер на дереве, а карточка очереди под текущим исследованием перечисляет их все, у каждой есть крестик, чтобы убрать её. Если следующая не может начаться (нужной ей Dark Matter нет в Центре или бак пуст), очередь ждёт и сообщает причину, пока вы не устраните её и не нажмёте **Запустить очередь**.

### Бак на каждом уровне {#the-tank-at-every-level}

<!-- research-tank:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| Уровень | Бак (наука) | Вмещает исследования на | … с бустом | Энергия |
| :--- | ---: | ---: | ---: | ---: |
| 1 | 43 200 | 12 ч | 6 ч | 25 |
| 2 | 54 000 | 15 ч | 7,5 ч | 28,7 |
| 3 | 67 500 | 18,8 ч | 9,4 ч | 33,1 |
| 4 | 84 375 | 23,4 ч | 11,7 ч | 38 |
| 5 | 105 469 | 29,3 ч | 14,6 ч | 43,7 |
| 6 | 131 836 | 36,6 ч | 18,3 ч | 50,3 |
| 7 | 164 795 | 45,8 ч | 22,9 ч | 57,8 |
| 8 | 205 994 | 57,2 ч | 28,6 ч | 66,5 |
| 9 | 257 492 | 71,5 ч | 35,8 ч | 76,5 |
| 10 | 321 865 | 89,4 ч | 44,7 ч | 87,9 |

<!-- research-tank:end -->

## Топливо {#fuel}

Вы подаёте в центр ресурсы, и каждая единица сразу становится наукой. Чем больше труда стоит добыть единицу, тем больше науки она даёт: числа следуют трудности добычи, а не метке редкости. Руды — исключение: единица даёт больше науки, чем число секунд, которое сборщик тратит на её добычу, так что час руды сборщика, находящегося на середине своих уровней, питает примерно два часа исследования. Руды берутся из хранилища ресурсов вашего [Skylab](/wiki/03-Mechanics/Skylab.md#resource-storage); любой другой ресурс берётся из вашего инвентаря, и корабль должен стоять в отсеке. Velkonite Reinforced Plate, Orvium Reinforced Plate, Dark Matter Plate, Dark Matter, кредиты и Thulium сжечь нельзя; Reinforced Hull Plate можно. Velkonite и Orvium, которые контейнеры экскаватора кладут в ваш инвентарь, попадают в хранилище ресурсов через [Рудный отсек](/wiki/03-Mechanics/Skylab.md#ore-bay). Под кнопками +1, +10 и Макс. каждого топлива есть поле для числа: введите точное количество единиц и нажмите «Загрузить» или Enter. Центр принимает не больше, чем у вас есть, пока в баке есть место, а если число больше, поле сообщает об этом.

<!-- research-fuel:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| Ресурс | Редкость | Берётся из | Науки за единицу | Единиц на 1 час |
| :--- | :--- | :--- | ---: | ---: |
| [Ship Fragment](/wiki/06-Items/Resources.md#ship-fragment) | Обычный | Ваш инвентарь | 5 | 720 |
| [Cataclysite](/wiki/06-Items/Resources.md#cataclysite) | Обычный | Ваш инвентарь | 5 | 720 |
| [Daraxium](/wiki/06-Items/Resources.md#daraxium) | Обычный | Ваш инвентарь | 7 | 515 |
| [Nyxite](/wiki/06-Items/Resources.md#nyxite) | Обычный | Ваш инвентарь | 7 | 515 |
| [Quorvium](/wiki/06-Items/Resources.md#quorvium) | Обычный | Ваш инвентарь | 8 | 450 |
| [Reinforced Hull Plate](/wiki/06-Items/Resources.md#reinforced-hull-plate) | Обычный | Ваш инвентарь | 33 | 110 |
| [Power Core](/wiki/06-Items/Resources.md#power-core) | Необычный | Ваш инвентарь | 100 | 36 |
| [Velkonite](/wiki/06-Items/Resources.md#velkonite) | Необычный | Хранилище ресурсов | 210 | 18 |
| [Orvium](/wiki/06-Items/Resources.md#orvium) | Редкий | Хранилище ресурсов | 321 | 12 |
| [Ancient Control Unit](/wiki/06-Items/Resources.md#ancient-control-unit) | Редкий | Ваш инвентарь | 650 | 6 |

В последнем столбце — число единиц, которого хватает на час исследования без буста, с округлением вверх; с бустом нужно в 2 раза больше.

<!-- research-fuel:end -->

Ваш навык **Science** увеличивает науку каждой подаваемой единицы, и бак считает науку по тому же числу. Таблица выше показывает значение для пилота первого уровня. Каждая технология, которую завершает исследовательский центр, тренирует навык. Кроме того, каждое начатое исследование завершается быстрее, на последнем уровне — до четверти быстрее, при том же общем расходе науки.

## Буст Thulium {#the-thulium-boost}

<!-- research-boost:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

- **5 000 Thulium** покупают буст: центр исследует **в 2 раза быстрее в течение 24 ч**.
- Он также **сжигает науку в 2 раза быстрее**, поэтому буст покупает время, но не топливо: технология сжигает одну и ту же науку, с бустом или без.
- Буст начинается в момент покупки и идёт по часам независимо от того, есть ли в баке топливо, поэтому покупайте его, пока исследование идёт. Центр отказывает в бусте, если ничего не исследуется.
- Бусты складываются: если купить буст, пока идёт другой, его конец сдвинется на 24 ч, но не более чем на 72 ч вперёд. Буст принадлежит вашему Исследовательскому центру, а не отдельному исследованию.

Что буст делает со временем исследования, если он действует с самого начала:

| Время исследования | С бустом | Бустов на всё исследование | Thulium |
| :--- | :--- | ---: | ---: |
| 30 мин | 15 мин | 1 | 5 000 |
| 1 ч | 30 мин | 1 | 5 000 |
| 2 ч | 1 ч | 1 | 5 000 |
| 3 ч | 1 ч 30 мин | 1 | 5 000 |
| 4 ч | 2 ч | 1 | 5 000 |
| 6 ч | 3 ч | 1 | 5 000 |
| 7 ч | 3 ч 30 мин | 1 | 5 000 |
| 8 ч | 4 ч | 1 | 5 000 |
| 10 ч | 5 ч | 1 | 5 000 |
| 11 ч | 5 ч 30 мин | 1 | 5 000 |
| 15 ч | 7 ч 30 мин | 1 | 5 000 |
| 16 ч | 8 ч | 1 | 5 000 |
| 17 ч | 8 ч 30 мин | 1 | 5 000 |
| 18 ч | 9 ч | 1 | 5 000 |
| 1 д | 12 ч | 1 | 5 000 |
| 2 д | 1 д | 1 | 5 000 |
| 3 д | 1 д 12 ч | 2 | 10 000 |
| 4 д | 2 д | 2 | 10 000 |
| 7 д | 3 д 12 ч | 4 | 20 000 |
| 10 д | 5 д | 5 | 25 000 |

<!-- research-boost:end -->

## Dark Matter

Технологиям на вершине дерева нужна ещё и Dark Matter. Её даёт [чёрная дыра](/wiki/03-Mechanics/Black-Hole.md#dark-matter): ракета N.I.K.E., долетевшая до неё, оставляет немного, а иногда её роняет Dormant Pulse из [Роя Dormant](/wiki/05-Swarms/Dormant-Swarm.md).

<!-- research-dark-matter:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

- **10 Dark Matter** на каждую из 44 технологий в таблице ниже, сверх науки: вложите её в Исследовательский центр (из инвентаря, корабль на посадке) до начала, и исследование заберёт её при старте.
- **Правило:** предмет редкости Эпический или выше, исследование которого занимает 10 ч или больше. N.I.K.E., с помощью которой добывают Dark Matter, её никогда не требует.
- **Построения дронов** не подпадают под это правило: каждое исследование построения требует Dark Matter — 5, 13 или 20 в зависимости от силы, как показано в таблице.
- **Броня корпуса** тоже не подпадает под это правило: её два исследования требуют больше — 25 Dark Matter за день исследования и 40 за два дня, как показано в таблице.
- **Если отменить исследование,** вложенная для него Dark Matter возвращается в центр. Прогресс и уже сожжённая наука — нет.
- **Очередь целиком.** За постановку в очередь ничего не платится, а каждая технология из очереди забирает свою Dark Matter при старте, поэтому вложите Dark Matter сразу на всю очередь. Кнопка «Добавить» наполняет центр до того, сколько технологии из очереди заберут в сумме (и выбранная технология, если её ещё нет в очереди), сколько бы ни нужно было первой, а каждая технология из очереди показывает, хватает ли ей Dark Matter в центре. Очередь, остановившаяся из-за нехватки Dark Matter, запускается сама в тот момент, когда вы добавите недостающее.
- Все вместе они требуют 694 Dark Matter.

| Технология | Редкость | Время исследования | Dark Matter |
| :--- | :--- | :--- | ---: |
| [Impulse Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | Эпический | 10 ч | 10 |
| [Momentum Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | Эпический | 10 ч | 10 |
| [Absorption Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | Эпический | 10 ч | 10 |
| [Capacity Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | Эпический | 10 ч | 10 |
| [Starfire-III](/wiki/06-Items/Lasers.md#lasers) | Мифический | 1 д | 10 |
| [Helios Beam](/wiki/06-Items/Lasers.md#lasers) | Мифический | 1 д | 10 |
| [Damage Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Эпический | 10 ч | 10 |
| [Crit Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Эпический | 10 ч | 10 |
| [Ironclad](/wiki/02-Ships/Ironclad.md) | Эпический | 1 д | 10 |
| [Storm](/wiki/02-Ships/Storm.md) | Эпический | 1 д | 10 |
| [Wraith](/wiki/02-Ships/Wraith.md) | Мифический | 2 д | 10 |
| [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | Мифический | 1 д | 10 |
| [N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | Легендарный | 1 д | 10 |
| [Extra Slots CPU III](/wiki/06-Items/Extras.md#extra-slots-cpus) | Эпический | 1 д | 10 |
| [Jump CPU](/wiki/06-Items/Extras.md#jump-cpu) | Эпический | 1 д | 10 |
| [Testudo Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Эпический | 10 ч | 5 |
| [Bodkin Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Эпический | 1 д | 13 |
| [Asterism Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Эпический | 10 ч | 5 |
| [Gemini Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Мифический | 2 д | 20 |
| [Adamant Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Эпический | 10 ч | 5 |
| [Ballista Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Эпический | 1 д | 13 |
| [Stiletto Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Мифический | 2 д | 20 |
| [Rampart Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Мифический | 2 д | 20 |
| [Sanctum Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Эпический | 1 д | 13 |
| [Shrike Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Эпический | 10 ч | 5 |
| [Culler Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Эпический | 1 д | 13 |
| [Redoubt Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Эпический | 1 д | 13 |
| [Auger Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Эпический | 1 д | 13 |
| [Cordon Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Эпический | 1 д | 13 |
| [Centurion Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Эпический | 10 ч | 5 |
| [Gyre Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | Эпический | 1 д | 13 |
| [Penetration Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Эпический | 10 ч | 10 |
| [Hull Plating II](/wiki/06-Items/Hull-Plating.md#the-three-platings) | Редкий | 1 д | 25 |
| [Hull Plating III](/wiki/06-Items/Hull-Plating.md#the-three-platings) | Эпический | 2 д | 40 |
| [Gravitational N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | Мифический | 1 д | 10 |
| [Miyuki](/wiki/02-Ships/Miyuki.md) | Редкий | 1 д | 10 |
| [Miyuki II](/wiki/02-Ships/Miyuki.md) | Редкий | 1 д | 10 |
| [Miyuki III](/wiki/02-Ships/Miyuki.md) | Эпический | 1 д | 10 |
| [Miyuki IV](/wiki/02-Ships/Miyuki.md) | Эпический | 2 д | 10 |
| [Miyuki V](/wiki/02-Ships/Miyuki.md) | Мифический | 2 д | 10 |
| [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | Мифический | 1 д | 10 |
| [Void Plate](/wiki/06-Items/Resources.md#void-plate) | Мифический | 1 д | 10 |
| [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core) | Мифический | 1 д | 10 |
| [Abyssal Lance](/wiki/06-Items/Lasers.md#lasers) | Вечный | 2 д | 10 |
| [Damage Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Вечный | 1 д | 10 |
| [Crit Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Вечный | 1 д | 10 |
| [Penetration Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | Вечный | 1 д | 10 |
| [Void Aegis Core](/wiki/06-Items/Shields.md#shield-cores) | Вечный | 2 д | 10 |
| [Capacity Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | Вечный | 1 д | 10 |
| [Absorption Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | Вечный | 1 д | 10 |
| [Hull Plating IV](/wiki/06-Items/Hull-Plating.md#the-three-platings) | Вечный | 2 д | 10 |
| [Repair Drone V](/wiki/06-Items/Extras.md#repair-drones) | Вечный | 1 д | 10 |
| [Laser Optics VI](/wiki/06-Items/Extras.md#laser-optics) | Вечный | 3 д | 10 |
| [Engine IV](/wiki/06-Items/Propulsion.md#engines) | Вечный | 2 д | 10 |
| [Impulse Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | Вечный | 1 д | 10 |
| [Momentum Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | Вечный | 1 д | 10 |
| [Adaptive Core IV](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | Вечный | 1 д | 10 |
| [Abyssal Drone](/wiki/06-Items/Drones.md#available-drones) | Вечный | 3 д | 10 |
| [Rivet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | Вечный | 10 ч | 10 |
| [Lancet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | Вечный | 10 ч | 10 |
| [Ember IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | Вечный | 10 ч | 10 |
| [Scatter IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | Вечный | 10 ч | 10 |

<!-- research-dark-matter:end -->

## Дерево технологий {#the-technology-tree}

Каждый блок — это технология: предмет, который она позволяет создать, со временем исследования под названием (часы) и, где нужна Dark Matter, со значком Dark Matter. Стрелка ведёт от технологии к той, которой она нужна, и первой вы исследуете начало стрелки; блок без стрелок можно исследовать сразу. Наведите курсор на блок, чтобы увидеть время исследования, сжигаемую науку и то, что Сборочный цех потом потребует за предмет, а щёлкните, чтобы открыть страницу предмета. Деревья рисуются по данным самой игры. Два дерева, **Защита** и **Удар и мобильность**, содержат шестнадцать [построений дронов](/wiki/03-Mechanics/Formations.md).

<!-- research-tree:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

### Двигательные системы и скорость {#tree-propulsion}

```tree research
Impulse Thruster II | thruster, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Impulse Thruster I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster III | thruster, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Impulse Thruster II, 80 Ship Fragment, 4 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster IV | thruster, epic | craft 4000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Impulse Thruster III, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster II | thruster, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Momentum Thruster I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster III | thruster, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Momentum Thruster II, 80 Ship Fragment, 4 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster IV | thruster, epic | craft 4000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Momentum Thruster III, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#thrusters
Engine III | engine, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Engine II, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#engines
Engine II | engine, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Engine I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#engines
Adaptive Core II | hybrid-generator, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Adaptive Core I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Adaptive Core III | hybrid-generator, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Adaptive Core II, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-

Impulse Thruster II => Impulse Thruster III => Impulse Thruster IV
Momentum Thruster II => Momentum Thruster III => Momentum Thruster IV
Engine II => Engine III
Adaptive Core II => Adaptive Core III
```

### Щиты и защита {#tree-shields}

```tree research
Absorption Shield Cell II | shield-cell, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Absorption Shield Cell I, 50 Ship Fragment, 8 Reinforced Hull Plate, 20 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell III | shield-cell, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Absorption Shield Cell II, 50 Ship Fragment, 10 Reinforced Hull Plate, 2 Power Core, 25 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell IV | shield-cell, epic | craft 5000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Absorption Shield Cell III, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell II | shield-cell, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Capacity Shield Cell I, 50 Ship Fragment, 8 Reinforced Hull Plate, 20 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell III | shield-cell, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Capacity Shield Cell II, 50 Ship Fragment, 10 Reinforced Hull Plate, 2 Power Core, 25 Cataclysite, 4 Velkonite Reinforced Plate | /wiki/06-Items/Shields.md#shield-cells
Capacity Shield Cell IV | shield-cell, epic | craft 5000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Capacity Shield Cell III, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cells
Heavy Shield Core | shield, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Basic Shield Core, 12 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Shields.md#shield-cores

Absorption Shield Cell II => Absorption Shield Cell III => Absorption Shield Cell IV
Capacity Shield Cell II => Capacity Shield Cell III => Capacity Shield Cell IV
```

### Лазеры и боеприпасы {#tree-lasers}

```tree research
Quantum Laser III | laser, rare | craft 1500 Thulium, 60 s | research 10800 s, 10800 science | 1 Quantum Laser II, 10 Ship Fragment, 3 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#lasers
Starfire-III | laser, mythical | craft 100000 Credits, 1500 Thulium, 60 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Quantum Laser III, 15 Ship Fragment, 1 Reinforced Hull Plate, 8 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#lasers
Helios Beam | laser, mythical | craft 2000 Thulium, 180 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Starfire-III, 4 Reinforced Hull Plate, 2 Power Core, 1 Ancient Control Unit, 50 Cataclysite, 18 Orvium Reinforced Plate, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#lasers
Damage Amp IV | laser-amp, epic | craft 2400 Thulium, 60 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Damage Amp III, 1 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp IV | laser-amp, epic | craft 2400 Thulium, 60 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Crit Amp III, 1 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Damage Amp II | laser-amp, uncommon | craft 500 Thulium, 60 s | research 1800 s, 1800 science | 1 Damage Amp I, 50 Ship Fragment, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Damage Amp III | laser-amp, rare | craft 2000 Thulium, 60 s | research 10800 s, 10800 science | 1 Damage Amp II, 50 Ship Fragment, 2 Power Core, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp II | laser-amp, uncommon | craft 500 Thulium, 60 s | research 1800 s, 1800 science | 1 Crit Amp I, 50 Ship Fragment, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp III | laser-amp, rare | craft 2000 Thulium, 60 s | research 10800 s, 10800 science | 1 Crit Amp II, 50 Ship Fragment, 2 Power Core, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp II | laser-amp, uncommon | craft 500 Thulium, 60 s | research 1800 s, 1800 science | 1 Penetration Amp I, 50 Ship Fragment, 20 Daraxium, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp III | laser-amp, rare | craft 2000 Thulium, 60 s | research 10800 s, 10800 science | 1 Penetration Amp II, 50 Ship Fragment, 2 Power Core, 30 Nyxite, 20 Cataclysite, 2 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp IV | laser-amp, epic | craft 2400 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Penetration Amp III, 1 Power Core, 1 Ancient Control Unit, 30 Cataclysite, 40 Quorvium, 4 Dark Matter Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Laser Optics I | extra, uncommon | craft 8000 Thulium, 300 s | research 10800 s, 10800 science | 40 Ship Fragment, 2 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics
Laser Optics II | extra, uncommon | craft 15000 Thulium, 450 s | research 21600 s, 21600 science | 1 Laser Optics I, 80 Ship Fragment, 8 Reinforced Hull Plate, 4 Power Core, 6 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics
Laser Optics III | extra, rare | craft 30000 Thulium, 600 s | research 36000 s, 36000 science | 1 Laser Optics II, 120 Ship Fragment, 10 Reinforced Hull Plate, 6 Power Core, 12 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics
Laser Optics IV | extra, rare | craft 50000 Thulium, 750 s | research 57600 s, 57600 science | 1 Laser Optics III, 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 2 Ancient Control Unit, 14 Velkonite Reinforced Plate, 6 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics
Laser Optics V | extra, rare | craft 75000 Thulium, 900 s | research 86400 s, 86400 science | 1 Laser Optics IV, 240 Ship Fragment, 25 Reinforced Hull Plate, 12 Power Core, 3 Ancient Control Unit, 15 Velkonite Reinforced Plate, 10 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#laser-optics

Quantum Laser III => Starfire-III => Helios Beam
Damage Amp II => Damage Amp III => Damage Amp IV
Crit Amp II => Crit Amp III => Crit Amp IV
Penetration Amp II => Penetration Amp III => Penetration Amp IV
Laser Optics I => Laser Optics II => Laser Optics III => Laser Optics IV => Laser Optics V
```

### Бустеры {#tree-boosters}

```tree research
Laser Damage Booster II | booster, rare | craft 20000 Thulium, 60 s | research 10800 s, 10800 science | 5 Ship Fragment | /wiki/06-Items/Boosters.md#active-boosters
Shield Wall Booster II | booster, rare | craft 15000 Thulium, 60 s | research 10800 s, 10800 science | 5 Ship Fragment | /wiki/06-Items/Boosters.md#active-boosters
Hull Plating Booster II | booster, rare | craft 15000 Thulium, 60 s | research 10800 s, 10800 science | 5 Ship Fragment | /wiki/06-Items/Boosters.md#active-boosters
```

### Дроны {#tree-drones}

```tree research
Master Drone | drone, rare | craft 1000000 Credits, 50000 Thulium, 60 s | research 36000 s, 36000 science | 1 Slave Drone, 250 Ship Fragment, 2 Ancient Control Unit, 5 Velkonite Reinforced Plate, 5 Orvium Reinforced Plate, 10 Dark Matter Plate | /wiki/06-Items/Drones.md#available-drones
```

### Корабли {#tree-ships}

```tree research
Paragon | ship, rare | craft 1500 Thulium, 900 s | research 21600 s, 21600 science | 120 Ship Fragment, 20 Reinforced Hull Plate, 5 Power Core | /wiki/02-Ships/Paragon.md
Ironclad | ship, epic | craft 10500 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 500 Ship Fragment, 200 Reinforced Hull Plate, 10 Power Core, 3 Ancient Control Unit | /wiki/02-Ships/Ironclad.md
Storm | ship, epic | craft 15000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 200 Ship Fragment, 35 Reinforced Hull Plate, 20 Power Core, 3 Ancient Control Unit | /wiki/02-Ships/Storm.md
Wraith | ship, mythical | craft 20000 Thulium, 900 s | research 172800 s, 172800 science, 10 Dark Matter | 500 Ship Fragment, 200 Reinforced Hull Plate, 20 Power Core, 3 Ancient Control Unit | /wiki/02-Ships/Wraith.md
Miyuki | ship, rare | craft 6000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 160 Ship Fragment, 25 Reinforced Hull Plate, 10 Power Core, 1 Ancient Control Unit | /wiki/02-Ships/Miyuki.md
Miyuki II | ship, rare | craft 20000 Thulium, 600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Miyuki, 80 Ship Fragment, 8 Reinforced Hull Plate, 4 Power Core, 8 Dark Matter Plate | /wiki/02-Ships/Miyuki.md
Miyuki III | ship, epic | craft 35000 Thulium, 600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Miyuki II, 120 Ship Fragment, 10 Reinforced Hull Plate, 6 Power Core, 1 Ancient Control Unit, 8 Dark Matter Plate | /wiki/02-Ships/Miyuki.md
Miyuki IV | ship, epic | craft 50000 Thulium, 900 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Miyuki III, 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 2 Ancient Control Unit, 8 Dark Matter Plate | /wiki/02-Ships/Miyuki.md
Miyuki V | ship, mythical | craft 75000 Thulium, 900 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Miyuki IV, 240 Ship Fragment, 25 Reinforced Hull Plate, 12 Power Core, 3 Ancient Control Unit, 8 Dark Matter Plate | /wiki/02-Ships/Miyuki.md

Paragon => Ironclad
Paragon => Storm
Paragon => Wraith
Paragon => Miyuki => Miyuki II => Miyuki III => Miyuki IV => Miyuki V
```

### Ресурсы {#tree-resources}

```tree research
Dark Matter Plate | resource, mythical | craft 250 Thulium, 120 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Velkonite Reinforced Plate, 1 Orvium Reinforced Plate, 5 Dark Matter | /wiki/06-Items/Resources.md#dark-matter-plate
```

### Ракеты {#tree-rockets}

```tree research
N.I.K.E. | rocket, mythical | craft 100000 Credits, 1500 Thulium, 300 s, x5 | research 10800 s, 10800 science | 20 Ship Fragment, 4 Reinforced Hull Plate, 40 Cataclysite | /wiki/06-Items/Rockets.md#the-craft-only-rockets
N.U.K.E. | rocket, legendary | craft 150000 Credits, 3000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 6 Scatter III, 40 Ship Fragment, 10 Reinforced Hull Plate, 4 Power Core, 80 Cataclysite | /wiki/06-Items/Rockets.md#the-craft-only-rockets
Lancet II | rocket, rare | craft 50000 Credits, 200 Thulium, 120 s, x100 | research 1800 s, 1800 science | 100 Lancet I, 5 Ship Fragment, 10 Nyxite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Lancet III | rocket, epic | craft 150000 Credits, 800 Thulium, 300 s, x100 | research 10800 s, 10800 science | 100 Lancet II, 15 Ship Fragment, 2 Reinforced Hull Plate, 20 Nyxite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Rivet II | rocket, rare | craft 50000 Credits, 200 Thulium, 120 s, x100 | research 1800 s, 1800 science | 100 Rivet I, 5 Ship Fragment, 10 Daraxium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Rivet III | rocket, epic | craft 150000 Credits, 800 Thulium, 300 s, x100 | research 10800 s, 10800 science | 100 Rivet II, 15 Ship Fragment, 2 Reinforced Hull Plate, 20 Daraxium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Ember II | rocket, rare | craft 50000 Credits, 200 Thulium, 120 s, x100 | research 1800 s, 1800 science | 100 Ember I, 5 Ship Fragment, 10 Cataclysite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Ember III | rocket, epic | craft 150000 Credits, 800 Thulium, 300 s, x100 | research 10800 s, 10800 science | 100 Ember II, 15 Ship Fragment, 2 Reinforced Hull Plate, 20 Cataclysite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Scatter II | rocket, rare | craft 50000 Credits, 200 Thulium, 120 s, x100 | research 1800 s, 1800 science | 100 Scatter I, 5 Ship Fragment, 10 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Scatter III | rocket, epic | craft 150000 Credits, 800 Thulium, 300 s, x100 | research 10800 s, 10800 science | 100 Scatter II, 15 Ship Fragment, 2 Reinforced Hull Plate, 20 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Freeze Rocket | rocket, epic | craft 50000 Credits, 1000 Thulium, 300 s, x5 | research 14400 s, 14400 science | 10 Ship Fragment, 1 Power Core, 30 Cataclysite | /wiki/06-Items/Rockets.md#the-twelve-rockets
EMP Rocket | rocket, epic | craft 60000 Credits, 1200 Thulium, 300 s, x5 | research 14400 s, 14400 science | 10 Ship Fragment, 2 Power Core, 20 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Shield Breaker | rocket, epic | craft 80000 Credits, 1500 Thulium, 300 s, x5 | research 21600 s, 21600 science | 15 Ship Fragment, 3 Reinforced Hull Plate, 40 Cataclysite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Toxic Rocket | rocket, epic | craft 60000 Credits, 1000 Thulium, 300 s, x5 | research 14400 s, 14400 science | 10 Ship Fragment, 30 Nyxite, 10 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Marking Rocket | rocket, epic | craft 50000 Credits, 800 Thulium, 300 s, x5 | research 14400 s, 14400 science | 10 Ship Fragment, 30 Daraxium, 10 Nyxite | /wiki/06-Items/Rockets.md#the-twelve-rockets
Cooldown Rocket | rocket, legendary | craft 100000 Credits, 2500 Thulium, 600 s, x3 | research 28800 s, 28800 science | 20 Ship Fragment, 3 Power Core, 1 Ancient Control Unit, 40 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Gravitational N.U.K.E. | rocket, mythical | craft 150000 Credits, 3000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 1 N.U.K.E., 4 Power Core, 2 Ancient Control Unit, 40 Quorvium | /wiki/06-Items/Rockets.md#the-craft-only-rockets
Support Rocket | rocket, epic | craft 90000 Credits, 2000 Thulium, 600 s, x3 | research 21600 s, 21600 science | 20 Ship Fragment, 2 Power Core, 40 Nyxite, 20 Quorvium | /wiki/06-Items/Rockets.md#the-twelve-rockets
Rocket Launcher II | extra, rare | craft 150000 Thulium, 28800 s | research 172800 s, 172800 science | 300 Ship Fragment, 50 Reinforced Hull Plate, 30 Power Core, 5 Ancient Control Unit | /wiki/06-Items/Extras.md
Rocket Launcher III | extra, rare | craft 400000 Thulium, 43200 s | research 345600 s, 345600 science | 1 Rocket Launcher II, 800 Ship Fragment, 120 Reinforced Hull Plate, 80 Power Core, 15 Ancient Control Unit | /wiki/06-Items/Extras.md
Rocket Launcher IV | extra, rare | craft 900000 Thulium, 57600 s | research 604800 s, 604800 science | 1 Rocket Launcher III, 1800 Ship Fragment, 250 Reinforced Hull Plate, 160 Power Core, 30 Ancient Control Unit | /wiki/06-Items/Extras.md
Rocket Launcher V | extra, rare | craft 2000000 Thulium, 86400 s | research 864000 s, 864000 science | 1 Rocket Launcher IV, 4000 Ship Fragment, 500 Reinforced Hull Plate, 300 Power Core, 60 Ancient Control Unit | /wiki/06-Items/Extras.md

Lancet II => Lancet III
Lancet III => Freeze Rocket
Lancet III => EMP Rocket
Lancet III => Toxic Rocket
Lancet III => Marking Rocket
Lancet III => Cooldown Rocket
Rivet II => Rivet III => Shield Breaker
Ember II => Ember III
Scatter II => Scatter III
Scatter III => N.U.K.E. => Gravitational N.U.K.E.
Scatter III => Support Rocket
Rocket Launcher II => Rocket Launcher III => Rocket Launcher IV => Rocket Launcher V
```

### CPU {#tree-cpus}

```tree research
Extra Slots CPU I | extra, uncommon | craft 12000 Thulium, 300 s | research 1800 s, 1800 science | 60 Ship Fragment, 3 Power Core, 6 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#extra-slots-cpus
Extra Slots CPU II | extra, rare | craft 30000 Thulium, 600 s | research 36000 s, 36000 science | 120 Ship Fragment, 10 Reinforced Hull Plate, 6 Power Core, 12 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#extra-slots-cpus
Extra Slots CPU III | extra, epic | craft 75000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 240 Ship Fragment, 25 Reinforced Hull Plate, 12 Power Core, 2 Ancient Control Unit, 6 Orvium Reinforced Plate, 4 Dark Matter Plate | /wiki/06-Items/Extras.md#extra-slots-cpus
Base CPU I | extra, uncommon | craft 8000 Thulium, 300 s | research 10800 s, 10800 science | 40 Ship Fragment, 2 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#base-cpus
Base CPU II | extra, rare | craft 20000 Thulium, 600 s | research 36000 s, 36000 science | 100 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 2 Orvium Reinforced Plate, 4 Dark Matter Plate | /wiki/06-Items/Extras.md#base-cpus
Jump CPU | extra, epic | craft 40000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 200 Ship Fragment, 20 Reinforced Hull Plate, 10 Power Core, 3 Ancient Control Unit, 15 Velkonite Reinforced Plate, 10 Orvium Reinforced Plate | /wiki/06-Items/Extras.md#jump-cpu
Auto-Repair CPU | extra, rare | craft 15000 Thulium, 600 s | research 21600 s, 21600 science | 80 Ship Fragment, 8 Reinforced Hull Plate, 4 Power Core, 6 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#auto-repair-cpu
Energetic Wall II | consumable, rare | craft 600 Thulium, 120 s | research 21600 s, 21600 science | 5 Ship Fragment, 1 Power Core | /wiki/06-Items/Extras.md#energetic-wall
Auto-Rocket CPU | extra, rare | craft 20000 Thulium, 900 s | research 36000 s, 36000 science | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 1 Ancient Control Unit, 8 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md#auto-rocket-cpu
Mine II | consumable, rare | craft 200 Thulium, 120 s | research 10800 s, 10800 science | 2 Mine I, 3 Ship Fragment, 1 Power Core | /wiki/06-Items/Extras.md#mine
Mine III | consumable, epic | craft 400 Thulium, 300 s | research 21600 s, 21600 science | 2 Mine II, 8 Ship Fragment, 1 Reinforced Hull Plate, 2 Power Core | /wiki/06-Items/Extras.md#mine
Organic Scanner I | extra, rare | craft 20000 Credits, 10000 Thulium, 600 s | research 1800 s, 1800 science | 60 Ship Fragment, 2 Power Core, 1 Ancient Control Unit, 5 Orvium Reinforced Plate | /wiki/06-Items/Extras.md
Organic Scanner II | extra, epic | craft 50000 Credits, 20000 Thulium, 900 s | research 7200 s, 7200 science | 1 Organic Scanner I, 2 Lurker Fang, 2 Angler Lure, 1 Leviathan Scale | /wiki/06-Items/Extras.md

Extra Slots CPU I => Extra Slots CPU II => Extra Slots CPU III
Base CPU I => Base CPU II => Jump CPU
Mine II => Mine III
Organic Scanner I => Organic Scanner II
```

### Защита {#tree-defence}

```tree research
Testudo Formation | formation, epic | craft 15000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Adamant Formation | formation, epic | craft 18000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Rampart Formation | formation, mythical | craft 77000 Thulium, 900 s | research 172800 s, 172800 science, 20 Dark Matter | 260 Ship Fragment, 26 Reinforced Hull Plate, 13 Power Core, 2 Ancient Control Unit, 14 Velkonite Reinforced Plate, 30 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Sanctum Formation | formation, epic | craft 40000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Redoubt Formation | formation, epic | craft 42000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Cordon Formation | formation, epic | craft 43000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations

Testudo Formation => Sanctum Formation => Rampart Formation
Adamant Formation => Redoubt Formation => Cordon Formation
```

### Удар и мобильность {#tree-strike-mobility}

```tree research
Bodkin Formation | formation, epic | craft 42000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Asterism Formation | formation, epic | craft 14000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Gemini Formation | formation, mythical | craft 76000 Thulium, 900 s | research 172800 s, 172800 science, 20 Dark Matter | 260 Ship Fragment, 26 Reinforced Hull Plate, 13 Power Core, 2 Ancient Control Unit, 14 Velkonite Reinforced Plate, 30 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Ballista Formation | formation, epic | craft 48000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Stiletto Formation | formation, mythical | craft 92000 Thulium, 900 s | research 172800 s, 172800 science, 20 Dark Matter | 260 Ship Fragment, 26 Reinforced Hull Plate, 13 Power Core, 2 Ancient Control Unit, 14 Velkonite Reinforced Plate, 30 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Shrike Formation | formation, epic | craft 17000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Culler Formation | formation, epic | craft 40000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Auger Formation | formation, epic | craft 41000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Centurion Formation | formation, epic | craft 16000 Thulium, 300 s | research 36000 s, 36000 science, 5 Dark Matter | 100 Ship Fragment, 10 Reinforced Hull Plate, 5 Power Core, 4 Velkonite Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations
Gyre Formation | formation, epic | craft 40000 Thulium, 600 s | research 86400 s, 86400 science, 13 Dark Matter | 180 Ship Fragment, 18 Reinforced Hull Plate, 9 Power Core, 8 Velkonite Reinforced Plate, 15 Orvium Reinforced Plate | /wiki/03-Mechanics/Formations.md#the-sixteen-formations

Asterism Formation => Bodkin Formation => Ballista Formation
Gemini Formation => Stiletto Formation
Centurion Formation => Shrike Formation => Culler Formation
Gyre Formation => Auger Formation
```

### Броня корпуса {#tree-hull-plating}

```tree research
Hull Plating II | hull-plating, rare | craft 2500 Thulium, 300 s | research 86400 s, 86400 science, 25 Dark Matter | 1 Hull Plating I, 150 Ship Fragment, 20 Reinforced Hull Plate, 6 Power Core, 5 Dark Matter Plate | /wiki/06-Items/Hull-Plating.md#the-three-platings
Hull Plating III | hull-plating, epic | craft 4000 Thulium, 600 s | research 172800 s, 172800 science, 40 Dark Matter | 1 Hull Plating II, 300 Ship Fragment, 40 Reinforced Hull Plate, 12 Power Core, 1 Ancient Control Unit, 8 Dark Matter Plate | /wiki/06-Items/Hull-Plating.md#the-three-platings

Hull Plating II => Hull Plating III
```

### P.E.T. {#tree-p-e-t}

```tree research
P.E.T. Station I | extra, common | craft 100000 Credits, 2000 Thulium, 300 s | research 10800 s, 10800 science | 25 Ship Fragment, 2 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Extras.md
P.E.T. Station II | extra, uncommon | craft 300000 Credits, 4000 Thulium, 600 s | research 36000 s, 36000 science | 1 P.E.T. Station I, 35 Ship Fragment, 6 Reinforced Hull Plate, 2 Power Core, 4 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate | /wiki/06-Items/Extras.md
P.E.T. Station III | extra, rare | craft 1100000 Credits, 12000 Thulium, 900 s | research 86400 s, 86400 science | 1 P.E.T. Station II, 60 Ship Fragment, 6 Reinforced Hull Plate, 4 Power Core, 2 Ancient Control Unit, 4 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate | /wiki/06-Items/Extras.md

P.E.T. Station I => P.E.T. Station II => P.E.T. Station III
```

### Лазерные боеприпасы {#tree-laser-ammo}

```tree research
Ultra Core | ammo, rare | buy 1 Thulium | craft 320 Credits, 687 Thulium, 600 s, x1000 | research 1800 s, 1800 science | 120 Cataclysite, 90 Quorvium, 4 Velkonite Reinforced Plate | /wiki/06-Items/Lasers.md#laser-ammunition
Experimental Fusion Core | ammo, epic | craft 9058 Credits, 1315 Thulium, 900 s, x1000 | research 14400 s, 14400 science | 140 Cataclysite, 105 Quorvium, 8 Velkonite Reinforced Plate, 1 Orvium Reinforced Plate | /wiki/06-Items/Lasers.md#laser-ammunition
Siphon Battery II | ammo, rare | craft 250 Thulium, 300 s, x1000 | research 3600 s, 3600 science | 1000 Siphon Battery | /wiki/06-Items/Lasers.md#siphon-battery
Antimatter Battery I | ammo, rare | craft 100 Thulium, 600 s, x1000 | research 10800 s, 10800 science | 1000 Siphon Battery II | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo
Antimatter Battery II | ammo, epic | craft 4740 Credits, 75 Thulium, 900 s, x1000 | research 28800 s, 28800 science | 1000 Antimatter Battery I, 3 Dark Matter | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo
Dark Matter Ammo I | ammo, rare | craft 4873 Credits, 987 Thulium, 300 s, x1000 | research 3600 s, 3600 science | 120 Cataclysite, 90 Quorvium, 1 Dark Matter | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo
Dark Matter Ammo II | ammo, epic | craft 200 Thulium, 900 s, x1000 | research 21600 s, 21600 science | 1000 Dark Matter Ammo I, 4 Dark Matter | /wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo

Ultra Core => Experimental Fusion Core
Siphon Battery II => Antimatter Battery I => Antimatter Battery II
Dark Matter Ammo I => Dark Matter Ammo II
```

### Модули {#tree-modules}

```tree research
Plating Bar | module, epic | craft 125000 Credits, 750 Thulium, 6000 s | research 54000 s, 20000 science | /wiki/03-Mechanics/Research.md
Shield Block | module, epic | craft 125000 Credits, 750 Thulium, 6000 s | research 54000 s, 20000 science | /wiki/03-Mechanics/Research.md
Absorber T | module, epic | craft 140000 Credits, 840 Thulium, 6720 s | research 61200 s, 22400 science | /wiki/03-Mechanics/Research.md
Shield Pip | module, rare | craft 25000 Credits, 150 Thulium, 1200 s | research 10800 s, 4000 science | /wiki/03-Mechanics/Research.md
Focus Lens | module, epic | craft 135000 Credits, 810 Thulium, 6480 s | research 57600 s, 21600 science | /wiki/03-Mechanics/Research.md
Crit Coil | module, epic | craft 150000 Credits, 900 Thulium, 7200 s | research 64800 s, 24000 science | /wiki/03-Mechanics/Research.md
Penetrator | module, rare | craft 86250 Credits, 518 Thulium, 4140 s | research 36000 s, 13800 science | /wiki/03-Mechanics/Research.md
Drive Line | module, rare | craft 86250 Credits, 518 Thulium, 4140 s | research 36000 s, 13800 science | /wiki/03-Mechanics/Research.md
Loop Engine | module, epic | craft 140000 Credits, 840 Thulium, 6720 s | research 61200 s, 22400 science | /wiki/03-Mechanics/Research.md
Evasion Fin | module, rare | craft 90000 Credits, 540 Thulium, 4320 s | research 39600 s, 14400 science | /wiki/03-Mechanics/Research.md
Flux Cell | module, epic | craft 125000 Credits, 750 Thulium, 6000 s | research 54000 s, 20000 science | /wiki/03-Mechanics/Research.md
Mender | module, epic | craft 150000 Credits, 900 Thulium, 7200 s | research 64800 s, 24000 science | /wiki/03-Mechanics/Research.md
Regen Coil | module, rare | craft 55000 Credits, 330 Thulium, 2640 s | research 25200 s, 8800 science | /wiki/03-Mechanics/Research.md
Aura Bar | module, epic | craft 125000 Credits, 750 Thulium, 6000 s | research 54000 s, 20000 science | /wiki/03-Mechanics/Research.md
```

### Void Forging {#tree-void-forging}

```tree research
Void Alloy | resource, mythical | craft 40000 Credits, 400 Thulium, 300 s | research 86400 s, 86400 science, 10 Dark Matter | 20 Ship Fragment, 7 Reinforced Hull Plate, 2 Velkonite Reinforced Plate, 10 Dark Matter, 3 Revenant Ash | /wiki/06-Items/Resources.md#void-alloy
Void Plate | resource, mythical | craft 100000 Credits, 1000 Thulium, 900 s | research 86400 s, 86400 science, 10 Dark Matter | 14 Reinforced Hull Plate, 4 Power Core, 17 Orvium Reinforced Plate, 3 Dark Matter Plate, 2 Mite Swarm Core, 4 Void Alloy | /wiki/06-Items/Resources.md#void-plate
Abyssal Core | resource, mythical | craft 250000 Credits, 2500 Thulium, 1800 s | research 86400 s, 86400 science, 10 Dark Matter | 10 Power Core, 1 Ancient Control Unit, 2 Lurker Fang, 1 Leviathan Scale, 2 Shade Mask | /wiki/06-Items/Resources.md#abyssal-core
Abyssal Lance | laser, eternal | craft 14000000 Credits, 140000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Helios Beam, 400 Ship Fragment, 112 Reinforced Hull Plate, 40 Power Core, 200 Cataclysite, 40 Dark Matter, 3 Listener Shard, 8 Void Plate, 2 Abyssal Core | /wiki/06-Items/Lasers.md#lasers
Damage Amp V | laser-amp, eternal | craft 7000000 Credits, 70000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Damage Amp IV, 100 Ship Fragment, 28 Reinforced Hull Plate, 100 Cataclysite, 15 Dark Matter, 2 Angler Lure, 3 Void Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Crit Amp V | laser-amp, eternal | craft 7000000 Credits, 70000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Crit Amp IV, 100 Ship Fragment, 28 Reinforced Hull Plate, 100 Cataclysite, 15 Dark Matter, 2 Angler Lure, 3 Void Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Penetration Amp V | laser-amp, eternal | craft 7000000 Credits, 70000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Penetration Amp IV, 100 Ship Fragment, 28 Reinforced Hull Plate, 60 Cataclysite, 100 Quorvium, 15 Dark Matter, 2 Angler Lure, 3 Void Plate | /wiki/06-Items/Lasers.md#laser-amplifiers-amps-
Void Aegis Core | shield, eternal | craft 18000000 Credits, 180000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Heavy Shield Core, 300 Ship Fragment, 84 Reinforced Hull Plate, 20 Power Core, 100 Cataclysite, 30 Dark Matter, 5 Revenant Ash, 6 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cores
Capacity Shield Cell V | shield-cell, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Capacity Shield Cell IV, 150 Ship Fragment, 56 Reinforced Hull Plate, 12 Power Core, 80 Cataclysite, 20 Dark Matter, 4 Revenant Ash, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cells
Absorption Shield Cell V | shield-cell, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Absorption Shield Cell IV, 150 Ship Fragment, 56 Reinforced Hull Plate, 12 Power Core, 80 Cataclysite, 20 Dark Matter, 4 Revenant Ash, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#shield-cells
Hull Plating IV | hull-plating, eternal | craft 9000000 Credits, 90000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Hull Plating III, 400 Ship Fragment, 140 Reinforced Hull Plate, 30 Power Core, 20 Dark Matter, 2 Leviathan Scale, 5 Void Plate, 1 Abyssal Core | /wiki/06-Items/Hull-Plating.md#the-three-platings
Repair Drone V | extra, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Repair Drone IV, 150 Ship Fragment, 42 Reinforced Hull Plate, 10 Power Core, 10 Dark Matter, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Extras.md#repair-drones
Laser Optics VI | extra, eternal | craft 350000000 Credits, 3500000 Thulium, 14400 s | research 259200 s, 259200 science, 10 Dark Matter | 1 Laser Optics V, 1000 Ship Fragment, 210 Reinforced Hull Plate, 120 Power Core, 56 Orvium Reinforced Plate, 100 Dark Matter, 3 Listener Shard, 20 Void Plate, 3 Abyssal Core | /wiki/06-Items/Extras.md#laser-optics
Engine IV | engine, eternal | craft 18000000 Credits, 180000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Engine III, 300 Ship Fragment, 56 Reinforced Hull Plate, 30 Power Core, 30 Dark Matter, 3 Lurker Fang, 6 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#engines
Impulse Thruster V | thruster, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Impulse Thruster IV, 200 Ship Fragment, 28 Reinforced Hull Plate, 16 Power Core, 15 Dark Matter, 2 Shade Mask, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster V | thruster, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Momentum Thruster IV, 200 Ship Fragment, 28 Reinforced Hull Plate, 16 Power Core, 15 Dark Matter, 2 Shade Mask, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#thrusters
Adaptive Core IV | hybrid-generator, eternal | craft 14000000 Credits, 140000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Adaptive Core III, 200 Ship Fragment, 42 Reinforced Hull Plate, 20 Power Core, 20 Dark Matter, 2 Shade Mask, 4 Void Plate, 1 Abyssal Core | /wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-
Abyssal Drone | drone, eternal | craft 230000000 Credits, 2300000 Thulium, 14400 s | research 259200 s, 259200 science, 10 Dark Matter | 1 Master Drone, 1000 Ship Fragment, 280 Reinforced Hull Plate, 100 Power Core, 100 Dark Matter, 1 Flagship Log, 2 Listener Shard, 15 Void Plate, 4 Abyssal Core | /wiki/06-Items/Drones.md#available-drones
Rivet IV | rocket, eternal | craft 900000 Credits, 9000 Thulium, 600 s, x100 | research 36000 s, 36000 science, 10 Dark Matter | 100 Rivet III, 20 Ship Fragment, 7 Reinforced Hull Plate, 5 Dark Matter, 2 Void Alloy | /wiki/06-Items/Rockets.md#the-twelve-rockets
Lancet IV | rocket, eternal | craft 900000 Credits, 9000 Thulium, 600 s, x100 | research 36000 s, 36000 science, 10 Dark Matter | 100 Lancet III, 20 Ship Fragment, 7 Reinforced Hull Plate, 5 Dark Matter, 2 Void Alloy | /wiki/06-Items/Rockets.md#the-twelve-rockets
Ember IV | rocket, eternal | craft 900000 Credits, 9000 Thulium, 600 s, x100 | research 36000 s, 36000 science, 10 Dark Matter | 100 Ember III, 20 Ship Fragment, 7 Reinforced Hull Plate, 5 Dark Matter, 2 Void Alloy | /wiki/06-Items/Rockets.md#the-twelve-rockets
Scatter IV | rocket, eternal | craft 900000 Credits, 9000 Thulium, 600 s, x100 | research 36000 s, 36000 science, 10 Dark Matter | 100 Scatter III, 20 Ship Fragment, 7 Reinforced Hull Plate, 5 Dark Matter, 2 Void Alloy | /wiki/06-Items/Rockets.md#the-twelve-rockets

Void Alloy => Void Plate
Void Alloy => Abyssal Core
Void Alloy => Rivet IV
Void Alloy => Lancet IV
Void Alloy => Ember IV
Void Alloy => Scatter IV
Void Plate => Abyssal Lance
Void Plate => Damage Amp V
Void Plate => Crit Amp V
Void Plate => Penetration Amp V
Void Plate => Void Aegis Core
Void Plate => Capacity Shield Cell V
Void Plate => Absorption Shield Cell V
Void Plate => Hull Plating IV
Void Plate => Repair Drone V
Void Plate => Laser Optics VI
Void Plate => Engine IV
Void Plate => Impulse Thruster V
Void Plate => Momentum Thruster V
Void Plate => Adaptive Core IV
Void Plate => Abyssal Drone
Abyssal Core => Abyssal Lance
Abyssal Core => Void Aegis Core
Abyssal Core => Capacity Shield Cell V
Abyssal Core => Absorption Shield Cell V
Abyssal Core => Hull Plating IV
Abyssal Core => Repair Drone V
Abyssal Core => Laser Optics VI
Abyssal Core => Engine IV
Abyssal Core => Impulse Thruster V
Abyssal Core => Momentum Thruster V
Abyssal Core => Adaptive Core IV
Abyssal Core => Abyssal Drone
```


<!-- research-tree:end -->

## Варианты кораблей и слоты брони {#ship-technologies}

В семействе «Корабли» окна исследований вашего Skylab есть технологии двух видов, которые не являются изготовлением. Дерево выше их не показывает, потому что они открывают слот или переделку, а не предмет.

- **Слоты брони.** По одной технологии на каждый [слот брони](/wiki/06-Items/Hull-Plating.md#hull-plate-slots) четырёх кораблей, которые вы производите. Каждая идёт после предыдущей, а первая — после технологии самого корабля. В игре слоты корабля показаны одной карточкой с точкой на каждый слот.
- **Варианты кораблей.** По одной технологии на каждый [вариант](/wiki/03-Mechanics/Ship-Designs.md). Каждая требует технологию корабля и технологию Dark Matter Plate.

Их время, Dark Matter и итоги указаны на странице [Варианты кораблей](/wiki/03-Mechanics/Ship-Designs.md#the-technologies).

## Модули Skylab {#module-technologies}

В семействе Skylab вкладки исследований есть ещё один вид технологий, которые не являются крафтом: уровни **Модуля двигателей**, **Модуля обороны** и **Радарного модуля**, которые открывает пятнадцатый уровень Core. У каждого уровня своя технология, и построить его можно только после неё; первый уровень каждого модуля не требует Dark Matter, а следующие требуют всё больше. Дерево выше их не показывает, потому что они открывают уровень модуля, а не предмет. Их Dark Matter добавляется к итогам выше, а сумму считает статья [Dark Matter](/wiki/03-Mechanics/Dark-Matter.md). Их время и то, что делает каждый модуль, описаны в статье [Skylab](/wiki/03-Mechanics/Skylab.md).

## Пилот {#pilot-technologies}

В семействе Пилот вкладки исследований есть технологии, которые не являются крафтом: в Сборочном цехе они ничего не создают. Большинство из них — **постоянные бонусы** для вас. Дерево выше их не показывает, потому что они открывают бонус, а не предмет.

- **Сколько они стоят.** Помимо науки и Dark Matter бонус требует **кредиты и Thulium**. Центр забирает всё при начале исследования и возвращает всё, если вы отмените его до завершения.
- **Они остаются.** Как и остальные исследования, эти технологии сохраняются после вайпа, и их бонусы тоже.
- **По цепочке.** Каждый уровень требует предыдущий, а высокий уровень заменяет низкий: в таблице указан итог, который даёт каждый уровень, а не его прибавка.
- **Эффективные перекусы** (Кебаб, Пельмени, Бургер) добавляют корпус всем вашим кораблям в обеих конфигурациях.
- **Запечатанный чёрный ход** повышает лимит ракет в трюме для каждого вида, где бы вы их ни покупали, ни создавали и ни обменивали.
- **Добыча экскаватором** даёт [гигантскому экскаватору](/wiki/03-Mechanics/Giant-Excavator.md), который запускаете вы, долю, которую он сохраняет, пока не отдохнёт: каждый ящик, который он кладёт, содержит соответственно больше, и Thulium, и руды, кто бы ни начинал его следующие запуски, ни заправлял его и ни подбирал ящики. Экскаватор сохраняет наибольшую полученную долю: пилот с более высоким уровнем повышает её, более низкий уровень её никогда не снижает. Пульт управления экскаватора показывает долю, кто её дал и чей это запуск.
- **Теория поля** увеличивает долю каждого попадания, которую поглощают ваши щиты. Кораблю без щита это ничего не даёт.
- **Дремлющее знание** выплачивает очки вайпа за каждый уровень, когда его исследование завершается в Центре, и снова после каждого вайпа ([Как заработать очки вайпа](/wiki/03-Mechanics/Wipe-Timeline.md#earning-wipe-points)). Помимо предыдущего уровня, оно требует доли остальных изученных технологий (технологии семейства Пилот считаются, пять уровней «Дремлющего знания» — нет), как бы вы их ни получили; в таблице указана каждая доля и сколько это технологий.

<!-- research-pilot:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| Технология | Что даёт | Сначала нужна | Время исследования | Dark Matter | Кредиты | Thulium |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| Эффективные перекусы: Кебаб | +5 000 к корпусу всех ваших кораблей | – | 10 ч | 10 | 250 000 | 2 500 |
| Эффективные перекусы: Пельмени | +10 000 к корпусу всех ваших кораблей | Эффективные перекусы: Кебаб | 1 д | 20 | 1 000 000 | 10 000 |
| Эффективные перекусы: Бургер | +15 000 к корпусу всех ваших кораблей | Эффективные перекусы: Пельмени | 2 д | 30 | 3 500 000 | 35 000 |
| Запечатанный чёрный ход I | +25% к лимиту ракет в трюме | – | 6 ч | 5 | 100 000 | 1 000 |
| Запечатанный чёрный ход II | +50% к лимиту ракет в трюме | Запечатанный чёрный ход I | 10 ч | 10 | 300 000 | 3 000 |
| Запечатанный чёрный ход III | +100% к лимиту ракет в трюме | Запечатанный чёрный ход II | 1 д | 15 | 750 000 | 7 500 |
| Запечатанный чёрный ход IV | +150% к лимиту ракет в трюме | Запечатанный чёрный ход III | 2 д | 25 | 1 750 000 | 17 500 |
| Запечатанный чёрный ход V | +200% к лимиту ракет в трюме | Запечатанный чёрный ход IV | 3 д | 40 | 3 500 000 | 35 000 |
| Добыча экскаватором I | +20% к добыче экскаватора | – | 1 д | 10 | 500 000 | 5 000 |
| Добыча экскаватором II | +30% к добыче экскаватора | Добыча экскаватором I | 2 д | 20 | 1 500 000 | 15 000 |
| Добыча экскаватором III | +40% к добыче экскаватора | Добыча экскаватором II | 3 д | 30 | 4 000 000 | 40 000 |
| Теория поля I | +4% к поглощению щита | – | 1 д | 20 | 500 000 | 5 000 |
| Теория поля II | +7% к поглощению щита | Теория поля I | 2 д | 40 | 1 500 000 | 15 000 |
| Теория поля III | +10% к поглощению щита | Теория поля II | 3 д | 60 | 5 000 000 | 50 000 |
| Дремлющее знание I | +50 очков вайпа | 20% остальных технологий (30 из 146) | 1 ч | – | – | – |
| Дремлющее знание II | +50 очков вайпа | Дремлющее знание I; 40% остальных технологий (59 из 146) | 1 ч | – | – | – |
| Дремлющее знание III | +50 очков вайпа | Дремлющее знание II; 60% остальных технологий (88 из 146) | 1 ч | – | – | – |
| Дремлющее знание IV | +50 очков вайпа | Дремлющее знание III; 80% остальных технологий (117 из 146) | 1 ч | – | – | – |
| Дремлющее знание V | +50 очков вайпа | Дремлющее знание IV; 100% остальных технологий (146 из 146) | 1 ч | – | – | – |

<!-- research-pilot:end -->

## Все технологии {#all-the-technologies}

<!-- research-technologies:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| Технология | Сначала нужна | Класс | Время исследования | Наука | Dark Matter |
| :--- | :--- | :--- | ---: | ---: | ---: |
| [Impulse Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | – | A | 30 мин | 1 800 | – |
| [Impulse Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | [Impulse Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | B | 3 ч | 10 800 | – |
| [Impulse Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Impulse Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | C | 10 ч | 36 000 | 10 |
| [Momentum Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | – | A | 30 мин | 1 800 | – |
| [Momentum Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | [Momentum Thruster II](/wiki/06-Items/Propulsion.md#thrusters) | B | 3 ч | 10 800 | – |
| [Momentum Thruster IV](/wiki/06-Items/Propulsion.md#thrusters) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Momentum Thruster III](/wiki/06-Items/Propulsion.md#thrusters) | C | 10 ч | 36 000 | 10 |
| [Engine III](/wiki/06-Items/Propulsion.md#engines) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Engine II](/wiki/06-Items/Propulsion.md#engines) | B | 3 ч | 10 800 | – |
| [Absorption Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | – | A | 30 мин | 1 800 | – |
| [Absorption Shield Cell III](/wiki/06-Items/Shields.md#shield-cells) | [Absorption Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | B | 3 ч | 10 800 | – |
| [Absorption Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | [Absorption Shield Cell III](/wiki/06-Items/Shields.md#shield-cells), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10 ч | 36 000 | 10 |
| [Capacity Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | – | A | 30 мин | 1 800 | – |
| [Capacity Shield Cell III](/wiki/06-Items/Shields.md#shield-cells) | [Capacity Shield Cell II](/wiki/06-Items/Shields.md#shield-cells) | B | 3 ч | 10 800 | – |
| [Capacity Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells) | [Capacity Shield Cell III](/wiki/06-Items/Shields.md#shield-cells), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10 ч | 36 000 | 10 |
| [Heavy Shield Core](/wiki/06-Items/Shields.md#shield-cores) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | B | 3 ч | 10 800 | – |
| [Quantum Laser III](/wiki/06-Items/Lasers.md#lasers) | – | B | 3 ч | 10 800 | – |
| [Starfire-III](/wiki/06-Items/Lasers.md#lasers) | [Quantum Laser III](/wiki/06-Items/Lasers.md#lasers) | D | 1 д | 86 400 | 10 |
| [Helios Beam](/wiki/06-Items/Lasers.md#lasers) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Starfire-III](/wiki/06-Items/Lasers.md#lasers) | D | 1 д | 86 400 | 10 |
| [Damage Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Damage Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | C | 10 ч | 36 000 | 10 |
| [Crit Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Crit Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | C | 10 ч | 36 000 | 10 |
| [Laser Damage Booster II](/wiki/06-Items/Boosters.md#active-boosters) | – | B | 3 ч | 10 800 | – |
| [Shield Wall Booster II](/wiki/06-Items/Boosters.md#active-boosters) | – | B | 3 ч | 10 800 | – |
| [Hull Plating Booster II](/wiki/06-Items/Boosters.md#active-boosters) | – | B | 3 ч | 10 800 | – |
| [Master Drone](/wiki/06-Items/Drones.md#available-drones) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10 ч | 36 000 | – |
| [Paragon](/wiki/02-Ships/Paragon.md) | – | B | 6 ч | 21 600 | – |
| [Ironclad](/wiki/02-Ships/Ironclad.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 1 д | 86 400 | 10 |
| [Storm](/wiki/02-Ships/Storm.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 1 д | 86 400 | 10 |
| [Wraith](/wiki/02-Ships/Wraith.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 2 д | 172 800 | 10 |
| [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | – | D | 1 д | 86 400 | 10 |
| [N.I.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | – | B | 3 ч | 10 800 | – |
| [N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | D | 1 д | 86 400 | 10 |
| [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | – | A | 30 мин | 1 800 | – |
| [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | C | 10 ч | 36 000 | – |
| [Extra Slots CPU III](/wiki/06-Items/Extras.md#extra-slots-cpus) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | D | 1 д | 86 400 | 10 |
| [Base CPU I](/wiki/06-Items/Extras.md#base-cpus) | – | B | 3 ч | 10 800 | – |
| [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | [Base CPU I](/wiki/06-Items/Extras.md#base-cpus), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | C | 10 ч | 36 000 | – |
| [Jump CPU](/wiki/06-Items/Extras.md#jump-cpu) | [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | D | 1 д | 86 400 | 10 |
| [Auto-Repair CPU](/wiki/06-Items/Extras.md#auto-repair-cpu) | – | B | 6 ч | 21 600 | – |
| [Testudo Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10 ч | 36 000 | 5 |
| [Bodkin Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Asterism Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 д | 86 400 | 13 |
| [Asterism Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10 ч | 36 000 | 5 |
| [Gemini Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | D | 2 д | 172 800 | 20 |
| [Adamant Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10 ч | 36 000 | 5 |
| [Ballista Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Bodkin Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 д | 86 400 | 13 |
| [Stiletto Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Gemini Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 2 д | 172 800 | 20 |
| [Rampart Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Sanctum Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 2 д | 172 800 | 20 |
| [Sanctum Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Testudo Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 д | 86 400 | 13 |
| [Shrike Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Centurion Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | C | 10 ч | 36 000 | 5 |
| [Culler Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Shrike Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 д | 86 400 | 13 |
| [Redoubt Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Adamant Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 д | 86 400 | 13 |
| [Auger Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Gyre Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 д | 86 400 | 13 |
| [Cordon Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | [Redoubt Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | D | 1 д | 86 400 | 13 |
| [Centurion Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | C | 10 ч | 36 000 | 5 |
| [Gyre Formation](/wiki/03-Mechanics/Formations.md#the-sixteen-formations) | – | D | 1 д | 86 400 | 13 |
| [Damage Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | – | A | 30 мин | 1 800 | – |
| [Damage Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Damage Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | B | 3 ч | 10 800 | – |
| [Crit Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | – | A | 30 мин | 1 800 | – |
| [Crit Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Crit Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | B | 3 ч | 10 800 | – |
| [Penetration Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | – | A | 30 мин | 1 800 | – |
| [Penetration Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Penetration Amp II](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | B | 3 ч | 10 800 | – |
| [Penetration Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Penetration Amp III](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | C | 10 ч | 36 000 | 10 |
| [Hull Plating II](/wiki/06-Items/Hull-Plating.md#the-three-platings) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | D | 1 д | 86 400 | 25 |
| [Hull Plating III](/wiki/06-Items/Hull-Plating.md#the-three-platings) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Hull Plating II](/wiki/06-Items/Hull-Plating.md#the-three-platings) | D | 2 д | 172 800 | 40 |
| [Engine II](/wiki/06-Items/Propulsion.md#engines) | – | A | 30 мин | 1 800 | – |
| [Adaptive Core II](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | – | A | 30 мин | 1 800 | – |
| [Adaptive Core III](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | [Adaptive Core II](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | B | 3 ч | 10 800 | – |
| [Energetic Wall II](/wiki/06-Items/Extras.md#energetic-wall) | – | B | 6 ч | 21 600 | – |
| [P.E.T. Station I](/wiki/06-Items/Extras.md) | – | B | 3 ч | 10 800 | – |
| [P.E.T. Station II](/wiki/06-Items/Extras.md) | [P.E.T. Station I](/wiki/06-Items/Extras.md) | C | 10 ч | 36 000 | – |
| [P.E.T. Station III](/wiki/06-Items/Extras.md) | [P.E.T. Station II](/wiki/06-Items/Extras.md) | D | 1 д | 86 400 | – |
| [Auto-Rocket CPU](/wiki/06-Items/Extras.md#auto-rocket-cpu) | – | C | 10 ч | 36 000 | – |
| [Ultra Core](/wiki/06-Items/Lasers.md#laser-ammunition) | – | A | 30 мин | 1 800 | – |
| [Experimental Fusion Core](/wiki/06-Items/Lasers.md#laser-ammunition) | [Ultra Core](/wiki/06-Items/Lasers.md#laser-ammunition) | B | 4 ч | 14 400 | – |
| [Siphon Battery II](/wiki/06-Items/Lasers.md#siphon-battery) | – | A | 1 ч | 3 600 | – |
| [Antimatter Battery I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | [Siphon Battery II](/wiki/06-Items/Lasers.md#siphon-battery) | B | 3 ч | 10 800 | – |
| [Antimatter Battery II](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | [Antimatter Battery I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | C | 8 ч | 28 800 | – |
| [Dark Matter Ammo I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | – | A | 1 ч | 3 600 | – |
| [Dark Matter Ammo II](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | [Dark Matter Ammo I](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo) | B | 6 ч | 21 600 | – |
| [Lancet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30 мин | 1 800 | – |
| [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3 ч | 10 800 | – |
| [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30 мин | 1 800 | – |
| [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Rivet II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3 ч | 10 800 | – |
| [Ember II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30 мин | 1 800 | – |
| [Ember III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Ember II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3 ч | 10 800 | – |
| [Scatter II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | – | A | 30 мин | 1 800 | – |
| [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Scatter II](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 3 ч | 10 800 | – |
| [Freeze Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4 ч | 14 400 | – |
| [EMP Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4 ч | 14 400 | – |
| [Shield Breaker](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 6 ч | 21 600 | – |
| [Toxic Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4 ч | 14 400 | – |
| [Marking Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 4 ч | 14 400 | – |
| [Cooldown Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | C | 8 ч | 28 800 | – |
| [Gravitational N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | [N.U.K.E.](/wiki/06-Items/Rockets.md#the-craft-only-rockets) | D | 1 д | 86 400 | 10 |
| [Support Rocket](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets) | B | 6 ч | 21 600 | – |
| [Rocket Launcher II](/wiki/06-Items/Extras.md) | – | D | 2 д | 172 800 | – |
| [Rocket Launcher III](/wiki/06-Items/Extras.md) | [Rocket Launcher II](/wiki/06-Items/Extras.md) | D | 4 д | 345 600 | – |
| [Rocket Launcher IV](/wiki/06-Items/Extras.md) | [Rocket Launcher III](/wiki/06-Items/Extras.md) | D | 7 д | 604 800 | – |
| [Rocket Launcher V](/wiki/06-Items/Extras.md) | [Rocket Launcher IV](/wiki/06-Items/Extras.md) | D | 10 д | 864 000 | – |
| [Mine II](/wiki/06-Items/Extras.md#mine) | – | B | 3 ч | 10 800 | – |
| [Mine III](/wiki/06-Items/Extras.md#mine) | [Mine II](/wiki/06-Items/Extras.md#mine) | B | 6 ч | 21 600 | – |
| [Laser Optics I](/wiki/06-Items/Extras.md#laser-optics) | – | B | 3 ч | 10 800 | – |
| [Laser Optics II](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics I](/wiki/06-Items/Extras.md#laser-optics) | B | 6 ч | 21 600 | – |
| [Laser Optics III](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics II](/wiki/06-Items/Extras.md#laser-optics) | C | 10 ч | 36 000 | – |
| [Laser Optics IV](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics III](/wiki/06-Items/Extras.md#laser-optics) | D | 16 ч | 57 600 | – |
| [Laser Optics V](/wiki/06-Items/Extras.md#laser-optics) | [Laser Optics IV](/wiki/06-Items/Extras.md#laser-optics) | D | 1 д | 86 400 | – |
| [Miyuki](/wiki/02-Ships/Miyuki.md) | [Paragon](/wiki/02-Ships/Paragon.md) | D | 1 д | 86 400 | 10 |
| [Miyuki II](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki](/wiki/02-Ships/Miyuki.md) | D | 1 д | 86 400 | 10 |
| [Miyuki III](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki II](/wiki/02-Ships/Miyuki.md) | D | 1 д | 86 400 | 10 |
| [Miyuki IV](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki III](/wiki/02-Ships/Miyuki.md) | D | 2 д | 172 800 | 10 |
| [Miyuki V](/wiki/02-Ships/Miyuki.md) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Miyuki IV](/wiki/02-Ships/Miyuki.md) | D | 2 д | 172 800 | 10 |
| [Organic Scanner I](/wiki/06-Items/Extras.md) | – | A | 30 мин | 1 800 | – |
| [Organic Scanner II](/wiki/06-Items/Extras.md) | [Organic Scanner I](/wiki/06-Items/Extras.md) | B | 2 ч | 7 200 | – |
| [Plating Bar](/wiki/03-Mechanics/Research.md) | – | D | 15 ч | 20 000 | – |
| [Shield Block](/wiki/03-Mechanics/Research.md) | – | D | 15 ч | 20 000 | – |
| [Absorber T](/wiki/03-Mechanics/Research.md) | – | D | 17 ч | 22 400 | – |
| [Shield Pip](/wiki/03-Mechanics/Research.md) | – | B | 3 ч | 4 000 | – |
| [Focus Lens](/wiki/03-Mechanics/Research.md) | – | D | 16 ч | 21 600 | – |
| [Crit Coil](/wiki/03-Mechanics/Research.md) | – | D | 18 ч | 24 000 | – |
| [Penetrator](/wiki/03-Mechanics/Research.md) | – | C | 10 ч | 13 800 | – |
| [Drive Line](/wiki/03-Mechanics/Research.md) | – | C | 10 ч | 13 800 | – |
| [Loop Engine](/wiki/03-Mechanics/Research.md) | – | D | 17 ч | 22 400 | – |
| [Evasion Fin](/wiki/03-Mechanics/Research.md) | – | D | 11 ч | 14 400 | – |
| [Flux Cell](/wiki/03-Mechanics/Research.md) | – | D | 15 ч | 20 000 | – |
| [Mender](/wiki/03-Mechanics/Research.md) | – | D | 18 ч | 24 000 | – |
| [Regen Coil](/wiki/03-Mechanics/Research.md) | – | C | 7 ч | 8 800 | – |
| [Aura Bar](/wiki/03-Mechanics/Research.md) | – | D | 15 ч | 20 000 | – |
| [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | – | D | 1 д | 86 400 | 10 |
| [Void Plate](/wiki/06-Items/Resources.md#void-plate) | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | D | 1 д | 86 400 | 10 |
| [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core) | [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | D | 1 д | 86 400 | 10 |
| [Abyssal Lance](/wiki/06-Items/Lasers.md#lasers) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Helios Beam](/wiki/06-Items/Lasers.md#lasers), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2 д | 172 800 | 10 |
| [Damage Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Damage Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 д | 86 400 | 10 |
| [Crit Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Crit Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 д | 86 400 | 10 |
| [Penetration Amp V](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-) | [Penetration Amp IV](/wiki/06-Items/Lasers.md#laser-amplifiers-amps-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 д | 86 400 | 10 |
| [Void Aegis Core](/wiki/06-Items/Shields.md#shield-cores) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Heavy Shield Core](/wiki/06-Items/Shields.md#shield-cores), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2 д | 172 800 | 10 |
| [Capacity Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Capacity Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 д | 86 400 | 10 |
| [Absorption Shield Cell V](/wiki/06-Items/Shields.md#shield-cells) | [Absorption Shield Cell IV](/wiki/06-Items/Shields.md#shield-cells), [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 д | 86 400 | 10 |
| [Hull Plating IV](/wiki/06-Items/Hull-Plating.md#the-three-platings) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Hull Plating III](/wiki/06-Items/Hull-Plating.md#the-three-platings), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2 д | 172 800 | 10 |
| [Repair Drone V](/wiki/06-Items/Extras.md#repair-drones) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 д | 86 400 | 10 |
| [Laser Optics VI](/wiki/06-Items/Extras.md#laser-optics) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Laser Optics V](/wiki/06-Items/Extras.md#laser-optics), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 3 д | 259 200 | 10 |
| [Engine IV](/wiki/06-Items/Propulsion.md#engines) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Engine III](/wiki/06-Items/Propulsion.md#engines), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 2 д | 172 800 | 10 |
| [Impulse Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Impulse Thruster IV](/wiki/06-Items/Propulsion.md#thrusters), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 д | 86 400 | 10 |
| [Momentum Thruster V](/wiki/06-Items/Propulsion.md#thrusters) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Momentum Thruster IV](/wiki/06-Items/Propulsion.md#thrusters), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 д | 86 400 | 10 |
| [Adaptive Core IV](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Adaptive Core III](/wiki/06-Items/Shields.md#hybrid-generators-adaptive-cores-), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 1 д | 86 400 | 10 |
| [Abyssal Drone](/wiki/06-Items/Drones.md#available-drones) | [Abyssal Core](/wiki/06-Items/Resources.md#abyssal-core), [Master Drone](/wiki/06-Items/Drones.md#available-drones), [Void Plate](/wiki/06-Items/Resources.md#void-plate) | D | 3 д | 259 200 | 10 |
| [Rivet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Rivet III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10 ч | 36 000 | 10 |
| [Lancet IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Lancet III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10 ч | 36 000 | 10 |
| [Ember IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Ember III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10 ч | 36 000 | 10 |
| [Scatter IV](/wiki/06-Items/Rockets.md#the-twelve-rockets) | [Scatter III](/wiki/06-Items/Rockets.md#the-twelve-rockets), [Void Alloy](/wiki/06-Items/Resources.md#void-alloy) | C | 10 ч | 36 000 | 10 |

Классы по времени исследования:

| Класс | Время исследования | Технологий | Одна за другой | Наука | Dark Matter |
| :--- | :--- | ---: | ---: | ---: | ---: |
| A | от 30 мин до 1 ч | 18 | 10 ч | 36 000 | 0 |
| B | от 2 ч до 6 ч | 39 | 6 д 1 ч | 515 200 | 0 |
| C | от 7 ч до 10 ч | 27 | 10 д 23 ч | 886 000 | 135 |
| D | от 11 ч до 10 д | 63 | 93 д 5 ч | 7 696 800 | 559 |
| Все |  | 147 | 110 д 15 ч | 9 134 000 | 694 |

Если исследовать одну за другой, всё дерево займёт 110 д 15 ч. С бустом, включённым всё время, — 55 д 7 ч 30 мин; для этого нужно бустов: 56, Thulium: 280 000. Науки уходит столько же.

<!-- research-technologies:end -->

## CPU {#the-cpus}

Новые CPU тоже исследуются здесь, а затем создаются в Сборочном цехе. Та же таблица и те же примечания есть на странице [Устройства](/wiki/06-Items/Extras.md#research-cpus).

<!-- research-cpus:begin -->
<!-- Generated from server/Resources/{Research,CpuConfig,SkylabConfig}.json and Data/Seeds/{items,recipes}.json by scripts/research-wiki.sh: don't edit by hand. -->

| CPU | Время исследования | Сначала нужна | Thulium на создание | Время создания |
| :--- | :--- | :--- | ---: | ---: |
| [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | 30 мин | – | 12 000 | 5 мин |
| [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | 10 ч | [Extra Slots CPU I](/wiki/06-Items/Extras.md#extra-slots-cpus) | 30 000 | 10 мин |
| [Extra Slots CPU III](/wiki/06-Items/Extras.md#extra-slots-cpus) | 1 д | [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate), [Extra Slots CPU II](/wiki/06-Items/Extras.md#extra-slots-cpus) | 75 000 | 15 мин |
| [Base CPU I](/wiki/06-Items/Extras.md#base-cpus) | 3 ч | – | 8 000 | 5 мин |
| [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | 10 ч | [Base CPU I](/wiki/06-Items/Extras.md#base-cpus), [Dark Matter Plate](/wiki/06-Items/Resources.md#dark-matter-plate) | 20 000 | 10 мин |
| [Jump CPU](/wiki/06-Items/Extras.md#jump-cpu) | 1 д | [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | 40 000 | 15 мин |
| [Auto-Repair CPU](/wiki/06-Items/Extras.md#auto-repair-cpu) | 6 ч | – | 15 000 | 10 мин |
| [Energetic Wall II](/wiki/06-Items/Extras.md#energetic-wall) | 6 ч | – | 600 | 2 мин |
| [Auto-Rocket CPU](/wiki/06-Items/Extras.md#auto-rocket-cpu) | 10 ч | – | 20 000 | 15 мин |
| [Mine II](/wiki/06-Items/Extras.md#mine) | 3 ч | – | 200 | 2 мин |
| [Mine III](/wiki/06-Items/Extras.md#mine) | 6 ч | [Mine II](/wiki/06-Items/Extras.md#mine) | 400 | 5 мин |
| [Organic Scanner I](/wiki/06-Items/Extras.md) | 30 мин | – | 10 000 | 10 мин |
| [Organic Scanner II](/wiki/06-Items/Extras.md) | 2 ч | [Organic Scanner I](/wiki/06-Items/Extras.md) | 20 000 | 15 мин |

Ни один не продаётся в магазине: исследуйте технологию, затем создайте CPU в Сборочном цехе. Наведите курсор на CPU в его дереве, чтобы увидеть, что для него требует Сборочный цех.

### Extra Slots CPUs

- **Что они делают.** Extra Slots CPU I, II и III добавляют каждому кораблю слоты устройств: 3, 5 и 7; всего получается 6, 8 и 10 у корабля, у которого уже есть 3, и 5, 7 и 9 у корабля, у которого уже есть 2. Более высокий CPU заменяет предыдущий: II не прибавляется к I.
- **Устанавливается, а не носится.** Extra Slots CPU — не предмет: когда вы забираете его в Сборочном цехе, он устанавливается в ваш Skylab, действует на каждый корабль в обеих конфигурациях и не занимает слот. Остаётся после вайпа.
- **По порядку.** Создавайте их один за другим: II — только когда установлен I, III — только когда установлен II; до тех пор Сборочный цех подскажет, какой установить сначала. Все три стоят 117 000 Thulium: 12 000, 30 000 и 75 000.

### Jump CPU

- **Что делает.** Прыгает на вашем корабле в любой корпоративный сектор вашего мира — и вашей корпорации, и других, включая их домашние секторы (`M`, `T` и `G`, секторы с 1 по 4) — за **500 Thulium** за прыжок. Число использований не ограничено: платите только Thulium. В Опасный сектор (`DS`) и в нейтральный сектор (`N`) не ведёт никогда.
- **Прыжок.** Нажмите слот JMP, выберите сектор на карте «Звёздная система» и подтвердите: корабль заряжается 5 с, затем прибывает к вратам этого сектора под защитой, как после любого прыжка через врата. После прибытия CPU остывает 30 с.
- **Не в бою.** Нельзя начать в течение 10 с после выстрела или попадания, а выстрел или попадание во время зарядки отменяют прыжок; тогда ничего не списывается. Прыгать в маскировке нельзя.
- **Не из нейтрального сектора:** пилот в нейтральном секторе или без корпорации не может пользоваться им.
- Он может вывести из Опасного сектора, если вы не в бою.

### Base CPUs

- **Что делают.** Телепортируют ваш корабль на базу вашей корпорации, в безопасную зону вокруг её станции (`M-1`, `T-1` или `G-1`, сектор с Mission Control) без затрат Thulium. Запускаются со слота BSE на панели.
- **Не в бою.** Зарядка — 10 с, одинаковая для обоих. Нельзя начать в течение 10 с после выстрела или попадания, в маскировке или когда вы уже в безопасной зоне своей базы, а выстрел или попадание во время зарядки её отменяют.

| CPU | Использований | Перезарядка |
| :--- | ---: | ---: |
| [Base CPU I](/wiki/06-Items/Extras.md#base-cpus) | 10 | 10 мин |
| [Base CPU II](/wiki/06-Items/Extras.md#base-cpus) | 25 | 5 мин |

- **Расходуется, не перезаряжается.** Каждое использование тратит одно из использований CPU, а CPU без использований исчезает: создайте новый. Если установлены оба, первым расходуется лучший (II).

### Auto-Repair CPU

- **Что делает.** Сам выпускает Repair Drone, установленный в ваших слотах устройств, всякий раз, когда вы могли бы выпустить его вручную: корпус не полон, дрон ещё не выпущен и с последнего попадания прошло 10 с. Порог корпуса настраивать не нужно.
- Занимает собственный слот устройств и ничего не делает без Repair Drone в слоте устройств той же конфигурации. Repair Drone из слота способностей он никогда не выпускает (это кнопка Emergency Repair).
- **Если вы остановите дрон вручную,** CPU не трогает его, пока корпус снова не станет полным или пока вы сами не выпустите дрон.

### Auto-Rocket CPU

- **Что делает.** Пока она включена и вы в бою (ваши лазеры нацелены на пришельца, вражеского пилота или астероид), она сама выпускает вашу активную ракету, последнюю из выпущенных, по этой цели всякий раз, когда нажатие клавиши «Пуск ракеты» сработало бы: таймер ракет готов и у вас осталась хотя бы одна. Сервер проверяет каждый пуск так же, как ваши. По астероиду она тратит ракеты так же, как по кораблю, поэтому выключайте её, пока вы только добываете руду.
- **Переключатель.** Установите её в слот «Устройства» и нажмите её слот ARL, чтобы включить или выключить (сначала она выключена). Состояние сохраняется, в том числе при новом входе в игру. Слот показывает «ВКЛ» или «ВЫКЛ» и вспыхивает, когда CPU стреляет.
- **Чего она не делает никогда.** Она никогда не выбирает цель, не стреляет из безопасной зоны и в маскировке, и не выпускает N.U.K.E. и N.I.K.E. Ракета, которую вы выпустили сами, всегда срабатывает. Если 3 мин. нет ни нажатий клавиш, ни щелчков, ни движения мыши, она ждёт, пока вы что-нибудь сделаете.
- **Ракеты кончились.** Она скажет об этом один раз и снова начнёт стрелять, как только они появятся.


<!-- research-cpus:end -->
