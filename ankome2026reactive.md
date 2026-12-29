---
bibkey: ankome2026reactive
baslik: "Reactive to Predictive Mobility Management: A Systematic Review of ML-Driven Handover Optimization in 5G and Beyond"
okuma: tam-metin
rq: [1]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# ankome2026reactive

## Tek cümlede
5G ve ötesinde ML tabanlı HO optimizasyonunu (klasik, ML, RL, federe öğrenme, SDN) PRISMA 2020 ile 6 veritabanı + Google Scholar ve atıf takibiyle (2010-2025; 429 kayıt -> 49 çalışma) tarayan, kalite değerlendirmesi yapan ve FL + SDMN yönünü öneren anlatısal sistematik derleme (MAKE 8:133, 2026, MDPI).

## Bize ilgisi
İkinci karşılaştırma derlemesi; bizim taramamızdan çok daha küçük (49 çalışma; biz 761 dahil, 47 çekirdek). Lehimize tespit (Böl. 3.5): sonuçlar çoğunlukla 'makaleye özgü baseline'lara göre yüzde iyileşme olarak raporlanıyor; baseline'lar ağ yoğunluğu, hareketlilik ve temel HO algoritmasında farklı olduğundan iyileşmeler birleştirilemiyor — standart baseline yokluğu meta-analizi imkânsız kılıyor. Kanıt kalitesi simülasyon ağırlıklı, gerçek veri sınırlı. Kapsam farkı: tam metinde 'testbed', 'srsRAN', 'OpenAirInterface', 'emülasyon', 'protokol yığını' hiç geçmiyor; O-RAN yalnız gelecek yön ve birkaç xApp örneği olarak anılıyor (Böl. 6) — gerçek yığın üzerinde A3 parametre ayarı boyutu ele alınmıyor. Odak bizden farklı: gizlilik/FL/SDN mimarisi. Kontrol (2026-10-24): PRISMA sayıları iç tutarsız (406+14=420, metin 429; 336-258=78, metin 64; 64-21=43, metin 49; Böl. 3.2); tarama ve veri çıkarımı tek kişi, protokol önceden kaydedilmemiş (Böl. 3, 3.3); özette 'yapılandırılmış kalite değerlendirmesi' deniyor ama Böl. 3.3'te bir puanlama çerçevesi bulamadım; [39] AHO (kumar2025advanced, güvenilmez bulduğumuz eser) sonuçlarını eleştirisiz aktarıyor (Böl. 4.5.1); Eğilim 1'de eşik ayarının 'günümüz uygulamalarında yetersiz kaldığı' yorumu var (Böl. 5.2) — bizim headroom bulgularımızla gerilimli, kanıtı gösterilmiyor; RL ödül tasarımının elle ve keyfi yapıldığı tespiti (Böl. 5.3) bizim için yararlı. Sınırlılıklar: arama dizgileri genel ('handover optimization' vb.), Google Scholar ve kurum kütüphanesi dahil — tekrarlanabilirliği düşük; tarama tarihi ayrıntısı sınırlı; MDPI dergisi.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | sistematik derleme (anlatısal sentez) — ML/RL/FL/SDN tabanlı HO |
| platform | uygulanamaz (ikincil çalışma) |
| gercek_yigin | uygulanamaz |
| kontrol_edilen | uygulanamaz |
| ogrenici | uygulanamaz |
| hucre_ue | uygulanamaz |
| hiz | uygulanamaz |
| hizli_sonumleme | uygulanamaz |
| olcum_gurultusu_l3 | uygulanamaz |
| baseline_listesi | uygulanamaz |
| sabit_baseline_ayarli | uygulanamaz |
| mse_karsilastirma | uygulanamaz |
| adaptif_klasik_baseline | uygulanamaz |
| kazanc_ozeti | 429 kayıt -> 49 çalışma; meta-analiz heterojen baseline ve metrikler nedeniyle yapılamıyor; kanıt simülasyon ağırlıklı |
| tohum_ga | uygulanamaz (kalite değerlendirme çerçevesi) |
| kod_acik | uygulanamaz |
| rq | RQ1 |

