---
bibkey: nguyen2020geometry
baslik: "Geometry-Based Analysis of Optimal Handover Parameters for Self-Organizing Networks"
okuma: tam-metin
rq: [2, 3]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# nguyen2020geometry

## Tek cümlede
A3 tetik ve RLF noktalarını Apollonius çemberleriyle modelleyip RLF ve ping-pong'u birlikte sıfırlayan bir 'optimal HO offset aralığı'nın varlık koşulunu ve sınırlarını türeten, ns-3 ile doğrulanan analitik çalışma; hız aralığı genişletir, sönümleme/girişim daraltır, TTT kaydırır (IEEE TWC 2020).

## Bize ilgisi
Headroom tartışması için doğrudan kanıt: Şekil 6'da simülasyonda RLF ve ping-pong'un ikisinin de %0 olduğu düz bir 'vadi' var (5 km/h, sigma 6 dB: [-3, 2] dB); sigma 0'da (log-normal bileşen yok; Rayleigh'in bu durumda kalıp kalmadığı metinde net değil, Böl. IV-A/D) vadi [-4, 4] dB'ye genişliyor, sigma 12 dB'de [-2, 1]'e daralıyor (Böl. IV-D, Şekil 8). Yani düşük hız + az sönümleme rejiminde doğru seçilmiş TEK bir sabit offset her iki hatayı da sıfırlıyor — uyarlamaya kalan pay ≈ 0 (headroom sorusu için önemli; testbed'de sönümleme yokken benzer bir rejim beklenebilir). Hız aralığı genişletiyor (20 km/h'de [-5, 9]), TTT aralığı kaydırıyor (160->480 ms: [-4, 9] -> [-2, 12]; Şekil 11b) — TTT ve offset yine yer değiştirebilir (legg2010 ile tutarlı). Optimal aralığın OLMADIĞI durum da var (Delta10=4 dB, Şekil 13): orada gerçek bir ödünleşim ve dolayısıyla uyarlama/öğrenme için alan oluşuyor — 'RL ne zaman işe yarar' sorusuna analitik bir ölçüt. Kontrol (2026-10-24): girişim (4/10 hücre) aralığı [-3,2] -> [-2,2] daraltıyor (Böl. IV-D, Şekil 9); düzensiz 10 hücrede simülasyon [-3,2], analiz [-2,2] (Şekil 12); yazarlar hızlı sönümlemenin uygun filtreyle büyük ölçüde süzülebileceğini not ediyor (Böl. IV-A). Sınırlılık: ISD 30 m (çok küçük hücre), 5-20 km/h, tohum/GA yok; 'analiz' eğrileri 0/%100 basamak fonksiyonu, 'yüksek doğruluk' yalnızca aralık sınırları için geçerli (Şekil 6); L3 filtre modellenmiyor.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | optimal HO offset aralığı analitik modeli |
| platform | analitik (Apollonius çemberleri) + ns-3 doğrulama |
| gercek_yigin | hayir |
| kontrol_edilen | Delta01 -14..14 dB (1 dB) taraması; TTT0 256 (160-480) ms, TTT1 512 ms, Delta10 2 (4) dB sabit |
| ogrenici | yok |
| hucre_ue | 2/4/10 küçük hücre, ISD 30 m (heterojen: 80 m); düzensiz 10 hücre saha düzeni |
| hiz | 5, 10, 20 km/h |
| hizli_sonumleme | evet (Rayleigh + log-normal sigma 0/6/12 dB) |
| olcum_gurultusu_l3 | L3 filtre modellenmiyor; ayrı ölçüm hatası yok |
| baseline_listesi | analiz vs ns-3 simülasyonu; offset taraması |
| sabit_baseline_ayarli | çalışma optimal sabit aralığı buluyor |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | Optimal aralık (RLF=PP=%0): 2 hücre 5 km/h [-3,2] dB; sigma 0: [-4,4], sigma 12: [-2,1]; 20 km/h: [-5,9]; TTT 160->480 ms: [-4,9]->[-2,12]; Delta10=4 dB'de aralık yok |
| tohum_ga | belirtilmiyor |
| kod_acik | hayir |
| rq | RQ3,RQ4 |

