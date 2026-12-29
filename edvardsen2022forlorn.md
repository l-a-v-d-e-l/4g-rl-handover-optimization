---
bibkey: edvardsen2022forlorn
baslik: "FORLORN: A Framework for Comparing Offline Methods and Reinforcement Learning for Optimization of RAN Parameters"
okuma: tam-metin
rq: [5]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# edvardsen2022forlorn

## Tek cümlede
Telenor Research'ün RL ajanlarını (SB3 A2C/PPO) her senaryo için çevrimdışı kara kutu optimizasyonla (Optuna TPE) bulunan en iyi sabit RAN ayarına karşı kıyaslamak üzere ns-3'e bağlı bir çerçeve (FORLORN) önerdiği; örnek olarak 3 eNB'nin iletim gücünü yük dengeleme için ayarladığı çalışma (ACM Q2SWinet 2022; arXiv 2209.13540v1).

## Bize ilgisi
Baseline disiplini için doğrudan model: RL'in performansı 'senaryo başına çevrimdışı optimize edilmiş en iyi sabit ayar' ile ölçülüyor — projede kurmayı planladığımız kıyaslamanın (en iyi sabit ayara karşı) literatürdeki modeli. Sonuç (Şekil 7, görüntüden): medyan PPO, 6 test senaryosunun 4'ünde en iyi Optuna ayarının altında (TS1 ~9.85 vs ~10.55; TS4 ~10.15 vs ~10.8; TS5 ~10.4 vs ~10.75; TS6 ~10.0 vs ~10.1, TS6'da varsayılan = ızgara = Optuna; 300 dpi görüntüden yeniden okundu), birinde eşit (TS3), yalnız birinde üstünde (TS2 ~10.8 vs ~10.1); RL denemeleri arasında büyük varyans (TS6'da bazı denemeler ~7.1'e düşüyor). Yazarlar 'RL çevrimdışı sonuçlarla rekabet edebiliyor' diyor — durağan senaryoda RL'in en iyi sabite ulaşmaktan öteye geçmediği, avantajının yalnız değişen koşullarda (UE'ler senaryolar arasında dolaşınca, Şekil 8) ortaya çıktığı yorumu öne çıkıyor; ancak değişen koşullardaki avantaj nicel olarak (döngü için en iyi tek sabit ayara karşı) gösterilmemiş. Problem HO değil (iletim gücü / yük dengeleme), A2-A4 RSRQ HO ns-3 varsayılanı; 3 eNB, 12 UE, 14 m/s; RL hiperparametreleri de Optuna ile ayarlanmış (adil karşılaştırma için olumlu). Kod bağlantısı verilmiş ('will be made available', github.com/tnresearch/forlorn); depo kontrol edilmedi. Özet RL'in durağan senaryolarda optimizasyonla 'match' ettiğini söylüyor; Şekil 7 medyanı 4/6'da altında (iddia-kanıt farkı). TS2'de RL Optuna'yı geçiyor: çevrimdışı arama gerçek optimumu kaçırabiliyor.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | RAN parametre (eNB iletim gücü) ayarı; RL'i çevrimdışı optimuma karşı kıyaslama çerçevesi |
| platform | ns-3 LTE + Stable-Baselines3 + Optuna |
| gercek_yigin | hayir |
| kontrol_edilen | 3 eNB iletim gücü (20-40 dBm), artımlı eylem (±Delta P) |
| ogrenici | PPO (seçilen), A2C; hiperparametreler Optuna ile |
| hucre_ue | 3 eNB (1000 m), 12 UE (kümeli yerleşim) |
| hiz | durağan veya 14 m/s |
| hizli_sonumleme | belirtilmiyor (ns-3 varsayılanları) |
| olcum_gurultusu_l3 | belirtilmiyor |
| baseline_listesi | varsayılan ayar, ızgara arama (125), Optuna TPE en iyi deneme (125) |
| sabit_baseline_ayarli | evet (senaryo başına çevrimdışı optimum) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | Medyan RL 6 senaryonun 4'ünde en iyi sabit ayarın altında, 1'inde eşit, 1'inde üstünde (Şekil 7); değişen konumlarda RL çevrimiçi uyum gösteriyor (Şekil 8) |
| tohum_ga | senaryo başına 100 RL değerlendirme denemesi (dağılım gösteriliyor) |
| kod_acik | bağlantı verilmiş ('will be made available'); depo kontrol edilmedi |
| rq | RQ2,RQ5 |

