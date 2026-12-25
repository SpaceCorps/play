<!-- wiki-i18n source: 2fd2ae37d0a1a10c -->
<!-- wiki-i18n title: Modül bölmesi -->
# Modül bölmesi {#module-bay}

Her gemi tipinin bir **modül ızgarası** vardır. Hücrelerini gemi seviyesi açar, sen de içine **modül** takarsın. Modül, ızgarada durduğu sürece gemine bonus veren bir eşyadır. İstasyonda [Hangar](/wiki/03-Mechanics/Hangar.md)’ı aç ve **Modüller** görünümünü seç. Görünüm, sunucunda modül bölmesi varsa çıkar; uçuştaki Hangar penceresinde yoktur: modüller yanaşıkken değiştirilir.

<!-- wiki-search: modül; modüller; modül bölmesi; modül ızgarası; ızgara; hücre; hücreler; gemi seviyesi; gemi xp; mühür; grup mührü; klan mührü; oyun tarzı; plating bar; flux cell; heartshard -->

## Her gemi tipine bir ızgara {#one-grid-for-each-hull}

Dokuz gemi tipinin her birinin bir ızgarası vardır. Tasarımı ne olursa olsun bir tipin bütün gemileri onu paylaşır: Wraith RAPTOR Wraith ızgarasını, Protosaur Protos ızgarasını, her Miyuki seviyesi de Miyuki ızgarasını kullanır. Bir geminin iki yapılandırması aynı ızgarayı kullanır.

Izgara, ortasında birkaç açık hücreyle başlar. Gerisi kapalıdır; kayalara ise hiçbir şey sığmaz. Birkaç hücrede [mühür](#seals) vardır.

| Gemi tipi | Başlangıç hücreleri | En yüksek gemi seviyesi | Hepsinin toplam fiyatı | Kayalar | Grup mühürleri | Klan mühürleri |
| :--- | ---: | ---: | :--- | ---: | ---: | ---: |
| Protos | 4 | 11 | 81.000 Thulium | 1 | 1 | 0 |
| Kitefin | 4 | 22 | 198.000 Thulium, 6 Heartshard | 1 | 1 | 1 |
| Ostirion | 5 | 26 | 246.000 Thulium, 9 Heartshard | 2 | 1 | 1 |
| Nomad | 5 | 35 | 351.000 Thulium, 16 Heartshard | 3 | 2 | 2 |
| Paragon | 6 | 42 | 474.000 Thulium, 25 Heartshard | 4 | 2 | 2 |
| Storm | 6 | 38 | 408.000 Thulium, 18 Heartshard | 2 | 1 | 2 |
| Miyuki | 8 | 38 | 405.000 Thulium, 20 Heartshard | 4 | 2 | 2 |
| Ironclad | 8 | 50 | 579.000 Thulium, 28 Heartshard | 4 | 2 | 2 |
| Wraith | 8 | 42 | 498.000 Thulium, 28 Heartshard | 6 | 2 | 2 |

## Gemi seviyesi ve gemi XP’si {#ship-level}

Her gemi tipinin kendi **gemi seviyesi** vardır. **Gemi XP’si** ile yükselir: bir tipin gemisiyle uçarken XP aldığında o tip aynı miktarda gemi XP’si alır. Uzaylı avları, bitirilen zindanlar, [tek kişilik kapı](/wiki/03-Mechanics/Solo-Gates.md) ödülleri ve [Deep Void](/wiki/03-Mechanics/Deep-Void.md) içinde bir Fenerin ilk yakılışı sayılır. Görev ödülleri, sefer ve grup kasası gemi XP’si vermez.

## Hücre açmak {#opening-cells}

Her gemi seviyesi **bir** kapalı hücre açmana izin verir. Hangisi olacağını sen seçersin, ama hücre bir kenarıyla açık bir hücreye değmelidir. **Hücre aç** düğmesine bas, yanan bir hücre seç ve onayla. Açılan hücre açık kalır: kapatılamaz ve ücreti geri verilmez.

Bir hücre başlangıç hücrelerinden ne kadar uzaksa o kadar pahalıdır:

| Başlangıç hücrelerinden adım | Fiyat |
| ---: | :--- |
| 1 | 6.000 Thulium |
| 2 | 9.000 Thulium |
| 3 | 12.000 Thulium ve 1 Heartshard |
| 4 | 15.000 Thulium ve 1 Heartshard |
| 5 | 18.000 Thulium ve 1 Heartshard |
| 6 | 21.000 Thulium ve 1 Heartshard |

Heartshard, başka yerlerin yanında [zindanlardan](/wiki/03-Mechanics/Dungeons.md) ve [tek kişilik kapılardan](/wiki/03-Mechanics/Solo-Gates.md) gelir. Ödeyemiyorsan hiçbir şey alınmaz.

## Modül edinmek {#getting-modules}

Modül diğer teçhizat gibi yapılır:

1. [Araştırma Merkezi](/wiki/03-Mechanics/Research.md)’nde araştır.
2. Montaj’da üret. Credits, Thulium ve zaman ister, malzeme istemez.
3. İstersen [Demirhane](/wiki/06-Items/Forge.md)’de güçlendir. Dövülmüş bir modül en çok %15 daha değerlidir.

Modül bölmesinde bir modülün **Araştır**, **Üret** ve **Döv** düğmeleri seni oraya götürür. Modül hiç yıpranmaz. Yığılmaz, Açık Artırma’da satılamaz ve konteynerlerden düşmez.

## Modül takmak {#fitting-modules}

Boştaki modüllerin ızgaranın yanında listelenir.

- **Fareyle:** bir modülü ızgaraya sürükle ya da ona, sonra bir hücreye tıkla. **R** (varsayılan) veya sağ tık döndürür, **M** (varsayılan) aynalar, **Esc** bırakır. İki tuşu da **Ayarlar › Kontroller** altında değiştirebilirsin.
- **Parmakla:** bir modüle dokun, nerede duracağını görmek için bir hücreye dokun, yerleştirmek için yeniden dokun.

Modül yalnızca başka bir modülün kaplamadığı açık hücrelere sığar. Oyun duramayacağı yeri kırmızıyla gösterir. Takılı bir modüle tıklayınca **Taşı** veya **Çıkar** seçebilirsin.

Bir modül aynı anda tek bir ızgarada durur. Başka bir gemi tipinde kullanmak için önce çıkar. Elinde olan ve sığan kadar kopya takabilirsin, ama bir modülün kopyalarının toplamı +%20’yi aşınca her yeni kopya daha az sayılır ([Aynı modülden çok kopya](#many-copies) bölümüne bak). Nakliye Deposu’ndaki bir modül takılamaz. Hangar envanterinde, bir ızgarada duran modülün üzerinde ızgara işareti olur. Orada durduğu sürece atılamaz, Demirhane’de birleştirmede harcanamaz ve Nakliye Deposu’na konamaz.

## On dört modül {#the-fourteen-modules}

Dört tür modül vardır: **Gövde**, **Silah**, **İtici** ve **Röle**. Her modülün bir şekli vardır. Bonusu, hücre başına bonus çarpı hücre sayısı çarpı şeklin çarpanıdır. Zor şekilleri yerleştirmek daha güçtür ve çarpanları daha yüksektir.

| Modül | Tür | Şekil (hücre) | Şekil çarpanı | Hücre başına bonus |
| :--- | :--- | :--- | ---: | :--- |
| Plating Bar | Gövde | I (4) | 1,25 | +%2 azami gövde |
| Shield Block | Gövde | O (4) | 1,25 | +%2 kalkan kapasitesi |
| Absorber T | Gövde | T (4) | 1,4 | kalkanların kendi soğurmasına göre +%1 |
| Shield Pip | Gövde | Tekli (1) | 1,0 | +%2 kalkan kapasitesi |
| Focus Lens | Silah | L (4) | 1,35 | +%1,5 lazer hasarı |
| Crit Coil | Silah | S (4) | 1,5 | +%1 kritik vuruş şansı |
| Penetrator | Silah | Çizgi (3) | 1,15 | +%1,5 kalkan delme |
| Drive Line | İtici | Çizgi (3) | 1,15 | +%2 hız |
| Loop Engine | İtici | T (4) | 1,4 | -%2 yetenek bekleme süresi |
| Evasion Fin | İtici | Köşe (3) | 1,2 | +%0,8 sıyrılma |
| Flux Cell | Röle | O (4) | 1,25 | +8 azami Flux |
| Mender | Röle | S (4) | 1,5 | +%4 yapılan iyileştirme |
| Regen Coil | Röle | Domino (2) | 1,1 | saniyede +0,3 Flux |
| Aura Bar | Röle | I (4) | 1,25 | grubun 800 birim içindeki gemileri saniyede %0,25 kalkan yeniler |

Örneğin bir Plating Bar %2 x 4 x 1,25 = %10 azami gövde verir. Izgaranın yanındaki **Etkiler** listesi takılı her şeyi toplar.

**Aura Bar** bir grup modülüdür. Grubunun, geminin 800 birim içindeki her gemisi (seninki de dahil) her saniye kendi azami kalkanının bu payını yeniler, çatışmada da. Aynı gemideki Aura Bar'lar toplanır, ama farklı pilotların auraları toplanmaz: bir gemi erişim alanındaki yalnızca en güçlü aurayı alır, yani Aura Bar taşıyan on pilot bir gruba on aura değil, bir aura verir. Her ek Aura Bar yine de bir şey ekler, ama giderek daha az: saniyede ilk %2,5 tam sayılır, saniyede %2,5 ile %5 arasında kalanın %50'si sayılır, saniyede %5'in üzerinde kalanın %25'i sayılır. Dolu bir sıranın bonusu bundan önce hesaba katılır, yani dolu bir sıra hâlâ değerlidir. Aynısı Arena ve Ranked maçlarında da geçerlidir; takımında tek başına olan gemi de kendi aurasını alır.

## Aynı modülden çok kopya {#many-copies}

Bir modülün kopyaları **+%20**’ye kadar tam sayılır (kritik vuruş şansı ve sıyrılmada 20 puan). Bu, hücrelerden, şekil çarpanından, dolu sıralardan ve Demirhane’den sonra tüm kopyaların toplamıdır. +%20’nin üstünde her yeni kopya giderek daha az ekler ve toplam en çok **+%30** olur. Düşüşler de büyüklüklerine göre aynı şekilde sayılır: Loop Engine’in bekleme süresi düşüşü hiçbir zaman -%30’u geçmez.

Örneğin dört Plating Bar toplam +%40 azami gövde yapar ve geminin +%28,6 alır. Kaç tane takarsan tak, toplam hiçbir zaman +%30’u geçmez.

- Izgaranın yanındaki **Etkiler** listesi geminin gerçekten aldığı sayıyı gösterir. Bir satırın arkasındaki modülün kopyaları +%20’nin üstündeyse satır “(sınırlı)” ile biter.
- Farklı modüller yine toplanır. Kalkan kapasitesi iki modülün verdiği tek bonustur (Shield Block ve Shield Pip), bu yüzden birlikte neredeyse +%60’a ulaşabilirler.
- Flux Cell ve Regen Coil bir Flux miktarı verir, bu yüzden geminin kendi temeline göre sayılır: Flux Cell için 100 Flux artı gemi türünün bonusu (bir Wraith’te 125), Regen Coil için saniyede 2 Flux. Bu temelin +%20’sine kadar toplam tam sayılır ve toplam en çok temelin +%30’u olur; pilotunun özelliklerinin eklediği miktar bunun üstüne gelir. Bir Wraith’e takılan tek bir Flux Cell (+40 Flux) bile zaten +33,7 Flux olarak sayılır.
- Aura Bar kendine ait bir hız verir ve bu kural ona dokunmaz.

## Dolu sıralar {#full-rows}

Bir sıra, kayalar dışındaki her hücresi bir modülle kaplandığında **doludur**. Sıradaki kapalı bir mühür sıranın dolmasını engeller.

- Dolu bir sıra içindeki her modüle **+%10** verir.
- Dolu sıradaki bütün modüller aynı türdense bunun yerine **+%20** verir.
- İçinde kaya olan dolu bir sıra bunun yalnızca **yarısını** verir: **+%5**, ya da sıradaki bütün modüller aynı türdense **+%10**. Bir kaya da olsa birkaç kaya da olsa yarısı aynıdır.
- Birden çok dolu sırada duran modül bunların en iyisini bir kez alır.

Yukarıdaki Plating Bar, içinde kaya olmayan ve gövde modüllerinden oluşan dolu bir sırada %12 azami gövde verir. İçinde kaya olan dolu bir sırada %11 verir.

## Oyun tarzı {#play-style}

Izgara, gemindeki modül türlerine göre oyun tarzına ad verir. En çok hücreyi kaplayan tür sayılır. İkinci bir tür en az yarısı kadar hücre kaplıyorsa o da sayılır. Bu yalnızca bir addır, hiçbir sayıyı değiştirmez.

| Türler | Oyun tarzı |
| :--- | :--- |
| Gövde | Siper |
| Silah | Saldırgan |
| İtici | İzci |
| Röle | Sıhhiyeci |
| Gövde ve Silah | Öncü |
| Gövde ve İtici | Koçbaşı |
| Gövde ve Röle | Muhafız |
| Silah ve İtici | Yağmacı |
| Silah ve Röle | Batarya |
| İtici ve Röle | Can simidi |

## Mühürler {#seals}

Mühürlü bir hücre gemi seviyesiyle açılamaz. Mühür yalnızca onu kazanırken uçtuğun gemi tipi için açılır, yani her tip kendi turunu ister.

- **Grup mühürleri**, bir [zindanın](/03-Mechanics/Dungeons.md) 3. kademesini süre sınırı (165 dakika) içinde bitirip [bunun ödemesini aldığında](/03-Mechanics/Dungeons.md#who-is-paid) açılır. Sana ödeme yapmayan bir tamamlama, örneğin aynı UTC gününde ikinci bir 3. kademe, hiçbir şey açmaz. Mühürler, zindan turunda en uzun süre uçtuğun gemi tipi için açılır ve o gemi tipinin bütün grup mühürleri birlikte açılır.
- **Klan mühürleri**, bir [Clan Warden](/wiki/03-Mechanics/Clans.md#clan-wardens) yok edildiğinde ve hasarın en az %0,1 kadarını sen verdiğinde açılır. Gemi tipinin bütün klan mühürleri birlikte açılır.

Açılmış bir mühür hücresi diğer açık hücreler gibi kullanılır. Klanından ayrılsan da açık kalır.

## Sıfırlama {#the-wipe}

[Sıfırlama](/wiki/03-Mechanics/Wipe-Timeline.md) gemi XP’ni, açtığın hücreleri, mühürlerini ve ızgarada ya da envanterde duran bütün modülleri korur.
