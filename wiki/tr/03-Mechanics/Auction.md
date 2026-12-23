<!-- wiki-i18n source: 8e8fb2568c9172f1 -->
<!-- wiki-i18n title: Açık Artırma -->
# Açık Artırma {#auction}

Açık Artırma, istasyon menüsünün tek bir sayfasında hem pilotların pazarı hem oyunun kendi saatlik lotlarıdır. Uçuşta bir pencerede açılır: sol üstteki araç çubuğundaki **Açık Artırma** düğmesi (bir tokmak) aynı sayfayı oyunun üzerinde gösterir ve pencerenin yeri ile boyutu hatırlanır. İstasyondaki gibi çalışır; yalnızca cephane, roket ve EMP Charge uçuşta sayıldığı için bunları istasyondan ilana koyarsın (satış paneli bunları kilitli gösterir ve nedenini yazar); satın almayı ve teklif vermeyi her yerden yapabilirsin. Beş bölümü vardır. **Pilot pazarı**, diğer pilotların satışa çıkardıklarıdır ve tüm ilanlarından sonra uçan tüccarın stoğu gelir: Açık Artırma’nın listelediği her tür, Mağaza fiyatının kat kat fazlasına, adı altın rengiyle yazılı, **NPC** rozetli ve sonsuzluk işaretli satırlar olarak; Mağaza’nın satmadığı eşyalar o kadar pahalıdır ki ondan almak son çaredir, üretimlerde kullanılan nadir kaynaklar ise bunun bin katı daha pahalıdır ([Davidski](/wiki/03-Mechanics/Davidski.md)). **Alım emirleri**, pilotların almak istediklerini bildirdikleri yerdir ve kendi emirlerini burada verirsin ([Alım emirleri](#buy-orders)). **Lotlar** oyunun kendi teklifleridir, her saat üç tane. **İlanlarım** kendi satışa çıkardıklarındır. **Geçmiş**, satışların, alımların, kazandığın lotların ve ticaretinin nasıl gittiğidir.

![The hourly Lots: the ammo, rockets and EMP Charges the Auction puts up every hour, for Credits](../../img/wiki-img/shots/auction-lots.jpg)
![A listing picked in the Auction: the lots to buy, the price and what it leaves of your daily limit; Davidski's stock is in the list as rows marked NPC](../../img/wiki-img/shots/auction-market.jpg)
![My listings: the open ones with their time left, and what was sold or cancelled recently](../../img/wiki-img/shots/auction-mine.jpg)
![The sell sheet: the item, the lot size, the currency, the price with its Minimum, Quick and Fair chips, the time and the fees](../../img/wiki-img/shots/auction-sell.jpg)
![The Auction in flight: its page opens in a window over the game, from the gavel button of the toolbar](../../img/wiki-img/shots/auction-window.jpg)

<!-- market-glance:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

- Pazarı kullanmak (ilan vermek, satın almak ve teklif vermek) için **5. seviye** gerekir.
- Bir ilan lot başına fiyatlanır, tam sayı kredi ya da tam sayı Thulium cinsinden (ikisi birden değil) ve asla türün en düşük fiyatının altında olamaz. **En yüksek fiyat yoktur**.
- Thulium cinsinden bir fiyat, kredi cinsinden en düşük fiyatın 1.000 değerine bölünüp yukarı yuvarlanmış hâlinden az olamaz; bu yalnızca en düşük fiyatı 1 Thulium ya da daha fazla eden türler için geçerlidir. Oranın yaptığı tek şey budur: **1 Thulium = 1.000 kredi, en düşük fiyat için bir kuraldır, döviz kuru değildir.** Hiçbir şey takas edilmez, hiçbir değer gösterilmez ve kredi ile Thulium asla toplanmaz.
- 120 tür ilana konabilir ve bunlardan 119 tanesi Thulium cinsinden de fiyatlanabilir.
- Bir ilan, seçtiğin gibi 168 / 336 / 504 saat sürer: seçenekler her seviyede aynıdır.
- **İlan ücreti**, ilanın sürdüğü her 24 saat için fiyatın %0,25 kadarıdır, en az 50 kredi ya da 1 Thulium. Bunu ilan verirken ödersin; asla iade edilmez, iptal etsen bile.
- Seviye 10 ve üzerinde ilan ücreti %0,4 olur.
- Her UTC gününün ilk 10 ilanı, süresi ve fiyatı ne olursa olsun hiç ilan ücreti ödemez. İptal ettiğin bir ilan yine de verilmiş sayılır. Satış vergisi her ilanda aynıdır.
- **Vergi**, fiyatın %5 kadarıdır. İlan satıldığında satıcının alacağından düşülür.
- İlan ücreti ve vergi yakılır: kimseye gitmez.
- Sezonun 28. gününden sıfırlamaya kadar ilan ücreti ve vergi yoktur.
- Sezonun 30. gününden itibaren pazar, yeni sezon başlayana kadar kapalıdır: hiçbir şey ilana konamaz, satın alınamaz ya da teklif verilemez. İlanlarını yine de iptal edebilirsin.
- Her para biriminin, 24 saat içinde satabileceğin ve satın alabileceğin tutar için kendi sınırı vardır (aşağıdaki seviye tablosu). Lot kazanımları sayılmaz.
- İki pilot arasında, biri diğerinden alırken, 24 saatte en fazla 32.000.000 kredi ya da 160.000 Thulium geçebilir.

<!-- market-glance:end -->

## Satılabilir eşyalar {#marketable-items}

Yalnızca **kazandığın** eşyalar satılabilir. Kazandığın her şey küçük bir etiket taşır, **Satılabilir**; [Hangar](/wiki/03-Mechanics/Inventory.md#marketable-items) içinde görürsün: uzayda topladıkların (uzaylı, sürü, Warden ve kara delik ganimetleri: [Kargo Kutuları](/wiki/03-Mechanics/Cargo.md)), bir görevin ödediği ([Görevler](/wiki/03-Mechanics/Quests.md#rewards)) ve Montaj ile Demirhane’nin ürettiği her şey. Mağaza’dan **satın aldığın**, bir lotta kazandığın, pazardan satın aldığın, [Davidski](/wiki/03-Mechanics/Davidski.md)’den aldığın, bir bonus kodundan, bir davet paketinden ya da başlangıç kitinden gelen ya da iade olarak geri aldığın şey satılabilir değildir ve bir daha asla satılamaz; böylece hiçbir şey yalnızca yeniden satmak için alınmaz. Skylab Dökümhanesi’nin ürettiği plakalar da satılabilir değildir; bir görevin ödediği Reinforced Plate eşyaları ise satılabilirdir. Skylab’daki Cephane Yazıcısı ile Roket Fabrikası’nın ürettiği cephane ve roketler de satılabilir değildir. Bir görevin Tekrarının ödediği eşyalar da satılabilir değildir.

Etiket bir anahtar değil, bir birim sayısıdır: bir cephane yığını satın alınmış ve kazanılmış mermiler içerebilir ve kart “Satılabilir (5 adetten 3 tanesi)” der. Bir yığının bir kısmını kullandığında (ateş etmek, üretmek) etiketsiz birimler önce gider, böylece satılabilir olanlar en uzun kalır. İki parçayı [Demirhane](/wiki/06-Items/Forge.md#merge)’de birleştirmek etiketi yalnızca iki parça da taşıyorsa korur ve birleştirme önizlemesi bunu söyler.

Hangarın **Yalnız satılabilir** düğmesi yalnızca satabileceklerini gösterir ve etiketli bir eşyanın çöp kutusunun yanındaki **tokmak** o eşya için Açık Artırma’nın satış panelini açar. Montaj’da sonucu satılabilir olan bir tarif bunu söyler ve eksik kaldığın bir malzemenin, adı arama kutusuna yazılı olarak Açık Artırma’yı açan bir bağlantısı vardır.

Açık Artırma geldiğinde (0.4.12), Mağaza’nın satmadığı ve elinde zaten bulunan teçhizat ile kaynaklar bir kez etiketlendi. Şunlar etiketlenmedi, çünkü Mağaza bir zamanlar onları satıyordu ya da elinde tuttuğun şey satın alınmış ve kazanılmış parçaların karışımı: Quantum Laser III, Absorption Shield Cell II ve III, Engine II, Adaptive Core II, Impulse Thruster II ve III, iki Reinforced Plate ve her pilotun en eski Base CPU I (başlangıç kitinden gelen). Bunlardan kazandığın ya da ürettiğin yeni olanlar etiketlenir.

## Neler satılabilir {#what-can-be-sold}

<!-- market-kinds:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Tür | Satabileceğin türler | Sayı |
| :--- | :--- | ---: |
| **Lazerler** | Quantum Laser I, Quantum Laser II, Quantum Laser III, Starfire-III, Helios Beam, Abyssal Lance | 6 |
| **Lazer Amfileri** | Damage Amp I, Crit Amp I, Penetration Amp I, Damage Amp II, Crit Amp II, Penetration Amp II, Damage Amp III, Crit Amp III, Penetration Amp III, Damage Amp IV, Crit Amp IV, Penetration Amp IV, Damage Amp V, Crit Amp V, Penetration Amp V | 15 |
| **Kalkan Çekirdekleri** | Light Shield Core, Basic Shield Core, Heavy Shield Core, Void Aegis Core | 4 |
| **Motorlar** | Engine I, Engine II, Engine III, Engine IV | 4 |
| **Uyarlanabilir Çekirdekler** | Adaptive Core I, Adaptive Core II, Adaptive Core III, Adaptive Core IV | 4 |
| **Kalkan Hücreleri** | Absorption Shield Cell I, Capacity Shield Cell I, Absorption Shield Cell II, Capacity Shield Cell II, Absorption Shield Cell III, Capacity Shield Cell III, Absorption Shield Cell IV, Capacity Shield Cell IV, Absorption Shield Cell V, Capacity Shield Cell V | 10 |
| **İticiler** | Impulse Thruster I, Momentum Thruster I, Impulse Thruster II, Momentum Thruster II, Impulse Thruster III, Momentum Thruster III, Impulse Thruster IV, Momentum Thruster IV, Impulse Thruster V, Momentum Thruster V | 10 |
| **Lazer Cephanesi** | Standard Battery (lot başına 100 adet), Siphon Battery (lot başına 10 adet), Advanced Plasma (lot başına 10 adet), Siphon Battery II (lot başına 10 adet), Antimatter Battery I (lot başına 10 adet), Ultra Core (lot başına 10 adet), Dark Matter Ammo I (lot başına 10 adet), Antimatter Battery II, Experimental Fusion Core, Dark Matter Ammo II | 10 |
| **Roketler** | Ember I, Lancet I, Rivet I, Scatter I, Ember II, Lancet II, Rivet II, Scatter II, Ricochet, Ember III, Lancet III, Rivet III, Scatter III, Flares, Marking Rocket, Freeze Rocket, Toxic Rocket, EMP Rocket, Shield Breaker, Support Rocket, Cooldown Rocket | 21 |
| **Sarf Malzemeleri** | EMP Charge, Energetic Wall II | 2 |
| **Ekstralar** | Repair Drone I, Repair Drone II, Repair Drone III, Repair Drone IV, Cloaking CPU S, Base CPU I, Laser Optics I, Cloaking CPU M, Auto-Repair CPU, Cloaking CPU L, Auto-Rocket CPU, Laser Optics II, Base CPU II, Laser Optics III, Laser Optics IV, Rocket Launcher II, Laser Optics V, Repair Drone V, Rocket Launcher III, Rocket Launcher IV | 20 |
| **Gövde Kaplaması** | Hull Plating II, Hull Plating III, Hull Plating IV | 3 |
| **Kaynaklar** | Cataclysite (lot başına 100 adet), Ship Fragment (lot başına 100 adet), Daraxium (lot başına 100 adet), Nyxite (lot başına 100 adet), Quorvium (lot başına 10 adet), Reinforced Hull Plate (lot başına 10 adet), Power Core, Velkonite Reinforced Plate, Dark Matter, Orvium Reinforced Plate, Void Alloy | 11 |

<!-- market-kinds:end -->

Gemiler, dronlar, dron formasyonları, boosterlar, abonelikler ve [P.E.T.](/wiki/03-Mechanics/Pets.md)’ler asla satılamaz; Ancient Control Unit, Velkonite ve Orvium cevherleri, Dark Matter Plate, Jump CPU, Extra Slots CPU eşyaları, P.E.T. Station I ila III, üç Cluster Chunk, Energetic Wall I, N.U.K.E. ve N.I.K.E. de satılamaz. Dark Matter Plate Açık Artırma’da hiç yer almaz: ne mal olarak ne de fiyat olarak. Takılı olan, başka bir eşyaya takılı olan, Skylab’ındaki Motor Modülü’ne ya da Savunma Modülü’ne takılı olan, modül taşıyan ya da [Nakliye Deposu](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-)’nda duran bir eşya ilana konamaz; kullanılmış bir Cloaking CPU, EMP Charge ya da Base CPU da ilana konamaz. Cephane ve roketler istasyondan satılır: önce gemini istasyona kenetle.

## Satmak {#selling}

**Eşya sat** düğmesine bas (ya da hangardaki tokmağa), kazandığın şeyi seç (bir kategori açılır menüsü listeyi daraltır, pazarla aynı kategorilerle), kredi ya da Thulium seç, bir lotun fiyatını ve ilanın ne kadar süreceğini belirle: 7, 14 ya da 21 gün (panel 7’de başlar). Panel en düşük fiyatı, bir fiyatı dolduran üç düğmeyi (**Asgari**; şu anki en düşük ilanın bir altı olan **Hızlı satış**; ve son satışın fiyatı olan **Adil**) ve ilan vermeden önce ilan ücretini, vergiyi ve eline geçeni gösterir. Fiyatın altında **Benzer ilanlar**, diğer pilotların aynı eşya ve büyüleme için seçtiğin para biriminde ne istediğini grafikle gösterir: senin fiyatın grafikte bir çizgidir ve diğerlerinin en ucuzu ile medyanı, en düşük fiyat, son satış ve Mağaza’nın fiyatı işaretlenir; bir satır, fiyatının nerede duracağını sözle söyler ve en ucuz üç ilan gösterilir (üçten az başka ilan varsa grafik yerini onların düz bir listesine bırakır). İlanlarım’daki açık bir ilanın **grafik düğmesi** o ilan için aynı grafiği açar. Bir parça bir lottur; cephane ve bazı kaynaklar 10’luk ya da 100’lük lotlar hâlinde satılır ve tam sayıda lot satarsın. İlan verdiğin şey envanterinden çıkar ve satılana, sen iptal edene ya da süresi dolana kadar sunucu tarafından tutulur; sonra etiketiyle birlikte geri gelir. İstediğin zaman, bir sezonun son günlerinde bile iptal edebilirsin. Bir ilan bir anlık görüntüdür: fiyatı değiştirmek için ilanı iptal et ve yeniden ver (ilan ücreti tekrar ödenir). Demirhanede işlenmiş bir eşya panelde, ilanın taşıyacağı hâliyle görünür: yuvalarındaki bonuslar ve üzerlerindeki çatlaklar ile bütünlüğü.

Her türün bir **en düşük fiyatı** vardır ve **en yüksek fiyat yoktur**: istediğin fiyatı iste. Tablo birkaç türün en düşük fiyatını gösterir.

<!-- market-bands:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Tür | Lot başına adet | En düşük fiyat, kredi | En düşük fiyat, Thulium |
| :--- | ---: | ---: | ---: |
| Quantum Laser II | 1 | 32.000 | 32 |
| Quantum Laser III | 1 | 220.000 | 220 |
| Helios Beam | 1 | 1.800.000 | 1.800 |
| Absorption Shield Cell IV | 1 | 1.700.000 | 1.700 |
| Heavy Shield Core | 1 | 1.300.000 | 1.300 |
| Impulse Thruster IV | 1 | 1.600.000 | 1.600 |
| EMP Charge | 1 | 40.000 | 40 |
| Cloaking CPU S | 1 | 400.000 | 400 |
| Ultra Core | 10 | 800 | 1 |
| Lancet I | 1 | 200 | 1 |
| Ship Fragment | 100 | 600 | 1 |
| Dark Matter | 1 | 33.000 | 33 |

<!-- market-bands:end -->

Thulium cinsinden bir fiyat tek bir kurala uyar: kredi cinsinden en düşük fiyatın orana bölünüp yukarı yuvarlanmış hâli. Oran, oyunun Thulium’a biçtiği bir değer değildir. Yalnızca en düşük Thulium fiyatının nasıl hesaplandığıdır ve bu yüzden Thulium’u olan bir pilot için Thulium cinsinden bir ilan ucuz olabilir. Satıcıların çoğu kredi isteyecektir. **Quorvium** dışındaki her tür Thulium cinsinden de fiyatlanabilir, ucuz olanlar da (cephane, roketler, sıradan kaynaklar): o zaman en düşük fiyatları en küçük adım olan 1 Thulium’dur. Quorvium tek istisnadır ve yalnızca kredi ile fiyatlanır, çünkü 1 Thulium, bir lot Quorvium için fazla yüksek bir fiyat olurdu.

**Açık ilanların** ile bir yöneticinin beklemeye aldığı ilanların her biri bir yuva harcar. Seviye atladıkça daha fazla yuvan olur, bir tavana kadar, ve günde daha çok satıp alabilirsin. Bir ilanın ne kadar sürebileceği her seviyede aynıdır.

<!-- market-limits:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Seviye | Açık ilanlar | En uzun ilan | Günlük, kredi (satış / alış) | Günlük, Thulium (satış / alış) | 24 saat başına ilan ücreti |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 5 | 20 | 504 sa | 90.000.000 / 18.000.000 | 450.000 / 90.000 | %0,25 |
| 6 | 40 | 504 sa | 120.000.000 / 24.000.000 | 600.000 / 120.000 | %0,25 |
| 7 | 70 | 504 sa | 150.000.000 / 30.000.000 | 750.000 / 150.000 | %0,25 |
| 8 | 100 | 504 sa | 170.000.000 / 34.000.000 | 850.000 / 170.000 | %0,25 |
| 9 | 100 | 504 sa | 200.000.000 / 40.000.000 | 1.000.000 / 200.000 | %0,25 |
| 10 | 100 | 504 sa | 300.000.000 / 60.000.000 | 1.500.000 / 300.000 | %0,4 |
| 11 | 100 | 504 sa | 300.000.000 / 60.000.000 | 1.500.000 / 300.000 | %0,4 |
| 12 | 100 | 504 sa | 300.000.000 / 60.000.000 | 1.500.000 / 300.000 | %0,4 |
| 13 | 100 | 504 sa | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | %0,4 |
| 14 | 100 | 504 sa | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | %0,4 |
| 15 | 100 | 504 sa | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | %0,4 |
| 16 | 100 | 504 sa | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | %0,4 |
| 17 | 100 | 504 sa | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | %0,4 |
| 18 | 100 | 504 sa | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | %0,4 |
| 19 | 100 | 504 sa | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | %0,4 |
| 20 ve üzeri | 100 | 504 sa | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | %0,4 |

<!-- market-limits:end -->

## Ücretler {#fees}

Bir ilanın bedeli, ilan verirken ödenen ve asla iade edilmeyen bir **ilan ücretidir**; bir satışın bedeli ise satıcının alacağından alınan bir **vergidir**. İkisi de ilanın para biriminde ödenir ve **yakılır**: kimseye gitmez, bu yüzden kendisiyle ticaret yaparak kimse kazanç sağlayamaz. **Her UTC gününün ilk on ilanı**, süresi ve fiyatı ne olursa olsun hiç ilan ücreti ödemez; iptal ettiğin bir ilan yine de verilmiş sayılır ve satış vergisi her ilanda aynıdır. Sezonun bitişinin kısalttığı bir ilan, seçtiğin süreye değil, sürdüğü günlere ait ilan ücretini öder. Bir sezonun son iki gününde ilan ücreti ve vergi yoktur. Bir alım emri verilirken aynı ilan ücretini öder, onu karşılayan satıcı da vergiyi öder ([Alım emirleri](#buy-orders)).

<!-- market-fees:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| İlan | Fiyat | İlan ücreti | Vergi | Satıcının aldığı |
| :--- | ---: | ---: | ---: | ---: |
| Quantum Laser III: 6. seviye, 168 sa | 220.000 kredi | 3.850 kredi | 11.000 kredi | 209.000 kredi |
| Quantum Laser III: 10. seviye, 336 sa | 220 Thulium | 13 Thulium | 11 Thulium | 209 Thulium |
| Helios Beam: 12. seviye, 504 sa | 2.500.000 kredi | 210.000 kredi | 125.000 kredi | 2.375.000 kredi |
| Helios Beam: 12. seviye, 504 sa, bir sezonun son günlerinde | 2.500.000 kredi | 0 kredi | 0 kredi | 2.500.000 kredi |

<!-- market-fees:end -->

**Commerce** becerin, ilanlarının ve alım emirlerinin ilan ücretinden en fazla yarısını düşer (yukarı yuvarlanır, asla sıfıra inmez). Vergi herkes için aynıdır; yukarıdaki tablo ilk seviyedeki bir pilotun değeridir. Her satış ve yerine getirilen her alım emri, hem satıcının hem alıcının bu becerisini geliştirir.

## Satın almak {#buying}

**Pilot pazarı** diğer pilotların sattıklarını listeler. Listeyi **kategori düğmeleriyle** (her eşya türü için bir tane, içindeki ilan sayısıyla) daralt, ada göre ara, büyülemeye ve para birimine göre süz, fiyata, en yakında bitene ya da en yeniye göre sırala. Bir ilan seçince ne olduğunu, kimin sattığını, ne kadar süreceğini ve fiyatının son satışla, şu anki en düşük fiyatla ve Mağaza’nın fiyatıyla nasıl kıyaslandığını görürsün. Bir yığın tam lotlar hâlinde satın alınır. Büyük bir alım bir kez daha onay ister. Satıcıya hemen, vergi düşülerek ödeme yapılır; ilan ücreti ve vergi ödemezsin. Satın aldığın şey **satılabilir değildir**: sayfa **Satın al** düğmesinin yanında “Alacağın eşya satılamaz” der, çünkü yalnızca kazandığın şey satılabilir. Kendi ilanını satın alamazsın. Bakarken satılan bir ilan “O ilan artık yok.” der.

**Davidski’nin satırları** pilotların ilanlarından sonra durur. Sattığı her türün kredi cinsinden bir satırı ve Thulium cinsinden bir satırı vardır; adı altın rengiyle yazılıdır, bir **NPC** rozeti taşır ve miktar ile kalan süre için bir sonsuzluk işareti gösterir: stoğu hiç tükenmez ve hiç kapanmaz. Arama, kategori düğmeleri ve büyüleme ile para birimi süzgeçleri onun satırlarını da her ilan gibi daraltır (eşyalarının hepsi Standart büyülemedir, bu yüzden başka bir büyüleme onları göstermez); hangi sıralamayı seçersen seç (**En düşük fiyat**, **Yakında bitenler** veya **En yeniler**), ne kadar ucuz olursa olsun, son pilot ilanından sonra gelirler ve iki grubun her birinin içinde seçtiğin sıralama geçerlidir. Liste sayfa sayfa yüklenir; bu yüzden pilot ilanlarının son sayfası yüklendiğinde görünürler: **Daha fazla göster** düğmesi kaybolana kadar ona bas. Birini seç, **Satın al** bir pilota değil ona gider ([Davidski](/wiki/03-Mechanics/Davidski.md#buying-from-him)): fiyatları Mağaza fiyatının kat kat üstündedir, günlük alım sınırı onu saymaz, ödenecek bir satıcı yoktur ve aldığın şey satılabilir değildir. O, pilotların kendi fiyat ipuçlarının, geçmişin ve istatistiklerin hiçbirinde yer almaz.

## Alım emirleri {#buy-orders}

**Alım emri**, Pazar’ın tersidir. İhtiyacın olanı bir pilotun ilan etmesini beklemek yerine ne istediğini, kaç lot istediğini ve bir lota ne ödeyeceğini söylersin; elinde olan her pilot onu sana satabilir. **Alım emirleri** bölümünün iki görünümü vardır: diğer pilotların emirleri olan **Aranan** ve kendi emirlerin olan **Emirlerim**. Açık Artırma’daki her şey gibi 5. seviye gerekir.

**Emir vermek.** **Yeni alım emri**ne bas; türü, lot sayısını, kredi ya da Thulium’u, bir lotun fiyatını ve emrin ne kadar süreceğini seç: 7, 14 ya da 21 gün. Fiyat hiçbir zaman türün en düşük fiyatının altında olamaz ve en yüksek fiyat yoktur; Thulium, bir ilandaki aynı türlere açıktır. Vermeden önce panel neye mal olacağını gösterir: **fiyatın tamamı bloke edilir**, hemen cüzdanından düşer (sayfa bunu **Emirlerde** olarak sayar) ve bir ilanınkiyle aynı **ilan ücreti** ödenip yakılır. Her UTC gününün ilk on yayını, ilanlar ve emirler birlikte sayılarak, ilan ücreti ödemez. Panel, fiyatın ya da altında ilanlar zaten varken (birini satın almak daha ucuzdur), fiyatın en ucuz ilanın çok üstündeyken, cüzdanın çok küçükken ya da yuvaların doluyken seni sözle uyarır ve büyük bir emir bir kez daha onay ister. Emirlerin de ilanlar gibi yuvaları vardır; seviyeye göre aynı sayılarla (Satmak altındaki tablo), ilanlarından ayrı sayılır ve bir emir günlük satın alma sınırının tamamından fazla değerde olamaz.

**Yalnızca Standart eşyalar.** Bir emir Standart eşya ister: dövülmemiş, yani Uyanmış, Rezonanslı, Parlak ya da Yücelmiş parça yok, çekilmiş bonus da yok. Bir fiyat tek bir şeyi anlatmalıdır; dövülmüş bir parça ise her seferinde başka bir şeydir. Dövülmüş parçalar yine ilan olarak satılır, büyüleri ve bonusları görünür halde. Bütünlükleri de gösterilir ve açık bir Demirhane teklifi olan bir parça, ondan seçim yapana kadar listelenemez; günlerce yanıtsız kalan bir teklif, parçayı Demirhane’de seçtiğinde çözülür, Açık Artırma ise onu hiçbir zaman kendisi çözmez ([Demirhane](/wiki/06-Items/Forge.md#sockets)).

**Karşılandığında.** Emrine satan pilot parasını hemen alır, sen de eşyaları hemen alırsın; bir bildirim ve kendine ait bir sesle. Peş peşe karşılanan emirler tek bir bildirimdir. Eşyalar, satın aldığın her şey gibi **satılamaz**. Emir, karşılanana, sen iptal edene ya da süresi dolana kadar hâlâ istenen lotlar için açık kalır. İstediğin zaman iptal edebilirsin, bir sezonun son günlerinde bile: kalan lotların fiyatı eksiksiz geri döner. İlan ücreti geri dönmez ve kimse onu almaz: yakılır.

**Bir emre satmak.** **Aranan** görünümünde bir emir seç ve **Sat**’a bas. Panel uyan eşyalarını ve uymayan her biri için nedenini listeler, bir sayıcı lot sayısını ayarlar, **Eline geçen** satırı ne alacağını gösterir: fiyatın **%5 vergi düşülmüş** hâli; alıcı vergi ödemez. **Karşılayabilirim** rozeti yalnızca Hangar’ından karşılayabileceğin emirleri gösterir. Bir emri karşılayan eşya satılabilir (kazanılmış, satın alınmamış) ve Standart olmalı; kuşanılmış, başka bir eşyaya takılmış, Nakliye Deposu’nda olan ya da modül taşıyan olmamalıdır; kullanılmış bir Cloaking CPU, EMP Charge ya da Base CPU de olmaz. Cephane, roket ve EMP Charge, bir ilandaki gibi istasyondan satılır. Kendi emrini karşılayamazsın ve sen bakarken karşılanan bir emir “O alım emri artık yok.” der. İlan etmek üzere olduğun bir eşyanın satış paneli, onun için en iyi açık emri gösterir; böylece onun yerine o emre satabilirsin.

**Sınırlar.** Bir emir, bir ilanın ve bir satışın sınırlarını kullanır: 5. seviye, yuvalar, günlük sınırlar ve iki pilot arasındaki sınır. Karşılanan bir emir alıcının günlük satın alma sınırına ve satıcının günlük satış sınırına, her biri kendi para biriminde sayılır; bu yüzden alıcı ya da sen birine ulaştıysanız bir karşılama reddedilebilir. Roket ve EMP Charge taşıma kuralı sipariş ettiğini de sayar: taşıyabileceğinden fazlasını sipariş edemezsin.

**Ücretler.** Alıcı, emir verilirken, emrin sürdüğü günler için ilan ücretini öder; satıcı ise her karşılamada vergiyi öder. İkisi de emrin para biriminde ödenir ve **yakılır**. Bir sezonun son iki gününde ikisi de yoktur. Kimsenin karşılamadığı bir emir ilan ücretine mal olur, başka bir şeye değil.

**İadeler.** Bir emir iptal edildiğinde, süresi dolduğunda, bir yönetici tarafından iptal edildiğinde ya da sıfırlamayla bittiğinde, hâlâ istenen lotların fiyatı eksiksiz cüzdanına geri döner. Emirler ilanlarla kendiliğinden hiç eşleşmez: ilan edilmiş bir eşyayı fiyatından istiyorsan, satın al.

## Sınırlar {#limits}

Her para biriminin, son 24 saat boyunca sayılan, satabileceğin ve satın alabileceğin tutar için kendi günlük sınırı ve iki pilot arasında geçebilecek tutar için bir sınırı vardır; bu yüzden ikinci bir hesap bir serveti taşımanın kolay yolu değildir. Kredi ve Thulium asla toplanmaz: Thulium karşılığında satan bir pilot yalnızca Thulium sınırını kullanır. Bir satış günlük satış sınırını aşacaksa satış paneli seni uyarır; bir alım günlük alım sınırını aşacaksa pazar bunu söyler ve **Satın al** düğmesini devre dışı bırakır. Sınırlar seviyeyle büyür ve Premium hiçbirini değiştirmez. Lot kazanımları sayılmaz.

Satış limiti **kayan bir penceredir**, belirli bir saatte sıfırlanmaz: her satış gerçekleştiği andan itibaren 24 saat sayılır, sonra toplamdan düşer ve yalnızca kendi tutarı geri gelir. Müzayede ne kadarını kullandığını gösterir: sayfa yeterince genişse sayfa başlığındaki bir hap (sattığın tutar ve limitin, daha çok kullandığın para birimi için; iki para birimini ve en eski satışının ne zaman sayılmayı bırakacağını görmek için üzerine gel) ve sattığın para birimi için satış panelinin ve bir alım emrine yapılan satışın en üstündeki bir kart. Limitin %80’inden itibaren kehribar, limite gelince kırmızı olur. Limitinin tamamından daha değerli bir ilan reddedilir. Limiti aşacak bir ilana izin verilir, ama ancak eski satışlar sayılmayı bıraktıktan sonra satılabilir; bir alım emrine yapılan satış limiti aşacaksa **Sat** düğmesi bekler. Laser Optics VI ve Rocket Launcher V gibi birkaç tür hiçbir seviyede satılamaz: en düşük fiyatları, en yüksek seviyenin bir günde satabileceği tutarı ya da iki pilot arasında geçebilecek tutarı aşar. Bunlar satış panelinin listesinde gri olarak, şu gerekçeyle kalır: “Hiçbir seviye bunu satamaz”.

Bir ilandaki, önde olduğun bir lottaki ve elinde tuttuğun roketlerin hepsi, taşıyabileceğin en fazla roket sayısına dahildir: bir ilan, Mağaza’nın yığın sınırından fazlasını taşımak için kullanılamaz.

## İlanlarım ve Geçmiş {#my-listings-and-history}

**İlanlarım** yuvalarını gösterir: her ilan durumuyla (açık, satıldı, iptal, sona erdi, iade ya da beklemede), bir **İptal et** düğmesiyle, fiyatını diğer pilotların o eşya için istediğiyle karşılaştıran bir **grafik düğmesiyle**, kapanmış bir ilan için **Tekrar ilan ver** düğmesiyle ve aynı eşyanın başka bir ilanı daha azını istediğinde bir **Daha ucuz** rozetiyle. Süresi dolan bir ilan envanterine kendiliğinden geri döner. **Geçmiş** son 30 günlük ticaretinle açılır: satışların ve alımların, ne kazandığın ve harcadığın, ödediğin ücretler ve vergiler, net sonucun, en iyi satışın, ortalama satışın ve en çok işlem yaptığın eşya, ve iki çizgi grafik: günlük kazancın ve şimdiye kadarki sonucun (kredi ya da Thulium için, birer birer). Altlarında satış, alım ve kazanım listesi var, vergisiyle birlikte. Oyun, Açık Artırma’nın defterini 90 gün tutar. Alım emirlerinin kendi listesi vardır, **Emirlerim**: her birinin ne kadarının karşılandığı, hâlâ bloke olan fiyat, kalan süre ve **İptal et**; Geçmiş, karşılanan emri sıradan bir satış ya da alım gibi gösterir.

Bir şey satıldığında ya da emrin karşılandığında haberin olur: bir bildirim, Açık Artırma’nın sesi ve yeni bakiye; sayfa kapalıyken de Açık Artırma girişinde bir rozet. Peş peşe gelen satışlar tek bir bildirimde toplanır. Açık Artırma’nın orada yaptığın ya da başına gelen her şey için ayrı, kısık sesleri vardır (ilan vermek, bitmek, satış, teklif, aşılmak, kazanmak, emir vermek, karşılanan emir, bir emre satmak) ve bunlar Arayüz ses düzeyini izler.

## Saatlik Lotlar {#the-hourly-lots}

Lotlar oyunun kendi teklifleridir: cephane, roket ve EMP Charge; her saat üç lot (aynı anda on iki lot açıktır), teklif için. Mağaza’nın istediğinden daha ucuza cephane almanın bir yoludur ve aynı zamanda ekonomiden para çeker: kazanan teklif yakılır. Yalnızca aşağıdaki gün tablosunda yazılı lotlar açılır (asla x1 ya da x4 cephane, asla Siphon Battery, asla Mağaza’nın sattığı I. kademe bir roket ve asla özel bir roket). Roket lotları, Mağaza’nın satmadığı II. ve III. kademe roketlerdir. **Her lota kredi ile teklif verilir**, Mağaza mallarını ne cinsinden satarsa satsın: Mağaza’nın Thulium karşılığı sattığı bir mal lotu (örneğin x2 ve x3 cephane ile EMP Charge), o Thulium fiyatının kredi karşılığı olan değerle, Thulium başına 200 kredi hesabıyla açılır; böylece hiç Thulium’un olmadan her lota teklif verebilirsin. Elinde ne taşıdığına bakmadan herhangi bir lota teklif verebilirsin: kazandığın lot bütünüyle senindir, Mağaza’nın satın almana izin verdiği yığını aşsan bile.

<!-- market-lots:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

- Her UTC saatinin başında 3 yeni lot açılır, her biri farklı mallardan oluşur ve her biri 4 saat açık kalır; böylece aynı anda 12 lot açıktır.
- Her dünyanın kendi lotları vardır: Alpha, Beta ve Gamma bu lotları her saat alır, aynı saatte farklı mallarla, büyüklüğü o dünyanın pilotlarına göre belirlenerek. Yalnızca uçtuğun dünyanın lotlarını görür, onlara teklif verir ve onları kazanırsın. Pilot pazarı ve alım emirleri üç dünya için ortaktır.
- Açılış teklifi, malların Mağaza fiyatının %20 kadarıdır. Bundan sonraki bir teklif, en yüksek tekliften en az %5 ve en az 100 kredi daha fazla olmalıdır.
- Mağaza’nın satmadığı II. veya III. kademe bir roketin açılış teklifi, değerinin, yani yapım maliyetinin %20 kadarıdır.
- Teklifin hemen ödenir ve tutulur. Biri teklifini aşarsa hemen sana geri döner.
- Bir lotun son 2 dk içinde verilen teklif, lotun bitişini tekliften 2 dk sonrasına taşır, en fazla 5 kez.
- Kazandığın şey uçmak içindir, ticaret için değil: asla satılabilir olmaz. Kazanan teklif yakılır. Kimsenin teklif vermediği bir lot satılmaz ve kimseye bir maliyet getirmez.
- Bir lotun büyüklüğü, son 3 günde pazara bakan 5. seviye ve üzeri pilot sayısına göre değişir: hiç yoksa tablodaki büyüklüğün %10 kadarı, 30 ya da daha fazlası varsa tam büyüklük; adım büyüklüğü cephane için 500, roketler için 50, EMP Charge için 1.
- Bir sezonun son 6 saatinde hiç lot oluşturulmaz. Sıfırlama hâlâ açık olan lotları iptal eder ve her teklif iade edilir.

<!-- market-lots:end -->

<!-- market-day:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| UTC saati | Lot | Tam büyüklük | Tam büyüklükte açılış teklifi |
| :--- | :--- | ---: | ---: |
| 00:00 | Scatter II | 450 | 126.180 kredi |
| 00:00 | Advanced Plasma | 50.000 | 1.000.000 kredi |
| 00:00 | Ultra Core | 10.000 | 400.000 kredi |
| 01:00 | Advanced Plasma | 25.000 | 500.000 kredi |
| 01:00 | Ultra Core | 50.000 | 2.000.000 kredi |
| 01:00 | Scatter II | 450 | 126.180 kredi |
| 02:00 | Lancet II | 4.450 | 1.247.780 kredi |
| 02:00 | Advanced Plasma | 10.000 | 200.000 kredi |
| 02:00 | EMP Charge | 5 | 100.000 kredi |
| 03:00 | EMP Charge | 5 | 100.000 kredi |
| 03:00 | Advanced Plasma | 50.000 | 1.000.000 kredi |
| 03:00 | Lancet II | 4.450 | 1.247.780 kredi |
| 04:00 | Ultra Core | 25.000 | 1.000.000 kredi |
| 04:00 | Advanced Plasma | 25.000 | 500.000 kredi |
| 04:00 | Rivet II | 4.450 | 1.247.780 kredi |
| 05:00 | Rivet III | 550 | 495.880 kredi |
| 05:00 | Advanced Plasma | 25.000 | 500.000 kredi |
| 05:00 | EMP Charge | 5 | 100.000 kredi |
| 06:00 | Advanced Plasma | 10.000 | 200.000 kredi |
| 06:00 | Ultra Core | 50.000 | 2.000.000 kredi |
| 06:00 | Ember III | 550 | 495.660 kredi |
| 07:00 | Advanced Plasma | 50.000 | 1.000.000 kredi |
| 07:00 | Ultra Core | 25.000 | 1.000.000 kredi |
| 07:00 | Rivet III | 550 | 495.880 kredi |
| 08:00 | Ember II | 4.450 | 1.247.780 kredi |
| 08:00 | Advanced Plasma | 10.000 | 200.000 kredi |
| 08:00 | EMP Charge | 5 | 100.000 kredi |
| 09:00 | Ultra Core | 50.000 | 2.000.000 kredi |
| 09:00 | Advanced Plasma | 25.000 | 500.000 kredi |
| 09:00 | Lancet III | 150 | 135.240 kredi |
| 10:00 | Scatter III | 550 | 495.880 kredi |
| 10:00 | Advanced Plasma | 25.000 | 500.000 kredi |
| 10:00 | EMP Charge | 5 | 100.000 kredi |
| 11:00 | EMP Charge | 5 | 100.000 kredi |
| 11:00 | Advanced Plasma | 50.000 | 1.000.000 kredi |
| 11:00 | Lancet II | 4.450 | 1.247.780 kredi |
| 12:00 | Advanced Plasma | 50.000 | 1.000.000 kredi |
| 12:00 | Ultra Core | 25.000 | 1.000.000 kredi |
| 12:00 | Scatter III | 550 | 495.880 kredi |
| 13:00 | Lancet III | 150 | 135.240 kredi |
| 13:00 | Advanced Plasma | 50.000 | 1.000.000 kredi |
| 13:00 | Ultra Core | 10.000 | 400.000 kredi |
| 14:00 | Ultra Core | 10.000 | 400.000 kredi |
| 14:00 | Advanced Plasma | 50.000 | 1.000.000 kredi |
| 14:00 | Ember II | 4.450 | 1.247.780 kredi |
| 15:00 | Advanced Plasma | 25.000 | 500.000 kredi |
| 15:00 | Ultra Core | 50.000 | 2.000.000 kredi |
| 15:00 | Lancet III | 150 | 135.240 kredi |
| 16:00 | Ultra Core | 50.000 | 2.000.000 kredi |
| 16:00 | Advanced Plasma | 10.000 | 200.000 kredi |
| 16:00 | Ember III | 550 | 495.660 kredi |
| 17:00 | Rivet II | 4.450 | 1.247.780 kredi |
| 17:00 | Advanced Plasma | 10.000 | 200.000 kredi |
| 17:00 | EMP Charge | 5 | 100.000 kredi |
| 18:00 | Advanced Plasma | 50.000 | 1.000.000 kredi |
| 18:00 | Ultra Core | 25.000 | 1.000.000 kredi |
| 18:00 | Scatter III | 550 | 495.880 kredi |
| 19:00 | Ember III | 550 | 495.660 kredi |
| 19:00 | Advanced Plasma | 25.000 | 500.000 kredi |
| 19:00 | EMP Charge | 5 | 100.000 kredi |
| 20:00 | Ultra Core | 25.000 | 1.000.000 kredi |
| 20:00 | Advanced Plasma | 25.000 | 500.000 kredi |
| 20:00 | Rivet II | 4.450 | 1.247.780 kredi |
| 21:00 | Advanced Plasma | 25.000 | 500.000 kredi |
| 21:00 | Ultra Core | 25.000 | 1.000.000 kredi |
| 21:00 | Rivet III | 550 | 495.880 kredi |
| 22:00 | Advanced Plasma | 10.000 | 200.000 kredi |
| 22:00 | Ultra Core | 50.000 | 2.000.000 kredi |
| 22:00 | Scatter II | 450 | 126.180 kredi |
| 23:00 | EMP Charge | 5 | 100.000 kredi |
| 23:00 | Advanced Plasma | 50.000 | 1.000.000 kredi |
| 23:00 | Ember II | 4.450 | 1.247.780 kredi |

<!-- market-day:end -->

Açık Artırma’yı az pilot kullandığında lotlar küçüktür; böylece bir avuç pilota her saat binlerce mermi sunulmaz. Daha fazla pilot baktıkça lotlar büyür.

**Üst sınırla teklif vermek.** Teklif panelinde *Üst sınıra kadar otomatik teklif ver* seçeneğini aç ve ödemeye razı olduğun en yüksek tutarı yaz. Açık Artırma o zaman senin adına teklif verir: lotun kabul ettiği en düşük teklifi verir ve biri seni her aştığında, en yüksek teklifin bir asgari artış üstüne, üst sınırına kadar ve ondan öteye geçmeden yeniden teklif verir. Önde olduğun teklif, bir sonraki en iyi üst sınırı geçen en düşük tekliftir, üst sınırın değil: 100 kredi ile açılan bir lotta 500 ve 800 kredilik üst sınırlarla, yüksek olan 800’de değil 600’de öndedir. İki üst sınır eşitse önce belirlenen kazanır. Üst sınırının tamamı, belirlediğin anda cüzdanından bloke edilir; bu yüzden hiçbir otomatik teklif para yetmediği için başarısız olamaz; lot bittiğinde yalnızca kazanan teklifi ödersin ve kalanı geri gelir; biri üst sınırını aşarsa tamamı hemen geri gelir ve sana söylenir. Önde olduğun bir lotta **Üst sınır** düğmesi, üst sınırını istediğin zaman yükseltir ya da mevcut teklifine kadar düşürür. Üst sınır belirlemek bir teklif değildir, ama her teklif uzatma kuralı için sayılır, Açık Artırma’nın kendi teklifleri de. Üst sınır belirlemenin kendine ait kısık bir sesi vardır, Ses efektleri ses düzeyinde.

## Sezon ve sıfırlama {#the-season-and-the-wipe}

Açık Artırma sezonu izler ([Sıfırlama zaman çizelgesi](/wiki/03-Mechanics/Wipe-Timeline.md) sayfasına bak). Son iki günde ücret yoktur. 30. günden itibaren, sıfırlamanın beş dakikalık geri sayımı başladığında, kapalıdır: hiçbir şey ilana konmaz, satın alınmaz, sipariş edilmez ya da teklif verilmez, o sırada süresi dolacak bir lot iptal edilir ve teklifi iade edilir; kendi ilanlarını yine de iptal edebilirsin. Bir ilan asla sezonun sonunu aşmaz.

Sıfırlamada **her açık ilan satıcısına geri döner**, boşta duran eşyalar olarak; sıfırlama da boşta duran eşyaları her zamanki gibi siler (yalnızca [Nakliye Deposu](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-)’na koyduğun kalır): bu yüzden sat ya da iptal edip saklamak istediğini depoya koy. Hâlâ açık olan lotlar iptal edilir ve teklifler iade edilir. Açık alım emirlerin de sona erer: hâlâ tuttukları fiyat eksiksiz cüzdanına geri döner, ilan ücreti ise gider. Kredi ve Thulium da silinmez, [üst sınırlara](/wiki/03-Mechanics/Wipe-Timeline.md#the-caps) kadar: lot tekliflerinden ve alım emirlerinden cüzdanına geri dönen para, üst sınırlar uygulanmadan önce sayılır.

## Açık Artırma’nın sana vermedikleri {#what-the-auction-does-not-give-you}

Açık Artırma kazandığın şeylerle ticaret yapmak içindir ve sınırları konusunda dürüsttür.

- **Ganimet satmak bir grind değildir.** Ham uzaylı ganimetleri yalnızca kaynaktır ve aynı 5. seviye avcılık saatinin öldürmelerde ödediğinin %0,4 ila %0,9’u değerindedir. Pilot pazarının yeni bir pilota verdiği şeyler şunlardır: görevlerinin ödediği ve ihtiyaç duymadığı teçhizat (bir kez), meydan okuma görevlerinin kaynakları, sürü patronlarının kutuları ve kendi ürettikleridir.
- **Alıcı tüccar yok.** Bir alım emri bir pilota aittir ve onun kendi parasıyla karşılanır: Açık Artırma senden hiçbir fiyata almaz. Bir pilotun ne almak istediğini ve ne kadara almak istediğini söylediği alım emirleri, satıcıya hep orada olan bir alıcı, malzeme alıp Montaj’da teçhizat üreten ve satan üreticiye de onları sipariş etmenin bir yolunu verir; bir emir ayrıca bir satıcıyı bekleyebilir ya da süresi dolup ilan ücretini yakabilir. İlk noktayı değiştirmezler.
- **Mağaza teçhizatı yeniden satış için değildir.** Mağaza’dan satın aldığın teçhizat Açık Artırma’da bir daha satılamaz: buna Quantum Laser I ve II, Light ve Basic Shield Core, Engine I ve II, hücre ve iticilerin ilk kademesi, Mağaza’nın sattığı amfiler ve satın alınmış cephane dahildir. Bir pilotun sahip olduğu tek satılabilir Quantum Laser II, bir görevin bir kez ödediğidir. Mağaza’nın kendisi, orada satın aldığın ve henüz takmadığın birimleri fiyatının bir kısmına geri alır (**Commerce** becerinle biraz daha fazlasına) ve başka hiçbir şeyi almaz: kazandığın, ürettiğin, başka pilotlardan satın aldığın ya da hediye aldığın şeyler geri alınmaz.
- **Plakalar görevlerden gelir.** Pilot pazarındaki Velkonite Reinforced Plate ve Orvium Reinforced Plate eşyaları, meydan okuma görevlerinin ödediği olanlardır. Dökümhane’nin plakaları dışarıda kalır; yoksa pazarın en büyük malı onlar olurdu.

Bir ilan sana yanlış görünüyorsa her zamanki yolla bildir: oyunun yöneticileri bir ilanı beklemeye alabilir, iade edebilir, Açık Artırma’yı duraklatabilir ya da bir pilotu ondan yasaklayabilir ve böyle her eylem kaydedilir.
