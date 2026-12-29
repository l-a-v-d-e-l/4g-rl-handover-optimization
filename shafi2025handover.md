---
bibkey: shafi2025handover
baslik: "Handover Optimization in LTE Networks Using Contextual Bandit Reinforcement Learning and Real-World Data"
okuma: tam-metin
rq: [5]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# shafi2025handover

## Tek cümlede
Dakka'da (Grameenphone LTE, ~13 km rota, 3 gün) toplanan gerçek sürüş testi verisiyle (Samsung S10 + XCAL-M; 592-922 ölçüm noktası/gün) HO kararını ikili eylemli bağlamsal haydut olarak tablo Q-learning ile öğrenen; ödülü HOM=3 dB ve TTT kurallarından türeten ve ayrı günlerde test eden kısa konferans makalesi (IEEE CENIM 2025).

## Bize ilgisi
RQ4 için olumlu tek yön: gerçek LTE sürüş testi verisi ve kamuya açık veri seti [26]. Ancak yöntem döngüsel: ödül A3 kuralını (komşu RSRP ≥ hizmet veren + 3 dB ve TTT boyunca sürmesi) doğrudan kodluyor (Algoritma 1), yani ajan büyük ölçüde sabit bir A3 kuralını taklit etmeyi öğreniyor; üstüne değerlendirmede ayrıca harici TTT süzgeci uygulanıyor. Sonuç metriği yalnız 'HO sayısı azaldı' (99 -> 66-72; Tablo II) — azaltılan HO'ların gerçekten gereksiz olduğu (ping-pong, RLF, throughput) doğrulanmıyor, çünkü çevrimdışı veride karşı-olgusal sonuç gözlenemez. Ayrıca bağlamsal haydut denmesine rağmen gamma=0.9 ve sonraki durum üzerinden max ile güncelleme yazılmış (tutarsız). Baseline: operatörün gerçek HO'ları (operatör ayarları bilinmiyor). Aynı grubun istiaque2025adaptive çalışmasıyla birlikte değerlendirilmeli. EK (kontrol 2026-10-24, Tablo II aritmetiği doğrulandı): Ajanın kendi HO kararları 99 -> 84-95 (yalnız ≈%4-15 azalma); asıl azalma (18-23 HO) değerlendirmede eklenen harici TTT süzgecinden. Yani 'RL azalttı' sonucunun çoğu sabit bir TTT kuralından geliyor. 'Orijinal HO' operatörün sinyalleşmeden sayılan gerçek HO'ları; ajanın 'HO'ları ölçüm noktası başına a=1 kararları — sayım birimleri farklı olabilir (yazılmamış). Örnekleme aralığı yazılmamış: Gün 2'de 592 nokta, iki gidiş-dönüş, 16:00-22:00 arası — noktalar arası süre saniyeler mertebesinde olabilir (tahmin); bu durumda 0.7-1 s TTT kontrolü (Algoritma 1, adım 3) çoğu zaman bir sonraki örneğe bile bakmadan 'sağlandı' sayılır. Ping-pong 'en aza indirildi' deniyor ama ölçülmüyor. Hız GPS ile kaydediliyor ama durumda kullanılmıyor. Yayın: IEEE CENIM 2025, DOI 10.1109/CENIM67940.2025.11326341.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | doğrudan HO kararı (ikili: HO / HO yok), çevrimdışı gerçek veri |
| platform | gerçek LTE sürüş testi verisi (XCAL-M) + çevrimdışı tablo öğrenme |
| gercek_yigin | veri gerçek (ticari LTE); kontrol uygulanmıyor |
| kontrol_edilen | HO tetikle / tetikleme (ikili); HOM=3 dB ve TTT 0.7/1.0 s ödülde sabit |
| ogrenici | tablo Q-learning (bağlamsal haydut olarak sunuluyor), en yakın komşu durum eşleme |
| hucre_ue | ticari ağ, tek UE rotası (~13 km) |
| hiz | durağan, yaya, araç (karışık) |
| hizli_sonumleme | gerçek kanal |
| olcum_gurultusu_l3 | gerçek L3 ölçümleri |
| baseline_listesi | operatörün gerçekleşen HO'ları |
| sabit_baseline_ayarli | hayir |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | HO sayısı 99 -> 66-72 (TTT 1 s / 0.7 s, iki eğitim-test durumu; Tablo II); sonuç kalitesi doğrulanmıyor |
| tohum_ga | tek koşu; GA yok |
| kod_acik | veri açık [26]; kod belirtilmiyor |
| rq | RQ4,RQ5 |

