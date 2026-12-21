<!-- wiki-i18n source: f50f59f1a70ee092 -->
<!-- wiki-i18n title: Gövde Kaplaması -->
# Gövde Kaplaması {#hull-plating}

<!-- wiki-search: hull plate; hull plate slot; hull plate slots; plate slot; plate; armour; armor; hpl; gövde kaplaması; kaplama; gövde plakası; gövde plakası yuvası; plaka; zırh -->

Dormant sürüsünün incelenmesi zırh teknolojisinde ilerlemeleri ortaya koydu. Bu teknolojiyle gemiler gövdelerini geliştirebilir: **gövde kaplaması** (Hull Plating), bir geminin (ya da bir Abyssal Drone’un) gövde plakası yuvasına takılan ve ona gövde puanı ekleyen zırhtır. [Boosterlar](/wiki/06-Items/Boosters.md) sayfasındaki zamanlı bir bonus olan Hull Plating **Booster** ile aynı şey değildir.

![The Hull plates card of the Hangar: the slots researched hold Hull Plating, the others show a padlock](../../img/wiki-img/shots/hull-plates.jpg)

<!-- item-tree:begin -->
<!-- Generated from server/Data/Seeds/{items,recipes}.json and Resources/Rockets.json by scripts/trees-wiki.sh: don't edit by hand. -->

## Eşya ağacı {#item-tree}

Her Montaj ürünü önce kendi teknolojisini ister; araştırmanın ne kadar sürdüğünü görmek için bir eşyanın üzerine gel. Teknoloji ağacı, yakıt ve hızlandırma: [Araştırma](/wiki/03-Mechanics/Research.md).

```tree
Hull Plating I | hull-plating, uncommon | buy 5000 Thulium | /wiki/06-Items/Hull-Plating.md#the-three-platings
Hull Plating II | hull-plating, rare | craft 2500 Thulium, 300 s | research 86400 s, 86400 science, 25 Dark Matter | 1 Hull Plating I, 150 Ship Fragment, 20 Reinforced Hull Plate, 6 Power Core, 5 Dark Matter Plate | /wiki/06-Items/Hull-Plating.md#the-three-platings
Hull Plating III | hull-plating, epic | craft 4000 Thulium, 600 s | research 172800 s, 172800 science, 40 Dark Matter | 1 Hull Plating II, 300 Ship Fragment, 40 Reinforced Hull Plate, 12 Power Core, 1 Ancient Control Unit, 8 Dark Matter Plate | /wiki/06-Items/Hull-Plating.md#the-three-platings
Hull Plating IV | hull-plating, eternal | craft 9000000 Credits, 90000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Hull Plating III, 400 Ship Fragment, 140 Reinforced Hull Plate, 30 Power Core, 20 Dark Matter, 2 Leviathan Scale, 5 Void Plate, 1 Abyssal Core | /wiki/06-Items/Hull-Plating.md#the-three-platings

Hull Plating I => Hull Plating II => Hull Plating III => Hull Plating IV
```
<!-- item-tree:end -->

## Üç kaplama {#the-three-platings}

| Eşya | Eklediği gövde | Nereden gelir |
| :--- | ---: | :--- |
| **Hull Plating I** | 7.000 | Mağaza, 5.000 Thulium |
| **Hull Plating II** | 14.000 | Montaj, bir Hull Plating I kullanılarak |
| **Hull Plating III** | 20.000 | Montaj, bir Hull Plating II kullanılarak |

Hull Plating I satın alınır. **II ve III yükseltmedir**: Montaj bir alt kademeden bir kaplamayı harcar (envanterinde boşta olan) ve Thulium, malzeme ve **Dark Matter Plate** ister: II için 5, III için 8; başka her ekipman parçasının son kademesi ise 4 tane ve bir Ancient Control Unit ister. Her birinin önce teknolojisi gerekir; bu teknoloji [Araştırma](/wiki/03-Mechanics/Research.md#tree-hull-plating) sayfasındaki Gövde Kaplaması ağacındadır: II için 1 gün ve 25 Dark Matter, III için 2 gün ve 40, Dark Matter Plate teknolojisine ek olarak. Yukarıdaki ağaç fiyatları, malzemeleri ve süreleri gösterir.

[Demirhane](/wiki/06-Items/Forge.md) her kaplamayı kabul eder; bir yükseltme, harcadığı kaplamanın Demirhane kademesini ve bonusunu korur. Bir kaplamanın tek bir özelliği vardır, gövdesi; bu yüzden tek bir bonus taşır, kademeye göre +%2 ile +%15 arası: Yücelmiş kademedeki bir Hull Plating III en fazla 23.000 gövde puanı ekler. [Açık Artırma](/wiki/03-Mechanics/Auction.md) yalnızca Hull Plating II ve Hull Plating III eşyalarını listeler; Mağaza’nın sattığı Hull Plating I eşyasını asla.

## Gövde plakası yuvaları {#hull-plate-slots}

Gövde kaplaması yalnızca **gövde plakası yuvalarına** takılır; her geminin lazer, jeneratör, ekstra, yetenek ve dron yuvalarının yanında bir de bu kendine özgü yuva türü vardır (Abyssal Drone’un da bir tane vardır, aşağıdaki listeye bak). En çoğuna Montaj’da ürettiğin gemiler sahiptir: tablodaki dört gemi ve her seviyede bir tane artarak 5 ile 9 arası yuvası olan [Miyuki](/wiki/02-Ships/Miyuki.md):

| Gemi | Gövde plakası yuvaları | Tam bir Hull Plating III seti şunu ekler |
| :--- | ---: | ---: |
| **Paragon** | 5 | 100.000 |
| **Storm** | 8 | 160.000 |
| **Ironclad** | 15 | 300.000 |
| **Wraith** | 10 | 200.000 |

- **Üretilmiş gemide başta hepsi kilitli.** Bir yuva, Skylab’da araştırdığında açılır: her yuva için bir teknoloji, 1 saat ve 10 Dark Matter, ilkinden başlayarak sırayla. [Araştırma](/wiki/03-Mechanics/Research.md#ship-technologies) görünümü bir geminin yuvalarını, her biri için bir nokta bulunan tek bir kart olarak gösterir.
- **Mağazanın dört gemisinde üç yuva vardır, baştan açık.** Protos, Kitefin, Ostirion ve Nomad’ın her birinde 3 gövde plakası yuvası vardır ve araştırılacak bir şey yoktur: ilk uçuştan itibaren açıktırlar. Tam bir Hull Plating III seti her birine 60.000 ekler.
- **Tek bir gemi değil, bir gemi türü.** Paragon için açtığın yuvalar her Paragon tasarımında da açıktır ([Gemi tasarımları](/wiki/03-Mechanics/Ship-Designs.md)). Bir teknoloji kalıcı olarak senindir: sıfırlama onu korur.
- **İki konfigürasyon da bunları paylaşır.** Plakalar gemiye aittir: konfigürasyon değiştirmek onları takılı bırakır ve ikisinde de hangarda aynı plakalar görünür.
- **Karışık olabilir.** Bir yuva herhangi bir gövde kaplamasını alır, aynı türden iki tane de olabilir.
- **Bir dron da bir tane taşıyabilir.** Bir [Abyssal Drone](/wiki/03-Mechanics/Drones.md#abyssal-drone), lazer veya kalkan için olan ikisinin yanında, yalnızca gövde plakası alan üçüncü bir yuvaya sahiptir. Bu, geminin kendi yuvalarından biri değildir: araştırma gerektirmez, hiç yuvası olmayan bir gemide de çalışır ve plaka, gövdesini dronun takılı olduğu gemiye ekler.
- **Gövde oranın korunur.** Bir plakayı takmak ya da çıkarmak sahip olduğun gövde oranını korur; yani bir plaka seni ne iyileştirir ne de zarar verir.
- **Her ekipman gibi**, plakaları hangarda ya da bir güvenli bölgeden hangar penceresinde takar ve çıkarırsın, sahada asla. Araştırmadığın bir yuva plaka kabul etmez.

Hangarda **Gövde plakaları** kartı yuvaları gösterir. Açık bir yuva, her yuva gibi, sürükle bırak ile plaka alır; kilitli bir yuva kilit simgesi gösterir ve tıklamak Skylab’ın araştırmasını açar. Diğer özelliklerin yanındaki bir kutucuk takılı plakaların verdiğini toplar.

## Gövde nasıl toplanır {#how-the-hull-adds-up}

Bir plaka gövdesini geminin kendi gövdesine ekler; hangar ve Gemi penceresi büyük sayıyı gösterir. Geminin gövdesi artı plakaları, sonra her zaman geçtiği çarpanlardan geçer: bir [Hull Plating Booster](/wiki/06-Items/Boosters.md) ve kuşandığın [dron formasyonu](/wiki/03-Mechanics/Formations.md). Gövdeyi değiştiren bir tasarım (BUCKY tasarımında %25 fazladır) geminin kendi gövdesini değiştirir, plakalar bunun üstüne gelir. Bir Abyssal Drone’un yuvasındaki plaka da gövdesini aynı şekilde, geminin kendi plakalarının üstüne ekler.

## Gövde kaplaması mı, Hull Plating Booster mı? {#hull-plating-or-booster}

İki şey aynı adı paylaşır. **Hull Plating** (bu sayfa) zırhtır: bir geminin gövde plakası yuvasında duran ve takılı olduğu sürece gövdesini ekleyen bir plakadır. **Hull Plating Booster** ise [Boosterlar](/wiki/06-Items/Boosters.md) sayfasındaki zamanlı bir bonustur: uçtuğun her gemide 10 saat boyunca +%10 maksimum gövde puanı verir ve takılacak bir şeyi yoktur. İkisi toplanır: önce plakalar gelir, bonusun %10’u toplam üzerinden alınır.
