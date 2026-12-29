---
bibkey: vasudeva2017analysis
baslik: "Analysis of Handover Failures in Heterogeneous Networks With Fading"
okuma: tam-metin
rq: [3]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# vasudeva2017analysis

## Tek cümlede
HetNet'te makro-piko HO başarısızlığını eşmerkezli çember geometrisi + Bertrand paradoksu ile kapalı formda modelleyen, sönümlemeli durumu 3GPP uyumlu simülatörden çekilen tetik-konum histogramlarıyla yarı-analitik çözen çalışma; TTT (160/480 ms) ve L3 örnekleme periyodu Td (50-200 ms) etkisi 0-120 km/h'de (IEEE TVT 2017; okunan sürüm arXiv 1507.01586v1, 2015).

## Bize ilgisi
A17 için en net kanıtlardan biri: TTT'nin değeri sönümleme varken ortaya çıkıyor. Sönümlemesiz (Şekil 10-11) TTT=160 ms tüm hızlarda HF=0 ve ping-pong en fazla ~0.14; sönümlemeli (Şekil 12-13) düşük hızda bile MUE HF ~0.1 ve ping-pong TTT=160 ms'de ~0.5 (30 km/h), TTT=480 ms'de ~0.2 — yani hızlı sönümleme + gölgelemede TTT ping-pong'u ~0.3 mutlak azaltıyor. Testbed için tasarım gereksinimi: sönümleme ve gürültü olmadan TTT'nin işlevi ortaya çıkmaz. Kanal modeli eklenmezse sonuçlar 'sönümlemesiz rejim' olarak sınırlanmalı ve A17 açık kısıt olarak yazılmalı. Zaaflar: Böl. VI-A'daki '80 km/h'de Td 150->50 ms ile ~%10 iyileşme' iddiası Şekil 10a ile örtüşmüyor (150 ms eğrisi yok; 80 km/h'de HF ≤ ~0.03); %12.19 (VI-B) vs %12.16 (VII) tutarsızlığı; Şekil 12 başlığı 'no fading' diyor ama panel başlıkları fading; tohum/GA yok; tek piko geometrisi (R=64 m), en kötü durum başlangıç noktası.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | HO başarısızlığı analitik modeli (TTT, L3 Td, a) |
| platform | analitik + 3GPP uyumlu sistem simülatörü istatistikleri + MATLAB doğrulama |
| gercek_yigin | hayir |
| kontrol_edilen | TTT 40/80/160/480 ms, L3 katsayısı a 0/1/4, Td 50/100/(150)/200 ms — statik |
| ogrenici | yok |
| hucre_ue | makro + tek piko geometrisi (R=64 m, rm=50 m, rp=78 m); UE sayısı belirtilmiyor |
| hiz | ~2.5-120 km/h |
| hizli_sonumleme | evet (Case-3: gölgeleme + hızlı sönümleme; dağılım/parametre verilmiyor) ve sönümlemesiz karşılaştırma |
| olcum_gurultusu_l3 | L1 (40 ms x5) + L3 IIR filtre açıkça modelli; ayrı ölçüm hatası yok |
| baseline_listesi | parametre setleri arası; sönümlemeli vs sönümlemesiz; teori vs simülasyon |
| sabit_baseline_ayarli | uygulanamaz (statik analiz) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | Sönümlemeli 120 km/h'de Td 200->50 ms MUE HF ~0.41->0.29 (%12.19); sönümlemeli ping-pong TTT=160 ms ~0.5 vs 480 ms ~0.2 (30 km/h, Şekil 13); sönümlemesiz TTT=160 ms HF=0, TTT=480 ms 120 km/h'de HF ~0.33-0.40 (Şekil 10a); sönümlemesiz ping-pong 30 km/h'de ~0.03/~0.02 (TTT 160/480, Şekil 11); sönümlemeli 120 km/h HF TTT 160 ~0.16-0.27 vs TTT 480 ~0.29-0.41 (Şekil 12a); şekiller 200 dpi'dan yeniden okundu |
| tohum_ga | belirtilmiyor |
| kod_acik | hayir |
| rq | RQ3,RQ4 |

