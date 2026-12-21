<!-- wiki-i18n source: 74bb4fdfd85c5479 -->
<!-- wiki-i18n title: Соло-врата -->
# Соло-врата {#solo-gates}

<!-- wiki-search: solo gates; solo gate; gate; gates; galaxy gates; rift; rifts; alpha rift; beta breach; gamma foundry; delta siege; omega vault; chrono gate; chrono-gate; materializer; energy materializer; scan; spin; gate part; gate parts; guarantee; pity; consolation; wave; waves; nuke wave; skip; boss; lives; resume; abandon; speedrun; no death; challenge; achievement; thulium cap; davidski's nightmare; nightmare; evil davidski; angry davidski; evil ships; golden ships; соло-врата; врата; галактические врата; часть врат; части врат; энергетический материализатор; попытка; гарантия; волна; волны; жизни; продолжить; сдаться; без смертей; испытание; достижение; лимит thulium; корабли evil; золотые корабли; davidski в ярости -->

**Соло-врата** — это пять врат из Галактических врат, которые вы проходите в одиночку: **Alpha Rift**, **Beta Breach**, **Gamma Foundry**, **Delta Siege** и **Omega Vault**. Каждые из них — отдельная пустая арена, где волны пришельцев идут на вас одна за другой, а в конце ждёт босс. **Davidski's Nightmare** — шестые врата, стоящие особняком от этих пяти: их волны состоят не из пришельцев, а из **кораблей Evil**, кораблей игры, которые летят против вас, и это самые дорогие для постройки врата. Врата строятся из **частей**, которые вы находите, запуская Энергетический материализатор за Thulium, а победа приносит кредиты, Thulium, опыт, честь, руду, пластины и боеприпасы.

Соло-врата — не [клановое подземелье](/wiki/03-Mechanics/Dungeons.md). Подземелье — это лабиринт, который клан открывает для группы, с Полководцем в конце; соло-врата — арена, в которой только вы, и никто другой не может войти туда с вами. У двух режимов отдельные правила, выплаты и ограничения. На странице Галактических врат есть и **Chrono-Gate**: это не место для полёта, а врата, которые открывают ваш [Транспортный тайник](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-) на время вайпа; его части находятся теми же попытками.

## Кратко {#at-a-glance}

<!-- solo-glance:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

- **Врата**: 7: Chrono-Gate и 6 соло-врат, Alpha Rift, Beta Breach, Gamma Foundry, Delta Siege, Omega Vault и Davidski's Nightmare
- **Попытка**: 100 Thulium за попытку, и 1, 5, 10, 100 или 1 000 попыток за раз
- **Шанс части**: 13% за попытку, в любой категории, которую вы сканируете. Часть принадлежит одним из врат этой категории, все выпадают с равной вероятностью: Chrono-Gate один получает всё, Alpha Rift, Beta Breach и Gamma Foundry получают по 4,33%, а Delta Siege и Omega Vault получают по 6,5%. Когда Chrono-Gate собран, в его категории больше нечего сканировать
- **Гарантия**: После 24 попыток подряд без части шанс растёт с каждой попыткой, а после 47 следующая попытка всегда находит часть. Часть любых врат начинает отсчёт заново
- **Жизни**: 3 за заход; каждая смерть отнимает одну
- **Обратный отсчёт**: 5 с перед каждой волной, в том числе первой и волной босса. У волны нет таймера, и у забега тоже
- **Арена**: Открытое пространство 8 000 × 6 000 единиц без скал, и вы в нём один. В мире их 16, и когда все заняты, войти нельзя
- **Пришельцев одновременно**: Одновременно живы не более 60 из волны и 250 в необязательной волне. Остальные ждут места
- **Боссы**: Босс не получает урона 3 с при смене фазы
- **Лимит Thulium**: Врата возвращают не более 50% Thulium, потраченного вами на попытки. Остальное обрезается, и результат сообщает, сколько

<!-- solo-glance:end -->

## Поиск частей врат {#finding-gate-parts}

Откройте страницу **Галактических врат** и запустите Энергетический материализатор. Каждая попытка оплачивается Thulium и находит не больше одной части. Сначала выберите **категорию**: **Chrono-Gate**, **Alpha–Gamma** (Alpha Rift, Beta Breach и Gamma Foundry), **Delta–Omega** (Delta Siege и Omega Vault) или **Davidski's Nightmare** — у этих врат своя отдельная категория. Шанс найти часть одинаков в каждой категории, а часть принадлежит одним из врат выбранной категории, все выпадают с равной вероятностью. Чтобы построить врата, нужно определённое число их частей, и части ваши, пока вы их не используете. Попытка без части не пропадает: она выплачивает приз ([ниже](#a-spin-without-a-part)). Каждая попытка оплачивается. Когда Chrono-Gate собран, его пункт закрыт, потому что в нём больше нечего искать, а две другие категории сохраняют свой шанс, так что часть соло-врат стоит одинаково с ним и без него.

В таблице указана стоимость каждых врат в частях и сколько они стоят в среднем **с гарантией**, если сканировать категорию, в которой эти врата (попытка — лотерея, поэтому удачливый пилот платит меньше, а неудачливый больше, вплоть до самой длинной серии попыток, которую допускает гарантия).

<!-- solo-parts:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Врата | Частей для открытия | Шанс части за попытку | Попыток в среднем | Thulium в среднем |
| :--- | ---: | ---: | ---: | ---: |
| **Chrono-Gate** | 13 | 13% | 99 | 9 851 |
| **Alpha Rift** | 14 | 4,33% | 318 | 31 825 |
| **Beta Breach** | 33 | 4,33% | 750 | 75 016 |
| **Gamma Foundry** | 68 | 4,33% | 1 546 | 154 579 |
| **Delta Siege** | 96 | 6,5% | 1 455 | 145 486 |
| **Omega Vault** | 119 | 6,5% | 1 803 | 180 343 |
| **Davidski's Nightmare** | 238 | 13% | 1 803 | 180 343 |

<!-- solo-parts:end -->

Части Chrono-Gate обнуляются при вайпе, и вы находите их заново каждый сезон. **Части соло-врат остаются**, как и счётчик гарантии и запись о том, сколько вы потратили на попытки и сколько вернули врата; вайп не забирает ничего из этого ([Врата и вайп](#gates-and-the-wipe)).

### Попытка без части {#a-spin-without-a-part}

Большинство попыток не находит части. Каждая из них выплачивает один приз, выбранный по шансам ниже: лазерные боеприпасы второго множителя или выше, стопку ракет второго или третьего уровня и время от времени [особый предмет](/wiki/06-Items/Special-Items.md) или [контейнер](/wiki/06-Items/Containers.md). Приз, который нельзя выдать (например, особые предметы или контейнеры отключены), тем же броском превращается в стопку боеприпасов или ракет, так что попытка никогда не платит меньше своей таблицы. Приз заметно дешевле стоимости попытки: врата — сток для Thulium.

<!-- solo-prizes:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Награда | Шанс за попытку |
| :--- | ---: |
| Контейнер: Chroma Archive | 0,01% |
| Особый предмет: Magic Hammer | 0,2% |
| Особый предмет: Schematics | 0,2% |
| Особый предмет: Philosopher's Stone | 0,2% |
| Особый предмет: Forger's Seal | 0,2% |
| Особый предмет: Workforce Contract | 0,2% |
| Особый предмет: Tinkerer's Badge | 0,1% |
| Лазерные боеприпасы: Advanced Plasma ×75 | 12,88% |
| Лазерные боеприпасы: Antimatter Battery I ×62 | 8,59% |
| Лазерные боеприпасы: Ultra Core ×40 | 8,59% |
| Лазерные боеприпасы: Antimatter Battery II ×29 | 4,29% |
| Лазерные боеприпасы: Dark Matter Ammo I ×31 | 4,29% |
| Лазерные боеприпасы: Experimental Fusion Core ×17 | 2,15% |
| Лазерные боеприпасы: Dark Matter Ammo II ×17 | 2,15% |
| Ракеты: Lancet II ×4 | 8,59% |
| Ракеты: Rivet II ×4 | 8,59% |
| Ракеты: Ember II ×4 | 8,59% |
| Ракеты: Scatter II ×4 | 8,59% |
| Ракеты: Lancet III ×1 | 2,15% |
| Ракеты: Rivet III ×1 | 2,15% |
| Ракеты: Ember III ×1 | 2,15% |
| Ракеты: Scatter III ×1 | 2,15% |

<!-- solo-prizes:end -->

## Вход {#going-in}

Врата вы **строите** на странице Галактических врат и **прыгаете** в них через их портал. Строить можно со станции, с пристыкованным кораблём, и в полёте тоже: **окно Галактических врат**, которое открывает кнопка врат на панели инструментов, запускает скан, строит и выбирает пункт назначения так же, как страница. Для этого нужны:

- части врат: они забираются **один раз, при постройке**, а отказ в постройке ничего не забирает;
- эти врата ещё не построены: можно держать построенными **все** врата сразу, по порталу у каждых, а играть по одним за раз; построенные врата проходят через их портал или бросают, прежде чем строить их снова;
- домашний сервер (врата строятся только на домашнем сервере: на региональном сервере сначала возвращайтесь на базу).

Построенные врата стоят в вашем **домашнем секторе** (`M-1`, `T-1` или `G-1`, по вашей корпорации) в виде портала с их названием, а страница Галактических врат подскажет, где он. **Нажмите «Играть», подлетите к порталу и прыгните** в него, как в любой портал. При входе в вашем мире должен быть свободный разлом: в каждом мире их определённое число, и когда все заняты, вы ждёте. Вы видите только **свои** врата: порталы врат других пилотов в том же секторе вам не показываются. Все пять врат можно **построить одновременно**, у каждых свой портал, а играете вы по одним за раз: **пока вы на арене, ни один из ваших порталов не стоит**, а когда вы выходите, они возвращаются.

**На региональных серверах (Singapore, US East).** Построенные врата проходят и там. Их портал стоит в вашем домашнем секторе на региональном сервере так же, как на домашнем, и при прибытии вас об этом предупредят. **Прыгните в него, и вы попадёте на арену этого сервера** — с его задержкой, а не с задержкой домашнего. На региональном сервере в каждом мире всего **две арены**, на домашнем их гораздо больше: когда обе заняты, вы ждёте, как ждёте свободный разлом на домашнем сервере. Домашний сервер остаётся единственным местом, где хранятся ваш забег, ваши части и ваша оплата: оплата попадает в ваш кошелёк, когда домашний сервер подсчитал забег, через несколько секунд после его конца, а **кошелёк в окне полёта догоняет, когда вы стыкуетесь**. В следующий забег вы войдёте только после того, как прошлый подсчитан. Забег, который вы покинули на арене, возобновляется через портал; чтобы отказаться от него, сделайте это на арене или на станции. Если арена регионального сервера отключена, его портал вместо этого вернёт вас на домашний сервер, где вы войдёте во врата, как описано выше. Что ещё работает на региональном сервере, описано в разделе [Серверы](/wiki/03-Mechanics/Servers.md).

Вы приземляетесь один посреди пустой арены. Никто не может напасть на вас там, а Jump CPU и Base CPU не работают.

## Как проходит забег {#how-a-run-goes}

1. **Перед каждой волной идёт обратный отсчёт**, в том числе перед первой и перед волной босса. У волны нет таймера, и у забега тоже: он длится, сколько вам нужно.
2. **Волна** появляется на кольце вокруг вас и летит на вас в темпе врат. Одновременно живо лишь определённое их число, остальные ждут места. Она заканчивается, когда гибнет её последний пришелец.
3. **Ваш прогресс сохраняется после каждой волны.** Если вы уйдёте, начатая волна начнётся заново целиком, когда вы вернётесь.
4. **Необязательная волна** — огромная волна Seeker, и у Delta Siege и Omega Vault есть по одной. Во время её обратного отсчёта её можно пропустить: тогда она считается пройденной и **ничего** не платит. Если вы сражаетесь с ней, её убийства оплачиваются как убийства любой волны.
5. **Последняя волна — босс.** Он меняет фазу по мере падения корпуса и при каждой смене на мгновение неуязвим. Когда босс погибает, забег пройден, и награда выплачивается сразу.

**Жизни.** Смерть стоит одной жизни и отправляет вас на базу, как любая другая смерть; забег ждёт вас, и часы не идут. Пока забег открыт, а вы вне арены, **портал каждых построенных вами врат стоит в домашнем секторе**, и прыжок в любой из них возвращает вас на сохранённую волну с оставшимися жизнями, как **Продолжить**; новых частей он не требует. Когда последняя жизнь потеряна, заход заканчивается, но забег остаётся открытым на последней пройденной волне, а повторный вход восполняет жизни. **Выход**, отключение от игры или смена мира ставят забег на паузу, не отнимая жизнь. Перезапуск сервера тоже сохраняет ваш забег открытым. **Сдаться** значит бросить забег: его части пропадают, а убитые вами пришельцы оплачиваются как есть. **Продолжить** работает только из летящего корабля: после смерти его кнопка на экране результата ждёт, со строкой о причине, пока вы не возродитесь. Возродившийся корабль возвращается с ограниченным корпусом; когда корпус меньше половины, экран результата предупреждает, а **Продолжить** всё равно вернёт вас как есть. Ремонтные корабли на вашей базе чинят вас внутри своей ауры.

Каждый мир сражается с одними и теми же вратами: сила и выплаты пришельцев не зависят от мира, в котором вы летите.

### Волны {#the-waves}

Пришельцы — те же, что в игре (Seeker, Phantasm, Bulwark, Goombah и Crystalys), которых врата делают прочнее или слабее. Волны **Davidski's Nightmare** вместо этого состоят из **кораблей Evil**: по одному на каждый корпус, на котором может летать пилот, в окраске Роя Dormant. Сначала идут малые корпуса, и каждая волна приносит их больше и крупнее, вплоть до последней волны перед боссом. Корабль Evil несёт то же, что корабль пилота: лазеры, **ракету**, которую он выпускает по вам каждые несколько секунд, и **ремонтный дрон**, который чинит его корпус, пока по нему ничего не попадает, так что корабль, оставленный в покое, восстанавливается. Плановое время — то, на что рассчитаны врата для пилота с начальным уровнем Лазерной техники ([Навыки пилота](/wiki/03-Mechanics/Pilot-Skills.md)); пилот, прокачавший Лазерную технику, закончит раньше.

Некоторые волны приносят **рой**: босса-NPC игры (Boss Seeker, Boss Phantasm, Boss Goombah или Boss Crystalys) с его стражами, которые атакуют одной группой. Каждый корабль роя входит в свою волну, и волна заканчивается, когда погибает последний из них. Они платят так же, как остальные корабли волны, по цифрам из [таблицы пришельцев](#the-aliens). **Босс-NPC роняет добычу так же, как в секторах игры**: руду, пластины, боеприпасы и ракеты (что роняет каждый, написано на [страницах роёв](/wiki/05-Swarms/Swarms.md)). Во вратах нет ящика, который нужно подбирать: добыча приходит вместе с выплатой, прямо в инвентарь, и один раз за забег, как и выплата. Его стражи ничего не роняют, ни во вратах, ни в секторах, и не лечат своего босса, и не возвращаются. Таблица ниже говорит, в каких волнах каждых врат приходит рой.

<!-- solo-waves:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Врата | Волны, включая волну босса | Пришельцы в волнах | Боссы-NPC и рои | Босс | Плановое время |
| :--- | ---: | :--- | :--- | :--- | :--- |
| **Alpha Rift** | 10 | 44 Seeker, 140 Phantasm | волна 5: 1 Seeker Swarm, 1 Phantasm Swarm | Enhanced Phantasm | от 10 до 15 мин |
| **Beta Breach** | 14 | 64 Seeker, 158 Phantasm, 80 Bulwark, 20 Goombah | волна 4: 2 Seeker Swarm; волна 9: 1 Phantasm Swarm | Enhanced Bulwark | от 15 до 25 мин |
| **Gamma Foundry** | 18 | 78 Phantasm, 117 Bulwark, 91 Goombah, 8 Crystalys | волна 4: 1 Phantasm Swarm; волна 9: 1 Goombah Swarm; волна 14: 1 Goombah Swarm | Elite Crystalys | от 25 до 35 мин |
| **Delta Siege** | 22 | 250 Seeker, 200 Phantasm, 141 Bulwark, 130 Goombah, 12 Crystalys | волна 5: 2 Phantasm Swarm; волна 10: 2 Goombah Swarm; волна 15: 1 Goombah Swarm; волна 20: 1 Crystalys Swarm | Siege Construct | от 35 до 45 мин |
| **Omega Vault** | 26 | 250 Seeker, 236 Phantasm, 170 Bulwark, 174 Goombah, 25 Crystalys | волна 6: 1 Goombah Swarm; волна 11: 2 Goombah Swarm; волна 16: 1 Crystalys Swarm; волна 22: 1 Phantasm Swarm | Omega Guardian | от 50 до 60 мин |
| **Davidski's Nightmare** | 13 | 50 Evil Protos, 66 Evil Kitefin, 31 Evil Ostirion, 19 Evil Nomad, 22 Evil Paragon, 7 Evil Storm, 8 Evil Wraith, 2 Evil Ironclad |  | Evil Davidski | от 45 до 60 мин |

- **Delta Siege**: волна 18 (250 Seeker) необязательная: её можно пропустить, пока идёт её обратный отсчёт, и она ничего не платит
- **Omega Vault**: волна 17 (250 Seeker) необязательная: её можно пропустить, пока идёт её обратный отсчёт, и она ничего не платит; волны с 22 по 24 элитные, с корпусом, щитом и уроном ×1,5

<!-- solo-waves:end -->

### Боссы {#the-bosses}

Босс — увеличенный корабль пришельца со своими корпусом, щитом и залпом, которые не меняют никакие настройки врат или мира. Фаза начинается, когда корпус босса падает до цифры в таблице: его щит может быть выставлен заново, залп или весь урон меняются, и он может начать приём. Каждый приём объявляется: круг, кольцо или метка на вашем корабле показывают его за мгновение до удара. Пришельцы, которых вызывает босс, ничего не платят и ничего не роняют. Приём, который уже начался, когда босс меняет фазу, не отменяется: он падает так, как был объявлен. Круг, кольцо или метеор бьёт по вам и под маскировкой, и в окне вашего EMP, а маскировка заканчивается от удара; спасает только защита возрождения.

**Evil Davidski**, босс Davidski's Nightmare, летает на собственном Ironclad Davidski, окрашенном в более тёмное золото. Он выпускает Dormant Lance — управляемые ракеты, которые преследуют вас на большом расстоянии, — и сражается метеорами, кольцом и вызываемыми им кораблями Evil. На трети корпуса он становится **DAVIDSKI В ЯРОСТИ**: звучит его мелодия, он бьёт сильнее, и вокруг него появляется **золотой корабль каждого корабля игры**. Пока жив хотя бы один из золотых кораблей, ему вообще нельзя нанести урон: ваши лазеры и ракеты не могут его захватить, и ничто из того, что вы делаете, не затрагивает его корпус или щит, поэтому сначала вы прорубаетесь через них. Когда падает последний, защита исчезает навсегда. В начале каждой волны он насмехается над вами из собственного окна. Его убийство засчитывается как убийство Davidski для заданий, которые его требуют, во вратах так же, как в Опасных секторах. Игра, которая не обновлена, не показывает эти врата.

<!-- solo-bosses:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Босс | Врата | Корпус | Щит | Лазерный залп |
| :--- | :--- | ---: | ---: | ---: |
| **Enhanced Phantasm** | Alpha Rift | {{guide:vitals.hull@Enhanced Phantasm}} | {{guide:vitals.shield@Enhanced Phantasm}} | {{guide:vitals.dps*0.9007633587786259~1.099236641221374@Enhanced Phantasm}} |
| **Enhanced Bulwark** | Beta Breach | {{guide:vitals.hull@Enhanced Bulwark}} | {{guide:vitals.shield@Enhanced Bulwark}} | {{guide:vitals.dps*0.9019607843137255~1.0980392156862746@Enhanced Bulwark}} |
| **Elite Crystalys** | Gamma Foundry | {{guide:vitals.hull@Elite Crystalys}} | {{guide:vitals.shield@Elite Crystalys}} | {{guide:vitals.dps*0.896551724137931~1.103448275862069@Elite Crystalys}} |
| **Siege Construct** | Delta Siege | {{guide:vitals.hull@Siege Construct}} | {{guide:vitals.shield@Siege Construct}} | {{guide:vitals.dps*0.8974358974358975~1.1025641025641026@Siege Construct}} |
| **Omega Guardian** | Omega Vault | {{guide:vitals.hull@Omega Guardian}} | {{guide:vitals.shield@Omega Guardian}} | {{guide:vitals.dps*0.896551724137931~1.103448275862069@Omega Guardian}} |
| **Evil Davidski** | Davidski's Nightmare | {{guide:vitals.hull@Evil Davidski}} | {{guide:vitals.shield@Evil Davidski}} | {{guide:vitals.dps*0.896551724137931~1.103448275862069@Evil Davidski}} |

| Босс | Фаза | Оставшийся корпус | Что делает |
| :--- | :--- | :--- | :--- |
| **Enhanced Phantasm** | Enhanced Phantasm | с 100% по 66% | Он только стреляет. |
|  | Reinforced | с 66% по 33% | Его щит устанавливается в ×1 от собственного щита босса. Каждые 10 мин он вызывает 4 Phantasm, одновременно живы не более 4; они ничего не платят и ничего не роняют. |
|  | Second attack | с 33% по 0% | Его залп ×1,3. Каждые 30 с взрыв в {{guide:behaviour.ability:phases.ringBlast@Enhanced Phantasm}} поражает всё в радиусе 500 единиц от босса; кольцо показывается за 2 с до падения. |
| **Enhanced Bulwark** | Shielded | с 100% по 66% | Его щит устанавливается в ×4 от собственного щита босса. |
|  | Rocket barrage | с 66% по 33% | Он выпускает по вам ракеты Dormant Lance: 4 шт. по {{guide:behaviour.ability:phases.rocketBarrage@Enhanced Bulwark}}, по одной каждые 0,5 с, залпом каждые 30 с. |
|  | Second attack | с 33% по 0% | Его залп ×1,3. Каждые 10 мин он вызывает 4 Phantasm, одновременно живы не более 4; они ничего не платят и ничего не роняют. |
| **Elite Crystalys** | Elite | с 100% по 66% | Он только стреляет. |
|  | Renewed shield | с 66% по 33% | Его щит устанавливается в ×1 от собственного щита босса. |
|  | Reinforced | с 33% по 0% | Его щит устанавливается в ×2 от собственного щита босса. Каждые 10 мин он вызывает 10 Goombah, одновременно живы не более 10; они ничего не платят и ничего не роняют. |
| **Siege Construct** | Siege Construct | с 100% по 66% | Каждые 1 мин он обрушивает 3 залпа по 8 метеоров, по {{guide:behaviour.ability:phases.meteors@Siege Construct}} каждый на всё в радиусе 420 единиц от места падения, 50% из них нацелены на вас; каждый круг показывается за 3 с до падения. |
|  | Rocket barrage | с 66% по 33% | Каждые 1 мин он обрушивает 3 залпа по 8 метеоров, по {{guide:behaviour.ability:phases.meteors2@Siege Construct}} каждый на всё в радиусе 420 единиц от места падения, 50% из них нацелены на вас; каждый круг показывается за 3 с до падения. Он выпускает по вам ракеты Dormant Lance: 6 шт. по {{guide:behaviour.ability:phases.rocketBarrage@Siege Construct}}, по одной каждые 0,5 с, залпом каждые 1 мин. |
|  | Frenzy | с 33% по 0% | Каждые 30 с он обрушивает 3 залпа по 8 метеоров, по {{guide:behaviour.ability:phases.meteors3@Siege Construct}} каждый на всё в радиусе 420 единиц от места падения, 50% из них нацелены на вас; каждый круг показывается за 3 с до падения. Он выпускает по вам ракеты Dormant Lance: 6 шт. по {{guide:behaviour.ability:phases.rocketBarrage2@Siege Construct}}, по одной каждые 0,5 с, залпом каждые 30 с. |
| **Omega Guardian** | Shield Fortress | с 100% по 66% | Его щит устанавливается в ×1,5 от собственного щита босса. Каждые 40 с он вызывает 6 Bulwark, одновременно живы не более 12; они ничего не платят и ничего не роняют. |
|  | Swarm Protocol | с 66% по 33% | Каждые 25 с он вызывает 12 Phantasm, одновременно живы не более 24; они ничего не платят и ничего не роняют. Каждые 30 с взрыв в {{guide:behaviour.ability:phases.ringBlast@Omega Guardian}} поражает всё в радиусе 700 единиц от босса; кольцо показывается за 2 с до падения. |
|  | Overload | с 33% по 0% | Его щит устанавливается в ×0,1 от собственного щита босса. Весь его урон ×2,5. Через 2 мин в фазе весь его урон становится ещё в ×2 больше. Каждые 25 с взрыв в {{guide:behaviour.ability:phases.ringBlast2@Omega Guardian}} поражает всё в радиусе 700 единиц от босса; кольцо показывается за 2 с до падения. |
| **Evil Davidski** | Evil Davidski | с 100% по 66% | Он только стреляет. |
|  | Davidski attacks | с 66% по 33% | Он выпускает по вам ракеты Dormant Lance: 6 шт. по {{guide:behaviour.ability:phases.rocketBarrage@Evil Davidski}}, по одной каждые 0,5 с, залпом каждые 30 с. Каждые 1 мин он обрушивает 2 залпа по 8 метеоров, по {{guide:behaviour.ability:phases.meteors@Evil Davidski}} каждый на всё в радиусе 400 единиц от места падения, 50% из них нацелены на вас; каждый круг показывается за 3 с до падения. Каждые 40 с он вызывает 5 Evil Protos, одновременно живы не более 10; они ничего не платят и ничего не роняют. |
|  | Angry | с 33% по 0% | Его щит устанавливается в ×0,5 от собственного щита босса. Весь его урон ×1,5. Через 8 мин в фазе весь его урон становится ещё в ×2 больше. Он выпускает по вам ракеты Dormant Lance: 6 шт. по {{guide:behaviour.ability:phases.rocketBarrage2@Evil Davidski}}, по одной каждые 0,4 с, залпом каждые 30 с. Каждые 1 мин он обрушивает 3 залпа по 8 метеоров, по {{guide:behaviour.ability:phases.meteors2@Evil Davidski}} каждый на всё в радиусе 420 единиц от места падения, 50% из них нацелены на вас; каждый круг показывается за 3 с до падения. Каждые 45 с взрыв в {{guide:behaviour.ability:phases.ringBlast@Evil Davidski}} поражает всё в радиусе 700 единиц от босса; кольцо показывается за 2 с до падения. Каждые 40 с он вызывает 3 Evil Kitefin, одновременно живы не более 6; они ничего не платят и ничего не роняют. |

<!-- solo-bosses:end -->

## Что платит победа {#what-a-clear-pays}

Победа выплачивает свою таблицу **один раз**, разом, в момент гибели босса: кредиты, Thulium, опыт и честь, руду, пластины и Power Core, а также боеприпасы. Опыт и честь идут в ваши очки рейтинга PvE, как опыт и честь подземелья.

<!-- solo-pay:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Врата | Кредиты | Thulium | Опыт | Честь |
| :--- | ---: | ---: | ---: | ---: |
| **Alpha Rift** | 450 000 | 5 000 | 70 000 | 1 000 |
| **Beta Breach** | 1 500 000 | 12 000 | 180 000 | 2 500 |
| **Gamma Foundry** | 4 000 000 | 25 000 | 400 000 | 5 500 |
| **Delta Siege** | 8 000 000 | 40 000 | 800 000 | 10 000 |
| **Omega Vault** | 15 000 000 | 60 000 | 1 500 000 | 20 000 |
| **Davidski's Nightmare** | 15 000 000 | 60 000 | 1 500 000 | 20 000 |

- **Alpha Rift**: Ship Fragment ×300, Nyxite ×300, Daraxium ×400, Echo Shard ×4, Lattice Shard ×6; боеприпасы: Advanced Plasma ×15 000, Ultra Core ×3 750, Experimental Fusion Core ×15 000
- **Beta Breach**: Ship Fragment ×700, Nyxite ×750, Daraxium ×800, Cataclysite ×400, Quorvium ×100, Echo Shard ×9, Lattice Shard ×13; боеприпасы: Advanced Plasma ×37 500, Ultra Core ×15 000, Experimental Fusion Core ×22 500
- **Gamma Foundry**: Ship Fragment ×1 150, Nyxite ×1 000, Cataclysite ×900, Quorvium ×400, Power Core ×15, Echo Shard ×18, Lattice Shard ×27; боеприпасы: Advanced Plasma ×22 500, Ultra Core ×45 000, Experimental Fusion Core ×37 500
- **Delta Siege**: Ship Fragment ×2 000, Nyxite ×1 750, Cataclysite ×1 500, Quorvium ×1 000, Reinforced Hull Plate ×70, Power Core ×40, Ancient Control Unit ×3, Echo Shard ×29, Lattice Shard ×44; боеприпасы: Advanced Plasma ×30 000, Ultra Core ×67 500, Experimental Fusion Core ×56 250
- **Omega Vault**: Ship Fragment ×3 250, Nyxite ×2 750, Cataclysite ×2 250, Quorvium ×1 600, Reinforced Hull Plate ×150, Power Core ×80, Ancient Control Unit ×10, Echo Shard ×34, Lattice Shard ×54; боеприпасы: Advanced Plasma ×37 500, Ultra Core ×75 000, Experimental Fusion Core ×75 000
- **Davidski's Nightmare**: Ship Fragment ×3 250, Nyxite ×2 750, Cataclysite ×2 250, Quorvium ×1 600, Reinforced Hull Plate ×150, Power Core ×80, Ancient Control Unit ×10, Echo Shard ×34, Lattice Shard ×54; боеприпасы: Advanced Plasma ×37 500, Ultra Core ×75 000, Experimental Fusion Core ×75 000
- **Heartshards**: 1 за первое прохождение каждых врат за сезон и с шансом 5% ещё 1 за каждое прохождение.

<!-- solo-pay:end -->

**Thulium обрезается до лимита.** Врата могут вернуть не больше доли Thulium, потраченного вами на попытки, считая по всем вашим вратам и всем попыткам (доля указана в списке в начале). Всё, что победа и её пришельцы заплатили бы сверх этого, обрезается, и экран результата сообщает, сколько. Кредиты, опыт, честь, руда, пластины и боеприпасы никогда не обрезаются.

### Пришельцы {#the-aliens}

Каждый пришелец, убитый вами во вратах, платит по цифрам, которые у него в Alpha, в каком бы мире вы ни летали: никакой множитель мира, бустер или бонус Premium их не меняет. Волна платит за своих пришельцев **один раз** за забег, сколько бы раз вы ни выходили и ни возвращались. Выплата приходит в конце каждого отрезка забега: когда вы выходите, погибаете, теряете все жизни, сдаётесь или проходите. Убийства отрезка остаются без выплаты только при вайпе и при перезапуске сервера, пока вы внутри (забег остаётся открытым, но убийства этого отрезка пропадают). Убийства во вратах засчитываются в [миссиях](/wiki/03-Mechanics/Quests.md#where-it-counts), которые не называют сектор (например, в больших охотах линии Испытаний), в момент убийства (волна засчитывается для них **один раз** за забег, как и платит один раз). Пять пришельцев с [этапами очков вайпа](/wiki/03-Mechanics/Wipe-Timeline.md#earning-wipe-points) (Seeker, Phantasm, Bulwark, Goombah и Crystalys) засчитываются и в очки вайпа, как те же убийства на карте, волна — **один раз** за забег: Boss Seeker, Seeker Slave и последний босс врат не входят в эти пять, как и на карте. Убийства во вратах не засчитываются в счётчиках достижений, в ленте убийств и в опыте ваших дронов и P.E.T. Зато они идут в вашу статистику убийств и в очки рейтинга PvE: каждый пришелец засчитывается под своим именем (Boss Seeker и Seeker Slave тоже), когда приходит его выплата, с теми же очками, что и тот же пришелец на карте, волна — **один раз** за забег. Опыт и честь, которые они приносят, тоже идут в очки, как опыт и честь победы. Корабли Evil из Davidski's Nightmare и последний босс врат очков за убийство не дают. Добыча с пришельцев приходит вместе с выплатой, прямо в инвентарь.

<!-- solo-kills:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Пришелец | Кредиты | Thulium | Опыт | Честь |
| :--- | ---: | ---: | ---: | ---: |
| **Seeker** | {{guide:spoils.pay.credits@Seeker#1}} | {{guide:spoils.pay.thulium@Seeker#1}} | {{guide:spoils.pay.experience@Seeker#1}} | {{guide:spoils.pay.honor@Seeker#1}} |
| **Phantasm** | {{guide:spoils.pay.credits@Phantasm#1}} | {{guide:spoils.pay.thulium@Phantasm#1}} | {{guide:spoils.pay.experience@Phantasm#1}} | {{guide:spoils.pay.honor@Phantasm#1}} |
| **Bulwark** | {{guide:spoils.pay.credits@Bulwark#1}} | {{guide:spoils.pay.thulium@Bulwark#1}} | {{guide:spoils.pay.experience@Bulwark#1}} | {{guide:spoils.pay.honor@Bulwark#1}} |
| **Goombah** | {{guide:spoils.pay.credits@Goombah#1}} | {{guide:spoils.pay.thulium@Goombah#1}} | {{guide:spoils.pay.experience@Goombah#1}} | {{guide:spoils.pay.honor@Goombah#1}} |
| **Crystalys** | {{guide:spoils.pay.credits@Crystalys#1}} | {{guide:spoils.pay.thulium@Crystalys#1}} | {{guide:spoils.pay.experience@Crystalys#1}} | {{guide:spoils.pay.honor@Crystalys#1}} |
| **Boss Seeker** | {{guide:spoils.pay.credits@Boss Seeker#1}} | {{guide:spoils.pay.thulium@Boss Seeker#1}} | {{guide:spoils.pay.experience@Boss Seeker#1}} | {{guide:spoils.pay.honor@Boss Seeker#1}} |
| **Seeker Slave** | {{guide:spoils.pay.credits@Seeker Slave#1}} | {{guide:spoils.pay.thulium@Seeker Slave#1}} | {{guide:spoils.pay.experience@Seeker Slave#1}} | {{guide:spoils.pay.honor@Seeker Slave#1}} |
| **Boss Phantasm** | {{guide:spoils.pay.credits@Boss Phantasm#1}} | {{guide:spoils.pay.thulium@Boss Phantasm#1}} | {{guide:spoils.pay.experience@Boss Phantasm#1}} | {{guide:spoils.pay.honor@Boss Phantasm#1}} |
| **Phantasm Guard** | {{guide:spoils.pay.credits@Phantasm Guard#1}} | {{guide:spoils.pay.thulium@Phantasm Guard#1}} | {{guide:spoils.pay.experience@Phantasm Guard#1}} | {{guide:spoils.pay.honor@Phantasm Guard#1}} |
| **Boss Goombah** | {{guide:spoils.pay.credits@Boss Goombah#1}} | {{guide:spoils.pay.thulium@Boss Goombah#1}} | {{guide:spoils.pay.experience@Boss Goombah#1}} | {{guide:spoils.pay.honor@Boss Goombah#1}} |
| **Goombah Guard** | {{guide:spoils.pay.credits@Goombah Guard#1}} | {{guide:spoils.pay.thulium@Goombah Guard#1}} | {{guide:spoils.pay.experience@Goombah Guard#1}} | {{guide:spoils.pay.honor@Goombah Guard#1}} |
| **Boss Crystalys** | {{guide:spoils.pay.credits@Boss Crystalys#1}} | {{guide:spoils.pay.thulium@Boss Crystalys#1}} | {{guide:spoils.pay.experience@Boss Crystalys#1}} | {{guide:spoils.pay.honor@Boss Crystalys#1}} |
| **Crystalys Guard** | {{guide:spoils.pay.credits@Crystalys Guard#1}} | {{guide:spoils.pay.thulium@Crystalys Guard#1}} | {{guide:spoils.pay.experience@Crystalys Guard#1}} | {{guide:spoils.pay.honor@Crystalys Guard#1}} |
| **Evil Protos** | {{guide:spoils.pay.credits@Evil Protos}} | {{guide:spoils.pay.thulium@Evil Protos}} | {{guide:spoils.pay.experience@Evil Protos}} | {{guide:spoils.pay.honor@Evil Protos}} |
| **Evil Kitefin** | {{guide:spoils.pay.credits@Evil Kitefin}} | {{guide:spoils.pay.thulium@Evil Kitefin}} | {{guide:spoils.pay.experience@Evil Kitefin}} | {{guide:spoils.pay.honor@Evil Kitefin}} |
| **Evil Ostirion** | {{guide:spoils.pay.credits@Evil Ostirion}} | {{guide:spoils.pay.thulium@Evil Ostirion}} | {{guide:spoils.pay.experience@Evil Ostirion}} | {{guide:spoils.pay.honor@Evil Ostirion}} |
| **Evil Nomad** | {{guide:spoils.pay.credits@Evil Nomad}} | {{guide:spoils.pay.thulium@Evil Nomad}} | {{guide:spoils.pay.experience@Evil Nomad}} | {{guide:spoils.pay.honor@Evil Nomad}} |
| **Evil Paragon** | {{guide:spoils.pay.credits@Evil Paragon}} | {{guide:spoils.pay.thulium@Evil Paragon}} | {{guide:spoils.pay.experience@Evil Paragon}} | {{guide:spoils.pay.honor@Evil Paragon}} |
| **Evil Storm** | {{guide:spoils.pay.credits@Evil Storm}} | {{guide:spoils.pay.thulium@Evil Storm}} | {{guide:spoils.pay.experience@Evil Storm}} | {{guide:spoils.pay.honor@Evil Storm}} |
| **Evil Wraith** | {{guide:spoils.pay.credits@Evil Wraith}} | {{guide:spoils.pay.thulium@Evil Wraith}} | {{guide:spoils.pay.experience@Evil Wraith}} | {{guide:spoils.pay.honor@Evil Wraith}} |
| **Evil Ironclad** | {{guide:spoils.pay.credits@Evil Ironclad}} | {{guide:spoils.pay.thulium@Evil Ironclad}} | {{guide:spoils.pay.experience@Evil Ironclad}} | {{guide:spoils.pay.honor@Evil Ironclad}} |

| Врата | Кредиты | Thulium | Опыт | Честь |
| :--- | ---: | ---: | ---: | ---: |
| **Alpha Rift** | 514 000 | 2 099 | 55 296 | 1 018 |
| **Beta Breach** | 1 298 500 | 5 939 | 187 744 | 2 470 |
| **Gamma Foundry** | 3 064 500 | 13 693 | 541 944 | 4 696 |
| **Delta Siege** | 5 239 625 | 22 338 | 882 676 | 7 850 |
| **Omega Vault** | 7 088 125 | 29 196 | 1 196 828 | 10 022 |
| **Davidski's Nightmare** | 7 081 950 | 29 124 | 1 196 445 | 9 968 |

<!-- solo-kills:end -->

## Испытания и достижения {#challenges-and-achievements}

Два необязательных испытания можно выиграть при любой победе, и каждое приносит по достижению и **не приносит Thulium**. Победа **без смертей** — это победа без единой смерти за весь забег, по всем вашим входам. **Спидран** — победа в пределах самого короткого планового времени врат, считая по времени, проведённому внутри арены. Остальные шесть достижений — за прохождение каждых врат и всех пяти:

<!-- solo-achievements:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

- **Разлом закрыт** (Обычный): Пройдите Alpha Rift в одиночку.
- **Брешь запечатана** (Необычный): Пройдите Beta Breach в одиночку.
- **Литейная остановлена** (Редкий): Пройдите Gamma Foundry в одиночку.
- **Осада прорвана** (Редкий): Прорвите Delta Siege в одиночку.
- **Хранилище вскрыто** (Эпический): Вскройте Omega Vault в одиночку.
- **Хранитель врат** (Легендарный): Пройдите все пять одиночных врат: Alpha, Beta, Gamma, Delta и Omega.
- **Неуязвимый** (Редкий): Пройдите одиночные врата, не потеряв ни одной жизни.
- **Гонка со временем** (Редкий): Пройдите одиночные врата не дольше самого короткого времени: 10, 15, 25, 35 или 50 минут, от Alpha до Omega.

<!-- solo-achievements:end -->

## Предметы из врат {#items-from-a-gate}

То, что дают врата, **можно продать**: руду, пластины, Power Core, боеприпасы и добычу с пришельцев можно выставить на [аукцион](/wiki/03-Mechanics/Auction.md) как дроп или награду за задание, с теми же исключениями, что и для любого предмета. Призы за попытку без части — нельзя: они приходят с попытки, а не с врат.

## Врата и вайп {#gates-and-the-wipe}

- **Вайп завершает любой открытый забег** и возвращает вам его части. Забег не переходит в следующий сезон.
- **Сохраняется при вайпе:** части пяти соло-врат, счётчик гарантии и запись о том, сколько вы потратили на попытки и сколько вернули врата, так что лимит Thulium продолжается из сезона в сезон. Достижения остаются вашими навсегда.
- **Теряется при вайпе:** части Chrono-Gate, как и раньше. Ваши попытки покупают их заново.
- **Удаление аккаунта** удаляет части, счётчик и запись.
