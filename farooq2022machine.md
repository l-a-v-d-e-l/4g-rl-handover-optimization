---
bibkey: farooq2022machine
baslik: "Machine Learning Aided Holistic Handover Optimization for Emerging Networks"
okuma: tam-metin
rq: [1, 2]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# farooq2022machine

## Tek cümlede
SyntheticNET (gerçek ölçümlere kalibre edilmiş 3GPP simülatörü) ile üç katmanlı HetNet'te A3 (TTT, offset) ve A5 (TTT, eşik1, eşik2) parametrelerinin kenar kullanıcı RSRP'si, HO başarı oranı ve bantlar arası yük üzerindeki etkisini tarayan; KPI'ları XGBoost/RF vekil modelleriyle öğrenip SHAP ile yorumlayan ve çok amaçlı en iyi sabit ayarı benzetimli tavlamayla bulan çalışma (IEEE ICC 2022; arXiv 2202.02851v1).

## Bize ilgisi
'Veriyle en iyi sabit ayar' (kalibrasyon) çizgisinin bir örneği — RL değil, vekil model + global arama; 'kazancın büyük kısmı kalibrasyondan' örüntüsüyle aynı paradigma. İçerik bulguları: HOSR, A3 TTT ve offset büyüdükçe artıyor (Şekil 1, Böl. III); SHAP'e göre HOSR üzerinde en etkili parametre A3 TTT, kenar RSRP ve yükte etkisi küçük (Şekil 4) — A3 TTT'nin karışık hızlarda (3-240 km/h) sonuçları belirgin biçimde etkilediği bir senaryo (bizim düşük hız, sönümlemesiz testbed'imizin tersine). A3 ve A5 parametreleri birbirine bağlı; ayrı ayrı optimize etmek alt-optimal. SA, kaba kuvvete göre 14 kat hızlı, küçük optimallik kaybı (Tablo III). Sınırlılık: ICC sürümü 6 sayfa, sonuç tablosu sayıları kısıtlı; hızlı sönümleme belirtilmiyor (gölgeleme 6.9 dB); vekil model hatası (HOSR RMSE %3.33) optimizasyonu etkiliyor. EK (kontrol 2026-10-24): Tablo III: SA+XGBoost amaç değeri 0.8684 / 0.9380 / 0.9096 / 0.9011 (2500 iterasyon), kaba kuvvet 0.8878 / 0.9610 / 0.9375 / 0.9414 (35 574 iterasyon) — kayıp %2.2-4.3. 35 574 = 7 x 11 x 11 x 7 x 6, yani Tablo II'deki tam ızgara. '14 kat hızlı' iterasyon sayısı oranı (35 574 / 2500 ≈ 14.2); süre ya da simülasyon maliyeti değil. Kaba kuvvetin simülatör verisi üzerinde mi vekil model üzerinde mi yapıldığı açık yazılmamış; metin farkı 'ML tahmin hatası'na bağladığı için simülatör değerleri olduğunu düşünüyorum (tahmin) — o durumda tam ızgara zaten simüle edilmiş ve vekil modelin optimizasyona katkısı belirsiz. Kaç senaryonun/koşunun simüle edildiği, eğitim verisinin boyutu yazılmamış. HOSR = başarılı/(başarılı+başarısız) HO; az HO yapan ayarlar (büyük TTT/offset) HOSR'yi kolayca yükseltir — RLF/geç HO veya throughput ölçülmüyor, karşı ağırlık yalnız kenar RSRP.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | HO parametre (A3 TTT/offset + A5 TTT/eşikler) statik çok amaçlı optimizasyon |
| platform | SyntheticNET (kalibre 3GPP sistem simülatörü) + ML vekil modeller |
| gercek_yigin | hayir |
| kontrol_edilen | A3 TTT {64..640 ms}, A3 offset 0-10 dB (2 dB), A5 TTT, A5 eşik1/eşik2 -96..-116 dBm |
| ogrenici | XGBoost / RF vekil + benzetimli tavlama; SHAP |
| hucre_ue | 6+6 makro (1.7/2.1 GHz) + 12 küçük hücre (3.5 GHz), 2x2 km, 15 UE/km² |
| hiz | 3, 60, 120, 240 km/h (karışık) |
| hizli_sonumleme | belirtilmiyor (gölgeleme sigma 6.9 dB, CI çift eğimli yol kaybı) |
| olcum_gurultusu_l3 | belirtilmiyor |
| baseline_listesi | kaba kuvvet (tüm kombinasyonlar) |
| sabit_baseline_ayarli | evet (yöntem en iyi sabiti arıyor) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | SA+XGBoost kaba kuvvete göre >14 kat hızlı, küçük optimallik kaybı (Tablo III); HOSR A3 TTT/offset ile artıyor (Şekil 1) |
| tohum_ga | SA için 1000 MC; GA yok |
| kod_acik | hayir |
| rq | RQ1,RQ2 |

