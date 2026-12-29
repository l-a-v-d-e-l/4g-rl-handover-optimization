---
bibkey: nie2015enhanced
baslik: "An Enhanced Mobility State Estimation Based Handover Optimization Algorithm in LTE-A Self-organizing Network"
okuma: tam-metin
rq: [2, 3]
oncelik: A
tarih: 2026-10-20
dogrulama: tam-metin okumasi
---

# nie2015enhanced

## Tek cümlede
HetNet'te HO türüne göre ağırlıklandırılmış HO sayımıyla iyileştirilmiş hareketlilik durumu tahmini (EMSE) + HO türüne göre seçici TTT (M2P 120 ms, P2M 80 ms) + piko hücrede dinamik HM ayarı öneren; 3GPP MSE'li ve MSE'siz A3 referanslarıyla karşılaştıran kısa konferans makalesi (Procedia CS 52, ANT 2015).

## Bize ilgisi
RQ2 için önemli: 3GPP Rel-8 hız-bağımlı TTT ölçeklemesini (MSE; normal/orta/yüksek için ölçek 1/0.5/0.25, Denk. 1, Tablo 2) açıkça baseline olarak kullanan nadir çalışmalardan — 'MSE baseline'ı literatürde var ama nadir' iddiamızın kaynağı. kumar2025 ve alhammadi2020 bunu 'EMSE/Nie' olarak baseline alıyor. Kritik zaaf: algoritma HOF oranı %9 eşiğinin altına inince durduruluyor (Böl. 3, Tablo 2), raporlanan sonuçların hepsi ~%8.9 (10->8.9, 11.55->8.91, 12->8.95; Böl. 4.2) — yani 'iyileşme' büyük ölçüde hedef eşiğe ulaşmanın yansıması, optimum değil. Ping-pong ölçülmüyor (HOF'u düşürmek için TTT kısaltmak ping-pong'u artırabilir, raporlanmamış). Hızlı sönümleme, tohum, GA belirtilmiyor; sonuçlar yalnız şekillerde. EK (kontrol 2026-10-24, Şekil 7-8 görüntüden, ≈): Şekil 7'de her eğri HOF %9'un altına düştüğü adımda bitiyor (normal 2., orta 5., yüksek 7. adım) — durdurma eşiği doğrudan görülüyor. Şekil 8 (10 piko): Ref1 (MSE yok) normal ≈0.10, orta ≈0.21, yüksek ≈0.26; Ref2 (3GPP MSE) ≈0.10 / ≈0.115 / ≈0.12; öneri ≈0.089. Yani orta/yüksek hızdaki iyileşmenin büyük kısmı (≈0.21->0.115, ≈0.26->0.12) standart 3GPP MSE'den geliyor; önerinin MSE'ye ek katkısı ≈1-3 puan ve durdurma eşiğiyle sınırlı. Üç değişiklik (EMSE, HO türüne göre TTT, piko HM ayarı) birlikte veriliyor; ablation yok. Dört hızın (3/30/60/120 km/h) üç mobilite durumuna nasıl eşlendiği, UE sayısı, simülasyon süresi ve HOF tanımı yazılmamış.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | HO parametre (TTT ölçekleme + HM) hız ve HO türü bağımlı SON |
| platform | 3GPP yönergeli sistem simülasyonu (adı yok) |
| gercek_yigin | hayir |
| kontrol_edilen | TTT (HO türüne göre 160/120/80 ms x MSE ölçeği 1/0.5/0.25), piko kaynaklı HM (2 dB başlangıç, 0.5 dB adım) |
| ogrenici | yok (kural + EMSE) |
| hucre_ue | 19 makro site, makro başına 4 veya 10 piko; ISD 500 m |
| hiz | 3, 30, 60, 120 km/h |
| hizli_sonumleme | belirtilmiyor (LOS/NLOS yol kaybı) |
| olcum_gurultusu_l3 | belirtilmiyor |
| baseline_listesi | A3 sabit TTT (MSE yok), A3 + 3GPP MSE TTT ölçekleme |
| sabit_baseline_ayarli | hayir |
| mse_karsilastirma | evet (3GPP MSE) |
| adaptif_klasik_baseline | evet (MSE) |
| kazanc_ozeti | HOF: normal 10->8.9, orta 11.55->8.91, yüksek 12->8.95 (MSE referansına göre; %9 durdurma eşiğiyle çakışıyor) |
| tohum_ga | belirtilmiyor |
| kod_acik | hayir |
| rq | RQ2,RQ3 |

