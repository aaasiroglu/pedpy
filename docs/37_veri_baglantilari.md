# 37 — Açık veri bağlantıları ve örnek indirme (K-076)

Tezin veri tablosundaki her kaynak için bağlantı kuruldu ve test alanından (Caferağa, Kadıköy, ~1 km²) küçük bir
örnek indirildi. Her kaynak kendi erişim yoluyla (REST API, S3 GeoParquet, STAC/COG, doğrudan dosya) çağrılıyor.

```bash
python scripts/fetch_samples.py
```

```bash
python scripts/fetch_samples.py pvgis owid
```

Örnekler `data/samples/<kaynak>/` klasörüne (git dışında), sonuç tablosu `reports/veri_baglantilari.csv` dosyasına yazılır.
Bu belge 16 Aralık 2026 çalıştırmasının sonucudur.

## Özet

| Sonuç | Kaynak |
|---|---|
| ✓ Örnek indi | 22 |
| ◐ Erişim doğrulandı (üst veri, dosya boyutu ya da liste) | 14 |
| ✗ Başarısız | 8 |
| — Bilerek atlandı | 5 |
| **Toplam** | **49** |

"Erişim doğrulandı" olan kaynaklarda büyük dosyalar (ör. GHSL döşemeleri 32–121 MB) bilerek tam indirilmedi; gerektiğinde
`make prepare` ya da ilgili betik indirir.

## Kaynak kaynak sonuçlar

### Bina

| Veri | Erişim yolu | Sunucu | Sonuç | Örnek | Not |
|---|---|---|---|---|---|
| Overture Maps buildings | S3 GeoParquet | overturemaps-us-west-2 (S3) | ✓ örnek indi | 213 KB | 1808 kayıt; sürüm 2026-10-21.0 |
| OpenStreetMap binaları | Overpass API | overpass-api.de | ✗ başarısız |  | URLError: <urlopen error [Errno 104] Connection reset by peer> |
| OpenStreetMap ülke dosyası | Doğrudan dosya | download.geofabrik.de | ✗ başarısız |  | URLError: <urlopen error [Errno 104] Connection reset by peer> |
| JRC GHS-BUILT-S (toplam ve konut dışı) | Doğrudan dosya (döşeme) | jeodpp.jrc.ec.europa.eu | ◐ erişim doğrulandı |  | HTTP 200; İstanbul döşemesi 32 MB (tam indirme: make prepare) |
| JRC GHS-BUILT-V | Doğrudan dosya (döşeme) | jeodpp.jrc.ec.europa.eu | ◐ erişim doğrulandı |  | HTTP 200; İstanbul döşemesi 43 MB (tam indirme: make prepare) |
| JRC GHS-BUILT-H | Doğrudan dosya (döşeme) | jeodpp.jrc.ec.europa.eu | ◐ erişim doğrulandı |  | HTTP 200; İstanbul döşemesi 77 MB (tam indirme: make prepare) |
| Microsoft Global ML Building Footprints | Doğrudan dosya (bağlantı listesi) | minedbuildings.z5.web.core.windows.net | ✓ örnek indi | 62 KB | Türkiye için 266 parça bağlantısı |
| TUM GlobalBuildingAtlas | Hugging Face API | huggingface.co | ◐ erişim doğrulandı |  | Hugging Face: 1850 dosya; lisans etiketi cc-by-nc-4.0 |
| EUBUCCO (AB bina stoku) | Zenodo API | zenodo.org | ◐ erişim doğrulandı |  | EUBUCCO; 31 dosya; lisans other-closed |
| Google Open Buildings 2.5D | — | — | — atlandı |  | Avrupa ve Türkiye'yi kapsamıyor (listeden çıkarıldı) |

### Nüfus

| Veri | Erişim yolu | Sunucu | Sonuç | Örnek | Not |
|---|---|---|---|---|---|
| Meta HRSL | S3 COG | dataforgood-fb-data.s3.amazonaws.com | ✓ örnek indi | 1 KB | 52 H3 r10 hücresi, 21678 kişi |
| JRC GHS-POP | Doğrudan dosya (döşeme) | jeodpp.jrc.ec.europa.eu | ◐ erişim doğrulandı |  | HTTP 200; İstanbul döşemesi 121 MB (tam indirme: make prepare) |
| WorldPop 2020 (constrained, BM düzeltmeli) | Doğrudan dosya | data.worldpop.org | ✗ başarısız |  | RemoteDisconnected: Remote end closed connection without response |

### Enerji

| Veri | Erişim yolu | Sunucu | Sonuç | Örnek | Not |
|---|---|---|---|---|---|
| EU JRC PVGIS 5.3 | REST API | re.jrc.ec.europa.eu | ✓ örnek indi | 5 KB | yıllık 1198 kWh/kWp |
| UNdata (konut elektriği) | Web tablosu | data.un.org | ✓ örnek indi | 3 KB | Türkiye konut elektriği, 36 yıl (son 2025) |
| Our World in Data (enerji) | Doğrudan dosya (CSV) | raw.githubusercontent.com | ✓ örnek indi | 3 KB | tam tablo 9.2 MB; Türkiye satırları kaydedildi |
| Global Solar Atlas | REST API | api.globalsolaratlas.info | ✓ örnek indi | 3 KB | PVOUT 1386 kWh/kWp, GHI 1509 kWh/m² |
| Chen vd. (2022) elektrik tüketimi | figshare API | api.figshare.com | ◐ erişim doğrulandı |  | figshare: sonuç yok |
| Kruitwagen vd. (2021) küresel FV tesis envanteri | Zenodo API | zenodo.org | ◐ erişim doğrulandı |  | A global inventory of solar photovoltaic generating units - ; 8 dosya; lisans cc-by-4.0 |
| Hotmaps saatlik yük profilleri | GitLab API | gitlab.com | ◐ erişim doğrulandı |  | 24 Hotmaps yük profili deposu: load_profile_tertiary_shw_and_heating_yearlong_2010, load_profile_electricity_residual_load_electricity_yearlong_2014_2015_2016_2017, load_profile_electricity_demand_yearlong_2014_2015_2016_2017, load_profile_electricity_wind_on__wind_off__solar_yearlong_2014_2015_2016_2017 |
| Joshi vd. (2021) çatı FV potansiyeli | — | — | — atlandı |  | Açık indirme bağlantısı bulunamadı |

### İklim

| Veri | Erişim yolu | Sunucu | Sonuç | Örnek | Not |
|---|---|---|---|---|---|
| ERA5 (Open-Meteo) | REST API | archive-api.open-meteo.com | ✗ başarısız |  | HTTPError: HTTP Error 429: Too Many Requests |

### Uydu

| Veri | Erişim yolu | Sunucu | Sonuç | Örnek | Not |
|---|---|---|---|---|---|
| Sentinel-2 L2A | STAC + COG | earth-search.aws.element84.com | ✓ örnek indi | 2 KB | 62 hücre; sahne S2B_35TPF_20230726_0_L2A |
| Landsat 8/9 C2 L2 | STAC + COG | planetarycomputer.microsoft.com | ✓ örnek indi | 2 KB | 59 hücre |
| ESA WorldCover 2021 | S3 COG | esa-worldcover.s3.eu-central-1.amazonaws.com | ✓ örnek indi | 3 KB | 61 hücre |
| Copernicus DEM GLO-30 | S3 COG | copernicus-dem-30m.s3.amazonaws.com | ✓ örnek indi | 2 KB | 58 hücre |
| NASADEM | STAC (Planetary Computer) | planetarycomputer.microsoft.com | ✓ örnek indi | 0 KB | 1 STAC öğesi (Planetary Computer) |
| Google AlphaEarth Satellite Embedding | GCS kovası | storage.googleapis.com | ◐ erişim doğrulandı |  | GCS kovası listelendi: 3 nesne |

### İşlev

| Veri | Erişim yolu | Sunucu | Sonuç | Örnek | Not |
|---|---|---|---|---|---|
| Overture places | S3 GeoParquet | overturemaps-us-west-2 (S3) | ✓ örnek indi | 233 KB | 2865 kayıt; sürüm 2026-10-21.0 |
| OpenStreetMap POI | Overpass API | overpass-api.de | ✗ başarısız |  | URLError: <urlopen error [Errno 104] Connection reset by peer> |
| Overture land_use | S3 GeoParquet | overturemaps-us-west-2 (S3) | ✓ örnek indi | 762 KB | 194 kayıt; sürüm 2026-10-21.0 |
| Overture infrastructure | S3 GeoParquet | overturemaps-us-west-2 (S3) | ✓ örnek indi | 34 KB | 191 kayıt; sürüm 2026-10-21.0 |
| Wikidata | SPARQL | query.wikidata.org | ✓ örnek indi | 4 KB | 127 Wikidata öğesi |
| Wikimedia Commons | REST API | commons.wikimedia.org | ✓ örnek indi | 5 KB | 250 coğrafi etiketli dosya |
| Wikipedia | REST API | en.wikipedia.org | ✗ başarısız |  | HTTPError: HTTP Error 429: Too Many Requests |

### Ulaşım

| Veri | Erişim yolu | Sunucu | Sonuç | Örnek | Not |
|---|---|---|---|---|---|
| Overture transportation | S3 GeoParquet | overturemaps-us-west-2 (S3) | ✓ örnek indi | 111 KB | 436 kayıt; sürüm 2026-10-21.0 |
| OpenStreetMap yol ağı | Overpass API | overpass-api.de | ✗ başarısız |  | URLError: <urlopen error [Errno 104] Connection reset by peer> |
| MobilityDatabase (GTFS) | REST API (hesap anahtarı) | api.mobilitydatabase.org | — atlandı |  | Ücretsiz hesap anahtarı gerekiyor; bağlantı kurulmadı |

### Sınır

| Veri | Erişim yolu | Sunucu | Sonuç | Örnek | Not |
|---|---|---|---|---|---|
| OSM idari sınırlar (Nominatim) | REST API | nominatim.openstreetmap.org | ✓ örnek indi | 9 KB | 1 sınır poligonu |
| Overture divisions | S3 GeoParquet | overturemaps-us-west-2 (S3) | ✓ örnek indi | 8.3 MB | 11 kayıt; sürüm 2026-10-21.0 |
| Uber H3 | Yerel kütüphane | — | ✓ örnek indi | 0 KB | 7 H3 r9 hücresi (yerel kütüphane) |
| GHS Urban Centre, FUA, SMOD | Doğrudan dosya | jeodpp.jrc.ec.europa.eu | ◐ erişim doğrulandı |  | HTTP 200 |

### Risk

| Veri | Erişim yolu | Sunucu | Sonuç | Örnek | Not |
|---|---|---|---|---|---|
| Kummu vd. (2018) GSYH ve İGE | Dryad API | datadryad.org | ✗ başarısız |  | HTTPError: HTTP Error 403: Forbidden |
| JRC GloFAS/CEMS taşkın tehlikesi | Doğrudan dosya | jeodpp.jrc.ec.europa.eu | ◐ erişim doğrulandı |  | HTTP 200 |
| GEM Global Seismic Hazard Map | — | globalquakemodel.org | — atlandı |  | Yalnız ticari olmayan kullanım (CC BY-NC-SA); ağ izni eklenmedi |
| GDELT | — | data.gdeltproject.org | — atlandı |  | Tez çekirdeği dışında; ağ izni eklenmedi |

### Referans

| Veri | Erişim yolu | Sunucu | Sonuç | Örnek | Not |
|---|---|---|---|---|---|
| PED veri tabanı | WordPress REST API | peddatabase.dutpartnership.eu | ✓ örnek indi | 4 KB | toplam 114 saha kaydı |
| JPI UE PED Booklet 2020 | Doğrudan dosya (PDF) | jpi-urbaneurope.eu | ◐ erişim doğrulandı |  | HTTP 200; dosya 9.9 MB |
| IEA EBC Annex 83 raporları | Web sayfası | annex83.iea-ebc.org | ◐ erişim doğrulandı |  | HTTP 200 |

## Çalıştırmadan çıkan notlar

1. **TUM GlobalBuildingAtlas'ın Hugging Face kaydı CC BY-NC 4.0 etiketli.** Tez için sorun değil; açık bir platformda
   yayımlanacak ürünlerde kullanımı kısıtlar.
2. **EUBUCCO'nun Zenodo kaydında lisans alanı "other-closed".** Verinin çoğu ODbL ama lisans dosyadan dosyaya değişiyor;
   kullanılacak dosyalar tek tek kontrol edilmeli.
3. **Hotmaps'te 24 açık yük profili deposu var** (konut ve hizmet sektörü elektriği, ısıtma). Alt soru 3'teki saatlik
   eşleşme için aranan veri bu olabilir; içerik ve lisans ayrıca incelenecek.
4. **Güneş üretimi kaynaklar arasında farklı.** Caferağa için PVGIS varsayılan açıyla 1.198, en uygun açıyla 1.310 kWh/kWp;
   Global Solar Atlas 1.386 kWh/kWp. Fark %6–16; duyarlılık analizinde kullanılacak.
5. **OSM'ye Overpass ve Geofabrik üzerinden erişim bu ortamda kararsız:** dış vekil sunucu tüneli istek ortasında kapanıyor.
   OSM kaynaklı bina, mekân ve yol verisi için Overture (OSM'yi de içerir) birincil yol olarak kalıyor.
6. **WorldPop sunucusu yanıt vermiyor** (bağlantıyı yanıtsız kapatıyor). Nüfus için Meta HRSL ve JRC GHS-POP kullanılıyor.
7. **Open-Meteo ve Wikipedia hız sınırı (429)** verdi; ortamın paylaşılan IP adresinden kaynaklanıyor, daha sonra
   yeniden denenecek. Open-Meteo önceki çalışmalarda sorunsuzdu.
8. **Dryad API erişimi reddetti (403);** Kummu vd. (2018) verisi doğrudan dosya bağlantısıyla denenmeli.
9. **Chen vd. (2022)** figshare aramasında çıkmadı; doğru kayıt numarası bulunmalı.
10. **Bilerek atlananlar:** Google Open Buildings (kapsam dışı), Joshi vd. (2021) (indirme bağlantısı yok), MobilityDatabase
    (hesap anahtarı gerekli), GEM (ticari olmayan lisans), GDELT (tez çekirdeği dışında).
