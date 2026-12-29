---
bibkey: vilhena2024enhancing
baslik: "Enhancing the Handover Algorithm with an Intelligent Approach in the O-RAN Architecture"
okuma: tam-metin
rq: [4]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# vilhena2024enhancing

## Tek cümlede
ns-O-RAN (ns-3 + O-RAN E2) üzerinde, UE-baz istasyonu mesafesi, paket kaybı ve hücre yükünden en uygun eNB'yi sınıflandıran denetimli sinir ağıyla HO kararı veren xApp'i, ns-3'ün geleneksel 'güç bütçesi' HO'suna karşı 50-100 UE'de karşılaştıran çalıştay makalesi (WGRS 2024, SBC).

## Bize ilgisi
RQ4 için yalnız platform örneği (ns-O-RAN + PyTorch xApp, kod GitHub'da); bilimsel kanıt değeri düşük. Sorunlar: özet 'LTE testbed' diyor ama çalışma tamamen simülasyon; baseline histerezis/TTT'siz 'güç bütçesi' (komşu RSRP > hizmet veren olunca HO) — bilerek zayıf bir 3GPP dışı referans; önerilen yöntemin bir yerde 'komşuya mesafe daha kısaysa HO' diye tarif edilmesi (Böl. 4.1) ML'in yaptığı işin özünde mesafe kuralı olabileceğini düşündürüyor; jitter metninde gecikme değerleri (12.4/15.5 ms) tekrar ediliyor, oysa jitter şeklinin ekseni 2-5 ms (Böl. 4.2, Şekil 5-6) — metin-şekil çelişkisi; ping-pong/RLF yok. Olumlu: 33 tohum, %95 GA. Kazançlar küçük (100 UE'de PDR %86 -> %87; throughput ~1.3-1.4 Mbps). EK (kontrol 2026-10-25): (1) Denetimli öğrenmenin ETİKETLERİNİN ('UE hangi eNB'ye bağlanmalı') nasıl üretildiği yazılmamış (Böl. 3.2, Şekil 2: 'geçmiş veri ve HO sonuçları', 'sistematik etiketleme'); etiketler geleneksel HO'nun kararlarıysa model baseline'ı taklit eder, en yakın eNB ise bir mesafe kuralını öğrenir — her iki durumda da öğrenmenin katkısı belirsiz. (2) Özetteki 'LTE testbed' ifadesi doğrulandı (s. 1); çalışma ns-O-RAN simülasyonu. (3) 50 UE'de PDR karşılaştırması kutu grafiğinin üçüncü çeyreği üzerinden anlatılıyor (%67'ye karşı %97.5) — ortalama ya da medyan değil. (4) Baseline'ın ns-O-RAN'daki 'geleneksel güç bütçesi' algoritması olduğu ve Lacava 2023'e dayandığı yazıyor (Böl. 4). Yayın: WGRS 2024 (SBC).

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | doğrudan HO kararı (denetimli sınıflandırma ile hedef eNB) |
| platform | ns-O-RAN (ns-3 LTE/NR + O-RAN E2) + PyTorch xApp |
| gercek_yigin | hayir |
| kontrol_edilen | UE başına hedef eNB |
| ogrenici | çok sınıflı MLP (denetimli), geleneksel HO kayıtlarıyla eğitim |
| hucre_ue | 1 LTE+NR merkez + 6 NR kule, ISD ~600 m; 50/75/100 UE |
| hiz | belirtilmiyor (rastgele yürüyüş) |
| hizli_sonumleme | ns-3 3GPP kanal (ayrıntı yok) |
| olcum_gurultusu_l3 | belirtilmiyor |
| baseline_listesi | ns-3 güç bütçesi HO (histerezis/TTT yok) |
| sabit_baseline_ayarli | hayir |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | PDR: 50 UE %67->%97.5 (çeyreklik), 75 UE %91.5->%93, 100 UE %86->%87; throughput ve gecikmede küçük iyileşme; HO sayısı 6-9 vs 14'e kadar (Şekil 3-7) |
| tohum_ga | 33 tohum, %95 GA |
| kod_acik | evet (GitHub) |
| rq | RQ4 |

