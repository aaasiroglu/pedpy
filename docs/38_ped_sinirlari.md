# 38 — Çekirdek doğrulama sahalarının sınırları (K-077)

**Neden:** Envanterde her PED tek bir nokta. Birinci araştırma sorusu (PED sınırı nasıl belirlenir) ve dördüncü
araştırma sorusu (yöntemin ürettiği sınırı bilinen PED'lerle karşılaştırmak) için referans sınır gerekiyor.

**Soru:** Çekirdek doğrulama kümesindeki 23 sahanın sınırı açık veriden çıkarılabiliyor mu?

## Yöntem

1. **Elle seçim.** Her saha için proje ya da mahalle adını taşıyan açık poligon arandı:
   - OpenStreetMap (Nominatim arama),
   - Overture Maps arazi kullanımı ve idari bölümler (ikisi de OSM'den türetilmiş).

   Seçilen nesne ve gerekçesi `scripts/build_ped_boundaries.py` içindeki tabloda yazılı.
2. **Otomatik kontrol.** Her poligon envanter kaydıyla karşılaştırıldı:
   - **ad uyumu:** poligon proje ya da mahalle adını taşıyor;
   - **nokta içinde:** envanter noktası poligonun içinde ya da en çok 100 m dışında;
   - **alan uyumu:** poligon alanı beyan edilen alanın 0,5–2 katı (yalnız alan beyan edilmişse).
3. **Sınıf:**
   - **A, saha:** bütün kontroller geçiyor; poligon sahanın kendisi.
   - **B, yaklaşık saha:** kontrollerin en az yarısı geçiyor.
   - **C, bağlam:** sahayı içeren daha büyük birim (semt, mahalle, tarihi merkez, kampüs); PED'in kendisi değil.
   - **yok:** uygun açık poligon yok; proje belgesinden elle çizilmeli.

Çok parçalı OSM nesnelerinde saha noktasına 2 km'den uzak parçalar çıkarıldı. Örneğin NTNU ilişkisi Gjøvik ve
Dragvoll kampüslerini de içeriyor.

```bash
python scripts/build_ped_boundaries.py
```

Çıktılar:
- `data/inventory/ped_boundaries.geojson`: poligonlar.
- `data/inventory/ped_boundaries.csv`: tablo; manifest anahtarı `inventory/ped_boundaries`, şema `ped_boundaries`.
- `reports/ped_sinirlari.png`: harita.

## Sonuç

| Sınıf | Saha sayısı | Sahalar |
|---|---|---|
| A, saha | 6 | Lippulaiva, Ilokkaanpuisto, Fleuraye (Carquefou), Baumwollspinnerei, Evenstad, Zorrotzaurre |
| B, yaklaşık saha | 5 | Reininghaus, Sello, Buiksloterham, La Pinada, Brunnshög |
| C, bağlam | 7 | Kaukovainio, Santa Chiara, Groningen Kuzey ve Güney, Trondheim +CityxChange, NTNU, Évora |
| yok | 5 | Võru, Fornebu, Ydalir, Furuset, Măgurele |

**23 sahanın 11'inde (A ve B) sahayı gösteren açık bir poligon var.** Dördüncü araştırma sorusundaki
karşılaştırma şimdilik bu 11 sahayla yapılabilir.

| Saha | Sınıf | Poligon (ha) | Beyan (ha) | OSM nesnesi | Açıklama |
|---|---|---|---|---|---|
| Espoo, Lippulaiva | A | 3,2 | 3,2 | W972283013 | AVM ve konut bloğu |
| Tampere, Ilokkaanpuisto | A | 2,6 | 2,5 | W87876665 | konut alanı |
| Carquefou, Fleuraye west | A | 18,9 | 37 | W1348306734 | ZAC de la Fleuriaye 2 |
| Leipzig, Baumwollspinnerei | A | 5,6 | 3,0 | W29288829 | eski fabrika yerleşkesi |
| Stor-Elvdal, Campus Evenstad | A | 4,7 | — | W742624155 | üniversite kampüsü |
| Bilbao, Zorrotzaurre | A | 50,4 | 65 | R14020387 | ada |
| Graz, Reininghausgründe | B | 37,3 | 100 | 24 parsel | "Reininghaus" adlı parsellerin birleşimi, sokaklar hariç |
| Espoo, Sello | B | 2,2 | 5,3 | W36813140 | AVM; beyan edilen bloğun bir bölümü |
| Amsterdam, Buiksloterham | B | 43,0 | — | W26446097 | doğru mahalle, ama envanter noktası 2,2 km uzakta |
| Paterna, La Pinada | B | 25,8 | 25 | W45074246 | adsız konut alanı; konum ve alan uyuyor |
| Lund, Brunnshög | B | 391 | 150 | R4055459 | idari alt bölge; PED bunun bir bölümü |
| Oulu, Kaukovainio | C | 206 | 6 | R18675231 | semt |
| Trento, Santa Chiara | C | 307 | 3,5 | R19391376 | mahalle |
| Groningen, PED North | C | 67 | 6,2 | R10120970 | Paddepoel-Noord mahallesi |
| Groningen, PED South | C | 48 | 4,5 | R10121489 | Europapark mahallesi |
| Trondheim, +CityxChange | C | 48,6 | — | R8466817 | Brattøra adası |
| Trondheim, NTNU | C | 25,3 | 13,6 | R7739053 | Gløshaugen ve Kalvskinnet kampüsleri |
| Évora | C | 100 | 6,1 | R23083600 | tarihi merkez |
| Võru | yok | — | 22 | — | OSM'de proje alanı yok |
| Bærum, Fornebu | yok | — | — | — | asıl proje Oksenøya senter; OSM'de yalnız noktalar |
| Elverum, Ydalir | yok | — | 43 | — | OSM'de yalnız yer noktası |
| Oslo, Furuset | yok | — | 87 | — | OSM'de yalnız yer noktası |
| Măgurele, Laser Valley | yok | — | 60 | — | nokta tarım arazisinde; koordinat şüpheli |

## Bulgular

**1. İki sahanın envanter koordinatı yanlış ya da şüpheli.**
- **Buiksloterham:** PED-DB noktası Amsterdam merkezinde (Waterlooplein), mahallenin 2,2 km dışında. Bu sahanın
  doğrulama sonucu (`docs/34`; HRSL yüzdeliği 0,87, GHS-POP 0,50) yanlış yerde hesaplanmış.
- **Măgurele:** nokta adsız tarım arazisinde. Araştırma kampüsü (ELI-NP, IFIN-HH) 6 km kuzeyde. Saha diskinde
  7–15 kişi çıkması (`docs/34`) bununla tutarlı. Koordinat doğrulanmadan bu sahanın sonucu yorumlanmamalı.

**2. Birçok PED'in coğrafi bir sınırı olmayabilir.** PED-DB sınır türünü de kaydediyor:
- Groningen Kuzey ve Güney ile Buiksloterham için "işlevsel".
- Tampere için "sanal".
- Kaukovainio için "bölgesel (sanala yakın)".

Bu sahalarda PED bir alan değil, bir bina ve enerji sistemi grubu. Beyan edilen 4–6 ha'lık alanlar da çevrelerindeki
mahallelerin küçük bir parçası. Bu, birinci araştırma sorusunu destekleyen somut bir bulgu: aynı veritabanında
"PED sınırı" coğrafi, işlevsel ve sanal olmak üzere üç farklı anlamda kullanılıyor.

**3. Envanterdeki ad her zaman sahayı anlatmıyor.** "Bærum, Fornebu" kaydının kaynağı Fornebu'daki tek bir yerel
merkez projesini (Oksenøya senter) gösteriyor; "Fornebu" ise bütün bir yerleşimin adı.

**4. Beyan edilen alanlar kaba.** A sınıfındaki altı sahanın ikisinde OSM alanı beyanla neredeyse aynı (Lippulaiva
1,01, Ilokkaanpuisto 1,04). Üçünde oran 0,51–1,85 (Carquefou, Zorrotzaurre, Leipzig); Evenstad'da alan beyanı yok.

## Sınırlılıklar

- OSM nesnesi PED'in resmî sınırı değil; proje alanıyla en iyi örtüşen açık nesne. A sınıfı da proje belgesindeki
  sınırla karşılaştırılmadı.
- Nesne seçimi elle yapıldı. Gerekçeler betikte yazılı ve kontroller otomatik, ama başka bir araştırmacı farklı bir
  nesne seçebilir.
- Alan beyanları kaynağın beyanı.

## Sonraki adımlar

1. **Elle sayısallaştırma (C ve "yok" sınıfındaki 12 saha).** Proje belgelerindeki haritalar QGIS'te
   coğrafi konumlandırılıp sayısallaştırılacak. PED-DB sayfalarındaki kaynaklar:

   | Saha | Kaynak |
   |---|---|
   | Ydalir | fmezen.com/ydalir-elverum, ydalirbydel.no |
   | Furuset | fmezen.com/furuset-oslo |
   | Fornebu | fmezen.com/fornebu-baerum, Bærum belediyesi Oksenøya senter proje sayfası |
   | NTNU | fmezen.com/knowledge-axis-trondheim, ntnu.no/campusutvikling |
   | Kaukovainio | makingcity.eu, ouka.fi/oulu/kaukovainio |
   | Groningen Kuzey ve Güney | makingcity.eu (PED-DB'de kaynak yok) |
   | Santa Chiara | trentoblog.it, Santa_Chiara.pdf |
   | Évora | pocityf.eu, CORDIS 864400 |
   | Võru, Trondheim | cityxchange.eu |
   | Măgurele | landoflights.ro |

2. **Buiksloterham koordinatını düzeltip doğrulamayı yeniden çalıştırmak** (`docs/34`).

Elle çizilen sınırlar aynı tabloya `source = elle sayısallaştırma (<belge>)` olarak eklenecek.
