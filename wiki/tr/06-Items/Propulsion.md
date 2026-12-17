<!-- wiki-i18n source: 9ead3d31bf4cc109 -->
<!-- wiki-i18n title: Tahrik -->
# Tahrik ve hız {#propulsion-speed}

Tahrik sistemleri geminin hareket hızını ve manevra kabiliyetini belirler.

## Bir dakikada {#in-one-minute}

- **Motorlar hız üretir, iticiler onların içinde durur ve ona katkı yapar.** Bir motor bir ila üç itici alır (Engine I bir, Engine II iki, Engine III ve Engine IV üç); Uyarlanabilir Çekirdek de öyle (kaç tane olduğunu kademesi belirler).
- **İki aile, her birinde beş kademe.** Impulse Thruster ailesi en çok sabit hızı ekler. Momentum Thruster ailesi daha az sabit hız ekler ve hızı daha çok çarpar. İki ailede de her kademe bir altındakinden iki sayıda da daha iyidir.
- **Hangisi nereye.** Kural olarak tam dolu bir Engine III ya da IV motoruna (üç itici) Momentum Thruster, Uyarlanabilir Çekirdeğe Impulse Thruster tak; daha küçük motorlarda ikisi I. ve II. kademede birbirine yakındır, III. kademeden itibaren Impulse öndedir. [Aşağıdaki tablo](#which-thruster-where) sayıları verir. En hızlı motor, üç Momentum Thruster V taşıyan bir Engine IV’tür: 63,3 hız yapar.
- **Nasıl edinilir.** Her ailenin I. kademesi 20.000 krediye mal olur. II. ila V. kademeler Montaj’da, her biri bir alt kademeden üretilir; bir itici asla aile değiştirmez.

<!-- item-tree:begin -->
<!-- Generated from server/Data/Seeds/{items,recipes}.json and Resources/Rockets.json by scripts/trees-wiki.sh: don't edit by hand. -->

## Eşya ağacı {#item-tree}

Her Montaj ürünü önce kendi teknolojisini ister; araştırmanın ne kadar sürdüğünü görmek için bir eşyanın üzerine gel. Teknoloji ağacı, yakıt ve hızlandırma: [Araştırma](/wiki/03-Mechanics/Research.md).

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

## Motorlar {#engines}

Motorlar geminin ana itki kaynağıdır. Bir **yetenek yuvasındaki** motor ise bunun yerine sana özel etki sütunundaki **Afterburner** yeteneğini verir: on beş saniyelik bir hız patlaması (daha fazla motorla daha uzun) ve kendi başına itki eklemez (bkz. [Yetenekler](/wiki/03-Mechanics/Abilities.md)).

| Ad | Nadirlik | Temel hız | Hız bonusu % | Kalkan bonusu % | Yuvalar | Özel etki | Maliyet |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **Engine I** | Kalitesiz | +3,75 | +%1,6 | -%2 | 1 | Afterburner I | 20.000 kredi |
| **Engine II** | Sıradan | +7,5 | +%2,4 | -%8 | 2 | Afterburner II | Yalnızca üretilebilir |
| **Engine III** | Nadir | +11,25 | +%3,2 | -%15 | 3 | Afterburner III | Yalnızca üretilebilir |
| **Engine IV** | Ebedi | +15 | +%4 | -%15 | 3 | Afterburner IV | Yalnızca üretilebilir |

**Engine II**, [Montaj’da](/wiki/06-Items/Overview.md#upgrading-modules) bir Engine I eşyasından üretilir: 2.000 Thulium, 60 Ship Fragment, 1 Power Core ve 4 Velkonite Reinforced Plate gerekir. **Engine III** orada bir Engine II eşyasından üretilir: 4.000 Thulium, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit ve 4 Dark Matter Plate gerekir ([Dark Matter ve Dark Matter plakaları](/wiki/03-Mechanics/Dark-Matter.md)). Her biri harcadığı motorun büyüleme kademesini ve bonuslarını korur ([Modül yükseltmeleri](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Önce harcayacağın motoru gemiden çıkar (iticilerini de içinden al): takılı olan ya da itici barındıran bir motor harcanmaz. **Engine IV** bir Void-Forged eşyasıdır: Montaj onu bir Engine III’ten, Void Plate’ler, bir Abyssal Core, Dark Matter, 180.000 Thulium ve 18.000.000 krediyle üretir ([tarif](/wiki/06-Items/Overview.md#upgrading-modules)).

Motorların kalkan bonusu eşya verisinde yer alır, ama oyun onu hiç uygulamadı: motorlar kalkanlarını zayıflatmaz ve eşya kartları onu göstermez.

---

## İticiler {#thrusters}

İticiler, hız çıktısını artırmak için motorların ya da Uyarlanabilir Çekirdeklerin içine yerleştirilir. Her biri beş kademeli iki aile vardır: **Impulse Thruster** ailesi en çok sabit hızı ekler ve içinde durduğu motorun hızını biraz çarpar; **Momentum Thruster** ailesi daha az sabit hız ekler ve onu daha çok çarpar. İki ailede de her kademe bir altındakinden hem sabit hızda hem çarpanda daha iyidir. İticili bir motorun (ya da Uyarlanabilir Çekirdeğin) yaptığı hız **kendi temel hızı artı iticilerin sabit hız artışlarıdır; bunun tamamı da iticilerin hız çarpanlarının çarpımıyla çarpılır** ([hız nasıl hesaplanır](/wiki/03-Mechanics/Speed.md)): üç Momentum Thruster V taşıyan bir Engine IV (15 + 3 x 11,135) x 1,0935 x 1,0935 x 1,0935 = 63,3, üç Impulse Thruster V ile (15 + 3 x 14,025) x 1,02975 x 1,02975 x 1,02975 = 62,3 yapar; iki Impulse Thruster IV taşıyan bir Adaptive Core II ise (0 + 2 x 12,856) x 1,02603 x 1,02603 = 27,1 yapar (iki Momentum Thruster IV ile 24,8).

| Ad | Nadirlik | Sabit hız artışı | Hız çarpanı | Maliyet |
| :--- | :--- | :---: | :---: | :--- |
| **Impulse Thruster I** | Kalitesiz | +3,896 | x1,01488 | 20.000 kredi |
| **Impulse Thruster II** | Sıradan | +7,792 | x1,01859 | Yalnızca üretilebilir |
| **Impulse Thruster III** | Nadir | +11,688 | x1,02231 | Yalnızca üretilebilir |
| **Impulse Thruster IV** | Destansı | +12,856 | x1,02603 | Yalnızca üretilebilir |
| **Impulse Thruster V** | Ebedi | +14,025 | x1,02975 | Yalnızca üretilebilir |
| **Momentum Thruster I** | Kalitesiz | +3,657 | x1,04315 | 20.000 kredi |
| **Momentum Thruster II** | Sıradan | +7,315 | x1,05035 | Yalnızca üretilebilir |
| **Momentum Thruster III** | Nadir | +10,16 | x1,06473 | Yalnızca üretilebilir |
| **Momentum Thruster IV** | Destansı | +10,647 | x1,07912 | Yalnızca üretilebilir |
| **Momentum Thruster V** | Ebedi | +11,135 | x1,0935 | Yalnızca üretilebilir |

### Hangi itici nereye {#which-thruster-where}

Impulse daha çok sabit hız ekler, Momentum daha çok çarpar; bu yüzden hangisinin daha hızlı olduğu motorun zaten ne kadar hız yaptığına bağlıdır. Sabit hız, çarpılacak az hızın olduğu yerde en çok işe yarar: bir Uyarlanabilir Çekirdekte (kendi hızı yoktur) ve bir ya da iki iticili motorda. Çarpan, çarpılacak çok hızın olduğu tam dolu bir Engine III ya da IV motorunda en çok işe yarar ve orada Momentum Thruster her kademede kazanır. Her yuvada IV. kademe iticileriyle her birinin yaptığı hız:

| İticilerin yeri | Impulse Thruster IV ile | Momentum Thruster IV ile | Hangisi hızlı |
| :--- | :---: | :---: | :--- |
| Engine I, bir itici | 17,0 | 15,5 | Impulse |
| Engine II, iki itici | 35,0 | 33,5 | Impulse |
| Engine III, bir itici | 24,7 | 23,6 | Impulse |
| Engine III, iki itici | 38,9 | 37,9 | Impulse |
| Engine III, üç itici | 53,8 | 54,3 | Momentum |
| Adaptive Core II, iki itici | 27,1 | 24,8 | Impulse |

- **Düşük kademeler.** III. kademeden itibaren Impulse, tam dolu Engine III ya da IV dışında her yerde 0,1 ila 3,1 farkla öndedir. I. ve II. kademede tam dolu Engine III ya da IV dışında iki aile arasındaki fark en çok bir puandır: Impulse bir Engine I motorunda ve bir Adaptive Core I ya da II çekirdeğinde önde ya da başa baştır, Momentum bir ya da iki iticili Engine III ya da IV motorunda, iki iticili Engine II motorunda ve Adaptive Core III çekirdeğinde önde ya da başa baştır. İstisna tam dolu Engine III ya da IV: orada Momentum her kademede 0,2 ila 2,2 farkla öndedir.
- **En hızlı motor.** Üç Momentum Thruster V taşıyan bir Engine IV: 63,3; bu, bir Impulse ve iki Momentum Thruster V ile yapılan 63,2’nin ya da üç Impulse Thruster V ile yapılan 62,3’ün biraz üstündedir.

Bir iticinin [Demirhane’den](/wiki/06-Items/Forge.md) gelen hız çarpanı bonusu 1’in üstündeki kısmı büyütür (x1,0935 üzerindeki +%15 bonus x1,1075 yapar) ve Demirhane, x1,04 ya da daha düşük bir çarpana bonus vermez: Impulse ailesinin x1,01488 ila x1,02975 değerinde 0,005’ten azını ekler (x1,02975 üzerindeki +%15, x1,034 yapar). Bir Impulse Thruster bir bonus taşır (sabit hızı), bir Momentum Thruster iki.

Her ailenin I. kademesi 20.000 krediye satılır. II. ila V. kademeler [Montaj’da](/wiki/06-Items/Overview.md#upgrading-modules), her biri aynı ailenin bir alt kademedeki iticisinden üretilir (her kademe bir öncekinden: I’den II, II’den III, III’ten IV), Thulium, ganimet ve plakalarla: II. ya da III. kademe için Skylab’ından 4 Velkonite Reinforced Plate, IV. kademe için 4 Dark Matter Plate ve bir Ancient Control Unit. Bir itici asla aile değiştirmez: I. kademeyi satın alırken Impulse ya da Momentum ailesini seçersin. Her biri harcadığı iticinin büyüleme kademesini ve bonuslarını korur ([Modül yükseltmeleri](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). İticiler bir [yetenek yuvasına](/wiki/03-Mechanics/Abilities.md) takılmaz; motorların ve Uyarlanabilir Çekirdeklerin içine aittirler. V. kademe Void-Forged’dur: Montaj onu aynı ailenin IV. kademe iticisinden, Void Plate’ler, bir Abyssal Core, Dark Matter, 90.000 Thulium ve 9.000.000 krediyle üretir.

### Uzaylıları geride bırakmak {#outrunning-aliens}

Uzaylılar 120 (Seeker), 160 (Phantasm), 175 (Bulwark), 180 (Goombah) ve 230 (Crystalys) hızla uçar. Bir Engine II ve iki iticili bir Ostirion gemisi (temel hız 260), Impulse Thruster I ile 282,4, II ile 290,8, III ile 299,3, IV ile 302,0, V ile 304,8 hızla uçar: her kademe Crystalys’i geride bırakır, satın alınabilen Impulse Thruster I bile. Momentum ailesi o gemide bundan en fazla üç puan farkla uçar (Momentum Thruster I ile 282,7; II ila V ile sırasıyla 291,2, 298,5, 300,6 ve 302,7): iki ailenin de her kademesi Crystalys hızının üstündedir, en az 52,4 farkla.
