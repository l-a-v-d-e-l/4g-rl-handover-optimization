---
bibkey: istiaque2025adaptive
baslik: "Adaptive Handover Optimization in LTE: Comparative Evaluation of Fuzzy Logic and DQN"
okuma: tam-metin
rq: [2, 5]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# istiaque2025adaptive

## Tek cümlede
shafi2025 ile aynı Dakka LTE sürüş testi verisinde (3 gün, 593-923 örnek) operatörün sabit eşikli HO'ları, TTT (25-200 ms) ve HOM'u (0-2 dB) uyarlayan 8 kurallı bulanık mantık denetleyici ve 25 eylemli (5 TTT x 5 HOM) DQN'i toplam, kaçırılan ve gereksiz HO sayılarıyla karşılaştıran kısa konferans makalesi (IEEE APWiMob 2025).

## Bize ilgisi
RQ2 için: uyarlamalı klasik baseline (bulanık mantık) içeren nadir RL-TTT/HOM işlerinden; DQN gereksiz HO'yu %88-95, toplam HO'yu %15-17 azaltıyor, bulanık mantık gereksiz HO'yu %52-59, kaçırılanı %57-60 azaltıyor (Tablo 4-6). Ancak ciddi metodolojik sorunlar: (1) 'gereksiz' ve 'kaçırılan' HO, DQN'in ödül kurallarıyla aynı ölçütlerle tanımlanıyor (Tablo 2: RSRP kazancı ≥ 6 dB) — ajan değerlendirildiği ölçütle eğitiliyor, operatör baseline'ı ise bu ölçütü hiç hedeflemiyor; (2) çevrimdışı kayıtlı veride farklı TTT/HOM seçiminin gelecekteki RSRP/RLF üzerindeki etkisi gözlenemez (karşı-olgusal sorun) — 'özel simülasyon ortamı' bunu nasıl ürettiği açıklanmıyor; (3) eğitim/test ayrımı belirtilmiyor (her gün kendi tablosunda); (4) Tablo 5 başlığı 'Day1' (Day2 olmalı); (5) RLF, throughput, ping-pong süresi gibi sonuç metrikleri yok; tek şehir, tek koşu. Sonuçlar 'RL > bulanık > sabit' anlatısını destekliyor gibi görünse de kanıt değeri düşük. EK (kontrol 2026-10-24; Tablo 4-6 sayıları doğrulandı: toplam 150/137/126, 99/95/84, 118/110/98; kaçırılan 12/5/9, 5/2/5, 7/3/7; gereksiz 26/12/3, 17/7/1, 21/10/2 — operatör/bulanık/DQN). (6) Eylem aralığı (HOM 0-2 dB, TTT 25-200 ms) sahadaki tipik ayarlardan (deng2018: offset en sık 3-5 dB, TTT 40-1280 ms) daha agresif; buna rağmen DQN daha AZ HO veriyor — bu, 'özel simülasyon ortamı'nın HO tetiklemeyi gerçekçi modellemediğini düşündürüyor (tahmin). (7) Kayıtlı veride bir sonraki durum ajanın eyleminden bağımsız; DQN'in γ = 0.99 ile 'uzun vadeli' öğrenmesi pratikte bir haydut problemine iniyor. (8) 'Kaçırılan HO' koşulundaki 'margin' değeri ve 'gereksiz HO'nun tam tanımı yazılmamış. (9) Operatör toplam HO sayıları (150/99/118), shafi2025'teki veri seti HO sayılarıyla aynı. Yayın: IEEE APWiMob 2025, DOI 10.1109/APWiMob67231.2025.11269172.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | HO parametre (TTT+HOM) uyarlaması, çevrimdışı gerçek veri |
| platform | gerçek LTE sürüş testi verisi + veri üzerinde özel 'simülasyon ortamı' |
| gercek_yigin | veri gerçek (ticari LTE); kontrol uygulanmıyor |
| kontrol_edilen | TTT {25,50,100,150,200} ms x HOM {0,0.5,1,1.5,2} dB (25 eylem) |
| ogrenici | DQN (256-256-128, LayerNorm), bulanık mantık (8 kural) |
| hucre_ue | ticari ağ, tek UE rotası (~13 km) |
| hiz | durağan/yaya/araç (karışık) |
| hizli_sonumleme | gerçek kanal |
| olcum_gurultusu_l3 | gerçek L3 ölçümleri |
| baseline_listesi | operatör tanımlı sabit eşikler (gerçekleşen HO'lar), bulanık mantık |
| sabit_baseline_ayarli | hayir (operatör ayarı; değerleri bilinmiyor) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | evet (bulanık mantık) |
| kazanc_ozeti | DQN: toplam HO -%15-17, gereksiz HO -%88-95, kaçırılan ≈ baseline; bulanık: gereksiz -%52-59, kaçırılan -%57-60 (Tablo 4-6) — ölçütler ödülle aynı |
| tohum_ga | tek koşu; GA yok |
| kod_acik | veri açık [19]; kod belirtilmiyor |
| rq | RQ2,RQ5 |

