# pedx

**Pozitif Enerji Bölgeleri (PEB) için açıklanabilir karar destek.** Bir mahalle kendi enerjisini üretebilir mi, üretemiyorsa neden ve ne yapılırsa üretir?

*Yüksek lisans tezi çalışması, sürüyor (İTÜ Geomatik, danışman Prof. Dr. Hande Demirel).*

> **Kod henüz bu dalda değil.** Çalışma [`claude/dreamy-allen-fvtsux`](https://github.com/aaasiroglu/pedpy/tree/claude/dreamy-allen-fvtsux) dalında yürüyor. Başlangıç noktası: [proje dosyası](https://github.com/aaasiroglu/pedpy/blob/claude/dreamy-allen-fvtsux/docs/PROJE_DOSYASI.md).

## Ne yapar

- Ücretsiz ve küresel açık veriden (OpenStreetMap, nüfus haritaları, PVGIS) bina düzeyinde saatlik enerji dengesi kurar, H3 altıgenlerinde toplar.
- Her hücreyi fiziksel hedefe bağlı mutlak bir indeksle puanlar ve puanın nedenini gösterir.
- PEB sınırını ve hücrelerin katkısını (Shapley değeri), ardından en düşük maliyetli müdahaleleri (PV, kabuk, batarya, yük) hesaplar.

## Şu ana kadarki sonuç

Soru: PEB olduğunu beyan eden Avrupa sahalarında çatı güneş üretimi ÷ konut talebi oranı, aynı kentin sıradan yerleşik alanlarından yüksek mi?

| Nüfus haritası | Kent medyanının üstünde | AUC (%95 aralık) |
| --- | --- | --- |
| Meta HRSL | 19 / 21 saha | 0,81 [0,70–0,90] |
| GHS-POP | 16 / 22 saha | 0,68 [0,53–0,81] |

Fark var, ama büyüklüğü nüfus haritasına göre değişiyor; iki satır birlikte okunmalı. Yöntem ve sınırlılıklar: [docs/34](https://github.com/aaasiroglu/pedpy/blob/claude/dreamy-allen-fvtsux/docs/34_cekirdek_kume_dogrulama.md).

## Çalıştırma

```bash
git clone -b claude/dreamy-allen-fvtsux https://github.com/aaasiroglu/pedpy
cd pedpy
pip install -e ".[dev]"
pytest
make serve   # web demosu
```

## Sınırlar

- İstanbul'un resmî verisiyle doğrulama henüz yapılmadı.
- Konut talebi ülke ortalamasından geliyor; mutlak enerji dengesi değerleri buna duyarlı.
- Kodun lisansı henüz belirlenmedi. Bina verisi © OpenStreetMap katkıcıları, ODbL 1.0.

`pedpy` adı PyPI'da Jülich'in yaya dinamiği kütüphanesine aittir; bu projenin paket adı `pedx`'tir.
