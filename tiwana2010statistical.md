---
bibkey: tiwana2010statistical
baslik: "Statistical Learning-based Automated Healing: Application to Mobility in 3G LTE Networks"
okuma: tam-metin
rq: [2]
oncelik: C
tarih: 2026-12-03
dogrulama: tam-metin okumasi
---

# tiwana2010statistical

## Tek cümlede
IEEE PIMRC 2010 (Orange Labs, 6 sayfa). Ağ genelinde taranmış en iyi handover payıyla (HM = 6 dB) kötü çalışan bir hücrenin çevresindeki HM'ler, lojistik regresyonla kurulan bir modelle, çağrı engelleme şartı altında yerel olarak yeniden ayarlanıyor. 12 değerlendirmede yakınsıyor; sorunlu hücrenin engelleme oranı %9.52'den %4.73'e iniyor. Uyarlama değil kalibrasyon; mobilite sağlamlığı raporlanmıyor.

## Çıkarım
| Alan | Değer | Konum |
|---|---|---|
| Ortam | MATLAB yarı dinamik LTE simülatörü; 45 tek sektörlü eNB, ISD 1.5–2 km, 5 MHz; her değerlendirme 3300 s | Böl. V-A, Tablo I |
| Kanal | 128.1 + 37.6 log10(R km); gölgeleme 6 dB; hızlı sönümleme belirtilmiyor | Tablo I |
| Hareketlilik | %90 hareketli, 15 m/s | Tablo I |
| HO kuralı | P_j − P_i ≥ HM_ij + Hys (Hys = 0); TTT yok | Denk. 4 |
| Aranan | HM_sc (en bağlaşık komşu); diğer komşular Denk. 5 ile; HM_cj = HM_max − HM_jc | Böl. IV |
| Ölçüt | max ABR_c + Σ ω_j ABR_j s.t. BCR_j < %5 | Denk. 6–8 |
| Yöntem | Lojistik regresyon modeli + eniyileme, iteratif (5 başlangıç + 7 iterasyon) | Böl. II, IV, Tablo II |
| Baseline | Ağ geneli HM = 6 dB; [10]'da 0.05–12 dB, 0.15 dB adımla taranmış (PPR + BCR + DCR bileşiği) | Böl. V-A |
| Ayarlı mı? | Kısmen (başka yayında, başka ölçütle; ağ geneli tek sabit) | Böl. V-A |
| Ana sonuç | HM_sc → 5.4 dB; eNB 13 BCR %9.52 → %4.73; ABR +%2.79; NS1 +%2.51; iki halka +%3.51 | Böl. V-C, Tablo II |
| İstatistik | Yok; tek örnek hücre | — |

## Sınırlılıklar
- Kalibrasyon (yerel sabit tablo), uyarlama değil.
- Ping-pong ve DCR sonuçta yok; HM'ler asimetrik değişiyor (fiilen yük dengeleme).
- Tek benzetim, tek hücre; referans başka ölçütle seçilmiş.
- **Düzeltme (2026-12-03):** RQ2 kodlamasındaki "arıza senaryosu" ifadesi yanlış; ayrı bir arıza enjekte edilmiyor (Böl. V-B).

## Bize ilgisi
- Hücre (çifti) başına kalibrasyonun ağ geneli sabite karşı kazancı → zengin kalibrasyon baseline'ı (K6, GA / GWO) önemli.
- Kısıtlı formülasyon (yarar en büyük, başarısızlık şartı): Karar 3'e literatür benzeri.
- Örnek verimli model tabanlı arama (testbed değerlendirmeleri pahalı).
- Rehberli okuma: `sentez/rehberli_okuma_birebir.md` #61.

## Atıf için önerilen cümle (İngilizce)
> Tiwana et al. [tiwana2010statistical] start from a network-wide handover margin selected by a full sweep and re-tune the margins around one degraded cell with a logistic-regression model under a call-blocking constraint, bringing the cell's blocking rate from 9.52% to 4.73% in twelve evaluations; mobility-robustness metrics are not reported and no repeated runs are given.

## Snowballing adayları
- Tiwana ve ark., IFIP Wireless Days 2009 (ref. [10]): ağ geneli HM taraması; referansın asıl kaynağı.
- tiwana2014self (kaynakçada; aynı grup, bulanık Q-learning, aynı referans).
