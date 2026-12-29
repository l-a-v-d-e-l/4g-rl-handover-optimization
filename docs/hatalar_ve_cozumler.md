# Hatalar ve Çözümler

Projede karşılaşılan, bulunması zor mühendislik hataları ve ödül sömürüleri (reward hacking). **Bölüm 1** çözülmüş hataları (H-numaralı), **Bölüm 2** açık sorunları (A-numaralı) içerir. Yeni bir hata bulunduğunda buraya eklenir; çözüldüğünde "Durum" sütunu güncellenir.

> 2026-10-11: Dosya yeniden numaralandırıldı (eski numaralar parantez içinde). Tekrarlanan iki başlık birleştirildi; sonradan geri alınan "çözümler" işaretlendi.

---

## 1. Çözülmüş hatalar

### A. Altyapı ve ZMQ

#### H01 — PRACH "Integer Overflow" efsanesi (eski Hata 1)
- **Belirti:** UE, eNB'nin dibindeyken (Gain = 1.0) bağlanamıyor (`Attach failed`).
- **Yanlış teşhis:** Gain = 1.0'ın srsRAN'de integer taşmasına yol açtığı sanıldı ve gain 0.60 ile sınırlandı.
- **Gerçek neden:** Broker'ın araya girmesiyle oluşan zamanlama/senkronizasyon sorunu (bkz. H02, H03). Gain sınırı kaldırıldı.

#### H02 — Broker gecikmesi ve `time_adv_nsamples` (eski Hata 10)
- **Belirti:** Broker devredeyken RAR gelmiyor.
- **Neden:** `time_adv_nsamples=70` yanlışlıkla `device_args` içine yazılmıştı ve srsRAN bu argümanı yok sayıyordu.
- **Çözüm:** `[rf]` bloğunda ayrı bir satıra taşındı. **Güncel durum:** Lockstep broker'dan (H03) sonra gerek kalmadı; `configs/srsran/ue.conf` içinde yorum satırı.

#### H03 — Çok hücreli ZMQ kilitlenmesi / `Attach failed` (eski "1. ZMQ Broker…" ve "3. The srsue ZMQ…")
- **Neden:** Broker iki eNB'nin UL isteklerini bağımsız okuyunca UE'den bir DL parçasına karşılık iki UL parçası çekiliyor ve UE PHY'sinin DL/UL oranı bozuluyordu.
- **Çözüm:** Kusursuz lockstep. UL thread'i **önce `rep0.recv()` ve `rep1.recv()`**, sonra UE'den tek parça alır ve bu parçayı iki eNB'ye çoğaltır. Tüm soketlerde `RCVTIMEO` var; timeout'ta soketler `linger=0` ile kapatılıp yeniden oluşturulur.

#### H04 — Boş eNB logları: HO hattı kördü (eski Hata 14, 2026-10-07)
- **Neden:** Broker, `/tmp/enb*.log` dosyalarını `umut` kullanıcısı adına önceden oluşturuyordu. Root olarak çalışan srsenb, `fs.protected_regular=2` nedeniyle sticky `/tmp` altındaki yabancı dosyayı açamadı.
- **Sonuç:** Phase 9.2 (50k adım) **geçersiz**: 0 HO algılandı, her bölüm sahte RLF ile bitti, reset'ler 16 s zaman aşımıyla tamamlandı.
- **Çözüm (Phase 9.3):** Loglar depo içindeki `logs/` klasörüne alındı; `run_env.sh` dosyaları `chmod 666` ile önceden oluşturuyor; broker'daki dummy dosya oluşturma kaldırıldı. Uzun eğitim öncesi **pre-flight sanity gate zorunlu** (`scripts/sanity_check_3gpp.py`).

### B. Fizik ve zamanlama

#### H05 — "23 saniyede 10k adım" yanılsaması (eski Hata 4)
- Ortam srsRAN'i beklemeden saniyede ~440 adım atıyordu; HO fiziksel olarak hiç uygulanamıyordu. `step()` içine 0.5 s bekleme eklendi. (Bu çözümün yarattığı zaman tabanı sorunu için: A2.)

#### H06 — "Hayalet araba" / attach gecikmesi (eski Hata 5)
- Reset'ten sonra UE'nin yeniden bağlanması ~5 s sürüyor, araç bu sırada uzaklaşıyordu. Önce 10 s sabit bekleme kondu, ardından log tabanlı adaptif polling (H10) geldi, en son ZMQ `get_flags` polling'e geçildi.

#### H07 — Beyaz gürültü shadowing (eski "2. White Noise…")
- `random.gauss(0, 6)` her adımda bağımsız örnekleniyordu ve hücre dibinde bile −20 dB'lik sıçramalar oluyordu. AR(1) uzamsal korelasyonlu modele geçildi (`ρ = exp(−Δd / 20 m)`).

#### H08 — Path loss ile RLF eşiği uyuşmazlığı ("ölümsüz araç", eski "6. Path Loss…", başlık iki kez yazılmıştı)
- `20·log10(d)` ile 500 m'de RSRP −98 dBm kalıyordu, yani RLF (−110) hiç tetiklenmiyordu. Model `25·log10(d)` olarak değiştirildi (440 m'de −110 dBm).

#### H09 — SINR doygunluğu ve yanlış gürültü tabanı (2026-08-05, 2026-08-20)
- `noise = 1e-9`, ardından `8e-14` değerleri SINR'yi +80 dB'ye kadar çıkarıyordu. Doğru değer `2.0e-6` (≈ −101 dBm, −44 dBm referansına göre). SINR [−10, 30] dB aralığına kırpılıyor.

#### H10 — Reset beklemesinin eğitimin yarısını yemesi (2026-08-05)
- 10 s kör bekleme yerine önce log tarama, sonra broker'dan `get_flags` ile olay tabanlı polling kullanıldı.

### C. RL ve ödül tasarımı

#### H11 — Ödül enflasyonu (eski "3. RL Ödül Enflasyonu")
- Adım başına 150'ye kadar throughput ödülü, −200'lük RLF cezasını gölgeliyordu. Throughput [0, 1] aralığına normalize edildi; RLF −50, başarı +50, ping-pong −10 oldu.

#### H12 — TTT semantik kırılması
- Ajan TTT'yi 0–7 indeksi olarak gönderiyordu, C++ ise bunu ASN.1 enum olarak yorumluyordu (7 → 256 ms). Python tarafına `ttt_mapping` eklendi; artık 16 enum değerinin tamamı kullanılıyor.

#### H13 — A3 0.5 dB çarpanı
- `a3_offset` ASN.1 alanının birimi 0.5 dB'dir. Ajan `a3_dB × 2` gönderiyor. `rr*.conf` içindeki `a3_offset = 6` değeri de 3 dB anlamına gelir.

#### H14 — Sıfır-HO sömürüsü (eski Hata 7)
- Ajan, ping-pong cezasından kaçmak için A3 = 10 dB seçip HO'yu kilitliyordu. O dönemde aralık 0–6 dB'ye daraltıldı. **Not:** MultiDiscrete geçişinde (H18) aralık bilinçli olarak 0–15 dB'ye geri açıldı.

#### H15 — Hayalet cezalar (eski Hata 8)
- Log okuma imleci reset'te başa sarıyor, önceki bölümdeki HO'lar yeni bölümde cezalandırılıyordu. İmleç dosya sonuna taşındı. Bugün sayaçlar broker'da tutuluyor ve reset'te sıfırlanıyor.

#### H16 — "Gaslighting": HO'yu yanlış hücreye atama (eski "7. Handover…", 2026-07-23)
- `successfully handovered` satırını **hedef** eNB yazar, kod ise kaynağın yazdığını varsayıyordu. Ajan cell 1'e geçtiğinde sistem onu cell 0'da sanıyor ve sahte RLF cezası veriyordu (Phase 2: 2242 HO'ya rağmen %98 RLF). Atama düzeltildi, modeller sıfırlandı.

#### H17 — Jitter ve TTT sıfırlanması (eski Hata 11)
- Her adımda RRC Reconfiguration gönderiliyordu. TS 36.331 §5.5.2.6 gereği reportConfig değişince UE'deki TTT sayacı sıfırlanır, bu yüzden uzun TTT'ler hiç tamamlanamıyordu. Artık UDP yalnızca aksiyon değiştiğinde gönderiliyor ve bir thrashing cezası var (önce −2.0, sonra −0.5).

#### H18 — Sürekli aksiyon uzayında kuantalama titremesi (eski Hata 12–13)
- `Box` aksiyon uzayında Gauss keşfi tamsayı sınırlarını geçiyor, bu yüzden adımların %97'sinde aksiyon değişiyordu. `MultiDiscrete([16, 16])` uzayına geçildi. Hız normalizasyonu da düzeltildi: `(v − 21.5) / 11.5`.

### D. 2026-10-12 düzeltmeleri

#### H19 — SINR'de birim hatası: RE başına RSRP, 20 MHz gürültüyle karşılaştırılıyordu
- **Sorun:** RSRP bir resource element'in (15 kHz) gücüdür. Broker ise SINR'yi `p0 / (p1 + N)` formülüyle, N = −101 dBm (tüm 20 MHz bandın termal gürültüsü) alarak hesaplıyordu. Gürültü ~22 dB fazla sayıldığından hücre kenarı yapay olarak gürültü sınırlı hale geliyordu: düşük hızda **ideal oracle bile %51 RLF** yaşıyordu (prototip Monte Carlo). Eski "ortam kazanılamaz" bulgusunun (honest review, 10-07) önemli bir kısmı bu hatadan kaynaklanıyordu.
- **Çözüm:** `ChannelConfig.noise_per_re_dbm` = −174 + 10·log10(15 kHz) + NF 9 dB ≈ −123 dBm.

#### H20 — Serving cell log çıkarımıyla, sırasız ve varsayımlarla takip ediliyordu (A3, A4, A5)
- Aynı adımdaki çift HO'da `ho_1 >= ho_0` kuralı, 0→1→0 durumunda yanlış hücreyi seçiyordu. "Mesafe < 150 m ise cell 0" kuralı gerçek HO'ları siliyordu. `rrc_connected` bayrağı her `ReconfigurationComplete` mesajıyla (HO ve ajan yeniden yapılandırmaları dahil) set ediliyordu.
- **Çözüm:** `srslog_events.ServingCellTracker`. Olaylar (`setup`, `ho_in`, `removed`) srsRAN zaman damgasıyla sıralanıp uygulanır; varsayım yoktur. Reset, UE'nin cell 0'a bağlandığını gösteren bir olay görülene kadar bekler. `tests/test_core_logic.py` gerçek log satırlarıyla bu davranışı test eder.

#### H21 — "Max RLC retx reached" satırı RLF değildir
- Bu satır her başarılı HO'dan sonra **kaynak** eNB'de de görülür (19/19 HO'da). RLF sinyali olarak kullanılsaydı sahte RLF üretirdi. Yığın düzeyindeki gerçek kopma artık "UE ≥ 1 s boyunca hiçbir hücrede değil" koşuluyla tespit ediliyor (`stack_rlf`).

#### H22 — Zaman tabanı: duvar saati ile radyo zamanı karışıyordu (A2)
- **Çözüm:** Broker IQ örneklerini sayarak bir radyo saati tutar. Fizik 10 ms radyo zamanında bir ilerler. Env, radyo saati 0.5 s ilerleyene kadar bekler. Canlı testbed'de doğrulanması gerekiyor (🧪): `sanity_check_3gpp.py` artık radyo/duvar oranını raporluyor.

### E. 2026-10-14 canlı testbed bulguları

#### H23 — Broker, her reset'ten sonra IQ akışını kilitliyordu (NumPy tip yükseltmesi)
- **Belirti:** Yeni broker'la UE ya hiç bağlanamadı ya da bölüm başlar başlamaz radyo saati durdu; DL ve UL 60 s zaman aşımına düştü.
- **Kök neden:** Kanal kazançları `np.float64` idi (shadowing bir numpy dizisinden okunuyor). NumPy 2'de `complex64 dizi × np.float64` → **complex128** olur; karıştırılan ya da ölçeklenen her IQ bloğu bayt olarak iki katına çıkıyor, srsRAN bu baytları complex64 sanıp senkronunu kaybediyordu. Eski broker'da kazançlar düz Python `float`'ıydı.
- **Çözüm:** Kazançlar `float`, her iki IQ yolu `astype(np.complex64)`; regresyon testi `tests/test_core_logic.py::TestBrokerIQ`. Teşhis için `BROKER_DEBUG=1` DL blok boyutlarını yazdırır.

#### H24 — srsENB logları 4 KB'lık tamponla yazılıyordu: HO olayları broker'a geç ulaşıyordu
- **Belirti:** UE 15 dB daha güçlü hedefe rağmen "HO yapmadan" RLF oldu. Oysa eNB0 logunda `measurementReport` ve `Starting S1 Handover` zamanında görünüyordu. eNB1'in "successfully handovered" satırı tamponda kaldı, broker UE'yi cell 0'da sandı ve **sahte RLF** hesapladı (H16 sınıfı bir ölçüm hatası).
- **Kök neden:** srsenb log dosyasını `force_flush = false` ile açıyor (`srsenb/src/main.cc`). Üstelik `file_sink` `force_flush` açıkken bile tamponu yeni satırı yazmadan **önce** boşaltıyor.
- **Çözüm:** `patches/srsran4g_rrc_udp_ric_listener.patch` artık bu iki değişikliği de içeriyor (`force_flush = true`, yazımdan sonra flush). Eski fazların log tabanlı tüm ölçümleri bu gecikmeden etkilenmiş olabilir.

#### H25 — `srsRAN_4G/build` başka bir kopyanın kaynaklarını derliyordu
- Desktop'taki `build/` klasörünün CMake önbelleği `<ikinci-kopya>` (= `/home/umut/Simulasyon_Diski/5g-rl-handover`) kaynaklarını gösteriyordu. Bu klasörde `make` çalıştırmak diğer kopyayı derliyordu. Eski klasör `build_stale` olarak bırakıldı, yeni bir `build/` yapılandırıldı.

#### H26 — Bayat komşu ölçümü, bölüm başında sahte A3 raporu üretiyordu
- **Belirti:** Seed 20002'de UE ~125 m'de, hedef hücre kanalda **35 dB daha zayıfken**, A3 raporu gönderdi (`Pcell rsrp=+12.4, pci=2 rsrp=+18.4, rsrq=−20.5`). HO başarısız oldu, reestablishment geldi. Hep aynı seed'de, aynı noktada, aynı değerlerle tekrarlandı.
- **Kök neden:** srsUE bir komşu ölçümünü son güncellemeden sonra **5 s** tutuyor (`rrc_cell.h: neighbour_timeout_ms = 5000`). Önceki bölüm UE cell 1'deyken, istasyona çok yakın (≈ +18 dBFS) bitiyor. Reset'te UE cell 0'a geçince eski serving hücresi bu yüksek değerle komşu listesine giriyor. Hızlı UE 5 s dolmadan 125 m'ye ulaşıyor, serving +12 dBFS'ye düşüyor ve bayat değer A3'ü tetikliyor.
- **Teşhiste çürütülen hipotezler** (her biri canlı testle; hepsi geri alındı):
 - srsUE'de RSRQ eşiği. −19.5 dB etkisizdi; −10 dB meşru ölçümleri kesti (4/5 → 2/5).
 - Broker'da zayıf hücreyi kesmek. Hücre tamamen kesildiğinde de rapor geldi.
 - UE DL'ine −30 dB AWGN. Etkisizdi; mekanizma `UE_SINR_CEILING_DB` olarak kodda duruyor, varsayılan olarak kapalı.
 - PCI 2 → 6. Aynı değerler tekrarlandı; bu da ölçümün bayat olduğunu gösterdi.
- **Çözüm:** `env.reset()`, UE cell 0'a bağlandıktan sonra `UE_SETTLE_S = 6` s radyo zamanı bekliyor, sonra hareketi başlatıyor (`handover/config.py`). srsRAN'e müdahale gerekmiyor.

#### H27 — DL karıştırma eNB0 örneklerini kırpıyordu: UE'nin zamanlaması kayıyordu
- **Belirti:** DL her zaman karıştırma yolundan geçince UE hücreyi bulup RACH gönderdi, ama eNB PRACH'ı hiç görmedi.
- **Kök neden:** eNB'lerin blokları zaman zaman farklı uzunlukta geliyor (başlangıçta 3 ms'ye karşı 1 ms). Karıştırma `min(len0, len1)` ile kırpınca UE, eNB0 akışından milisaniyeler kaybediyor ve subframe zamanlaması kayıyordu. **Eski broker da aynı kodu taşıyordu**; bağlanma sırasında doğrudan aktarma yolu kullanıldığı için hata görünmüyordu, ama bölüm içinde sessizce ortaya çıkmış olabilir.
- **Çözüm:** `StreamAligner`. eNB0 blok uzunluğu referans alınıyor, eNB1 örnekleri bir FIFO tamponda hizalanıyor; hiçbir örnek atılmıyor. Ayrıca bir IQ thread'i çökerse broker artık sessizce takılmak yerine hata yazıp çıkıyor.

### F. 2026-10-29: Ubuntu 26.04 yükseltmesi

#### H28 — Ubuntu 24.04 → 26.04 yükseltmesi testbed'i ve Python ortamını bozdu
- **Belirti:** Python 3.12 → 3.14 geçişiyle tüm Python paketleri görünmez oldu (eski paketler `~/.local/lib/python3.12` altında kaldı). `srsenb`/`srsue` artık bulunmayan `libboost_program_options.so.1.83`, `libmbedcrypto.so.7`, `libconfig++.so.9` kütüphanelerini arıyordu. `open5gs-hssd` ve diğer bazı servisler `libmongoc-1.0`/`libbson-1.0` arıyordu (MongoDB C sürücüsü 2.x'e geçmiş). Yükseltme sırasında `libboost-program-options-dev` kaldırılmıştı.
- **Çözüm:**
 - Python: proje kökünde `.venv` (torch CPU 2.15, SB3 2.9.2, numpy 2.5.4). Launcher'lar `.venv/bin/python` kullanıyor.
 - Eksik paketler kuruldu (`libboost-program-options-dev`, `libtins-dev`, `libgcrypt20-dev`).
 - srsRAN `cmake --fresh` ile yeniden derlendi.
 - Open5GS temiz bir build klasörüyle yeniden derlendi; MongoDB C sürücüsü 2.x (`mongoc2`) ile sorunsuz.
- **Ek bulgu:** Open5GS'in eski `build/` klasörü ve binary'lerin RUNPATH'i `<ikinci-kopya>` (= `Simulasyon_Diski`) kopyasını gösteriyordu; yani bu kopyanın Open5GS'i kütüphanelerini diğer kopyadan yüklüyordu (H25'in Open5GS'teki karşılığı). Eski klasör `open5gs/build_stale` olarak bırakıldı.
- **Doğrulama:** 29 birim test (bit düzeyindeki regresyon testleri dahil) yeni Python/numpy ile değişmeden geçti. Canlı sanity gate 5/5 (Deney 13).
- **Performans:** Testbed 1.8 kat yavaşladı (radyo/duvar 0.87 → 0.49). Neden: yükseltme güç profilini `power-saver` yaptı (CPU ~1.2 GHz); tek çekirdekli Python broker doğrudan CPU frekansıyla sınırlı. Testbed çalıştırırken profil `performance` (ya da en az `balanced`) olmalı: `powerprofilesctl get` ile kontrol edin. `performance` ile ölçüm: radyo/duvar 0.92, adım 0.53 s (Deney 14).
- **Not:** `/usr/local/bin/srsenb` ve `srsue` (Temmuz kurulumu) artık çalışmıyor. Testbed bunları kullanmıyor, ama karışıklık olmaması için ya silinmeli ya da `sudo cmake --install srsRAN_4G/build` ile güncellenmeli.

---

## 2. Açık sorunlar (2026-10-11 incelemesi; son güncelleme 2026-11-15)

Durum değerleri: ⏳ açık · 🔧 düzeltildi (kod) · 🧪 doğrulanması gerekiyor (srsRAN ile canlı test).

| ID | Sorun | Etki | Durum |
|---|---|---|---|
| A1 | Ödülün optimumu basit sabit politika (HO maliyeti yok, ping-pong yalnızca aynı adımda cezalanıyor) | Tez sonucu anlamsızlaşır | 🔧 HO maliyeti, 1 s pencereli ping-pong, reconfig maliyeti, T310 (SINR) RLF. **Ancak** bkz. A15. |
| A2 | Zaman tabanı: adım = 0.5 s duvar saati, srsRAN zamanı = örnek sayısı | TTT ile adım arasındaki ilişki belirsiz | 🔧 radyo saati (H22). Canlı ölçüm (2026-10-14): radyo/duvar ≈ **0.2–0.35**, yani eski 0.5 s'lik adım yalnızca ~0.1–0.17 s radyo zamanıydı. |
| A3 | Aynı adımda çift HO'da sıra kayboluyor | Serving cell yanlış bilinir | 🔧 H20 |
| A4 | `distance < 150` m kuralı gerçek HO'ları siliyor | Durum ayrışması | 🔧 kural kaldırıldı (H20) |
| A5 | Reset'te UE cell 1'de kalıyor; bağlantı sinyali yanlış | Bölüm başı belirsiz | 🔧 olay tabanlı bekleme (setup/reestablishment + RNTI), ardından 6 s bekleme (H26); canlı doğrulandı (Deney 11) |
| A6 | RLF ve throughput sentetik (ZMQ'da gürültü yok) | Gerçekçilik iddiası sınırlı | ⏳ dokümante edildi; yığın kopmaları artık `stack_rlf` olarak ayrıca sayılıyor |
| A7 | `consecutive_low_rsrp` HO'da sıfırlanmıyor; RSRP türevi HO anında sıçrıyor | Gürültülü gözlem | 🔧 T310 modeli HO'da durduruluyor; türev hücre değişince yeniden başlıyor |
| A8 | `evaluate_agent.py` eski aksiyon/gözlem düzenini kullanıyordu | Yanlış değerlendirme | 🔧 yerine `scripts/benchmark.py` (eskisi arşivde) |
| A9 | Sanity gate'te yanlış metrikler | Yanlış teşhis | 🔧 `info` alanlarını kullanıyor; aynı seed'lerle surrogate'la karşılaştırıyor |
| A10 | Baseline değerleri üç yerde farklı | Karşılaştırma tutarsız | 🔧 tek kaynak: `config.BASELINE_*` (3 dB / 320 ms); `rr.conf` (3 dB / 480 ms) yalnızca açılış ayarı |
| A11 | Resume/CSV/değerlendirme seti karışık | Tekrarlanabilirlik | 🔧 `models/runs/<run>/`, `--resume`, ayrık değerlendirme seed'leri (10000+) |
| A12 | Baseline eksik | Katkı ispatlanamaz | 🔧 3GPP, hıza göre TTT, rastgele, sabit ızgara + adaptasyon kazanç alanı (`benchmark.py --grid`) |
| A13 | C++ yaması submodule'de commit'lenmemişti | Klonlayan yamayı alamaz | 🔧 `patches/` |
| A14 | Git remote URL'sinde GitHub token'ı; geçmişte düz metin sudo şifresi | Güvenlik | ✅ Token silindi; remote artık token'sız (`gh auth`). Geçmişteki şifre temizlendi (2026-10). Kontrol 2026-11-13: geçmişte `sudo -S` ile şifre ve `ghp_` token'ı yok. |
| A15 | İki hücreli, düz yollu senaryoda adaptasyonun kazanç alanı çok küçük (bkz. deney kayıtları) | RL'nin sabit ayarı anlamlı biçimde geçmesi beklenemez | 🔧 **Karar (2026-10-14):** mevcut senaryo negatif kontrol olarak kalıyor; pozitif senaryo olarak N hücre + değişken hız surrogate'ta kuruluyor. Kapsam (daha çok hücre, yük, SUMO) adım adım ve her adımda headroom ölçülerek büyütülecek. Testbed headroom görülene kadar 2 hücrede. **2026-10-15:** 2×2 ölçümünde 4 senaryonun hiçbirinde adaptasyon headroom'u yok (Deney 12); bir sonraki aday: ölçüm gürültüsü / hızlı sönümleme. |
| A16 | Surrogate UE zamanlamaları testbed'den kalibre edilmedi | Sim-to-real farkı | 🔧 HO hazırlık süresi ölçüldü: 63 ms (Deney 11). Ölçüm periyodu ve kesinti süresi hâlâ varsayım. |
| A17 | Kanal modelinde hızlı sönümleme ve ölçüm hatası yok; TTT'nin rolü (dalgalanmayı süzmek) modellenmiyor | En iyi TTT her senaryoda 0; headroom yapay olarak bastırılmış olabilir | ⏳ **Literatür dayanağı (2026-11-13):** L3 K = 4 varken HO sıklığı TTT'ye duyarsız (legg2010simulation); TTT ping-pong'u yalnız sönümlemeyle azaltıyor (vasudeva2017analysis); gürültülü koşulda TTT taraması literatürde yapılmamış (munoz2013potential). Bkz. (iç çalışma kaydı). **Doğrulama (Deney 16, 2026-11-19):** kodda ölçüm hatası ve hızlı sönümleme yok (doğru). Ama bağımsız ölçüm hatası eklemek, L3 k = 4 varken en iyi TTT'yi 0'da bırakıyor (ofset TTT'nin işini görüyor); TTT yalnız k = 0'da gerekli. **Düzeltilmiş ifade:** TTT'nin işlevsizliği ölçüm hatasının yokluğu, güçlü L3 filtre ve ofsetin serbestçe seçilebilmesinin birlikte sonucu. Faz 1a: zamanla ilintili, hıza bağlı dalgalanma modeli; L3 k Faz 2 faktörü; srsUE ölçüm hatası (Tc) girdi. **2026-12-02:** TR 36.839 §5.2.4 hızlı sönümlemeyi (TU / ITU) ve L3 girişinde σ ≈ 1.216 dB ölçüm hatasını açıkça istiyor; Deney 16'daki 2 dB'den bile küçük. Modele eklenmesi araştırma tarafıyla konuşulacak (Q14). **J2 / J3 onaylı (2026-12-02):** ölçüm hatası σ = 1.216 dB (faktör 0 / 1.216 / 2), hücre başına hıza bağlı sönümleme yalnız ölçüm yolunda; sözleşmeden önce ön deney (Deney 17, planlanacak). |
| A18 | Ödül, akademik çalışma alanındaki fitness kararlarıyla uyuşmuyor: throughput kaybı yerine mutlak throughput; HOF ayrı terim değil (surrogate'ta `rlf` olarak sayılıyor); ağırlıkların gerekçesi yok; RLF bölümü bitirdiği için kalan yolun throughput'u örtük bir ek ceza oluyor | Makaledeki fitness tanımı ile kod farklı olur; ağırlıklar savunulamaz | ⏳ Karar 1/1b onaylı; birleştirme biçimi ve ağırlıklar açık (akademik depo `makale_notlari/01_fitness_fonksiyonu.md`). `env.py` ve `surrogate.py` birlikte değişmeli; legacy parmak izi testleri bilinçli olarak güncellenmeli. **2026-11-15:** birleştirme biçimi karara bağlandı (Karar 3: kısıtlı biçim; PPO ağırlıklı toplamla, kopma ağırlığı şart sağlanana kadar artırılır), ε kuralı (Karar 5), ping-pong tanımı (Karar 6). Kod hâlâ eski ödülde. Aynı gün kalan parçalar: referans ayar 3 dB / 320 ms, Pareto yalnız şekil, ana amaçta sinyalleşme ağırlığı yok ((iç çalışma kaydı)). |
| A19 | Gözlemde ayrıcalıklı bilgi: konum (`include_position = True`), gerçek hız **ve kanal modelinin anlık gürültüsüz RSRP/SINR değerleri** (UE'nin L3 filtreli ölçümü değil; canlı ortamda da broker model değerlerini yolluyor) | Bilgi asimetrisi; A17 eklenince çıkan headroom uyarlamadan değil bu bilgiden gelebilir | ⏳ Ön karar (Karar 2): konum yok, hız 3GPP tarzı tahminle. Ek (2026-11-13): gözlem UE ölçüm raporlarından kurulmalı; ayrıcalıklı sürüm yalnız ablasyon. Yol haritası Faz 1d, Te. **D5 onaylı (2026-12-02):** gözlem UE raporlarından (RSRP, RSRQ, rapor yaşı, hareketlilik durumu); ayrıcalıklı bilgi yalnız ablasyon. |
| A20 | `SpeedScaledTTT` ideal (gerçek) hızı kullanıyor; standart MSE hareketlilik durumunu `t-Evaluation` (≥ 30 s) penceresindeki HO sayısından belirliyor (TS 36.331 §5.5.6.2, TS 36.304) | "3GPP MSE" diye raporlanırsa yanlış olur; kısa bölümlerde standart tahmin hiç devreye girmeyebilir | ⏳ İki sürüm: standarda uygun MSE ve "ideal MSE" (üst sınır). **2026-11-15:** srsUE kaynak kodunda hıza göre TTT ölçeklemesi görünmüyor (ad araması: yalnız ASN.1 ve eNB SIB ayrıştırıcısında) → standart MSE testbed'de koşamayabilir (karar D12). MSE'ye ayar değişikliği bedeli uygulanmaz. **D12 onaylı (2026-12-02):** standart ve ideal MSE yalnız surrogate'ta. |
| A21 | **Eylem biçimi keşfi bozuyor:** her ayar değişikliği TTT sayacını sıfırlıyor (standarda uygun); 0.5 s'de bir 256 ayardan birini seçen bir politika ayarı sık değiştirirse handover'ı bastırıyor. Ölçüm (`legacy`, 100 bölüm): A3'ü her adımda 3 ↔ 4 dB değiştirmek TTT = 640 ms'de %100 RLF, 320 ms'de %21 RLF veriyor (sabit ayarda %0; Deney 15) | PPO'nun keşfi sırasında ajan ayarın etkisini değil değiştirmenin cezasını görür; Deney 10'daki 41 reconfig/bölüm ve eski "TTT reset / action camping" teşhisleriyle uyumlu | ⏳ Seçenekler: bandit (bölüm / bölge başına tek ayar), artımlı eylem, daha seyrek karar. Yol haritası D2, Faz 1e. **D2 onaylı (2026-12-02):** olayla tetiklenen karar, en kısa aralık sözleşmede. |
| A22 | UE 200 ms'de bir ölçüyor, TTT 10 ms çözünürlükle sayılıyor: TTT 0–160 ms olan 7 değer işlevsel olarak aynı (yalnız 0–160 ms gecikme). Ölçüm (`legacy`, A3 = 8 dB): yedisinde HO/bölüm 1.23, ping-pong 0, RLF 0 | Etkin eylem uzayı 16 × 16'dan küçük; ızgara ve keşif boşa harcanıyor | ⏳ Ölçüm zinciri (L1 periyodu, L3 K, ölçüm hatası) parametre haline getirilecek. Faz 1a. |
| A23 | Headroom ölçütü yalnız hıza göre uyarlamayı sınıyor; "headroom ≈ 0" ifadesi olduğundan genel okunuyor. Bölüm başına geriye dönük en iyi sabit ayar üst sınırı (ölçüm 2026-11-13, 75 ayrı tohum): `legacy` +%2.1, `straight2_var` +%1.1, `corner4_const` +%4.2, `corner4_var` +%5.6 (Deney 15) | Yanlış genelleme riski; 4 hücrede sıfır olmayan bir pay var (ama bu sınır gölgelemenin tamamını bildiği için iyimser) | ⏳ `benchmark.py`'ye ek üst sınırlar: bölüm başına, hücre çifti başına, gözleme koşullu. Faz 2. |
| A24 | Başarısızlık modeli basit: HOF yalnız "HO anında hedef SINR < Q_out" (A3 ≥ 0 olduğu için neredeyse hiç olmuyor), TR 36.839'daki HOF durumu yok; RLF bölümü bitiriyor (gerçekte UE yeniden bağlanıp devam eder) | Literatürle HOF karşılaştırması yapılamaz; RLF'li bölümlerde olay sayıları eksik; örtük ek ceza | ⏳ Faz 1b. TR 36.839 tanımı akademik tarafta doğrulanmalı. **2026-11-15:** Karar 4 (bölüm sürer) ve Karar 7 (yeniden bağlanma süresi iki parça; ikinci parça testbed'den) onaylı. |
| A25 | Canlı testbed'de ayar değişikliğinin UE davranışını değiştirdiği yeni hatta doğrulanmadı (Deney 11–14: tek sabit ayar, 5 bölüm, yalnız toplam HO sayısı). Sadakat kanıtı zayıf | Testbed katkısının temel iddiası kanıtsız | ⏳ Faz T: Ta (uç ayarlarda HO konumu kayıyor mu), Tb (≥ 30 bölüm × 4–6 ayar). |
| A26 | Eğitim hattı: tek tohum, ödül/gözlem normalizasyonu yok (RLF −50, adım ödülü ≤ 1), `DummyVecEnv`, eğitim sırasında değerlendirme yok, hiperparametre araması yok | Sonuçlar yayınlanamaz; PPO'nun başarısızlığı yanlış yorumlanabilir | ⏳ Faz 3. |
| A27 | Baseline eksikleri: kural tabanlı MRO, Bayes optimizasyonu, contextual bandit, PPO γ = 0 ablasyonu | "RL gerekli mi" sorusu cevaplanamaz (benzaghta2026data, busacca2026low) | ⏳ Faz 1g, Faz 3. |
| A28 | srsENB UDP dinleyicisi `INADDR_ANY`'ye bağlı; kimlik doğrulama ve aralık kontrolü yok; ayarın uygulandığına dair onay yok | Ağdaki herkes eNB ayarını değiştirebilir; geçersiz TTT değeri tanımsız davranış; kayıp paket fark edilmez | ⏳ Faz T (Tf): 127.0.0.1, aralık kontrolü, `[RL-AGENT]` log satırını onay olarak yakalama. |
| A29 | Ana deney senaryosu seçilmedi (`legacy` yalnız test); 3GPP MSE'nin çalışabileceği kadar uzun bölüm yok (t-Evaluation ≥ 30 s) | Hız tahmini, gözlem ve MSE kararları kesinleşemiyor; yapılan her eğitim yeniden yapılacak | ⏳ Yol haritası D1, Faz 0. **Karar D1 (Umut, 2026-11-19):** 7 yönsüz hücre, ISD 500 m, rastgele rota (merkeze ≤ 500 m), sabit 180 s, üç hız tipi + karışık, tam yük, siteler arası gölgeleme korelasyonu 0.5, tek UE; düzensiz yerleşim Faz 2 faktörü. Kayıt: (iç çalışma kaydı). |
| A30 | **T310 uyuşmazlığı:** `configs/srsran/sib.conf` T310 = 200 ms, N310 = 1, T311 = 10 s, T301 = 100 ms (srsRAN'ın `sib.conf.example` dosyasıyla birebir aynı; bilinçli seçim değil). Surrogate ve broker'daki RLF modeli `RadioLinkConfig.t310_s = 1.0` kullanıyor. Aynı testbed'de gerçek srsUE 200 ms, RLF'yi sayan model 1 s ile çalışıyor | Kopma oranı artık şart (Karar 3); T310 kısaysa kısa düşüşler kopma sayılır. Surrogate, ns-3 ve srsRAN farklı değer kullanırsa sonuçlar karşılaştırılamaz | ⏳ Karar D11 (akademik Q1: TR 36.839 değerleri). Seçilen değer `config.py` ve `sib.conf`'ta aynı olacak; sözleşmeye yazılacak. **Karar D11 (Umut, 2026-11-15):** T310 = 1 s, N310 = N311 = 1, −8 / −6 dB, 200 / 100 ms değerlendirme; testbed'de model kopması sayılır, yığın kopması ayrı raporlanır. Ek bulgu: srsUE senkronu ölçtüğü SNR'ın 3 dB eşiğiyle belirliyor (`phy_common.cc:806`) ve kopmadan sonra yeniden kurulum yapıyor; bugün `broker_core` iki kopmayı tek sayıda topluyor. Uygulama Faz 1b ve Tf'de; kod henüz değişmedi. |
| A31 | **ns-3 planda yoktu.** Danışman ns-3 istiyor; Umut'un tercihi eş ağırlıklı ikinci platform. Surrogate / ns-3 / srsRAN rolleri, ortak çekirdek senaryo ve eşdeğerlik tablosu tanımsız; ns-3'ün A3 / TTT'yi çalışma sırasında değiştirme, RLF / HOF ve MSE yetenekleri kontrol edilmedi | Takvim, iş paketleri ve senaryo tanımı etkilenir; üç ortam üç farklı sonuç verebilir | ⏳ Karar D10; yol haritası Faz N, uygulama planı §G2 (N.0 keşfi karardan önce yapılabilir). **2026-11-15:** D10 onaylı (üç ortam, ayrı roller). Belgeye göre ns-3 bölüm içinde A3 / TTT değişikliğini, MSE'yi ve RRC yeniden kurulumu hazır sunmuyor (koddan doğrulanacak); keşif görevi (iç çalışma kaydı). |
