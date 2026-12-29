---
bibkey: weng2026hybrid
baslik: "Hybrid metaheuristic approaches for handover optimization in intelligent controller (RIC) O-RAN: A multi-metric evaluation of GWO, SA, PSO, and HHO variants"
okuma: tam-metin (Journal Pre-proof sürümü)
rq: [2, 5]
oncelik: A
tarih: 2026-12-03
dogrulama: tam-metin okumasi
---

# weng2026hybrid

## Tek cümlede
Array 2026 (Elsevier, açık erişim; okunan: Journal Pre-proof, 35 sayfa). TTT, Hys ve CRE için GWO, SA, PSO, HHO ve GWO–SA melezleri, sabit bir veri kümesi üzerinde elle yazılmış analitik bir vekil fonksiyonla karşılaştırılıyor. Bütün popülasyon tabanlı yöntemler aynı noktayı buluyor. Önerilen varyantın %0.036'lık "anlamlı" üstünlüğü yaklaşık iki kat bütçeden geliyor ve Holm düzeltmesiyle GWO'ya karşı kayboluyor (bizim hesabımız).

## Çıkarım
| Alan | Değer | Konum |
|---|---|---|
| Ortam | Python / Colab; 7 hücre, 1000 × 1000 m, 50 UE, 300 s → 15 000 örnek; 3.5 GHz; gölgeleme 6 dB; Manhattan, 3–80 km/h | Böl. 4.1, Tablo 1 |
| Aranan | x = [TTT, Hys, CRE]; ağ geneli tek ayar | Böl. 3.3 |
| Fitness | J(x) = w₁DR_proxy + w₂PPR_proxy + w₃HO_proxy + 5 ceza; **analitik vekil** (üstel / sigmoid; katsayılar elle); **ağırlıklar ve ceza tanımları verilmiyor** | Denk. 10–20 |
| Şart işleme | Yok (ağırlıklı ceza) | Denk. 10 |
| Algoritmalar | GWO / PSO / HHO 20 × 50; SA 50; GWO–SA (her iter., sonda); tuned 30 × 70 + 50 SA | Tablo 2, Alg. 1–3 |
| Sonuç | Hepsi TTT ≈ 1.92 s, Hys ≈ 8.14 dB, CRE ≈ 0; en küçük J = 0.085671 (hepsinde); tuned ort. 0.085692 vs GWO 0.085723 (%0.036) | Tablo 3–6 |
| İstatistik | 20 koşu, %95 GA, Wilcoxon (düzeltmesiz); Holm ile tuned–GWO farkı anlamsız (bizim hesabımız) | Tablo 6–7, 12 |
| Referans | Sabit / 3GPP / tarama referansı yok | — |
| Tutarsızlık | Böl. 4.5.1–4.5.4 metni tablolarla çelişiyor (Hys ≈ 3, CRE ≈ 3 dB vs tablo 8.14 / 0); T₀ 5.0 (Tablo 2) vs 1.0 (metin) | Böl. 4.5, Tablo 2 |

## Sınırlılıklar
- Fitness benzetim değil; problem kolay; bütçe eşit değil; referans yok; metin–tablo çelişkisi.

## Bize ilgisi
- Bütçe: GWO ≈ 1000 değerlendirme > bizim ≈ 270 noktalık (A3, TTT) tam taraması. GA / GWO'nun değeri testbed'de (sınırlı bütçe) ve büyük uzayda (K6). Ana depo §1.8 ile tutarlı.
- Eşit bütçe kuralı (iletilecekler K9).
- GWO + Deb kuralı için kaynak değil; kaynak açığı sürüyor (kayıtlı arama gerekli).
- Rehberli okuma: `sentez/rehberli_okuma_birebir.md` #63.

## Atıf için önerilen cümle (İngilizce)
> Weng et al. [weng2026hybrid] compare GWO, SA, PSO, HHO and GWO–SA hybrids for tuning TTT, hysteresis and CRE, but evaluate candidates with an analytical surrogate rather than simulation; all population-based methods reach the same configuration, the reported 0.036% gain of the proposed variant comes with roughly twice the evaluation budget, and no standard or fixed reference configuration is included.

## Snowballing adayları
- Kaynakçasındaki O-RAN / RIC handover çalışmaları bu okumada taranmadı; gerekirse ayrıca bakılır.
