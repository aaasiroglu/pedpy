# 33 — PED seçim ve doğrulama kümesi (K-072)

## 1. Neden tam liste değil

Dünyadaki bütün PED'leri listelemek mümkün değil: tanımlar farklı, kayıtlar dağınık ve sürekli değişiyor.
Bu yüzden tez, çalışmanın amacına uygun, kuralları açıkça yazılmış bir **seçim ve doğrulama kümesi** kullanır.
Her sahanın hangi kümede olduğu ve nedeni `data/inventory/ped_sites.csv` dosyasında (`scope`, `selection`,
`selection_reason`) kayıtlıdır; kümeler `make inventory` ile yeniden üretilir.

## 2. Referans kaynaklar

| Kaynak ailesi | Kaynak | İçerik |
|---|---|---|
| DB | PED veritabanı (PED-EU-NET, IEA EBC Annex 83, JPI UE/DUT), peddatabase.dutpartnership.eu | 114 saha; sınıf, aşama, sınır türü, alan |
| JPI | PED Booklet, Şubat 2020 (JPI Urban Europe) ve Bossi, Gollner, Theierling (2020), *Energies* 13:6083 | 61 vaka: 29 PED beyanı, 32 "PED'e doğru". Bossi vd. aynı 61 vakanın analizidir; ayrı liste değildir |
| A83 | IEA EBC Annex 83: "Lessons Learned from PED Projects" (6 H2020 SCC projesi × 2 öncü kent = 12 vaka) ve Deliverable 4 (4 gösterim vakası) | Öncü bölgeler ve gösterim vakaları |

**Bağımsızlık uyarısı:** PED veritabanı JPI UE ve Annex 83 ile birlikte kuruldu. "İki kaynak ailesinde geçiyor" bağımsız
doğrulama değildir; sahanın birden fazla derlemede yer aldığını gösterir.

Bossi vd. (2020) sınır sorununu açıkça yazıyor: PED'lerin coğrafi ve sanal sınırlarını belirleme kılavuzları
"hâlâ tartışılmaktadır". Bu, tezin birinci probleminin kaynaklı dayanağıdır.

## 3. Kapsam sınıfları (`scope`)

| Sınıf | Tanım | Saha |
|---|---|---|
| ped_uygulama | Bir referans kaynak PED beyan ediyor; aşama uygulama, işletme ya da tamamlandı | 34 |
| ped_plan | PED beyanı; planlama aşamasında | 21 |
| ped_asama_bilinmiyor | PED beyanı; aşama kayıtlı değil | 7 |
| towards_ped | PED beyanı yok; booklet'te "PED'e doğru" ya da veritabanında "PED ile ilgili" | 63 |
| ped_lab | PED laboratuvarı (test ortamı; çoğu tek bina ya da kampüs) | 18 |
| benzer_pedsiz | Referans kaynaklarda olmayan benzer projeler (eko-mahalle, net sıfır mahalle; Avrupa dışı) | 12 |

**"Doğrulanmış PED" ifadesini kullanmıyoruz.** Hiçbir referans kaynak, sahanın yıllık enerji fazlasını ölçerek
doğrulamıyor; kaynaklar PED *beyanını* kaydediyor. Bossi vd. (2020) itibarıyla PED beyan eden 29 projeden yalnız
biri işletmedeydi, biri tamamlanmıştı.

## 4. Seçim kuralları (`selection`, sırayla uygulanır)

1. Referans kaynakların hiçbirinde yoksa → **dışarıda**.
2. PED laboratuvarı → **dışarıda** (test ortamı, bölge değil).
3. Tek bina ölçeği (veritabanında sınır "bina/PEB" ya da alan < 0,5 ha) → **dışarıda**.
4. Bölge/belediye ölçeği (alan > 1.000 ha) → **dışarıda**.
5. Saha düzeyinde konum yok (yalnız kent merkezi ya da hiç) → **dışarıda**.
6. PED beyanı yok → **karşılaştırma kümesi**.
7. PED beyanı, uygulamada ve en az iki kaynak ailesinde → **çekirdek doğrulama kümesi**.
8. Diğer PED beyanları (tek kaynak, planlama ya da aşama bilinmiyor) → **genişletilmiş doğrulama kümesi**.
9. Aynı ad ve konumla yinelenen kayıt → **dışarıda**.

| Küme | Saha | Ülke | Kullanımı |
|---|---|---|---|
| Çekirdek doğrulama | 23 | 12 | Ana sınama |
| Genişletilmiş doğrulama | 28 | 15 | Duyarlılık sınaması (Türkiye'den 3 saha burada: Caferağa, Ankara Çamlık, İzmir Karşıyaka) |
| Karşılaştırma | 39 | 17 | PED beyanı olmayan benzer projelerle fark |
| Dışarıda | 65 | — | Envanterde kalır, sınamaya girmez |

Dışarıda kalma nedenleri:

| Neden | Saha |
|---|---|
| saha düzeyinde konum yok | 20 |
| PED laboratuvarı: test ortamı | 18 |
| kaynak dışı benzer proje: yalnız bağlam | 12 |
| tek bina ölçeği | 7 |
| dört referans kaynağın hiçbirinde yok | 5 |
| bölge/belediye ölçeği (> 1000 ha) | 2 |
| yinelenen kayıt (PEDDB-2986) | 1 |

## 5. Çekirdek doğrulama kümesi (23 saha)

| Kimlik | Saha | Ülke | Kaynak aileleri | Alan (ha) |
|---|---|---|---|---|
| PEDDB-2653 | Graz, Reininghausgründe | Austria | DB+JPI | 100.0 |
| PEDDB-3031 | Võru, +CityxChange | Estonia | DB+JPI | 22.0 |
| PEDDB-2031 | Espoo, Espoonlahti district, Lippulaiva block | Finland | DB+A83 | 3.2 |
| PEDDB-2038 | Espoo, Leppävaara district, Sello center | Finland | DB+A83 | 5.3 |
| PEDDB-2562 | Oulu, Kaukovainio | Finland | DB+JPI+A83 | 6.0 |
| PEDDB-2064 | Tampere, Ilokkaanpuisto district | Finland | DB+JPI | 2.5 |
| PEDDB-3003 | Carquefou, Fleuraye west | France | DB+JPI | 37.0 |
| PEDDB-1881 | Leipzig, Baumwollspinnerei district | Germany | DB+A83 | 3.0 |
| PEDDB-3044 | Trento, Santa Chiara Open Lab | Italy | DB+JPI | 3.5 |
| PEDDB-2932 | Amsterdam, Buiksloterham PED | Netherlands | DB+JPI+A83 |  |
| PEDDB-2098 | Groningen, PED North | Netherlands | DB+JPI+A83 | 6.2 |
| PEDDB-2105 | Groningen, PED South | Netherlands | DB+A83 | 4.5 |
| PEDDB-3008 | Bærum, Fornebu | Norway | DB+JPI |  |
| PEDDB-3014 | Elverum, Ydalir project | Norway | DB+JPI | 43.0 |
| PEDDB-3024 | Oslo, Furuset project | Norway | DB+JPI | 87.0 |
| PEDDB-2620 | Stor-Elvdal, Campus Evenstad | Norway | DB+JPI |  |
| BKL-20 | Trondheim – +CityxChange | Norway | JPI+A83 |  |
| PEDDB-3028 | Trondheim, NTNU Campus within the Knowledge Axis | Norway | DB+JPI | 13.6 |
| PEDDB-2299 | Évora, Portugal | Portugal | DB+JPI+A83 | 6.1 |
| PEDDB-3020 | Măgurele, Laser Valley – Land of Lights | Romania | DB+JPI | 60.0 |
| PEDDB-3039 | Paterna, Barrio La Pinada | Spain | DB+JPI | 25.0 |
| BKL-06 | Zorrotzaurre (Bilbao – ATELIER) | Spain | JPI+A83 | 65.0 |
| PEDDB-2459 | Lund, Brunnshög district | Sweden | DB+JPI | 150.0 |

## 6. Önceki 16 sahalık doğrulamayla fark

Daha önceki sonuçlar (16/16 PED kentin medyanının üstünde, AUC 0,82) 16 sahalık bir kümeyle hesaplanmıştı. Bu kümenin:
- 7 sahası çekirdek kümede, 3 sahası genişletilmiş kümede;
- Helsinki mySMARTlife (Kalasatama) PED beyanı olmadığı için karşılaştırma kümesinde;
- **5 sahası (Seestadt Aspern, Lyon Confluence, Île de Nantes, Coronación, Rosendal) dört referans kaynağın hiçbirinde yok.**

Önceki bulgular yeni kümeyle yeniden hesaplanmadan tezde kullanılmamalıdır.

## 7. Sınırlılıklar

- Alan değerleri kaynakların kendi beyanıdır (ör. Münih Harthof 0,056 ha olarak kayıtlı ve tek bina sayıldı).
- Annex 83 vakaları envantere kent ve proje adına göre eşlendi; Espoo'da SPARCS'ın iki öncü bölgesi (Espoonlahti, Leppävaara) eşlendi, Kera eşlenmedi.
- 0,5 ha ve 1.000 ha eşikleri gerekçeli ama keyfidir; parametre olarak manifestte kayıtlı, değiştirilebilir.
- Saha konumu nokta düzeyindedir; sınır geometrisi hiçbir kaynakta yoktur.
