---
bibkey: lacava2024programmable
baslik: "Programmable and Customized Intelligence for Traffic Steering in 5G Networks Using Open RAN (Lacava ve ark.)"
okuma: tam-metin
rq: [4]
oncelik: A
tarih: 2026-10-20
dogrulama: tam-metin okumasi
---

# lacava2024programmable

## Tek cümlede
ns-O-RAN (ns-3 5G EN-DC + gerçek O-RAN near-RT RIC, e2sim) üzerinde, çevrimdışı veriyle (REM, ensemble DQN; >2000 simülasyon) eğitilen kullanıcıya özgü trafik yönlendirme/HO xApp'i; RRM ve iki SON (sabit TTT 110 ms / dinamik TTT) sezgiseline karşı ortalama ~%50 throughput kazancı (IEEE TMC 2024; arXiv 2023).

## Bize ilgisi
RQ4 (platform) için ana referans: gerçek RIC + E2 arayüzü + ns-3 tam yığın — bizim srsRAN/ZMQ testbed'imizle aynı 'gerçek yazılım yığını' ailesinde ama radyo tarafı simülasyon. Problem farklı: xApp doğrudan UE başına hedef PSCell seçiyor (A3 parametresi değil), 'baseline HO'lar devre dışı' bırakılarak test ediliyor (Böl. 5.2). Baseline'lar SINR-eşik sezgiselleri (3 dB, TTT 110 ms; dinamik TTT) — ayarlanmış değil. Kazanç büyük ölçüde yük farkındalığından (hücre PRB'si) geliyor; HO yükü (Hu) baseline'larla benzer, 42 UE'de daha fazla. Hareketlilik 2-4 m/s, kanal 3GPP UMa (sönümleme 'uyumlu' diye geçiyor, ayrıntı yok); RLF/ping-pong ölçülmüyor; GA verilmiyor (çok sayıda koşu ortalaması). yajnanarayana2020 (CMAB) ile karşılaştırma var (Şekil 10). EK (kontrol 2026-10-25): (1) Çevrimdışı eğitim verisi, aynı üç sezgisel baseline (RRM, SON1, SON2) davranış politikası olarak kullanılarak toplanıyor (>2000 simülasyon; Böl. 5, Algoritma 1); ajan sonra bu sezgisellere karşı değerlendiriliyor. Çevrimdışı RL (REM + CQL) dağılım kaymasına karşı tasarlanmış ama ajanın davranış politikalarının görmediği eylemlerde güvenilirliği sınırlı. 40 milyon eğitim adımı (400 iterasyon x 100K). (2) Baseline'lar SINR tabanlı (RSRP değil): RRM SINR farkı > 3 dB; SON1 3 dB + TTT 110 ms; SON2 TTT, SINR farkıyla orantılı azalıyor [42] — SON2 uyarlamalı klasik baseline. Eşik ve TTT değerleri taranmamış. (3) Hu (throughput ağırlıklı birim zamanda HO sayısı) baseline'larla benzer; 42 UE'de RL daha fazla HO yapıyor — yazarlar bunu ödülün (log throughput kazancı) az kullanıcıda HO maliyetini bastırmasına bağlıyor (Böl. 5). (4) CMAB [yajnanarayana] aynı veriyle eğitilip xApp'e yerleştirilmiş; 10. yüzdelik throughput'ta RL daha iyi (Şekil 10); yazarlar farkı daha zengin girdi kümesine bağlıyor. (5) Okunan sürüm arXiv 2209.14171v3 (Ekim 2022); yayın IEEE TMC 2024 (DOI 10.1109/tmc.2023.3266642). ns-O-RAN, OSC ve OpenRAN Gym üzerinden açık kaynak.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | doğrudan HO kararı / trafik yönlendirme (UE başına hedef hücre) |
| platform | ns-O-RAN: ns-3 5G EN-DC (mmWave modülü) + O-RAN near-RT RIC (OSC) + e2sim |
| gercek_yigin | kısmen (gerçek RIC/E2 yazılımı; RAN simülasyon) |
| kontrol_edilen | UE başına hedef NR hücre (7 eylem) veya HO yok |
| ogrenici | çevrimdışı RL: REM (Random Ensemble Mixture, 200 başlı DQN), CNN |
| hucre_ue | 1 LTE eNB + 7 NR gNB; 42-126 UE |
| hiz | 2-4 m/s rastgele yürüyüş |
| hizli_sonumleme | 3GPP UMa kanal (ns-3 modeli; ayrıntı verilmiyor) |
| olcum_gurultusu_l3 | belirtilmiyor |
| baseline_listesi | RRM (SINR eşiği 3 dB), SON1 (3 dB + sabit TTT 110 ms), SON2 (dinamik TTT), CMAB [yajnanarayana] |
| sabit_baseline_ayarli | hayir |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | evet (SON2 dinamik TTT) |
| kazanc_ozeti | Ortalama UE throughput ~%50, 10. yüzdelik ~%30, 95. yüzdelik ~%60, spektral verim %52/%35; HO yükü benzer (Şekil 7-8) |
| tohum_ga | çok sayıda bağımsız koşu ortalaması; GA yok |
| kod_acik | kısmen (ns-O-RAN açık kaynak; xApp belirtilmiyor) |
| rq | RQ4 |

