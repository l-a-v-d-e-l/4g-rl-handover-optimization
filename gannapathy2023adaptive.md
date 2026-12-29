---
bibkey: gannapathy2023adaptive
baslik: "An Adaptive TTT Handover (ATH) Mechanism for Dual Connectivity (5G mmWave—LTE Advanced) during Unpredictable Wireless Channel Behavior"
okuma: tam-metin
rq: [3]
oncelik: A
tarih: 2026-10-20
dogrulama: tam-metin okumasi
---

# gannapathy2023adaptive

## Tek cümlede
LTE-A + 5G mmWave (28 GHz) ikili bağlantıda, merkezi LTE eNB'nin mmWave gNB'lerin SINR farkına göre TTT'yi [25, 150] ms arasında doğrusal olarak uyarladığı (HOM eşikleri 3/8 dB) kural tabanlı ATH mekanizması; ns-3 mmWave modülünde engel/sönümleme/Doppler içeren istatistiksel kanalda 3GPP geleneksel HO, Alhammadi, Kim (uyarlamalı TTT) ve en iyi bağlantı (BC) ile karşılaştırma (Sensors 2023).

## Bize ilgisi
Hızlı sönümleme + engel (blockage) altında TTT'nin rolüne doğrudan değinen klasik (RL olmayan) uyarlamalı TTT örneği — A17 için: sabit TTT taramasında (Şekil 8, 30/70/110 km/h, TTT 25-200 ms) kısa TTT yüksek HO olasılığı veriyor. DÜZELTME (2026-10-24): RLF makalede ölçülmüyor/çizilmiyor; 'uzun TTT RLF'yi artırır' yalnız atıfla ([32]) söylenen bir iddia. Şekil 9'da gecikme en düşük en uzun TTT'de (30 km/h: 25 ms'de 7.17 ms, 200 ms'de 6.13 ms) — yani gösterilen verilerde uzun TTT'nin bedeli görünmüyor; ödünleşim iddiası kısmen kanıtsız. Karşılaştırma: dijital ışın biçimlemede gecikme ATH 1.5 ms vs Alhammadi 4.2, Kim 5.1, Geleneksel 6.66, BC 8.66 ms; PDCP throughput 450 vs 420/414/397/369 Mbps (Şekil 10-11, görüntüden). Baseline'larda 'geleneksel 3GPP' sabit TTT'nin hangi değerle ayarlandığı belirsiz; ayarlı sabit TTT yok. Tohum/GA yok; metin MDPI düzeni nedeniyle tekrar/bozuk. Tablo 3: UE hızı 20 km/h, TTTmax 150 ms, TTTmin 25 ms, HOmax 8 dB, HOmin 3 dB.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | HO parametre (TTT) SINR-bağımlı kural tabanlı uyarlama, ikili bağlantı |
| platform | ns-3 (mmWave/EN-DC modülü, 3GPP istatistiksel kanal) |
| gercek_yigin | hayir |
| kontrol_edilen | TTT [25,150] ms (SINR farkına göre doğrusal), HOM eşikleri 3-8 dB |
| ogrenici | yok (kural, Denk. 6) |
| hucre_ue | LTE makro + mmWave gNB'ler (sayı belirtilmiyor) |
| hiz | 20 km/h (karşılaştırma); 30/70/110 km/h (sabit TTT taraması) |
| hizli_sonumleme | evet (zamanla değişen kanal matrisi, sönümleme, Doppler, engel) |
| olcum_gurultusu_l3 | SRS tabanlı SINR ölçümü; L3 belirtilmiyor |
| baseline_listesi | 3GPP geleneksel HO, Alhammadi HO, Kim uyarlamalı TTT, Best Connection |
| sabit_baseline_ayarli | hayir (geleneksel HO'nun ayarı belirsiz) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | evet (Alhammadi, Kim) |
| kazanc_ozeti | Dijital ışın biçimlemede gecikme 1.5 ms (diğerleri 4.2-8.66 ms), PDCP throughput 450 Mbps (diğerleri 369-420) (Şekil 10-11) |
| tohum_ga | belirtilmiyor |
| kod_acik | hayir |
| rq | RQ3 |

