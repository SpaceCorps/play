<!-- wiki-i18n source: 2f87816823bffe40 -->
<!-- wiki-i18n title: Подземелья -->
# Подземелья {#dungeons}

<!-- wiki-search: dungeon; dungeons; gate; gates; clan gate; clan gates; clan dungeon; summon; warlord; gate warlord; boss; maze; loot zone; chest; card; vote; stage; instance; gate delta; gate epsilon; gate zeta; gate eta; gate theta; gate iota; gate goombah; gate pirate; gate crystalys; portal; clan portal; join; clan gate alerts; clan dungeon window; clan dungeon alerts; dungeon goombah; dungeon pirate; dungeon crystalys; dungeon warlord; 75 percent; three quarters; start room; fog; guards; locked room; boss room; booster; boosters; swarm assist; focus most wanted; zone of chaos; rocket barrage; подземелье; подземелья; врата; полководец; лабиринт; этап; зона добычи; карта; портал; портал клана; бустер; туман; стражи; стартовый зал; запертый зал; подмога роя; зона хаоса; уведомления о вратах клана; подземелье клана; уведомления о подземельях клана; три четверти; 75 процентов; radiation donut; donut; радиационный бублик -->

**Подземелье** — это замкнутый лабиринт, в конце которого ждёт **Полководец** (до 0.5.2 игра называла его вратами). Заместитель или глава [клана](/wiki/03-Mechanics/Clans.md) открывает одно подземелье и оплачивает его из банка клана, после чего участники клана вместе влетают внутрь одной [группой](/wiki/03-Mechanics/Groups.md). Они пробиваются сквозь пришельцев лабиринта, открывают зоны добычи, чтобы выбрать по одной карте из каждой, и сокрушают Полководца. Все летят одной группой, а урон ракет по площади группу не щадит: взрыв Ember, Scatter или N.U.K.E. и зона радиации, которую оставляет N.U.K.E., ранят вас и участников вашей группы вполовину того, что они наносят другому кораблю. Поэтому смотрите, куда стреляете (см. [Группы](/wiki/03-Mechanics/Groups.md#rules-of-engagement)). Каждому пилоту, принявшему участие в бою, платят, когда Полководец падёт, в пределах лимитов ниже. Подземелья находятся на вкладке **Подземелья** страницы клана.

Подземелье — это бой только с пришельцами: внутри никто не может атаковать ни товарища по клану, ни кого-либо ещё. Пришельцы платят, когда падают, как пришельцы игры, по образцу которых они сделаны ([что платят пришельцы](#what-the-aliens-pay)). Прохождение принадлежит Полководцу, поэтому единственный способ получить за него плату — быть в бою, когда он падёт.

Подземелье — это не [соло-врата](/wiki/03-Mechanics/Solo-Gates.md). Соло-врата — арена, в которую вы летите один, открываемая частями, найденными с помощью Энергетического материализатора; у них и у подземелий свои правила, выплаты и ограничения.

## Кратко {#at-a-glance}

<!-- dungeons-glance:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **Открываются**: С 1-го дня сезона
- **Кто открывает подземелье**: Заместитель или глава клана, который платит цену из банка клана
- **Группа**: От 3 до 10 участников клана в одной группе
- **Подземелий в день**: 6 на клан в сутки UTC, одно подземелье за раз
- **Подземелий одновременно**: 6 в одном мире
- **Локации**: Gate Delta, Gate Epsilon, Gate Zeta, Gate Eta, Gate Theta, Gate Iota
- **Лабиринты**: 8; одна выбирается при открытии подземелья
- **Комната босса**: Открывается, когда уничтожено 75% Crystalys и их Twin, с округлением вверх, и захвачена каждая зона добычи
- **Сбор**: 10 мин на сбор и запуск. Подземелье, которое никто не запустил, закрывается, а его цена возвращается в банк клана
- **Лимит времени**: Этап 1: 95 мин, Этап 2: 130 мин, Этап 3: 165 мин, Осквернённое подземелье: 200 мин с начала. Когда время выходит, подземелье проваливается и прохождение ничего не платит
- **Если пусто**: Подземелье, в котором 3 мин никого нет, проваливается
- **После падения Полководца**: Подземелье остаётся открытым 2 мин для пилотов внутри
- **Возвращение**: Пилот, который вышел или был уничтожен, может возвращаться сколько угодно раз, с паузой не менее 20 с между возвращениями

<!-- dungeons-glance:end -->

## Как проходит забег {#how-a-run-goes}

1. **Призвать.** На вкладке Подземелья [заместитель или глава клана](/wiki/03-Mechanics/Clans.md#hierarchy-roles) выбирает этап и нажимает **Призвать**. Цена списывается из [банка клана](/wiki/03-Mechanics/Clans.md#clan-economy-taxation), а подземелье получает одну из локаций из списка выше. Подземелье, которое никто не запустил, закрывается, и цена возвращается в банк.
2. **Войти.** Участники клана нажимают **Войти** в окне клана, пока находятся в полёте, прыгают через портал клана или нажимают **Войти** на карточке оповещения (см. Вход). Все приземляются в стартовом зале, и пилоты внутри образуют группу подземелья.
3. **Начать.** Стартовый зал — небольшой зал на одном конце лабиринта, и его дверь заперта, пока подземелье собирает пилотов. Пришельцев в нём нет, так что ждать там безопасно. Подземелье **стартует само**, когда внутри все пилоты, которых оно ждёт, а группа достаточно велика. Они ждут участников клана, которые в сети, не отошли и находятся в группе пилота, уже вошедшего внутрь, и стартуют сразу, когда группа заполнена. Пилот, открывший подземелье, или офицер может нажать **Начать**, чтобы начать раньше с теми, кто уже внутри, если их достаточно. Пилота, который ушёл, больше не ждут; так же не ждут того, кто ещё не вошёл и вышел из группы или отключился от сети. Когда подземелье стартует, дверь открывается насовсем, и после этого вернуться могут только пилоты, что уже были внутри.
4. **Пробиться сквозь лабиринт.** Вы входите с одного конца лабиринта, а Полководец ждёт на другом, в запертом зале. В лабиринте темно: вы видите только то, что исследовала группа, и то, что рядом с её кораблями. Пришельцы ждут стаями в коридорах, а стая выходит в тот миг, когда пилот влетает на участок коридора, где она ждёт, и затем преследует группу по лабиринту.
5. **Открыть зоны добычи.** Кольца в лабиринте отмечают зоны. Удержите одну, и группа проголосует за карту, которая выплачивается вместе с наградой Полководца. Дверь зала Полководца открывается, только когда захвачена каждая зона.
6. **Отпереть зал босса.** Уничтожьте три четверти Crystalys и их Twin в лабиринте и захватите каждую зону добычи, и дверь зала Полководца откроется. До тех пор Полководца нельзя ранить. Остальные пришельцы остаются на месте, и их тоже можно уничтожать.
7. **Победить Полководца.** Сломайте его щит и корпус и отвечайте на его способности. Когда он падает, подземелье пройдено.
8. **Получить плату.** Плата приходит в тот момент, когда Полководец падает. Подземелье остаётся открытым ещё ненадолго для пилотов внутри, а затем закрываются.

## Вход {#entering}

Чтобы войти в подземелье, нужен **корабль в полёте**, так что сначала нажмите **Играть**, а потом откройте окно клана, и [группа](/wiki/03-Mechanics/Groups.md), в которой достаточно участников клана. Нужен также **уровень**, которого требует этап, и вы не должны находиться в другом подземелье. У группы подземелья есть предел размера: когда она полна, больше никто не войдёт.

Подземелье открывает заместитель или глава клана, у клана одно подземелье за раз и не больше, чем разрешено в день. В банке клана должна быть цена. Клан может открыть этап только после того, как прошёл предыдущий.

Внутри подземелья нельзя сменить мир, а Jump CPU и Base CPU не работают. Кнопка **Покинуть** в окне Подземелье клана выводит вас наружу. Сначала она просит подтверждения, если только Полководец уже не пал: тогда вы выходите сразу. Пилот, который вышел или был уничтожен, может влететь обратно; список в разделе **Кратко** говорит, сколько раз и сколько ему нужно ждать между двумя возвращениями.

### Портал клана и оповещение {#the-clan-portal-and-the-call}

Когда подземелье открыто, клан получает для него **портал** на домашней карте каждой корпорации (`M-1`, `T-1` и `G-1`), чуть в стороне от безопасной зоны станции. Видят его только пилоты клана: для всех остальных его нет. У него нет собственной безопасной зоны. Подлетите к нему и прыгните, как у любого другого портала, и он перенесёт вас в подземелье по правилам **Входа**: корабль в полёте, группа с достаточным числом участников клана, уровень этапа и место в группе. Когда подземелье стартовало, им могут пользоваться только пилоты, которые уже были внутри. Портал исчезает, когда подземелье закончено.

Пока подземелье вашего клана собирает пилотов, а вы летаете где-то ещё, вам приходит **оповещение**: карточка вверху экрана полёта со звуком. В ней сказано, кто открыл подземелье, сколько пилотов внутри и как долго подземелье остаётся открытым. Кнопка **Войти** на карточке переносит вас внутрь, как **Войти** на вкладке Подземелья, а когда вы покидаете подземелье, ваш корабль возвращается туда, где был. Пока ваша группа слишком мала, эта кнопка неактивна. **Не сейчас** скрывает карточку для этого подземелья. Если ваша группа уже внутри и подземелье ждёт вас, карточка об этом говорит. Карточка приходит пилотам клана, которые находятся в полёте (не тем, кто пристыкован к станции) и имеют уровень, которого требует этап. Карточку и её звук можно отключить в пункте **Уведомления о подземельях клана** в разделе Настройки › Общие › Группы.

### Окно Подземелье клана {#the-clan-dungeon-window}

Внутри подземелья у забега есть собственное окно, **Подземелье клана**. Оно показывает прошедшее и оставшееся время, сколько пришельцев летает и сколько уничтожено, что группе нужно делать сейчас (исследовать лабиринт, удерживать зону, найти босса, уничтожить три четверти Crystalys и их Twin и захватить каждую зону добычи, победить Полководца), полосу удержания, пока вы стоите в зоне, способность Полководца с обратным отсчётом и кнопку **Покинуть**. Это окно, как и другие: перетаскивайте его за строку заголовка и закрывайте красным огоньком в его углу. Оно открывается само, когда вы входите в подземелье, один раз для каждого подземелья: если вы его закроете, оно остаётся закрытым до следующего подземелья. На панели инструментов для него есть кнопка **Подземелье клана**, пока вы внутри подземелья. Пока окно закрыто, способность Полководца, которая вот-вот начнётся или уже действует, показывается однострочной полосой с названием и обратным отсчётом. Нажмите на полосу, чтобы снова открыть окно. Пока голосование за награду или выбор бустера открыты, а их окно закрыто, в окне Подземелье клана для них есть строка с обратным отсчётом и кнопка **Выбрать**, которая снова открывает окно.

## Этапы {#the-stages}

У подземелья есть этап, и этап — это его сложность. На более высоком этапе пришельцы крепче и бьют сильнее, и он платит больше. Множители в таблице относятся к пришельцам. Урон — это их лазеры и ракеты. Полководец таблице не подчиняется: у него свои числа для каждого этапа, ниже. В таблице также сказано, сколько пришельцев присылает этап по сравнению с первым. **Цена** списывается из банка клана при открытии подземелья.

<!-- dungeons-stages:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Этап | Требуется | Корпус и щит пришельцев | Число пришельцев | Урон пришельцев | Цена подземелья (кредиты, из банка клана) |
| :--- | :--- | ---: | ---: | ---: | ---: |
| **Этап 1** | С уровня 6 | ×1 | ×1 | ×1 | 500 000 |
| **Этап 2** | С уровня 7 | ×1,5 | ×1 | ×1,5 | 1 000 000 |
| **Этап 3** | С уровня 8 | ×2 | ×1 | ×2 | 2 000 000 |
| **Осквернённое подземелье** | С уровня 9 | ×2,5 | ×1 | ×4 | 4 000 000 |

<!-- dungeons-stages:end -->

## Лабиринт {#the-maze}

Каждое подземелье — это замкнутый лабиринт на отдельной карте, одной из карт из списка выше, и лабиринт — одна из нескольких планировок. Лабиринт занимает всю карту от края до края: сетка залов и коридоров со сплошными стенами. Корабли не могут пройти сквозь стену, а стена блокирует выстрелы, так что она служит укрытием. Метеор падает сверху, и стена его не останавливает.

**Залы и двери.** У стартового зала, где вы приземляетесь, и у зала Полководца на дальнем конце есть по одной двери. Закрытая дверь — стена для кораблей, выстрелов и пришельцев одинаково. Стартовая дверь открывается, когда подземелье стартует. Дверь Полководца остаётся запертой, пока не уничтожены три четверти Crystalys и их Twin и не захвачена каждая зона добычи (см. [Запертый зал](#the-locked-room)). Между ними в лабиринте есть зал добычи для каждой зоны добычи.

**Туман.** В лабиринте темно. В полёте вы видите его стены и пришельцев только там, где побывала группа, и на небольшом расстоянии вокруг каждого корабля группы. Зал считается исследованным, как только в нём оказывается кто-то из вас. Миникарта работает так же: это карта всего этажа, которая заполняется по мере того, как группа его исследует, с входом, дверью Полководца, найденными вами зонами и Полководцем, когда вы его нашли. Пилоты вашей группы показываются всегда.

## Пришельцы {#the-aliens}

Лабиринт охраняют пришельцы четырёх видов. Они ждут стаями в коридорах, никогда в зале, и стая выходит в тот миг, когда пилот влетает на участок коридора, где она ждёт. Там, где ещё не был ни один пилот, на карте ничего нет, поэтому ни одна стая не стоит за стенами в глубине лабиринта, пока вы не добрались. Стая не ждёт места: она оказывается на карте в тот же миг, сколько бы пришельцев ни было уже снаружи. На одном участке коридора ждёт одна стая, поэтому на участке, куда вы влетаете, вас встречает одна стая, а не сумма нескольких (в группе из десяти стай больше, чем участков, и там на одном участке ждут две, и выходят обе). Вышедшая стая вас не ждёт: она преследует группу по лабиринту, а стая, потерявшая всех, возвращается туда, откуда вышла, и лечится. Стая выходит только один раз: уничтоженная вами не вернётся, а та, от которой вы улетели, остаётся на карте. Волны зон добычи устроены иначе: подземелье держит в воздухе только определённое число пришельцев одновременно, и это число растёт с размером группы, так что волна, которая его превысила бы, ждёт места, а уничтоженная вами стая впускает следующую волну. Большая группа встречает больше пришельцев, пропорционально, меньшая — меньше, а число пришельцев одного вида никогда не опускается ниже одного.

<!-- dungeons-population:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Пришельцы, для группы из 5 | Этап 1 | Этап 2 | Этап 3 | Осквернённое подземелье |
| :--- | ---: | ---: | ---: | ---: |
| Dungeon Goombah | 156 | 156 | 156 | 156 |
| Dungeon Pirate | 34 | 34 | 34 | 34 |
| Dungeon Crystalys | 34 | 34 | 34 | 34 |
| Dungeon Crystalys Twin | 11 | 11 | 11 | 11 |
| Всего | 235 | 235 | 235 | 235 |
| Для открытия комнаты босса | 34 | 34 | 34 | 34 |
| Волна зоны добычи | 12 × Dungeon Goombah и 1 × Dungeon Crystalys | 12 × Dungeon Goombah и 1 × Dungeon Crystalys | 12 × Dungeon Goombah и 1 × Dungeon Crystalys | 12 × Dungeon Goombah и 1 × Dungeon Crystalys |

- **Волна зоны добычи ждёт места**: Когда живых по 10 на каждого пилота группы или 70 всего

<!-- dungeons-population:end -->

Каждый вид по очереди. Корпус и щит — это обычные значения, умноженные на множитель этапа из столбца.

<!-- dungeons-enemies:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

### Dungeon Goombah

- **Выглядит как**: Goombah
- **Летает стаями по**: 6
- **Награда и добыча как у**: Goombah

|  | Этап 1 | Этап 2 | Этап 3 | Осквернённое подземелье |
| :--- | ---: | ---: | ---: | ---: |
| Корпус | {{guide:vitals.hull@Dungeon Goombah}} | {{guide:vitals.hull*1.5@Dungeon Goombah}} | {{guide:vitals.hull*2@Dungeon Goombah}} | {{guide:vitals.hull*2.5@Dungeon Goombah}} |
| Щит | {{guide:vitals.shield@Dungeon Goombah}} | {{guide:vitals.shield*1.5@Dungeon Goombah}} | {{guide:vitals.shield*2@Dungeon Goombah}} | {{guide:vitals.shield*2.5@Dungeon Goombah}} |
| Урон лазеров (залп в секунду) | {{guide:vitals.dps@Dungeon Goombah}} | {{guide:vitals.dps*1.5@Dungeon Goombah}} | {{guide:vitals.dps*2@Dungeon Goombah}} | {{guide:vitals.dps*4@Dungeon Goombah}} |
| Скорость | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} |
| Дальность лазеров | 800 | 800 | 800 | 800 |
| Радиус агрессии | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} |
| Награда и добыча, множитель к оригиналу | ×1 | ×1,5 | ×2 | ×2,5 |
| Кредиты за уничтожение | {{guide:spoils.pay.credits@Goombah#1}} | {{guide:spoils.pay.credits*1.5@Goombah#1}} | {{guide:spoils.pay.credits*2@Goombah#1}} | {{guide:spoils.pay.credits*2.5@Goombah#1}} |
| Thulium за уничтожение | {{guide:spoils.pay.thulium@Goombah#1}} | {{guide:spoils.pay.thulium*1.5@Goombah#1}} | {{guide:spoils.pay.thulium*2@Goombah#1}} | {{guide:spoils.pay.thulium*2.5@Goombah#1}} |
| Опыт за уничтожение | {{guide:spoils.pay.experience@Goombah#1}} | {{guide:spoils.pay.experience*1.5@Goombah#1}} | {{guide:spoils.pay.experience*2@Goombah#1}} | {{guide:spoils.pay.experience*2.5@Goombah#1}} |
| Честь за уничтожение | {{guide:spoils.pay.honor@Goombah#1}} | {{guide:spoils.pay.honor*1.5@Goombah#1}} | {{guide:spoils.pay.honor*2@Goombah#1}} | {{guide:spoils.pay.honor*2.5@Goombah#1}} |

### Dungeon Pirate

- **Выглядит как**: Pirate Boss
- **Летает стаями по**: 2
- **Награда и добыча как у**: Pirate Boss
- **Ракета**: Прямая ракета каждые 5 с, дальность 1 100 ед.

|  | Этап 1 | Этап 2 | Этап 3 | Осквернённое подземелье |
| :--- | ---: | ---: | ---: | ---: |
| Корпус | {{guide:vitals.hull@Dungeon Pirate}} | {{guide:vitals.hull*1.5@Dungeon Pirate}} | {{guide:vitals.hull*2@Dungeon Pirate}} | {{guide:vitals.hull*2.5@Dungeon Pirate}} |
| Щит | {{guide:vitals.shield@Dungeon Pirate}} | {{guide:vitals.shield*1.5@Dungeon Pirate}} | {{guide:vitals.shield*2@Dungeon Pirate}} | {{guide:vitals.shield*2.5@Dungeon Pirate}} |
| Урон лазеров (залп в секунду) | {{guide:vitals.dps@Dungeon Pirate}} | {{guide:vitals.dps*1.5@Dungeon Pirate}} | {{guide:vitals.dps*2@Dungeon Pirate}} | {{guide:vitals.dps*4@Dungeon Pirate}} |
| Урон ракеты | {{guide:behaviour.ability:rocket.damage@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*1.5@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*2@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*4@Dungeon Pirate}} |
| Скорость | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} |
| Дальность лазеров | 700 | 700 | 700 | 700 |
| Радиус агрессии | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} |
| Награда и добыча, множитель к оригиналу | ×1 | ×1,5 | ×2 | ×2,5 |
| Кредиты за уничтожение | {{guide:spoils.pay.credits@Pirate Boss#1}} | {{guide:spoils.pay.credits*1.5@Pirate Boss#1}} | {{guide:spoils.pay.credits*2@Pirate Boss#1}} | {{guide:spoils.pay.credits*2.5@Pirate Boss#1}} |
| Thulium за уничтожение | {{guide:spoils.pay.thulium@Pirate Boss#1}} | {{guide:spoils.pay.thulium*1.5@Pirate Boss#1}} | {{guide:spoils.pay.thulium*2@Pirate Boss#1}} | {{guide:spoils.pay.thulium*2.5@Pirate Boss#1}} |
| Опыт за уничтожение | {{guide:spoils.pay.experience@Pirate Boss#1}} | {{guide:spoils.pay.experience*1.5@Pirate Boss#1}} | {{guide:spoils.pay.experience*2@Pirate Boss#1}} | {{guide:spoils.pay.experience*2.5@Pirate Boss#1}} |
| Честь за уничтожение | {{guide:spoils.pay.honor@Pirate Boss#1}} | {{guide:spoils.pay.honor*1.5@Pirate Boss#1}} | {{guide:spoils.pay.honor*2@Pirate Boss#1}} | {{guide:spoils.pay.honor*2.5@Pirate Boss#1}} |

### Dungeon Crystalys

- **Выглядит как**: Crystalys
- **Летает стаями по**: 2
- **Награда и добыча как у**: Crystalys

|  | Этап 1 | Этап 2 | Этап 3 | Осквернённое подземелье |
| :--- | ---: | ---: | ---: | ---: |
| Корпус | {{guide:vitals.hull@Dungeon Crystalys}} | {{guide:vitals.hull*1.5@Dungeon Crystalys}} | {{guide:vitals.hull*2@Dungeon Crystalys}} | {{guide:vitals.hull*2.5@Dungeon Crystalys}} |
| Щит | {{guide:vitals.shield@Dungeon Crystalys}} | {{guide:vitals.shield*1.5@Dungeon Crystalys}} | {{guide:vitals.shield*2@Dungeon Crystalys}} | {{guide:vitals.shield*2.5@Dungeon Crystalys}} |
| Урон лазеров (залп в секунду) | {{guide:vitals.dps@Dungeon Crystalys}} | {{guide:vitals.dps*1.5@Dungeon Crystalys}} | {{guide:vitals.dps*2@Dungeon Crystalys}} | {{guide:vitals.dps*4@Dungeon Crystalys}} |
| Скорость | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} |
| Дальность лазеров | 900 | 900 | 900 | 900 |
| Радиус агрессии | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} |
| Награда и добыча, множитель к оригиналу | ×1 | ×1,5 | ×2 | ×2,5 |
| Кредиты за уничтожение | {{guide:spoils.pay.credits@Crystalys#1}} | {{guide:spoils.pay.credits*1.5@Crystalys#1}} | {{guide:spoils.pay.credits*2@Crystalys#1}} | {{guide:spoils.pay.credits*2.5@Crystalys#1}} |
| Thulium за уничтожение | {{guide:spoils.pay.thulium@Crystalys#1}} | {{guide:spoils.pay.thulium*1.5@Crystalys#1}} | {{guide:spoils.pay.thulium*2@Crystalys#1}} | {{guide:spoils.pay.thulium*2.5@Crystalys#1}} |
| Опыт за уничтожение | {{guide:spoils.pay.experience@Crystalys#1}} | {{guide:spoils.pay.experience*1.5@Crystalys#1}} | {{guide:spoils.pay.experience*2@Crystalys#1}} | {{guide:spoils.pay.experience*2.5@Crystalys#1}} |
| Честь за уничтожение | {{guide:spoils.pay.honor@Crystalys#1}} | {{guide:spoils.pay.honor*1.5@Crystalys#1}} | {{guide:spoils.pay.honor*2@Crystalys#1}} | {{guide:spoils.pay.honor*2.5@Crystalys#1}} |

### Dungeon Crystalys Twin

- **Выглядит как**: Crystalys, размер ×1,4
- **Летает стаями по**: 1
- **Награда и добыча как у**: Crystalys

|  | Этап 1 | Этап 2 | Этап 3 | Осквернённое подземелье |
| :--- | ---: | ---: | ---: | ---: |
| Корпус | {{guide:vitals.hull@Dungeon Crystalys Twin}} | {{guide:vitals.hull*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.hull*2@Dungeon Crystalys Twin}} | {{guide:vitals.hull*2.5@Dungeon Crystalys Twin}} |
| Щит | {{guide:vitals.shield@Dungeon Crystalys Twin}} | {{guide:vitals.shield*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.shield*2@Dungeon Crystalys Twin}} | {{guide:vitals.shield*2.5@Dungeon Crystalys Twin}} |
| Урон лазеров (залп в секунду) | {{guide:vitals.dps@Dungeon Crystalys Twin}} | {{guide:vitals.dps*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.dps*2@Dungeon Crystalys Twin}} | {{guide:vitals.dps*4@Dungeon Crystalys Twin}} |
| Скорость | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} |
| Дальность лазеров | 900 | 900 | 900 | 900 |
| Радиус агрессии | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} |
| Награда и добыча, множитель к оригиналу | ×2 | ×3 | ×4 | ×5 |
| Кредиты за уничтожение | {{guide:spoils.pay.credits*2@Crystalys#1}} | {{guide:spoils.pay.credits*3@Crystalys#1}} | {{guide:spoils.pay.credits*4@Crystalys#1}} | {{guide:spoils.pay.credits*5@Crystalys#1}} |
| Thulium за уничтожение | {{guide:spoils.pay.thulium*2@Crystalys#1}} | {{guide:spoils.pay.thulium*3@Crystalys#1}} | {{guide:spoils.pay.thulium*4@Crystalys#1}} | {{guide:spoils.pay.thulium*5@Crystalys#1}} |
| Опыт за уничтожение | {{guide:spoils.pay.experience*2@Crystalys#1}} | {{guide:spoils.pay.experience*3@Crystalys#1}} | {{guide:spoils.pay.experience*4@Crystalys#1}} | {{guide:spoils.pay.experience*5@Crystalys#1}} |
| Честь за уничтожение | {{guide:spoils.pay.honor*2@Crystalys#1}} | {{guide:spoils.pay.honor*3@Crystalys#1}} | {{guide:spoils.pay.honor*4@Crystalys#1}} | {{guide:spoils.pay.honor*5@Crystalys#1}} |

<!-- dungeons-enemies:end -->

## Полководец {#the-warlord}

Полководец ждёт в зале на дальнем конце лабиринта, и его падение оплачивает прохождение. Отдельного уничтожения он не оплачивает, в отличие от остальных пришельцев. Это огромно выросший Crystalys. Его корпус и щит растут вместе с размером группы: чем больше пилотов входит, тем он крепче, пропорционально. Он никогда не покидает свой зал, закрыта дверь или открыта: он остаётся между стенами зала и не охотится по коридорам. Пилот снаружи может выманить его только к краю зала, а через открытую дверь он всё равно стреляет по всему, до чего достаёт его лазер. Свои способности он использует по одной, в случайном порядке, у каждой своя перезарядка. Начиная с этапа 2 его лазер бьёт сразу по двум пилотам: два ближайших пилота, которых он видит, получают каждый по целому залпу.

<!-- dungeons-boss:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **Выглядит как**: Crystalys, размер ×3
- **Восстановление щита**: 3 000 в секунду, через 15 с без урона

|  | Этап 1 | Этап 2 | Этап 3 | Осквернённое подземелье |
| :--- | ---: | ---: | ---: | ---: |
| Корпус | {{guide:vitals.hull@Dungeon Warlord}} | {{guide:vitals.hull*1.5@Dungeon Warlord}} | {{guide:vitals.hull*2.5@Dungeon Warlord}} | {{guide:vitals.hull*3.5@Dungeon Warlord}} |
| Щит | {{guide:vitals.shield@Dungeon Warlord}} | {{guide:vitals.shield*1.5@Dungeon Warlord}} | {{guide:vitals.shield*2.5@Dungeon Warlord}} | {{guide:vitals.shield*3.5@Dungeon Warlord}} |
| Урон лазеров (залп в секунду) | {{guide:vitals.dps*0.875~1.125@Dungeon Warlord}} | По {{guide:vitals.dps*1.3125~1.6875@Dungeon Warlord}} на каждого из 2 пилотов | По {{guide:vitals.dps*1.75~2.25@Dungeon Warlord}} на каждого из 2 пилотов | По {{guide:vitals.dps*2.45~3.15@Dungeon Warlord}} на каждого из 2 пилотов |
| Скорость | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} |
| Дальность лазеров | 1 100 | 1 100 | 1 100 | 1 100 |

Корпус и щит выше указаны для группы из 5. Они растут вместе с группой: это корпус и щит Полководца вместе, в зависимости от числа пилотов в группе на момент старта подземелья.

| Пилотов в группе | Этап 1 | Этап 2 | Этап 3 | Осквернённое подземелье |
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

### Запертый зал {#the-locked-room}

Дверь зала Полководца заперта с момента открытия подземелья, и пока она заперта, Полководца нельзя ранить: ни лазер, ни ракета, ни взрыв его не касаются, и он не использует никаких способностей. Дверь открывается насовсем, когда уничтожены **три четверти Crystalys и их Twin**, с которыми создано подземелье, с округлением вверх (таблица пришельцев выше считает их для группы из 5,  Дверь ждёт и зоны добычи: **нужно захватить каждую зону добычи лабиринта**, а зона считается захваченной, когда её шкала удержания заполнена и открылось голосование (см. [Зоны добычи](#loot-zones)). Дверь открывается, только когда выполнены оба условия. Считаются Crystalys и Twin из стай лабиринта, и кем бы они ни были уничтожены. Стая выходит, только когда пилот влетает на её участок коридора, поэтому группе нужно найти достаточно стай, чтобы дверь открылась. Для двери не считаются остальные пришельцы, волны зон добычи, Goombah, которых призывает Полководец, и сам Полководец.

Окно Подземелье клана считает, сколько их ещё нужно уничтожить, чтобы открыть зал, и сообщает значком, что Полководца нельзя ранить, а сообщение говорит вам, когда зал отперт. Стая, которая ещё не вышла, считается целиком, так что группе нужно найти в лабиринте Crystalys и их Twin и влететь на их участки коридора. **Остальные пришельцы не исчезают, когда дверь открывается.** Они остаются в лабиринте, выходят, когда пилот влетает на их участок коридора, и их можно уничтожать, как раньше, так что группа, если хочет, может уничтожить всех до боя с Полководцем: счётчик пришельцев в окне идёт до всех пришельцев, с которыми создано подземелье, и показывает полный, когда не осталось ни одного. Они платят, когда падают ([что платят пришельцы](#what-the-aliens-pay)), а те, кто ещё жив, когда Полководец падает, уходят вместе с подземельем. На миникарте дверь — красная линия, пока заперта, и зелёная, когда открыта. Подземелье никогда не бывает ловушкой: лимит времени всё равно завершает подземелье, дверь которого остаётся закрытой, а администратор может отпереть зал застрявшего подземелья. Окно считает и пришельцев, которых ещё нужно уничтожить, и зоны добычи, которые ещё нужно захватить, а подсказка двери на миникарте говорит, чего она ждёт.

### Его способности {#its-abilities}

- **Красное кольцо** Ауры кражи жизни ранит каждого пилота внутри и лечит Полководца полученным уроном. У Поглощения щита тоже есть красное кольцо: оно высасывает щиты пилотов внутри и заряжает щит Полководца. В обоих случаях выйдите из кольца или встаньте за стену.
- **Янтарные кольца** Падения метеоров показывают, куда через мгновение упадут метеоры. Не стойте на месте и выходите из кольца до падения.
- **Фокус на самом разыскиваемом** отмечает пилота, нанёсшего Полководцу больше всего урона, золотой скобкой на его корабле, и Полководец стреляет по нему лишним выстрелом каждую секунду, пока способность действует. Его прицел не меняется: он продолжает стрелять по ближайшему пилоту, которого видит, так что отмеченный пилот, если он же и ближайший, получает оба. Для лишнего выстрела нужна прямая видимость и дальность лазера Полководца, так что стена или небольшое расстояние спасают. Способность не начинается, пока никто не нанёс урона.
- **Ракетный залп** выпускает по самонаводящейся ракете в каждого пилота, которого видит Полководец, и, пока способность действует, каждые несколько секунд повторяет это. Стена на пути останавливает ракету. Кольцо показывает, за каким пилотом следует ракета. EMP Charge или маскировка сбивают их со следа.
- **Подмога роя** — это Полководец, призывающий своих Goombah. Пока они живы, его нельзя ранить, и он не стреляет и не использует других способностей. Уничтожьте их всех: баннер считает, сколько осталось. Если проходит минута, Полководца снова можно ранить, а оставшиеся Goombah остаются и продолжают бой. Они не считаются для зала босса и ничего не платят.
- **Зона хаоса** — фиолетовое кольцо на земле вокруг Полководца; пока она действует, кольцо движется туда же, куда идёт Полководец. Никто внутри кольца не может атаковать ни лазерами, ни ракетами, хотя ремонт, маскировка и полёт работают, а Полководец и его пришельцы стреляют как обычно. Кольцо появляется за мгновение до действия: выйдите из него и оставайтесь снаружи, потому что оно следует за Полководцем. Пилот снаружи по-прежнему может стрелять, пока до цели достаёт его оружие.
- **Призрачное копьё** заставляет Полководца исчезнуть на секунду. Затем он возвращается в другом месте своего зала с тремя своими иллюзиями. Пока иллюзия жива, она стреляет по ближайшему пилоту, которого видит, половиной залпа Полководца и каждую секунду лечит корпус и щит Полководца (цифры есть в таблице способностей). У иллюзий свой корпус: уничтожьте их, чтобы остановить лечение. Они ничего не платят и исчезают вместе с Полководцем, когда он падает. Полководца можно уничтожить, пока они живы.
- **Радиационный бублик** зажигает три радиационных кольца вокруг места, где стоял Полководец, когда начал способность, одно за другим от Полководца наружу, с одной-двумя секундами между кольцами. Каждое кольцо показывает оба своих края за мгновение до того, как вспыхнет, а затем несколько секунд жжёт каждого пилота внутри, прямо по корпусу (время и долю корпуса в секунду даёт таблица способностей). Кольцо не гаснет, когда вспыхивает следующее: два кольца, а на высоких этапах и все три, могут жечь одновременно. Дыра вокруг Полководца, земля между кольцами и земля за последним кольцом безопасны: оставайтесь на них и покидайте кольцо до того, как оно вспыхнет. Стена не останавливает радиацию, а маскировка не спасает от неё пилота; Защита от радиации снижает дозу.

<!-- dungeons-abilities:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Способность | Подготовка | Длится | Перезарядка | Радиус кольца (ед.) | Полководец восстанавливает не больше |
| :--- | ---: | :--- | ---: | ---: | :--- |
| **Аура кражи жизни** | 2 с | 15 с | 2 мин | 900 | 8% корпуса и щита |
| **Падение метеоров** | 1,5 с | Залпов: 3, интервал 4 с | 2 мин | 546 | – |
| **Фокус на самом разыскиваемом** | 1 с | 20 с | 2 мин | – | – |
| **Ракетный залп** | 1,5 с | 45 с | 2 мин | – | – |
| **Поглощение щита** | 2 с | 15 с | 2 мин | 900 | 6% щита |
| **Подмога роя** | 2 с | До 1 мин | 3 мин | – | – |
| **Зона хаоса** | 2 с | 15 с | 2 мин | 900 | – |
| **Призрачное копьё** | 1,5 с | 1 с | 2 мин | – | – |
| **Радиационный бублик** | 1 с | До 10 с | 75 с | 2 150 | – |

| Способность | Этап 1 | Этап 2 | Этап 3 | Осквернённое подземелье |
| :--- | :--- | :--- | :--- | :--- |
| **Аура кражи жизни** | {{guide:behaviour.ability:lifesteal.drainPerSec@Dungeon Warlord}} в секунду | {{guide:behaviour.ability:lifesteal.drainPerSec*1.25@Dungeon Warlord}} в секунду | {{guide:behaviour.ability:lifesteal.drainPerSec*1.5@Dungeon Warlord}} в секунду | {{guide:behaviour.ability:lifesteal.drainPerSec*1.75@Dungeon Warlord}} в секунду |
| **Падение метеоров** | Метеоров за залп: 6, по {{guide:behaviour.ability:meteor.damage@Dungeon Warlord}} каждый | Метеоров за залп: 8, по {{guide:behaviour.ability:meteor.damage*1.25@Dungeon Warlord}} каждый | Метеоров за залп: 10, по {{guide:behaviour.ability:meteor.damage*1.5@Dungeon Warlord}} каждый | Метеоров за залп: 12, по {{guide:behaviour.ability:meteor.damage*1.75@Dungeon Warlord}} каждый |
| **Фокус на самом разыскиваемом** | {{guide:vitals.dps*1.3125~1.6875@Dungeon Warlord}} за дополнительный заряд по пилоту, нанёсшему больше всего урона, один каждые 1 с | {{guide:vitals.dps*1.96875~2.53125@Dungeon Warlord}} за дополнительный заряд по пилоту, нанёсшему больше всего урона, один каждые 1 с | {{guide:vitals.dps*2.625~3.375@Dungeon Warlord}} за дополнительный заряд по пилоту, нанёсшему больше всего урона, один каждые 1 с | {{guide:vitals.dps*3.675~4.725@Dungeon Warlord}} за дополнительный заряд по пилоту, нанёсшему больше всего урона, один каждые 1 с |
| **Ракетный залп** | {{guide:behaviour.ability:barrage.damageMin@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage@Dungeon Warlord}} за ракету по каждому пилоту, одна каждые 15 с | {{guide:behaviour.ability:barrage.damageMin*1.25@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.25@Dungeon Warlord}} за ракету по каждому пилоту, одна каждые 15 с | {{guide:behaviour.ability:barrage.damageMin*1.5@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.5@Dungeon Warlord}} за ракету по каждому пилоту, одна каждые 15 с | {{guide:behaviour.ability:barrage.damageMin*1.75@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.75@Dungeon Warlord}} за ракету по каждому пилоту, одна каждые 15 с |
| **Поглощение щита** | {{guide:behaviour.ability:absorb.drainPerSec@Dungeon Warlord}} щита в секунду | {{guide:behaviour.ability:absorb.drainPerSec*1.25@Dungeon Warlord}} щита в секунду | {{guide:behaviour.ability:absorb.drainPerSec*1.5@Dungeon Warlord}} щита в секунду | {{guide:behaviour.ability:absorb.drainPerSec*1.75@Dungeon Warlord}} щита в секунду |
| **Подмога роя** | Goombah: 12 | Goombah: 18 | Goombah: 24 | Goombah: 30 |
| **Зона хаоса** | Пилоты внутри кольца не могут атаковать | Пилоты внутри кольца не могут атаковать | Пилоты внутри кольца не могут атаковать | Пилоты внутри кольца не могут атаковать |
| **Призрачное копьё** | Иллюзий: 3; каждая стреляет 50% от залпа Полководца и, пока жива, лечит Полководца на 50 000 корпуса и 50 000 щита в секунду | Иллюзий: 3; каждая стреляет 50% от залпа Полководца и, пока жива, лечит Полководца на 50 000 корпуса и 50 000 щита в секунду | Иллюзий: 3; каждая стреляет 50% от залпа Полководца и, пока жива, лечит Полководца на 50 000 корпуса и 50 000 щита в секунду | Иллюзий: 3; каждая стреляет 50% от залпа Полководца и, пока жива, лечит Полководца на 50 000 корпуса и 50 000 щита в секунду |
| **Радиационный бублик** | Колец: 3, зажигаются одно за другим; каждое горит 2 с и отнимает 8% корпуса пилота в секунду | Колец: 3, зажигаются одно за другим; каждое горит 3 с и отнимает 8% корпуса пилота в секунду | Колец: 3, зажигаются одно за другим; каждое горит 4,5 с и отнимает 8% корпуса пилота в секунду | Колец: 3, зажигаются одно за другим; каждое горит 6 с и отнимает 8% корпуса пилота в секунду |

<!-- dungeons-abilities:end -->

### Его три этапа {#its-three-steps}

<!-- mob-ladder:begin -->
<!-- Generated from server/Resources/MobAbilities.json (and the client's locales/<language>/mobs.toml) by scripts/mob-abilities-wiki.sh: don't edit by hand. -->

У Warlord три этапа ([как они работают](/wiki/03-Mechanics/Special-Abilities.md#the-bosses-three-steps)); каждый происходит один раз.

- **Ниже двух третей**: Пауза между его способностями сокращается до 4 с, а их ожидание до ×0,75.
- **Ниже трети**: Пауза сокращается до 2 с, ожидание до ×0,5, а урон растёт до ×1,25; он применяет один бесплатный залп Meteor, а его Swarm никогда не возвращается чаще, чем раз в 120 с.
- **Пауза на каждом этапе.** Когда начинается этап, Warlord нельзя ранить в течение 3 с.

<!-- mob-ladder:end -->

## Зоны добычи {#loot-zones}

Кольцо на полу лабиринта отмечает каждую зону добычи, как только группа её нашла. Постойте внутри немного, и зона просыпается, а к ней идёт волна пришельцев. Тогда группа должна **удерживать** зону: держать внутри пилота, пока полоса не заполнится. Чем больше пилотов в кольце, тем быстрее заполняется полоса: число рядом с полосой говорит, во сколько раз быстрее, а таблица ниже даёт время. Достаточное число пришельцев в кольце останавливает полосу (список ниже говорит, сколько), а когда внутри никого нет, она откатывается назад, так что сначала расчистите волну. Когда зона открывается, группа видит три разные карты и **голосует** за одну. Зона открывается один раз, и её волна не приходит снова. Голосование — это отдельное небольшое окно у правого края экрана со строкой для каждой награды: её картинка, название, сколько вы получите и сколько у неё голосов. Наведите курсор на строку, чтобы прочитать, что это и кому достанется, и нажмите на строку, чтобы проголосовать за неё (нажмите на другую строку, чтобы изменить голос). Окно открывается само при каждом голосовании и не закрывает бой, так что можно лететь дальше, пока группа выбирает. Перетащите его куда угодно или закройте красным огоньком; кнопка **Выбрать** в окне Подземелье клана открывает его снова. Ваш голос по-прежнему учитывается, а обратный отсчёт идёт, пока окно закрыто.

<!-- dungeons-zones:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **Зоны добычи**: 6 в каждом лабиринте
- **Радиус**: 450 ед.
- **Пробуждение**: Стоять внутри кольца 2 с
- **Удержание**: Держите внутри пилота 30 с. Шкала останавливается, пока в кольце 3 или больше пришельцев, и откатывается, пока внутри никого нет
- **Выбор**: У группы есть 45 с на голосование. Оно заканчивается раньше, если проголосовали все присутствующие пилоты или одна карта набрала больше половины голосов

Чем больше пилотов в кольце, тем быстрее удерживается зона. Сколько времени занимает удержание зоны:

| Пилотов в кольце | Время удержания зоны |
| :--- | ---: |
| 1 | 30 с |
| 2 | 20 с |
| 3 | 15 с |
| 4 | 12 с |
| 5 или больше | 10 с |

<!-- dungeons-zones:end -->

### Бустеры {#boosters}

На этапах 2 и 3 группа зарабатывает бустеры, уничтожая пришельцев подземелья. Бустер выпадает за каждую десятую часть пришельцев: когда уничтожена десятая часть, потом две десятых и так далее, пока не уничтожены все, всего десять выпадений. Считается каждый пришелец, с которым создано подземелье, независимо от того, кто его уничтожил (это счёт уничтоженных пришельцев в окне Подземелье клана); волны зон добычи и пришельцы, которых зовёт Полководец, не считаются, поэтому зона бустера не приносит. При каждом выпадении каждый пилот получает окно в полминуты, чтобы выбрать себе временный бустер из трёх, которые игра случайно берёт из пяти: **Урон** (ваши лазеры бьют сильнее), **Прочность** (ваш корабль выдерживает больше корпуса), **Щит** (ваш щит выдерживает больше), **Скорость** (ваш корабль летит быстрее) и **Регенерация щита** (ваш щит восстанавливается быстрее). Нажмите на карту, чтобы выбрать её. Если вы не ответите вовремя, игра выберет Прочность за вас, а если Прочности среди трёх нет, то первый из них. Один выбор даёт 3% на этапе 3 и 1,5% на этапе 2, поэтому десять выборов складываются максимум до тридцати процентов на этапе 3 и до пятнадцати процентов на этапе 2, какие бы виды это ни были. На этапе 1 бустеров нет. Три бустера — это строки небольшого отдельного окна, как и при голосовании за награду: оно открывается само при каждом выпадении у правого края экрана, а полминуты — его обратный отсчёт. Наведите курсор на строку, чтобы прочитать, что делает этот вид и сколько его у вас уже есть. Перетащите окно, закройте его красным огоньком или откройте снова кнопкой **Выбрать** в окне Подземелье клана.

Десятое выпадение приходит с последним пришельцем. Группа, уничтожившая всех пришельцев до боя с Полководцем, получает все десять выпадений; группа, открывшая зал Полководца и полетевшая дальше, получает выпадения за тех пришельцев, которых успела уничтожить, а оставшиеся остаются, и их всё ещё можно уничтожить. Когда бой с Полководцем начался, бустеры больше не выпадают.

Бустер действует, пока подземелье не пройдено. Если вы покидаете подземелье или вас уничтожили, вы теряете бустеры и получаете их обратно, когда влетаете снова. Значок под окном Подземелье клана перечисляет то, что у вас есть.

### Карты {#the-cards}

Карты вытягиваются по одной из набора ниже. Шанс — это шанс карты при одном розыгрыше. Каждая карта достаётся каждому оплаченному пилоту, карты снаряжения тоже: карта со многими копиями даёт каждому столько копий, а карта снаряжения даёт каждому свой предмет, выкованный для него. Пилот, которому не платят, не получает и карту, а зона, открытая в подземелье, которое провалено, ничего не платит.

<!-- dungeons-cards:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Карта | Этап 1 | Этап 2 | Этап 3 | Осквернённое подземелье | Шанс | Кому достаётся |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Thulium | 4 000 | 6 000 | 10 000 | 10 000 | 23,9% | Каждому оплаченному пилоту |
| Velkonite Reinforced Plate | 10 | 15 | 25 | 25 | 13,65% | Каждому оплаченному пилоту |
| Velkonite | 200 | 300 | 500 | 500 | 13,65% | Каждому оплаченному пилоту |
| Orvium | 200 | 300 | 500 | 500 | 13,65% | Каждому оплаченному пилоту |
| Ultra Core | 5 000 | 7 500 | 12 500 | 12 500 | 11,4% | Каждому оплаченному пилоту |
| Experimental Fusion Core | 3 000 | 4 500 | 7 500 | 7 500 | 9,1% | Каждому оплаченному пилоту |
| Dark Matter | 10 | 16 | 24 | 24 | 9,1% | Каждому оплаченному пилоту |
| Dark Matter Plate | 4 | 6 | 8 | 8 | 4,55% | Каждому оплаченному пилоту |
| Starfire-III | – | – | 1 | 1 | 0,07% | Каждому оплаченному пилоту |
| Helios Beam | – | – | 1 | 1 | 0,07% | Каждому оплаченному пилоту |
| Engine III | – | – | 1 | 1 | 0,07% | Каждому оплаченному пилоту |
| Adaptive Core III | – | – | 1 | 1 | 0,07% | Каждому оплаченному пилоту |
| Heavy Shield Core | – | – | 1 | 1 | 0,07% | Каждому оплаченному пилоту |
| Momentum Thruster IV | – | – | 1 | 1 | 0,07% | Каждому оплаченному пилоту |
| Impulse Thruster IV | – | – | 1 | 1 | 0,07% | Каждому оплаченному пилоту |
| Hull Plating II | – | – | 1 | 1 | 0,07% | Каждому оплаченному пилоту |
| Hull Plating III | – | – | 1 | 1 | 0,07% | Каждому оплаченному пилоту |
| Damage Amp IV | – | – | 1 | 1 | 0,07% | Каждому оплаченному пилоту |
| Crit Amp IV | – | – | 1 | 1 | 0,07% | Каждому оплаченному пилоту |
| Penetration Amp IV | – | – | 1 | 1 | 0,07% | Каждому оплаченному пилоту |
| Capacity Shield Cell IV | – | – | 1 | 1 | 0,08% | Каждому оплаченному пилоту |
| Absorption Shield Cell IV | – | – | 1 | 1 | 0,08% | Каждому оплаченному пилоту |

- **Снаряжение**: Карты с одним экземпляром — снаряжение: вместе 1% от всех карт

<!-- dungeons-cards:end -->

Карты с одной копией — это **снаряжение**, и предлагать его могут только подземелье этапа 3. Предмет снаряжения выковывается для каждого оплаченного пилота при выплате: каждый получает свой [ранг зачарования](/wiki/06-Items/Overview.md#item-enchants) с теми же шансами, что и предмет, который вы создаёте в Сборочном цехе, так что большинство выпадает Стандартным, а более высокий ранг, вплоть до Вознесённого, с бонусами — редкая находка. Каждая деталь также бросает свою [целостность](/wiki/06-Items/Forge.md#integrity-and-fractures), как и у изготовленной детали.

## Плата {#pay}

Когда Полководец падает, каждому пилоту, заслужившему плату, платят один раз за прохождение. Карты, выбранные группой, добавляются к плате этапа. Множителя мира нет: плата одинакова в каждом мире.

**Orvium Reinforced Plates**, а также **Echo Shard** и **Lattice Shard** Кузницы не входят в карты голосования. Они часть платы за этап, и каждый оплаченный пилот получает их один раз за прохождение. **Heartshard** платят иначе: как именно, сказано в строке под таблицей. Предметы, которые платит прохождение, не продаются: вы не можете [продать их на аукционе](/wiki/03-Mechanics/Auction.md#marketable-items).

<!-- dungeons-pay:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Этап | Честь | Опыт | Кредиты | Thulium | Боеприпасы x4 | Orvium Reinforced Plates | Echo Shards | Lattice Shards | Очки рейтинга PvE |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Этап 1** | 25 000 | 600 000 | 5 000 000 | 8 000 | 4 000 | 5 | 24 | 10 | 850 |
| **Этап 2** | 50 000 | 1 500 000 | 10 000 000 | 18 000 | 9 000 | 10 | 16 | 12 | 2 000 |
| **Этап 3** | 100 000 | 2 400 000 | 17 500 000 | 30 000 | 15 000 | 15 | 16 | 14 | 3 400 |
| **Осквернённое подземелье** | 200 000 | 3 300 000 | 25 000 000 | 42 000 | 21 000 | 20 | 16 | 16 | 5 300 |

- **Heartshards**: 1 за первое оплачиваемое прохождение каждого этапа за сезон и с шансом 5% ещё один за каждое оплачиваемое прохождение.

<!-- dungeons-pay:end -->

### Кому платят {#who-is-paid}

Эти правила решают, кому платят **за прохождение**. Прохождение играется до конца, даже если не платит ничего, и экран результата говорит почему. Вход никогда не отклоняют из-за того, что вам уже заплатили за этап: само прохождение просто ничего не платит, а пришельцы, которым вы нанесли урон, всё равно платят вам ([что платят пришельцы](#what-the-aliens-pay)). Пришельцы читают те же правила, уничтожение за уничтожением, кроме доли в бою и двух лимитов.

<!-- dungeons-rules:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **День**: Этап платит пилоту один раз в сутки UTC: в день, когда падает Полководец
- **Неделя**: За неделю UTC (с понедельника по воскресенье) пилоту платят за прохождения этапов не более 14 раз
- **Внутри**: Не меньше 2 мин в сумме
- **Вклад в бой**: Хотя бы одно из этого: нанёс 0,1% корпуса и щита Полководца; уничтожил пришельцев подземелья: 10; вылечил других пилотов на 50 000 во время боя с Полководцем

<!-- dungeons-rules:end -->

### Сколько стоят день и неделя {#what-a-day-and-a-week-are-worth}

Сколько пилот может получить за прохождения за один день и за лучшую неделю, которую допускают лимиты (плата пришельцев идёт сверх этого). Последний столбец — то, что плата добавляет к вашим [очкам PvE](/wiki/03-Mechanics/Ranks.md#how-you-earn-pve-points).

<!-- dungeons-totals:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Награда каждому пилоту | Честь | Опыт | Кредиты | Thulium | Боеприпасы x4 | Orvium Reinforced Plates | Echo Shards | Lattice Shards | Очки рейтинга PvE |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Один день, каждый этап по разу | 375 000 | 7 800 000 | 57 500 000 | 98 000 | 49 000 | 50 | 72 | 52 | 11 550 |
| Лучшая неделя: 7 × Осквернённое подземелье и 7 × Этап 3 | 2 100 000 | 39 900 000 | 297 500 000 | 504 000 | 252 000 | 245 | 224 | 210 | 60 900 |

Опыт и честь за оплаченное прохождение учитываются в ваших очках рейтинга PvE: одно очко за каждые 1 000 опыта и одно за каждые 100 чести.

<!-- dungeons-totals:end -->

### Что платят пришельцы {#what-the-aliens-pay}

Каждый пришелец подземелья платит, когда падает, и роняет добычу, как пришелец игры, по образцу которого он сделан: Dungeon Goombah — как [Goombah](/wiki/04-Aliens/Goombah.md), Dungeon Crystalys и его Twin — как [Crystalys](/wiki/04-Aliens/Crystalys.md), Dungeon Pirate — как Pirate Boss (страница [Рой Pirate](/wiki/05-Swarms/Pirate-Swarm.md)). Уничтожение пришельца платит и роняет то, что платит и роняет оригинал, **умноженное на отношение их корпуса и щита вместе**: пришелец, такой же прочный, как оригинал, платит столько же, сколько оригинал; вдвое более прочный платит вдвое больше и роняет вдвое больше каждого предмета, и так далее. Раздел каждого вида пришельцев под заголовком [Пришельцы](#the-aliens) называет это отношение и плату за одно уничтожение на каждом этапе.

- **Кому платят.** Пилотам, которые ранили пришельца, по нанесённому урону, как у пришельцев роёв: пилот или группа, лишь задевшие его, не получают ничего, группа получает плату как один, а внутри группы участники, которые находятся рядом с обломками и недавно стреляли, делят выплату по уровню. Пилот, не нанёсший пришельцу урона, ничего за него не получает, как бы близко ни пролетал, а пришелец, которого не ранил ни один пилот, не платит никому. Тот, кто вышел или пробыл внутри слишком мало, ничего не получает за пришельцев, а его долю получают остальные. Тот, кто уже получил плату за этап сегодня или исчерпал все оплачиваемые прохождения недели, получает плату и за пришельцев — по ставке оригинала (см. **Лимиты**), и это никогда ничего не отнимает у пилотов, которым платят правила выше. За уничтожение долю в бою не требуют: ранить пришельца и есть доля. Если участник группы, нанёсший больше всех урона, уничтожен или не на карте, участники рядом с обломками, недавно стрелявшие, делят выплату без него.
- **Что платят.** Кредиты, Thulium, опыт и честь, один раз за уничтожение. Плата — то, что платит оригинал в Alpha, во всех мирах: в подземелье нет множителя мира. Ваши бустеры, построение и бонусы клана действуют, как при любом уничтожении, а опыт идёт в ваши [очки PvE](/wiki/03-Mechanics/Ranks.md#how-you-earn-pve-points) так же, как опыт прохождения.
- **Добыча.** Она выпадает по шансам оригинала, кроме Echo Shard: его шанс вдвое выше, и он выпадает сразу по два, затем каждое количество умножается на отношение (доля единицы — это шанс получить ещё одну). Добыча падает ящиком у обломков: сначала для пилота, нанёсшего больше всего урона, и его клана, потом для любого на карте, а затем исчезает. Если в [группе](/wiki/03-Mechanics/Groups.md) пилота, нанёсшего больше всего урона, двое или больше пилотов [заработали долю](/wiki/03-Mechanics/Cargo.md#personal-crates) и могут её получить, добыча вместо этого делится поровну по [персональным контейнерам](/wiki/03-Mechanics/Cargo.md#personal-crates), по одному каждому; сначала каждый принадлежит только своему пилоту, потом любому на карте. Участник группы, не заработавший долю или пробывший внутри слишком мало, контейнера не получает; не получает его и пилот, которого сдерживает лимит дня или недели, если пришельца ранил и пилот, которому платят правила выше (см. **Лимиты**). Другие группы и пилоты, летящие в одиночку, получают плату за свою долю, но контейнера из этой добычи не получают. Карта вмещает лишь определённое число ящиков сразу, поэтому подбирайте их по ходу боя; то, что лежит на карте при закрытии подземелья, уходит вместе с ним. В отличие от предметов прохождения, это обычная добыча пришельца: её можно [продать на аукционе](/wiki/03-Mechanics/Auction.md#marketable-items), если предмет продаваемый.
- **Что не платит.** Полководец не платит за уничтожение, только за прохождение. Goombah, которых он зовёт, не платят ничего, потому что призыв повторяется, пока длится бой. Для [миссий](/wiki/03-Mechanics/Quests.md#where-it-counts) они всё равно засчитываются, как любой Dungeon Goombah.
- **Не уничтожение игры.** Уничтожение в подземелье не засчитывается в достижения, счётчики уничтожений, очки вайпа, очки PvE за уничтожение, дронов и P.E.T. В задания оно засчитывается только в двух случаях ([Где засчитывается](/wiki/03-Mechanics/Quests.md#where-it-counts)): для шага, который требует собственных пришельцев подземелья, например Dungeon Goombah, и для шага на убийство, который не называет сектор: там Dungeon Goombah засчитывается как Goombah, а Dungeon Crystalys и его Twin — как Crystalys.
- **Лимиты.** Лимиты дня и недели выше задерживают **прохождение** и собственную ставку подземелья для его пришельцев, но не плату пришельцев. Пилот, которому уже заплатили за этап сегодня или который исчерпал все оплачиваемые прохождения недели, всё равно получает за каждого раненого им пришельца то, что платит оригинал: без отношения корпуса и щита (Twin и пришельцы поздних этапов прочнее своих оригиналов, поэтому платят такому пилоту меньше, чем остальным), без бонуса Echo Shard и без множителя мира, как и всем здесь. Его часть — его доля всего урона, нанесённого им и пилотами, которым платят правила выше: пятая часть урона — это пятая часть платы оригинала, и, как везде, доля меньше двадцатой ничего не стоит. Она выплачивается сверх того, что получают остальные пилоты, чья часть не меняется. Если пришельца ранили только такие пилоты, они делят всю его плату по урону, а его добыча выпадает, как у любого пришельца здесь: ящиком пилота, нанёсшего больше всего урона, или, внутри его группы, персональным контейнером для каждого пилота, [заработавшего долю](/wiki/03-Mechanics/Cargo.md#personal-crates); если его ранил и пилот, которому платят правила выше, добыча принадлежит ему, а им достаётся только плата. Подземелье, которое не пройдено, платит за уничтожения, как сказано выше, и ничего за прохождение.

## Награда банка клана {#clan-bank-reward}

Банку клана тоже платят, кредитами, а не Thulium, когда клан впервые за сезон проходит этап. Клан должен быть достаточно старым, и достаточному числу пилотов этого прохождения должны заплатить. Банку платят один раз за каждый этап за сезон.

<!-- dungeons-clan:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Этап | Кредиты для банка клана |
| :--- | ---: |
| **Этап 1** | 10 000 000 |
| **Этап 2** | 20 000 000 |
| **Этап 3** | 30 000 000 |
| **Осквернённое подземелье** | 40 000 000 |

- **Возраст клана**: Не меньше 3 дн.
- **Оплаченных пилотов**: Не меньше 3 в подземелье

<!-- dungeons-clan:end -->

## Советы {#tips}

- Уничтожьте волну зоны, прежде чем пытаться её удержать, и сражайтесь внутри кольца, если пришельцы зашли.
- Приведите всю группу в зону: чем больше пилотов в кольце, тем быстрее зона удерживается.
- Ищите в лабиринте Crystalys и их Twin и захватывайте каждую зону добычи: дверь Полководца открывается, когда три четверти из них мертвы и захвачена каждая зона, и не раньше. Остальные пришельцы могут подождать, а могут быть уничтожены тоже.
- Используйте стены: лазеры их не пробивают, красные кольца аур Полководца на них обрываются, и стена останавливает также его ракеты.
- Приберегите EMP Charge для Ракетного залпа.
- Когда Полководец призывает своих Goombah, уничтожьте их первыми: пока они не исчезнут, его нельзя ранить. В Зоне хаоса выйдите из кольца, прежде чем стрелять.
- Следите за часами в окне Подземелье клана. Когда время выходит, подземелье проваливается и прохождение ничего не платит.
