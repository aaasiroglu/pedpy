# 05: Karar Günlüğü (ADR)

Her karar şu biçimde kaydedilir: **bağlam → karar → gerekçe → sonuçlar → durum**.
Durumlar: `Önerildi` · `Kabul` · `Reddedildi` · `Değiştirildi (K-xxx)`.

---

### K-001: Çekirdek kütüphane yalnızca numpy ve pandas'a bağımlı olacak
- **Bağlam:** Geliştirme ortamında PyPI'a erişim yok; `scipy`, `shapely` ve `pytest` kurulamıyor. Kullanıcı tarafında da az bağımlılık tekrarlanabilirliği artırıyor.
- **Karar:** `energy`, `weighting`, `mcdm`, `prescribe` ve `expansion` çekirdeği yalnızca numpy ve pandas kullanacak. BWM için küçük bir yerleşik LP çözücü yazılacak. Rank korelasyonları için `_stats` modülü yazılacak. `shapely`, `h3`, `requests`, `duckdb` ve `torch` **isteğe bağlı ek paketler** (`pedpy[geo]`, `pedpy[ml]`) olacak.
- **Sonuç:** scipy erişilebilir olduğunda çapraz kontrol testleri eklenecek.
- **Durum:** Önerildi

### K-002: Dokümantasyon ve planlama repo içinde `docs/` altında tutulacak
- **Bağlam:** Kullanıcı tüm adımların yazılı ve not alınarak ilerlemesini istedi.
- **Karar:** Markdown dosyaları + `references.bib`; sürüm kontrolü git ile.
- **Durum:** Kabul

### K-003: SSR, SCR ve PAR tanımları ve NaN politikası
- **Karar:**
  - SSR = ΣE_sc/ΣD (talep yoksa NaN)
  - SCR = ΣE_sc/ΣG (üretim yoksa NaN; T1)
  - PAR = tepe şebeke çekiş gücü / ortalama talep gücü (PV her saati karşılıyorsa 0)
- **Gerekçe:** Salom vd. (2014) ve Luthander vd. (2015) ile uyumlu, boyutsuz bir maliyet kriteri. "Tepe/ortalama" tanımı aynı yıllık talepteki iki adayı adil biçimde karşılaştırıyor (T2).
- **Açık nokta:** Alternatif olarak tepe çekişin tepe talebe oranı (∈ [0,1]) de düşünülebilir. Danışmanla netleştirilecek.
- **Durum:** Önerildi

### K-004: MARCOS'ta sıfır ve negatif değer politikası
- **Bağlam:** Maliyet kriterinde AI_j/x_ij, x = 0 için tanımsız (R2).
- **Seçenekler:**
  - (a) Her sütuna x + ε·aralık ötelemesi uygulamak (basit ama ötelemeye duyarlı)
  - (b) Maliyet kriterlerini önceden fayda kriterine çevirmek: x' = max − x + ε
  - (c) Tanımsızsa hata vermek, kullanıcı karar versin
- **Öneri:** Varsayılan (c). (a) ve (b) parametreyle seçilebilsin ve tezde duyarlılık olarak raporlansın.
- **Durum:** Önerildi

### K-005: MARCOS ≡ κ·WSM eşdeğerliği açıkça raporlanacak
- **Bağlam:** f(K_i) = κ·S_i (Xie & Zou, 2025). Bu repoda rastgele 12×6 matrisle sayısal olarak doğrulandı: `np.allclose` True; f(K⁻) aralığı 0, f(K⁺) aralığı ~1e-16.
- **Karar:**
  - README'deki T4 ("Smooth-MARCOS yakınsaması") yeniden tanımlanacak: T4' = özdeşlik testi + Stević 2020 örneğinin yeniden üretimi.
  - Smooth-MARCOS tezde katkı olarak sunulmayacak; yalnızca ideal değer yumuşatmasının etkin ağırlığa etkisi olarak tartışılacak.
  - Eşdeğerlik **XAI-1'in (kesin Shapley) dayanağı** olarak kullanılacak.
- **Durum:** Önerildi

### K-006: Geo-AI modülleri (FT-Transformer, MaskCLIP + FeatUp, nnPU) kapsam dışında
- **Bağlam:** Kapsam riski (R8). Her biri ayrı bir tez konusu büyüklüğünde. Etiketli veri ve GPU gerektiriyor.
- **Karar:** Gelecek çalışma olarak yazılacak. Yerine 🟩 Graf-2 (GNN ile yükseklik ve yaş tamamlama) ve bir GBM karşılaştırması yapılacak.
- **Durum:** Önerildi

### K-007: Paket dizin yapısı
- **Bağlam:** README ile mimari metni farklı dizinler öneriyor.
- **Karar:** README'deki işlevsel yapı korunacak (`ingest`, `energy`, `weighting`, `mcdm`, `expansion`, `prescribe`, `validation`). Üstüne `xai`, `graph` ve `nlp` alt paketleri ile `pipelines` eklenecek. `core/building.py` gibi ayrı veri sınıfları yerine `energy.records` kullanılacak (tek doğruluk kaynağı).
- **Durum:** Önerildi

### K-008: Entropi ağırlığı yön düzeltilmiş normalize veride hesaplanacak
- **Gerekçe:** R3; Zhu vd. (2020).
- **Durum:** Önerildi

### K-010: Danışman Hande Demirel
- **Kaynak:** Kullanıcının beyanı (2026-11-08). Tez, Demirel vd. (2025) ve Alpagut vd. (2021) hattının devamı olarak konumlanacak.
- **Durum:** Kabul

### K-011: Öncelik XAI ve graf; NLP Bonus katmana iniyor
- **Kaynak:** Kullanıcı kararı (2026-11-08).
- **Sonuç:** Graf-1 (sınır genişletme ve graf-XAI) ile XAI-2 (eylem uzayında karşı-olgusal yollar) Güçlü katmandan **Zorunlu** katmana çıkıyor. NLP-1 ve NLP-2 Bonus katmanda kalıyor. Yol haritası (04) güncellendi.
- **Durum:** Kabul

### K-012: Kaynaksız sabit kuralı
- **Karar:** Koddaki her sayısal varsayımın (katsayı, eşik, azalma mesafesi) ya bir kaynağı olacak ya da duyarlılık analizine girecek. Sabitler tek bir `assumptions` tablosunda, kaynak sütunuyla tutulacak.
- **Gerekçe:** 07, D5.
- **Durum:** Önerildi

### K-013: Paket adı değişmeli
- **Bağlam:** `pedpy` adı PyPI'da Jülich'in yaya dinamiği kütüphanesine ait (07, A1).
- **Seçenekler:** `pedscape`, `pedkit`, `posidistrict`, `plusdistrict`, `pedx` (müsaitlik kontrol edilecek). Repo adı `pedpy` olarak kalabilir; PyPI ve `import` adı değişir.
- **Durum:** Kabul (kullanıcı onayı 2026-11-08)

### K-014: Mutlak, fiziksel hedefe bağlı PEB Hazırlık İndeksi
- **Karar:** Ana çıktı, sabit referanslarla [0,1]'e eşlenen değer fonksiyonlarından oluşan, şehirler arası karşılaştırılabilir bir indeks olacak. Kümeye göreli ÇKKDS (MARCOS, TOPSIS, PROMETHEE) "şehir içi önceliklendirme" görünümü olarak kalacak.
- **Gerekçe:** 07, B1 (sıra tersinmesi; küresel karşılaştırılamazlık).
- **Durum:** Kabul (kullanıcı onayı 2026-11-08)

### K-015: Kriter seti iki eksende yeniden yapılanacak
- **Karar:** Enerji ekseni: G/D yıllık denge, SSR, şebeke stresi (yüzdelik). Dönüşüm ekseni: ısıl iyileştirme ihtiyacı, işlev karması, altyapı. C1 (kWh/m²) ana kriterden çıkarılıp tanısal göstergeye dönüşecek. C6 isteğe bağlı olacak.
- **Gerekçe:** 07, B2, C2, D3.
- **Durum:** Kabul (kullanıcı onayı 2026-11-08)

### K-016: Reçete kriter uzayında değil, eylem uzayında kurulacak
- **Karar:** Karar değişkenleri müdahale seviyeleri (PV m², batarya kWh, yalıtım, EV) olacak. Hedef fiziksel olacak (G/D ≥ 1, SSR ≥ s*). Her aday çözüm için saatlik simülasyon yeniden çalıştırılacak. K-005'teki "kesin knapsack çözücü" fikri bu kararla geçersiz kalıyor.
- **Gerekçe:** 07, E1.
- **Durum:** Kabul (kullanıcı onayı 2026-11-08)

### K-017: Mekânsal gecikme ve Smooth-MARCOS bırakılıyor
- **Gerekçe:** 07, B5 ve B6.
- **Durum:** Kabul (kullanıcı onayı 2026-11-08)

### K-018: Graf katkısı "toplamsal olmayan bölgeselleştirme" ve "Shapley ile graf-XAI" olarak çerçevelenecek
- **Karar:** Küme öz-yeterliliği işbirlikçi bir oyun olarak tanımlanacak. Her adanın Shapley katkısı kesin olarak hesaplanacak (küme ≤ 12 ada). Karşılaştırma yöntemleri: max-p, rastgele bitişik büyütme, küçük n için tam sayım.
- **Gerekçe:** 07, E3.
- **Durum:** Kabul (kullanıcı onayı 2026-11-08)

### K-019: Ana mekânsal birim H3 altıgenleri; yapı adası kaldırıldı
- **Kaynak:** Kullanıcı kararı (2026-11-08).
- **Gerekçe:** Yapı adası sınırları ülkeden ülkeye değişiyor ve keyfi. H3, küresel ölçekte tek tip 6 komşulu bir graf sağlıyor; bu da graf yöntemlerini ve çok çözünürlüklü (MAUP) analizi kolaylaştırıyor. PEB sınırı, altıgenlerin graf üzerinde kümelenmesiyle **ortaya çıkan** bir çıktı oluyor.
- **Bilinen sınırlılıklar:** Binalar ağırlık merkezine göre hücreye atanıyor; boş hücrelerin (park, deniz) bağlantısı ayrıca ele alınmalı; H3 komşuluğu elektrik şebekesi topolojisiyle aynı değil (sanal PEB çerçevesi).
- **Durum:** Kabul

### K-020: Türevlenebilirlik MARCOS'ta değil, fiziksel modelde
- **Karar:** Gradyan, müdahale → saatlik akışlar → göstergeler → mutlak indeks zinciri üzerinden alınıyor (JAX). Yumuşatma yalnızca aramada kullanılıyor; raporlanan her sonuç kesin modelle yeniden hesaplanıp denetleniyor. Sadakat, ρ > 0,999 yerine **kanıtlanabilir hata sınırıyla** gösteriliyor.
- **Gerekçe:** docs/08, bölüm 2.
- **Durum:** Kabul

### K-021: Ana veri kaynağı OSM ve diğer ücretsiz açık veriler; şebeke stresi CVaR ile ölçülüyor
- **Karar:** Binalar OSM'den (Overpass), ışınım PVGIS'ten alınıyor. İBB verisi doğrulama katmanı (G2) olarak kullanılıyor. Şebeke stresi, tek bir maksimum saat yerine en yüksek %1'lik saatlerin ortalamasıyla (CVaR_0.99) hesaplanıyor. Tepe rahatlaması = 1 − CVaR(I)/CVaR(D); keyfi bir referans değer gerektirmiyor.
- **Durum:** Kabul

### K-022: Bulut ortamı
- **Karar:** Yalnızca bu repo için kişisel `pedpy` ortamı oluşturuldu: PyPI erişimi açık; izin verilen sunucular `overpass-api.de` ve `re.jrc.ec.europa.eu`.
- **Durum:** Kabul

### K-023: Takvim
- **Karar:** 2 haftalık sprintler; Haziran 2027 başında tez teslimi, 2 makale ve 1 bildiri (`10_sprint_plani.md`).
- **Durum:** Kabul

### K-024: Danışman sunumu web tabanlı bir demo (MVP) olarak yapılacak
- **Kaynak:** Kullanıcı kararı (2026-11-08). Sunum daha sonraki bir oturumda hazırlanacak.
- **Biçim:** OSM altlık haritası üzerinde H3 hücre katmanı ve bilimsel bir arayüz: skorlar, sıra aralıkları, katkılar, PEB sınırı ve Shapley katkıları, bütçe–skor Pareto eğrisi. `docs/09_v0_sunum.md` içeriğin metin kaynağı olarak kalıyor.
- **Teknik öneri (henüz uygulanmadı):** pedx çıktılarını GeoJSON ve JSON olarak dışa aktaran bir `pedx.export` modülü ve sunucusuz bir statik web sayfası (Leaflet ile OSM karoları, H3 altıgenleri, grafikler). Böylece demo tekrarlanabilir olur ve paylaşılabilir bir bağlantıyla açılabilir.
- **Durum:** Kabul (uygulama sonraya)

### K-025: Girdiler yalnızca küresel ölçekte açık veriden alınacak
- **Kaynak:** Kullanıcı kuralları (2026-11-08): "global olarak open olmayan verileri kullanmamalıyız"; "hiçbir veri dummy olmamalı"; "İstanbul ölçeğinde özel verilerle yalnızca validasyon yapılacak".
- **Karar:** G1 girdileri OSM, JRC GHS-POP, UNSD/UNdata, UN WPP ve Ember (OWID üzerinden), PVGIS ile literatür parametreleri (aralıklarıyla). TEDAŞ, EPİAŞ, İBB ve TÜİK yalnızca G2 doğrulaması. Sentetik profil ve yer tutucu değerler hiçbir çıktıya girmiyor; eksik veri "eksik" olarak gösteriliyor. Ayrıntı: `11_veri_kaynaklari.md`.
- **Sonuç:** `pedx.synthetic` yalnızca testlerde kalıyor; v0 iş akışındaki varsayım tablosu (K-012) yerini kaynaklı parametrelere bırakıyor.
- **Durum:** Kabul

### K-026: Web demo v0.1 yalnızca yıllık göstergeleri içeriyor
- **Gerekçe:** Küresel ve açık bir saatlik konut talep kaynağı henüz seçilmedi (11, §3).
- **Karar:** Demo yıllık denge, PV potansiyeli, gereken çatı payı, belirsizlik aralığı ve G2 doğrulama panelini içeriyor. Saatlik göstergeler kaynak seçilince eklenecek.
- **Durum:** Kabul

### K-027: Önceki çalışma (2024) "Aşama 1: sosyo-kurumsal hazırlık" katmanı olarak yeniden kurulacak
- **Karar:** RF tabanlı PED benimseme modeli şu düzeltmelerle B1 bildirisine aday: PED Veritabanı koordinatları, H3 özellikleri, gruplu mekânsal çapraz doğrulama, OSM tamlık kontrolü, SHAP. pedx'in fiziksel skoruyla çakıştırılacak (12, §3).
- **Durum:** Önerildi

### K-028: Proje tek eksende toplandı
- **Kaynak:** Kullanıcı isteği (2026-11-08): bütün bilgi birikimi birleşsin; proje derli toplu ve sade olsun.
- **Karar:**
  - `00_TEZ_PUSULASI.md` tek doğruluk kaynağı oldu: 3 soru, 3 katkı, 3 yayın.
  - Sentetik ve yer tutucu değerli v0 hattı kaldırıldı (`pipeline.py`, `assumptions.py`, `examples/v0_caferaga.py`, `results/v0`).
  - 01, 03, 04 ve 09 arşiv olarak işaretlendi.
  - NLP, GNN, Geo-AI ve Smooth-MARCOS kapsam dışı.
- **Durum:** Kabul

### K-029: H3 özellik deposu ve veri sözleşmesi
- **Karar:** Altıgen başına bütün açık veri katmanları kayıtlı özellikler olarak tutuluyor (`pedx.features`). Kayıtsız ya da planlanan sütun dışa aktarılamıyor. Aileler: enerji, yapılı çevre, demografi, POI, ekonomi, ulaşım, çevre, iklim, sosyal. "En az alakalı veri bile" katalogda yer alabilir; ancak modelleme gruplu doğrulama ve çoklu test kontrolüyle yapılır (docs/13 §6).
- **Durum:** Kabul

### K-030: Karar motoru: "olur mu, neden olmaz, ne yapılırsa olur, değer mi"
- **Kaynak:** Kullanıcı hedefi (2026-11-08): bir A noktasında PED projesi olup olmayacağını yorumlamak, olmuyorsa nedenini ve ne yapılırsa olacağını küresel ölçekte çıkarmak, kentsel dönüşüm ROI hesaplayıcısı gibi çalışmak.
- **Karar:** ① fiziksel fizibilite, ② PED benzerliği (PU öğrenme, PED Veritabanı), ③ ROI. Bunlar dört bölgeli bir yorum matrisinde birleşiyor. Karşı-olgusal analiz yalnızca eyleme dönük özelliklerde yapılıyor (docs/13 §5, §8).
- **Durum:** Kabul (S4–S8 uygulama)

### K-031: Google yorumları kullanılmayacak; açık sosyal kaynaklar araştırılacak
- **Gerekçe:** Google Maps Platform şartları içeriğin kazınmasını ve kalıcı depolanmasını yasaklıyor; veri açık lisanslı değil; kişisel veri riski var (KVKK/GDPR).
- **Karar:** GDELT, WVS/EVS, Mangrove, Wikipedia/Wikivoyage ve OSM etiketleri lisanslarıyla birlikte S3'te araştırılacak (docs/13 §7).
- **Durum:** Önerildi

### K-032: Görüntü, morfoloji ve erişilebilirlik katmanları
- **Kaynak:** Kullanıcı önerileri (2026-11-08): uydu görüntüsü gömmeleri, Mapillary, kentsel morfoloji kütüphanesi, yaya erişilebilirliği.
- **Karar:**
  - momepy ile 7 morfoloji özelliği etkin (ortak duvar oranı fiziksel olarak ısı kaybına bağlı).
  - OSM yaya ağı ve Dijkstra ile 7 erişilebilirlik özelliği etkin ("10 dakikalık yürüme", günlük ihtiyaç tamlığı).
  - Uydu gömmeleri (AlphaEarth veya açık temel model) ile Mapillary planlı. Gömmeler ayrı bir vektör deposunda tutulacak; tabloya yorumlanabilir PCA bileşenleri girecek.
  - PedPy (Jülich) deneysel yaya yörüngesi analizi için olduğundan kapsam dışı.
  - Atlas: `14_acik_kaynak_atlasi.md`.
- **Durum:** Kabul

### K-033: Analiz birimi "proje adayı"; tez proje elverişliliği olarak çerçevelendi
- **Kaynak:** Kullanıcı (2026-11-08): "amaç mekânsal analiz değil, PED bir proje; projeye elverişlilik analizi".
- **Karar:**
  - Birim P = (sınır, müdahale paketi, bağlam, finansman).
  - Ölçüt aileleri Krangsås vd. (2021)'in 7 alanına eşlendi.
  - Gerçek PED projeleri Flyvbjerg (2014) anlamında bir referans sınıfı olarak kullanılacak ("dış bakış").
  - Önerilen başlık güncellendi (00, 15).
- **Durum:** Kabul (kullanıcı onayı bekleniyor: başlık)

### K-034: Saatlik konut talebi: EPİAŞ ulusal yük ile Demand.ninja
- **Kaynak:** Kullanıcı kararı (2026-11-08).
- **Karar:** D_t = E·[(1−w)b_t + w·m_t].
  - b_t: ulusal saatlik yükten (EPİAŞ, G1; küresel katalog kuralıyla) hava bileşeni çıkarılmış taban şekli.
  - m_t: Demand.ninja ısıtma ve soğutma şekli (ERA5, Open-Meteo).
  - w: ulusal yükün Demand.ninja derece-saatlerine regresyonundan; serbest sabit yok.
  - EPİAŞ mesken (AYEDAŞ) profili yalnızca G2 doğrulaması.
  - Demand.ninja BSD-3 lisansıyla projeye dahil edildi, pandas 2 için iki satır yamalandı.
  - EPİAŞ kimlik bilgileri yalnızca ortam değişkenlerinden okunuyor.
- **Durum:** Kabul (EPİAŞ verisi bekleniyor)

### K-035: Veri gölü: küresel katalog, AOI bağlayıcıları, raster → H3 motoru
- **Kaynak:** Kullanıcı (2026-11-08): "dünyadaki küresel ölçekli raster ve vektör verilerle devasa bir veritabanı".
- **Karar:**
  - Bütün veri kopyalanmıyor. 35 veri setlik katalogda her setin bağlayıcısı var; bir AOI geldiğinde yalnızca gereken parça çekilip önbelleğe alınıyor.
  - `zonal_h3` her rasteri H3 özelliklerine dönüştürüyor.
  - İlk parti: GHSL yapı alanı, hacmi ve yüksekliği (5 katman, CC BY 4.0).
  - Ana belge: `PROJE_DOSYASI.md`.
- **Durum:** Kabul

### K-036: Yer gözlemi katmanları (SUHII mantığıyla): Landsat LST, Sentinel-2, Copernicus DEM
- **Kaynak:** Kullanıcı (2026-11-08): Officina-SCIFT/SUHII_mapping_tool mantığının kullanılması.
- **Karar:**
  - Yöntem, yayımlanmış ürün tanımlarından yeniden kuruldu: Landsat C2 L2 yüzey sıcaklığı bandı, QA ile bulut maskesi, yaz mevsimi ortalaması; DEM; OSM. Referans araç AGPL-3.0 lisanslı olduğu için kodu kopyalanmadı.
  - Kaynaklar anahtarsız: Planetary Computer (Landsat), Earth Search (Sentinel-2; `boa_offset_applied` bayrağına uyuluyor), Copernicus DEM (SRTM yerine; OpenTopography anahtarı gerekmiyor).
  - Kırsal referanslı SUHII kent ölçeğinde yapılacak; mahallede LST anomalisi ortancaya göre hesaplanıyor.
- **Durum:** Kabul

### K-037: Yol ağı karmaşıklığı ve hücre imzası gömmesi
- **Karar:**
  - Boeing (2019) yönelim entropisi ve düzeni, dolambaçlılık, çıkmaz sokak payı ve düğüm başına sokak eklendi.
  - Bütün G1 özelliklerinden PCA ile 5 bileşenli hücre imzası üretildi. Bileşenler yükleriyle açıklanıyor. Tanımsal bileşen içerdikleri için ilişki tablosunda kullanılmıyor.
  - Görüntü-dil modeli (VLM) gömmeleri sonraki adımda ek sütun olarak eklenecek (model indirme ve GPU maliyeti).
- **Durum:** Kabul

### K-038: Overture Maps bağlayıcısı (satır grubu indeksi)
- **Bağlam:** Kullanıcı Overture'u önerdi; OSM'nin seyrek olduğu yerlerde küresel bina ve mekân verisi gerekiyor.
- **Karar:** Overture S3 GeoParquet sürümü sabitlendi (2026-10-21.0). `bbox.*` istatistiklerinden satır grubu indeksi kuruluyor (binalar 84 bin satır grubu, 8 saniye); yalnız AOI'ye düşen satır grupları okunuyor (Caferağa: 1/84 224). Lisans: binalar ODbL, mekânlar CDLA-Permissive-2.0.
- **Bulgu:** Caferağa'daki binaların %100'ü OSM kaynaklı; yükseklik bilgisi %0,2, kat bilgisi %13 dolu. Overture mekânları 2.303, OSM POI 1.320 (1,7 kat); kaynakları Meta, Foursquare, Microsoft ve AllThePlaces. Foursquare (Swarm) verisi pedx'e Overture üzerinden giriyor.
- **Durum:** Kabul

### K-039: Kırılganlık ve afete direnç katmanları
- **Karar:** Meta HRSL (CC BY 4.0, COG): 60+, 0–5, 15–24, kadın 15–49 kırılımları. Paylar HRSL'den alınıyor, kişi sayıları GHS-POP × pay olarak hesaplanıyor. GHSL BUILT-S 1975/1990/2000 dönemleri kent dokusunun yaşının vekili. OSM'den hastane, itfaiye, okul, bakım tesisi ve toplanma alanı. Isı maruziyeti ayrı bileşenlerle (LST⁺ × 60+ ve 0–5) veriliyor; opak bileşik endeks yok.
- **Bulgular (G2):**
  - HRSL nüfusu TÜİK'e göre +%65, GHS-POP +%2,7 → nüfus tabanı GHS-POP.
  - HRSL yaş payları ilçe içinde sabit (60+ = %21,3) → mahalle içi yaş farkı gösterilemez.
  - OSM'de İstanbul afet toplanma alanı yok → İBB verisi G2'de kullanılacak.
- **Reddedilenler:** Google yorumları ve Popular Times (kullanım koşulları, KVKK); Yandex (açık lisans yok); Uber Movement (kapatıldı). GEM sismik tehlike haritası yalnız akademik kullanım (NC lisansı).
- **Durum:** Kabul

### K-040: Hibrit küresel mimari: "tıkla → hesapla"
- **Karar:** `pedx.service.assess_point` + `pedx.api` (FastAPI, `make api`). Dünya için önceden hesaplanmış altıgen tablosu tutulmuyor. Büyük döşemeler önbellekte (`make prepare`), geri kalan her şey pencere ya da satır grubu okumasıyla tıklama anında hesaplanıyor. Fiziksel çekirdek toplu hatla aynı (`pedx.params`). Kesin açıklama: B ≥ 1 ⇔ A/P ≥ d/(u·η·Y).
- **Doğrulama:** Caferağa'da servis 1,65, toplu hat 1,60 verdi. Berlin'de aynı kod çalıştı (HRSL ile, uyarılı).
- **Durum:** Kabul

### K-041: Dış doğrulama: gerçek PED'ler (vaka–kontrol)
- **Karar:** Tek referans gerçek PED ve öncü proje sahalarıdır. Her saha, aynı kentteki 1,5–8 km uzaklıkta seçilen rastgele kontrollerle aynı kodla puanlanıyor. Ölçüler: yüzdelik sıra, AUC, işaret testi. Tohum sabit; sonuca göre ayar yapılmaz (`scripts/validate_ped_sites.py`, docs/17).
- **Durum:** Kabul

### K-042: Vizyon: PED karar destek sistemi ve altıgen transformer'ı
- **Karar:** Hedef mimari docs/16'da tanımlandı: altıgen = token, öz-denetimli ön eğitim, gerçek PED'lerle pozitif-etiketsiz (PU) ince ayar, fiziksel XAI. Bunun önünde zorunlu bir taban çizgisi var: PCA imzası ve fiziksel model. Transformer bu taban çizgisini gruplu doğrulamada geçemezse teze girmez.
- **Durum:** Kabul (tasarım)

### K-043: Odak üç iddia; doğrulama v2: kent ızgarası ve tüm katmanlar
- **Bağlam:** Kullanıcıyla değerlendirme sonrası kapsam üç iddiaya indirildi:
  - (A) Küresel açık veriyle mahalle ölçeğinde PED dengesi ne kadar güvenilir? (G1/G2)
  - (B) Gerçek PED'ler hangi açık veri imzasını taşıyor?
  - (C) Tıkla→hesapla karar destek aracı ve Caferağa vaka çalışması.

  Transformer, kentsel dönüşüm senaryosu ve ROI "gelecek çalışma" olarak kalıyor.
- **Doğrulama v1'in sorunları:** Kontrollerin yarısı su ya da boş alana düştü. Saha başına 5–8 kontrol kaldı. Buiksloterham iki koşu arasında 0,60'tan 0,375'e oynadı.
- **Karar (v2):** `pedx.citygrid` ile her kent için 16 × 16 km'lik pencerede bütün katmanlar bir kez H3 r10'a işleniyor: HRSL, Overture, Sentinel-2, Landsat LST, Copernicus DEM (çok döşemeli), PVGIS, UNSD/OWID. Kontroller yalnız yerleşik ve dolu hücrelerden seçiliyor (HRSL ≥ 20 kişi, taban alanı > 0); saha başına 30 kontrol. İki model karşılaştırılıyor: (a) enerji dengesi; (b) kent içi z-puanlarıyla L2 lojistik regresyon, her seferinde bir kent dışarıda bırakılarak. Ek olarak Caferağa, İstanbul içinde puanlanıyor (gerçek bir PED değil).
- **Durum:** Kabul

### K-044: Büyük soru ve veri ölçekleme eğrisi; EPİAŞ yalnızca Faz 2
- **Bağlam:** Kullanıcının üst sorusu: "Sonsuz veriyle karar destek motoru kesin karar verebilir mi?" Ek istek: sistem tamamen küresel ve açık olsun; yerel veri yalnızca doğrulamada kullanılsın.
- **Karar:**
  - Soru, tezin felsefi çerçevesi (Laplace'ın cini) ve bir bilginin değeri deneyi olarak alındı. Veri aileleri önceden belirlenmiş bir sırayla ekleniyor; her adımda bir kent dışarıda bırakılarak AUC hesaplanıyor ve bootstrap ile %90 aralık veriliyor (`scripts/data_scaling.py`).
  - EPİAŞ model girdisinden çıkarıldı (Faz 2 doğrulaması).
  - WorldCover ve Overture altyapı katmanları kent ızgarasına eklendi.
  - Sunum yeniden kuruldu: büyük soru, iki hedef, üç iddia, mimari, veri, yazılım ve donanım, fazlar, sonuçlar.
- **Durum:** Kabul

### K-045: Tez felsefeyle açılıyor
- **Bağlam:** Kullanıcı tezin Laplace'ın cini ve onun çöküşüyle (Heisenberg, kaos, termodinamiğin ikinci yasası) başlamasını önerdi.
- **Karar:** Giriş bölümü buna göre yeniden kuruldu: cin → çöküşü → kent ölçeğinde karmaşıklık ve öz-göndermelilik → veri çağının "yeni cini" (Anderson 2008) ve eleştirisi → belirsizlik altında karar → tezin ölçülebilir sorusu.
- **Akademik özen:** Kuantum belirsizliği kentsel kararları doğrudan etkilemez; tarihsel çerçeve olarak anılır. Kentteki belirsizliğin asıl kaynakları kaos, karmaşıklık, öz-göndermelilik ve ölçüm hatasıdır.
- **Tartışma bölümü:** Cine geri dönülüyor. Veri ölçekleme eğrisi, "veri neyi bilir, neyi bilemez?" sorusunun ampirik yanıtı olarak sunuluyor.
- **Durum:** Kabul

### K-046: Çerçeve: Laplace'ın cininden AGI'ye, alana sınırlı planlama zekâsı
- **Bağlam:** Kullanıcı tezin felsefeye boğulmasını istemiyor; "cinden AGI'ye giden yolda, sınırlı bir tema için kurulan kentsel planlama PED zekâsı" çerçevesini istiyor.
- **Karar:**
  - Felsefe girişte 2–3 sayfa.
  - Zekâ, ajan bileşenleriyle tanımlanıyor: algı, model, öğrenme, karar, açıklama, sınırını bilme.
  - Zekâ iki ölçüyle sınanıyor: görmediği kentlerde gerçek PED'leri tanıma (Chollet 2019 genellemesi) ve veri ölçekleme eğrisi.
  - Sunum ve tez planındaki giriş buna göre güncellendi.
- **Durum:** Kabul

### K-047: Eksen: otonom CBS / coğrafi karar ajanı (pedx-agent)
- **Bağlam:** "Geospatial AGI" fikri değerlendirildi. AGI'nin üzerinde uzlaşılmış, ölçülebilir bir tanımı yok ve bir YL tezi için savunulamaz.
- **Karar:**
  - Literatürdeki karşılık olan otonom CBS çerçevesi benimsendi (Li ve Ning 2023: kendini oluşturan, düzenleyen, doğrulayan, yürüten ve büyüten CBS). AGI girişte ufuk olarak kalıyor.
  - Faz 3'e `pedx-agent` modülü eklendi. Bir LLM doğal dil soruyu araç çağrılarına çeviriyor: kent ızgarası → PED imzası → ÇKKDS → tersine analiz.
  - **LLM sayı üretmez**; her sayı fizik çekirdeğinden, doğrulanmış modelden ya da kaynaklı veriden gelir.
  - Ajan, gerçek PED'lerden türetilen bir görev setiyle sınanıyor (bulunan sahanın gerçek PED'e uzaklığı).
- **Yayın:** Makale 1, "Otonom CBS'ye doğru: gerçek PED'lerle sınanan coğrafi karar ajanı" (*IJDE* ya da *CEUS*).
- **Durum:** Kabul

### K-048: Analiz birimi: bina (fizik) · H3 (veri birleştirme) · proje sahası (karar)
- **Bağlam:** H3 altıgenleri PED değerlendirmesi için yeterince küçük mü? PED, bir bina kümesidir.
- **Karar:** Üç ölçekli hiyerarşi.
  1. **Bina:** fiziğin ve müdahalenin birimi (çatı, talep, yenileme).
  2. **H3 r10 (~1,5 ha):** küresel veri birleştirme ve karşılaştırma birimi (raster, nüfus, uydu).
  3. **Proje sahası:** karar birimi. Bina kümesi olarak tanımlanır (çizilen poligon, yapı adası ya da hücre kümesi). Göstergeler binaların toplamından tam olarak hesaplanır (denge = toplam PV / toplam talep).

  Altıgen PED'in kendisi değil, onun yapı taşıdır.
- **Doğrulama (MAUP; Openshaw 1984):**
  - Sonuçlar H3 çözünürlüğüne (r9, r10, r11) ve proje sahası boyutuna (k = 1, 2, 3) karşı duyarlılık analiziyle raporlanır.
  - Caferağa'da yapı adası toplamıyla altıgen toplamı karşılaştırılır.
- **Durum:** Kabul

### K-049: Toplam PED skoru (türevlenebilir, kesin ayrışan, kapalı biçimde tersine çevrilebilir) ve küresel atlas MVP'si
- **Tanım:** S = 100·σ(β0 + Σ β_i z_i). z_i, kentin bütün yerleşik aday sahalarına (k = 2 disk) göre standartlaştırılmış 20 özelliktir. β, gerçek PED'ler ile yerleşik kontroller karşılaştırılarak L2 lojistik regresyonla öğrenilir.
- **Özellikler:**
  - Kesin katkı: c_i = β_i z_i.
  - Gradyan: ∂S/∂x_i = 100·S'(1−S')·β_i/σ_i.
  - Fizik kenetli tersine analiz: hedef skor için gereken Δln B = (logit* − logit)·σ_B/β_B. Bu değişim sırasıyla çatı kullanımı (≤ %50), modül verimi (≤ %25) ve talep azaltımı (≤ %50) arasında paylaştırılır. Kapalı biçim, arama yok. Kaldıraçlar yetmezse bu açıkça raporlanır.
- **Sonuç:** Kent dışarıda doğrulamada AUC 0,88; 16/16 saha kontrollerin üstünde (`scripts/build_atlas.py`, `data/validation/ped_score_model.json`).
- **Caferağa:** skor 2, İstanbul içinde %28'lik dilim. En büyük eksi katkılar yüksek yapı örtüsü ve yaşlı payı. Enerji kaldıraçları en üst sınırda bile skoru 18–34'e çıkarıyor (merkeze göre), yani tek başına yetmiyor.
- **MVP:**
  - Sunucusuz küresel atlas: 17 kent, r9 başına bir aday saha. Tarayıcıda skor, katkılar ve hedef kaydırıcılı tersine reçete hesaplanıyor.
  - Yerel API `/score` dünyanın her noktası için aynı hesabı yapıyor (kent ızgarası ilk çağrıda ~1 dk sürüyor).
- **Not:** Skor dengeli sınıf ağırlığıyla eğitildi; olasılık değil "PED benzerliği"dir. Bu yüzden kent içi yüzdelik de birlikte veriliyor.
- **Durum:** Kabul

### K-050: Bütün kaynakların PED ilişkisi, ağırlıklandırma şemaları, SHAP; PED puanı ÇKKDS biçiminde
- **Analiz** (`scripts/feature_analysis.py`):
  - 8 kaynak ailesinden 41 özellik; 16 gerçek PED ve kent başına 30 yerleşik kontrol.
  - İlişki: kent içinde etki büyüklüğü d, Wilcoxon testi ve BH-FDR.
  - Özellikler arası Spearman matrisi.
  - SHAP: doğrusal model için kesin, gradyan artırma için TreeSHAP.
- **Ağırlık şemaları** (kent dışarıda AUC):

  | Şema | AUC |
  |---|---|
  | Eşit ağırlık | 0,89 |
  | CRITIC | 0,87 |
  | Entropi | 0,87 |
  | Kanıt (\|d\|, q < 0,10) | 0,91 |
  | Öğrenilmiş lojistik | 0,82 |
  | Gradyan artırma | 0,85 |
  | **Temiz kanıt** | **0,79** |

  41 kriter ve 16 vakayla şeffaf ÇKKDS ağırlıkları, makine öğrenmesi modelleri kadar ya da daha iyi ayırıyor. Bu, yöneylem araştırması tarafının bulgusu.
- **Sızıntı temizliği:** PED projesinin sonucu olabilecek kriterler (çıplak alan, bisiklet, EV şarj, jeneratör) ile haritalama tamlığının izi olan kat alanı (GFA) karar puanından çıkarıldı. Lever'a bağlı tekrarlar da çıkarıldı (talep, FV, ham denge). AUC 0,91'den 0,79–0,80'e düştü. **Savunulabilir sayı budur.**
- **PED puanı (atlas):** 5 temiz kriter: enerji dengesi 0,27 · kişi başı taban alanı 0,27 · kişi başı mekân 0,16 · bina sayısı (−) 0,16 · yeşil payı (−) 0,15. Puan = 100·σ(a·Σ w·yön·z + b); Platt kalibrasyonu, kesin katkılar, kapalı biçim tersine analiz (K-049 ile aynı).
- **Caferağa'nın modele duyarlılığı:**
  - Kriter puanı 40 (İstanbul %74), hedef 70 enerji kaldıraçlarıyla ulaşılabilir.
  - 20 özellikli lojistik model 2 (%28) veriyor; yapı örtüsü ve yaşlı payını cezalandırıyor, ama bunlar FDR sonrası anlamlı değil.
  - Tez iki sonucu da raporlar. Karar puanı, önceden belirtilmiş ilkeye (yalnız anlamlı, temiz kriterler) göre seçildi.
- **Durum:** Kabul

### K-051: Kentsel dönüşüm raporu ve "mekânın ruhu" katmanları
- **Bağlam:** Kullanıcı, tıklanan altıgen için kapsamlı analiz istiyor: POI'lerden sosyal, finansal, eğitim, kültür ve altyapı yapısı; meydanlar; mekânın ruhu; görüntü ve yorumlar.
- **Karar:**
  - Overture places taksonomisinden 21 işlev grubu (sosyal, finans, eğitim, kültür, miras, inanç, gece, ofis, zanaat, turizm, günlük ihtiyaç, üçüncü mekânlar …).
  - Overture land_use: meydan ve yaya alanı, yeşil, inşaat, konut, ticaret.
  - Wikidata (CC0): kolektif dikkat (sitelink), miras (P1435), meydan (Q174782).
  - Wikimedia Commons: fotoğrafik dikkat.
  - `pedx.report`: 36 göstergeli saha raporu, her gösterge kent içi yüzdelikle.
  - Endeksler literatüre dayanıyor: Jacobs (karışım), Oldenburg (üçüncü mekân), Klinenberg (sosyal altyapı), Norberg-Schulz (genius loci), Gehl (meydan), Seresinhe (fotoğraf).
- **Reddedilen:** Çevrim içi yorumlar (Google, Tripadvisor): kullanım koşulları ve KVKK/GDPR. Yerine açık metin (Wikipedia, Wikivoyage) ve açık görüntü (Commons, Mapillary) kullanılıyor.
- **Görüntü işleme (Faz 3):** CLIP sıfır-atış algı puanları (canlı, güvenli, tarihî, yeşil) Commons ve Mapillary fotoğraflarında. Ağırlıklar Hugging Face'ten, ağ izni verildi.
- **Ağ:** Ortama Wikidata, Commons, Wikipedia, Wikivoyage, Hugging Face, Dryad ve ore.eu eklendi.
- **Hata dersi:** Commons hız sınırı başarısız döşemeleri sessizce boş sayıyordu. İstemci kurallara uygun hâle getirildi (≤ 1 istek/s, geri çekilme); başarısız döşeme artık katmanı "eksik" işaretliyor, sıfır yazmıyor.
- **G2:** Demirel vd. (2025) bulundu: 629 GWh, 1.410 kWh/m² → ~446.100 m² güneşlenen yüzey. OSM −%10,1; GHSL +%3,6.
- **Veri durumu:** 55 veri seti: 31 sistemde, 5 bağlayıcı, 15 planlı (engel ve çözümleri docs/18'de), 4 reddedildi.
- **Durum:** Kabul

### K-052: Çok ölçekli muhasebe (bina, yapı adası, r11, r10, r9, çizilen saha), MAUP, akış ve çizim
- **Karar (`pedx.scales`):**
  - Nüfus dasimetrik olarak binalara dağıtılıyor: r10 GHS-POP, taban alanına orantılı (Mennis 2003).
  - Her birim binaların kesin toplamı; toplam denge her ölçekte 1,625.
  - Yapı adaları sokak ağından poligonlaştırılıyor (Fleischmann vd. 2020).
  - Bina ölçeğinde denge bilgi taşımadığı için raporlanmıyor; binada yalnızca FV arzı gösteriliyor.
- **MAUP bulguları:**
  - Dengede yaşayan nüfus payı yapı adasında %93, r11'de %79, r10'da %77, r9'da %100.
  - Yapı adası ile r10 arasında ρ = 0,82.
  - Gerçek PED doğrulaması 10–92 ha arası saha boyutunda AUC 0,79–0,89 ile ölçeğe dayanıklı.
- **Arayüz (Caferağa):**
  - Ölçek seçici.
  - Komşu altıgenler arası enerji paylaşım akışı (açgözlü, k = 1): açığın %98'i komşu fazlasıyla karşılanıyor.
  - Çizilebilir proje sahası: bina ağırlık merkezine göre kesin toplam ve kaldıraçlar.
- **Belge:** `docs/19_dogrulama_protokolu.md`: V0–V8, geçerlilik tehditleri, yeniden üretim, Faz 2 ve kaynaklar.
- **Commons:** Paylaşılan çıkış IP'si hız sınırına takılıyor; katman "eksik" işaretli. Yedek: Wikidata'daki fotoğraflı (P18) öğeler.
- **Durum:** Kabul

### K-053: Q1 hedefi, pilot hiyerarşisi ve literatür/model haritası
- **Pilot hiyerarşisi:** Caferağa (bina, yapı adası, H3) → Kadıköy (ilçe, 11 × 11 km) → İstanbul (il, 60 × 60 km). Çalışma alanı: dünya (16 gerçek PED kenti) ve Türkiye.
- **Anlatı:** İstanbul ve Türkiye, gerçek PED'lerle aynı kod ve aynı ölçüyle kıyaslanıyor. Bu, Türk bilim altyapısına açık kod, açık veri ve DOI ile katkıdır.
- **Literatür:** `docs/20`: 12 tema, her birinde 10–13 kaynak, trendler, Q1 hedef dergiler, "pedx'e alınacak ilham" listesi.
- **İstanbul G2:** Yildirim vd. (2021, *Applied Energy*) LiDAR çatı FV'si 2019 tüketiminin %67'si; Kartal ve Alkan (2025) %70.
- **Hugging Face (canlı sorgu):**
  - Prithvi-EO-2.0 (Apache-2.0) ve SatCLIP (MIT): altıgen ve konum gömmesi.
  - SigLIP2 (Apache-2.0): görüntü algısı.
  - UperNet-ConvNeXt (MIT): sokak bölütleme.
  - Depth-Anything-V2 (Apache-2.0): kat ipucu.
  - multilingual-e5 (MIT): metin gömmesi.
  - Qwen3-8B ve Qwen2.5-VL (Apache-2.0): ajan ve VLM.
  - Kaçınılacaklar: NC lisanslı (StreetCLIP) ve kapılı lisanslı (Llama, Gemma) modeller.
- **Durum:** Kabul

### K-054: pedx-agent: araç tabanlı, kaynak gösteren, sınırını bilen karar destek ajanı
- **Karar** (`pedx.agent`, `/agent`, uygulamada "Ajan" sekmesi):
  - ReAct döngüsü (Yao vd. 2023); JSON şemalı 8 araç (Schick vd. 2023).
  - Kural tabanlı planlayıcı varsayılan; isteğe bağlı OpenAI uyumlu LLM (yerel Qwen3).
  - Yanıtlar yalnızca gözlemlerden yazılıyor; yanıttaki her sayının gözlemlerde olduğu bir testle denetleniyor (Ji vd. 2023).
  - Her araç kendi dayanak literatürünü docs/20'den getiriyor (RAG; Lewis vd. 2020).
  - Uygulanabilirlik alanı denetimi (Meyer ve Pebesma 2021).
  - Arazi kullanımı denetimi (OSM özel arazi).
- **Kıyaslama** (`scripts/agent_benchmark.py`):
  - Gerçek PED'i bulma (kent dışarıda, 13 kent): yüzdelik 0,71; ilk %10'da 5/13; ilk 5 önerinin uzaklığı rastgeleden iyi değil. Okuma: elverişlilik seçim değildir.
  - Soru anlama: 40/40, ama sorular planlayıcıyla birlikte yazıldı; bağımsız setle yeniden ölçülecek.
- **Başarısızlık vakası:** İstanbul'un ilk önerisi havalimanı terminali çıktı. Nedenler: HRSL hatası, GHSL NRES'in %4 vermesi, Overture'da poligon olmaması. Önlem: OSM özel arazi katmanı (havalimanı, sanayi, liman, askeri).
- **Durum:** Kabul

### K-055: Qwen3 LLM planlayıcı (yerel, CPU) ve bağımsız soru seti
- **Karar:**
  - Qwen3-4B/8B GGUF (Apache-2.0) llama.cpp ile CPU'da çalışıyor.
  - Hermes araç çağırma istemi; şema koruması; deterministik plan onarımı; kural tabanlı yedek.
  - Bağımsız 30 soruluk set kurallar ayarlanmadan önce yazıldı.
- **Sonuç (bağımsız set, tam plan doğruluğu):**

  | Planlayıcı | Doğruluk |
  |---|---|
  | Kural tabanlı | %73 |
  | Qwen3-4B | %83 |
  | Qwen3-4B + onarım | %87 |
  | Qwen3-8B | %77 |
  | Qwen3-8B + onarım | %83 |

  Geliştirme setinde kurallar %100. Önerilen yapılandırma: 4B + onarım (~5 s/soru, 4 çekirdek).
- **Bulgu:** Daha büyük model genellemede daha iyi değil (8B önce `list_areas` çağırıyor). Çok turlu ReAct ile yeniden sınanacak.
- **Ağ:** Hugging Face CDN (us.aws.cdn.hf.co) ortam izin listesine eklendi.
- **Durum:** Kabul

### K-056: Çok turlu ReAct ile Qwen3-8B yeniden sınandı
- **Sonuç** (bağımsız set, tam plan doğruluğu):

  | Planlayıcı | Doğruluk |
  |---|---|
  | 8B ReAct | **%93** |
  | 8B tek seferlik | %77 |
  | 4B ReAct | %87 |
  | 4B tek seferlik + onarım | %87 |
  | Kural tabanlı | %73 |

  Geliştirme setinde 8B ReAct %95.
- **Bedel:** soru başına ~1 gereksiz çağrı ve ~1 dakika.
- **Niyet uydurma:** 8B, 7/70 soruda kendiliğinden hedef puan uydurdu. Önlem: hedef istenmedikçe tersine analiz yürütülmüyor. Yeniden ölçüm: istenmemiş tersine analiz 7/70 → 0/70, gereksiz çağrı/soru 0,93 → 0,77 (bağımsız), tam doğruluk değişmedi (%93 / %95).
- **Okuma:** Sonucu görerek ilerlemek yalnızca büyük modelde fayda sağlıyor. Model kapasitesi ile ajan döngüsü birlikte seçilmeli.
- **Durum:** Kabul

### K-057: Altlık harita sayfanın içine gömülü vektör olarak taşınıyor
- **Bağlam:** Yayımlanan claude.ai artifact'ında haritanın arkası boş görünüyordu. Sebep: artifact sayfası dış kaynaklardan raster karo (tile.openstreetmap.org) yükleyemiyor. OSM karo politikası da bu tür gömülü, toplu kullanımı önermiyor. Yerelde çalışırken karolar yükleniyordu, bu yüzden sorun yalnız yayında görüldü.
- **Karar:** Altlık harita sayfanın içinde vektör olarak taşınır (`scripts/build_basemap.py` → `web/data/basemap.json`, 4,6 MB):
  - Dünya ölçeği: Natural Earth 1:110m ülke sınırları (kamu malı), basitleştirilmiş.
  - Her alan penceresi: Overture `base/water` su poligonları ve `transportation/segment` ana yolları (motorway/trunk/primary/secondary; ODbL). Pencereye kırpılır ve ~30 m'de basitleştirilir. İstanbul'un 60 km'lik penceresinde secondary yollar çıkarılır ve basitleştirme daha kaba tutulur.
- **OSM karoları:** Yerel çalıştırmada kullanılabilsin diye isteğe bağlı katman olarak kaldı.
- **Bedel:** Sayfa 14,6 MB oldu; 16 MB sınırına yakın. Yeni alan eklenirse basitleştirme toleransı artırılmalı.
- **Durum:** Kabul

### K-058: Ajan için alan sözlüğü: veriden yer adları + hedef sözcükleri
- **Bağlam:** 8B ReAct'in kalan 4 hatası anlamsaldı: "Moda" → İstanbul, "ısı adası" → enerji dengesi, "kentsel dönüşüm" → PED puanı, "kendi elektriğini karşılayan" → enerji dengesi. Model alanın sözlüğünü bilmiyor.
- **Karar:** Tek kaynaklı bir alan sözlüğü (`pedx.agent.glossary`) kuruldu. Kural planlayıcı, LLM planlayıcılar ve tarayıcıdaki ajan aynı sözlüğü kullanıyor:
  - **Yer adları veriden geliyor, elle yazılmıyor** (`scripts/build_gazetteer.py`): Overture divisions (ODbL) ve Wikidata yer öğeleri (CC0). 19 pencerede 6.396 ad. Her ad, içinde bulunduğu pencereler arasında saha merkezi en yakın olana (en özgül pilot) atanıyor; iki farklı alanda geçen 111 ad belirsiz sayılıp atılıyor. Overpass bu oturumda bağlantıyı reddettiği ve Overture'da "Moda" bulunmadığı için ikinci kaynak Wikidata oldu.
  - Yer adı yalnız büyük harfle başlayan bir sözcükte eşleşiyor. Böylece aynı zamanda mahalle adı olan "kültür", "güven", "site" gibi sözcükler tetiklemiyor. Elle yazılmış şehir takma adları önce geliyor.
  - Hedef sözcükleri (TR/EN) rapor metriklerinin tanımlarından elle yazıldı. Yer adları önce çıkarılıyor ("Caferağa" "cafe" diye okunmasın).
  - LLM'e sözlüğün tamamı verilmiyor; yalnız soruyla eşleşen satırlar kullanıcı mesajına ekleniyor (geri getirmeyle zenginleştirilmiş planlama; Lewis vd. 2020).
- **Yöntem uyarısı:** Bağımsız set-1, sözlüğün hedeflediği hatalara bakılarak kullanıldı; artık bağımsız değil. Bu yüzden planlayıcılar çalıştırılmadan önce, çoğu mahalle adı içeren 30 soruluk **bağımsız set-2** yazıldı. Kural planlayıcı set-2'yi ilk kez çalıştırdığında iki tutarlılık hatası bulundu: tireli adlar ("Croix-Rousse") sözlükte bitişik yazılmıştı, ve "energy-positive" Python ile web'de farklı ayrıştırılıyordu. İkisi de düzeltildi ve bu açıkça raporlanıyor: kural planlayıcının set-2 sonucu düzeltmeden önce 24/30, sonra 26/30.
- **Kural planlayıcı:** geliştirme 40/40, set-1 25/30 (önce 22/30), set-2 26/30. Python ile tarayıcı aynı 100 soruda birebir aynı planı üretiyor.
- **Durum:** Kabul; 8B ReAct sonucu docs/21 §E'de.

### K-059: Kapsam: pedx · Açık Kentsel Zekâ; bir çekirdek, kapsama girme kuralıyla sınırlı modüller
- **Bağlam:** Kullanıcı kapsamı kentsel dönüşüm, emlak değerleme ve başka konulara genişletmek istedi, ama dallanıp budaklanmadan.
- **Karar:** docs/22.
  - Çekirdek: küresel H3 özellik deposu ve M1 PED.
  - Modüller: M2 dönüşüm baskısı (etiket: GHSL dönem değişimi), M3 konum değeri (etiket: yalnız açık fiyatın olduğu FR/FI/NL), M4 kırılganlık (tanımlayıcı).
  - Kapsama girme kuralı: açık ve küresel girdi + gerçek doğrulama etiketi + aynı sözleşme. Biri eksikse modül keşif olarak kalır.
  - Küresel hücreler üç katmanlı: K0 küresel tarama, K1 kent penceresi, K2 saha. OSM küresi olarak gezegen dosyası değil, sürümü sabitlenmiş Overture GeoParquet kullanılıyor.
- **Durum:** Kabul

### K-060: Benzer araçlar sınandı; klasik MCDM, PED skoruyla aynı protokolde karşılaştırıldı
- **Bağlam:** Kullanıcı CEA, URBANopt, Ladybug ve MCDM kütüphanelerini içeren bir karşılaştırma metni paylaştı ve bize ne katabileceklerini sordu.
- **İddialar sınandı** (docs/23 §1):
  - CEA'da optimizasyon ve çok kriterli analiz modülü **var**.
  - Ladybug SDK'ları grafik arayüz olmadan çalışıyor, ama **AGPL-3.0**.
  - pedx'te PU-learning, Nash füzyonu ve bütçe kısıtlı tersine analiz **yok**; metin bunları varmış gibi yazıyordu.
- **Kıyaslama** (pymcdm 1.4, MIT; 16 PED, LOCO, yönler eğitim kentlerinden):

  | Model | AUC |
  |---|---|
  | Eşit ağırlıklı WSM | 0,88 |
  | Eşit ağırlıklı MARCOS | 0,88 |
  | PED skoru | 0,80 |

  Fark anlamlı değil (Wilcoxon p = 0,31). Büyük kısmı tek bir kentten (Coronación) geliyor. 25 kombinasyonun en iyisi olduğu için iyimser.
- **Diğer bulgular:**
  - VIKOR eşit ağırlıkla 0,32'ye düşüyor; telafi etmeyen yöntemler bu probleme uygun değil.
  - pedx.mcdm.topsis, pymcdm ile birebir aynı çıktı. CRITIC ve entropi farkları tanım farkından geliyor (K-008).
- **Karar:** Çekirdek skor değişmiyor. Eşit ağırlık + öğrenilmiş yön modeli tezde temel karşılaştırma olarak raporlanacak. Ağırlık şemasını LOCO içinde seçen iç içe doğrulama sonraki adım; çekirdeğin değişip değişmeyeceği o sonuca ve kullanıcıya bağlı.
- **Diğer araçlar:**
  - CEA (radyasyon ve talep doğrulaması, arketip fikri) ve Ladybug (gölgeli çatı doğrulaması; AGPL nedeniyle yalnız harici kullanım) planlı.
  - URBANopt GeoJSON dışa aktarımı ve REopt (bütçe boşluğu) teyit edilecek.
  - pyDecision (GPL) ve scikit-criteria alınmıyor.
- **Durum:** Kabul

### K-061: İç içe LOCO ile ağırlık şeması seçildi; çekirdek eşit ağırlığa geçti
- **Bağlam:** K-060'ta eşit ağırlık 0,88 ile en iyi çıktı, ama bu 25 kombinasyonun en iyisiydi, yani iyimser.
- **Yöntem** (`scripts/nested_loco.py`):
  - Dış döngü bir kenti dışarıda bırakıyor.
  - İç döngü kalan 15 kentte her şemayı ayrıca LOCO ile sınıyor ve en iyisini seçiyor; eşitlikte daha basit şema kazanıyor.
  - Seçilen şema 15 kentle kurulup dışarıdaki kentte ölçülüyor.
  - Adaylar yalnız çekirdek sözleşmesine uyan şemalar: z-puanlarının küresel ağırlıklı toplamı + Platt kalibrasyonu. Ağırlık seçenekleri eşit, kanıt (K-050), havuzlanmış eğitim verisinde CRITIC ve entropi.
- **Sonuç:**

  | Şema | Seçildiği katlama | Düz LOCO AUC |
  |---|---|---|
  | Eşit | 9/16 | 0,837 |
  | Entropi | 7/16 | 0,856 |
  | Kanıt (önceki çekirdek) | 0/16 | 0,802 |
  | CRITIC | 0/16 | 0,815 |

  - **İç içe AUC 0,842.**
  - Kanıt ağırlıklarına karşı fark anlamlı değil: eşit p = 0,31, entropi p = 0,55.
- **Karar:** Kural sağlandı (katlamaların çoğunda seçilme ve düz AUC ≥ kanıt). Çekirdek **eşit ağırlık + eğitim kentlerinden öğrenilen yön** oldu; LOCO AUC 0,837.
  - Gerekçe: daha iyi olduğu kanıtlanmış değil. İç içe prosedür onu seçiyor, daha basit (öğrenilen yalnız 31 yön) ve az örnekte daha sağlam (Dawes 1979).
  - Entropi düz AUC'de biraz daha yüksek, ama daha az katlamada seçildi ve veri bağımlı ağırlık getiriyor.
- **Sonuçları:**
  - Puan artık 31 kriterin hepsini kullanıyor. Enerji dengesi puanın 1/31'i; puan "PED bağlamına benzerlik" ölçüyor. Fiziksel yıllık denge (≥ 1) ayrı ve zorunlu bir koşul olarak raporlanıyor.
  - Tersine analizdeki enerji kaldıraçlarının puana etkisi küçüldü: "enerji kaldıraçları yetmiyor" sonucu daha sık çıkacak. Bu dürüst bir sonuç; puanı yükseltmek bağlamı da değiştirmeyi gerektiriyor.
  - Sayfa boyutu: 31 z-puanı kent başına int8 (z·10) base64 olarak taşınıyor; tarayıcı ve `knowledge.atlas()` açıyor. Sayfa 15,35 MB.
  - Eski çekirdek `PEDX_WEIGHTING=evidence python scripts/build_atlas.py` ile yeniden üretilebilir.
- **Durum:** Kabul

### K-062: "Tıkla → hesapla" iki kipte çalışıyor
- **Sorun:** claude.ai'da yayımlanan sayfa, tarayıcı güvenliği gereği ziyaretçinin 127.0.0.1'ine bağlanamıyor. Panel bu yüzden hep "API çalışmıyor" diyordu. Ayrıca `/score` yeni modelin kriterleri için kent istatistiği üretmiyordu.
- **Karar:**
  - **`make demo`:** API sayfanın kendisini de sunuyor (`GET /`). Aynı köken olduğu için 19 alanın dışındaki her tıklama canlı hesaplanıyor. Private Network Access başlığı eklendi.
  - **Yayımlanan sürüm:** 19 alan sayfada hesaplanıyor. Dışarıya tıklanınca yerel sürümün nasıl açılacağı yazıyor; sahte değer üretilmiyor.
  - `/score` artık modelin kendi kriter listesiyle kent istatistiği kuruyor.
- **Durum:** Kabul

### K-063: Sunum anlatısı: Hikâye sayfası ve konuşma notları
- **Bağlam:** Danışman sunumu; bulguların tek bir hikâyede, tutarlı sayılarla anlatılması gerekiyor.
- **Karar:**
  - Uygulamanın açılış sayfası **Hikâye** oldu. Dokuz perde var; her birinde iddia, sayı, kanıtı uygulamada açan bir düğme ve dürüst bir sınır.
  - Konuşma notları, 15 zor soru ve yedek planlar `docs/24`'te.
  - Bütün sayılar doğrulama dosyalarından alındı. Eşit ağırlığa geçişle değişen sayılar (Caferağa 41/100, iç içe AUC 0,84) güncellendi.
- **Durum:** Kabul

### K-064: Dönüşüm alanı tehdidi sınandı: bileşik skor kısmen dönüşüm alanını öğreniyor
- **Bağlam:** Gerçek PED'ler çoğunlukla belediyenin zaten dönüştürdüğü araziye kuruldu. Skor "PED'e uygun yer" yerine "dönüşüm alanı"nı öğreniyor olabilir.
- **Sınama** (`scripts/transformation_threat.py` → `data/validation/transformation_threat.json`):
  - Skora girmeyen göstergelerle dönüşüm endeksi T kuruldu (GHSL konut dışı pay, OSM inşaat alanı, WorldCover çıplak alan, konut alanı azlığı).
  - PED'ler proje tanımlarından elle iki türe ayrıldı: 11 yeni gelişim, 5 mevcut mahalle (kaynakla doğrulanacak).
- **Bulgu** (AUC, tümü / yeni / mevcut):
  - T tek başına: 0,77 / 0,87 / 0,55.
  - Bileşik skor: 0,84 / 0,89 / 0,72. T'ye göre artık: 0,72; T'de en yakın 10 kontrol: 0,82.
  - Yalnız enerji dengesi: 0,82 / 0,83 / 0,81 (mevcut mahallede 5/5).
  - Kontrollerde skor ile T arasında Spearman ρ = 0,47.
- **Karar:** Bileşik skor "PED kurulmuş yerlere benzerlik" olarak adlandırılır ve öyle yorumlanır. Tezin savunulan çekirdeği enerji dengesidir. İki sayı her zaman ayrı raporlanır.
- **Sınır:** Mevcut mahalle grubu 5 saha; aralıklar geniş.
- **Durum:** Kabul

### K-065: Belirsizlik aralıkları ve özdeş ölçüt
- **Bulgu** (`scripts/uncertainty.py` → `data/validation/uncertainty.json`):
  - %95 bootstrap aralıkları: enerji dengesi 0,82 [0,76–0,89]; eşit ağırlık 0,84 [0,75–0,91]; iç içe 0,84 [0,75–0,91]; kanıt 0,80 [0,68–0,90].
  - Eşleştirilmiş permütasyon testi: şemalar arasında fark yok (p = 0,41–0,80); bileşik skor ile yalnız enerji dengesi arasında fark yok (p = 0,82).
  - `log_energy_balance` ve `log_footprint_per_capita_m2` kent içi z-puanında özdeş (r = 1,00): kent içinde ışınım ve kişi başı talep sabit. Bağımsız ölçüt sayısı 30; enerji dengesi eşit ağırlıkta fiilen iki kez sayılıyor. 30 ölçütle AUC 0,825.
- **Karar:** Tüm AUC'ler aralıkla raporlanır; "kazanan şema" denmez. Özdeş ölçüt bir sonraki model kurulumunda çıkarılacak; danışman toplantısından önce atlas yeniden kurulmadı, çünkü uygulamadaki bütün saha puanları değişir.
- **Durum:** Kabul (yeniden kurulum bekliyor)

### K-066: Tez çerçevesi geomatik eksenine sabitlendi
- **Karar:** Çalışma başlığı "Açık küresel mekânsal veriyle PED uygunluğu: yeterlilik, ölçek duyarlılığı ve gerçek PED'lerle doğrulama". Dört alt soru (`docs/25`). Ajan, dil modeli, alan sözlüğü ve kapsam modülleri tezin eki. Uygulamada Hikâye ve Tez planı buna göre yeniden yazıldı; gezinme çekirdek ve ekler olarak ayrıldı.
- **Durum:** Danışman onayı bekliyor

### K-067: Danışman görüşmesi: önce araştırma soruları, ilk sorun PED sınırı
- **Bağlam:** Prof. Dr. Hande Demirel ile ilk görüşme. Sınırların tanımlanması zor; birim yapı adası olmalı; hedef dünyadaki bütün PED sahaları (60+); 60 saha makine öğrenmesi için yetmez.
- **Karar (öneri, `docs/27`):**
  - Dört araştırma sorusu: AS1 sınır tanımı, AS2 küresel PED envanteri, AS3 gerçek sınırlarda enerji dengesi doğrulaması, AS4 ekonomi kaldıraçlı PED tipolojisi.
  - Yapı adası karar ve sınır birimi; altıgen tarama ve indeks birimi.
  - Model eğitilmez; önceden sabitlenmiş fiziksel ölçüt ve sınır yöntemi 60 sahaya karşı sınanır.
  - K-066'daki alt sorular AS3'ün içine taşınır. Bileşik skor ve ajan üzerinde yeni geliştirme durduruldu.
- **Durum:** Danışman onayı bekliyor


### K-068: Küresel PED envanteri başlatıldı; ilk kaynak PED Booklet (61 proje)
- **Bağlam:** 16 saha yetmiyor; kendine PED diyen ya da demeyen bütün sahalar konum ve sınırlarıyla gerekli.
- **Karar:**
  - Envantere giriş koşulları ve üç sınıf (A PED, B PED'e doğru, C PED demeyen benzer) `docs/28`'de sabitlendi.
  - PED Booklet (Şubat 2020) ayrıştırıldı: 61 proje, her alan kaynaktan kopya (`scripts/build_ped_inventory.py`).
  - Saha adı yalnız booklet metninde geçiyorsa kabul edilip OSM'de arandı (`scripts/geocode_ped_inventory.py`): 13 aday alan, 21 nokta, 25 yalnız kent, 4 bulunamadı.
- **Bulgu:** OSM'deki adlı alan proje sınırı değil (Kaukovainio 490 ha ↔ 4 ha; Pietralata 587 ha ↔ 7 ha). 13 adaydan yalnız biri örtüşüyor. Sınır proje belgesinden sayısallaştırılmalı.
- **Engel:** pedeu.net bu ortamdan bağlantıyı kesiyor; PED veritabanı dışa aktarımı elle indirilecek.
- **Durum:** Sürüyor

### K-069: PED veritabanı alındı (114 saha); Avrupa dışı adaylar kaydedildi
- **Karar:**
  - PED veritabanı (peddatabase.dutpartnership.eu) açık sayfalarından ayrıştırıldı: 114 saha, 24 ülke; sınır türü, alan, finansman, mülkiyet alanlarıyla. Kişisel veriler (iletişim adı, e-posta) alınmadı.
  - Kaynakta yer değiştirmiş 65 koordinat düzeltildi ve işaretlendi.
  - Avrupa dışı 12 aday (Kanada, Japonya, ABD, Çin) kaynaklarıyla `ped_candidates_class_c.csv` içinde; doğrulanmadı.
- **Bulgu:** Veritabanı sınırın türünü (52 coğrafi, 14 işlevsel, 9 sanal) tutuyor ama geometrisini tutmuyor. K-068'deki engel kalktı.
- **Durum:** Sürüyor


### K-070: Çerçeve bina tabanlı fazla hesabına çevrildi
- **Bağlam:** Kullanıcı çalışmayı "üretim − tüketim fazlası olan kentsel alanların tespiti" olarak yeniden tarif etti: bina bina hesap, yapı adası düzeyinde bulanık PED bölgesi, geniş çatılı kamusal yapılar çapa, İBB verisiyle doğrulama.
- **Karar (öneri, `docs/29`):**
  - Çekirdek büyüklük bina başına fazla (üretim − tüketim); bölge, çapa binadan büyüyen bitişik yapı adası kümesi; bulanık üyelik parametre aralıklarından.
  - Tüketim tarafı konut dışı yapılar için kurulmadan çapa iddiası sınanmaz; ilk iş bu.
  - Açıklanabilir yapay zekâ etiketi değil, hesaplanan fazlayı açıklar (örnek sayısı milyonlar). Gerçek PED'ler yalnız doğrulama.
  - 31 ölçütlü bileşik skor skor olarak bırakıldı.
- **Durum:** Danışman onayı bekliyor


### K-071: Tezin veri altyapısı: üç katman, yazılı şemalar, manifest
- **Bağlam:** Kullanıcı kompakt ve sağlıklı bir veri altyapısı istedi; bina tabanlı çerçeve (K-070) ve küresel envanter (K-068, K-069) tek bir düzene oturmalı.
- **Karar (`docs/32`):**
  - Üç katman: ham/önbellek (değişmez, git dışı) → ürünler (yazılı şema) → `data/manifest.json` (satır, SHA-256, girdiler, lisans, parametre, kod sürümü).
  - `pedx.store`: `schema` (sözleşmeler ve kapsama kuralları), `manifest`, `buildings` (yükseklik ve kullanım zinciri, kaynak sütunlarıyla), `units` (sokaklardan yapı adası).
  - Ürünler: birleşik envanter `ped_sites.csv` (155 saha), alan başına `buildings.parquet` ve `blocks.parquet` (Caferağa, Kalasatama).
  - `make inventory`, `make lake AREA=...`, `make check-data`; `tests/test_store.py`.
- **Bulgu:** Caferağa'da bina yüksekliğinin %81'i GHSL piksel ortalamasından geliyor; en büyük veri açığı yükseklik.
- **Durum:** Kabul


### K-072: Tam liste yerine seçim ve doğrulama kümesi
- **Bağlam:** Tüm dünyadaki PED'lerin tam listesi yerine, çalışmanın amacına uygun, kuralları açık bir küme tanımlanmalı. Referans kaynaklar: PED-DB, JPI Urban Europe (Booklet 2020), Bossi vd. (2020) ve IEA EBC Annex 83.
- **Karar (`docs/33`):**
  - Altı kapsam sınıfı: ped_uygulama, ped_plan, ped_asama_bilinmiyor, towards_ped, ped_lab, benzer_pedsiz.
  - Sırayla uygulanan seçim kuralları; çekirdek doğrulama kümesi 23 saha (12 ülke), genişletilmiş 28, karşılaştırma 39.
  - "Doğrulanmış PED" ifadesi kullanılmaz: kaynaklar beyanı kaydeder, ölçülmüş fazlayı değil.
- **Bulgu:** Önceki 16 sahalık doğrulama kümesinin 5 sahası dört referans kaynağın hiçbirinde yok; önceki sonuçlar yeni kümeyle yeniden hesaplanmalı.
- **Durum:** Kabul


### K-073: Enerji dengesi doğrulaması çekirdek kümeyle yenilendi
- **Karar:** Önceki protokol (K-041) değiştirilmeden çekirdek doğrulama kümesine uygulandı (`scripts/validate_core_set.py`, `docs/34`).
- **Bulgu:** 21 değerlendirilebilir sahanın 19'u kent medyanının üstünde; AUC 0,81 [0,70–0,90], işaret testi p = 1,1e-4; yoğunluk eşlenmiş AUC 0,79. Önceki 16 sahalık sonuç (0,82) korunuyor.
- **Sınırlılık:** Stor-Elvdal (kırsal, kontrol yok) ve Võru (HRSL Estonya'yı eksik kapsıyor) değerlendirilemedi. İtalya talebi UNSD yerine toplam talep üst sınırı.
- **Ek düzeltmeler:** ülke sorgusuna Nominatim yedeği; bina yüksekliği hiç olmayan pencerelerde çökme hatası giderildi.
- **Durum:** Kabul

### K-074: Doğrulama ikinci nüfus haritasıyla tekrarlandı
- **Bağlam:** K-073 sonucu tek nüfus haritasına (Meta HRSL) dayanıyordu. WorldPop sunucusu bu ortamdan veri vermiyor.
- **Karar:** Aynı protokol JRC GHS-POP R2023A 2020 ile tekrarlandı (`validate_core_set.py --pop ghspop`, `docs/34` eki). WorldPop seçeneği betikte hazır.
- **Bulgu:** AUC 0,68 [0,53–0,81], p = 0,026; 22 sahanın 16'sı medyanın üstünde (HRSL: 0,81, 19/21). 21 ortak sahanın 15'i iki haritada da üstte. Ayrışma saha nüfusundan geliyor: GHS-POP sekiz sahada 1,5 kattan fazla insan koyuyor (Fornebu 7×).
- **Sonuç:** Enerji dengesinin en hassas girdisi nüfus haritası. Tezde iki harita birlikte raporlanacak; iki haritada da üstte kalan sahalar sağlam kabul edilecek.
- **Ek düzeltme:** GHSL döşeme ızgarasının başlangıcı düzeltildi (89,0996 °K / 180,0079 °B); Fornebu ve Paterna yanlış döşemeden okunuyordu.
- **Durum:** Kabul

### K-077: Çekirdek doğrulama sahalarına açık veriden sınır
- **Bağlam:** Envanterde her PED tek nokta; birinci ve dördüncü araştırma soruları referans sınır gerektiriyor.
- **Karar (`docs/38`):** Her saha için OSM'de (Nominatim, Overture arazi kullanımı ve idari bölümler) proje ya da mahalle adını taşıyan poligon elle seçildi. Ad, konum ve alan uyumu otomatik kontrol ediliyor; sınıflar A (saha), B (yaklaşık saha), C (bağlam), yok. Çıktı `data/inventory/ped_boundaries.*`, şema `ped_boundaries`.
- **Bulgu:** 23 sahanın 11'inde sahayı gösteren açık poligon var (A 6, B 5); 7'sinde yalnız bağlam (C), 5'inde hiçbir poligon yok. Buiksloterham'ın envanter noktası 2,2 km yanlış (Amsterdam merkezi), Măgurele'ninki şüpheli. PED-DB'de sınır "coğrafi", "işlevsel" ve "sanal" olarak üç anlamda kullanılıyor.
- **Ek düzeltme:** Overture eski sürümleri S3'ten siliyor; sabit sürüm 2026-12-16.0'a güncellendi, sürüm kaldırıldığında en yenisine geçen yedek eklendi.
- **Sonraki adım:** C ve "yok" sınıfındaki 12 saha proje belgelerinden QGIS'te sayısallaştırılacak; Buiksloterham koordinatı düzeltilip doğrulama yeniden çalıştırılacak.
- **Durum:** Kabul

### K-009: Geliştirme, plan onaylanana kadar durduruldu
- **Bağlam:** Kullanıcı "geliştirme yapmadan önce planlama" istedi.
- **Karar:** Plan sohbetinden önce yazılan taslak kod dosyaları (`src/pedpy/_stats.py`, `energy/load_match.py`, `energy/records.py`, `mcdm/criteria.py`) kaybolmasın diye **"taslak" etiketiyle** commit edildi. Henüz paket hâline gelmediler (`__init__.py` ve `pyproject.toml` yok) ve test edilmediler. Plan onayından sonra Faz 2'de gözden geçirilip kullanılacaklar.
- **Durum:** Kabul
