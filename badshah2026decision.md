---
bibkey: badshah2026decision
baslik: "Decision‐Stability and Regret Diagnostics for Reinforcement Learning Based Handover in Vehicular Mobility"
okuma: tam-metin
rq: [5]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# badshah2026decision

## Tek cümlede
Araçsal HO için hareketlilik, kanal ve BS kaynak durumunu gözleyen actor-critic ile BS seçen ve değerlendirmeyi ortalama ödül yerine anlık en iyi sinyali seçen 'oracle'a göre pişmanlık ve karar kararlılığı ölçütleriyle yapan çalışma (IET Communications 2026; DriveNetSim, 50 km yol, 10 BS).

## Bize ilgisi
Katkısı yöntemsel: RL HO değerlendirmesinde ortalama metriklerin kararsız kararları gizlediğini savunup karar başına pişmanlık / sıfır olmayan pişmanlık oranı (~0.05-0.30, ort. ~0.16) ve gecikme ayrıştırması öneriyor — bizim 'RL'i nasıl değerlendirmeliyiz' (RQ2 rigor) tartışmasına bir ölçüt adayı. Ancak kanıt değeri zayıf: tek karşılaştırma noktası kararlılığı ve sıkışıklığı yok sayan miyop 'oracle' (Böl. 3.6.1; yazarlar bunun konuşlandırılabilir politika olmadığını kabul ediyor) — standart A3/TTT veya başka bir HO baseline'ı yok; sonuçlar medyan RSSI -72 vs -74 dBm (oracle) gibi betimleyici; senaryo çok basit (50 km düz yol, ISD 5 km, 30 m/s ±%20, yol kaybı üssü 2.0, 1 s karar adımı); hızlı sönümleme/L3 belirtilmiyor; tohum/GA yok. Doğrudan BS seçimi, A3 parametresi değil. EK (kontrol 2026-10-24): (1) MANTIKSAL ÇELİŞKİ: oracle, aynı durumda RSS'i en büyük BS'yi seçiyor (Denk. 27, Böl. 3.6-3.7; 'aynı kanal modeli ve hareketlilik durumu'). Bu durumda oracle'ın RSSI'si her noktada politikanınkinden ≥ olmalı, dolayısıyla medyanı da ≥ olmalı; ama politikanın medyanı −72 dBm, oracle'ınki −74 dBm (Böl. 4.2.2, Şekil 3b). Ya dağılımlar farklı örneklerden ya da tanım farklı; açıklanmıyor. (2) Böl. 4.2.4'te 'çoğu araç için 500 kararda 15'in altında' pişmanlık olayı (≤ %3) deniyor; aynı bölümde sıfır olmayan pişmanlık oranı 0.05-0.30, ortalama ≈0.16 (500 kararda ≈80) — pencere tanımları farklı olabilir, ama iki sayı uyumsuz görünüyor (emin değilim). (3) SNR 20-100 dB aralığında raporlanıyor (Şekil 4c); 20 MHz'de gürültü ≈ −101 dBm iken 100 dB SNR ≈ −1 dBm alınan güç demek; fiziksel olarak çok yüksek (RSSI aykırı değerleri −40 dBm'in üstünde). (4) Dairesel otoyol 50 km, 10 BS, ISD 5 km, 5.9 GHz, 20 MHz, 20 dBm, yol kaybı üssü 2.0, karar adımı 1 s; eğitim 2000 karar turu, öğrenme oranı 1e-3; araç sayısı yazılmamış. HO sayısı / ping-pong sayısal olarak raporlanmıyor ('uzak istasyonlar arasında ani salınım gözlenmedi' nitel). Yayın: IET Communications 2026, DOI 10.1049/cmu2.70159.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | doğrudan HO kararı (araçsal BS seçimi) + pişmanlık tabanlı değerlendirme çerçevesi |
| platform | DriveNetSim (özel simülatör) |
| gercek_yigin | hayir |
| kontrol_edilen | hizmet veren BS seçimi (1 s adım) |
| ogrenici | actor-critic |
| hucre_ue | 10 BS, ISD 5 km, 50 km yol; araç sayısı belirtilmiyor |
| hiz | 30 m/s ±%20 (doğrusal) |
| hizli_sonumleme | belirtilmiyor (log-mesafe yol kaybı, üs 2.0) |
| olcum_gurultusu_l3 | belirtilmiyor |
| baseline_listesi | miyop oracle (anlık en iyi sinyal) |
| sabit_baseline_ayarli | hayir |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | Medyan RSSI -72 vs -74 dBm (oracle); sıfır olmayan pişmanlık oranı 0.05-0.30 (ort. ~0.16); kablosuz gecikme <~120 ms, HO gecikmesi <2 ms |
| tohum_ga | belirtilmiyor |
| kod_acik | hayir |
| rq | RQ2,RQ5 |

