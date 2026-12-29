---
bibkey: salvatori2026dual
baslik: "Dual-Graph Multi-Agent Reinforcement Learning for Handover Optimization"
okuma: tam-metin
rq: [1, 3]
oncelik: A
tarih: 2026-10-20
dogrulama: tam-metin okumasi
---

# salvatori2026dual

## Tek cümlede
Telefónica Research'ün komşu hücre çifti CIO'larını dual-graf üzerinde kenar ajanları olarak modelleyip paylaşımlı GNN aktör + bölgesel çift critic'li ayrık çok ajanlı TD3 (TD3-D-MA) ile ayarladığı; ns-3 + ns-3-gym'de 8 hücreli benchmark ve gerçek operatör parametreli Manchester (30 hücre, 300 UE) senaryosunda sezgisel ve merkezi RL baseline'larına karşı değerlendirdiği çalışma (arXiv 2603.24634v1, 2026).

## Bize ilgisi
En güncel CIO-tabanlı RL işlerinden; genelleme (eğitim/test senaryo ayrımı, topoloji kayması) açıkça test ediliyor — bizim RQ2 rigor ölçütümüz için olumlu örnek. Ancak: ödül yalnız toplam throughput; ping-pong, RLF, HO sayısı raporlanmıyor (MRO değil, fiilen MLB). Baseline'lar sabit sezgiseller (RRM 3 dB, SON 3 dB + TTT 110 ms, Delta-CIO kuralı) — senaryoya ayarlanmış sabit CIO vektörü yok. Normalize getiri tanımı alt sınırı 'en iyi sezgisel', üst sınırı 'senaryoya özel eğitilmiş merkezi RL' olarak alıyor (Böl. V-C) — mutlak throughput farkları metinde yok; Manchester'da sezgiselden ~%20-30 iyileşme (Şekil 11b, görüntüden), görülmemiş South bölgesinde normalize getiri ~0.5 (Şekil 11a). Kanal/sönümleme ve hız ayrıntısı verilmiyor; tohum sayısı belirtilmiyor, gölgeli bantlar var. Kod 'link'te paylaşılmış (metinde URL yok). EK (kontrol 2026-10-25): (1) RRM (3 dB, TTT yok) ve SON (3 dB + TTT 110 ms) CIO ayarı değil, sabit HO tetikleme kuralları; metin 'tüm baseline'lar aynı histerezis/TTT ile çalışır, aksi belirtilmedikçe' diyor ama RL ajanının hangi histerezis/TTT ile çalıştığı açık yazılmamış — RRM ile SON'un TTT farkı bu cümleyle çelişiyor. Yalnız Δ-CIO (±2 dB, yük farkı > %15) bir CIO ayar kuralı; adımı ve eşiği ayarlanmamış. (2) Normalize getiri 0 = en iyi sezgisel, 1 = senaryoya özel eğitilmiş merkezi RL (Böl. V-C); yani ölçek tamamen RL'e ve sezgisellere göreli; mutlak throughput yalnız Şekil 11b'de göreli iyileşme olarak. (3) Ödül yalnız toplam DL throughput; diğer ödüllerle (engellenmemiş UE oranı, PRB sapması) 'benzer eğilim' görüldüğü söyleniyor ama gösterilmiyor. (4) Benchmark: 8 hücre, 8 CIO, 6 hareketlilik senaryosu (eğitim/test ayrımı, Şekil 4), UE başına 1 Mbps CBR; Manchester: 300 UE, dört trafik türü (20 Mbps tam tampon, 3 Mbps, 750 kbps, 150 kbps GBR). (5) Değerlendirme 'birden fazla tohum' ile; sayı yok.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | CIO ayarı (komşu çifti başına), throughput odaklı |
| platform | ns-3 LTE + ns-3-gym, Stable-Baselines3 |
| gercek_yigin | hayir (gerçek operatör radyo parametreleri) |
| kontrol_edilen | kenar başına antisimetrik CIO {-6,-4,...,6} dB |
| ogrenici | TD3-D-MA: ayrık TD3 (Gumbel-Softmax), paylaşımlı GNN aktör (IN), bölgesel çift critic, CTDE |
| hucre_ue | benchmark 8 hücre/8 CIO; Manchester 10 site x 3 = 30 hücre, 64 CIO, 300 UE |
| hiz | sınırlı rastgele yürüyüş bölgeleri (hız verilmiyor) |
| hizli_sonumleme | belirtilmiyor |
| olcum_gurultusu_l3 | belirtilmiyor |
| baseline_listesi | merkezi RL (TD3-D-CA), RRM (3 dB), SON (3 dB + TTT 110 ms), Delta-CIO kuralı (±2 dB, %15 yük farkı); oracle senaryo-özel RL |
| sabit_baseline_ayarli | hayir |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | evet (Delta-CIO kuralı) |
| kazanc_ozeti | Manchester: sezgisellere göre throughput ~%20-30 (Şekil 11b); görülmemiş bölgede normalize getiri ~0.5 (sezgisel=0, oracle RL=1) |
| tohum_ga | çoklu tohum (sayı yok), gölgeli bantlar |
| kod_acik | evet (metinde bağlantı) |
| rq | RQ1,RQ3 |

