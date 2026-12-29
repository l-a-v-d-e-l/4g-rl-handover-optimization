# Doğrudan karar ailesi: örneklem listesi (Görev P; yalnız liste, kodlama yok)

*2026-11-19. Devir 3 §10 Görev P. Kapsam kararı Umut'ta; bu liste tam metin kodlaması için bir öneridir.*

## Yöntem
- **Havuz:** `aramalar/g1_aday_taramasi_2026-11.tsv` içinde `aile = doğrudan` ve `uyum = evet`: 92 kayıt (B 32, C 60). Özette 'belirsiz' kalan 26 kayıt havuza alınmadı.
- **(a) Rastgele 20:** havuz `id` alanına göre sıralandı; `random.seed(20261116)`; `random.sample(havuz, 20)` (Python 3).
- **(b) Özette ayarlı baseline, tarama, optimize edilmiş sabit ya da istatistik testi anılanlar:** 92 kaydın özeti (86'sı arama dosyalarından, 6'sı `kaynak.py bilgi --ozet` ile) düzenli ifadeyle tarandı (tuned … parameter / threshold, optimal / best fixed / threshold, grid search, sweep, exhaustive, Bayesian optimization, significance, Wilcoxon, t-test, confidence interval, p-value). 5 eşleşmenin özeti okundu; H51 ve XP086 'significance' sözcüğünü gündelik anlamda kullanıyor (alınmadı). Seçilen 3: H818, XP013, XP057.
- **Erişim:** OpenAlex açık erişim işareti ya da açık PDF bağlantısı (`kaynak.py bilgi`). 'kapalı' = Umut'un okul hesabıyla indirmesi gerekir.

## Liste

| id | yıl | başlık | DOI / kimlik | erişim | seçilme nedeni |
|---|---|---|---|---|---|
| H2 | 2026 | Reinforcement Learning-Based Handover Algorithm for 5G/6G AI-RAN | [10.3390/inventions11010008](https://doi.org/10.3390/inventions11010008) | açık | (a) rastgele 20 |
| H20 | 2024 | Gibbs Haversine Reinforcement Learning Based Handover For 5g Enabled Seamless Mobility in Wireless Network | [10.35940/ijrte.f8018.12060324](https://doi.org/10.35940/ijrte.f8018.12060324) | açık | (a) rastgele 20 |
| XP014 | 2019 | Handover Mitigation in Dense HetNets via Bandit Arm Elimination | [10.1109/GLOBECOM38437.2019.9013926](https://doi.org/10.1109/GLOBECOM38437.2019.9013926) | kapalı | (a) rastgele 20 |
| H707 | 2024 | Ultra-Density Aware Learning-Based Handover Management in High-Mobility 5G Vehicular Networks | [10.1109/ICC51166.2024.10623074](https://doi.org/10.1109/ICC51166.2024.10623074) | kapalı | (a) rastgele 20 |
| H51 | 2021 | Deep Reinforcement Learning based Handover Management for Millimeter Wave Communication | [10.14569/ijacsa.2021.0120298](https://doi.org/10.14569/ijacsa.2021.0120298) | açık | (a) rastgele 20 |
| R04 | 2018 | The SMART Handoff Policy for Millimeter Wave Heterogeneous Cellular Networks | [10.1109/TMC.2017.2762668](https://doi.org/10.1109/TMC.2017.2762668) | kapalı | (a) rastgele 20 |
| XP019 | 2023 | LinUCB-Based Handover Algorithm for Throughput Maximization in Heterogeneous Cellular Networks | [10.1109/CCNC51644.2023.10060709](https://doi.org/10.1109/CCNC51644.2023.10060709) | kapalı | (a) rastgele 20 |
| H49 | 2023 | Handover Decision Making for Dense HetNets: A Reinforcement Learning Approach | [10.1109/access.2023.3254557](https://doi.org/10.1109/access.2023.3254557) | açık | (a) rastgele 20 |
| R43 | 2020 | Efficient Handover Mechanism for Radio Access Network Slicing by Exploiting Distributed Learning | [10.1109/TNSM.2020.3031079](https://doi.org/10.1109/TNSM.2020.3031079) | kapalı | (a) rastgele 20 |
| H1009 | 2018 | Handover Control in Wireless Systems via Asynchronous Multiuser Deep Reinforcement Learning | [10.1109/JIOT.2018.2848295](https://doi.org/10.1109/JIOT.2018.2848295) | açık | (a) rastgele 20 |
| H181 | 2020 | Spatial and Temporal Contextual Multi-Armed Bandit Handovers in Ultra-Dense mmWave Cellular Networks | [10.1109/tmc.2020.3000189](https://doi.org/10.1109/tmc.2020.3000189) | kapalı | (a) rastgele 20 |
| XP086 | 2020 | Neighbor Cell List Optimization in Handover Management Using Cascading Bandits Algorithm | [10.1109/ACCESS.2020.3011015](https://doi.org/10.1109/ACCESS.2020.3011015) | açık | (a) rastgele 20 |
| DR1-13 | — | A Deep and Transfer Learning Approach for Handover Management in O-RAN | [arXiv:2404.08113](https://arxiv.org/abs/2404.08113) | açık | (a) rastgele 20 |
| R10 | 2020 | Federated Learning Based Proactive Handover in Millimeter-Wave Vehicular Networks | [10.1109/ICSP48669.2020.9320974](https://doi.org/10.1109/ICSP48669.2020.9320974) | açık | (a) rastgele 20 |
| XP013 | 2019 | A Non-Stationary Online Learning Approach to Mobility Management | [10.1109/TWC.2019.2893168](https://doi.org/10.1109/TWC.2019.2893168) | kapalı | (a) rastgele + (b) özette en iyi eşikli 3GPP'ye karşı kıyas: 'outperform 3GPP protocols with optimal thresholds'; XP057 ile aynı başlık (sürüm olabilir, doğrulanmadı) |
| H545 | 2025 | A Federated Learning Framework for Inter-cell Handover Optimization in O-RAN | [10.1109/ELECO69582.2025.11329342](https://doi.org/10.1109/ELECO69582.2025.11329342) | kapalı | (a) rastgele 20 |
| H2169 | 2023 | A Deep Reinforcement Learning Approach for Load Balancing in Open Radio Access Networks | [10.1109/GLOBECOM54140.2023.10437848](https://doi.org/10.1109/GLOBECOM54140.2023.10437848) | kapalı | (a) rastgele 20 |
| R38 | 2019 | Handover Management for mmWave Networks With Proactive Performance Prediction Using Camera Images and Deep Reinforcement Learning | [10.1109/tccn.2019.2961655](https://doi.org/10.1109/tccn.2019.2961655) | açık | (a) rastgele 20 |
| H815 | 2025 | Deep reinforcement learning-based handover management for an advanced sliced vehicular network | [10.1016/j.procs.2025.09.548](https://doi.org/10.1016/j.procs.2025.09.548) | açık | (a) rastgele 20 |
| R37 | 2026 | Task-Oriented Predict-Then-Optimize Framework for Channel Prediction and Handover Decision | [10.1109/TCE.2026.3685113](https://doi.org/10.1109/TCE.2026.3685113) | kapalı | (a) rastgele 20 |
| H818 | 2025 | Machine Learning-Enhanced Handover Management in O-RAN: A Comparative Performance Analysis | [10.1109/ICIMCIS68501.2025.11326987](https://doi.org/10.1109/ICIMCIS68501.2025.11326987) | kapalı | (b) özette istatistik testi: 'Statistical validation via independent t-tests (p < 0.001)' |
| XP057 | 2018 | A Non-Stationary Online Learning Approach to Mobility Management | [10.1109/ICC.2018.8422163](https://doi.org/10.1109/ICC.2018.8422163) | kapalı | (b) özette en iyi eşikli 3GPP'ye karşı kıyas: 'outperform 3GPP protocols with the best threshold'; XP013'ün konferans sürümü olabilir (doğrulanmadı) |

**Toplam:** 22 kayıt (rastgele 20 + (b)'den 2 ek; XP013 ikisinde de). Açık 10, kapalı 12.

## İndirme durumu (2026-11-19; `kaynak.py pdf <kimlik> <id>`)
| id | durum | sürüm | not |
|---|---|---|---|
| H20 | indirildi, doğrulandı (PDF, 12 s., başlık eşleşiyor) | yayımlanmış | IJRTE |
| H51 | indirildi, doğrulandı (8 s.) | yayımlanmış | IJACSA |
| H1009 | indirildi, doğrulandı (12 s.) | **ön baskı** (arXiv 1801.02077) | yayımlanmış sürüm IEEE JIoT 2018 |
| XP086 | indirildi, doğrulandı (14 s.) | yayımlanmış | IEEE Access |
| DR1-13 | indirildi, doğrulandı (6 s.) | ön baskı (arXiv 2404.08113) | yayımlanmış sürümü bu turda aranmadı |
| R10 | indirildi, doğrulandı (6 s.) | **ön baskı** (arXiv 2101.07032) | yayımlanmış sürüm ICSP 2020 |
| R38 | indirildi, doğrulandı (15 s.) | yayımlanmış | IEEE TCCN |
| H2 | **indirilemedi**: yayıncı HTTP 403 | — | açık erişim (MDPI); Umut tarayıcıdan indirebilir |
| H49 | **indirilemedi**: HTTP 404 | — | açık erişim (IEEE Access); Umut indirebilir |
| H815 | **indirilemedi**: bağlantı PDF değil, giriş sayfası | — | açık erişim (Procedia CS); Umut indirebilir |
| kapalı 12 | indirilmedi | — | XP014, H707, R04, XP019, R43, H181, XP013, H545, H2169, R37, H818, XP057: Umut okul hesabıyla |

**Kodlama yapılmadı;** kapsam kararı Umut'ta (devir 3 §9).

### Güncelleme (2026-11-19, Umut'un indirdikleri)
| id | durum | not |
|---|---|---|
| H2 | indirildi, doğrulandı (17 s., başlık eşleşiyor) | Inventions 2026 |
| H49 | indirildi, doğrulandı (15 s.) | IEEE Access |
| H815 | indirildi, doğrulandı (10 s.; metin katmanında başlık çift yazılmış, gözle eşleşiyor) | Procedia CS 270 (KES 2025), s. 4233–4242 |
| H818 | indirildi, doğrulandı (6 s.) | ICIMCIS 2025 |
| XP013 | indirildi, doğrulandı: TWC 2019, cilt 18, sayı 2 | Umut'un `XP057.pdf` adıyla kaydettiği dosya aslında bu dergi sürümü; `pdf/XP013.pdf` olarak yeniden adlandırıldı. İlk `XP013.pdf` alakasız bir dosyaydı (Arora ve ark., ICML 2012); silinmedi, `pdf/XP013_yanlis_dosya_icml2012.pdf` adıyla duruyor |
| XP057 | indirilmedi; gerek yok | ICC 2018 konferans sürümü (aynı başlık, aynı yazarlar Zhou, Shen, van der Schaar); sürüm kuralına göre dergi sürümü XP013 esas |
| kalan kapalı 9 | indirilmedi | XP014, H707, R04, XP019, R43, H181, H545, H2169, R37 (Umut'un kapsam kararına bağlı) |

**Durum:** 22 kaydın 12'sinin PDF'i hazır (H20, H51, H1009, XP086, DR1-13, R10, R38, H2, H49, H815, H818, XP013); XP057 sürüm olarak gereksiz; 9 kapalı kayıt bekliyor.
