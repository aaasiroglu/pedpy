# 34 — Enerji dengesi doğrulaması: yeni çekirdek kümeyle (K-073)

## Ne yapıldı

Önceki analizin ana sonucu (16 sahanın 16'sı kent medyanının üstünde, AUC 0,82) docs/33'teki **çekirdek doğrulama
kümesiyle** (23 saha) yeniden hesaplandı. Protokol değişmedi (K-041, docs/17): 16×16 km kent penceresi, H3 r10,
saha ve kontroller için ~28 ha'lık diskler, kentin yerleşik ve yapılı hücrelerinden 1,5 km uzaktaki 30 kontrol,
sabit tohum 20261108. Ölçüt: yıllık çatı FV üretimi ÷ konut elektrik talebi. Saha koordinatları envanterden.

`python scripts/validate_core_set.py` → `data/validation/core_validation.csv`, `core_validation_summary.json`

## Sonuç

| | Önceki 16 saha | Çekirdek küme |
|---|---|---|
| Değerlendirilebilen saha | 16 | **21** (23'ten 2'si değerlendirilemedi) |
| Kent medyanının üstünde | 16/16 | **19/21** |
| AUC (%95 aralık) | 0,82 [0,76–0,89] | **0,81 [0,70–0,90]** |
| İşaret testi (tek yönlü) | p = 1,5e-5 | **p = 1,1e-4** |
| Nüfus yoğunluğu eşlenmiş AUC | 0,79 | **0,79** (17 saha) |

Bulgu yeni kümede de duruyor: PED beyan eden sahalarda çatı alanının nüfusa oranı, kentlerinin sıradan yerleşik
alanlarından anlamlı ölçüde yüksek. Etki aynı büyüklükte, aralık daha geniş.

## Medyanın altında kalan iki saha

- **Groningen PED North** (%33): kentteki kontrollerin dengesi yüksek (ortanca 2,23); saha yoğun bir mahalle.
- **Măgurele, Laser Valley** (%10): saha diskinde yalnız 15 kişi var; pencere Bükreş çeperindeki seyrek yerleşimleri
  kapsıyor ve kontrollerin dengesi çok yüksek (ortanca 6,26). Veritabanı noktası araştırma tesisi alanında olabilir.

## Değerlendirilemeyen iki saha

- **Stor-Elvdal, Campus Evenstad:** kırsal kampüs; 16 km'lik pencerede kontrol koşulunu (≥ 20 kişi ve bina) sağlayan
  hücre yok. Protokol kentsel bağlam varsayıyor; kırsal sahalar için uygun değil.
- **Võru (Estonya):** pencerede 2 km²'den fazla bina tabanı varken HRSL toplam nüfusu yalnız 1.469 (kasaba ~11.500).
  **Meta HRSL Estonya'yı eksik kapsıyor;** bu bir veri açığı, sonuç değil.

## Tutarlılık

Önceki kümeyle ortak 7 sahanın yüzdelikleri büyük ölçüde aynı (Fornebu, Kaukovainio, Brunnshög aynı; Buiksloterham
0,67 → 0,87, Leppävaara 0,87 → 1,00, Zorrotzaurre 0,73 → 0,63, Groningen 0,57 → 0,33). Farklar koordinat
kaynağının değişmesinden geliyor (OSM noktası yerine veritabanı noktası).

## Sınırlılıklar

- **Talep ülke sabitidir.** Kent içinde talep ve FV verimi sabit olduğu için yüzdelik sıralama bunlardan etkilenmez;
  ama mutlak denge değerleri etkilenir. İtalya'da UNSD konut serisi alınamadı, toplam talep (üst sınır, 5.268 kWh/kişi)
  kullanıldı: Trento'nun mutlak dengesi olduğundan düşük görünür.
- **Yapı türü:** çekirdek kümede değerlendirilebilen "mevcut mahalle" sahası kalmadı (tek aday Võru). Yeni gelişim
  (6 saha) 0,89, karma (11 saha) 0,73. K-064'teki "denge iki türde de aynı" bulgusu bu kümeyle sınanamıyor.
- Alan, aşama ve koordinatlar kaynakların kendi beyanıdır.
