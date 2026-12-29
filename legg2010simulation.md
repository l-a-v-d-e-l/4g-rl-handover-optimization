---
bibkey: legg2010simulation
baslik: "A Simulation Study of LTE Intra-Frequency Handover Performance"
okuma: tam-metin
rq: [3]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# legg2010simulation

## Tek cümlede
Huawei'nin TTI-saatli MATLAB LTE sistem simülatöründe (48 hücre, ISD 500 m, Ped-B hızlı sönümleme + 8 dB gölgeleme, L3 filtre K) A3 offset, TTT ve K'nin HO hata oranı ve HO sıklığı (MTBH) üzerindeki etkisini 1-50 m/s hızlarda tarayan temel çalışma (IEEE 2010).

## Bize ilgisi
A17 (TTT'nin rolü) ve headroom sorusu için çekirdek kanıt. (1) Offset, TTT ve K birbirinin yerine geçebiliyor: aynı HO hata oranını veren farklı kombinasyonlar yaklaşık aynı MTBH'yi veriyor; en iyi ile en kötü kombinasyon farkı yalnızca %10-20 (Özet, Böl. III-D, Şekil 7) — sabit parametre ayarının bile 'tavan'ı dar; headroom sorusu için önemli. (2) K=4 (L3 filtre belleği) varken MTBH TTT'ye duyarsız; K=0'da TTT'ye güçlü bağımlı (Böl. III-A, Şekil 5) — TTT'nin rolü L3 filtre ve hızlı sönümleme varlığına bağlı; testbed tasarımı için: sönümleme olmadan ve L3 filtre varken TTT'nin etkisi küçük kalabilir, bu yüzden kanal modeli ve L3 ayarı raporlanmalı. (3) 'K=4 + kısa TTT + görece büyük offset' çoğu durumda en iyiye yakın (Böl. III-D). (4) Hatalar ağırlıkla geç HO (Böl. III-B). (5) MRO için ~1 saatlik istatistik/1000'lerce HO gerekliliği (Böl. III-F). Sınırlılık: tek tohum/GA yok, düz çizgi hareket, tek hız/koşu, HO komutu modellenmemiş.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | HO parametre duyarlılık analizi (offset, TTT, K) |
| platform | TTI-saatli MATLAB sistem simülatörü |
| gercek_yigin | hayir |
| kontrol_edilen | offset 0-5 dB (1 dB), TTT 0/64/128/256 ms, K 0/4/6 (Şekil 7'de 10 kombinasyon; K=6 yalnız TTT 0/128) — statik tarama; K=0 için TTT bağımlılığı yalnız metinde (Şekil 5 yalnız K=4) |
| ogrenici | yok (statik tarama) |
| hucre_ue | 16 eNB x 3 = 48 hücre, ISD 500 m, wrap-around; 96 hareketli + 48 statik UE |
| hiz | 1, 5, 10, 20, 50 m/s (koşu başına tek hız) |
| hizli_sonumleme | evet (Ped-B; gölgeleme 8 dB) |
| olcum_gurultusu_l3 | L3 IIR filtre K (0/4/6) evet; ölçüm aralığı 50 ms, 7 PRB; ayrı ölçüm hatası modeli belirtilmiyor |
| baseline_listesi | parametre kombinasyonları arası karşılaştırma; DRA vs FRA1-3 (RRC kaynak tahsisi) |
| sabit_baseline_ayarli | çalışmanın kendisi sabit ayar taraması |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | Hedef HOF %1'de en iyi/en kötü kombinasyon MTBH farkı %15 (20 m/s), tüm hızlarda %10-20; 20 m/s'de en iyi {4 dB, 64 ms, K=4}; DRA, FRA'ya göre daha düşük HOF (Şekil 8: 0 dB'de ~%0.07 vs ~%0.3-0.6; 5 dB'de ~%1.5 vs ~%2.2-2.6) |
| tohum_ga | konfigürasyon başına >=1000 HO olayı; tohum/GA yok |
| kod_acik | hayir |
| rq | RQ3,RQ4 |

