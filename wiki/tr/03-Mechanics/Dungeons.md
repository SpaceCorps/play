<!-- wiki-i18n source: 2f87816823bffe40 -->
<!-- wiki-i18n title: Zindanlar -->
# Zindanlar {#dungeons}

<!-- wiki-search: dungeon; dungeons; gate; gates; clan gate; clan gates; clan dungeon; summon; warlord; gate warlord; boss; maze; loot zone; chest; card; vote; stage; instance; gate delta; gate epsilon; gate zeta; gate eta; gate theta; gate iota; gate goombah; gate pirate; gate crystalys; portal; clan portal; join; clan gate alerts; clan dungeon window; clan dungeon alerts; dungeon goombah; dungeon pirate; dungeon crystalys; dungeon warlord; 75 percent; three quarters; start room; fog; guards; locked room; boss room; booster; boosters; swarm assist; focus most wanted; zone of chaos; rocket barrage; zindan; zindanlar; zindan; zindanlar; savaş lordu; labirent; aşama; ganimet bölgesi; kart; portal; klan portalı; booster; sis; muhafızlar; başlangıç odası; kilitli oda; sürü desteği; kaos bölgesi; klan zindanı uyarıları; klan zindanı; klan zindanı uyarıları; dörtte üç; yüzde 75; radiation donut; donut; radyasyon çöreği -->

**Zindan**, sonunda bir **Savaş Lordu** bulunan kapalı bir labirenttir (0.5.2'den önce oyunda geçit olarak adlandırılırdı). Bir [klanın](/wiki/03-Mechanics/Clans.md) yardımcı lideri ya da lideri bir zindan açar ve bedelini klan bankasından öder, klan üyeleri de tek bir [grup](/wiki/03-Mechanics/Groups.md) olarak birlikte içeri uçar. Labirentin uzaylılarının arasından yollarını açar, her birinden bir kart seçmek için ganimet bölgeleri açar ve Savaş Lordu'nu devirirler. Herkes tek bir grup olarak uçar ve bir grup, roketin alan hasarından esirgenmez: bir Ember, bir Scatter ya da bir N.U.K.E. patlaması ile bir N.U.K.E.'nin bıraktığı radyasyon bölgesi seni ve grubunun üyelerini başka bir gemiye verdiklerinin yarısı kadar yaralar. Bu yüzden nereye ateş ettiğine dikkat et (bkz. [Gruplar](/wiki/03-Mechanics/Groups.md#rules-of-engagement)). Savaşa katılan her pilota, Savaş Lordu düştüğünde, aşağıdaki sınırlar içinde ödeme yapılır. Zindanlar, klan sayfasındaki **Zindanlar** sekmesindedir.

Zindan yalnızca uzaylılara karşı bir savaştır: içeride kimse bir klan arkadaşına ya da başka birine saldıramaz. Uzaylılar, örnek alındıkları oyundaki uzaylılar gibi, düştüklerinde ödeme yapar ([uzaylıların ödemesi](#what-the-aliens-pay)). Tamamlamanın ödemesi Savaş Lordu'na aittir, bu yüzden onu almanın tek yolu, o düşerken savaşın içinde olmaktır.

Zindan, bir [solo geçit](/wiki/03-Mechanics/Solo-Gates.md) değildir. Solo geçit, yalnızca senin uçtuğun bir arenadır ve Enerji Maddeleştirici ile bulduğun parçalarla açılır; ikisinin kuralları, ödemeleri ve sınırları ayrıdır.

## Bir bakışta {#at-a-glance}

<!-- dungeons-glance:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **Açılış**: Sezonun 1. gününden itibaren
- **Zindanı kim açar**: Bedeli klan bankasından ödeyen bir yardımcı lider ya da lider
- **Grup**: Klanın 3 ila 10 üyesi, tek bir grupta
- **Günlük zindan sayısı**: Klan başına UTC gününde 6, aynı anda yalnızca biri açık
- **Aynı anda zindan**: Bir dünyada 6
- **Haritalar**: Gate Delta, Gate Epsilon, Gate Zeta, Gate Eta, Gate Theta, Gate Iota
- **Labirentler**: 8; zindan açılırken biri seçilir
- **Patron odası**: Crystalys’lerin ve Twin’lerin %75 kadarı yok edilip (yukarı yuvarlanır) her ganimet bölgesi ele geçirilince açılır
- **Toplanma**: Toplanıp başlamak için 10 dk. Kimsenin başlatmadığı bir zindan kapanır ve bedeli klan bankasına geri döner
- **Süre sınırı**: Başlangıçtan itibaren Aşama 1: 95 dk, Aşama 2: 130 dk, Aşama 3: 165 dk, Yozlaşmış Zindan: 200 dk. Süre dolarsa zindan başarısız olur ve tamamlama hiçbir şey ödemez
- **Boş bırakılırsa**: 3 dk boyunca içinde kimse olmayan bir zindan başarısız olur
- **Savaş Lordu düştükten sonra**: Zindan, içerideki pilotlar için 2 dk açık kalır
- **Geri dönüş**: Ayrılan ya da yok edilen bir pilot, iki dönüş arasında en az 20 sn olması koşuluyla istediği kadar geri uçabilir

<!-- dungeons-glance:end -->

## Bir tur nasıl geçer {#how-a-run-goes}

1. **Çağır.** Zindanlar sekmesinde bir [yardımcı lider ya da lider](/wiki/03-Mechanics/Clans.md#hierarchy-roles) bir aşama seçer ve **Çağır**'a basar. Bedel [klan bankasından](/wiki/03-Mechanics/Clans.md#clan-economy-taxation) çıkar ve zindan yukarıda sıralanan haritalardan birini alır. Kimsenin başlatmadığı bir zindan kapanır ve bedel bankaya geri döner.
2. **Gir.** Klan üyeleri uçarken Klan penceresinde **Gir**'e basar, klan portalından sıçrar ya da uyarı kartındaki **Katıl**'a basar (bkz. Girmek). Herkes başlangıç odasına iner ve içerideki pilotlar zindanın grubudur.
3. **Başlat.** Başlangıç odası labirentin bir ucundaki küçük bir odadır ve zindan toplanırken kapısı kapalıdır. İçinde uzaylı yoktur, bu yüzden orada beklemek güvenlidir. Zindan, beklediği her pilot içeride olduğunda ve grup yeterince büyük olduğunda **kendiliğinden başlar**. Çevrimiçi olan, uzakta olmayan ve içeri girmiş bir pilotun grubunda bulunan klan üyelerini bekler, grup dolduğunda da hemen başlar. Zindanı açan pilot ya da bir subay, içeridekiler yeterince kalabalıksa onlarla daha erken başlamak için **Başlat**'a basabilir. Ayrılan bir pilot artık beklenmez; henüz içeri girmemiş olup gruptan ayrılan ya da çevrim dışı kalan pilot da beklenmez. Zindan başladığında kapı bir daha kapanmamak üzere açılır ve bundan sonra yalnızca zaten içeride olan pilotlar geri dönebilir.
4. **Labirentten geç.** Labirente bir uçtan girersin, Savaş Lordu diğer uçta, kilitli bir odada bekler. Labirent karanlıktır: yalnızca grubun keşfettiği yerleri ve gemilerinin yakınındakileri görürsün. Uzaylılar koridorlarda sürüler halinde bekler ve bir sürü, bir pilot beklediği koridor bölümüne uçtuğu anda çıkar, sonra grubu labirent boyunca kovalar.
5. **Ganimet bölgelerini aç.** Labirentteki halkalar bölgeleri işaretler. Birini elinde tut, grup bir kart için oy versin; kart, Savaş Lordu'nun ödemesiyle birlikte ödenir. Savaş Lordu'nun odasının kapısı ancak her bölge ele geçirildiğinde açılır.
6. **Patron odasının kilidini aç.** Labirentteki Crystalys’lerin ve Twin’lerinin dörtte üçünü yok et ve her ganimet bölgesini ele geçir; Savaş Lordu'nun odasının kapısı açılır. O zamana kadar Savaş Lordu'na zarar verilemez. Diğer uzaylılar oldukları yerde kalır, onları da yok edebilirsin.
7. **Savaş Lordu'nu yen.** Kalkanını ve gövdesini kır, yeteneklerine karşılık ver. O düştüğünde zindan tamamlanır.
8. **Ödemeni al.** Ödeme, Savaş Lordu'nun düştüğü anda gelir. Zindan, içerideki pilotlar için biraz daha açık kalır, sonra kapanır.

## Girmek {#entering}

Bir zindana girmek için **uçuştaki bir gemiye** ihtiyacın var; önce **Oyna** düğmesine bas, sonra Klan penceresini aç; ayrıca içinde yeterince klan üyesi olan bir [grup](/wiki/03-Mechanics/Groups.md) gerekir. Aşamanın istediği **seviyeye** de sahip olmalısın ve başka bir zindanın içinde olmamalısın. Zindanın grubunun bir boyut sınırı vardır: dolduğunda kimse giremez.

Zindanı bir yardımcı lider ya da lider açar; klan için aynı anda yalnızca bir tane, günlük zindan sayısına kadar. Klan bankasında bedelin bulunması gerekir. Bir klan, bir aşamayı ancak ondan önceki aşamayı tamamladıktan sonra açabilir.

Bir zindanın içinde dünya değiştiremezsin ve Jump CPU ile Base CPU çalışmaz. Klan zindanı penceresindeki **Ayrıl** düğmesi seni dışarı çıkarır. Önce onay ister; Savaş Lordu zaten düşmüşse seni hemen çıkarır. Ayrılan ya da yok edilen bir pilot geri uçabilir; kaç kez uçabileceğini ve iki dönüş arasında ne kadar bekleyeceğini **Bir bakışta** altındaki liste söyler.

### Klan portalı ve uyarı {#the-clan-portal-and-the-call}

Bir zindan açıldığında klan, onun için her şirketin ana haritasında (`M-1`, `T-1` ve `G-1`), istasyonun güvenli bölgesinin biraz dışında bir **portal** alır. Portalı yalnızca klanın pilotları görür: diğer herkes için yoktur. Kendi güvenli bölgesi yoktur. Yanına uç ve başka herhangi bir portaldaki gibi sıçra; seni **Gir** kurallarına göre zindana götürür: uçuştaki bir gemi, yeterince klan üyesi olan bir grup, aşamanın seviyesi ve grupta yer. Zindan başladıktan sonra portalı yalnızca zaten içeride olan pilotlar kullanabilir. Zindan bitince portal kaybolur.

Klanının zindanı toplanırken ve sen başka bir yerde uçarken sana bir **uyarı** gelir: uçuş ekranının üstünde, sesli bir kart. Zindanı kimin açtığını, içeride kaç pilot olduğunu ve zindanın ne kadar daha açık kalacağını söyler. **Katıl** seni içeri uçurur, tıpkı Zindanlar sekmesindeki **Gir** gibi; zindandan çıktığında geminin eski yerine döner. Grubun çok küçük olduğu sürece Katıl soluk görünür. **Şimdi değil** o zindan için kartı gizler. Grubun zaten içerideyse ve zindan seni bekliyorsa kart bunu söyler. Kart, klanın uçmakta olan pilotlarına (istasyona yanaşmış olanlara değil) ve aşamanın istediği seviyeye sahip olanlara ulaşır. Kartı ve sesini Ayarlar › Genel › Gruplar altındaki **Klan zindanı uyarıları** ile kapatabilirsin.

### Klan zindanı penceresi {#the-clan-dungeon-window}

Bir zindanın içinde tura ait ayrı bir pencere vardır: **Klan zindanı**. Geçen süreyi ve kalanı, kaç uzaylının uçtuğunu ve kaçının yok edildiğini, grubun şimdi ne yapması gerektiğini (labirenti keşfetmek, bir bölgeyi tutmak, patronu bulmak, Crystalys’lerin ve Twin’lerinin dörtte üçünü yok etmek ve her ganimet bölgesini ele geçirmek, Savaş Lordu'nu yenmek), bir bölgede dururken tutma çubuğunu, Savaş Lordu'nun yeteneğini geri sayımıyla ve **Ayrıl** düğmesini gösterir. Diğerleri gibi bir penceredir: başlık çubuğundan sürükle ve köşesindeki kırmızı ışıkla kapat. Bir zindana girdiğinde kendiliğinden açılır, her zindan için bir kez: kapatırsan bir sonraki zindana kadar kapalı kalır. Bir zindandayken araç çubuğunda onun için bir **Klan zindanı** düğmesi bulunur. Pencere kapalıyken, Savaş Lordu'nun başlamak üzere olan ya da etkin olan bir yeteneği, adı ve geri sayımıyla tek satırlık bir şerit olarak görünür. Pencereyi yeniden açmak için şeride tıkla. Bir ödül oylaması ya da booster seçimi açıkken ve penceresi kapalıyken, Klan zindanı penceresinde onun için geri sayımıyla birlikte bir satır ve onu yeniden açan bir **Seç** düğmesi bulunur.

## Aşamalar {#the-stages}

Bir zindanın bir aşaması vardır ve aşama onun zorluğudur. Daha yüksek bir aşamada uzaylılar daha dayanıklıdır, daha sert vurur ve daha çok ödeme yapar. Tablodaki çarpanlar uzaylılarındır. Hasar, onların lazerlerini ve roketlerini anlatır. Savaş Lordu tabloyu izlemez: her aşama için kendi sayıları vardır, aşağıda. Tablo ayrıca bir aşamanın birinciye kıyasla kaç uzaylı gönderdiğini de söyler. **Bedel**, zindan açılırken klan bankasından alınır.

<!-- dungeons-stages:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Aşama | Gereksinim | Uzaylıların gövdesi ve kalkanı | Uzaylı sayısı | Uzaylıların hasarı | Zindanın bedeli (kredi, klan bankasından) |
| :--- | :--- | ---: | ---: | ---: | ---: |
| **Aşama 1** | 6. seviyeden itibaren | ×1 | ×1 | ×1 | 500.000 |
| **Aşama 2** | 7. seviyeden itibaren | ×1,5 | ×1 | ×1,5 | 1.000.000 |
| **Aşama 3** | 8. seviyeden itibaren | ×2 | ×1 | ×2 | 2.000.000 |
| **Yozlaşmış Zindan** | 9. seviyeden itibaren | ×2,5 | ×1 | ×4 | 4.000.000 |

<!-- dungeons-stages:end -->

## Labirent {#the-maze}

Her zindan, kendi haritasında, yukarıdaki listedeki haritalardan birinde yer alan kapalı bir labirenttir ve labirent birkaç düzenden biridir. Labirent haritanın tamamını kenardan kenara doldurur: katı duvarlı odalar ve koridorlardan oluşan bir ızgara. Gemiler duvarı geçemez, duvar atışları da engeller; yani duvar siperdir. Meteor yukarıdan düşer ve bir duvar onu durdurmaz.

**Odalar ve kapılar.** İndiğin başlangıç odasının ve uzak uçtaki Savaş Lordu odasının birer kapısı vardır. Kapalı bir kapı gemiler, atışlar ve uzaylılar için aynı şekilde bir duvardır. Başlangıç kapısı zindan başladığında açılır. Savaş Lordu'nun kapısı, Crystalys’lerin ve Twin’lerinin dörtte üçü yok edilip her ganimet bölgesi ele geçirilene kadar kilitli kalır ([Kilitli oda](#the-locked-room) bölümüne bak). Aralarında labirentin her ganimet bölgesi için bir ganimet odası vardır.

**Sis.** Labirent karanlıktır. Uçuşta duvarlarını ve uzaylılarını yalnızca grubun bulunduğu yerlerde ve grubun her gemisinin çevresinde kısa bir mesafede görürsün. Bir oda, içinde biriniz olur olmaz keşfedilmiş sayılır. Mini harita da aynıdır: grup keşfettikçe dolan, tüm katın bir haritasıdır; giriş, Savaş Lordu'nun kapısı, bulduğunuz bölgeler ve bulduktan sonra Savaş Lordu üzerinde gösterilir. Kendi grubunun pilotları her zaman gösterilir.

## Uzaylılar {#the-aliens}

Labirenti dört tür uzaylı korur. Koridorlarda sürüler halinde beklerler, asla bir odada değil, ve bir sürü, bir pilot beklediği koridor bölümüne uçtuğu anda çıkar. Hiçbir pilotun bulunmadığı yerde haritada hiçbir şey yoktur; bu yüzden sen oraya varmadan önce labirentin derinliklerinde, duvarların ardında hiçbir sürü durmaz. Bir sürü yer için beklemez: dışarıda zaten kaç uzaylı olursa olsun aynı anda haritadadır. Bir koridor bölümünde tek bir sürü bekler; bu yüzden uçtuğun bölümde karşına bir sürü çıkar, birkaç sürünün toplamı değil (on kişilik bir grupta bölümlerden daha çok sürü vardır ve orada bir bölümde iki sürü bekler, ikisi de çıkar). Çıkmış bir sürü seni beklemez: grubu labirent boyunca kovalar ve herkesi kaybeden bir sürü çıktığı yere geri döner ve iyileşir. Bir sürü yalnızca bir kez çıkar: yok ettiğin geri gelmez, uçup uzaklaştığın ise haritada kalır. Ganimet bölgelerinin dalgaları farklıdır: zindan havada aynı anda yalnızca belirli sayıda uzaylı tutar ve bu sayı grubun büyüklüğüyle artar; bu yüzden onu aşacak bir dalga yer için bekler, yok ettiğin bir sürü sıradaki dalgayı içeri alır. Daha büyük bir grup orantılı olarak daha çok uzaylıyla, daha küçük bir grup daha az uzaylıyla karşılaşır ve bir uzaylı türü asla birin altına düşmez.

<!-- dungeons-population:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Uzaylılar, 5 kişilik bir grup için | Aşama 1 | Aşama 2 | Aşama 3 | Yozlaşmış Zindan |
| :--- | ---: | ---: | ---: | ---: |
| Dungeon Goombah | 156 | 156 | 156 | 156 |
| Dungeon Pirate | 34 | 34 | 34 | 34 |
| Dungeon Crystalys | 34 | 34 | 34 | 34 |
| Dungeon Crystalys Twin | 11 | 11 | 11 | 11 |
| Toplam | 235 | 235 | 235 | 235 |
| Patron odasını açmak için | 34 | 34 | 34 | 34 |
| Bir ganimet bölgesinin dalgası | 12 × Dungeon Goombah ve 1 × Dungeon Crystalys | 12 × Dungeon Goombah ve 1 × Dungeon Crystalys | 12 × Dungeon Goombah ve 1 × Dungeon Crystalys | 12 × Dungeon Goombah ve 1 × Dungeon Crystalys |

- **Bir ganimet bölgesinin dalgası yer için bekler**: Grubun her pilotu için 10, ya da toplamda 70 uzaylı hayattayken

<!-- dungeons-population:end -->

Her tür sırayla. Gövde ve kalkan, olağan değerlerin sütundaki aşamanın çarpanıyla çarpımıdır.

<!-- dungeons-enemies:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

### Dungeon Goombah

- **Görünüşü**: Goombah
- **Sürü büyüklüğü**: 6
- **Ödülü ve ganimeti şunun gibi**: Goombah

|  | Aşama 1 | Aşama 2 | Aşama 3 | Yozlaşmış Zindan |
| :--- | ---: | ---: | ---: | ---: |
| Gövde | {{guide:vitals.hull@Dungeon Goombah}} | {{guide:vitals.hull*1.5@Dungeon Goombah}} | {{guide:vitals.hull*2@Dungeon Goombah}} | {{guide:vitals.hull*2.5@Dungeon Goombah}} |
| Kalkan | {{guide:vitals.shield@Dungeon Goombah}} | {{guide:vitals.shield*1.5@Dungeon Goombah}} | {{guide:vitals.shield*2@Dungeon Goombah}} | {{guide:vitals.shield*2.5@Dungeon Goombah}} |
| Lazer hasarı (saniyede bir salvo) | {{guide:vitals.dps@Dungeon Goombah}} | {{guide:vitals.dps*1.5@Dungeon Goombah}} | {{guide:vitals.dps*2@Dungeon Goombah}} | {{guide:vitals.dps*4@Dungeon Goombah}} |
| Hız | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} |
| Lazer menzili | 800 | 800 | 800 | 800 |
| Aggro yarıçapı | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} |
| Ödül ve ganimet, orijinalin katı | ×1 | ×1,5 | ×2 | ×2,5 |
| Yok etme başına Kredi | {{guide:spoils.pay.credits@Goombah#1}} | {{guide:spoils.pay.credits*1.5@Goombah#1}} | {{guide:spoils.pay.credits*2@Goombah#1}} | {{guide:spoils.pay.credits*2.5@Goombah#1}} |
| Yok etme başına Thulium | {{guide:spoils.pay.thulium@Goombah#1}} | {{guide:spoils.pay.thulium*1.5@Goombah#1}} | {{guide:spoils.pay.thulium*2@Goombah#1}} | {{guide:spoils.pay.thulium*2.5@Goombah#1}} |
| Yok etme başına Deneyim | {{guide:spoils.pay.experience@Goombah#1}} | {{guide:spoils.pay.experience*1.5@Goombah#1}} | {{guide:spoils.pay.experience*2@Goombah#1}} | {{guide:spoils.pay.experience*2.5@Goombah#1}} |
| Yok etme başına Onur | {{guide:spoils.pay.honor@Goombah#1}} | {{guide:spoils.pay.honor*1.5@Goombah#1}} | {{guide:spoils.pay.honor*2@Goombah#1}} | {{guide:spoils.pay.honor*2.5@Goombah#1}} |

### Dungeon Pirate

- **Görünüşü**: Pirate Boss
- **Sürü büyüklüğü**: 2
- **Ödülü ve ganimeti şunun gibi**: Pirate Boss
- **Roket**: Her 5 sn bir düz roket, menzil 1.100 birim

|  | Aşama 1 | Aşama 2 | Aşama 3 | Yozlaşmış Zindan |
| :--- | ---: | ---: | ---: | ---: |
| Gövde | {{guide:vitals.hull@Dungeon Pirate}} | {{guide:vitals.hull*1.5@Dungeon Pirate}} | {{guide:vitals.hull*2@Dungeon Pirate}} | {{guide:vitals.hull*2.5@Dungeon Pirate}} |
| Kalkan | {{guide:vitals.shield@Dungeon Pirate}} | {{guide:vitals.shield*1.5@Dungeon Pirate}} | {{guide:vitals.shield*2@Dungeon Pirate}} | {{guide:vitals.shield*2.5@Dungeon Pirate}} |
| Lazer hasarı (saniyede bir salvo) | {{guide:vitals.dps@Dungeon Pirate}} | {{guide:vitals.dps*1.5@Dungeon Pirate}} | {{guide:vitals.dps*2@Dungeon Pirate}} | {{guide:vitals.dps*4@Dungeon Pirate}} |
| Roket hasarı | {{guide:behaviour.ability:rocket.damage@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*1.5@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*2@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*4@Dungeon Pirate}} |
| Hız | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} |
| Lazer menzili | 700 | 700 | 700 | 700 |
| Aggro yarıçapı | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} |
| Ödül ve ganimet, orijinalin katı | ×1 | ×1,5 | ×2 | ×2,5 |
| Yok etme başına Kredi | {{guide:spoils.pay.credits@Pirate Boss#1}} | {{guide:spoils.pay.credits*1.5@Pirate Boss#1}} | {{guide:spoils.pay.credits*2@Pirate Boss#1}} | {{guide:spoils.pay.credits*2.5@Pirate Boss#1}} |
| Yok etme başına Thulium | {{guide:spoils.pay.thulium@Pirate Boss#1}} | {{guide:spoils.pay.thulium*1.5@Pirate Boss#1}} | {{guide:spoils.pay.thulium*2@Pirate Boss#1}} | {{guide:spoils.pay.thulium*2.5@Pirate Boss#1}} |
| Yok etme başına Deneyim | {{guide:spoils.pay.experience@Pirate Boss#1}} | {{guide:spoils.pay.experience*1.5@Pirate Boss#1}} | {{guide:spoils.pay.experience*2@Pirate Boss#1}} | {{guide:spoils.pay.experience*2.5@Pirate Boss#1}} |
| Yok etme başına Onur | {{guide:spoils.pay.honor@Pirate Boss#1}} | {{guide:spoils.pay.honor*1.5@Pirate Boss#1}} | {{guide:spoils.pay.honor*2@Pirate Boss#1}} | {{guide:spoils.pay.honor*2.5@Pirate Boss#1}} |

### Dungeon Crystalys

- **Görünüşü**: Crystalys
- **Sürü büyüklüğü**: 2
- **Ödülü ve ganimeti şunun gibi**: Crystalys

|  | Aşama 1 | Aşama 2 | Aşama 3 | Yozlaşmış Zindan |
| :--- | ---: | ---: | ---: | ---: |
| Gövde | {{guide:vitals.hull@Dungeon Crystalys}} | {{guide:vitals.hull*1.5@Dungeon Crystalys}} | {{guide:vitals.hull*2@Dungeon Crystalys}} | {{guide:vitals.hull*2.5@Dungeon Crystalys}} |
| Kalkan | {{guide:vitals.shield@Dungeon Crystalys}} | {{guide:vitals.shield*1.5@Dungeon Crystalys}} | {{guide:vitals.shield*2@Dungeon Crystalys}} | {{guide:vitals.shield*2.5@Dungeon Crystalys}} |
| Lazer hasarı (saniyede bir salvo) | {{guide:vitals.dps@Dungeon Crystalys}} | {{guide:vitals.dps*1.5@Dungeon Crystalys}} | {{guide:vitals.dps*2@Dungeon Crystalys}} | {{guide:vitals.dps*4@Dungeon Crystalys}} |
| Hız | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} |
| Lazer menzili | 900 | 900 | 900 | 900 |
| Aggro yarıçapı | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} |
| Ödül ve ganimet, orijinalin katı | ×1 | ×1,5 | ×2 | ×2,5 |
| Yok etme başına Kredi | {{guide:spoils.pay.credits@Crystalys#1}} | {{guide:spoils.pay.credits*1.5@Crystalys#1}} | {{guide:spoils.pay.credits*2@Crystalys#1}} | {{guide:spoils.pay.credits*2.5@Crystalys#1}} |
| Yok etme başına Thulium | {{guide:spoils.pay.thulium@Crystalys#1}} | {{guide:spoils.pay.thulium*1.5@Crystalys#1}} | {{guide:spoils.pay.thulium*2@Crystalys#1}} | {{guide:spoils.pay.thulium*2.5@Crystalys#1}} |
| Yok etme başına Deneyim | {{guide:spoils.pay.experience@Crystalys#1}} | {{guide:spoils.pay.experience*1.5@Crystalys#1}} | {{guide:spoils.pay.experience*2@Crystalys#1}} | {{guide:spoils.pay.experience*2.5@Crystalys#1}} |
| Yok etme başına Onur | {{guide:spoils.pay.honor@Crystalys#1}} | {{guide:spoils.pay.honor*1.5@Crystalys#1}} | {{guide:spoils.pay.honor*2@Crystalys#1}} | {{guide:spoils.pay.honor*2.5@Crystalys#1}} |

### Dungeon Crystalys Twin

- **Görünüşü**: Crystalys, 1,4 kat büyük
- **Sürü büyüklüğü**: 1
- **Ödülü ve ganimeti şunun gibi**: Crystalys

|  | Aşama 1 | Aşama 2 | Aşama 3 | Yozlaşmış Zindan |
| :--- | ---: | ---: | ---: | ---: |
| Gövde | {{guide:vitals.hull@Dungeon Crystalys Twin}} | {{guide:vitals.hull*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.hull*2@Dungeon Crystalys Twin}} | {{guide:vitals.hull*2.5@Dungeon Crystalys Twin}} |
| Kalkan | {{guide:vitals.shield@Dungeon Crystalys Twin}} | {{guide:vitals.shield*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.shield*2@Dungeon Crystalys Twin}} | {{guide:vitals.shield*2.5@Dungeon Crystalys Twin}} |
| Lazer hasarı (saniyede bir salvo) | {{guide:vitals.dps@Dungeon Crystalys Twin}} | {{guide:vitals.dps*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.dps*2@Dungeon Crystalys Twin}} | {{guide:vitals.dps*4@Dungeon Crystalys Twin}} |
| Hız | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} |
| Lazer menzili | 900 | 900 | 900 | 900 |
| Aggro yarıçapı | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} |
| Ödül ve ganimet, orijinalin katı | ×2 | ×3 | ×4 | ×5 |
| Yok etme başına Kredi | {{guide:spoils.pay.credits*2@Crystalys#1}} | {{guide:spoils.pay.credits*3@Crystalys#1}} | {{guide:spoils.pay.credits*4@Crystalys#1}} | {{guide:spoils.pay.credits*5@Crystalys#1}} |
| Yok etme başına Thulium | {{guide:spoils.pay.thulium*2@Crystalys#1}} | {{guide:spoils.pay.thulium*3@Crystalys#1}} | {{guide:spoils.pay.thulium*4@Crystalys#1}} | {{guide:spoils.pay.thulium*5@Crystalys#1}} |
| Yok etme başına Deneyim | {{guide:spoils.pay.experience*2@Crystalys#1}} | {{guide:spoils.pay.experience*3@Crystalys#1}} | {{guide:spoils.pay.experience*4@Crystalys#1}} | {{guide:spoils.pay.experience*5@Crystalys#1}} |
| Yok etme başına Onur | {{guide:spoils.pay.honor*2@Crystalys#1}} | {{guide:spoils.pay.honor*3@Crystalys#1}} | {{guide:spoils.pay.honor*4@Crystalys#1}} | {{guide:spoils.pay.honor*5@Crystalys#1}} |

<!-- dungeons-enemies:end -->

## Savaş Lordu {#the-warlord}

Savaş Lordu, labirentin uzak ucundaki odada bekler ve düşüşü tamamlamanın ödemesini yapar. Diğer uzaylılar gibi kendi yok edilişi için ayrıca ödeme yapmaz. Devasa büyümüş bir Crystalys'tir. Gövdesi ve kalkanı grubun büyüklüğüyle büyür: ne kadar çok pilot girerse, orantılı olarak o kadar dayanıklıdır. Kapı kapalı da olsa açık da olsa odasından asla çıkmaz: odanın duvarları içinde kalır ve koridorlarda avlanmaz. Dışarıdaki bir pilot onu ancak odanın kenarına kadar çekebilir; açık bir kapıdan yine de lazerinin yettiği her şeye ateş eder. Yeteneklerini tek tek, rastgele sırayla kullanır; her birinin kendi bekleme süresi vardır. 2. aşamadan itibaren lazeri aynı anda iki pilota ateş eder: görebildiği en yakın iki pilot da birer tam salvo yer.

<!-- dungeons-boss:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **Görünüşü**: Crystalys, 3 kat büyük
- **Kalkan dolumu**: Saniyede 3.000, 15 sn hasarsız kaldıktan sonra

|  | Aşama 1 | Aşama 2 | Aşama 3 | Yozlaşmış Zindan |
| :--- | ---: | ---: | ---: | ---: |
| Gövde | {{guide:vitals.hull@Dungeon Warlord}} | {{guide:vitals.hull*1.5@Dungeon Warlord}} | {{guide:vitals.hull*2.5@Dungeon Warlord}} | {{guide:vitals.hull*3.5@Dungeon Warlord}} |
| Kalkan | {{guide:vitals.shield@Dungeon Warlord}} | {{guide:vitals.shield*1.5@Dungeon Warlord}} | {{guide:vitals.shield*2.5@Dungeon Warlord}} | {{guide:vitals.shield*3.5@Dungeon Warlord}} |
| Lazer hasarı (saniyede bir salvo) | {{guide:vitals.dps*0.875~1.125@Dungeon Warlord}} | 2 pilotun her birine {{guide:vitals.dps*1.3125~1.6875@Dungeon Warlord}} | 2 pilotun her birine {{guide:vitals.dps*1.75~2.25@Dungeon Warlord}} | 2 pilotun her birine {{guide:vitals.dps*2.45~3.15@Dungeon Warlord}} |
| Hız | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} |
| Lazer menzili | 1.100 | 1.100 | 1.100 | 1.100 |

Yukarıdaki gövde ve kalkan 5 kişilik bir grup içindir. Grupla birlikte büyürler: bunlar, zindan başladığında gruptaki pilot sayısına göre Savaş Lordu'nun gövdesi ve kalkanının toplamıdır.

| Gruptaki pilotlar | Aşama 1 | Aşama 2 | Aşama 3 | Yozlaşmış Zindan |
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

### Kilitli oda {#the-locked-room}

Savaş Lordu'nun odasının kapısı, zindan açıldığı andan itibaren kapalıdır ve kapalıyken Savaş Lordu'na zarar verilemez: hiçbir lazer, roket ya da patlama ona değmez ve hiçbir yetenek kullanmaz. Zindanın yapıldığı **Crystalys’lerin ve Twin’lerinin dörtte üçü** yok edildiğinde (yukarı yuvarlanır; yukarıdaki uzaylı tablosu bunları 5 kişilik bir grup için sayar ve son satırı kaç tane gerektiğini söyler) kapı bir daha kapanmamak üzere açılır. Kapı ganimet bölgelerini de bekler: **labirentin her ganimet bölgesi ele geçirilmelidir** ve bir bölge, tutma çubuğu dolup oylaması açıldığında ele geçirilmiş sayılır ([Ganimet bölgeleri](#loot-zones) bölümüne bak). Kapı ancak iki koşul da sağlandığında açılır. Sayılanlar labirentin sürülerindeki Crystalys’ler ve Twin’lerdir, onları kim yok ederse etsin. Bir sürü ancak bir pilot koridor bölümüne uçtuğunda çıkar; bu yüzden kapıyı açmak için grubun yeterince sürü bulması gerekir. Diğer uzaylılar, ganimet bölgelerinin dalgaları, Savaş Lordu'nun çağırdığı Goombah'lar ve Savaş Lordu'nun kendisi kapı için sayılmaz.

Klan zindanı penceresi odayı açmak için bunlardan kaçının daha yok edilmesi gerektiğini sayar ve bir etiketle Savaş Lordu'na zarar verilemeyeceğini söyler; oda açıldığında bir mesaj sana haber verir. Henüz çıkmamış bir sürü tam sayılır, bu yüzden grubun labirentte Crystalys’leri ve Twin’lerini bulup koridor bölümlerine uçması gerekir. **Diğer uzaylılar kapı açılınca kaybolmaz.** Labirentte kalırlar, bir pilot koridor bölümlerine uçunca çıkarlar ve eskisi gibi yok edilebilirler; istiyorsa bir grup Savaş Lordu'yla dövüşmeden önce hepsini yok edebilir: penceredeki uzaylı sayacı zindanın yapıldığı tüm uzaylılara kadar sayar ve hiçbiri kalmadığında dolu görünür. Düştüklerinde ödeme yaparlar ([uzaylıların ödemesi](#what-the-aliens-pay)) ve Savaş Lordu düştüğünde hâlâ yaşayanlar zindanla birlikte gider. Mini haritada kapı, kilitliyken kırmızı bir çizgi, açıkken yeşil bir çizgidir. Bir zindan asla tuzak değildir: kapısı kapalı kalan bir zindanı yine de süre sınırı bitirir ve bir yönetici, takılıp kalmış bir zindanın odasının kilidini açabilir. Pencere, yok edilmesi gereken uzaylıların yanında ele geçirilmesi gereken ganimet bölgelerini de sayar; mini haritadaki kapı ipucu da kapının neyi beklediğini söyler.

### Yetenekleri {#its-abilities}

- Can çalma aurasının **kırmızı halkası**, içindeki her pilota zarar verir ve bu hasarla Savaş Lordu'nu iyileştirir. Kalkan emiliminin de kırmızı bir halkası vardır: içindeki pilotların kalkanını boşaltır ve Savaş Lordu'nunkini doldurur. İkisinde de halkadan çık ya da bir duvarın arkasına geç.
- Meteor yağmurunun **kehribar halkaları**, meteorların bir an sonra nereye düşeceğini gösterir. Hareket etmeye devam et ve düşmeden önce halkadan çık.
- **En aranana odaklan** yeteneği, Savaş Lordu'na en çok hasar vermiş pilotu geminin üzerinde altın rengi bir ayraçla işaretler ve sürdüğü sürece Savaş Lordu ona her saniye bir fazladan atış yapar. Nişanı değişmez: görebildiği en yakın pilota ateş etmeye devam eder, bu yüzden aynı zamanda en yakın olan işaretli pilot ikisini de yer. Fazladan atış için açık bir görüş hattı ve Savaş Lordu'nun lazer menzili gerekir; bir duvar ya da biraz mesafe onu kurtarır. Kimse hasar vermediği sürece başlamaz.
- **Roket yağmuru**, Savaş Lordu'nun görebildiği her pilota güdümlü bir roket gönderir ve sürdüğü müddetçe birkaç saniyede bir yeni bir tur daha gönderir. Yoldaki bir duvar roketi durdurur. Bir halka, bir roketin hangi pilotu izlediğini gösterir. Bir EMP Charge ya da gizlenme onları atlatır.
- **Sürü desteği**, Savaş Lordu'nun Goombah'larını çağırmasıdır. Onlar yaşadığı sürece ona zarar verilemez ve ateş etmez, başka bir yetenek de kullanmaz. Hepsini yok et: afiş kaç tanesinin kaldığını sayar. Bir dakika geçerse Savaş Lordu'na yine zarar verilebilir ve kalan Goombah'lar yerinde kalıp savaşmaya devam eder. Patron odası için sayılmazlar ve hiçbir şey ödemezler.
- **Kaos Bölgesi**, Savaş Lordu'nun çevresinde, yerde duran mor bir halkadır ve sürdüğü müddetçe Savaş Lordu nereye giderse oraya gider. Halkanın içindeki hiç kimse lazerle ya da roketle saldıramaz; ama onarım, gizlenme ve uçuş çalışmaya devam eder, Savaş Lordu ve uzaylıları her zamanki gibi ateş eder. Halka etkisini göstermeden kısa bir an önce belirir: ondan çık ve dışarıda kal, çünkü Savaş Lordu'nu izler. Halkanın dışındaki bir pilot, silahları yettiği kadar ateş etmeye devam edebilir.
- **Hayalet Mızrak**, Savaş Lordu'nu bir saniyeliğine yok eder. Savaş Lordu odasının başka bir yerinde, kendisinin üç yanılsamasıyla birlikte geri döner. Bir yanılsama yaşadığı sürece görebildiği en yakın pilota Savaş Lordu'nun salvosunun yarısıyla ateş eder ve her saniye Savaş Lordu'nun gövdesini ve kalkanını iyileştirir (sayılar yeteneklerin tablosunda). Yanılsamaların kendi gövdesi vardır: iyileşmeyi durdurmak için onları yok et. Hiçbir şey ödemezler ve Savaş Lordu düştüğünde onunla birlikte giderler. Savaş Lordu, onlar yaşarken de yok edilebilir.
- **Radyasyon Çöreği**, Savaş Lordu'nun yeteneğe başladığı anda durduğu yerin çevresinde, Savaş Lordu'ndan dışarı doğru birbiri ardına üç radyasyon halkası yakar; iki halka arasında bir iki saniye vardır. Her halka yanmadan bir an önce iki kenarını gösterir, sonra içindeki her pilotu birkaç saniye boyunca doğrudan gövdeden yakar (süreler ve saniyede gövdenin payı yeteneklerin tablosunda). Bir halka, sonraki yandığında sönmez: iki halka, üst aşamalarda ise üçü birden aynı anda yanabilir. Savaş Lordu'nun çevresindeki boşluk, halkaların arasındaki zemin ve sonuncunun dışındaki zemin güvenlidir: orada kal ve bir halka yanmadan önce ondan çık. Duvar radyasyonu durdurmaz, gizlenme de pilotu ondan kurtarmaz; Radyasyon teknolojisi dozu azaltır.

<!-- dungeons-abilities:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Yetenek | Hazırlık | Süre | Bekleme süresi | Halka yarıçapı (birim) | Savaş Lordu'nun geri kazandığı en çok |
| :--- | ---: | :--- | ---: | ---: | :--- |
| **Can çalma aurası** | 2 sn | 15 sn | 2 dk | 900 | Gövde ve kalkan: %8 |
| **Meteor yağmuru** | 1,5 sn | 3 salvo, aralarında 4 sn | 2 dk | 546 | – |
| **En aranana odaklan** | 1 sn | 20 sn | 2 dk | – | – |
| **Roket yağmuru** | 1,5 sn | 45 sn | 2 dk | – | – |
| **Kalkan emilimi** | 2 sn | 15 sn | 2 dk | 900 | Kalkan: %6 |
| **Sürü desteği** | 2 sn | En fazla 1 dk | 3 dk | – | – |
| **Kaos Bölgesi** | 2 sn | 15 sn | 2 dk | 900 | – |
| **Hayalet Mızrak** | 1,5 sn | 1 sn | 2 dk | – | – |
| **Radyasyon Çöreği** | 1 sn | En fazla 10 sn | 75 sn | 2.150 | – |

| Yetenek | Aşama 1 | Aşama 2 | Aşama 3 | Yozlaşmış Zindan |
| :--- | :--- | :--- | :--- | :--- |
| **Can çalma aurası** | Saniyede {{guide:behaviour.ability:lifesteal.drainPerSec@Dungeon Warlord}} | Saniyede {{guide:behaviour.ability:lifesteal.drainPerSec*1.25@Dungeon Warlord}} | Saniyede {{guide:behaviour.ability:lifesteal.drainPerSec*1.5@Dungeon Warlord}} | Saniyede {{guide:behaviour.ability:lifesteal.drainPerSec*1.75@Dungeon Warlord}} |
| **Meteor yağmuru** | Salvo başına 6 meteor, her biri {{guide:behaviour.ability:meteor.damage@Dungeon Warlord}} | Salvo başına 8 meteor, her biri {{guide:behaviour.ability:meteor.damage*1.25@Dungeon Warlord}} | Salvo başına 10 meteor, her biri {{guide:behaviour.ability:meteor.damage*1.5@Dungeon Warlord}} | Salvo başına 12 meteor, her biri {{guide:behaviour.ability:meteor.damage*1.75@Dungeon Warlord}} |
| **En aranana odaklan** | En çok hasar veren pilota fazladan mermi başına {{guide:vitals.dps*1.3125~1.6875@Dungeon Warlord}}, her 1 sn bir mermi | En çok hasar veren pilota fazladan mermi başına {{guide:vitals.dps*1.96875~2.53125@Dungeon Warlord}}, her 1 sn bir mermi | En çok hasar veren pilota fazladan mermi başına {{guide:vitals.dps*2.625~3.375@Dungeon Warlord}}, her 1 sn bir mermi | En çok hasar veren pilota fazladan mermi başına {{guide:vitals.dps*3.675~4.725@Dungeon Warlord}}, her 1 sn bir mermi |
| **Roket yağmuru** | Her pilota roket başına {{guide:behaviour.ability:barrage.damageMin@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage@Dungeon Warlord}}, her 15 sn bir roket | Her pilota roket başına {{guide:behaviour.ability:barrage.damageMin*1.25@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.25@Dungeon Warlord}}, her 15 sn bir roket | Her pilota roket başına {{guide:behaviour.ability:barrage.damageMin*1.5@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.5@Dungeon Warlord}}, her 15 sn bir roket | Her pilota roket başına {{guide:behaviour.ability:barrage.damageMin*1.75@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.75@Dungeon Warlord}}, her 15 sn bir roket |
| **Kalkan emilimi** | Saniyede {{guide:behaviour.ability:absorb.drainPerSec@Dungeon Warlord}} kalkan | Saniyede {{guide:behaviour.ability:absorb.drainPerSec*1.25@Dungeon Warlord}} kalkan | Saniyede {{guide:behaviour.ability:absorb.drainPerSec*1.5@Dungeon Warlord}} kalkan | Saniyede {{guide:behaviour.ability:absorb.drainPerSec*1.75@Dungeon Warlord}} kalkan |
| **Sürü desteği** | 12 Goombah | 18 Goombah | 24 Goombah | 30 Goombah |
| **Kaos Bölgesi** | Halkanın içindeki pilotlar saldıramaz | Halkanın içindeki pilotlar saldıramaz | Halkanın içindeki pilotlar saldıramaz | Halkanın içindeki pilotlar saldıramaz |
| **Hayalet Mızrak** | 3 yanılsama; her biri Savaş Lordu'nun salvosunun %50 kadarını ateşler ve yaşadığı sürece Savaş Lordu'nu saniyede 50.000 gövde ve 50.000 kalkan iyileştirir | 3 yanılsama; her biri Savaş Lordu'nun salvosunun %50 kadarını ateşler ve yaşadığı sürece Savaş Lordu'nu saniyede 50.000 gövde ve 50.000 kalkan iyileştirir | 3 yanılsama; her biri Savaş Lordu'nun salvosunun %50 kadarını ateşler ve yaşadığı sürece Savaş Lordu'nu saniyede 50.000 gövde ve 50.000 kalkan iyileştirir | 3 yanılsama; her biri Savaş Lordu'nun salvosunun %50 kadarını ateşler ve yaşadığı sürece Savaş Lordu'nu saniyede 50.000 gövde ve 50.000 kalkan iyileştirir |
| **Radyasyon Çöreği** | 3 halka, birbiri ardına yanar; her biri 2 sn yanar ve bir pilotun gövdesinin saniyede %8 kadarını alır | 3 halka, birbiri ardına yanar; her biri 3 sn yanar ve bir pilotun gövdesinin saniyede %8 kadarını alır | 3 halka, birbiri ardına yanar; her biri 4,5 sn yanar ve bir pilotun gövdesinin saniyede %8 kadarını alır | 3 halka, birbiri ardına yanar; her biri 6 sn yanar ve bir pilotun gövdesinin saniyede %8 kadarını alır |

<!-- dungeons-abilities:end -->

### Üç aşaması {#its-three-steps}

<!-- mob-ladder:begin -->
<!-- Generated from server/Resources/MobAbilities.json (and the client's locales/<language>/mobs.toml) by scripts/mob-abilities-wiki.sh: don't edit by hand. -->

Warlord'un üç aşaması vardır ([nasıl işlediği](/wiki/03-Mechanics/Special-Abilities.md#the-bosses-three-steps)); her biri bir kez gerçekleşir.

- **Üçte ikinin altında**: Yetenekleri arasındaki boşluk 4 sn değerine, bekleme süreleri ×0,75 değerine düşer.
- **Üçte birin altında**: Boşluk 2 sn değerine, bekleme süreleri ×0,5 değerine düşer ve hasarı ×1,25 değerine yükselir; bir bedava Meteor salvosu atar ve Swarm yeteneği her 120 sn aralıktan daha sık geri gelmez.
- **Her aşamada bir duraklama.** Bir aşama başladığında Warlord 3 sn boyunca yaralanamaz.

<!-- mob-ladder:end -->

## Ganimet bölgeleri {#loot-zones}

Labirentin zemindeki bir halka, grup bulur bulmaz her ganimet bölgesini işaretler. Bir süre içinde dur, bölge uyanır ve ona doğru bir uzaylı dalgası gelir. Sonra grubun bölgeyi **tutması** gerekir: çubuk dolana kadar içeride bir pilotu tut. Halkada ne kadar çok pilot varsa çubuk o kadar hızlı dolar: çubuğun yanındaki sayı kaç kat daha hızlı olduğunu söyler, aşağıdaki tablo da süreleri verir. Halkadaki yeterince uzaylı çubuğu durdurur (aşağıdaki liste kaç tane olduğunu söyler) ve içeride kimse yokken çubuk geri gider; bu yüzden önce dalgayı temizle. Bölge açıldığında grup üç farklı kart görür ve birine **oy verir**. Bir bölge yalnızca bir kez açılır ve dalgası bir daha gelmez. Oylama, ekranın sağ tarafında, her ödül için bir satır içeren ayrı küçük bir pencere: resmi, adı, kaç tane alacağın ve kaç oyu olduğu. Ne olduğunu ve kimin aldığını okumak için bir satırın üzerine gel, oy vermek için bir satıra bas (oyunu değiştirmek için başka bir satıra bas). Pencere her oylamada kendiliğinden açılır ve savaşı örtmez, böylece grup seçerken uçmaya devam edebilirsin. İstediğin yere sürükle ya da kırmızı ışıkla kapat; Klan zindanı penceresindeki **Seç** düğmesi onu yeniden açar. Pencere kapalıyken de oyun sayılır ve geri sayım işlemeye devam eder.

<!-- dungeons-zones:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **Ganimet bölgeleri**: Her labirentte 6
- **Yarıçap**: 450 birim
- **Uyanma**: Halkanın içinde 2 sn dur
- **Tutma**: İçeride 30 sn boyunca bir pilot tut. Halkada 3 veya daha fazla uzaylı varken çubuk durur, içeride kimse yokken geri gider
- **Seçim**: Grubun oy vermek için 45 sn süresi var. Oy verme, orada bulunan her pilot oy verdiğinde ya da bir kart oyların yarısından fazlasını aldığında daha erken biter

Halkada ne kadar çok pilot varsa bölge o kadar hızlı tutulur. Bir bölgeyi tutmak ne kadar sürer:

| Halkadaki pilotlar | Bölgeyi tutma süresi |
| :--- | ---: |
| 1 | 30 sn |
| 2 | 20 sn |
| 3 | 15 sn |
| 4 | 12 sn |
| 5 veya daha fazla | 10 sn |

<!-- dungeons-zones:end -->

### Boosterlar {#boosters}

Aşama 2 ve 3'te grup, zindanın uzaylılarını yok ederek booster kazanır. Her onda birlerinde bir booster düşer: uzaylıların onda biri yok edildiğinde, sonra onda ikisi, ve böyle hepsine kadar, toplam on düşüş. Zindanın yapıldığı her uzaylı sayılır, kim yok ederse etsin (bu, Klan zindanı penceresindeki yok edilen uzaylı sayısıdır); ganimet bölgelerinin dalgaları ve Savaş Lordu'nun çağırdığı uzaylılar sayılmaz, bu yüzden bir bölge booster getirmez. Her düşüşte her pilot, oyunun beşten rastgele çektiği üç booster arasından kendisi için geçici bir booster seçmek üzere yarım dakikalık bir pencere alır: **Hasar** (lazerlerin daha sert vurur), **Gövde** (geminin daha çok gövde taşır), **Kalkan** (kalkanın daha çok dayanır), **Hız** (geminin daha hızlı uçar) ve **Kalkan dolumu** (kalkanın daha hızlı dolar). Seçmek için bir karta bas. Zamanında cevap vermezsen oyun senin yerine Gövde seçer; Gövde üçünün arasında değilse ilkini seçer. Bir seçim aşama 3'te %3, aşama 2'de %1,5 değerindedir, bu yüzden on seçim, hangi türler olursa olsun, aşama 3'te en çok yüzde otuza, aşama 2'de yüzde on beşe kadar birikir. Aşama 1'de booster yoktur. Üç booster, ödül oylamasındaki gibi ayrı küçük bir pencerenin satırlarıdır: her düşüşte ekranın sağ tarafında kendiliğinden açılır ve yarım dakika onun geri sayımıdır. Türün ne yaptığını ve ondan şimdiden ne kadar sahip olduğunu okumak için bir satırın üzerine gel. Pencereyi sürükle, kırmızı ışıkla kapat ya da Klan zindanı penceresindeki **Seç** düğmesiyle yeniden aç.

Onuncu düşüş son uzaylıyla gelir. Savaş Lordu ile savaşmadan önce her uzaylıyı yok eden grup on düşüşün hepsini alır; Savaş Lordu'nun odasını açıp yoluna devam eden grup, o ana kadar yok ettiği uzaylıların düşüşlerini alır ve geriye kalan uzaylılar kalır, yine de yok edilebilir. Savaş Lordu ile savaş başladıktan sonra artık hiç booster düşmez.

Bir booster, zindan tamamlanana kadar sürer. Zindandan ayrılırsan ya da yok edilirsen boosterlarını kaybedersin ve yeniden uçup girdiğinde onları geri alırsın. Klan zindanı penceresinin altındaki bir etiket sahip olduklarını listeler.

### Kartlar {#the-cards}

Kartlar, aşağıdaki havuzdan teker teker çekilir. Şans, bir kartın tek bir çekilişteki şansıdır. Her kart ödeme alan her pilota gider, ekipman kartları da: çok kopyalı bir kart her birine o kadar kopya verir, ekipman kartı ise her birine kendisi için dövülmüş kendi parçasını verir. Ödeme almayan bir pilot kart da almaz ve başarısız olan bir zindanda açılan bölge hiçbir şey ödemez.

<!-- dungeons-cards:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Kart | Aşama 1 | Aşama 2 | Aşama 3 | Yozlaşmış Zindan | Şans | Kime gider |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Thulium | 4.000 | 6.000 | 10.000 | 10.000 | %23,9 | Ödeme alan her pilot |
| Velkonite Reinforced Plate | 10 | 15 | 25 | 25 | %13,65 | Ödeme alan her pilot |
| Velkonite | 200 | 300 | 500 | 500 | %13,65 | Ödeme alan her pilot |
| Orvium | 200 | 300 | 500 | 500 | %13,65 | Ödeme alan her pilot |
| Ultra Core | 5.000 | 7.500 | 12.500 | 12.500 | %11,4 | Ödeme alan her pilot |
| Experimental Fusion Core | 3.000 | 4.500 | 7.500 | 7.500 | %9,1 | Ödeme alan her pilot |
| Dark Matter | 10 | 16 | 24 | 24 | %9,1 | Ödeme alan her pilot |
| Dark Matter Plate | 4 | 6 | 8 | 8 | %4,55 | Ödeme alan her pilot |
| Starfire-III | – | – | 1 | 1 | %0,07 | Ödeme alan her pilot |
| Helios Beam | – | – | 1 | 1 | %0,07 | Ödeme alan her pilot |
| Engine III | – | – | 1 | 1 | %0,07 | Ödeme alan her pilot |
| Adaptive Core III | – | – | 1 | 1 | %0,07 | Ödeme alan her pilot |
| Heavy Shield Core | – | – | 1 | 1 | %0,07 | Ödeme alan her pilot |
| Momentum Thruster IV | – | – | 1 | 1 | %0,07 | Ödeme alan her pilot |
| Impulse Thruster IV | – | – | 1 | 1 | %0,07 | Ödeme alan her pilot |
| Hull Plating II | – | – | 1 | 1 | %0,07 | Ödeme alan her pilot |
| Hull Plating III | – | – | 1 | 1 | %0,07 | Ödeme alan her pilot |
| Damage Amp IV | – | – | 1 | 1 | %0,07 | Ödeme alan her pilot |
| Crit Amp IV | – | – | 1 | 1 | %0,07 | Ödeme alan her pilot |
| Penetration Amp IV | – | – | 1 | 1 | %0,07 | Ödeme alan her pilot |
| Capacity Shield Cell IV | – | – | 1 | 1 | %0,08 | Ödeme alan her pilot |
| Absorption Shield Cell IV | – | – | 1 | 1 | %0,08 | Ödeme alan her pilot |

- **Ekipman**: Tek kopyalı kartlar ekipmandır: birlikte kartların %1 kadarı

<!-- dungeons-cards:end -->

Tek kopyalı kartlar **ekipmandır** ve yalnızca aşama 3 bir zindan bunları sunabilir. Bir ekipman parçası, ödeme alan her pilot için ödenirken dövülür: her biri Montaj'da yaptığın bir parçayla aynı şanslarla kendi [büyüleme kademesini](/wiki/06-Items/Overview.md#item-enchants) çeker; bu yüzden çoğu Standart çıkar ve Yücelmiş'ye kadar daha yüksek bir kademe, bonuslarıyla, nadir bir bulgudur. Her parça ayrıca [bütünlüğünü](/wiki/06-Items/Forge.md#integrity-and-fractures) de çeker, üretilen bir parçada olduğu gibi.

## Ödeme {#pay}

Savaş Lordu düştüğünde, hak eden her pilota tamamlanan tur için bir kez ödeme yapılır. Grubun seçtiği kartlar, aşamanın ödemesinin üstüne gelir. Dünya çarpanı yoktur: ödeme her dünyada aynıdır.

**Orvium Reinforced Plates** ile Demirhane'nin **Echo Shard** ve **Lattice Shard** eşyaları oylamadaki birer kart değildir. Aşamanın ödemesinin parçalarıdır ve ödeme alan her pilot onları tamamlama başına bir kez alır. **Heartshard** farklı ödenir: tablonun altındaki satır nasıl olduğunu söyler. Tamamlamanın ödediği eşyalar satılabilir değildir: onları [Açık Artırma'da satamazsın](/wiki/03-Mechanics/Auction.md#marketable-items).

<!-- dungeons-pay:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Aşama | Onur | Deneyim | Kredi | Thulium | x4 cephane | Orvium Reinforced Plates | Echo Shards | Lattice Shards | PvE sıralama puanı |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Aşama 1** | 25.000 | 600.000 | 5.000.000 | 8.000 | 4.000 | 5 | 24 | 10 | 850 |
| **Aşama 2** | 50.000 | 1.500.000 | 10.000.000 | 18.000 | 9.000 | 10 | 16 | 12 | 2.000 |
| **Aşama 3** | 100.000 | 2.400.000 | 17.500.000 | 30.000 | 15.000 | 15 | 16 | 14 | 3.400 |
| **Yozlaşmış Zindan** | 200.000 | 3.300.000 | 25.000.000 | 42.000 | 21.000 | 20 | 16 | 16 | 5.300 |

- **Heartshards**: Bir sezonda her aşamanın ilk ücretli tamamlanmasında 1; ayrıca her ücretli tamamlamada %5 ihtimalle bir tane daha.

<!-- dungeons-pay:end -->

### Kime ödeme yapılır {#who-is-paid}

Bu kurallar **tamamlama için** kime ödeme yapılacağını belirler. Bir tur, hiçbir şey ödemese bile sonuna kadar oynanır ve sonuç ekranı nedenini söyler. Bir aşama için zaten ödeme aldığın için giriş asla reddedilmez: tamamlamanın kendisi yalnızca hiçbir şey ödemez, hasar verdiğin uzaylılar ise yine de ödeme yapar ([uzaylıların ödemesi](#what-the-aliens-pay)). Uzaylılar aynı kuralları, savaştaki pay ve iki sınır hariç, yok ediş yok ediş okur.

<!-- dungeons-rules:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **Bir gün**: Bir aşama, bir pilota UTC gününde bir kez öder: Savaş Lordu'nun düştüğü gün
- **Bir hafta**: Bir pilot, UTC haftasında (Pazartesi–Pazar) en çok 14 aşama tamamlama için ödeme alır
- **İçeride**: Toplamda en az 2 dk
- **Savaşa katkı**: Şunlardan en az biri: Savaş Lordu'nun gövdesine ve kalkanına toplam %0,1 oranında hasar verdi; zindanın 10 uzaylısını yok etti; Savaş Lordu'yla savaş sırasında diğer pilotları 50.000 iyileştirdi

<!-- dungeons-rules:end -->

### Bir günün ve bir haftanın değeri {#what-a-day-and-a-week-are-worth}

Bir pilotun tamamlamalar için bir günde ve sınırların izin verdiği en iyi haftada alabileceği ödeme (uzaylıların ödemesi bunun üstüne gelir). Son sütun, ödemenin [PvE puanlarına](/wiki/03-Mechanics/Ranks.md#how-you-earn-pve-points) ne kattığını gösterir.

<!-- dungeons-totals:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Her pilota ödeme | Onur | Deneyim | Kredi | Thulium | x4 cephane | Orvium Reinforced Plates | Echo Shards | Lattice Shards | PvE sıralama puanı |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Bir gün, her aşama bir kez | 375.000 | 7.800.000 | 57.500.000 | 98.000 | 49.000 | 50 | 72 | 52 | 11.550 |
| En iyi hafta: 7 × Yozlaşmış Zindan ve 7 × Aşama 3 | 2.100.000 | 39.900.000 | 297.500.000 | 504.000 | 252.000 | 245 | 224 | 210 | 60.900 |

Ödemesi yapılan bir tamamlamanın deneyimi ve onuru PvE sıralama puanlarınıza sayılır: her 1.000 deneyim için bir puan, her 100 onur için de bir puan.

<!-- dungeons-totals:end -->

### Uzaylıların ödemesi {#what-the-aliens-pay}

Bir zindanın her uzaylısı düştüğünde ödeme yapar ve ganimet bırakır; örnek alındığı oyundaki uzaylı gibi: bir Dungeon Goombah bir [Goombah](/wiki/04-Aliens/Goombah.md) gibi, bir Dungeon Crystalys ve Twin'i bir [Crystalys](/wiki/04-Aliens/Crystalys.md) gibi, bir Dungeon Pirate ise Pirate Boss gibi ([Pirate sürüsü](/wiki/05-Swarms/Pirate-Swarm.md)). Bir uzaylının yok edilmesinin ödediği ve bıraktığı şey, orijinalinkinin **ikisinin gövde ve kalkanının birlikte oranıyla çarpılmış** halidir: orijinali kadar dayanıklı bir uzaylı orijinalin ödediğini öder, iki kat dayanıklı olan iki kat öder ve her eşyadan iki kat bırakır, böyle devam eder. [Uzaylılar](#the-aliens) başlığı altındaki her uzaylı türünün bölümü, oranı ve her aşamada bir yok edişin ödemesini verir.

- **Kime ödenir.** Uzaylıya zarar veren pilotlara, verdikleri hasara göre, sürülerin uzaylılarında olduğu gibi: uzaylıya yalnızca sıyırıp geçen bir pilot ya da grup hiçbir şey almaz, bir grup tek kişi gibi ödenir ve bir grubun içinde enkaza yakın olan ve yakın zamanda ateş etmiş üyeler ödenen miktarı seviyeye göre paylaşır. Uzaylıya hasar vermemiş bir pilot, ne kadar yakından uçmuş olursa olsun, onun için hiçbir şey almaz; hiçbir pilotun zarar vermediği bir uzaylı ise kimseye ödeme yapmaz. Ayrılan ya da yeterince uzun süre içeride kalmayan pilot uzaylılar için hiçbir şey almaz, payını diğerleri alır. Bugün aşama için zaten ödeme alan ya da haftanın tüm ödemeli tamamlamalarını kullanan pilot uzaylılar için de ödeme alır, orijinalin ödediği oranda (bkz. **Sınırlar**), ve bu, yukarıdaki kuralların ödeme yaptığı pilotlardan hiçbir şey almaz. Bir yok ediş savaştaki payı istemez: uzaylıya zarar vermek zaten paydır. Bir grubun en çok hasar veren üyesi yok edilmişse ya da haritada değilse, enkaza yakın olan ve yakın zamanda ateş etmiş üyeler ödemeyi onsuz paylaşır.
- **Ne ödenir.** Kredi, Thulium, deneyim ve onur, yok ediş başına bir kez. Ödeme, orijinalin Alpha'da ödediğidir ve her dünyada aynıdır: bir zindanın dünya çarpanı yoktur. Boosterların, formasyonun ve klanının bonusları herhangi bir yok edişte olduğu gibi geçerlidir; deneyim de tamamlamanın deneyimi gibi [PvE puanlarına](/wiki/03-Mechanics/Ranks.md#how-you-earn-pve-points) sayılır.
- **Ganimet.** Orijinalin şanslarıyla çekilir, yalnızca Echo Shard'ın şansı iki katıdır ve ikişer ikişer düşer, sonra her miktar oranla çarpılır (bir birimin kesri, bir tane daha alma şansıdır). Enkazın yerinde bir kutu olarak düşer; önce en çok hasar veren pilot ve klanı için, sonra haritadaki herkes için, ardından kaybolur. En çok hasar veren pilotun [grubunda](/wiki/03-Mechanics/Groups.md) [pay kazanan](/wiki/03-Mechanics/Cargo.md#personal-crates) ve onu alabilecek iki veya daha fazla pilot varsa, ganimet bunun yerine [kişisel kutulara](/wiki/03-Mechanics/Cargo.md#personal-crates) eşit bölünür, her birine bir tane; her kutu önce yalnızca kendi pilotunundur, sonra haritadaki herkesindir. Pay kazanmayan veya içeride yeterince uzun süre bulunmayan bir grup üyesi kutu almaz; yukarıdaki kurallara göre ödeme alan bir pilot da uzaylıya hasar verdiyse günlük veya haftalık sınırın tuttuğu pilot da almaz (bkz. **Sınırlar**). Diğer gruplar ve tek başına uçan pilotlar payları için ödeme alır ancak bu ganimetten kutu almaz. Harita aynı anda yalnızca belirli sayıda kutu tutar, bu yüzden ilerlerken topla; zindan kapandığında haritada kalanlar zindanla birlikte gider. Tamamlamanın eşyalarından farklı olarak bunlar bir uzaylının olağan ganimetidir: eşya satılabilirse [Açık Artırma'da satılabilir](/wiki/03-Mechanics/Auction.md#marketable-items).
- **Ödeme yapmayanlar.** Savaş Lordu yok ediş için ödeme yapmaz, yalnızca tamamlama için yapar. Çağırdığı Goombah'lar hiçbir şey ödemez, çünkü çağrı, savaş sürdüğü sürece geri gelir. Yine de diğer Dungeon Goombah’lar gibi [görevler](/wiki/03-Mechanics/Quests.md#where-it-counts) için sayılırlar.
- **Oyunun bir yok edişi değil.** Zindandaki bir yok ediş başarımlara, yok etme sayaçlarına, sıfırlama puanlarına, bir yok edişin PvE puanlarına, dronlara ya da P.E.T.’lere sayılmaz. Görevlere yalnızca iki durumda sayılır ([Nerede sayılır](/wiki/03-Mechanics/Quests.md#where-it-counts)): Dungeon Goombah gibi zindanın kendi uzaylılarını isteyen bir adım için ve hiçbir sektör adlandırmayan bir öldürme adımı için; orada bir Dungeon Goombah bir Goombah olarak, bir Dungeon Crystalys ya da Twin’i ise bir Crystalys olarak sayılır.
- **Sınırlar.** Yukarıdaki günlük ve haftalık sınırlar **tamamlamayı** ve zindanın uzaylıları için kendi oranını tutar, ancak uzaylıların ödemesini tutmaz. Bugün aşama için zaten ödeme alan ya da haftanın tüm ödemeli tamamlamalarını kullanan bir pilot, zarar verdiği her uzaylı için yine de orijinalin ödediğini alır: gövde ve kalkan oranı olmadan (Twin ve sonraki aşamaların uzaylıları orijinallerinden daha dayanıklıdır, bu yüzden böyle bir pilota diğerlerinden daha az öderler), Echo Shard bonusu olmadan ve burada herkes için olduğu gibi dünya çarpanı olmadan. Payı, onun ve yukarıdaki kuralların ödeme yaptığı pilotların verdiği toplam hasardaki hissesidir: hasarın beşte biri, orijinalin ödemesinin beşte biridir ve her yerde olduğu gibi yirmide birin altındaki hisse hiçbir şeydir. Bu, payı değişmeyen diğer pilotların aldığının üstüne ödenir. Uzaylıya yalnızca böyle pilotlar zarar verdiyse, tüm ödemesini hasara göre paylaşırlar ve ganimeti buradaki her uzaylıda olduğu gibi bırakılır: en çok hasar veren pilotun kutusu ya da onun grubunda, [pay kazanan](/wiki/03-Mechanics/Cargo.md#personal-crates) her pilot için bir kişisel kutu; yukarıdaki kuralların ödeme yaptığı bir pilot da zarar verdiyse ganimet onundur, onlara yalnızca ödeme kalır. Tamamlanmayan bir zindan, yok edişlerini yukarıdaki gibi öder ve tamamlama için hiçbir şey ödemez.

## Klan bankasının ödülü {#clan-bank-reward}

Klan bir sezonda bir aşamayı ilk kez tamamladığında klan bankasına da ödeme yapılır; Thulium olarak değil, kredi olarak. Klanın yeterince eski olması ve o turun yeterince pilotuna ödeme yapılması gerekir. Banka, bir sezonda her aşama için bir kez ödeme alır.

<!-- dungeons-clan:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Aşama | Klan bankası için kredi |
| :--- | ---: |
| **Aşama 1** | 10.000.000 |
| **Aşama 2** | 20.000.000 |
| **Aşama 3** | 30.000.000 |
| **Yozlaşmış Zindan** | 40.000.000 |

- **Klanın yaşı**: En az 3 gün
- **Ödeme alan pilotlar**: Zindanda en az 3

<!-- dungeons-clan:end -->

## İpuçları {#tips}

- Bir bölgeyi tutmaya çalışmadan önce dalgasını temizle ve uzaylılar içeri girerse halkanın içinde savaş.
- Tüm grubu bir bölgeye getir: halkada ne kadar çok pilot varsa bölge o kadar hızlı tutulur.
- Labirentte Crystalys’leri ve Twin’lerini ara ve her ganimet bölgesini ele geçir: Savaş Lordu'nun kapısı, onların dörtte üçü ölüp her bölge ele geçirilince açılır, ondan önce değil. Diğer uzaylılar bekleyebilir ya da onlar da yok edilebilir.
- Duvarları kullan: lazerler onları geçmez, Savaş Lordu'nun aurasının kırmızı halkaları onlarda durur ve bir duvar Savaş Lordu'nun roketlerini de durdurur.
- Roket yağmuru için bir EMP Charge sakla.
- Savaş Lordu Goombah'larını çağırdığında önce onları yok et: onlar gidene kadar ona zarar verilemez. Kaos Bölgesi'nde ateş etmeden önce halkadan çık.
- Klan zindanı penceresindeki saate bak. Süre dolduğunda zindan başarısız olur ve tamamlama hiçbir şey ödemez.
