---
bibkey: yang2022graphho
baslik: "GraphHO: A Graph-based Handover Optimization System for Cellular Networks"
okuma: tam-metin
rq: [1, 3, 5]
oncelik: B
tarih: 2026-12-04
dogrulama: tam-metin okumasi
---

# yang2022graphho

## Tek cümlede
ISWCS 2022 (Huawei Noah's Ark). Hücre çifti CIO'ları için graf tabanlı (primal–dual GCN) bir ödül modeli öğreniliyor ve bağlamsal haydut olarak, KPI şartları ve uzman güvenlik kurallarıyla günlük optimize ediliyor; sonra canlı bir operatör ağında uygulanıyor. Simülatör sonucu iyimser olabilir. Canlı ağda hedef ölçüt ve handover başarısızlıkları raporlanmıyor.

## Çıkarım
| Alan | Değer | Konum |
|---|---|---|
| Problem | Hücre çifti CIO; "handover rekabeti" (ping-pong / geç HO) | Böl. II, Şekil 1 |
| Formülasyon | Graf üzerinde bağlamsal haydut; a* = argmax E[r] | Böl. III-A |
| Ödül modeli | PD-GCN (primal / dual graf); R² 0.9839 | Böl. III-B, Tablo I |
| Optimizasyon | MADS, KPI şartlarıyla (ör. ping-pong değişimi < %5) | Böl. III-E |
| Güvenlik | Karma politika; uzman kuralları: ardışık değişim ≤ 5 dB, CIO ∈ [−12, 12] dB | Böl. III-D |
| Gürültü | Zamanla azalan ağırlıklı ödül şekillendirme | Denk. 6 |
| Hedef ölçüt | LUR (kenar, < 10 Mb/s kullanıcı oranı) | Böl. IV |
| Simülatör | Toplanan veriden (CIO −5…+5 dB rastgele keşif) operatörle kurulmuş; kuruluşu yazmıyor | Böl. IV |
| Baseline | Operatörün mevcut CIO'ları ("not a trivial baseline"), haydutlar (UCB-MLP, ε-MLP, UCB, ε-greedy) | Böl. IV-B |
| Ana sonuç | Simülatörde LUR +%9.09; canlı ağda hücrelerin %60'ında PRB %20 → %32, daha dengeli kullanıcı, daha yüksek indirme hızı | Şekil 3–5 |
| Ölçek | 1327 hücre / 2496 CIO (Böl. IV giriş) vs 2100 hücre (Böl. IV-C) | — |
| İstatistik | Yok; kontrol grubu yok | — |

## Sınırlılıklar
- Simülatör ödül modelinin verisinden (döngüsellik riski).
- Canlı ağda LUR, HOF ve ping-pong yok. Ölçek tutarsızlığı. Önce / sonra.

## Bize ilgisi
- Karar 3'e endüstriden destek: KPI'lar şart olarak.
- Testbed'de eylem güvenliği (en büyük değişim sınırı) için örnek; joseph #68 ile birlikte.
- D2'deki bandit ucunun endüstriyel örneği.
- Rehberli okuma: `sentez/rehberli_okuma_birebir.md` #69.

## Atıf için önerilen cümle (İngilizce)
> Yang et al. [yang2022graphho] learn a graph-based reward model for per-cell-pair CIOs and optimize it daily as a contextual bandit with KPI constraints and expert safety rules in a live operator network; the live evaluation reports load and throughput distributions but neither the target metric nor handover failures, and has no control group.

## Snowballing adayları
- Audet ve Dennis 2006, MADS (ref. [14]); kısıtlı, türevsiz optimizasyon. GA / GWO'ya alternatif bir doğrudan arama yöntemi olarak bilgi.
- Wang ve ark. ICC 2018 (A3C ile HO), Xu ve ark. ICC 2019 (DRL yük dengeleme) (ref. [12]–[13]).
