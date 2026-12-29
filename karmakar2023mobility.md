---
bibkey: karmakar2023mobility
baslik: "Mobility Management in 5G and Beyond: A Novel Smart Handover With Adaptive TTT and Hysteresis Margin (Karmakar ve ark.)"
okuma: tam-metin
rq: [1, 2]
oncelik: A
tarih: 2026-10-20
dogrulama: tam-metin okumasi
---

# karmakar2023mobility

## Tek cümlede
LIM2: Kalman filtresiyle RSRP tahmini + SARSA ile hedef hücre seçimi + epsilon-greedy ile (TTT, histerezis) seçimi; ns-3 mmWave (26 GHz, 50 hücre, 150 m) simülasyonunda REM ve CMAB'a karşı throughput/PLR/HOF kazancı raporlanıyor (IEEE TMC 2023; okunan sürüm arXiv 2207.01706v1).

## Bize ilgisi
TTT+histerezis'i RL ile uyarlayan en çok atıf alan işlerden biri; ancak baseline'lar başka mekanizmalar (REM, CMAB), sabit/ayarlı A3 baseline'ı YOK — 'adaptif TTT ayarlı sabit ayarı geçer mi' sorumuza kanıt değil. Metodolojik zaaflar ciddi: her koşu 2 s (Tablo 2, Böl. 4) iken öğrenmenin yakınsaması ~70 s (Şekil 13a, Böl. 4.7) — raporlanan sonuçlar büyük olasılıkla keşif fazından; (rho,Delta) için Q-Table değeri Q_final RSRQ/RSRP'den hesaplanıyor, seçilen TTT/histerezisten bağımsız (Denk. 6, Böl. 3.5) — öğrenme sinyali parametrenin etkisini taşımıyor; Algoritma 1 satır 15-18'de epsilon mantığı metnin tersi; Tablo 2'de 'rho 0-30 dB' (rho=TTT); Şekil 11a (200 km/h HOF CDF'si çoğunlukla %6-10) ile Şekil 12b (200 km/h HOF ~%1.8) çelişiyor. Related Work'te 'adaptif TTT RL işleri tuned baseline kullanmıyor' iddiasının örneği olarak kullanılabilir.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | HO parametre (TTT+histerezis) + hedef hücre seçimi |
| platform | ns-3.33 + mmWave/5G NR modülü (simülasyon) |
| gercek_yigin | hayir |
| kontrol_edilen | hedef hücre (SARSA), TTT {0..5120 ms, 16 değer}, histerezis 0-30 dB (1 dB adım) |
| ogrenici | SARSA (tablo) + epsilon-greedy, Kalman filtresi; çevrimiçi, ayrı eğitim yok |
| hucre_ue | 50 gNB, hücre başına 10 UE (Poisson), r=150 m |
| hiz | 50-350 km/h (varsayılan 200) |
| hizli_sonumleme | ana senaryoda belirsiz (Tablo 2 'fading: Friis' — Friis sönümleme değil); gölgeleme metne göre MmWave3gppPropagationLossModel ile var (Böl. 4), Tablo 2 ise log-normal PL diyor (tutarsız); Böl. 4.8 ek deneyde Nakagami + V2V highway (1300 Hz Doppler) |
| olcum_gurultusu_l3 | simülasyonda ölçüm gürültüsü/L3 raporlanmıyor; Kalman modelindeki v_k varsayımdır |
| baseline_listesi | REM [OTFS, ref 6], CMAB [Yajnanarayana, ref 9] |
| sabit_baseline_ayarli | raporlanmıyor (baseline'ların TTT/histerezis değerleri verilmiyor) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | metin: throughput ~+%19 (REM), ~+%68 (CMAB) (Böl. 4.2, Şekil 7a) — hız belirtilmemiş; şekilden 200 km/h ~51/42/29 Mbps (~+%21/+%75), tüm hız ortalaması ~+%14/+%37 (400 dpi okuma); Tablo 3 (hücre geçiş hızı analizi, Şekil 8-9): REM'e göre +%16.83 thr, -%6.69 HO gecikmesi; 350 km/h HOF ~3.2 vs 3.3 (REM) (Şekil 12b) — REM'e karşı HOF farkı marjinal |
| tohum_ga | 100 koşu x 2 s ortalama; GA/hata çubuğu yok |
| kod_acik | hayir |
| rq | RQ1,RQ2,RQ3 |

