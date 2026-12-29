---
bibkey: munoz2013potential
baslik: "On the Potential of Handover Parameter Optimization for Self-Organizing Networks"
okuma: tam-metin
rq: [2, 3]
oncelik: A
tarih: 2026-10-20
dogrulama: tam-metin okumasi
---

# munoz2013potential

## Tek cümlede
57 hücreli MATLAB LTE sistem simülatöründe HOM ve TTT için yük (%50/65/80) ve hız (3/10/50 km/h) bazında duyarlılık analizi yapıyor, TTT'yi değiştirmenin TTT = 100 ms'ye göre fayda sağlamadığını buluyor ve HOM'u epoch başına ayarlayan bir bulanık mantık denetleyicisi (FLC) öneriyor; FLC'nin operatör CDR hedefine (~%5) yakınsadığını gösteriyor.

## Bize ilgisi
RQ2/RQ3 için çekirdek. (1) TTT bulgusu bizimkiyle uyumlu (§IV-C, §V), AMA yalnızca σ = 0 (ölçüm hatasız) ve 100 ms zaman çözünürlüğünde test edilmiş (Tablo II): en küçük TTT tek bir simülasyon adımı, hızlı sönümleme 100 ms'de bir örnekleniyor. Ölçüm hatası (Şekil 13) HOR'u 1,2 → ~4,5'e çıkarıyor ve yazarlar 'bu durumda TTT artırılabilir' diyor, fakat gürültülü koşulda TTT taranmamış → A17 hipotezimiz için test edilmemiş boşluk. (2) Şekil 14: FLC noktaları statik HOM tarama eğrisinin üzerinde/yanında; denetleyici statik Pareto sınırını aşmıyor, CDR hedefine karşılık gelen noktayı otomatik buluyor. 'Kazanç' (CDR %15→%5) kötü başlangıç noktasına (HOM = 8 dB) göre. Bu, 'kazancın büyük kısmı kalibrasyondan, uyarlamanın ek payı küçük' örüntüsünün 2013'teki erken örneği; Related Work'te bu şekilde konumlandırılmalı. Kontrol (2026-10-24): Optimizasyon düzeyi karşılaştırması (Şekil 11-12): ağ geneli ve hücre çifti düzeyi benzer CDR (~%5) veriyor; hücre düzeyi en kötü (%10-15 CDR, simetrik marj sağlanamıyor) — 'global mi hücre başına mı' sorumuz için doğrudan veri: hücre çifti düzeyi ortalamayı değil yalnızca salınımı iyileştiriyor. Ölçüm hatası σ değerleri (0; 0,1; 0,25) için birim metinde açık değil; dB ise çok küçük bir gürültü. Epoch = 1000 adım = 100 s ağ zamanı (Böl. IV-A). (3) Karışık hız simüle edilmemiş (yazarlar bunu açıkça belirtiyor), MSE ya da adaptif baseline yok, tohum/GA yok.

## Tam metin analizi (2026-10-21)
| Alan | Değer |
|---|---|
| problem_turu | HO parametre optimizasyonu (MRO/SON) |
| platform | MATLAB dinamik LTE sistem seviyesi simülatörü |
| gercek_yigin | hayır |
| kontrol_edilen | HOM (= CIO, simetrik, hücre çifti düzeyinde), 0–12 dB; TTT 100 ms sabit; Hys = 0 |
| ogrenici | Takagi–Sugeno bulanık mantık (elle kural; öğrenme yok) |
| hucre_ue | 57 hücre (19 site), Poisson ses çağrıları (yük %50/65/80) |
| hiz | 3, 10, 50 km/h (her koşulda tek hız; karışık yok) |
| hizli_sonumleme | evet (EPA), ancak 100 ms zaman çözünürlüğü |
| olcum_gurultusu_l3 | yalnızca FLC deneyinde Gauss RSRP hatası σ ∈ {0; 0,1; 0,25}; L3 filtre yok (100 ms raporlama) |
| baseline_listesi | statik HOM ve TTT taramaları; FLC kural tabanı ve optimizasyon düzeyi varyantları |
| sabit_baseline_ayarli | evet (tam tarama eğrisi referans olarak gösteriliyor) ama kazanç kötü başlangıç noktasına göre raporlanıyor |
| mse_karsilastirma | hayır |
| adaptif_klasik_baseline | hayır (yalnızca kendi FLC varyantları) |
| kazanc_ozeti | FLC statik Pareto sınırını aşmıyor; CDR hedefine karşılık gelen noktayı otomatik buluyor (Şekil 14). Ceza P: %80 yükte RB3 %10,74 (Tablo III) |
| tohum_ga | yok |
| kod_acik | yok |
| rq | 2;3 |

