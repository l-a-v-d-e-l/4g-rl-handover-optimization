---
bibkey: shi2026speed
baslik: "Speed-Aware Asynchronous Deep Reinforcement Learning for Joint Handover Parameter Adaptation in 5G and Beyond Networks"
okuma: tam-metin
rq: [1, 3]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# shi2026speed

## Tek cümlede
Hızı durum uzayına ekleyen asenkron actor-critic (A3C türü) ile HOM [0,10] dB ve TTT [0,320] ms'yi birlikte sürekli ayarlayan IEEE Comm. Letters 2026 çalışması; özel Python benzeri simülatörde (64 BS, 400 m ızgara, tek UE, 1.8-120 km/h) tek sabit varsayılan baseline'a (HOM=2 dB, TTT=40 ms) ve Q-learning/LFA/DDPG'ye karşı değerlendiriliyor.

## Bize ilgisi
Problem tanımı bizimkine en yakın işlerden (A3 HOM+TTT sürekli DRL, hız farkındalığı). Aleyhimize/lehimize: (1) sabit baseline tek bir ayarsız değer (Böl. IV-C) — ayarlı sabit baseline yok, kazancın ne kadarının kalibrasyon olduğu bilinmiyor (güçlü baseline gereksinimimizle ilgili); (2) Şekil 4e: hız-bilmeyen async RL (%11.2) ve DDPG (%7.69) ping-pong'da sabit baseline'dan (%0.27) çok kötü — metin bunu söylemiyor; Q-learning NOH=5 ile en iyi; (3) throughput Shannon'dan, kazanç +%8.7 (Şekil 4b, eksen 260'tan başlıyor, görsel abartı); (4) gecikme tanımında l_HO=40 ms sabit ekleniyor (Denk. 7) ama raporlanan gecikmeler 5.6-10.8 ms — tanım-sonuç tutarsızlığı; (5) Tablo I 100 eğitim bölümü, Şekil 4a 200 bölüm; (6) hız kademesi başına sonuç yok; GA/tohum yok, kod yok. Rayleigh sönümleme var ama L3 filtre/ölçüm gürültüsü yok, TTT üst sınırı 320 ms. Kontrol (2026-10-24): (7) RL ödülü normalize RSRP + SINR − mesafe (Böl. II-C); HO olaylarını (NOH, PPHO, HOF) içermiyor, değerlendirme ise ayrı bir J skoruyla (Denk. 8) — döngüsel değil ama ödül ile değerlendirme hedefi farklı; (8) ortamda her HO döngüsü 10×40 ms = 400 ms kilitli ve bağlantı döngü sonuna kadar korunuyor (Böl. II-B) — yerleşik bir ping-pong freni; (9) NOH değerleri çok küçük (Q-learning 5, hız-farkında RL 14, hız-bilmeyen 23): bu sayıda HO ile '<%0.01' gibi PPHO/HOF yüzdeleri HO başına hesaplanmış olamaz, payda tanımsız; (10) throughput'ta hız bilgisi fayda sağlamıyor (344.37 hız-bilmeyen vs 344.26 hız-farkında, Böl. IV-C).

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | HO parametre (HOM+TTT) ayarı |
| platform | özel kartezyen simülasyon (adı verilmiyor) |
| gercek_yigin | hayir |
| kontrol_edilen | HOM [0,10] dB 1 dB adım, TTT [0,320] ms 40 ms adım (sürekli çıkış, kuantize) |
| ogrenici | asenkron actor-critic (6 işçi, 2x256 tanh), gamma 0.99 |
| hucre_ue | 64 BS ızgara, ISD 400 m, tek UE |
| hiz | 1.8-120 km/h, 8 kademe, rastgele kademe geçişi |
| hizli_sonumleme | evet (Rayleigh, ölçek 1.5; gölgeleme sigma 2 dB) |
| olcum_gurultusu_l3 | yok / raporlanmıyor |
| baseline_listesi | RSRP sabit (HOM=2 dB, TTT=40 ms), LFA, Q-learning, DDPG, hız-bilmeyen async RL |
| sabit_baseline_ayarli | hayir (tek değer, seçim gerekçesi yok) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | Sabit baseline'a göre: thr 344.26 vs 316.6 Mbps (+%8.7), gecikme 5.58 vs 10.84 ms, HOF <%0.01 vs %1.8, PPHO <%0.01 vs %0.27, NOH 14 vs 20 (Şekil 4b-f); hız-bilmeyen RL'e göre PPHO %11.2 -> <%0.01 |
| tohum_ga | 5 test yörüngesi ortalaması; tohum/GA yok |
| kod_acik | hayir |
| rq | RQ1,RQ2,RQ3 |

