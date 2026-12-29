---
bibkey: colin2018parallel
baslik: "Parallel Contextual Bandits in Wireless Handover Optimization"
okuma: tam-metin
rq: [5]
oncelik: A
tarih: 2026-10-20
dogrulama: tam-metin okumasi
---

# colin2018parallel

## Tek cümlede
Huawei Noah's Ark'ın hücre başına parametre ayarını paralel bağlamsal haydut problemi olarak kurup çoklu örneklemeli Thompson sampling ile UCB'yi (OFUL) karşılaştırdığı; gerçek operatör verisinde (105 hücre, saatlik, 5 gün) A2 olayı eşiğini hücre kenarı throughput'u için öneren çalışma (arXiv 1902.01931v1, 2019).

## Bize ilgisi
RQ5 (öğrenici türü) için: RL yerine bağlamsal haydut (tek adımlı, durum geçişi yok) — parametre ayarı için daha basit ve veri-verimli alternatif; bizim problemimizde (TTT/offset, ödülü hemen ölçülebilir) haydut formülasyonunun yeterli olabileceği argümanı için referans. Ancak: kontrol edilen A2 eşiği (frekanslar arası ölçüm tetikleme), A3/TTT değil; değerlendirme gerçek ağda çevrimiçi değil — gerçek veriye uydurulan lojistik modelin 'vekil' olarak kullanıldığı çevrimdışı simülasyon (Böl. VI-B-5), yani 'gerçek ağda iyileşme' gösterilmiyor; tek metrik beklenen birikimli pişmanlık (Şekil 11), sayısal kazanç yok. Baseline 'veriyi toplayan mevcut strateji' (manuel ayar). Ping-pong/RLF yok. EK (kontrol 2026-10-24): Yayın yeri kaynaklar.bib'e göre IEEE ICDMW 2018 (DOI 10.1109/icdmw.2018.00045); okunan sürüm arXiv v1 (Ocak 2019). Veri 105 hücre x 5 gün x 24 saat ≈ 120 saatlik adım. Ödül: throughput'u 5 MB/s'nin altındaki kullanıcıların oranı (düşük daha iyi; metinde 'reward' diye anılıyor, işaret dönüşümü açık yazılmamış). Vekil lojistik model, mevcut (manuel) stratejinin topladığı veriye uyduruluyor; manuel stratejinin denemediği eşik değerleri için modelin tahmini doğrulanamaz (çevrimdışı/off-policy değerlendirme sorunu) — mevcut stratejinin pişmanlığı da aynı vekille hesaplandığı için kıyas vekilin doğruluğuna bağlı. Vekilin eğitim/test ayrımı ve doğrulama hatası yazılmamış. Hücreler ortak + yerel parametreyle (θ + θ̃(i)) modelleniyor.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | HO ile ilişkili parametre (A2 eşiği) hücre başına ayarı |
| platform | gerçek operatör verisi + bu veriye uydurulan lojistik vekil model (çevrimdışı değerlendirme) |
| gercek_yigin | veri gerçek; kontrol döngüsü değil |
| kontrol_edilen | A2 olay eşiği (ayrık değerler) |
| ogrenici | paralel bağlamsal haydut: çoklu örneklemeli Thompson sampling (Bayesçi lojistik, Laplace yaklaşımı) vs OFUL (lineer UCB) |
| hucre_ue | 105 hücre (saatlik 5 gün veri) |
| hiz | uygulanamaz |
| hizli_sonumleme | uygulanamaz (gerçek ağ verisi) |
| olcum_gurultusu_l3 | uygulanamaz |
| baseline_listesi | OFUL, veriyi toplayan mevcut (manuel) strateji |
| sabit_baseline_ayarli | hayir (operatörün mevcut ayarı) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | Thompson sampling birikimli beklenen pişmanlıkta OFUL'dan ve mevcut stratejiden düşük (Şekil 11); oyuncak örnekte bağlam varyansı düşükken UCB kötüleşiyor (Şekil 8-9) |
| tohum_ga | oyuncak örnekte 100 tekrar; gerçek veri değerlendirmesinde belirtilmiyor |
| kod_acik | hayir |
| rq | RQ5 |

