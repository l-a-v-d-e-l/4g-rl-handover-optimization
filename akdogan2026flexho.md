---
bibkey: akdogan2026flexho
baslik: "FLeXHO: A Federated Learning Based Inter-Cell Handover Optimisation for Open 6G RAN"
okuma: tam-metin
rq: [4]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# akdogan2026flexho

## Tek cümlede
İTÜ/TÜBİTAK BİLGEM'in OAI tabanlı uçtan uca testbed'inde (2 OAI gNB CU/DU, Open5GS, FlexRIC; 20 emüle UE, Gauss-Markov 1-30 m/s) gNB'lerde FedAvg ile eğitilen LSTM yük tahmincisi + HO işleyici xApp'leriyle yük-farkındalıklı proaktif HO yapan ve eski A2/A3 ile merkezi ML'e karşı değerlendiren kısa çalışma (IEEE WCNC 2026).

## Bize ilgisi
RQ4 için bizim testbed'imize platform olarak en yakın işlerden: açık kaynak gerçek protokol yığını (OAI) + gerçek RIC (FlexRIC) + E2 üzerinden HO komutu; UE'ler emüle, kanal 3GPP UMa + 8 dB gölgeleme ile modellenmiş (Böl. IV) — bizim srsRAN+ZMQ yaklaşımımızın OAI karşılığı. Novelty sınırımız için not: bu iş A3 parametresi ayarlamıyor, HO kararını doğrudan xApp veriyor (puan + RSRP farkı/SNR/TTT korumaları). Baseline 'eski A2' ve 'histerezisli A3' — değerleri verilmiyor, ayarlanmamış. Sonuçlar: HO başarı oranı %94.5 vs A2/A3 %70-78 (Şekil 3), yük dengesizliği ~%1 vs >%20 (Şekil 4), throughput 88 vs 75 Mbps (+%15, Şekil 6), paket kaybı <%4 (Şekil 5). 'Ölçeği sınırlı değerlendirme' yazarlarca kabul ediliyor; tohum/tekrar sayısı ve GA yok; 2 gNB ile yük dengesizliği metriği baskın. HO başarı oranının A3'te %70-78 olması (2 gNB, 20 UE) baseline'ın kötü ayarlı olabileceğini düşündürüyor. EK (kontrol 2026-10-25): (1) KPI ve hareketlilik özellikleri E2 üzerinden 100 ms aralıkla toplanıyor (FlexRIC; Böl. IV) — dzaferagic2025'teki 1 s çözünürlüğün evrensel bir sınır olmadığını gösteriyor. (2) Değerlendirme süresi 1024 s (≈32 epoch, epoch 32 s; Tablo I); Şekil 3, 4, 6 sonuçları EĞİTİM EPOCH'LARI boyunca veriyor — ayrı bir test aşaması yok; tek koşu görünüyor. (3) Kanal modelinin (3GPP UMa + 8 dB gölgeleme) emüle UE'lere OAI'de nasıl uygulandığı açıklanmıyor. (4) Sonuçta '%86 HO 10 ms içinde tamamlanıyor' ve 'paket kaybı %73 azalıyor' deniyor; HO kapalıyken paket kaybı > %6; A2/A3'te 20 m/s'de belirgin bozulma (Şekil 5). (5) A2 eşiği, A3 histerezisi ve TTT değerleri yazılmamış. Yayın: IEEE WCNC 2026.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | proaktif, yük farkındalıklı doğrudan HO kararı (xApp) |
| platform | OAI uçtan uca testbed (2 gNB CU/DU) + Open5GS + FlexRIC near-RT RIC |
| gercek_yigin | evet (OAI yığını, gerçek RIC/E2; UE ve kanal emüle) |
| kontrol_edilen | HO yapılacak UE kümesi (E2 HO komutu); RSRP farkı, SNR ve TTT korumaları |
| ogrenici | federe öğrenme (FedAvg) ile 2 katmanlı LSTM yük tahmincisi + optimizasyon tabanlı HO seçici |
| hucre_ue | 2 gNB, 20 emüle UE, 1 km² mantıksal alan |
| hiz | 1-30 m/s (Gauss-Markov) |
| hizli_sonumleme | modelde var (chi terimi), 3GPP UMa + 8 dB gölgeleme |
| olcum_gurultusu_l3 | üstel ağırlıklı RSRP ortalaması (xApp tarafında) |
| baseline_listesi | eski A2, histerezisli A3, merkezi ML (hareketlilik özelliksiz), FL (hareketlilik özelliksiz) |
| sabit_baseline_ayarli | hayir (A2/A3 değerleri verilmiyor) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | HOSR %94.5 vs A2/A3 %70-78; yük dengesizliği ~%1 vs >%20; throughput 88 vs 75 Mbps (+%15); paket kaybı <%4, -%73 (Şekil 3-6) |
| tohum_ga | belirtilmiyor; GA yok |
| kod_acik | hayir |
| rq | RQ4 |

