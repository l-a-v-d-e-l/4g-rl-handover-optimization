---
bibkey: joseph2020big
baslik: "Big Data Enabled Mobility Robustness Optimization for Commercial LTE Networks"
okuma: tam-metin
rq: [1, 3]
oncelik: B
tarih: 2026-12-04
dogrulama: tam-metin okumasi
---

# joseph2020big

## Tek cümlede
IEEE WCNC 2020 (Elisa / Aalto). Ticari bir LTE ağında ≈ 1000 hücrelik veri, handover sorunlarının hücre çiftine özgü olduğunu gösteriyor. Kural tabanlı bir algoritma hücre çifti CIO'larını ±1 dB (tek adım) değiştirip ağa yüklüyor. Önce / sonra kıyasında handover kaynaklı RLF iki haftada %40'a kadar düşüyor, geç handover için ayarlanan çiftlerde ping-pong artıyor. Kontrol grubu yok.

## Çıkarım
| Alan | Değer | Konum |
|---|---|---|
| Ortam | Ticari LTE ağı (Elisa, Finlandiya), bir hücre kümesinde canlı uygulama; analiz ≈ 1000 hücre | Böl. III-B, IV |
| Aranan | Hücre çifti CIO, ±1 dB, tek adım; ağ geneli A3 ofseti 3 dB | Böl. III-C, Alg. 1 |
| Kural | RLF, erken, geç oranı eşikleri %5; N_min = 1000 handover | Alg. 1, Böl. IV |
| Ölçütler | Erken / geç handover oranı, "RLF oranı" = (erken + geç) / toplam HO, ping-pong oranı | Böl. III-C, IV |
| Ana sonuç | RLF −%40'a kadar (2 hafta); geç > −%50, erken −%45; erken ayarlananlarda geç 0.03 → 0.045; geç ayarlananlarda ping-pong arttı; gözlem süresi etkisi (1 gün < %10, 1 hafta ≈ %15, 20 gün ≈ 2 kat) | Özet; Şekil 4–8; Böl. V |
| Değerlendirme | Önce / sonra, optimize edilen çiftlerin ortalaması; kontrol grubu yok; çift sayısı yok | Böl. IV |
| Öğrenme | Yok (kural tabanlı; RQ2 G1 dışı) | Böl. III |

## Sınırlılıklar
- Kontrol grubu yok; eşik aşımıyla seçim ve önce / sonra ölçüm ortalamaya dönüşe açık (bizim çıkarımımız).
- Kapsam bilgisi eksik; diğer hücrelere etki yok; istatistik yok.

## Bize ilgisi
- Gerçek veride sorunlar hücre çiftine özgü → K6'ya dayanak.
- Seyrek olay istatistiği: uzun gözlem gerekiyor → yeterli bölüm, olay tabanlı GA, ε düzeyi başına örneklem büyüklüğü hesabı (öneri).
- Geç ↔ ping-pong ödünleşimi (ana depo §1.4'e destek). Operatörde ihtiyatlı, tek adımlı değişiklik (D2 ile aynı yön).
- Operatörün ağ geneli A3 ofseti 3 dB (ε referansımızın ofset kısmı için tek bir örnek).
- Rehberli okuma: `sentez/rehberli_okuma_birebir.md` #68.

## Atıf için önerilen cümle (İngilizce)
> Joseph et al. [joseph2020big] deploy a rule-based, cell-pair CIO adjustment in a commercial LTE network and report up to 40% fewer handover-related RLFs within two weeks, with increased ping-pong for pairs tuned against late handovers; the evaluation is a before/after comparison of the selected cell pairs without a control group.

## Snowballing adayları
- Laakso ve ark., "SONS3: A network data driven simulation framework for MRO", VTC 2019 (ref. [10]; aynı operatör çizgisi, gerçek veriyle beslenen simülasyon).
- Viering ve ark. 2011 (ref. [4]; klein #62'de de var).
