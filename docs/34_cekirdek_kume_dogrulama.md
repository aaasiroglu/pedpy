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

## Ek (16 Aralık 2026): ikinci nüfus haritasıyla tekrar (K-074)

**Soru:** Sonuç, kullandığımız nüfus haritasına (Meta HRSL) bağlı mı?

**Neden GHS-POP:** İstenen tekrar WorldPop iledir (Sony CSL'nin kaynağı). WorldPop sunucusu bu ortamdan boş yanıt
veriyor (`data.worldpop.org`, bağlantı kuruluyor ama veri gelmiyor), bu yüzden ikinci bağımsız harita olarak
JRC GHS-POP R2023A 2020 (3″, ~90 m, CC BY 4.0) kullanıldı. Betik WorldPop'u da destekliyor; sunucu yanıt verdiğinde
aynı komutla çalışır.

```bash
python scripts/validate_core_set.py --pop ghspop
```

Protokol aynı: 23 saha, saha başına 30 kontrol, aynı tohum, aynı FV ve talep. Değişen tek şey nüfus haritası.
Çıktılar `data/validation/core_ghspop_*`.

| | HRSL (1″) | GHS-POP (3″) |
|---|---|---|
| Değerlendirilen saha | 21 | 22 (Võru eklendi) |
| Kent medyanının üstünde | 19 | 16 |
| AUC [%95 GA] | 0,81 [0,70–0,90] | 0,68 [0,53–0,81] |
| İşaret testi p (tek yönlü) | 1,1e-4 | 0,026 |
| Yoğunluk eşlenmiş AUC | 0,79 (17 saha) | 0,67 (18 saha) |
| Aynı 21 sahada AUC | 0,81 | 0,71 |

**Bulgu 1: sinyal kalıyor ama zayıflıyor.** İki haritada da PED sahaları kentteki rastgele yerleşik alanlardan
daha yüksek dengede (p < 0,05). Ama etki büyüklüğü haritaya bağlı: 0,81 yerine 0,68.

**Bulgu 2: fark birkaç sahada toplanıyor.** 21 ortak sahanın 15'i iki haritada da medyanın üstünde.
Yüzdeliklerin sıra korelasyonu 0,62. Ayrışan sahalar:

- **Yalnız HRSL'de üstte:** Paterna (0,80 → 0,13), Groningen Güney (0,57 → 0,00), Buiksloterham (0,87 → 0,50),
  Furuset (0,67 → 0,47).
- **Yalnız GHS-POP'ta üstte:** Măgurele (0,10 → 0,60). Saha diskinde 7–15 kişi var; sonuç kararsız.
- **İkisinde de altta:** Groningen Kuzey.

**Bulgu 3: ayrışmanın nedeni saha nüfusu.** Kontrol hücrelerinin medyan nüfusu iki haritada benzer (sahalar
arasında GHS/HRSL oranının medyanı 1,04). Saha diskinde ise GHS-POP 21 sahanın 8'inde 1,5 kattan fazla insan koyuyor: Fornebu 7,3×,
Paterna 3,2×, Groningen Güney 3,4×, Kaukovainio 2,9×, Buiksloterham 2,5×, Lippulaiva 2,4×. Talep nüfusla orantılı
olduğu için bu sahaların dengesi düşüyor. Bunlar çoğunlukla yeni gelişim, dönüşüm ya da büyük ticari yapılı alanlar.

İki açıklama mümkün ve bu veriyle ayırt edilemiyor:

1. **HRSL yeni konutu eksik sayıyor:** HRSL'deki insanlar uydu görüntüsünde tespit edilen binalara dağıtılıyor;
   görüntü tarihinden sonra yapılan konutlar boş görünür. Bu durumda HRSL yeni sahaların dengesini olduğundan
   yüksek gösterir.
2. **GHS-POP nüfusu yayıyor:** 3″ pikseller ve konut dışı hacim ayrımındaki hatalar, insanları ofis, AVM ve kampüs
   yapılarına da dağıtabilir. Bu durumda GHS-POP bu sahaların dengesini olduğundan düşük gösterir.

**Sonuç:** Enerji dengesindeki en hassas girdi nüfus haritasıdır. Tek haritaya dayalı bir PED sınıflaması güvenilir
değildir. Tezde iki harita birlikte raporlanmalı; iki haritada da üstte kalan 15 saha "sağlam" kabul edilmeli.
Hangi haritanın doğru olduğu ancak resmî ızgara nüfusuyla sınanabilir: ulusal istatistik kurumlarının ızgara
nüfusu (örn. Norveç SSB 250 m ızgarası; diğer ülkelerde açıklık ve çözünürlük kontrol edilmeli) ve İstanbul için
İBB mahalle nüfusu (yalnız doğrulama).

**Võru:** GHS-POP Estonya'yı kapsıyor (saha diskinde 865 kişi; HRSL'de 13). Saha artık değerlendirilebiliyor:
yüzdelik 0,03. Çekirdek kümedeki tek "mevcut mahalle" sahası, kentinde en düşük dengeli yerlerden biri çıktı.

**Bu tekrar sırasında bulunan hata:** GHSL döşeme ızgarası tam derecelere hizalı değil (döşemeler 89,0996 °K ve
180,0079 °B'den başlıyor). Kod 90 °K varsayıyordu; 59,1–60 °K ve 39,1–40 °K arasındaki noktalar yanlış döşemeye
gidiyordu. Fornebu'da pencere tamamen boş okunuyordu, Paterna da etkileniyordu. Düzeltildi
(`pedx.ingest.global_data.ghs_pop_tile_id`) ve test eklendi. HRSL sonuçları bu hatadan etkilenmez. Önceki GHSL
konut dışı katmanının kullanıldığı İstanbul hesapları da etkilenmez (İstanbul döşeme kenarından uzak).
