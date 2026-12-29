# Arama kaydı

Her arama bir satır. "Yeni aday", daha önce `kaynak_listesi.csv` dosyasında olmayan ve başlık/özet elemesine giren eser sayısıdır. Ham sonuçlar `aramalar/sonuclar/` altında.

| # | Tarih | Veritabanı | Sorgu (protokol ID) | Filtre | Toplam sonuç | İncelenen | Yeni aday | Not |
|---|---|---|---|---|---|---|---|---|
| 1 | 2026-10-20 | OpenAlex | `reinforcement learning handover parameter optimization time-to-trigger hysteresis` (S1) | 2010–2026, alaka sırası | 317 | ilk 50 | 41 başlıktan geçti | |
| 2 | 2026-10-20 | OpenAlex | `deep reinforcement learning mobility robustness optimization LTE 5G` (S2) | 2010–2026, alaka sırası | 3378 | ilk 50 | 17 başlıktan geçti | |
| 3 | 2026-10-20 | OpenAlex | `cell individual offset reinforcement learning load balancing handover` (S3) | 2010–2026, alaka sırası | 432 | ilk 50 | 30 başlıktan geçti | |
| 4 | 2026-10-20 | OpenAlex | `self-organizing network handover parameter optimization adaptive time-to-trigger` (S4) | 2010–2026, alaka sırası | 1804 | ilk 50 | 32 başlıktan geçti | |
| 5 | 2026-10-20 | OpenAlex | `mobility state estimation speed-dependent time-to-trigger scaling` (S5) | 2010–2026, alaka sırası | 30572 | ilk 50 | 2 başlıktan geçti | |
| 6 | 2026-10-20 | OpenAlex | `handover performance fast fading layer 3 filtering time-to-trigger ping-pong` (S6) | 2010–2026, alaka sırası | 184 | ilk 50 | 32 başlıktan geçti | |
| 7 | 2026-10-20 | OpenAlex | `srsRAN handover testbed` (S7a) | 2010–2026, alaka sırası | 154 | ilk 50 | 8 başlıktan geçti | |
| 8 | 2026-10-20 | OpenAlex | `OpenAirInterface handover reinforcement learning` (S7b) | 2010–2026, alaka sırası | 133 | ilk 50 | 8 başlıktan geçti | |
| 9 | 2026-10-20 | OpenAlex | `O-RAN xApp handover reinforcement learning` (S7c) | 2010–2026, alaka sırası | 339 | ilk 50 | 19 başlıktan geçti | |
| 10 | 2026-10-20 | OpenAlex | `sim-to-real reinforcement learning radio access network testbed digital twin` (S8) | 2010–2026, alaka sırası | 257 | ilk 50 | 5 başlıktan geçti | |
| 11 | 2026-10-20 | OpenAlex | `contextual bandit handover` (S9a) | 2010–2026, alaka sırası | 387 | ilk 50 | 18 başlıktan geçti | |
| 12 | 2026-10-20 | OpenAlex | `Bayesian optimization handover parameters` (S9b) | 2010–2026, alaka sırası | 2641 | ilk 50 | 24 başlıktan geçti | |
| 13 | 2026-10-20 | OpenAlex | `machine learning handover management survey 5G` (S10) | 2010–2026, alaka sırası | 6329 | ilk 50 | 25 başlıktan geçti | |

**2026-10-20 notları**
- 13 sorgu × 50 = 650 sonuç; tekrarlar ayıklanınca 533 tekil eser (`aramalar/aday_havuzu_2026-10-20.tsv`). Başlık elemesi `aramalar/eleme_baslik_2026-10-20.tsv` dosyasında: 163 geçti (P1 = 100, P2 = 63), 28 ilgili-kapsam-dışı, 333 konu dışı, 8 tekrar, 1 arka plan. Sayılar 14 Ekim listesindeki eserleri de içerir.
- Başlık elemesinde şüpheli eserler dahil edildi (muhafazakâr eleme). Kesin karar özet elemesinde verilecek.
- **S5 zayıf çıktı:** "mobility state estimation" ifadesi batarya, trafik ve sağlık literatürünü getiriyor; ilk 50 sonuçtan yalnızca 2'si ilgili. Ek sorgu önerisi (protokol değişikliği gerektirir): `"mobility state estimation" handover LTE`.
- **S8 zayıf çıktı:** Genel dijital ikiz literatürü baskın. Sim-to-real tarafı snowballing ile (Villa 2024, POWDER ikizi) tamamlanmalı.
- Yalnızca OpenAlex tarandı. IEEE Xplore taraması ve snowballing (Hafta 1–2) bekliyor.

| # | Tarih | Veritabanı | Sorgu (protokol ID) | Filtre | Toplam sonuç | İncelenen | Yeni aday | Not |
|---|---|---|---|---|---|---|---|---|
| 14 | 2026-10-20 | Semantic Scholar | `reinforcement learning handover parameter optimization time-to-trigger hysteresis` (S1) | 2010–2026, alaka sırası | 14 | 14 | 8 yeni, başlıktan geçti | havuzda olanlar atlandı |
| 15 | 2026-10-20 | Semantic Scholar | `deep reinforcement learning mobility robustness optimization LTE 5G` (S2) | 2010–2026, alaka sırası | 528 | 50 | 13 yeni, başlıktan geçti | havuzda olanlar atlandı |
| 16 | 2026-10-20 | Semantic Scholar | `cell individual offset reinforcement learning load balancing handover` (S3) | 2010–2026, alaka sırası | 56 | 50 | 22 yeni, başlıktan geçti | havuzda olanlar atlandı |
| 17 | 2026-10-20 | Semantic Scholar | `self-organizing network handover parameter optimization adaptive time-to-trigger` (S4) | 2010–2026, alaka sırası | 27 | 27 | 15 yeni, başlıktan geçti | havuzda olanlar atlandı |
| 18 | 2026-10-20 | Semantic Scholar | `mobility state estimation speed-dependent time-to-trigger scaling` (S5) | 2010–2026, alaka sırası | 7 | 7 | 0 yeni, başlıktan geçti | havuzda olanlar atlandı |
| 19 | 2026-10-20 | Semantic Scholar | `handover performance fast fading layer 3 filtering time-to-trigger ping-pong` (S6) | 2010–2026, alaka sırası | 0 | 0 | 0 yeni, başlıktan geçti | havuzda olanlar atlandı |
| 20 | 2026-10-20 | Semantic Scholar | `srsRAN handover testbed` (S7a) | 2010–2026, alaka sırası | 438 | 50 | 12 yeni, başlıktan geçti | havuzda olanlar atlandı |
| 21 | 2026-10-20 | Semantic Scholar | `OpenAirInterface handover reinforcement learning` (S7b) | 2010–2026, alaka sırası | 620 | 50 | 11 yeni, başlıktan geçti | havuzda olanlar atlandı |
| 22 | 2026-10-20 | Semantic Scholar | `O-RAN xApp handover reinforcement learning` (S7c) | 2010–2026, alaka sırası | 588 | 50 | 10 yeni, başlıktan geçti | havuzda olanlar atlandı |
| 23 | 2026-10-20 | Semantic Scholar | `sim-to-real reinforcement learning radio access network testbed digital twin` (S8) | 2010–2026, alaka sırası | 37 | 37 | 4 yeni, başlıktan geçti | havuzda olanlar atlandı |
| 24 | 2026-10-20 | Semantic Scholar | `contextual bandit handover` (S9a) | 2010–2026, alaka sırası | 3012 | 50 | 0 yeni, başlıktan geçti | havuzda olanlar atlandı |
| 25 | 2026-10-20 | Semantic Scholar | `Bayesian optimization handover parameters` (S9b) | 2010–2026, alaka sırası | 12984 | 50 | 1 yeni, başlıktan geçti | havuzda olanlar atlandı |
| 26 | 2026-10-20 | Semantic Scholar | `machine learning handover management survey 5G` (S10) | 2010–2026, alaka sırası | 6427 | 50 | 13 yeni, başlıktan geçti | havuzda olanlar atlandı |

**2026-10-20 Semantic Scholar notları**
- 13 sorgu 515 sonuç getirdi; OpenAlex havuzunda olmayan **379 yeni eser** çıktı (`aramalar/aday_havuzu_s2_2026-10-20.tsv`, no 534–912). Başlık elemesinde 91 eser geçti, 44'ü ilgili-kapsam-dışı, 244'ü elendi (3'ü tekrar). Özet elemesi sonunda 85 eser dahil (A 9 · B 28 · C 48), 4 elendi, 1 kapsam dışı (`aramalar/eleme_ozet_s2_2026-10-20.tsv`).
- Semantic Scholar uzun sorgularda katı davranıyor: S1 14 sonuç, S6 0 sonuç. S9a/S9b'de öneri sistemleri ve genel BO literatürü baskın.
- OpenAlex'in kaçırdığı **Alsuhli ve ark. (L11)** bu turda bulundu. İki veritabanı kullanmanın gerekçesi bu.

## Snowballing tur 1 (2026-10-20)
**Tohum:** 36 çekirdek (A) eser (ÉTS tezi hariç). Her biri için Semantic Scholar'dan geri (kaynakça) ve ileri (atıf yapanlar) liste çekildi. Kaynakçası S2'de boş olan 9 eser için OpenAlex kullanıldı; jansen2010handover, kalntis2025smooth ve dai2024intelligent'ın kaynakçası iki veritabanında da yok (PDF'ten taranacak). Ham dosyalar: `aramalar/sonuclar/2026-10-20_SB1-*.tsv` (81 dosya, 2504 satır).

| Adım | Sayı |
|---|---|
| Havuzda olmayan yeni eser | 1683 (`aramalar/aday_havuzu_sb1_2026-10-20.tsv`, no 913–2595) |
| D5 (2010 öncesi / yıl yok) | 138 |
| Başlık: geçti (P1 186 + P2 215) | 401 |
| Başlık: arka plan kaynağı | 38 |
| Başlık: X1 ilgili-kapsam-dışı | 68 |
| Başlık: konu dışı / tekrar | 1040 |
| Özet: dahil (A 10 · B 70 · C 315) | 395 |
| Özet: elendi / kapsam dışı | 6 |

**Notlar**
- 14 Ekim listesinde kalan son eser, **López-Pérez ve ark. 2012 (L03)**, iki veritabanı aramasının ikisinde de çıkmamıştı; snowballing'de bulundu (havuz 940). L01, L04, L12, L13, L14 ve L20 de arka plan kaynağı olarak geldi.
- Başlık elemesinde, açıkça kapsam dışı konular (uydu, UAV, Wi-Fi, LiFi, VANET/V2V) önce anahtar kelimeyle işaretlendi ve örneklem kontrolünden sonra X1 sayıldı. Geri kalan 1545 başlığın tamamı elle okundu.
- P2 grubunda özet okuması kısa tutuldu (ilk ~170 karakter). Bu grubun çoğu C (yalnızca künye) olarak dahil edildi.
- **Durma kuralı:** Bu turda 395 yeni eser dahil edildi; tur 2 gerekiyor. Tur 2'nin kapsamı (yalnızca 10 yeni A eser mi, yoksa A + B mi) kullanıcıyla kararlaştırılacak.

## Snowballing tur 2 (2026-10-20)
**Tohum:** Tur 1'de çıkan 9 yeni çekirdek eser (Zhang 2013 erişilemediği için çıkarıldı). Kapsam daraltması protokol değişiklik günlüğünde gerekçelendirildi. Kaynakçası S2'de boş olan 4 eser için OpenAlex kullanıldı. Ham dosyalar: `aramalar/sonuclar/2026-10-20_SB2-*.tsv`.

| Adım | Sayı |
|---|---|
| Havuzda olmayan yeni eser | 344 (`aramalar/aday_havuzu_sb2_2026-10-20.tsv`, no 2596–2939) |
| D5 (yıl dışı) | 11 |
| Başlık: geçti (P1 43 + P2 75) | 118 |
| Başlık: X1 / arka plan / konu dışı | 20 / 3 / 192 |
| Özet: dahil (A 1 · B 20 · C 97) | 118 |

**Notlar**
- P2 grubunda özet okunmadı; başlığa göre C (yalnızca künye) olarak dahil edildi. Bu bir basitleştirme ve yöntem bölümünde belirtilecek.
- Tur yalnızca 1 yeni çekirdek eser getirdi (`deng2018mobility`, MMLab, IMC 2018). Gelen eserlerin çoğu klasik HetNet mobilite analizi (López-Pérez ve Vasudeva'nın atıf ağı) ve tur 1'deki çekirdek eserlerin öncül ya da ilişkili sürümleri. **Çekirdek literatür doymuş görünüyor; snowballing burada durduruldu.**

## Tamamlayıcı kontrol: ikincil özet Deep Research (2026-10-20)
Ayrı not defteri (`5g-rl-handover-kesif`, d2f23594…). Kaynaklar not defterine **aktarılmadı**; yalnızca liste kaydedildi ve havuzla karşılaştırıldı (`scripts/dr_karsilastir.py`, sonuçlar `aramalar/deep_research/*_karsilastirma.tsv`). Deep Research sonuçları tekrarlanabilir değildir; bu yüzden birincil arama sayılmaz, yalnızca kapsama kontrolüdür.

| Sorgu | Bulunan | Bilimsel eser (tekil, yaklaşık) | Havuzda | Kapsam içi yeni |
|---|---|---|---|---|
| DR1: srsRAN/OAI/O-RAN üzerinde RL ile HO parametre kontrolü (RQ4) | 52 | 21 | 18 (%86) | 3 |
| DR2: sönümleme/L3 filtrelemede adaptif TTT ve hysteresis (A17) | 43 | ~16 | 14 | 1 (+ 1 arka plan, 1 X1) |
| DR3: ayarlanmış sabit baseline'a karşı RL, 3GPP MSE (RQ2) | 39 | ~22 | 18 (~%82) | 4 |

- Bulunan kaynakların yaklaşık yarısı gri literatür (blog, forum, eğitim sitesi, GitHub, 3GPP/ETSI belge kopyaları).
- Kapsam içi yeni bilimsel eserlerin hiçbiri çekirdek (A) düzeyinde değil. En ilgili olanları: Benzaghta'nın doktora tezi (havuzdaki iki çekirdek Benzaghta makalesinin arkasındaki tez, B) ve iki O-RAN çalışması (arXiv 2509.02420, 2404.08113; B).
- **Sonuç:** Sistematik arama ve snowballing, Deep Research'ün bulduğu bilimsel eserlerin yaklaşık %82–86'sını zaten içeriyor. Kaçırılanlar çoğunlukla tezler ve çevresel çalışmalar. Bu, makalenin yöntem bölümünde kapsama kanıtı olarak raporlanabilir.

## Tamamlayıcı kontrol: iki derlemeyle karşılaştırma ve yeniden eleme (2026-10-25)
- **Kaynak:** parragavillamar2025systematic (86 birincil çalışma, yazarların çoğaltma paketinden; Mendeley Data, DOI 10.17632/vjchyb977w.1, CC BY 4.0) ve ankome2026reactive (55 kaynak). Ayrıntı: `sentez/derleme_karsilastirma.md`, eşleşmeler `sentez/derleme_eslesme/`.
- **Kapsama:**
 - parragavillamar'ın 86 birincil çalışmasının 63'ü (%73) listemizde. 19'u elemede elenmiş, 2'si elemeye girmemiş, 2'si hiç görülmemiş.
 - ankome'nin başlıklı 51 kaynağının hepsi aramalarımızda görülmüş.
- **Yeniden eleme (özet düzeyi):**
 - Sınır durumdaki 13 eser yeniden elendi: `aramalar/eleme_ozet_yeniden_2026-10-25.tsv`.
 - **12 dahil, 1 elendi** (X3).
 - Dahil edilenlerin dökümü: 1 A adayı, 5 B, 6 C; biri `dahil-dogrulanmadi`.
 - Elenen: P-11, yalnız genel bakış (X3).
 - Özeti bulunamayan iki eser (P-107, P-55) için parragavillamar'ın kodlaması kullanıldı; bu ikincil bilgidir ve notta işaretli.
 - Dahil edilenler `kaynak_listesi.csv`'ye R01–R12 olarak eklendi.
- **Tespit:** Snowballing tur 1 başlık elemesinde (SB1) bazı hücresel HO karar / tahmin çalışmaları "D1 değil" diye elenmiş. Bir makro–femto çalışması da "dikey HO" diye X1 sayılmış. Başlık elemesi bu sınırda tutarsız uygulanmış görünüyor.
- **Çekirdek etkisi:** P-107 (Palas ve ark. 2021, Computer Communications; Q-learning ile TTT + Hys) parametre ayarı ailesinde ve **çekirdek (A) adayı**. Tam metin okunmadan RQ2 sayımına eklenmedi. Diğerleri çekirdek soruları değiştirmeyen B/C düzeyi eserler.
- **Öneri:** SB1 başlık elemesinde "D1 değil" denen eserlerden rastgele bir örneklem (ör. 30) yeniden kontrol edilsin; tutarsızlık oranı yöntem bölümünde raporlansın.

## SB1 başlık elemesi tutarlılık kontrolü (2026-10-25)
- **Örneklem:** SB1'de "D1 değil" diye elenen 1030 eserden rastgele 30 eser (tohum 20261025). Kayıt: `aramalar/sb1_tutarlilik_kontrolu_2026-10-25.tsv`.
- **Yöntem:** Önce başlık düzeyinde yeniden değerlendirme; sınırda kalan 8 eser için arama kayıtlarındaki özetler okundu.
- **Sonuç:**

| Sonuç | Sayı | Not |
|---|---|---|
| Doğru elenmiş | 23 | 3'ünün gerekçesi D1 yerine D2 olmalıydı (HO var, öğrenme / MRO yok) |
| Gerekçe hatası, sonuç aynı | 2 | Inter-RAT MRO → X1; 3GPP TS 36.331 → arka-plan |
| **Kesin kaçırma** | **3** | RIC xApp çatışması (RQ4), O-RAN RL dijital ikizi (RQ4/RQ5), çevrimdışı RL ile CoMP sunan hücre seçimi (RQ1). `kaynak_listesi.csv`'ye R13–R15 olarak (C) eklendi. |
| Olası kaçırma | 2 | MLB (SON) ve xApp dilim ayırma; özetleri yok |

- **Hata oranı:** Sonucu değiştiren hata 3/30 = %10 (Wilson %95 GA: %3.5–25.6). Olası kaçırmalar dahil 5/30 = %16.7 (%7.3–33.6).
- **Yaklaşık etki:** 1030 eserde ≈100–170 eser (tahmin; aralık geniş).
- **Kaçırmaların türü:** Çoğu protokolün **RQ4 / RQ5 genişletmesi** (O-RAN / RIC, HO dışı kontrol) kapsamında. Hiçbiri A3 parametresi ayarı (çekirdek aile) değil. Yani çekirdek sorulara etkisi düşük; platform (RQ4) havuzu eksik kalmış olabilir.
- **Öneri:**
 1. SB1 elemesinde O-RAN / RIC ve RL yöntemi geçen başlıklar anahtar kelimeyle süzülüp yeniden elensin (RQ4 genişletmesinin tutarlı uygulanması için).
 2. Yöntem bölümünde bu kontrol ve hata oranı raporlansın.

## Başlığında handover geçen elenenlerin kontrolü (2026-10-25)
- **Kapsam:** Tüm başlık elemelerinde (tarama + iki snowballing turu) "D1 değil" gerekçesiyle elenen ve başlığında handover / handoff / mobility management / mobility robustness / TTT / hysteresis geçen **254 eser**. Yıl, tekrar ve özet düzeyinde elenenler gerekçeli olduğu için kapsam dışı tutuldu. Kayıt: `aramalar/eleme_ho_baslik_kontrolu_2026-10-25.tsv`.
- **Sınıflama:**

| Kategori | Sayı |
|---|---|
| Doğru elenmiş (X1: Wi-Fi / VLC / UAV / V2X / NTN; robot "handover"ı; güvenlik; SDN / IP protokolleri; saf performans analizi; yabancı dil) | 149 |
| Önceki kontrollerde zaten işlendi (derleme eşleşmesi, 13 aday, SB1 örneklemi) | 22 |
| **Güçlü aday** (öğrenme ya da SON / uyarlamalı parametre ayarı; özetle yeniden değerlendirildi) | 27 → **24 dahil**, 2 elendi (D1, D4 şüpheli), 1 kapsam dışı (X1) |
| Sınır (öğrenmesiz klasik HO karar algoritması ya da HO tahmini; D2 belirsiz) | 56 → karar ertelendi |

- **Dahil edilen 24 eser:** `kaynak_listesi.csv`'de R16–R39.
 - Öncelik: B 12, C 11, dahil-dogrulanmadi 1.
 - Ağırlıklı olarak RQ2'ye **klasik uyarlamalı baseline kaynakları**: uyarlamalı histerezis, SON / bulanık HO optimizasyonu, Shayea çizgisinin uyarlamalı HOM'u, Fischione'nin dinamik HO optimizasyonu, Zhu & Peng'in GA ile hıza göre histerezisi.
 - Bir kısmı öğrenmeye dayalı **doğrudan HO kararı**: RL ile öngörülü HO, kamera + DRL ile mmWave HO, çok ajanlı transformer.
 - Dördü HO optimizasyonu **derlemesi**.
- **Çekirdeğe etkisi:** Başlık ve özetlere göre hiçbiri RL ile A3 parametre ayarı yapan bir çalışma görünmüyor. B önceliklilerin tam metni okunmadan bu kesin değil (tahmin).
- **Tespit:** İlk başlık elemesinde (2026-10-20) "D1 değil" gerekçesi, uyarlamalı parametre ayarı ve öğrenmeye dayalı HO kararı yapan çok sayıda hücresel çalışmaya da uygulanmış. Ölçüt olması gerekenden dar uygulanmış.
 - Güçlü adaylarda kaçırma oranı: 254 başlıktan 24 eser (≈%9.4).
 - Sınır grubu (56 eser) bu orana dahil değil.
- **Öneri:**
 1. Sınır grubu için ekip kararı: Öğrenmesiz klasik HO karar algoritmaları D2'ye ("adaptif / klasik MRO yöntemi") girer mi? Girerse 56 eser, P2 kuralıyla başlıktan C olarak dahil edilebilir.
 2. Yöntem bölümünde: tutarlılık kontrolleri (SB1 örneklemi, derleme karşılaştırması, HO başlıkları kontrolü) ve eklenen eser sayısı raporlanmalı.

### D2 netleştirmesi ve 56 sınır eserin kararı (2026-10-25)
- **Kural** (kullanıcı onayı; `protokol.md` D2 ve değişiklik günlüğü): Klasik yöntem = HO parametresi uyarlayan ya da optimize eden yöntem. Sabit HO karar algoritmaları ve yalnız tahmin yapan çalışmalar D2 dışı. Öğrenmeye dayalı HO kararı D2 içi.
- **Sonuç** (`aramalar/eleme_ho_baslik_kontrolu_2026-10-25.tsv`, kategori `sinir_d2_kurali`): **12 dahil, 44 elendi.**
 - **Dahil:**
 - Öğrenmeye dayalı HO kararı (8): DRL, foundation model, çok ajanlı RL, GRU / HMM / regresyonla öngörülü karar, engel tahminiyle proaktif HO.
 - Parametre uyarlama ve optimizasyonu (4): iki uyarlamalı histerezis (röle), IRS altında TTT / HOM, IRS'li ağlarda HO parametresi optimizasyonu (deneysel doğrulama).
 - Ayrıca RL ile hücre kapsama genişletmesi (CRE ofseti; IEEE CCWC 2021). Parametre ailesi olabilir; B olarak işaretlendi, tam metin okunursa A'ya çıkabilir.
 - `kaynak_listesi.csv`'de R40–R51.
 - **Elendi:** 36'sı D2 (öğrenmesiz sabit karar algoritmaları: CoMP, MCDM, oyun teorisi, konum), 3'ü D2 yalnız tahmin, 3'ü X1 (dikey HO), 2'si konu dışı ya da inceleme. Gerekçeler "D1 değil"den doğru gerekçeye düzeltildi.
- **Toplam (2026-10-25 tutarlılık kontrolleri):** 51 eser eklendi (R01–R51). Dökümü:
 - Derleme karşılaştırması: 12
 - SB1 örneklemi: 3
 - HO başlıkları, güçlü aday: 24
 - HO başlıkları, sınır: 12
- Bunlardan biri (palas2021multi) çekirdeğe alındı. RQ2'nin ana sonucu değişmedi.

## IEEE Xplore kontrol araması (2026-10-27)
**Araç:** IEEE Xplore Metadata Search API (`scripts/kaynak.py --vt xp ara`; anahtar `~/.bashrc`'de). Alanlar: başlık, özet, dizin terimleri (Xplore'un "metadata" araması). Yıl filtresi 2010–2026, alaka sırası. Ham sonuçlar: `aramalar/sonuclar/2026-10-27_*_xp.tsv`.

**1. Protokol sorguları (S1–S10, birebir):** OpenAlex/Semantic Scholar ile aynı metin, ilk 50.

| Sorgu | Toplam | Sorgu | Toplam |
|---|---|---|---|
| S1 | 3 | S7b | 1 |
| S2 | 1 | S7c | 18 |
| S3 | 7 | S8 | 2 |
| S4 | 3 | S9a | 15 |
| S5 | 0 | S9b | 11 |
| S6 | 0 | S10 | 11 |
| S7a | 1 | **Toplam** | **73** |

- Xplore düz sorguda her kelimeyi zorunlu tutuyor (Semantic Scholar'daki katılığa benzer). Bu yüzden birebir sorgular düşük getirili; tutarlılık için kaydedildi.

**2. Xplore'a uyarlanmış Boolean sorgular (XB1–XB6, sonuçların tamamı):** Protokoldeki kavramlar eşanlamlı bloklarına çevrildi (protokol değişiklik günlüğü, 2026-10-27).
- A = `("handover" OR "handoff" OR "mobility management" OR "mobility robustness")`
- B = `("time-to-trigger" OR "hysteresis" OR "A3 offset" OR "handover margin" OR "cell individual offset" OR "handover parameter*")`
- C = `("reinforcement learning" OR "Q-learning" OR "bandit" OR "machine learning" OR "deep learning")`
- D = `("self-organizing" OR "self-optimization" OR "mobility robustness optimization" OR "adaptive" OR "mobility state estimation")`
- E = `("srsRAN" OR "srsLTE" OR "OpenAirInterface" OR "O-RAN" OR "xApp" OR "testbed" OR "Colosseum" OR "intelligent controller")`

| ID | RQ | Sorgu | Toplam (hepsi indirildi) | Yeni |
|---|---|---|---|---|
| XB1 | 1, 2 | A AND B AND C | 105 | 31 |
| XB2 | 2 | A AND B AND D | 189 | 80 |
| XB3 | 4 | A AND C AND E | 123 | 70 |
| XB4 | 4 (boşluk) | A AND B AND E | 12 | 8 |
| XB5 | 5 | A AND ("Bayesian optimization" OR "bandit" OR "black-box optimization") | 101 | 69 |
| XB6 | 3 | A AND ("time-to-trigger" OR "hysteresis") AND ("fading" OR "layer 3 filter*" OR "L3 filter*" OR "speed" OR "velocity") | 163 | 88 |

**Eşleştirme ve eleme** (`scripts/xplore_eslestir.py`, `aramalar/xplore_eslesme_2026-10-27.tsv`; kararlar `aramalar/eleme_xplore_2026-10-27.tsv`):
- 19 sorgu → 559 tekil kayıt. 258'i havuzda ya da listede (DOI veya normalize başlık), **301 yeni**. Yakın başlık kontrolü: 1 düzeltme notu, 1 farklı başlıklı sürüm (ikisi de elendi).
- 301 yeni kaydın başlık ve özet elemesi: **126 dahil** (çekirdek adayı 5 · B 26 · C 95), 107 elendi, 68 ilgili-kapsam-dışı (X1). `kaynak_listesi.csv`'ye XP001–XP126 olarak eklendi.
- **Kapsama (dürüst not):** Xplore'da çıkan ve dahil edilebilir 313 kaydın 187'si (%60) listemizdeydi. Bu oran önceki kontrollerden düşük (derleme %73, Deep Research ≈%82–86). Kaçırılanların çoğu C düzeyinde IEEE konferans bildirileri (klasik SON/MRO, HSR, HetNet analizleri). Ancak 5 çekirdek adayı ve 26 B düzeyi eser de kaçırılmış. Olası nedenler: OpenAlex/S2'nin alaka sıralamasında ilk 50'nin dışında kalmaları ve Boolean sorguların düz sorgulardan geniş olması (karşılaştırma tam eşdeğer değil).
- **Çekirdek (A) adayları** (tam metin okunmadan RQ2 sayımına girmez):
 - XP001 (X161): çok ajanlı öğrenmeyle TXP + HO kontrol parametreleri (MRO), IEEE OJ-COMS 2025
 - XP002 (X284): SAC ile A2/A3/A5 parametreleri, dijital ikizle güvenli eğitim, PIMRC 2024
 - XP003 (X32): Q-learning ile LTE-R HO parametreleri (hıza göre), IWCMC 2020
 - XP004 (X510): denetimli öğrenmeyle hücre çifti HOM; en iyi başlatılmış sezgisel MRO ile kıyas, PIMRC 2025
 - XP005 (X549): O-RAN ile UE başına hıza göre HO parametresi kontrolü, ICTC 2025 (değerlendirme türü özetten belli değil)
 - **2026-10-27 tam metin:** 2 sayfalık mimari önerisi; nicel değerlendirme ve RL yok (NS-3 doğrulaması gelecek iş) → **X3 ile elendi** (`notlar/lee2025velocity.md`). Boşluk iddiasını etkilemiyor.
- **Boşluk iddiasına etkisi (XB4, gerçek platform + HO parametresi):** 12 sonucun hiçbiri, özetine göre gerçek yazılım yığınında RL ile A3 parametresi ayarlamıyor. Ancak XP005 (O-RAN, UE başına HO parametresi) ve XP002'nin değerlendirme ortamı tam metinden kontrol edilmeden kesin konuşulmaz. B düzeyindeki X33 (O-RAN RIC üzerinde CM xApp, "deney ortamı") de kontrol edilmeli.

## G1 aday taraması: çekirdek dışı havuz (2026-11-15)
**Amaç:** RQ2'deki "17 parametre ayarı çalışmasından yalnız 1'i ayarlı sabitle kıyaslıyor" cümlesinin paydası, okumak için seçilen çekirdek eserlere dayanıyordu (genel inceleme raporu A3). Protokol §5'e eklenen G1 ölçütüyle (kullanıcı onayı, 2026-11-15) B ve C havuzundaki uygun eserler arandı. Kayıt: `aramalar/g1_aday_taramasi_2026-11.tsv`.

**Yöntem:**
- **B (186 eser):** Bütün başlıklar okundu; öğrenmeye dayalı HO kontrolü olabilecek 82 eserin özeti (arama TSV'lerinden; 156/186 eserde özet var) okunarak sınıflandı.
- **C (698 eser):** Genişletilmiş başlık süzgeci (öğrenme terimleri: RL, Q-learning, SARSA, haydut, LSTM, federe, regresyon vb. + handover / mobilite / CIO / yük dengeleme) 220 eser verdi. Bunlardan 160'ı tabloya alındı (derlemeler, veri setleri ve konu dışılar çıkarıldı).
 - Parametre ailesine girebilecek ~60 eserin özeti okundu.
 - **Doğrudan karar ailesindeki 100 C eserinin özeti okunmadı;** bunlar yalnızca başlıktan "belirsiz" olarak işaretlendi.
- Süzgeç, başlığında öğrenme terimi geçmeyen çalışmaları kaçırabilir (ör. "intelligent", "self-optimization" gibi belirsiz başlıklar).

**Sonuç (özet ve başlık düzeyi; tam metin okunmadı):**

| Havuz | Parametre ailesi: uyuyor (dar / geniş / tür belirsiz) | Parametre ailesi: belirsiz | Doğrudan karar: uyuyor | Doğrudan karar: belirsiz | Uymuyor |
|---|---|---|---|---|---|
| B | 29 (7 / 12 / 10) | 7 | 32 | 6 | 6 |
| C | 23 (6 / 10 / 7) | 13 | 4 | 100 (yalnız başlık) | 12 |

Ayrıca aile belirsiz olan 6 eser (B 2, C 4) "uyuyor", 4 C eseri "belirsiz" olarak işaretlendi.

**Etkisi:**
- Çekirdekteki parametre ailesi 17 eser. Çekirdek dışında aynı ölçüte özetten uyan **52 parametre ayarı kaydı** daha var (dar tanımda 13). Sürüm tekrarları ayıklanınca **yaklaşık 49 ayrı çalışma** (dar tanımda yaklaşık 12): H176 çekirdekteki simsek2015mobility'nin, H1712 H1639'un, H2098 H920'nin sürümü görünüyor (yazar eşleşmesine göre; tam metinle doğrulanmadı). Yani "1/17" sayısı, ölçüte uyan çalışmaların küçük bir alt kümesine dayanıyor.
- Bu çalışmaların baseline'ları tam metinden bilinmiyor; sonucun yönü tam metin okunmadan söylenemez. **Ancak özetler, ayarlı / kaba kuvvet kıyası yapan başka çalışmalar olduğunu şimdiden gösteriyor:** H1712 (ve dergi sürümü H1639) önerisini kaba kuvvet sonucuyla kıyaslıyor ("48x faster with negligible loss in optimality"; farooq2024 ile aynı grup ve aynı örüntü); H574'te Q-learning, "en iyi sabit adım" kuralıyla kıyaslanıyor ve onu geçtiği söyleniyor (burada sabit olan CIO değil, kuralın adım büyüklüğü). Yani "yalnızca 1 çalışma ayarlı sabitle kıyaslıyor" cümlesi büyük olasılıkla **değişecek**.
- Öne çıkan adaylar: H828 (2026; Stable-Baselines3 ile DRL, ağ geneli histerezis; bizim tasarımımıza çok yakın), H584 (2014; işbirlikçi Q-learning ile hıza duyarlı Hys/TTT), H548 ve H549 (DQN ile TTT ve HOM), H1154 (dinamik TTT), H2096 (denetimli ML ile A3 offset), H1101 (canlı ticari LTE ağında CIO ile MRO; öğrenme kullanılıp kullanılmadığı belirsiz).
- **Sürüm ilişkileri** (yazar eşleşmesine göre; tam metinle doğrulanmadı; tablonun `surum_iliskisi` sütununda): H545 ve H474 çekirdekteki akdogan2026flexho ile aynı yazarlardan; H176 simsek2015mobility ile; H1147 (CHOMET) kalntis çalışmalarıyla. XP013 / XP057, H1009 / H1609, H1639 / H1712 ve H920 / H2098 aynı çalışmanın sürüm çiftleri görünüyor. H128, Xplore kaydındaki X33 olabilir.
- **Kontrol (2026-11-15, ikinci geçiş):** Tablo yeniden sayıldı (ilk kayıtta üç sayım hatası vardı: 83 → 82, 159 → 160, C'de parametre ailesi belirsiz 17 → 13). "Uyuyor" işaretli parametre kayıtlarından rastgele 10'u özetten yeniden değerlendirildi: 9'u doğru, 1'i (H2096) "belirsiz"e çekildi.

**Sonraki adım:** Tam metin kodlamasının kapsamına kullanıcı karar verecek (bkz. `yol_haritasi.md` Aşama 1).

### C havuzundaki 100 doğrudan karar adayının özetten sınıflanması (1.3b, 2026-11-15)
**Yöntem:** Yukarıdaki tabloda "doğrudan karar: belirsiz (yalnız başlık)" olan 100 C kaydının özeti, önceki özet havuzundan (arama TSV'leri) ve bulunamayan 15'i için `kaynak.py bilgi --ozet` (OpenAlex) ile alındı. 90 kayıtta özet bulundu; 10'unda bulunamadı (çoğu Springer/Elsevier, 3'ü atıf ayrıştırmasından gelen DOI'siz kayıt) ve bunlar "belirsiz" kaldı. Ölçüt protokol §5; sınıflama tek okumayla, özet düzeyinde. Ayrıntı: TSV'nin `not` sütununda "1.3b (2026-11-15)" işaretli satırlar.

| Sonuç | Sayı |
|---|---|
| Doğrudan karar, ölçüte uyuyor | 56 |
| Doğrudan karar, belirsiz (10'u özetsiz) | 20 |
| Aile belirsiz, uyum belirsiz | 10 |
| Parametre ailesine geçti: uyuyor (H2410 dar, H52 dar, H236 tür belirsiz, H413 geniş) | 4 |
| Parametre ailesine geçti: belirsiz (H1184 dar) | 1 |
| Uymuyor (yalnız tahmin, HO dışı, derleme, sonuçsuz) | 9 |

**Notlar:**
- "Uyuyor" kararlarının bir kısmında baseline kıyası özette yalnız örtük ("reduces the number of handovers" gibi); tam metinde kıyasın olmadığı çıkabilir.
- **H2410** sabit parametreli çözümlerle kıyaslıyor ve tek bir konfigürasyonun bütün hareketlilik senaryolarında en iyi olamayacağını söylüyor; ayarlı sabit kıyası olabilir, parametre ailesinin tam metin kodlamasına eklenmeli.
- Yeni sürüm şüpheleri (tam metinle doğrulanmadı): XP086 / XP117 (aynı CCB-NCL algoritması), H403 (tez) / H730, H1044 / R11, H534 / H815.
- RQ4 / SB1 için platformu kontrol edilmesi gerekenler: H1088, H1731, XP090 (O-RAN OSC), H2106 (OAI ile sinyalleşme), H488, R07 (canlı ağ ölçümleri).
- **Güncel C sayıları (bu adımdan sonra):** doğrudan karar uyuyor 60, belirsiz 20; parametre ailesi uyuyor 27 (dar 8 / geniş 11 / tür belirsiz 8), belirsiz 14 (dar 2 / geniş 2 / tür belirsiz 10); aile belirsiz uyuyor 4, belirsiz 14; uymuyor 21. Yukarıdaki tablo değiştirilmedi.

## SB1 anahtar kelimeli yeniden eleme: O-RAN / testbed (RQ4; 2026-11-19, Görev O)
**Yöntem:**
- `aramalar/sonuclar/*SB1*` dosyalarının (81 dosya) 2505 satırı kimliğe (yoksa normalize başlığa) göre tekilleştirildi: 1745 tekil kayıt.
- `kaynak_listesi.csv` dosyasında kimlik ya da başlıkla bulunmayan (başlık düzeyinde elenmiş) kayıtlar: 1145.
- Başlık + özette anahtar kelime süzgeci: O-RAN, ORAN, RIC, xApp, rApp, srsRAN, srsLTE, OpenAirInterface, OAI, testbed, prototype, experimental, over-the-air, field trial, live network, commercial network, emulat, Colosseum, POWDER, software-defined radio, SDR. Süzülen: 362 (yalnız başlıkta: 199).
- Özetler arama dosyalarından; eksik 15 kaydın 10'u için `kaynak.py bilgi --ozet` ile alındı, 5'i özetsiz kaldı.
- Eleme protokol §2'ye göre (RQ4 genişletmesi dahil), **kurala dayalı** yapıldı. Kurallar: X1 terimleri başlıkta (ya da özetin başında NTN / uydu) → elendi; hücresel terim yok → elendi; başlıkta derleme / genel bakış → derleme; HO + öğrenme + nicel sonuç → D1+D2+D3; gerçek platform + kontrol problemi + nicel sonuç → RQ4 genişletmesi; güvenlik / saldırı odaklı ya da kontrol problemi olmayan platform çalışmaları → RQ4 dışı.

**Sonuç** (`aramalar/sb1_oran_yeniden_eleme_2026-11.tsv`):

| Karar | Sayı |
|---|---|
| Dahil önerisi: D1+D2+D3 | 16 |
| Dahil önerisi: D1+D2+D3 + gerçek platform | 9 |
| Dahil önerisi: RQ4 genişletmesi (HO dışı kontrol, testbed / RIC) | 75 |
| Derleme (snowball kaynağı) | 23 |
| Elendi | 239 |

- Elenenler: HO değil ve gerçek platform yok 157; hücresel değil 37 (26'sı ön süzgeçte); güvenlik / saldırı 17; X1 15; öğrenmesiz HO 7; kontrol problemi yok 6.
- **Dahil önerileri `kaynak_listesi.csv` dosyasına eklenmedi** (satır sayısı 985 değişmedi); ekleme denetimden sonra.
- **Gerçek yığında öğrenmeyle A3 / TTT / Hys ayarı:** bulunamadı. En yakın kayıt: DRLCQ (10.1109/GLOBECOM59602.2025.11432639): DRL ile CIO, O-RAN xApp; platform özetten belirsiz, kapalı erişim. Ayrıntı: `sentez/platform_gercek_yigin.md`.

**Sınırlılık:**
- Kurala dayalı eleme tek tek okumanın yerini tutmaz. Rastgele 12 kararın özetten kontrolünde 2'si tartışmalı çıktı: "Network-Aided Intelligent Traffic Steering in 6G O-RAN" (trafik yönlendirme akış bölme; D1 sayılması tartışmalı) ve "OpenAI dApp" (platform çalışması; RQ4 dışı sayılması tartışmalı). Dahil önerileri kaynak listesine eklenmeden önce okunmalı.
- Anahtar kelime süzgeci yalnız SB1'i kapsıyor; diğer snowballing turları ve veritabanı aramaları bu turda yeniden elenmedi.
- "experimental" kelimesi çoğunlukla "deney sonuçları" anlamında; platform göstergesi olarak zayıf.

## Metasezgisel HO parametre optimizasyonu (2026-11-26; danışman isteği: GA / GWO ile fitness)
**Amaç:** Danışman (son görüşme; 20 Kasım sunumu yapılmadı) fitness fonksiyonuyla GA, GWO gibi hazır algoritmaların kullanılabileceğini söyledi. Literatürde metasezgisellerle HO parametresi ayarlayan çalışmaların fitness'ı nasıl kurduğunu, ne kadar değerlendirme harcadığını ve neyle kıyasladığını görmek. Bu aile G1 ölçütünün (öğrenme tabanlı) dışında kaldığı için RQ2 kodlamasına girmemişti.

**Veritabanı:** OpenAlex (`kaynak.py ara`, 2010–, her sorguda ilk 25). Ham sonuçlar: `aramalar/sonuclar/2026-11-26_M1..M7_oa.tsv`.

| ID | Sorgu | Toplam (OpenAlex) |
|---|---|---|
| M1 | handover parameter optimization genetic algorithm | 4103 |
| M2 | handover parameter optimization particle swarm | 2225 |
| M3 | grey wolf optimizer handover | 463 |
| M4 | metaheuristic handover parameters time-to-trigger hysteresis | 31 |
| M5 | handover margin time-to-trigger evolutionary optimization LTE | 128 |
| M6 | whale optimization handover | 378 |
| M7 | mobility robustness optimization metaheuristic | 11059 |

**Eleme (başlık, sonra özet; 175 sonuç):** Ölçüt: yatay (aynı teknoloji içi) HO'da HO parametresinin (HOM / Hys, TTT, A3, CIO / HM, CRE) metasezgisel bir algoritmayla ayarlanması ve nicel sonuç.
- Elenenler: dikey HO / ağ seçimi (çoğunluk; ör. GA ile çok ölçütlü VHO kararı), analitik yöntemler (mbulwa2023, yusof2020: metasezgisel değil), hedef hücre seçimi (TAOWOA, Manoj 2022), konu dışı (rota, frekans planı, yerleşim, WSN, LEO / uydu), derlemeler.
- **Kalan 6** (künyeleri `kaynak.py bib` ile eklendi): weng2026hybrid (GWO / SA / PSO / HHO; TTT, Hys, CRE; O-RAN), altman2014particle (MO-PSO; HM, yük dengeleme), zhu2020research (geliştirilmiş GA; hıza göre histerezis, tren), gures2025tuning (AP-WOA; HOM + TTT, bütün BS'ler), singh2026intelligent (bulanık + diferansiyel evrim; HOM + TTT), fang2020improve (dinamik PSO; HO parametreleri, QoE).
- Erişim: altman2014 arXiv'den indirildi. weng2026 ve zhu2020 açık erişimli ama ScienceDirect otomatik indirmeyi engelledi (HTTP 403); Umut indirecek. gures2025 (IEEE), singh2026 (IOP), fang2020 (ACM) kapalı.

**Sınırlılık:** Tek veritabanı, sorgu başına ilk 25; snowballing yapılmadı. "Metasezgisellerle HO parametresi ayarlayan çalışma yok" gibi bir iddia için yeterli değil; amaç temsilî örnek bulmak.

## ns-3'te TR 36.839'a göre kopma ve HOF (2026-12-24)
**Amaç:** ns-3'ün kopma tespitini ya da HOF sayımını TR 36.839'a göre düzelten bir çalışma var mı? (`makale_notlari/09_ns3_degisiklikleri.md`)

**Veritabanı:** OpenAlex (`kaynak.py ara`, 2010–, sorgu başına ilk 25). Ham sonuçlar: `aramalar/sonuclar/2026-12-24_NS1..NS6_oa.tsv`.

| ID | Sorgu | Toplam (OpenAlex) |
|---|---|---|
| NS1 | ns-3 LTE radio link failure model implementation | 2874 |
| NS2 | ns-3 handover failure radio link failure detection T310 out-of-sync | 2 |
| NS3 | ns-3 LTE module extension handover failure 3GPP TR 36.839 | 4 |
| NS4 | ns-3 radio link failure RRC re-establishment simulation | 153 |
| NS5 | network simulator 3 LTE handover validation mobility robustness RLF | 129 |
| NS6 | ns-3 handover failure ping-pong rate LTE simulation radio link failure | 199 |

**Web araması (5 sorgu):** ns-3 LTE RLF + T310 / N310 / Qout + "TR 36.839"; Ali ve ark. başlığı; LENA / 5G-LENA HOF ve kayan pencere; 5G-LENA v5.1 TR 36.839 HOF modeli; ns-3 birleştirme isteği, kayan pencere Qout. Ek olarak 5G-LENA sürüm notları ve kaynak kodu (`nr-ue-rrc.cc`, `nr-ue-phy.cc`) okundu.

**Eleme:** başlıktan; ns-3'te LTE / NR kopma ya da HOF modelini konu alan ya da değiştiren sonuçlar. Kalan: Nayak 2023 (ön baskısı 2022), Ali 2015, Deb 2024 (web), 5G-LENA v5.1 (yazılım, web).

**Sonuç:** HOF'u TR 36.839'a göre sayan uygulama **var** (5G-LENA v5.1, NR). Kopma tespitini 200 ms'lik kayan pencere ortalamasıyla yapan ns-3 çalışması bu sorgularla **bulunamadı**.

**Sınırlılık:** sorgu başına ilk 25; IEEE Xplore ve Google Scholar aranmadı; snowballing yok; makaleler ilgili bölümlerden okundu. ns-3'ü değiştirip bunu özette yazmayan çalışmalar kaçmış olabilir.

## RQ3 2. aşama ek araması (2026-12-24)
**Amaç:** hız, ölçüm hatası, L3 filtre ve sönümleme koşullarında eksik kanıt (D3 / D2) aramak. Ham sonuçlar: `aramalar/sonuclar/2026-12-24_RQ3S1..S5_*.tsv`. Sorgu başına ilk 15.

| ID | Veritabanı | Sorgu | Toplam |
|---|---|---|---|
| RQ3S1 | OpenAlex | adaptive time-to-trigger user speed fixed optimal TTT handover ping-pong radio link failure comparison | 188 |
| RQ3S2 | IEEE Xplore | time-to-trigger handover fading | 34 |
| RQ3S3 | Semantic Scholar | layer 3 filtering coefficient measurement error handover ping-pong simulation | 2 |
| RQ3S4 | OpenAlex | RSRP measurement error layer 3 filter handover performance LTE simulation | 567 |
| RQ3S5 | IEEE Xplore | speed dependent handover parameters optimal fixed | 0 |

**Listede olmayan yeni adaylar (başlıktan, henüz eklenmedi, okunmadı):** Anas 2007 (10.1109/pimrc.2007.4394671; ölçüm ve L3 filtre), He 2021 (10.1109/LCOMM.2020.3024686; sönümleme ve TTT, İHA).
**Sınırlılık:** başlık düzeyinde eleme; Google Scholar aranmadı; RQ3S5 sıfır sonuç verdi, sorgu gevşetilip yinelenmedi.

## Sönümleme ve ölçüm hatası dayanağı (2026-12-24)
**Amaç:** ölçüm zincirinin (sönümleme, L1, ölçüm hatası, L3) dayanağı. OpenAlex; sorgu başına ilk 15; ham: `aramalar/sonuclar/2026-12-24_OF1..OF5_oa.tsv`.

| ID | Sorgu | Toplam |
|---|---|---|
| OF1 | RSRP measurement accuracy layer 1 filtering fast fading handover LTE sampling | 250 |
| OF2 | measurement bandwidth layer 3 filtering handover LTE fast fading ping-pong | 264 |
| OF3 | shadowing fast fading effect time-to-trigger handover failure user velocity L1 filter | 42 |
| OF4 | correlated Rayleigh fading trace system level simulation handover measurement ns-3 | 92 |
| OF5 | RSRP measurement error standard deviation handover performance | 749 |

**Web araması (2 sorgu):** TS 36.133 göreli RSRP doğruluğu ve AWGN; Anas 2007 PDF. **Eklenen:** anas2007performance, anas2007performanceb, TR 25.943. **Okunan standart:** TS 36.133 V17.9.0 §9.1, Ek A.9.1.1.
**Sınırlılık:** başlıktan eleme; IEEE Xplore ve Google Scholar aranmadı. Okunmayan ilgili aday: Nguyen 2013, "A Unified Stochastic Model of Handover Measurement in Mobile Networks".

## Hata sınırının biçimi (2026-12-26)
**Amaç:** hata sınırının "mevcut ayardan kötü olmama" biçimine dayanak. OpenAlex; başlıktan bakıldı; ham dosya kaydedilmedi.

| ID | Sorgu | Toplam | Bakılan |
|---|---|---|---|
| HS1 | safe reinforcement learning cellular network optimization baseline policy performance constraint (2012–) | 4422 | 10 |
| HS2 | conservative contextual bandit cellular network parameter tuning not worse than default configuration (2012–) | 21 | 10 |
| HS3 | handover optimization constrained handover failure rate relative to default configuration baseline constraint (2012–) | 1057 | 10 |
| HS4 | remote electrical tilt optimization safe reinforcement learning baseline policy Vannella (2019–) | 21 | 6 |

**Özeti okunan, bib'e eklenmeyen:** arXiv:1602.04282, arXiv:1712.06924, 10.1109/pimrc50174.2021.9569387. **Sınırlılık:** IEEE Xplore ve Google Scholar aranmadı.

## Kullanıcı için kabul edilebilir hata oranı (2026-12-26)
Başlıktan bakıldı; ham dosya kaydedilmedi. OpenAlex 6 sorgu ve IEEE Xplore 3 sorgu (2019–, ilk 15), web araması 6 sorgu.

| ID | Veritabanı | Sorgu | Toplam |
|---|---|---|---|
| KH1 | OpenAlex | handover failure rate impact on user quality of experience measurement 5G | 3157 |
| KH2 | OpenAlex | acceptable handover failure rate target requirement mobility reliability 5G | 1376 |
| KH3 | OpenAlex | large-scale measurement handover failures commercial cellular network user impact | 1753 |
| KH4 | OpenAlex | radio link failure rate QoE video streaming handover operational network | 647 |
| KH5 | OpenAlex | call drop rate threshold user satisfaction mobile network quality of service | 12017 |
| KH6 | OpenAlex | mobility robustness optimization target handover failure rate threshold KPI | 881 |
| KH7 | IEEE Xplore | handover failure rate quality of experience | 43 |
| KH8 | IEEE Xplore | handover failure target threshold mobility robustness | 3 |
| KH9 | IEEE Xplore | handover failures commercial network measurement | 2 |

**Eklenen:** kalntis2024through, hassan2022vivisecting, li2020beyond (PDF bekliyor). **Sınırlılık:** Google Scholar aranmadı; standartların hizmet gereksinimleri (ör. TS 22.261) okunmadı.

### 2026-12-26: Ping-pong için kabul edilen oran (PP1–PP2)
- **PP1** (web): "Analyses of ping-pong handovers in real 4G telecommunication networks" sonuçları → Zidic ve ark. 2023 (10.1016/j.comnet.2023.109699); açık erişim (CC BY-NC-ND), otomatik indirme engellendi (403), Umut indirdi; tam metin okundu, künyeye eklendi (zidic2023analyses).
- **PP2** (web): operatör KPI hedefi, ping-pong oranı, sinyalleşme yükü → standart bir yüzde bulunamadı.
- Yerel tam metinlerde ("ping-pong" + yüzde + hedef / eşik) tarama: jansen2010handover ve yang2022graphho dışında yeni sayısal sınır bulunamadı. Kapsam: indirilen metinler; tarama kelimeye dayalı.

### 2026-12-26: Alıcı anten ve kopma eşiği (AN1–AN8)
- **AN1** (yerel 196 tam metin, kelime taraması): MRC / 1x2 / receive antenna → handover çalışmalarından lopezperez2012mobility, anas2007performance, anas2007performanceb.
- **AN2–AN4** (web): Q_out −8 dB ve iki alıcı; R4-081920; "per antenna / after combining" → eşiğin birleştirme öncesi mi sonrası mı olduğunu söyleyen hakemli kaynak bulunamadı.
- **AN5–AN7** (OpenAlex): "UE receive antenna diversity handover performance LTE"; "radio link monitoring PDCCH block error rate SINR mapping Qout Qin"; "in-sync out-of-sync threshold link level…" → doğrudan yanıt veren yeni eser yok. "radio link failure Qout threshold SINR receive antenna combining…" zaman aşımına uğradı, tekrarlanmadı; yakın sorgu "LTE handover failure simulation two receive antennas MRC wideband SINR" koşuldu, doğrudan sonuç yok.
- **AN8** (3gpp.org): R4-081920, R2-121706, R2-116122, R2-116103, R2-120348, R2-121660; TS 36.101 V17.19.0; yerel TS 36.133 V17.9.0. İlgili bölümler okundu.

### 2026-12-27: Başvuruya göre hata sınırı (HS1–HS4, OpenAlex, ilk 8 sonuç)
- **HS1** "safe reinforcement learning antenna tilt baseline policy improvement" → Vannella 2021 (10.1109/wcnc49053.2021.9417363), Aumayr 2021 (10.1109/pimrc50174.2021.9569387).
- **HS2** "handover parameter optimization constraint not worse than default configuration" → başlıklarda bu sınırı kullanan handover çalışması görülmedi.
- **HS3** "constrained reinforcement learning mobility robustness handover failure constraint" → başlıklarda bu sınır görülmedi. Olası ilgili, okunmadı: Liao 2022 (ICC, dilim farkında MRO).
- **HS4** "safe reinforcement learning cellular network optimization baseline policy performance guarantee" → aynı iki anten eğimi çalışması.
- Açık sürümden bakılanlar: arXiv 1602.04282, 1712.06924, 2010.05842, 2012.01296 (ilgili bölümler).

### 2026-12-27: Gölgeleme üretimi (GÖ1–GÖ10, OpenAlex, ilk 7 sonuç)
- **GÖ1–GÖ6:** Gudmundson ilinti modeli; ilintili gölgeleme haritası (Claussen 2005); 2B harita + handover; ilintinin handover'a etkisi; ilinti modellerinin uygunluğu (Szyszkowicz 2010, 10.1109/tvt.2010.2082006, özet); ölçülen ilinti uzaklığı LTE.
- **GÖ7–GÖ10:** harita çözünürlüğü / ara değer + handover hatası; ızgara ara değeri + LTE; ilinti uzaklığının handover hatasına etkisi; 2,6 GHz kentsel ölçüm. Harita üretiminin handover hatasına etkisini inceleyen hakemli çalışma başlıklarda görülmedi.
- **3gpp.org:** R2-121706 ekleri (Sumitomo, ZTE), TR 38.901 V19.4.0. **Yerel PDF'ler:** "correlation distance / shadowing map" kelime taraması.

### 2026-12-27: Hata sınırına alternatifler (HY1–HY6, OpenAlex, ilk 8 sonuç)
- **HY1** kesinti / yeniden bağlanma süresi amaç olarak · **HY2** handover ayarında Pareto · **HY3** kısıtlı MDP + Lagrange · **HY4** MRO maliyet ağırlıkları · **HY5** kesinti süresi ve etkin hız · **HY6** çok amaçlı RL + handover.
- Hatayı süreye çevirip amaca koyan handover ayarı çalışması başlıklarda görülmedi. Yerel metinlerden: legg2010simulation (süre ölçütü), decarvalhorodrigues2023mobility (Pareto).
- **Okunacak aday:** Voigt ve Rost 2026, MILP tabanlı en iyi handover kararları (10.1109/lcomm.2026.3701321): kesinti ve kopmayı içeren, sonradan bilen kıyas; yalnız özet görüldü.

### 2026-12-28: Referans ayar (RF1–RF10)
- **RF1–RF8** (OpenAlex, 2008–, ilk 12 sonuç, başlıktan): operatörlerin varsayılan ayarları; varsayılana karşı eniyileme; ayarlanmamış rakip; zayıf rakip ve tekrarlanabilirlik; referans politika seçimi; "referanstan kötü olmama"; 3 dB / 320 ms; ayarlı ve varsayılan kıyası.
- **RF9–RF10** (web): "A3 3 dB 320 ms operatör"; "varsayılana göre KPI bozulmasın". Ek olarak Patterson'un yayın yeri doğrulandı (JMLR 25(318), 2024).
- **Yerel tarama:** 194 PDF metninde "320 ms" ve varsayılan / referans ayar kalıpları (kelimeye dayalı).
- **Sonuç:** 3 dB / 320 ms'yi birebir referans alan ya da hata sayısını referans ayarla sınırlayan handover ayarı çalışması bu kapsamda görülmedi.
- **İlgili bölümleri okunan, bib'de olmayan:** Patterson 2024 (arXiv 2304.01315), arXiv 2605.12453. **Yalnız özet:** Gimenez 2016 (10.1109/vtcspring.2016.7504347; operatör ağında ölçüm, handover hatası görülmemiş); Mangal 2026 (SIGCOMM) yalnız başlık.
