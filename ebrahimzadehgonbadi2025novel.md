---
bibkey: ebrahimzadehgonbadi2025novel
baslik: "A novel Target-DQN model for handover control parameters optimization in ultra-dense cellular networks"
okuma: tam-metin
rq: [1, 2]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# ebrahimzadehgonbadi2025novel

## Tek cümlede
ÉTS Montréal yüksek lisans tezi (Ağustos 2025, danışman Z. Dziong): UDN'de TTT, Hys ve A3 offset'i ayarlayan, eylem uzayını 'arama yarıçapı' ile sınırlayan ve durumu kesinti olasılığı, hareket yönü/hızı ve hücre yüküyle tanımlayan Target-DQN (TDQN); 25 GHz mikro hücre (12 hücre, ISD 350 m, 160 UE) simülasyonunda Huawei'nin önerdiği 'en iyi uygulama' ayarına (TTT 320 ms, Hys 1 dB, A3 offset 0) karşı değerlendirme.

## Bize ilgisi
DİKKAT: kaynak_listesi'nde durumu 'dahil-dogrulanmadi' — künye doğrulanmadı ve hakemli makale değil (tez); çalışma kuralları gereği sentezde atıf almaz. İçerik olarak ilgili: A3 parametrelerini (TTT+Hys+offset) birlikte ayarlayan DQN, baseline üretici (Huawei) önerisi — 'operatör/üretici varsayılanı' baseline örneği ama senaryoya ayarlanmış değil. Bulgular: 5 km/h'de HO girişimi -%53, ping-pong -%87..-98, throughput +%6..10, kesinti olasılığı +%12 iyileşme; kazanç hız arttıkça azalıyor (40-80 km/h'de HOI -%7, PPHO -%41, throughput +%3) (Böl. 1.5.5, Şekil 1.13-1.14); yalnız TTT'yi optimize etmek üç parametreye yakın sonuç veriyor (Böl. 1.5.4) — TTT'nin bu senaryoda (Rayleigh + gölgeleme 4/7.8 dB, yüksek frekans) ana kaldıraç olduğu bulgusu. [DÜZELTME 2026-10-25: Önceki ifade kendi erken deneyimizi (Deney 12) karşıt kanıt olarak kullanıyordu; kuralımıza göre deneylerimiz henüz kanıt değil. Doğru bağlama: TTT'nin değeri kanaldaki hızlı dalgalanmaya bağlı olabilir; testbed kanalımız bu açıdan tanımlanmalı (tasarım gereksinimi).] Aşırı ayarlar (çok yüksek/düşük HCP) performansı bozuyor (Şekil 1.16). 30 dk simülasyon; tohum/GA belirtilmiyor. EK (kontrol 2026-10-25; sayılar doğrulandı): (1) Tez, aynı başlıkla IEEE Transactions on Vehicular Technology'ye GÖNDERİLMİŞ bir makaleye dayanıyor (tezin girişinde: Bölüm 1 bu makalenin içeriğidir); makale yayımlanırsa kaynak_listesi'nde yeniden doğrulama denenmeli. (2) Böl. 1.5.4 (SR = 3, 5 km/h): iki parametre birlikte → PPHO −%98 ya da −%73 (parametre çiftine göre), HOI −%43; tek parametre daha az iyileşme, ama yalnız TTT 'neredeyse karşılaştırılabilir'. Karmaşıklık parametre sayısıyla üstel arttığı için tek/iki parametre bir ödünleşim olarak sunuluyor. (3) Böl. 1.5.5: 10-20 km/h'de HOI ≈−%20, PPHO ≈−%62; RLF'de en fazla %3 kötüleşme (yani RLF biraz artıyor); throughput kazancı 5 km/h'de %6'dan 80 km/h'de ≈%3'e. (4) Baseline (Huawei önerisi) 'en iyi uygulama' olarak sunuluyor ama senaryoya göre taranmamış.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | HO parametre (TTT+Hys+A3 offset) ayarı |
| platform | özel sistem simülatörü (OSM tabanlı hareketlilik, 3GPP TR 38.901) |
| gercek_yigin | hayir |
| kontrol_edilen | TTT {0..5120 ms, 16 değer}, Hys, A3 offset; arama yarıçapı ile sınırlı ayrık eylem |
| ogrenici | Target-DQN (2 gizli katman) |
| hucre_ue | 12 mikro hücre, ISD 350 m, 40 hareketli + 120 durağan UE |
| hiz | 5, 10, 20, 40, 80 km/h (koşu başına sabit) |
| hizli_sonumleme | evet (Rayleigh, kesinti olasılığında; gölgeleme 4 LOS / 7.8 NLOS dB) |
| olcum_gurultusu_l3 | periyodik ölçüm raporlama (80 ms); L3 belirtilmiyor |
| baseline_listesi | Huawei önerisi (TTT 320 ms, Hys 1 dB, A3 offset 0); aşırı ayarlar |
| sabit_baseline_ayarli | hayir (üretici önerisi, senaryoya ayarlanmamış) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | 5 km/h: HOI -%53, PPHO -%87..98, thr +%6..10, OP +%12; 40-80 km/h: HOI -%7, PPHO -%41, thr +%3; yalnız TTT ≈ üç parametre (Şekil 1.10-1.14) |
| tohum_ga | belirtilmiyor |
| kod_acik | hayir |
| rq | RQ1,RQ2,RQ3 |

