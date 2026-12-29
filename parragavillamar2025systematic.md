---
bibkey: parragavillamar2025systematic
baslik: "A Systematic Literature Mapping of Machine Learning for Handover Optimization in Cellular Networks"
okuma: tam-metin
rq: [1]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# parragavillamar2025systematic

## Tek cümlede
ML tabanlı HO optimizasyonu üzerine Scopus'ta (19 Eylül 2023 araması) 2 772 kayıttan 86 birincil çalışmayı seçip HO senaryosu, veri türü/kaynağı, ML türü, görev, HCP ve KPI açısından sınıflandıran sistematik literatür haritalaması (IEEE Access 13, 2025).

## Bize ilgisi
Kendi taramamızı konumlandırmak için ana karşılaştırma noktası. Bulguları: LTE %53.8, 5G %44.1; simüle veri %82.6, gerçek veri %11.6; RL %46.5 (en yaygın); HCP çalışmalarının %48.5'i TTT, %24.2'si HOM, %12.1'i CIO (Böl. V-I). Lehimize en önemli tespit (Böl. VI-B): RL'in 'çoğunlukla titiz karşılaştırmalı baseline ve ablasyon olmadan uygulandığı; gözlenen iyileşmenin öğrenme stratejisinden mi yoksa senaryo tasarımı ve parametre ayarından mı geldiğinin değerlendirilemediği' — bizim 'ayarlı sabit baseline' ve kalibrasyon-uyarlama ayrımı argümanımızın birebir karşılığı; ayrıca 3GPP eşiklerine karşı kıyaslama ve standart değerlendirme protokolü eksikliği vurgulanıyor. Kapsam farkı (bizim katkımız için): metinde 'testbed', 'srsRAN', 'OpenAirInterface', 'O-RAN', 'emülasyon', 'protokol yığını' terimleri hiç geçmiyor (grep, tam metin; 2026-10-22'de 'prototype', 'experimental platform', 'hardware', 'emulat*' de arandı, yok; 'real network' yalnız veri izleri bağlamında) — gerçek yazılım yığını/testbed boyutu bu haritalamada ayrı bir kategori olarak ele alınmıyor; sınıflama yalnız gerçek/sentetik veri. Sınırlılıkları: tek veritabanı (Scopus), arama Eylül 2023'te kesiliyor (2024-2026 O-RAN/testbed işleri dışarıda), birincil çalışma listesi bizim A kümemizle kısmen örtüşüyor.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | sistematik literatür haritalaması (ML ile HO optimizasyonu) |
| platform | uygulanamaz (ikincil çalışma) |
| gercek_yigin | uygulanamaz |
| kontrol_edilen | uygulanamaz |
| ogrenici | uygulanamaz (sınıflama: denetimli/denetimsiz/RL/hibrit) |
| hucre_ue | uygulanamaz |
| hiz | uygulanamaz |
| hizli_sonumleme | uygulanamaz |
| olcum_gurultusu_l3 | uygulanamaz |
| baseline_listesi | uygulanamaz |
| sabit_baseline_ayarli | uygulanamaz |
| mse_karsilastirma | uygulanamaz |
| adaptif_klasik_baseline | uygulanamaz |
| kazanc_ozeti | 2 772 -> 86 çalışma; simüle veri %82.6; RL %46.5; HCP içinde TTT %48.5; RL'de titiz baseline/ablasyon eksikliği |
| tohum_ga | uygulanamaz (Krippendorff alfa ≥0.75 ile çift kodlama) |
| kod_acik | çoğaltma paketi (yazarlara göre) |
| rq | RQ1 |

