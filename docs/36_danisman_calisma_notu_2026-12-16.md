# Pozitif Enerji Bölgeleri: Kavram, Sınır, Kriterler ve Araştırma Soruları

**Danışman görüşmesi için çalışma notu** · Abdurrahim Arif Aşıroğlu · İTÜ Geomatik Mühendisliği · 16 Aralık 2026

## 1. Positive Energy Districts (PED)'in temel vasfı ve kapsamı nedir? Dünyadaki PED projeleri ve ortak yönleri nelerdir?

En temel tanımla Pozitif Enerji Bölgeleri, Avrupa Stratejik Enerji Teknolojileri Planı (SET Plan Action 3.2) ve JPI Urban Europe çerçevesinde tanımlanan; yıllık enerji dengesi pozitif olan ve net sıfır karbon emisyonu hedefleyen, enerji verimli ve esnek kentsel alanlardır. SET Plan 3.2'nin hedefi 2025'e kadar Avrupa'da 100 PED'in planlanması ve hayata geçirilmesiydi (European Commission, 2018). Güncel DUT PED Framework 3.0 da aynı çekirdek tanımı korumaktadır (DUT, 2025).

Ancak bir bölgenin PED vasfı kazanması yalnızca çatılara güneş paneli yerleştirmekle mümkün olmaz. Smart Cities Marketplace PED Fact sheet'i bu dönüşümü dört bileşenle tarif eder: enerji verimliliği (bina kabuğu iyileştirmeleriyle talebin düşürülmesi), yerel yenilenebilir üretim, enerji esnekliği (depolama ve akıllı şebeke ile üretim–tüketim zaman farkının dengelenmesi) ve dördüncü bileşen olarak e-mobilite şarj altyapısı (Smart Cities Marketplace, 2021). Fact sheet bunları sıralı adımlar olarak vermez. "Önce verimlilik, sonra üretim, sonra esneklik" sırası ise IEA EBC Annex 83'ün tasarım ilkesinden gelir (Hedman vd., 2021).

Kapsam açısından PED için tanımlanmış bir asgari bina sayısı yoktur. Ancak PED'in bir alt ölçeği olan Pozitif Enerji Bloğu (PEB) için, yıllık olarak tükettiğinden fazla birincil enerji üreten, en az üç bağlantılı ve karma kullanımlı binadan oluşan bir tanım mevcuttur (+CityxChange).

Dünyadaki PED projelerinin ortak yönlerine bakıldığında projelerin büyük çoğunluğu Avrupa'dadır. JPI UE PED Booklet'ında en çok proje Norveç, İtalya, Finlandiya, İsveç ve Hollanda'dadır (Gollner vd., 2020; Bossi vd., 2020). Güncel PED veri tabanında da (Civiero vd., 2024) kayıtların tamamı Türkiye dahil 24 Avrupa ülkesindedir (Kasım 2026'da indirilen 114 kayıt).

## 2. PED bölgelerinin sınırlarını tanımlamak zordur, bu sorun nasıl çözülür?

Literatürde üç tür sınır tanımlanır (PED-EU-NET D1.2):

- **Coğrafi sınır:** Bölgedeki bina, saha ve altyapının fiziksel sınırıdır. Bitişik olmayan parçalardan da oluşabilir.
- **İşlevsel sınır:** PED'e hizmet eden şebekelerdir; örneğin bir trafo merkezinin arkasındaki elektrik şebekesi ya da bölgesel ısıtma sistemi.
- **Sanal sınır:** Sözleşmeye dayalı sınırdır. Bölge sakinlerine ait olup coğrafi sınırın dışında kalan üretim tesislerini kapsar.

Fiziksel alanın kısıtlı olduğu yoğun kent merkezlerinde, bölge dışındaki yenilenebilir santrallerle sanal mahsuplaşmaya izin veren bu esnek sınır yaklaşımı benimsenir. Smart Cities Marketplace de sınırların geçici ve bir ölçüde belirsiz olduğunu vurgular. Bossi vd. (2020) de PED'lerin coğrafi ve sanal sınırlarını belirleme kılavuzlarının hâlâ tartışıldığını belirtir.

Sınırı mekânsal olarak belirlemeye yönelik az sayıdaki çalışmadan biri Alpagut vd. (2021)'dir: MAKING-CITY projesi kapsamında altı Avrupa kentinde, CBS tabanlı çok ölçütlü bir analizle yıllık enerji dengesi pozitif olabilecek alanları ve PED sınırlarını belirlemiştir. Bu yöntem ekonomik, sosyal, yasal, çevresel ve teknik ölçütleri kente özgü verilerle birleştirir; açık ve küresel veriyle, kentler arası karşılaştırılabilir bir sınır yöntemi henüz yoktur.

Esnek sınır kavramı, PED'lerin mekânsal sınırlarını belirleme sürecinde doğrudan bir optimizasyon yükü oluşturmaktadır. Enerji tüketimi (a) ve yenilenebilir enerji üretimi (b) mekânsal olarak değişken iki temel parametre olarak ele alındığında, kurgulanacak modelin amacı yıllık dengeyi (b ≥ a) koruyarak bölgeye dahil edilen tüketimi ya da nüfusu en büyük yapmaktır. Amaç yalnızca tüketimi en aza indirmek olarak kurulursa model tüketimi olmayan boş alanları (depo, otopark, boş arazi) seçer; bu yüzden denge bir kısıt, bölgenin bitişikliği de ek bir kısıt olarak tanımlanmalıdır. Ayrıca PED sınırlarının belirlenmesinde tek bir binanın yıllık enerji bilançosunun pozitif olması yeterli değildir; bu pozitif dengenin bölgesel ölçekte ve zamansal süreklilik içinde korunması gerekir.

Örneğin güneş enerjisinin temel üretim kaynağı olduğu bir senaryoda, yüksek güneşlenme kapasitesine sahip geniş ve gölgelenmesiz çatı yüzeylerinin varlığı tek başına yeterli olmayıp, bu üretimin talep profiliyle dengelenmesi şarttır. Akşam nüfusunun ve gece tüketiminin düşük olduğu kamu veya ticari iş binaları yüksek çatı alanlarıyla avantaj sağlasa da gündüz saatlerindeki anlık enerji tüketimleri bir konutun gün boyu harcadığı enerjinin üzerine çıkabilmektedir. Tersine, gündüz tüketimi düşük olan konut alanları akşam saatlerinde yoğun talep oluşturmaktadır.

Bu durum, PED tasarımını salt bir alan toplama işleminden çıkarıp gündüz ve gece yük profillerini birbirini tamamlayacak şekilde birleştiren bir mekânsal optimizasyon fonksiyonu olarak tanımlamayı zorunlu kılar. Fiziksel, demografik ve çevresel parametrelerin bu fonksiyona katılmasında Çok Kriterli Karar Destek Sistemlerinden (ÇKKDS) yararlanılabilir. Ancak ön analizlerimizde 31 ölçütlü bileşik bir skor, yalnızca enerji dengesinden anlamlı biçimde daha iyi ayrım yapmadı (AUC 0,84 ve 0,82). Bu nedenle optimizasyonun amacı fiziksel (denge ve saatlik eşleşme) tutulacak; ÇKKDS'nin rolü ve ağırlıkların kaynağı ayrı bir araştırma sorusu olarak sınanacaktır.

## 3. Dünyada PED ve benzeri projelerin mekânsal nesneler ve koşullarla ilişkisi nedir?

Bina ve yapı adasıyla doğrudan ilişkili olan PED kavramını araştırmak için mutlaka ilişkisini kurmamız gereken temel şey PED ve çevresel etmenlerdir. Dünyadaki PED tanımına uygun bölgelerin tümünü incelemek ve mekânla PED ilişkisini tanımlamak, aslında dünyadaki PED sayısı kadar f(x) fonksiyonu tanımlamak ve parametrelerini çözümlemek demektir.

Bu amaçla dünyanın tümünde açık olarak paylaşılan verilerle var olan PED projelerinin farklı yönleriyle incelenmesi ve elde edilen bulguların sınırlarla eşleştirilmesi gerekmektedir. Ancak makine öğrenmesi ve benzeri yöntemlerle yalnızca bu gözlemi yaparak sonuçları değerlendirmek oldukça zor olacaktır. JPI UE Booklet'ındaki 61 vakanın yalnızca 29'u PED olarak sınıflandırılmıştır ve sınırları belli saha sayısı daha da azdır. Üstelik bu küme yalnızca pozitif örneklerden oluşur.

Bu nedenle iki yolu birlikte izlemeyi planlıyorum:

1. PED koşulunu sağlayıp PED olarak tanımlanmamış bölgeleri de sisteme dahil etmek. Bunun için her hücrede yıllık yerel yenilenebilir üretimin tüketime oranını açık veriden hesaplıyorum. JPI UE tanımına göre eşik 1'dir.
2. Enerji dengesini sağlayacak etkenleri toplayarak kriterleri belirlemek. Örneğin açık POI verilerinin içindeki bazı ilgi noktalarının enerji üretimine veya tüketimine doğrudan ya da dolaylı etkisi yoksa bu parametreler süreç dışında tutulabilir.

Parametre hesabı ve analiz küresel ölçekte H3 altıgeni ve yapı adası düzeyinde tartışılabilir.

### PED için KPI

PED-EU-NET'in önerdiği temel KPI'ları inceledim ve hangisinin açık veriden hücre düzeyinde hesaplanabileceğini değerlendirdim:

| Boyut | PED-EU-NET KPI'ları | Açık veriyle hesaplanabilir mi? |
|---|---|---|
| Enerji üretimi | Yenilenebilir ve yenilenemez, ısıl ve elektrik üretimi; yerinde ve yer dışı üretim; PED içinde kullanılan yenilenebilir payı | Kısmen: çatı FV potansiyeli (PVGIS + bina verisi) |
| Enerji dengesi | İthal ve ihraç edilen enerji ve yenilenebilir enerji | Tahmini: üretim ve tüketim tahminlerinin farkı |
| Enerji verimliliği | Toplam birincil enerji talebi, yıllık tasarruf | Kısmen: bina yaşı ve hacmi üzerinden talep tahmini |
| Aktif yönetim | Bina yönetim sistemleri, akıllı sayaç oranı, pik yük azaltımı | Hayır |
| Esneklik | Esneklik endeksi, kurulu depolama kapasitesi | Hayır; yalnızca saatlik eşleşme üzerinden dolaylı olarak |
| Sera gazı | CO₂ ve diğer emisyonlar ile azaltımları | Dolaylı: ülke emisyon faktörleriyle |
| Katılım | Topluluğun katılımı, enerji vatandaşlığı | Hayır |

Bu yüzden tezin odak noktası ilk üç boyut olacak. Diğerlerini açık veriye dayalı bir çerçevenin sınırlılığı olarak yazmayı düşünüyorum.

## 4. Sony CSL ne yapmış, nasıl yapmış? PED'e nasıl uyarlanır?

Küresel ölçekte atlas niteliğinde, 15 dakikalık şehirler için yapılan yöntemin PED projelerine uyarlanabileceğini düşünüyorum. Bu nedenle Nature Cities makalesini (Bruno vd., 2024) ve Opportunity Atlas sayfasındaki yöntem notlarını inceledim. Her seçim için neyi seçtiklerini, bunu neye dayandırdıklarını ve bizdeki karşılığını çıkardım.

**Özet:** Hiçbir kriter veriden öğrenilmemiş ya da uzman anketiyle ağırlıklandırılmamış. Her biri şu beş yoldan birinden geliyor:

| Yol | Örnek |
|---|---|
| 1. Kavramın kendisinden | 15 dakika eşiği, hizmet sepeti, F15 |
| 2. Literatürdeki bilinen bir ölçüden | "Dual access" erişim ölçüsü, Gini |
| 3. Kurumsal standart veri ve tanımlardan | OECD/GHSL kent sınırı, WorldPop, OSM, OSRM, H3 |
| 4. Açıkça "keyfi" diye kabul edilen seçimlerden | 9 kategori, en yakın 20 nokta, eşit ağırlık |
| 5. Göreli eşiklerden | Kentin kendi medyanı |

### Tek tek: ne seçmişler, neye dayanarak

| Seçim | Nasıl bulunmuş | Yol |
|---|---|---|
| 15 dakika | Doğrudan Moreno vd. (2021)'nin 15 dakikalık şehir tanımından; veriden türetilmemiş | 1 |
| 9 hizmet kategorisi: açık hava, öğrenme, tedarik, yeme, hareket, kültür, fiziksel aktivite, hizmetler, sağlık | Kavramdaki "temel gündelik hizmetler sepeti"nden. Yazarlar kategorilerin keyfi olduğunu kendileri yazıyor | 1 + 4 |
| Her kategoride en yakın 20 noktaya ortalama süre | Gerekçesi yok. Yazarlar 20 yerine 2 alınsa bazı sonuçların değişebileceğini not ediyor | 4 |
| Kategorilerin basit ortalaması | Eşit ağırlık; sınırlılık olarak yazılmış | 4 |
| Yürüme ve bisiklet süresi | OSM yol ağında açık kaynak yönlendirme motoru OSRM | 3 |
| Altıgen hücre | Makalede 200 m kenarlı altıgenler; atlasta H3 çözünürlük 9. Ölçek gerekçelendirilmemiş | 3 |
| Kent sınırı | OECD-AB işlevsel kent alanının çekirdeği, yoksa GHSL kent merkezi. Sınırı kendileri çizmiyor | 3 |
| Nüfus | WorldPop, 100 m, BM tahminine göre düzeltilmiş | 3 |
| Nüfus ağırlığı, F15, Gini | Kentin çoğu insanın yaşadığı yerleri seyrek hücreler bastırmasın diye; standart eşitsizlik ölçüsü | 1 + 2 |
| Yeniden yerleştirme senaryosu, %90 hedefi | Normatif eşitlik ilkesi; %90 bir hedef olarak konmuş, "asgari" diye sunulmuyor | 1 |
| Atlas bölgeleri | Eşikler mutlak değil, kentin kendi medyanları. Kendileri de uyarıyor: bu, kentin kendi içindeki karışımı karşılaştırır, kentler arası düzeyi değil | 5 |

### Bizim için örnek: aynı beş yoldan PED kriterleri

| Yol | Sony CSL | PED'deki karşılığı |
|---|---|---|
| 1. Kavramdan | 15 dakika, sepet, F15 | JPI UE tanımı: yıllık yerel yenilenebilir üretim ≥ tüketim, yani eşik = 1. F15'in karşılığı dengede yaşayan nüfus payı (Caferağa'da yapı adası ölçeğinde %93, H3 r10'da %77) |
| 2. Literatürden | Dual access, Gini | PVGIS üretimi; çatı kullanım payı 0,26 (Gagnon vd., 2016); modül verimi 0,20 (Fraunhofer ISE); Gini |
| 3. Kurumsal standarttan | OECD/GHSL, WorldPop, OSM, OSRM, H3 r9 | GHSL kent merkezi; HRSL/WorldPop; Overture/OSM binaları; H3 r9 |
| 4. Açıkça keyfi | 9 kategori, 20 nokta, eşit ağırlık | Çatı payı, saha boyutu, kontrol eşikleri; sınırlılık olarak yazılır ve duyarlılık analiziyle sınanır |
| 5. Göreli eşik | Kent medyanı | Doğrulamamız zaten kent içi yüzdelik |
| Kapsam kuralı | İyi verisi olan kentler | İyi bina ve nüfus verisi olan kentler. İtalya (konut tüketim serisi yok) bu kurala takılır |

Caferağa sonucunun ölçeğe göre %93'ten %77'ye düşmesi, analiz biriminin de bir duyarlılık parametresi olarak ele alınması gerektiğini gösteriyor.

Literatür parametreleri için iki not:

- 0,26 NREL çalışmasında ABD'deki küçük binaların toplam çatı alanının uygun olan payıdır. İstanbul'a aktarırken bunu varsayım olarak yazacağım ve çatı güneş analizimizden yerel bir pay türeteceğim.
- 0,20 temkinli bir değerdir. Ticari silisyum modül verimi son on yılda yaklaşık %17'den %25'in hemen altına çıkmıştır (Fraunhofer ISE, 2026). Duyarlılık analizinde 0,18–0,23 aralığını deneyeceğim.

Sony CSL'den alacağımız asıl ders, kriterlerin "doğru" olması değil, nereden geldiğinin açıkça yazılmasıdır. Keyfi olanı keyfi diye söylüyorlar, aynı kuralı her kente uyguluyorlar ve veri kötüyse kenti dışarıda bırakıyorlar. Sony'de olmayan iki şeyi ise biz ekliyoruz: gerçek PED sahalarına karşı doğrulama ve sınır çizimi.

## 5. PED'e nasıl uygulanır?

Furkan'ın tezi (Terzi, 2025) benim yaklaşımıma çok yakın. Sony CSL'in hücrelerini ve erişim sürelerini referans alıyor, her hücre için iki düzeyli anahtar performans göstergeleri (APG) hesaplıyor, bunları Entropi Ağırlık Yöntemi ile birleştiriyor ve sekiz Avrupa kentinde eğittiği modelleri İstanbul'a uyguluyor. Aynı iskeleti PED'e şöyle taşıyabilirim:

| Adım | Furkan (15 dakikalık şehir) | PED karşılığı |
|---|---|---|
| Referans | Sony CSL'in her hücre için hesapladığı erişim süresi | Her hücre için açık veriden hesaplanan üretim/tüketim oranı + gerçek PED sahaları |
| Etiket | ≤ 15 dk → 1, değilse 0 | Oran ≥ 1 (JPI UE eşiği) |
| Birim | Sony CSL'in 200 m altıgeni | H3 r9 / r10 ve yapı adası |
| Göstergeler | 5 küme, 15 alt APG | Bina, enerji, iklim, arazi ve işlev katmanları |
| Ağırlık | Entropi Ağırlık Yöntemi, her kent için ayrı | Entropi, veri tabanlı ve uzman ağırlıkları karşılaştırılır |
| Model | RF, XGBoost, LightGBM, CatBoost, MLP + lojistik regresyonla yığınlama | Açık |
| Doğrulama | Sony CSL haritasıyla karşılaştırma | Gerçek PED sahalarının kent içi yüzdeliği ve sınır örtüşmesi |

Furkan'ın tezinden üç ders çıkardım:

1. **Etiketle model girdisini ayrı tutmalıyım.** Furkan'da etiket OSM POI'lerine erişim süresinden geliyor; yakınlık kümesinde her kentte en ağır gösterge de 15 dakika içindeki POI sayısı (Terzi, 2025, Çizelge 4.2). İkisi aynı veriden geldiği için başarının bir kısmı kendiliğinden yüksek çıkıyor. PED'de etiket çatı alanı × PVGIS'ten geliyorsa çatı alanını modele girdi olarak vermemeliyim.
2. **Entropi ağırlığı önemi değil dağılımı ölçer.** Kent başına ayrı uygulandığında aynı gösterge kentten kente farklı anlam taşıyor. Furkan'ın sonuçlarında bina yoğunluğunun ağırlığı İstanbul'da 0, tek göstergeli topoğrafyanınki ise her kentte 1 çıkıyor. Bu yüzden ağırlığın nereden geldiğini ayrı bir araştırma sorusu yaptım.
3. **Doğrulama bağımsız bir veriye dayanmalı.** İki model ayrıştığında hangisinin doğru olduğunu söyleyebilmek için gerçek PED sahalarını ve İstanbul'da çatı güneş analizimizi kullanacağım.

### Gruptaki PED çalışmaları

Grupta PED üzerine yapılmış çalışmalar da var ve tezimi bunlarla ilişkilendirmem gerekiyor:

- **Demirel vd. (2025), Open Research Europe:** PED karar süreçleri için güneş potansiyelinin mekânsal-zamansal analizine odaklanan 3B CBS tabanlı bir çerçeve öneriyor. Benim tezim bu analizi kent ve kentler arası ölçeğe taşıyıp gerçek PED sahalarıyla doğrulama adımını ekleyebilir.
- **Koçyiğit vd. (2026), ISPRS Archives:** PED'lerin planlanmasında CBS'nin rolünü inceliyor. Literatür bölümünde çıkış noktası olarak kullanabilirim.
- **Koçyiğit vd. (2025), AESOP:** CBS ile PED tanımlamaya yönelik bir poster çalışması.

Ayşenur'un çalışmasıyla iş bölümünü sizinle konuşmak isterim. Benim önerim, bu tezin kentler arası tarama ve sınır çizimine, onun çalışmasının ise saha ölçeğinde 3B analize odaklanması.

## 6. Kullanılabilecek açık veriler

PED analizinde kullanabileceğim açık verileri katmanlara göre derledim ve lisanslarını kontrol ettim. Bu kontrol sırasında Google Open Buildings 2.5D'nin Avrupa'yı ve Türkiye'yi kapsamadığını gördüm ve onu listeden çıkardım. GEM deprem verisi yalnızca ticari olmayan kullanıma açık; Avrupa için CC BY 4.0 lisanslı ESHM20 alternatif olabilir.

✓ = kullanılıyor · ○ = aday · ✗ = çıkarıldı

| Katman | Veri | Ne verir | Çözünürlük | Lisans | Durum | Not |
|---|---|---|---|---|---|---|
| Bina | Overture Maps buildings | Taban, kısmen yükseklik/kat, sınıf (OSM + Microsoft + Esri + Google) | poligon | ODbL 1.0 | ✓ | |
| Bina | OpenStreetMap binaları | Taban ve etiketler | poligon | ODbL 1.0 | ✓ | |
| Bina | JRC GHS-BUILT-S / -V / -H | Yapılı yüzey, hacim, ortalama yükseklik; konut dışı pay; 1975–2030 dönemleri | ~90 m (WGS84) / 100 m | CC BY 4.0 | ✓ | |
| Bina | Microsoft Global ML Building Footprints | ML ile bina tabanı | poligon | ODbL | ○ | Overture zaten içeriyor |
| Bina | TUM GlobalBuildingAtlas | 2,75 milyar bina, 2,68 milyarı LoD1 | 3 m | Makale CC BY 4.0; ODbL poligon sürümü var | ○ | Veri seti lisansı mediaTUM sayfasından teyit edilmeli |
| Bina | Google Open Buildings 2.5D | Bina varlığı ve yüksekliği | 4 m (etkin) | CC BY 4.0 / ODbL | ✗ | Yalnızca Afrika, Güney/Güneydoğu Asya, Latin Amerika |
| Nüfus | Meta HRSL | Nüfus; 60+, 0–5 yaş vb. | ~30 m | CC BY 4.0 | ✓ | Estonya veri seti mevcut; Võru'daki yerel boşluk ayrıca belgelenmeli |
| Nüfus | JRC GHS-POP | Nüfus, 1975–2030 | ~90 m | CC BY 4.0 | ✓ | |
| Nüfus | WorldPop | Nüfus, yaş-cinsiyet | 100 m | CC BY 4.0 | ○ | Sony CSL bunu kullanıyor |
| Enerji | EU JRC PVGIS 5.3 | Saatlik FV üretimi | nokta | AB yeniden kullanım | ✓ | |
| Enerji | UNdata | Ülke bazında konut ve hizmet sektörü elektrik tüketimi | ülke, yıllık | atıfla serbest | ✓ | İtalya konut serisi alınamadı |
| Enerji | Our World in Data (Ember, UN WPP) | Ülke nüfusu, kişi başı talep | ülke, yıllık | CC BY 4.0 | ✓ | |
| Enerji | Global Solar Atlas | Işınım; PVGIS çapraz kontrolü | 250 m | CC BY 4.0 | ○ | |
| Enerji | Chen vd. (2022) | Elektrik tüketimi haritası, 1992–2019 | 1 km | figshare; teyit gerekli | ○ | Gece ışığından türetilmiş |
| Enerji | Joshi vd. (2021) | Küresel çatı FV potansiyeli | — | veriye erişim teyit gerekli | ○ | |
| Enerji | Saatlik yük profilleri (konut ve hizmet) | Gündüz–gece talep eğrisi (alt soru 3 için gerekli) | bölge, saatlik | teyit gerekli | ○ | Aday: Hotmaps açık yük profilleri (AB); İstanbul için EPİAŞ profil katsayıları yalnız doğrulamada |
| İklim | ERA5 (Open-Meteo üzerinden) | Saatlik sıcaklık (ısıtma/soğutma talebi girdisi) | ~25 km | CC BY 4.0 | ✓ | |
| Uydu | Sentinel-2 L2A | NDVI, NDBI | 10 m | Copernicus açık | ✓ | |
| Uydu | Landsat 8/9 | Yüzey sıcaklığı | 30 m (ısıl 100 m) | kamu malı | ✓ | |
| Uydu | ESA WorldCover 2021 | Arazi örtüsü | 10 m | CC BY 4.0 | ✓ | |
| Uydu | Copernicus DEM GLO-30 | Yükseklik, eğim | 30 m | Copernicus DEM lisansı | ✓ | |
| Uydu | NASADEM | Yükseklik | 30 m | açık | ○ | Terzi (2025) bunu kullandı |
| Uydu | Google AlphaEarth Satellite Embedding | 64 boyutlu yıllık gömme vektörleri, 2017–2025 | 10 m | CC BY 4.0 | ○ | Atıf metni zorunlu |
| İşlev | Overture places | Mekânlar ve kategorileri | nokta | CDLA-Permissive-2.0 (kısmen Apache 2.0 / CC0) | ✓ | OSM verisi içermez |
| İşlev | OpenStreetMap POI | Mekânlar, dayanıklılık tesisleri | nokta | ODbL 1.0 | ✓ | |
| İşlev | Overture base: land_use, infrastructure | Arazi kullanımı; trafo, jeneratör, EV şarj, durak | poligon/nokta | ODbL 1.0 | ✓ | İkisi de "base" temasında |
| İşlev | Wikidata / Wikimedia Commons / Wikipedia | Önemli yerler, fotoğraflar, metinler | — | CC0 / CC BY-SA | ✓ | |
| Ulaşım | Overture transportation, OSM yol ağı | Yol segmentleri, yürünebilir ağ; yapı adaları buradan üretiliyor | çizgi | ODbL 1.0 | ✓ | |
| Ulaşım | MobilityDatabase (GTFS) | Toplu taşıma tarifeleri | — | kaynağa göre | ○ | |
| Sınır | OSM idari sınırlar, Overture divisions | Mahalle–ülke sınırları | poligon | ODbL 1.0 | ✓ | |
| Sınır | Uber H3 | Altıgen ızgara | r9 / r10 | Apache 2.0 | ✓ | |
| Sınır | GHS Urban Centre, FUA, SMOD; OECD-AB FUA | Kent merkezi, işlevsel kent alanı, kentsel/kırsal | — | CC BY 4.0 / açık | ○ | Sony CSL'in kent sınırı |
| Risk | Kummu vd. (2018) | GSYH ve İGE, 1990–2015 | 5 yay dakikası | CC0 (Dryad) | ○ | |
| Risk | JRC GloFAS/CEMS | Taşkın tehlikesi (10–500 yıl) | — | kısıtsız | ○ | |
| Risk | GEM Global Seismic Hazard Map | Deprem tehlikesi (PGA, 475 yıl) | — | CC BY-NC-SA 4.0 | ○ | Avrupa için ESHM20 CC BY 4.0 ile açık |
| Risk | GDELT | Haber olayları ve tonu | — | açık (teyit) | ○ | |
| Referans | PED-EU-NET veri tabanı (Annex 83, JPI UE/DUT ile ortak; Civiero vd., 2024) | Saha sınıfı, aşama, sınır türü, alan, finansman | saha | açık erişim | ✓ | Kasım 2026'da 114 kayıt; indirme tarihi kaydedildi |
| Referans | JPI UE PED Booklet / Bossi vd. (2020) | 61 vaka: 29 PED, 32 Towards PED | saha | açık erişim | ✓ | |
| Referans | IEA EBC Annex 83 raporları | Öncü ve gösterim vakaları | saha | açık erişim | ✓ | |

Overture'da her temanın lisansı ayrıdır. OSM'den türetilen temalar ODbL, places ise CDLA-Permissive-2.0 altındadır ([Overture Places Guide](https://docs.overturemaps.org/guides/places); [Overture lisansları](https://overturemaps.org/?p=105)). Google Open Buildings kapsamı: [Earth Engine kataloğu](https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_Research_open-buildings-temporal_v1?hl=en). GEM lisansı: [GEM](https://www.globalquakemodel.org/product/global-seismic-hazard-map). AlphaEarth lisansı: [Google](https://developers.google.com/earth-engine/guides/aef_on_gcs_readme). GlobalBuildingAtlas: [ESSD, 2025](https://essd.copernicus.org/articles/17/6647/2025/).

### Yerel doğrulama verisi (açık değil, modele girdi olarak girmez)

| Veri | Ne verir | Çözünürlük | Erişim | Rol |
|---|---|---|---|---|
| İBB çatı ve cephe güneş analizi | ~1,38 milyon bina için bina düzeyinde ışınım | bina | kurum içi | PVGIS tabanlı tahminin İstanbul'daki doğrulama katmanı |

## 7. Araştırma soruları

Yukarıdaki incelemeler sonucunda ana araştırma sorumu şöyle belirledim:

> Açık verilerle PED koşulunu (yıllık ve zamansal enerji dengesi) yapı adası ve H3 ölçeğinde hesaplayan ve gerçek PED sahalarıyla doğrulanan, kentler arası aktarılabilir bir mekânsal çerçeve nasıl kurulur? Bu çerçeve İstanbul'da hangi alanları PED veya Pre-PED adayı olarak gösterir?

Bu soruyu beş alt soru üzerinden ele almayı planlıyorum:

1. **Kriterler:** PED dengesini belirleyen mekânsal parametreler nelerdir ve her biri hangi kaynaktan (kavram, literatür, kurumsal standart, keyfi seçim, göreli eşik) türetilir? Burada Sony CSL'in beş yol yaklaşımını uyguluyorum.
2. **Denge ve doğrulama:** Açık veriyle hesaplanan denge, bilinen PED sahalarını kendi kentleri içinde üst yüzdeliklere yerleştiriyor mu? Beklentim, gerçek PED sahalarının medyan yüzdeliğinin 50'nin anlamlı biçimde üzerinde çıkması. Bunu her sahayı kendi kentinden rastgele seçilen yerleşik alanlarla karşılaştırarak sınıyorum.
   - **Ön bulgu:** PED-DB, Booklet ve Annex 83'ten açık kurallarla seçilen 23 sahalık çekirdek doğrulama kümesinde (12 ülke), değerlendirilebilen 21 sahanın 19'u kendi kentinin medyanının üstünde çıktı. AUC 0,81 (%95 aralık 0,70–0,90), işaret testi p = 0,0001. Her saha kendi kentinden 30 rastgele yerleşik kontrolle karşılaştırıldı. İki saha değerlendirilemedi: Võru (nüfus verisinde yerel boşluk) ve Stor-Elvdal (kırsal, kontrol alanı yok).
3. **Zamansal tamamlayıcılık:** Yıllık denge yerine saatlik eşleşme kullanıldığında, yani gündüz ticari ve gece konut yükleri birleştirildiğinde aday alanlar nasıl değişir? Beklentim, karma kullanımlı alanların saatlik eşleşmede daha iyi sonuç vermesi. Bu soru 2. bölümdeki gündüz–gece yük profili tartışmasından geliyor ve Furkan'ın tezinde bunun bir karşılığı yok. Bu soru için konut ve hizmet sektörüne ait saatlik yük profilleri gerekiyor (6. bölüm).
4. **Sınır:** Esnek sınır, ÇKKDS ağırlıklı bir hücre birleştirme optimizasyonu olarak çözüldüğünde önerilen sınırlar gerçek PED sınırlarıyla ne kadar örtüşür? Ağırlığın kaynağı (entropi, veri tabanlı, uzman) sonucu ne kadar değiştirir? Örtüşmeyi IoU ile ölçeceğim. Hiçbir kaynakta PED sınır geometrisi bulunmadığından, referans sınırları proje belgelerinden sayısallaştıracağım; ilk aday alanı bilinen 19 çekirdek sahadır.
5. **İstanbul'a aktarım:** Avrupa'da kalibre edilen çerçeve İstanbul'da tutarlı mı? PVGIS ve açık bina verisiyle yaptığım üretim tahminini, İstanbul'daki yaklaşık 1,38 milyon binalık çatı güneş analizimizle hücre düzeyinde karşılaştıracağım. Kadıköy'ü ayrıntılı örnek alan olarak kullanmayı düşünüyorum.

Beş alt sorunun tamamının bir yüksek lisans tezi kapsamında ele alınıp alınamayacağını ve önceliklendirmeyi sizinle konuşmak isterim.

## Kaynaklar

- +CityxChange. How to PED – CityxChange Cookbook. Zenodo. [Zenodo](https://zenodo.org/records/8372848)
- Alpagut, B., Lopez Romo, A., Hernández, P., Tabanoğlu, O., Hermoso Martinez, N. (2021). A GIS-Based Multicriteria Assessment for Identification of Positive Energy Districts Boundary in Cities. Energies, 14(22), 7517. [DOI](https://doi.org/10.3390/en14227517)
- Bossi, S., Gollner, C., Theierling, S. (2020). Towards 100 Positive Energy Districts in Europe: Preliminary Data Analysis of 61 European Cases. Energies, 13(22), 6083. [PDF](https://jpi-urbaneurope.eu/wp-content/uploads/2020/12/energies-13-06083.pdf)
- Bruno, M., Monteiro Melo, H. P., Campanelli, B., Loreto, V. (2024). A universal framework for inclusive 15-minute cities. Nature Cities, 1(10), 633–641. [arXiv](https://arxiv.org/html/2408.03794v1)
- Civiero, P. vd. (2024). Operational Insights and Future Potential of the Database for Positive Energy Districts. Energies, 17(4), 899. [MDPI](https://mdpi.com/1996-1073/17/4/899)
- COST Action CA19126 PED-EU-NET. D1.2 Report on PED Definitions, Characteristics and Key Performance Indicators. [PDF](https://peddatabase.dutpartnership.eu/wp-content/uploads/2025/05/D1.2_PED-Definition-and-KPIs-min.pdf)
- Demirel, H., Koçyiğit, A., Alpagut, B., Muhcu, D. (2025). Evaluating the solar energy potential for Positive Energy Districts (PED) through advanced 3D GIS analysis. Open Research Europe, 5, 81. [İTÜ](https://research.itu.edu.tr/en/publications/evaluating-the-solar-energy-potential-for-positive-energy-distric/)
- DUT Partnership (2025). PED Framework 3.0. [PDF](https://ufukavrupa.org.tr/sites/default/files/2025-10/PED%20Framework%203.0.pdf)
- European Commission (2018). SET-Plan Action 3.2 Implementation Plan. [PDF](https://jpi-urbaneurope.eu/wp-content/uploads/2018/09/setplan_smartcities_implementationplan.pdf)
- Fraunhofer ISE (2026). Photovoltaics Report. [Fraunhofer ISE](https://ise.fraunhofer.de/en/publications/studies/photovoltaics-report.html)
- Gagnon, P. vd. (2016). Rooftop Solar Photovoltaic Technical Potential in the United States: A Detailed Assessment. NREL/TP-6A20-65298. [NREL](https://research-hub.nrel.gov/en/publications/rooftop-solar-photovoltaic-technical-potential-in-the-united-stat/)
- Gollner, C. vd. (2020). Europe towards Positive Energy Districts: A compilation of projects towards sustainable urbanization and the energy transition, First Update. JPI Urban Europe. [PDF](https://jpi-urbaneurope.eu/wp-content/uploads/2020/06/PED-Booklet-Update-Feb-2020_2.pdf)
- Hedman, Å. vd. (2021). IEA EBC Annex83 Positive Energy Districts. Buildings, 11(3), 130. [DOI](https://doi.org/10.3390/buildings11030130)
- Koçyiğit, A., Aksu, K., Terzi, A. F., Demirel, H. (2026). Investigating the Role of Geographic Information Systems in Advancing Positive Energy Districts. ISPRS Archives, XLVIII-4/W18-2025, 221–226. [ISPRS](https://isprs-archives.copernicus.org/articles/XLVIII-4-W18-2025/221/2026/)
- Koçyiğit, A., Terzi, A. F., Aksu, K., Demirel, H. (2025). Mapping Positive Energy: A GIS Approach to Defining Positive Energy Districts. AESOP 2025 Kongresi, İstanbul. [AESOP](https://congress.aesop-planning.eu/event/1/contributions/887)
- Smart Cities Marketplace (2021). Positive Energy Districts Fact sheet. [PDF](https://smart-cities-marketplace.ec.europa.eu/sites/default/files/2021-04/Fact%20sheet_%20Positive%20Energy%20Districts%202021%2004%2027%20%281%29.pdf)
- Terzi, A. F. (2025). Meta Öğrenme Modeliyle Şehirlerin 15 Dakikalık Şehir Kavramına Olan Uyumlarının Değerlendirilmesi: İstanbul Örneği. Yüksek lisans tezi, İTÜ Lisansüstü Eğitim Enstitüsü.
- Zhu, X. X. vd. (2025). GlobalBuildingAtlas. Earth System Science Data, 17, 6647–6668. [ESSD](https://essd.copernicus.org/articles/17/6647/2025/)

## Ek: İlk PED haritası denemesi — Kadıköy (ön sonuç)

Veriyi hücre hücre işleyen yapının ilk çıktısı. Her açık veri kaynağı tek bir katman olarak H3 çözünürlük 9 hücrelerine (~10,5 ha) aktarıldı ve aynı tabloda birleştirildi; enerji dengesi bu tablodan hesaplandı.

![Kadıköy, H3 r9: nüfus, bina tabanı ve enerji dengesi](../reports/hex_kadikoy_r9.png)

| | Değer |
|---|---|
| Hücre sayısı | 213 (H3 r9) |
| Nüfus (Meta HRSL) | 529.762 kişi |
| Üretim | Overture bina tabanı × 0,26 × 0,20 × PVGIS (1.310 kWh/kWp) |
| Talep | Nüfus × 889 kWh/kişi (UNSD konut elektriği, Türkiye, 2025) |
| Kadıköy'ün toplam dengesi | 0,79 |
| Dengesi 1'in üstünde olan hücre | 65 / 213 |
| Dengedeki hücrelerde yaşayan nüfus payı | %23,5 |

**Sınırlılıklar:** Talep yalnızca konut elektriğidir; konut dışı binaların tüketimi henüz yoktur (bu, ticari alanlarda dengeyi olduğundan yüksek gösterir). Çatı geometrisi ve gölgelenme hesaba katılmamıştır. HRSL nüfusunun resmî nüfusla farkı ayrıca kontrol edilecek; JRC GHS-POP ile karşılaştırmalı tekrar planlanmıştır.
