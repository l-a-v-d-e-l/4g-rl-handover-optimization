# 5G-RL-Handover: Eğitim Deneyleri ve Versiyon Kayıtları (Experiment Tracker)

Bu belge, proje boyunca çalıştırılan doğru veya hatalı tüm RL (Reinforcement Learning) eğitimlerinin detaylı parametrelerini, donanım/çevre konfigürasyonlarını ve sonuçlarını (Ablation Studies) kronolojik olarak kayıt altında tutmak için tasarlanmıştır. Bu sayede "Neyi değiştirdik de sonuç nasıl etkilendi?" sorusuna net bir neden-sonuç ilişkisiyle cevap verilebilir.

## Deney Özeti (son güncelleme 2026-11-13)

Deney 1–9 srsRAN üzerinde PPO (SB3, `n_steps=2048`), 0.5 s/adım. O dönemde başarı = bölümün cell 1'de bitmesi; referans: sabit A3 = 3 dB / TTT = 320 ms Monte Carlo'da ~%61, canlı gate'te 7/15, oracle %94 (Phase 9.3 RLF modeliyle). Deney 1–9'un hiçbiri sabit 3GPP politikasını geçemedi ve çoğu ölçüm hattı hatalarından etkilendi. Deney 10'dan itibaren ortam yeniden yazıldı (paylaşılan çekirdek, radyo saati).

| # | Faz / tarih | Değişen şey | Adım | Başarı | Geçerli mi? | Ayrıntı |
|---|---|---|---|---|---|---|
| 1 | Naive, 07-21 | Deterministik, RSRP +50…−4 dBm, gürültü yok | ~40k | anlamsız | ❌ Doygun gözlem, RLF hiç tetiklenmedi | Bu dosya, Deney 1 |
| 2 | Phase 2, 07-22 | σ = 6 dB shadowing, rastgele hız, −44…−140 dBm | 50k | ~%2 (%98 RLF) | ❌ Gaslighting (H16) | Bu dosya, Deney 2; (iç çalışma kaydı) |
| 3 | Phase 5, 07-23 | Gaslighting düzeltildi, Box aksiyon | ~30k | %8 → %18 (son 50 bölüm) | ⚠️ TTT reset (H17) ve jitter | (iç çalışma kaydı) |
| 4 | Phase 6, 08-05 | Thrashing −2.0, hız normalizasyonu | 48k | %7.5 | ⚠️ %97.5 jitter (H18), ceza sinyali boğdu | (iç çalışma kaydı) |
| 5 | Phase 7, 08-19 | Thrashing −0.5 | ~18k | %8.9 | ❌ Yanlışlıkla eski checkpoint'ten devam etti | (iç çalışma kaydı) |
| 6 | Tabula rasa, 08 | MultiDiscrete [16,16] | 51k | %8.5 (%7.3 → %11) | ⚠️ Rastgeleye yakın; kazanç anlamlı değil | (iç çalışma kaydı) |
| 7 | Phase 8, 08-20 | 4-boyutlu state, MultiDiscrete | 49.5k | %8.3 | ⚠️ "Action camping" (A3 = 10–12 dB) | (iç çalışma kaydı) |
| 8 | Phase 9.2, 10-06 | V5: 9-boyutlu state, event-driven log | 51k | %0 | ❌ eNB logları boş, HO hiç görülmedi (H04) | (iç çalışma kaydı) |
| 9 | Phase 9.3 gate, 10-11 | Log yolu, T310 (2 adım), sabit 3GPP politikası | 15 bölüm | 7/15 | ✅ Boru hattı çalışıyor | `logs/sanity_check.csv` |
| 10 | V6 surrogate, 10-12 | Paylaşılan çekirdek, UMa kanalı, RE başına gürültü, T310 RLF, yeni ödül | 300k (8 env) | %100 (RLF 0) | ✅ Boru hattı testi; **3GPP'nin altında** (aşağıya bakın) | `results/benchmark_surrogate.csv` |
| 11 | Canlı testbed, 10-14 | Yeni broker + H23–H27 düzeltmeleri, sabit 3GPP politikası | 5 bölüm | **5/5** (RLF 0) | ✅ Gate geçti; HO/bölüm testbed 1.40 = surrogate 1.40 | aşağıda |
| 12 | 2×2 headroom, 10-14/15 | 4 senaryo, ayrık arama/değerlendirme seed'leri (150+150) | — | — | ✅ Adaptasyon headroom'u 4 senaryoda da ≈ 0 | aşağıda |
| 13 | Ubuntu 26.04 sonrası canlı testbed, 10-29 | Yeniden derlenmiş srsRAN + Open5GS, Python 3.14 `.venv` | 5 bölüm | **5/5** (RLF 0) | ✅ Gate geçti; HO/bölüm 1.40 = surrogate (Deney 11 ile aynı). Radyo/duvar 0.49: sistem `power-saver` profilindeydi (~1.2 GHz) | H28 |
| 14 | Aynı, `performance` güç profiliyle, 10-29 | Yalnızca güç profili değişti | 5 bölüm | **5/5** (RLF 0) | ✅ Radyo/duvar **0.92**, adım 0.53 s, reset 7.1 s (yükseltme öncesinden biraz hızlı) | H28 |
| 15 | Tanı ölçümleri (surrogate, v6 ödül), 11-13 | 256 sabit ayarın tamamı × 150 bölüm; ayar değiştirme sıklığı testi | — | — | ✅ Bölüm başına geriye dönük üst sınır: 2 hücre +%1–2, 4 hücre +%4–6; sık ayar değişikliği HO'yu bastırıyor (A21) | aşağıda |
| 16 | A17 doğrulaması (surrogate, v6 ödül), 11-19 | UE ölçümüne bağımsız Gauss hata (σ = 0 / 2 / 4 dB), L3 k = 4 ve k = 0; 4 A3 × 16 TTT × 100 bölüm | — | — | ⚠️ A17 kısmen doğrulandı: hata + k = 4'te en iyi TTT hâlâ 0; yalnız k = 0'da TTT gerekli (320–480 ms) | aşağıda |
| 17 | A17 / J3 ön deneyi: hızlı sönümleme + ölçüm hatası (surrogate, v6 ödül), 12-02 | Gölgeleme ilinti 36.1 m (J1); 6 koşul × 4 hız × 128 ayar × 150 bölüm | — | — | ✅ Koşul d'de en iyi TTT her hızda 0 (yorum kuralı 3); ns-3 tekrarı (N-D17) bekliyor | aşağıda |
| 18 | Testbed hız testi (D14), 12-24 | 100 ve 50 PRB tek kopya; 50 PRB'de 2 ve 3 paralel kopya; `performance` | 5+5; 2 × 2; 3 × 2 | hepsi başarılı (RLF 0) | ✅ Radyo/duvar 0.94 → 0.95 (50 PRB); 3 kopyada kopya başına 0.92, toplam 2.76. Sınır bellek | aşağıda |
| 19 | ns-3 7 hücre hız testi (D14), 12-24 | ns-3.49 LTE, `optimized`; 6 koşul × 3 tekrar, 1–18 paralel işlem | 60–100 s'lik koşular | — | ✅ Ana koşul **30.5 × gerçek zaman** (ölçüt ≥ 5); 12 işlemde toplam ≈ 250 ×. D14 kesinleşti | aşağıda |

**Ortak sonuç:** Başarısızlıkların büyük kısmı ajandan değil ortamdan kaynaklandı (ölçüm hattı hataları, ödül tasarımı, TTT reset). Ayrıca 50k adım × 0.5 s ≈ 24 PPO güncellemesi demek, bu da PPO için çok küçük bir bütçe. Bir sonraki deney ancak A1–A5 açık sorunları kapatıldıktan sonra anlamlı olur (`hatalar_ve_cozumler.md`).

**Kural (yeni):** Her deney satırına aynı fizik ve aynı seed setiyle ölçülmüş oracle / en iyi sabit / 3GPP / rastgele referansları eklenecek; sonuç bunlara göre yorumlanacak.

### Deney 10 ayrıntısı: V6 surrogate ve adaptasyon kazanç alanı (2026-10-12)
200 eşleştirilmiş bölüm (seed 10000–10199). Getiri = bölüm ödülü toplamı, ±95% güven aralığı.

| Politika | Getiri | HO/bölüm | Ping-pong/bölüm | Reconfig/bölüm |
|---|---|---|---|---|
| En iyi sabit (A3 = 7 dB, TTT = 0) | **34.70 ± 1.80** | 1.33 | 0.005 | 1 |
| 3GPP sabit (3 dB, 320 ms) | 33.78 ± 1.84 | 1.83 | 0.09 | 1 |
| 3GPP hıza göre ölçeklenmiş TTT | 33.64 ± 1.88 | 1.88 | 0.13 | 1 |
| PPO, 300k adım (`smoke_sur_v6`) | 30.21 ± 1.72 | 1.72 | 0.07 | **41** |
| Rastgele | 9.98 ± 4.17 | 1.06 | 0.04 | 47 |

**Izgara çalışması** (`benchmark.py --grid`, 144 sabit ayar × 200 bölüm): Hız aralığına göre en iyi sabit ayarı seçen "oracle" politika, tek en iyi sabit ayardan yalnızca **0.07 ± 0.11 getiri (%0.2)** daha iyi. Hız aralıklarına göre en iyi ayarlar şöyle: A3 = 5 / 8 / 5 / 8 dB, TTT hepsinde 0.

**Yorum:**
1. Bu senaryoda (iki hücre, düz yol, tek UE, hızlı sönümleme yok, ISD 500 m) duruma göre parametre değiştirmenin kazanç alanı istatistiksel olarak sıfır. **Hiçbir RL ajanı en iyi sabit ayarı anlamlı biçimde geçemez.** Bu, ajanın değil senaryonun sınırıdır (açık sorun A15).
2. PPO'nun deterministik politikası bile bölüm başına 41 kez yeniden yapılandırma yapıyor ve her biri −0.1 maliyet getiriyor. 300k adım bu politikanın kararlı hale gelmesi için yetmedi. Ancak (1) nedeniyle daha uzun eğitim olsa bile tavan, en iyi sabit ayardır.
3. Eski "ortam kazanılamaz" bulgusu (oracle %25–28) büyük ölçüde SINR birim hatasından (H19) kaynaklanıyordu. Doğru gürültüyle oracle ve makul sabit ayarlar RLF yaşamıyor.

### Deney 11 ayrıntısı: canlı testbed doğrulaması (2026-10-14)
Seed 20000–20004, sabit 3GPP (3 dB / 320 ms), `scripts/sanity_check_3gpp.py 5`.

| | Testbed | Surrogate (aynı seed'ler) |
|---|---|---|
| Başarı | 5/5 | 5/5 |
| RLF | 0 | 0 |
| HO / bölüm | 1.40 | 1.40 |

- **Radyo/duvar oranı 0.87.** Bir RL adımı (0.5 s radyo) 0.57 s duvar saati sürüyor. Eski sistemde 0.5 s'lik duvar saati beklemesi yalnızca ~0.1–0.17 s radyo zamanına karşılık geliyordu (eski broker'la ölçülen oran 0.2–0.35).
- **HO gecikmesi** (MeasurementReport → HO tamamlandı, radyo zamanı, 7 HO): p50 **63 ms** (p10–p90: 59–64 ms). Surrogate `UEConfig.ho_prep_s` buna göre 0.063 s'ye ayarlandı.
- **Reset** 7.5 s sürüyor: UE'nin cell 0'a bağlanması ~1 s, ardından bayat komşu ölçümlerinin silinmesi için 6 s bekleme (H26).
- Bu noktaya gelinceye kadar düzeltilen hatalar: H23 (IQ tip yükseltmesi), H24 (log tamponu), H25 (yanlış build klasörü), H26 (bayat komşu ölçümü), H27 (DL akış kırpma) ve reestablishment/RNTI takibi.


### Deney 12 ayrıntısı: 2×2 headroom haritası (2026-10-15)
`scripts/benchmark.py --scenario <ad> --grid`. 144 sabit (A3, TTT) çifti ve anlık hıza göre (0–3 / 3–15 / 15–25 / 25+ m/s) ayar seçen adaptif politika arama seed'lerinde seçildi, ayrı değerlendirme seed'lerinde raporlandı. `legacy` 100+100 bölüm, diğerleri 150+150 bölüm.

| Senaryo | En iyi sabit | Hıza göre adaptif | 3GPP sabit | 3GPP hız ölçekleme | **Adaptasyon headroom'u** | En iyi sabit vs 3GPP |
|---|---|---|---|---|---|---|
| `legacy` (2 hücre, sabit hız) | 35.45 (6 dB, 0 ms) | 34.88 | 34.72 | 34.74 | **−0.56 ± 1.49** | +%2 |
| `straight2_var` (2 hücre, değişken hız) | 63.38 (7 dB, 0 ms) | 63.38 | 62.91 | 62.52 | **0.00** | +%0.7 |
| `corner4_const` (4 hücre, sabit hız) | 40.35 (6 dB, 0 ms) | 40.05 | 35.95 | 36.88 | **−0.30 ± 1.02** | **+%12** |
| `corner4_var` (4 hücre, değişken hız) | 67.55 (5 dB, 0 ms) | 67.86 | 63.05 | 61.16 | **+0.32 ± 0.40** | **+%7** |

**Bulgular:**
1. **Adaptasyon headroom'u dört senaryoda da sıfırdan ayırt edilemiyor** (en fazla %0.5). Yalnızca hıza bakarak ayar değiştiren hiçbir politika, iyi seçilmiş tek bir sabit ayarı anlamlı biçimde geçemiyor. A1 kapısı geçilmedi.
2. **Kalibrasyon kazancı ise var ve geometriyle büyüyor:** iyi seçilmiş sabit ayar 3GPP varsayılanını 2 hücrede ~%1–2, 4 hücrede **%7–12** geçiyor. Kazancın kaynağı adaptasyon değil, doğru sabit ayarı bulmak.
3. **3GPP'nin hız ölçeklemesi hiçbir senaryoda yardım etmiyor**, değişken hızlı 4 hücrede zarar veriyor (61.16'ya karşı 63.05).
4. **En iyi TTT her yerde 0 ms.** Bunun muhtemel nedeni modelde ölçüm gürültüsü ve hızlı sönümleme olmaması. L3 filtresi gürültüsüz RSRP'yi zaten yumuşatıyor, TTT yalnızca gecikme ekliyor. Literatürde TTT'nin (ve onun hıza göre ayarlanmasının) değeri tam olarak ölçüm dalgalanmalarından geliyor (López-Pérez ve ark. 2012). Bu, modelin bir gerçekçilik eksiği ve aynı zamanda bir sonraki headroom adayı.

5. **Literatürle tutarlı (2026-11-13 notu):** Legg ve ark. 2010'da L3 filtre (K = 4) varken HO sıklığı TTT'ye duyarsız, K = 0'da güçlü biçimde bağımlı; Vasudeva ve ark. 2017'de TTT ping-pong'u yalnızca sönümleme varken azaltıyor. Bizim modelimiz tam bu "L3 filtreli, sönümlemesiz" rejimde. Bu deney bir ön gözlemdir; makalede kanıt olarak değil tasarım gerekçesi olarak kullanılır.

### Deney 13–14 ayrıntısı: Ubuntu 26.04 sonrası canlı gate (2026-10-29)
Aynı seed'ler ve aynı sabit 3GPP politikası (Deney 11 ile birebir). Sonuçlar değişmedi, yalnız hız değişti: `power-saver` profilinde radyo/duvar 0.49, `performance` profilinde 0.92. Testbed'i çalıştırmadan önce `powerprofilesctl get` kontrol edilmeli. Ayrıntı: `hatalar_ve_cozumler.md` H28.


### Deney 15 ayrıntısı: sabit ayar taraması ve ayar değiştirme sıklığı (2026-11-13)
`scripts/analysis/fixed_sweep.py`. Surrogate, mevcut (v6) ödül; `handover/` kodu değişmedi. **Ön gözlem; makale kanıtı değil.**

**(a) Bölüm başına geriye dönük en iyi sabit ayar** (`sweep`): 16 × 16 = 256 sabit ayar, tohum 10000–10149. En iyi sabit ilk 75 tohumda seçildi, son 75 tohumda raporlandı. "Geriye dönük en iyi" her bölümde 256 ayarın en iyisidir (ortam verilen tohumda deterministik); bölüm içinde ayar değiştirmeyen her politikanın üst sınırıdır ve iyimserdir (gölgelemenin tamamını bilir).

| Senaryo | En iyi sabit | 3GPP | Geriye dönük en iyi | Üst sınır (± %95 GA) |
|---|---|---|---|---|
| `legacy` | 34.01 (8 dB, 0 ms) | 33.23 | 34.73 | +0.73 ± 0.15 (%2.1) |
| `straight2_var` | 62.84 (6 dB, 0 ms) | 62.20 | 63.52 | +0.68 ± 0.16 (%1.1) |
| `corner4_const` | 39.28 (6 dB, 0 ms) | 35.52 | 40.91 | +1.63 ± 0.50 (%4.2) |
| `corner4_var` | 66.11 (4 dB, 0 ms) | 60.89 | 69.82 | +3.71 ± 0.97 (%5.6) |

**(b) TTT ekseni:** UE 200 ms'de bir ölçtüğü için TTT 0–160 ms aynı HO davranışını veriyor (`legacy`, A3 = 8 dB: yedisinde HO/bölüm 1.23); fark yalnız gecikme. TTT ≥ 1024 ms çoğu ayarda RLF (%93–100) (A22).

**(c) Ayar değiştirme sıklığı** (`churn`, `legacy`, tohum 10000–10099):

| Politika | Getiri | HO/bölüm | RLF |
|---|---|---|---|
| Sabit 3 dB / 320 ms | 34.72 | 1.88 | %0 |
| A3 her adımda 3 ↔ 4 dB, 320 ms | 16.52 | 1.18 | %21 |
| A3 her 4 adımda 3 ↔ 4 dB, 320 ms | 33.67 | 1.70 | %0 |
| Sabit 3 dB / 640 ms | 34.92 | 1.58 | %0 |
| A3 her adımda 3 ↔ 4 dB, 640 ms | −34.39 | 0.00 | **%100** |
| A3 her 4 adımda 3 ↔ 4 dB, 640 ms | 15.56 | 1.09 | %28 |

**Bulgular:**
1. Deney 12'deki "headroom ≈ 0" yalnız **hıza göre** uyarlama için geçerli. Bölüme göre uyarlamanın üst sınırı iki hücrede %1–2, dört hücrede %4–6 ve sıfırdan ayrık. Ajanın görebildiği bilgiyle bunun ne kadarına ulaşılabileceği henüz ölçülmedi.
2. Her ayar değişikliği TTT sayacını sıfırladığı için (standarda uygun) 1 dB'lik zararsız bir gidip gelme bile handover'ı bastırıyor. 0.5 s'de bir rastgele ayar deneyen bir öğrenici ayarın etkisini göremez (A21).
3. 1, §1.3, §1.4.

### Deney 16 ayrıntısı: A17 doğrulaması, ölçüm hatası ve TTT (2026-11-19)
`scripts/analysis/a17_noise_check.py`. Surrogate, v6 ödül, `handover/` kodu değişmedi. Yalnız UE'nin **ölçümüne** (L3 filtreye giren RSRP) hücre ve ölçüm başına bağımsız Gauss hata eklendi; RLF ve throughput'u belirleyen gerçek SINR değişmedi. A3 ∈ {2, 3, 4, 6} dB × 16 TTT, tohum 10000–10099 (seçim ve rapor aynı tohumlarda; amaç yön göstermek). **Ön gözlem; makale kanıtı değil.**

**Kod kontrolü:** `handover/channel.py` yalnız yol kaybı + gölgeleme üretiyor (hızlı sönümleme yok); `surrogate._ue_tick` L3 filtreye kanalın gürültüsüz RSRP'sini veriyor (`surrogate.py:135`); broker da aynı model değerlerini kullanıyor. A17'nin "modelde ölçüm hatası ve hızlı sönümleme yok" kısmı **doğru**.

| Senaryo | σ | L3 k | En iyi (A3, TTT) | Getiri | Not |
|---|---|---|---|---|---|
| `legacy` | 0 | 4 | 6 dB, 0 ms | 35.45 | Bugünkü durum |
| `legacy` | 2 dB | 4 | 6 dB, 0 ms | 35.44 | TTT küçük A3'te ping-pong'u azaltıyor (A3 = 2: 0.46 → 0.00), ama büyük A3 aynı işi yapıyor |
| `legacy` | 4 dB | 4 | 6 dB, 0 ms | 34.94 | A3 = 2'de TTT 0 → 640 ms: ping-pong 1.27 → 0.02 |
| `legacy` | 4 dB | **0** | **3 dB, 480 ms** | 34.90 | TTT 0'da ping-pong 3.7 ve RLF %24 (A3 = 3); TTT gerekli |
| `corner4_var` | 0 | 4 | 4 dB, 0 ms | 67.36 | |
| `corner4_var` | 2 dB | 4 | 6 dB, 0 ms | 68.39 | |
| `corner4_var` | 4 dB | 4 | 6 dB, 0 ms | 61.83 | A3 = 4'te TTT 256 ms (61.2) TTT 0'dan (52.7) iyi; ama en iyi yine büyük A3 + TTT 0 |
| `corner4_var` | 4 dB | **0** | **6 dB, 320 ms** | 55.89 | TTT 0'da RLF %40 (A3 = 6); uzun TTT'de geç HO ile RLF: gerçek ödünleşim |

**Bulgular:**
1. A17'nin "TTT işlevsiz çünkü ölçüm hatası yok" açıklaması **yalnız kısmen doğru.** L3 filtre (k = 4, srsRAN ve ns-3 varsayılanı) bağımsız hatayı büyük ölçüde süzüyor; büyük bir A3 ofseti TTT'nin işini görüyor ve en iyi ayar TTT = 0'da kalıyor. Bu, legg2010simulation'daki "offset, TTT ve K birbirinin yerine geçebilir; K = 4'te TTT'ye duyarsızlık" bulgusuyla tutarlı.
2. TTT ancak filtre zayıfken (k = 0) gerekli hâle geliyor ve o zaman TTT ile RLF arasında gerçek bir ödünleşim çıkıyor (dört hücrede uzun TTT geç handover → RLF).
3. Gölgelemenin yol boyunca dalgalanması σ = 0'da bile TTT'ye bir iş veriyor (küçük A3'te ping-pong'u azaltıyor); sorun TTT'nin işlevsizliği değil, ofsetin aynı işi daha ucuza yapması.
4. **Senaryoya etkisi:** bağımsız (zamanla ilintisiz) hata, L3 filtre tarafından yutulduğu için gerçekçi bir dalgalanma modeli değil. Faz 1a'da dalgalanma **zamanla ilintili ve hıza bağlı** olmalı (yaya hızında yavaş, araç hızında hızlı değişen; L1'in 200 ms'lik ortalamasından sonra kalan kısım), ve L3 k bir Faz 2 faktörü olmalı. Bunun için srsUE'nin gerçek ölçüm hatası (Faz T, Tc) önemli bir girdi.
5. Sınırlılık: tek gürültü tohumu, 100 bölüm, seçim ve rapor aynı tohumlarda; sayılar yön gösterir.

### Deney 17 planı: hızlı sönümleme ve ölçüm hatası TTT'yi işe yarar kılıyor mu? (2026-12-02, onaylı; sonuç 2026-12-04, ns-3 tekrarı bekleniyor)
`scripts/analysis/a17_fading_check.py` (`selftest`, `run`, `report`). Surrogate, v6 ödül; `handover/` kodu değişmedi. Umut onayı: yöntem, N_f ≈ 5 ve N_f = 1 duyarlılığı, hızlar, yorum kuralı, gölgeleme 36 m.

**Ne test ediliyor, ne edilmiyor:** yalnız ölçüme giren dalgalanmanın (hızlı sönümleme, ölçüm hatası; gölgeleme arka planda) TTT'nin işlevine ve en iyi ayarın hıza bağlılığına etkisi. Yeni fitness, RLF sonrası devam, 7 hücre, gözlem / eylem kararları, PPO, GA / GWO, 50 PRB, ns-3 ve testbed **test edilmiyor**.

**Ölçüm yolu (her hücre, her 10 ms):** büyük ölçekli RSRP × hızlı sönümleme gücü (Rayleigh; Clarke / Jakes sinüs toplamı, 16 sinüs; Doppler f_d = v · 2.6 GHz / c; N_f bağımsız frekans dalının ortalaması) → 200 ms'lik L1 doğrusal ortalaması → + Gauss hata σ dB → L3 (k = 4) → A3 / TTT. RLF ve throughput ortalama (büyük ölçekli) SINR'dan (J3).

**Koşullar:** a50 (Deney 15 modeli, ilinti 50 m), a (J1, 36.1 m), b (yalnız hata 1.216 dB), c (yalnız sönümleme, N_f = 5), **d (ana: sönümleme N_f = 5 + hata 1.216 dB)**, e (sönümleme N_f = 1 + hata; en kötü durum). Senaryo `corner4` (4 hücre, L rota); sabit hız 2, 11, 27 m/s ve değişken profil. A3 ∈ {0, 1, 2, 3, 4, 5, 6, 8} dB × 16 TTT; tohum 10000–10149 (ilk 75 seçim, son 75 rapor); sönümleme ve hata tohuma bağlı (eşli).

**Model doğrulaması (`selftest`, 2026-12-02):** ortalama güç 1.002; güç oto-ilintisi kuramsal J0² ile birebir (2 m/s'de 2 / 5 / 10 / 20 ms: 0.98 / 0.86 / 0.53 / 0.02, kuram 0.98 / 0.86 / 0.53 / 0.01). 200 ms'lik L1 ortalamasının standart sapması: N_f = 1'de 1.59 dB (2 m/s), 1.00 dB (27 m/s); N_f = 5'te 0.70 / 0.44 dB. (10 ms'lik örnekleme yüksek hızda dalgalanmayı biraz fazla gösterir; gerçek UE daha sık örnekler.)

**Önceden yazılan yorum kuralı:**
1. d'de en az bir hızda "TTT faydası" (TTT > 0 olan en iyi ayar − TTT = 0 olan en iyi ayar; seçim tohumlarında seçilip rapor tohumlarında eşli fark) > 0 ve %95 GA sıfırı kapsamıyorsa: TTT işlevsel; J3 doğru yolda.
2. En iyi TTT hızlar arasında farklıysa: hıza göre uyarlamanın payı var (F2 için olumlu işaret).
3. d'de en iyi TTT her hızda 0 ise e'ye bakılır; orada da 0 ise L3 k ve ölçüm bant genişliği sözleşmede ana faktör olur, headroom beklentisi düşürülür ve bu F2'nin olumsuz sonuç dalı lehine bir ön gözlem olarak kaydedilir.

**Uyarılar:** eski ödül (yön bilgi taşır; ham göstergeler de raporlanır); 4 hücre; N_f ≈ 5 tahmin (6 PRB ölçüm bandı, ≈ 200 kHz uyum bant genişliği varsayımı); ön gözlem, kanıt değil.

**Çalıştırma notu (2026-12-02):** 24 parça (6 koşul × 4 hız); tahmini toplam ≈ 4 saat, sürenin ≈ %70'i 2 m/s (bölüm başına ≈ 880 adım). İlk tahmin (1–2 saat) iyimserdi. Sonuçlar `results/deney17/<koşul>_<hız>.npy` (git dışı); kayıt `results/deney17_run.log`.
**Kaldığı yerden devam:** betik biten parçaları atlıyor; bilgisayar kapanırsa yalnız koşmakta olan parça kaybolur. Devam: `nohup .venv/bin/python scripts/analysis/a17_fading_check.py run --out results/deney17 --workers 18 > results/deney17_run.log 2>&1 &`. Devam etmeden önce bütün `.npy` dosyalarının `np.load` ile açıldığı kontrol edilir (kaydetme sırasında kapanma yarım dosya bırakırsa silinip yeniden koşulur).
**Durum (2026-12-03 sabah, bilgisayar kapatılırken):** 21/24 parça bitti ve dosyalar kontrol edildi: değişken hız, 27 m/s ve 11 m/s'nin altışar koşulu; 2 m/s'nin a50, a, b koşulları. Kalan: 2 m/s'nin c, d, e (sönümlemeli; parça başına ≈ 45 dk). c koşmaktaydı, kaybolur.
**Ara gözlem (yorum kuralı ana koşul d'ye bakar; d henüz yok):** değişken hız, 27 ve 11 m/s'de bütün koşullarda (d dahil) en iyi TTT = 0, "TTT faydası" ≤ 0 ve GA sıfırı kapsıyor. **2 m/s, koşul b (yalnız ölçüm hatası 1.216 dB):** en iyi ayar 3 dB / **480 ms**, TTT faydası **+2.27 ± 0.78** (getiri ≈ 420; ≈ %0.5). Yaya hızında gerçekçi ölçüm hatasıyla TTT'nin ilk kez işe yaradığı ve en iyi TTT'nin hıza göre değiştiği ilk işaret. Küçük bir etki; d ve e beklenmeli; ns-3'te tekrar şartı geçerli.

**Colab değerlendirmesi (2026-12-02):** Umut'un Google AI Pro aboneliği ayda 200 Colab işlem birimi veriyor (Eylül 2026 duyurusu; Türkiye'de açık olup olmadığı ve hesap durumu kontrol edilmedi), ama arka planda çalıştırma yalnız Ultra / ayrı Colab Pro+'ta; bilgisayar kapanınca Colab oturumu da durur. Deney yalnız CPU kullanıyor; Colab'ın en büyük CPU oturumu ≈ 8 çekirdek (2024 tarihli ikincil kaynak), yerel makine 18 çekirdekle koşuyor. Sonuç: Colab bu deney için ne hızlandırıyor ne de kapalı makinede sürdürüyor; kaldığı yerden devam yeterli.

**Sonuç (2026-12-04, 24/24; `report`):**

| Koşul | 2 m/s | 11 m/s | 27 m/s | değişken |
|---|---|---|---|---|
| a50 | 3 / 0 (−0.12 ± 0.01) | 5 / 0 (−0.05 ± 0.13) | 6 / 0 (−0.88 ± 1.53) | 4 / 0 (−0.12 ± 0.01) |
| a | 4 / 0 (−0.16 ± 0.01) | 6 / 0 (−1.48 ± 2.04) | 8 / 0 (−1.79 ± 2.33) | 5 / 0 (−0.13 ± 0.01) |
| b | **3 / 480 (+2.27 ± 0.78)** | 5 / 0 (−0.76 ± 0.34) | 8 / 0 (−0.10 ± 0.01) | 6 / 0 (−3.92 ± 6.11) |
| c | 3 / 480 (+0.16 ± 0.54) | 6 / 0 (−2.27 ± 3.89) | 6 / 0 (−2.02 ± 3.00) | 6 / 0 (−0.12 ± 0.01) |
| **d** | **4 / 0** (−0.17 ± 0.01) | **5 / 0** (−0.15 ± 0.01) | **5 / 0** (−2.58 ± 2.76) | **5 / 0** (−0.12 ± 2.40) |
| e | 4 / 0 (−5.25 ± 9.95) | 5 / 0 (−2.36 ± 3.07) | 6 / 0 (−0.86 ± 1.49) | 6 / 0 (−2.87 ± 3.02) |

Hücre: seçim tohumlarında en iyi A3 dB / TTT ms (rapor tohumlarında "TTT faydası" ± %95 GA). Hıza özel en iyi ayarın ortak en iyi ayara üstünlüğü (adım başına getiri): d'de +0.3 ± 0.9 %, 0, 0; tek dikkat çeken e / 2 m/s +4.2 ± 3.3 % (A3 farkı, TTT değil).

**Yorum kuralına göre:**
1. d'de hiçbir hızda TTT faydası > 0 değil → kural 1 sağlanmadı.
2. d'de en iyi TTT her hızda 0 → hıza göre TTT uyarlaması işareti yok; en iyi A3 4–5 dB arasında, hıza özel ayarın kazancı GA içinde.
3. e'de de en iyi TTT her hızda 0 → **kural 3 dalı:** L3 k ve ölçüm bant genişliği (N_f) sözleşmede ana faktör olur, headroom beklentisi düşürülür; bu, F2'nin olumsuz sonuç dalı lehine bir **ön gözlemdir**.

**Ek gözlem:** b / 2 m/s'deki faydayı (+2.27) sönümleme eklenince (d) kaybediyoruz. d / 2 m/s'de TTT ≥ 256 ms'de RLF artıyor (b: 0.00, d: 0.03 → 480 ms'de 0.11). Olası açıklama (doğrulanmadı): ölçüm dalgalandıkça A3 koşulu kısa süre bozulup TTT sayacı sıfırlanıyor ve HO gecikiyor. Bu, TTT'nin "süzme" yararına karşı çalışan bir mekanizma; ns-3 tekrarında aynı göstergeler (RLF, ping-pong, HO sayısı TTT'ye göre) bakılacak.

**Sınırlar:** eski v6 ödülü; 4 hücre, L rota; L3 k = 4 sabit; N_f = 5 tahmin; tek UE. Ön gözlem; sözleşmede kesin gerekçe olarak kullanılmadan önce N-D17 (ns-3) ile tekrar edilecek.

**ns-3'te tekrar şart (Umut, 2026-12-02):** "bizim ortamın güvenilirliği belli değil." Deney 17'nin sonucu, ns-3'te aynı soruyla tekrarlanmadan deney sözleşmesinde kesin bir tasarım gerekçesi olarak kullanılmaz. Plan: `ns3_notlari.md` §8.

### Deney 18 ayrıntısı: 50 PRB ve testbed hızı (2026-12-24)
Betikler: `scripts/analysis/testbed_speed.py`, `scripts/launch/run_copies.sh`. 2 hücre, `baseline_3gpp`, i7-12700H (6 hızlı + 8 yavaş çekirdek), 15 GB bellek, prizde. Tek kopya tohum 20000–20004; paralel kopyalar 20000–20001.

| Koşu | Radyo / duvar (kopya başına) | Toplam | 0.5 s adım | Sıfırlama | İşlemci (çekirdek, kopya başına) | Bütün bellek kullanımı |
|---|---|---|---|---|---|---|
| 100 PRB, 1 kopya | 0.940 | 0.94 | 0.532 s | 7.0 s | 1.66 | — |
| 50 PRB, 1 kopya | 0.948 | 0.95 | 0.528 s | 6.9 s | 1.15 | — |
| 50 PRB, 2 kopya | 0.956 / 0.956 | 1.91 | 0.523 s | 6.7 s | 1.23 | 9.3 GB |
| 50 PRB, 3 kopya | 0.919 / 0.921 / 0.919 | **2.76** | 0.544 s | 6.9 s | 1.83 | 12.1 GB |

- **50 PRB geçti:** 5/5 bölüm, RLF ve yığın RLF 0. HO sayıları (1, 1, 3, 1, 1) 100 PRB ve surrogate ile aynı. Hız kazancı %1: tavanı sürücünün gerçek zamanlı beklemesi koyuyor (`rf_zmq_imp.c:714`).
- **Sınır bellek:** 2 hücreli kopya ≈ 2.8 GB (srsENB ≈ 0.8, srsUE ≈ 0.9, Open5GS ≈ 0.4). srsRAN `mlockall` ile belleği kilitliyor, takas alanı işe yaramaz. 3 kopyadan sonra 3.1 GB boş kaldı; 4. kopya denenmedi (koruma eşiği 4.5 GB). %90 hız sınırına ulaşılmadı.
- `nof_prealloc_ues = 1` srsENB belleğini değiştirmedi (789 MB); `nof_phy_threads = 1` ile 656 MB (hıza etkisi ölçülmedi).
- 3 kopyada kopya başına işlemci 1.23'ten 1.83 çekirdeğe çıkıyor (nedeni ayrılmadı; olası: yavaş çekirdekler ve paylaşılan iş parçacıkları).

**7 hücre tahmini (ölçüm değil):** bellek ≈ 7 × 0.8 + 0.9 + 0.4 + veritabanı ≈ 7 GB → bu bilgisayara **1 kopya** sığar. İşlemci ≈ 7 × 0.24 + 0.32 + broker 0.34 × 3.45 ≈ 3.2 çekirdek (broker'ın toplama işi 2 hücrede 21 µs, 7 hücrede 74 µs / 1 ms'lik blok; oran 3.45). UE'nin 6 komşu ölçmesinin yükü dahil değil. Toplam hız tavanı < 1.
**Karar tablosuna göre:** 7 hücrede R < 1 → bu bilgisayarda srsRAN yalnız test ve kalibrasyon. D14 kararı Umut'ta.
**Sınırlar:** az bölüm (hız için yeterli, sadakat için değil); 7 hücre broker genelleşmeden (Tg) ölçülemez; dizüstü sonucu sunucuya doğrudan ölçeklenmez.

### Deney 19 ayrıntısı: ns-3'te 7 hücreli senaryonun hızı (2026-12-24)
Kod: `ns3/ho-speed.cc`, `ns3/build.sh`, `scripts/analysis/ns3_speed.py` (`single`, `parallel`, `check`). i7-12700H, `performance`, prizde. ns-3 kaynağı değişmedi; hızlı derleme `~/ns-3-opt` altında.

| Koşul (tek işlem, 60 s, 11 m/s) | Hız (3 tekrarın ortancası) |
|---|---|
| r: 2 hücre, 25 PRB, ideal RRC, trafik | 61.7 × |
| s1: 2 hücre, 50 PRB, ideal RRC | 67.1 × |
| s2: 7 hücre, 50 PRB, ideal RRC | 38.8 × |
| s3: 7 hücre, 50 PRB, gerçek RRC | 38.9 × |
| **ana: s3 + hızlı sönümleme** | **30.5 ×** |
| ana + trafik | 22.2 × |

Tekrarlar arasındaki fark ≤ %1.5.

| Aynı anda (ana koşul, 100 s) | Ortanca | Toplam | En yavaş |
|---|---|---|---|
| 1 | 30.4 × | 30 × | 30.4 × |
| 6 | 26.2 × | 157 × | 25.9 × |
| 12 | 20.4 × | 250 × | 15.6 × |
| 18 | 14.1 × | 259 × | 11.6 × |

12 işlemden sonra kazanç neredeyse yok. Bellek sınır değil.

**Doğruluk kontrolleri (geçti):** aynı tohum iki kez aynı sonuç; `default` ve `optimized` derleme iki tohumda aynı (olay, HO, RLF, rapor sayıları); ayar etkili (27 m/s, 6 tohum: 0 dB / 0 ms'de toplam 20 HO, 0 RLF; 8 dB / 640 ms'de 11 HO, 3 RLF). Son satır yalnız ayarın işlediğini gösterir, hangi ayarın iyi olduğunu değil.

**Hesap (ölçülen hızla, tahmin):** 139 radyo saatlik eğitim (1 milyon adım) tek işlemde ≈ 4.6 saat; 12 tohum aynı anda ≈ 7 saat (en yavaş işlem ≈ 9 saat). 256 ayar × 150 bölüm × 180 s'lik tarama ≈ 8 saat.
**Sınırlar:** gölgeleme, ölçüm hatası ve Python köprüsü henüz yok; eklenince yeniden ölçülecek. Sönümleme izi 60 km/h, UE hızından bağımsız. Tek UE.

---

> **Not.** Deney 1–9 (Temmuz–Ekim 2026) projenin ilk prototipine aittir ve ölçüm hattı hatalarından
> etkilenmiştir; sonuçları yukarıdaki özet tabloda özetlenir, ayrıntılı kayıtları proje geçmişinde
> tutulur. Deney 10'dan itibaren ortam yeniden yazıldığı için karşılaştırmalar yalnız Deney 10 ve
> sonrası arasında yapılır.
