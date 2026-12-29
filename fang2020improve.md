---
bibkey: fang2020improve
baslik: "Improve Quality of Experience of Users by Optimizing Handover Parameters in Mobile Networks"
okuma: tam-metin
rq: [2, 5]
oncelik: C
tarih: 2026-12-04
dogrulama: tam-metin okumasi
---

# fang2020improve

## Tek cümlede
ACM CSAE 2020 (BUPT, 7 sayfa). Dinamik PSO, 21 hücrenin her biri için handover payını Vienna LTE-A sistem simülatöründe arıyor; amaç QoE'si düşük kullanıcılara ağırlık veren bir "genel QoE". İki ayarsız sabite (0 ve 4 dB) göre %4.6–6.2 kazanç raporlanıyor. Amaç fonksiyonu tekdüze değil; optimizasyon ve değerlendirme aynı izlerde.

## Çıkarım
| Alan | Değer | Konum |
|---|---|---|
| Ortam | Vienna LTE-A SLS; 7 eNB / 21 hücre; ≈ 105 kullanıcı ("107"); 2 GHz, 20 MHz, 40 dBm; Claussen sönümleme; TS 36.942 yol kaybı | Böl. 4, Tablo 1 |
| Hareketlilik | Hepsi 20 km/h, rastgele yönde sabit hız; sabit başlangıç noktaları | Tablo 1, Böl. 4 |
| Aranan | Hücre başına H ∈ [0, 5] dB (21 boyut); TTT yok | Denk. 7, 10 |
| Amaç | Qa = Σ wᵢQᵢ, wᵢ = (5 − Qᵢ) / Σ(5 − Qⱼ); servis başına QoE formülleri | Denk. 4–9 |
| Algoritma | DPSO (ω, c₁, c₂ üstel); parçacık ve iterasyon sayısı yok | Denk. 13–16, Alg. 1 |
| Baseline | H = 0 dB ("full"), H = 4 dB ("traditional") | Böl. 2.3, 4 |
| Ana sonuç | Qa +%6.22 / +%4.59; varyans 1.0368 / 1.1496 → 0.8895; QoE < 1.9: 1 / 0 → 0 | Şekil 6, Tablo 3 |
| İstatistik | Yok; ayrı test senaryosu yok | — |

## Sınırlılıklar
- Amaç tekdüze değil ((1, 5) → 1.0; (1, 4) → 1.6; bizim hesabımız).
- Aynı izlerde optimizasyon ve değerlendirme. Ayarlı sabit yok. Bütçe bilinmiyor. Tek hız.

## Bize ilgisi
- Metasezgisel kümesinde benzetimle fitness hesaplayan ikinci eser (Altman ile).
- Tasarım ilkeleri: amaç tekdüze olmalı (L / T tekdüze); ayrık değerlendirme tohumları (K7).
- Slayt 9 için 6 eserlik tablo rehberli okuma #67, Cevap 3'te.
- Rehberli okuma: `sentez/rehberli_okuma_birebir.md` #67.

## Atıf için önerilen cümle (İngilizce)
> Fang et al. [fang2020improve] tune a per-cell handover margin with a dynamic PSO whose candidates are scored in a system-level LTE simulator, reporting a 4.6–6.2% gain in a QoE-weighted objective over two untuned fixed margins; optimization and evaluation use the same user traces, and the swarm size and number of iterations are not reported.

## Snowballing adayları
- Marí-Altozano ve ark., "A QoE-driven traffic steering algorithm for LTE networks", IEEE TVT 2019 (ref. [11]); marialtozano2021service ile aynı grup.
