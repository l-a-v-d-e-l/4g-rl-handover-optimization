# ns-3 notları (yaşayan belge)

**Rol (karar D10, Umut):** ns-3, surrogate ve srsRAN testbed'iyle birlikte üç ortamdan biri; **eş ağırlıklı ikinci platform (kesin, 2026-11-19)**. Ortak çekirdek senaryo ns-3 ve srsRAN'da; genişletilmiş senaryolar yalnız ns-3'te. **Teknoloji: LTE modülü** (Umut, 2026-11-19; testbed de LTE).

Bu belge ns-3 hakkında **doğrulanmış** bilgiyi toplar. Kaynak kod dayanakları `~/ns-3/` altındaki ns-3.49 içindir (`dosya:satır`). Belgeden ya da ikincil kaynaktan gelen bilgi "belge" diye işaretlenir.

## 1. Kurulum (2026-11-19, Umut)
| | |
|---|---|
| Yer | `~/ns-3/` (bu deponun dışında) |
| Sürüm | ns-3.49 (7 Ekim 2026), `git clone --branch ns-3.49 --depth 1 https://gitlab.com/nsnam/ns-3-dev.git`; HEAD `418210e` |
| Yapılandırma | `./ns3 configure --build-profile=default --enable-examples --enable-tests --enable-modules=lte --disable-python` |
| Derlenen modüller | lte ve bağımlılıkları (19 modül: antenna, applications, bridge, buildings, config-store, core, csma, csma-layout, fd-net-device, internet, internet-apps, lte, mobility, network, point-to-point, propagation, spectrum, stats, traffic-control, virtual-net-device) |
| Ek paketler | `ccache libsqlite3-dev libxml2-dev libgsl-dev libeigen3-dev` (apt) |
| Araçlar | g++ 15.2, CMake 4.2, Python 3.14, ninja 1.13; GSL, SQLite, Eigen3 açık; Python bağları kapalı |
| Deneme | `./ns3 run lena-x2-handover-measures`: bağlantı + bir X2 handover başarılı |
| Not | `git clone` sırasında "refs/tags/ns-3.49 … bir işleme değil" uyarısı: etiket açıklamalı (annotated); sorun değil |

## 2. Kaynak koddan doğrulanan bulgular (2026-11-19)

### 2.1 Çalışma sırasında A3 / TTT değiştirmek — **beklenenden kolay**
| Bulgu | Dayanak |
|---|---|
| eNB'de ölçüm yapılandırması eklemek yalnız t = 0'da mümkün: `AddUeMeasReportConfig` sonra çağrılırsa `NS_FATAL_ERROR("... may not be called after the simulation has run")` | `src/lte/model/lte-enb-rrc.cc:2305–2318` |
| Ama eNB'nin bağlı bir UE'ye gönderdiği RRC yeniden yapılandırma mesajı **her zaman** güncel ölçüm yapılandırmasını taşıyor: `msg.haveMeasConfig = true; msg.measConfig = m_rrc->m_ueMeasConfig;` | `lte-enb-rrc.cc:1551–1560` (`UeManager::BuildRrcConnectionReconfiguration`), gönderim `UeManager::ScheduleRrcConnectionReconfiguration` (`:591`) |
| UE tarafı TS 36.331 §5.5.2'yi izliyor; **var olan bir reportConfig değiştirilince** ona bağlı her measId için `VarMeasReportListClear` çağrılıyor | `src/lte/model/lte-ue-rrc.cc:1630` (`ApplyMeasConfig`), `:1732` (§5.5.2.7 bloğu) |
| `VarMeasReportListClear` çalışan **TTT sayaçlarını iptal ediyor** (`CancelEnteringTrigger`, `CancelLeavingTrigger`) — standarttaki "reset timeToTrigger" ve srsUE davranışıyla aynı | `lte-ue-rrc.cc:2874–2888` |
| `A3RsrpHandoverAlgorithm` reportConfig'i `a3Offset = 0`, `hysteresis = Hysteresis` özelliği, `timeToTrigger = TimeToTrigger` özelliği ile kuruyor; histerezis 0–15 dB | `src/lte/model/a3-rsrp-handover-algorithm.cc:49–95` |

**Sonuç:** Eksik olan yalnız eNB tarafında "çalışma sırasında reportConfig'i değiştir ve bağlı UE'lere yeniden yapılandırma gönder" adımı. Bu, srsENB'ye yaptığımız UDP yamasının (`patches/srsran4g_rrc_udp_ric_listener.patch`) yaptığı işin aynısı. UE tarafında değişiklik gerekmiyor; TTT sıfırlaması zaten standarda uygun. a3-Offset ayrı bir alan olarak var; kendi handover algoritmamızla offset ve histerezis ayrı ayrı verilebilir. **Tahmin (kod yazılmadı):** eNB RRC'ye ya da özel bir handover algoritmasına küçük bir ekleme; srsENB yamasıyla benzer büyüklükte.

### 2.2 Kopma (RLF) tespiti
| Parametre | ns-3.49 varsayılanı | Bizim karar (D11) | Dayanak |
|---|---|---|---|
| Q_out | −5 dB | −8 dB | `src/lte/model/lte-ue-phy.cc:287` |
| Q_in | −3.9 dB | −6 dB | `lte-ue-phy.cc:294` |
| Senkron dışı değerlendirme | 200 alt çerçeve (200 ms) | 200 ms | `lte-ue-phy.cc:302` (`NumQoutEvalSf`) |
| Senkron değerlendirme | 100 alt çerçeve (100 ms) | 100 ms | `lte-ue-phy.cc:309` (`NumQinEvalSf`) |
| T310 | 1000 ms | 1000 ms | `lte-ue-rrc.cc:211` |
| N310 | 6 | 1 | `lte-ue-rrc.cc:220` |
| N311 | 2 | 1 | `lte-ue-rrc.cc:227` |
| RLF tespiti | açık | — | `lte-ue-phy.cc:315` (`EnableRlfDetection`) |

Hepsi özellik (attribute); D11 değerleri ayarlanabilir. ns-3'ün Q_out / Q_in değerleri TS 36.213 / 36.133'e atıfla PDCCH blok hata oranına karşılık gelen SINR'lar; bizim −8 / −6 dB'imiz 3GPP hareketlilik değerlendirmesinden (akademik Q1 doğrulaması bekliyor). İki tanımın aynı büyüklüğü ölçüp ölçmediği (ns-3'te hangi SINR'ın karşılaştırıldığı) ayrıca bakılacak.

### 2.3 Kopmadan sonra
- **RRC yeniden kurulum UE tarafında uygulanmamış.** Kod yorumu: UE yeniden kurulum isteği göndermiyor ve CONNECTED_REESTABLISHING durumuna girmiyor; beklenmedik bir yeniden kurulum ya da ret mesajı RLF sayılıyor (ns-3.49'daki hata düzeltmesi #1096 bu). `lte-ue-rrc.cc:1142–1200`.
- RLF'de UE `CONNECTED_PHY_PROBLEM` durumuna geçiyor (`lte-ue-rrc.cc:3243–3247`), ardından (belgeye göre) boşta moda düşüp hücre seçimiyle baştan bağlanıyor.
- **Etkisi:** srsUE yeniden kurulum yapıyor (D11 kaydı), ns-3 baştan bağlanıyor. Yeniden bağlanma süresi iki platformda farklı olacak; fitness Karar 7'ye göre her platformda ölçülüp raporlanır, muhasebe aynı tanımla yapılır.

### 2.4 Hız
| Koşu | Simülasyon zamanı | Duvar saati | Oran |
|---|---|---|---|
| `lena-x2-handover-measures` (2 eNB, 1 UE, 20 m/s, 500 m, A2-A4 handover; derleme profili `default`, loglar ekrana) | 75 s | 1.95 s (`/usr/bin/time`) | ≈ 38 × gerçek zaman |

Tek ölçüm; `optimized` profilde daha hızlı olabilir. Karşılaştırma: surrogate ≈ 2000 adım/s (0.5 s'lik adım, yani ≈ 1000 × gerçek zaman), testbed ≈ 0.9 × gerçek zaman. **Ön yorum:** ns-3 sabit ayar taramasına yetecek kadar hızlı görünüyor (256 ayar × 150 bölüm × ~3 dk ≈ 1900 saat simülasyon ≈ 50 saat tek çekirdek ≈ 3 saat 20 çekirdek; kaba tahmin, 7 hücre ve sönümleme açıkken yeniden ölçülmeli).

## 3. Belgeden gelen ve henüz koddan bakılmayanlar
- Handover başarısızlığı (ns-3.37'den beri): katılma / ayrılma zaman aşımı, RACH, preamble; eNB izleri `HandoverFailureNoPreamble`, `HandoverFailureMaxRach`, `HandoverFailureLeaving`, `HandoverFailureJoining` (RELEASE_NOTES 3.37, kullanıcı belgesi).
- Yalnız X2 handover (tasarım belgesi). Testbed S1; kesinti / hazırlık süresi eşdeğerlik tablosunda karşılaştırılacak.
- Hıza göre TTT ölçeklemesi yok (tasarım belgesi). Kodda `speedState` araması yapılmadı.
- Sönümleme: `TraceFadingLossModel`; izler MATLAB betiğiyle hıza göre üretilebiliyor; hazır izler 3 ve 60 km/h.
- İdeal ve gerçek RRC protokol modeli; hangisinin kullanılacağı eşdeğerlik kararı.
- Python köprüsü: ns3-gym resmî olarak ns-3.36'ya kadar listeli (eski Gym API'si); ns3-ai'nin 3.49 desteği doğrulanmadı. Alternatif: kendi ZMQ köprümüz.
- Ayrıntılı kaynak listesi: keşif görevindeki "Ön bilgi eki" (E1–E10).

## 4. Sıradaki bakılacaklar
Keşfin okuma kısmı tamamlandı (§5). Kalanlar kod ya da kurulum gerektiriyor ve §7'deki plana alındı: 7 hücreli hız ölçümü (P1, P5), Python köprüsü (P4), çalışma sırasında ayar değiştirme denemesi (P2), Q_out'un hangi girişimle hesaplandığı (P6).

## 5. Keşif görevi sonuçları (2026-11-19, ana proje oturumu; yalnız okuma ve hazır örnek koşusu) Kod yazılmadı, ns-3'e bir şey eklenmedi. Kod yazmayı ya da yeni kurulum gerektiren kısımlar (K4, 7 hücreli hız ölçümü, ayar değiştirme denemesi) §7'deki plana alındı.

### 5.1 Ön bilgilerin (Ö1–Ö9) durumu
| # | Durum | Dayanak / not |
|---|---|---|
| Ö1 A3 algoritması: Hysteresis 3 dB, TTT 256 ms; ofset yok | **Kısmen.** Varsayılanlar doğru; algoritma `a3Offset = 0` yazıyor, ama UE tarafındaki A3 koşulu ofseti kullanıyor (Ö1'deki "ofset desteklenmiyor" yanlış; yalnız hücreye özgü ofsetler Ocn = Ocp = 0) | `a3-rsrp-handover-algorithm.cc:93`; `lte-ue-rrc.cc` A3 bloğu (`case EVENT_A3`, 2134'ten itibaren): `mn + ofn + ocn − hys > mp + ofp + ocp + off`, `ocn = ocp = 0.0` |
| Ö2 Yapılandırma yalnız başta | **Kısmen.** eNB'de ekleme yalnız t = 0; UE yeniden yapılandırmayı ve TTT sıfırlamasını uyguluyor | §2.1 |
| Ö3 Hıza göre TTT yok | **Doğru.** UE `SpeedStatePars` gelirse `NS_FATAL_ERROR("SpeedStatePars are currently not supported")`; eNB `haveSpeedStatePars = false` | `lte-ue-rrc.cc:1845–1847`, `lte-enb-rrc.cc:2467` |
| Ö4 RLF eşikleri ve yeniden kurulum yok | **Doğru** (Q_in −3.9 dB, belge −3.8 diyordu) | §2.2, §2.3 |
| Ö5 HOF düzgün ele alınmıyor | **Yanlış (eski belge).** 4 eNB izi var: `HandoverFailureNoPreamble`, `HandoverFailureMaxRach`, `HandoverFailureLeaving`, `HandoverFailureJoining`; zamanlayıcılar `HandoverJoiningTimeoutDuration` 200 ms, `HandoverLeavingTimeoutDuration` 500 ms | `lte-enb-rrc.cc:1945–1959, 2046–2062, 2616–2647` |
| Ö6 Yalnız X2 | **Kaynakta doğrulanmadı** (S1 handover yolu aranmadı); `lena-x2-handover-measures` X2 kullanıyor | — |
| Ö7 L3 k = 4, ölçüm periyodu 200 ms | **Doğru.** L3 katsayısı eNB'den (`RsrpFilterCoefficient`, ölçüm yapılandırmasıyla UE'ye); a = 0.5^(k/4) | `lte-enb-rrc.cc:1995, 2463`; `lte-ue-rrc.cc:1777–1783`; `lte-ue-phy.cc:132, 262` |
| Ö8 Sönümleme izleri sabit hızlı | **Doğru.** Hazır izler: EPA 3 km/h, ETU 3 km/h, EVA 60 km/h; üreteç `fading_trace_generator.m` | `src/lte/model/fading-traces/` |
| Ö9 Özel algoritma / elle handover | Belgeden; kodda bakılmadı | — |

### 5.2 Kritik sorular (K3)
| # | Cevap | Dayanak |
|---|---|---|
| 1 A3 koşulu | UE'de standarttaki formül: `mn + ofn + ocn − hys > mp + ofp + ocp + off`; ofset (`a3Offset`) ve histerezis ayrı IE alanları; hücreye özgü ofsetler 0'a sabit | `lte-ue-rrc.cc` (EVENT_A3 bloğu) |
| 2 TTT sayımı | UE'de; giriş koşulu sağlanınca `Simulator::Schedule(MilliSeconds(timeToTrigger))` ile zamanlayıcı; koşul bozulursa iptal. Koşul her ölçüm raporunda (200 ms) değerlendirildiği için TTT < 200 ms değerleri yalnız gecikme farkı yaratır; **surrogate'taki A22 bulgusuyla aynı davranış** (çıkarım; koşuyla doğrulanmadı) | `lte-ue-rrc.cc:2604–2640` |
| 3 Çalışma sırasında değişiklik | UE hazır; eNB'de reportConfig'i değiştirip bağlı UE'lere yeniden yapılandırma gönderen bir tetik gerekiyor | §2.1 |
| 4 RLF | Q_out / Q_in özellik; karşılaştırılan büyüklük: **kontrol kanalı SINR'ı** (RB'ler üzerinden ortalama, dB), alt çerçeve başına; 200 / 100 alt çerçevelik pencerelerde ortalaması eşikle karşılaştırılıyor. N310 / N311 / T310 UE RRC özellikleri. RLF izi: `LteUeRrc::RadioLinkFailure`; senkron göstergeleri: `PhySyncDetection` | `lte-ue-phy.cc:518–534, 605, 1554–1601`; `lte-ue-rrc.cc:211–227, 301–306` |
| 5 HOF | Yukarıda (Ö5); UE tarafında `HandoverEndError` izi de var | `lte-ue-rrc.cc` iz listesi |
| 6 Ölçüm zinciri | L1: her alt çerçevede RSRP / SINR örneği (`RsrpSinrSamplePeriod` = 1), 200 ms'de bir ortalama → RRC; L3 filtre RRC'de. **Ölçüm hatası modeli yok** (aranan: error / Normal; bulunamadı). UE ölçüm izi: `LteUePhy::ReportUeMeasurements`, hizmet veren hücre: `ReportCurrentCellRsrpSinr` | `lte-ue-phy.cc:132–145, 228, 262, 274, 915–954` |
| 7 Kanal | `LogDistancePropagationLossModel` ile surrogate'ın yol kaybı birebir kurulabilir (n = 3.76, 1 m'de 15.3 dB; kendi hesabım: 128.1 + 37.6·log10(d_km) = 15.3 + 37.6·log10(d_m)). İlintili gölgeleme hazır yalnız `ThreeGpp*PropagationLossModel` içinde (38.901 tablosuyla, yer değiştirmeye göre üstel korelasyon); 36.814 tarzı site başına AR(1) alan hazır değil | `propagation/model/propagation-loss-model.h:424`; `three-gpp-propagation-loss-model.cc:386, 846–896` |
| 8 Hareket | `WaypointMobilityModel` ve `Ns2MobilityHelper` (iz dosyası) var → surrogate'ın tohumdan ürettiği hareket izi aynen verilebilir | `mobility/model/waypoint-mobility-model.h`, `mobility/helper/ns2-mobility-helper.h` |
| 9 İzler | eNB RRC: `ConnectionEstablished`, `ConnectionReconfiguration`, `HandoverStart`, `HandoverEndOk`, `RecvMeasurementReport`, `NotifyConnectionRelease`, `RrcTimeout`, `HandoverFailure*` (4); UE RRC: `HandoverStart`, `HandoverEndOk`, `HandoverEndError`, `RadioLinkFailure`, `PhySyncDetection`, `ConnectionReconfiguration`, `StateTransition` ve diğerleri; UE PHY: `ReportCurrentCellRsrpSinr`, `ReportUeMeasurements` | `AddTraceSource` listeleri |
| 10 Hıza göre TTT | Yok (Ö3) | — |

### 5.3 Ölçümler (hazır örnek `lena-x2-handover-measures`, `default` derleme profili)
| Koşu | Simülasyon | Duvar saati |
|---|---|---|
| 2 eNB, 1 UE, 20 m/s | 75 s | 1.95 s ve 2.03 s (iki koşu) |
| 2 eNB, 1 UE, 5 m/s | 300 s | 7.34 s |

≈ 37–41 × gerçek zaman; simülasyon süresiyle doğrusal. Örnek eNB sayısını komut satırından almıyor (yalnız `simTime`, `speed`, `enbTxPowerDbm`); 7 hücre için kendi senaryo programımız gerekiyor (§7, P1).

**Handover zamanlaması** (aynı örnek, ideal RRC, X2 gecikmesi 0; `NS_LOG` zaman damgalarından):
- Kaynakta `HANDOVER_PREPARATION → HANDOVER_LEAVING`: 38.360001000 → 38.360001161 s (≈ 0.2 µs; hazırlık neredeyse anlık).
- UE `CONNECTED_HANDOVER` → `CONNECTED_NORMALLY`: 38.360001161 → 38.364214285 s ≈ **4.2 ms** (kesinti).
- Karşılaştırma: testbed'de ölçüm raporundan handover'ın bitişine **63 ms** (Deney 11). ns-3'te varsayılanlar: `UseIdealRrc = true`, `X2LinkDelay = 0`, `S1uLinkDelay = 0` (`lte-helper.cc:149`, `no-backhaul-epc-helper.cc:272`, `point-to-point-epc-helper.cc:66`). Eşdeğerlik için gerçek RRC ve X2 gecikmesi ayarlanmalı (§6).

### 5.4 P6 açıklaması: girişim ve yük (2026-11-19)
- **Sorun:** surrogate ve broker SINR'ı hesaplarken bütün komşu hücrelerin bütün kaynaklarda sürekli yayında olduğunu varsayıyor (tam yük; `handover/channel.py` `state()`: payda = diğer hücrelerin RSRP toplamı + gürültü). ns-3'te bir komşu, bir kaynak bloğunda (RB) ancak orada veri zamanladığında girişim yapar; tek UE'li ağda komşular büyük ölçüde boştur. Bu fark giderilmezse ns-3'te SINR daha yüksek, kopma daha seyrek çıkar ve platform farkı model farkından gelir. D1'de ana senaryo **tam yük** seçildi; P6'nın sorusu "ns-3'te tam yükü nasıl sağlarız".
- **Koddan bulgu:** eNB kontrol kanalını her alt çerçevede **bütün bantta** yayınlıyor (`SendControlChannels`, alt kanallar tüm RB'lere ayarlanıyor: `src/lte/model/lte-enb-phy.cc:758–775`); veri yalnız zamanlanan RB'lerde (`m_dlDataRbMap`, `:657–681`). RLF tespitinin kullandığı SINR kontrol kanalınınki (`m_ctrlSinrForRlf`, `lte-ue-phy.cc:534, 605, 721`). Yani **RLF tespiti ns-3'te zaten tam yük girişimini görüyor.**
- **Sonuç ve öneri:** fitness'taki throughput kaybını ns-3'ün gerçek veri throughput'undan değil, aynı (kontrol kanalı / geniş bant) SINR'dan ve surrogate'la aynı Shannon formülüyle hesaplarsak sahte trafiğe gerek kalmaz; üç ortam aynı tanımı kullanır. Kalan fark: kontrol bölgesi alt çerçevenin yalnız ilk 1–3 OFDM sembolü; geniş bant SINR'ın tam yük SINR'ına eşdeğer olduğu bir koşuda doğrulanmalı. `ReportCurrentCellRsrpSinr` izinin hangi SINR'ı verdiği koşuyla kontrol edilecek (kod okumasına göre büyük olasılıkla kontrol kanalı SINR'ı; doğrulanmadı).
- **Kısmi yük (Faz 2 faktörü):** ns-3'te gerçek trafikle (komşu hücrelere tam tamponlu UE'ler) ya da surrogate'ta yük oranıyla ölçeklenmiş girişimle; o zaman iki tarafta da aynı tanım seçilir.

## 6. Eşdeğerlik tablosu (taslak, K6)
| Konu | Surrogate (`handover/config.py`) | srsRAN testbed | ns-3.49 LTE | Eşitlenebilir mi? |
|---|---|---|---|---|
| Yol kaybı | TR 36.814 UMa, 128.1 + 37.6 log10(d_km) | Broker aynı modeli kullanıyor | `LogDistance` ile birebir | ✅ |
| Gölgeleme | σ = 8 dB, 50 m, site başına bağımsız AR(1), yol boyunca | Aynı (broker) | Hazır değil (3GPP 38.901 modelleri farklı) | ⚠️ özel kayıp modeli gerekir (P3) |
| Hızlı sönümleme | Yok (A17) | Yok (ZMQ) | İz tabanlı, sabit hızlar | ⚠️ A17 kararıyla birlikte |
| Girişim / yük | Diğer hücreler tam güçte (D1: ana senaryo tam yük) | Model SINR'ı tam yük; gerçek srsUE boş komşu görür | Kontrol kanalı her alt çerçevede tüm bantta → RLF SINR'ı tam yük; veri yalnız zamanlanan RB'lerde (kod) | ✅ throughput kaybı aynı SINR'dan hesaplanırsa (§5.4) |
| Bant | 20 MHz (throughput), RE başına gürültü | 100 PRB | Ayarlanabilir | ✅ |
| Ölçüm periyodu | 200 ms | srsUE varsayılanı 200 ms | 200 ms | ✅ |
| L1 / L3 | L3 k = 4 | `rr.conf` k = 4 | L1 200 ms ortalama, L3 k = 4 | ✅ (L1 farkı küçük) |
| Ölçüm hatası | Yok | srsUE'nin gerçek kestirimi | Yok | ⚠️ A17 / Tc ile |
| A3 koşulu | Mn − Ms > off + hys | Standart (srsUE) | Standart; ofset ve hys ayrı | ✅ |
| TTT sayımı / sıfırlama | UE modelinde, ayar değişince sıfır | srsUE, sıfırlanıyor | UE'de, yeniden yapılandırmada sıfırlanıyor | ✅ |
| Çalışma sırasında ayar | Var | UDP yaması | eNB tetiği gerekir | ⚠️ P2 |
| HO türü / süreler | Hazırlık 63 ms (ölçülen), kesinti 50 ms (varsayım) | S1, rapor → bitiş 63 ms | X2; ideal RRC'de hazırlık ≈ 0, kesinti ≈ 4 ms | ⚠️ gerçek RRC + X2 gecikmesiyle yaklaştırılır |
| RLF tespiti | −8 / −6 dB, D11 | srsUE: SNR 3 dB | Kontrol SINR'ı, ayarlanabilir | ✅ ns-3 ↔ surrogate; testbed'de model kopması sayılır (D11) |
| RLF sonrası | Karar 4: devam (henüz kodda değil) | Yeniden kurulum | Boşta mod, baştan bağlanma | ⚠️ süre platforma göre ölçülür |
| HOF | HO anında hedef SINR < Q_out | Yığında yeniden kurulum | 4 başarısızlık türü + izler | ⚠️ tanım eşitlenmeli (akademik Q1) |
| Hıza göre TTT | `SpeedScaledTTT` (ideal hız) | srsUE'de yok | Yok | D12 (ertelendi) |
| Hareket | Tohumdan iz | Broker aynı izi kullanıyor | Waypoint / ns-2 iz dosyası | ✅ |

## 7. Uygulama planı (onaylı, 2026-11-19; kod henüz yazılmadı)
**Ad değişikliği (2026-12-02):** akademik depodaki ekip paketleri P1–P6 olduğu için bu adımlar bundan sonra **N0–N7** diye anılır (aşağıdaki tabloda P0 = N0, …, P7 = N7). **Bant genişliği:** 50 PRB (D13).
Kullanıcının isteği: yapılacak bir iş varsa önce planlanır, onaydan sonra uygulanır.

| # | İş | Neden | Yapılacak | Büyüklük (tahmin) | Bağımlılık |
|---|---|---|---|---|---|
| P0 | **ns-3 kodumuzun yeri** | srsRAN yamasıyla aynı düzen | Bu depoda `ns3/` klasörü: senaryo programları ve (gerekirse) ns-3'e yama dosyası (`patches/ns3-*.patch`); `~/ns-3/` yalnız ns-3.49 + bizim yama; programlar `~/ns-3/scratch/` ya da `contrib/` altına bağlanır | küçük | — |
| P1 | **Senaryo programı** (2 → 7 hücre, tek UE, A3 algoritması, ayar komut satırından, izler CSV'ye) | 7 hücrede hız ölçümü, ortak çekirdek senaryonun ns-3 tarafı, 256 ayar taraması | Mevcut örnekten türetilmiş tek bir C++ programı; çıktı: bölüm başına HO, RLF, HOF, ping-pong, ölçüm izi | orta | P0; senaryo ayrıntısı D1 |
| P2 | **Çalışma sırasında A3 / TTT** | Eş ağırlık: öğrenen politikalar ns-3'te de koşacak | eNB'de reportConfig'i değiştirip bağlı UE'lere `ScheduleRrcConnectionReconfiguration` çağıran küçük ekleme (özel handover algoritması ya da `LteEnbRrc` yöntemi); önce en küçük kanıt: bölümün ortasında TTT'yi değiştir, UE logunda sıfırlamayı gör | küçük–orta | P1 |
| P3 | **Kanal eşdeğerliği** | Platform farkı model farkından gelmesin | Seçenek a: surrogate'ın bölüm başına ürettiği (tohum → site başına gölgeleme alanı) değerleri dosyadan okuyan özel kayıp modeli → **aynı tohumda birebir aynı büyük ölçekli kanal** (önerilen); b: 38.901 modelleri (farklı model, ayrı raporlanır) | orta | P1, D1 |
| P4 | **Python köprüsü** | Öğrenen politikanın ns-3'te koşması (Faz 4 / N) | Sabit ayar taraması köprü istemez (komut satırı + CSV). Köprü yalnız öğrenen politikalar için; seçenekler: ns3-ai (3.49 uyumu denenmeli), ns3-gym (resmî olarak 3.36), kendi ZMQ köprümüz (testbed'deki desen) | orta | P2; acil değil |
| P5 | **Hız için `optimized` derleme** | Tarama bütçesi | `~/ns-3`'te ayrı derleme dizini, `--build-profile=optimized` | küçük (yalnız derleme) | — |
| P6 | **Tam yükün ns-3'te sağlanması** | D1: ana senaryo tam yük | Throughput kaybını kontrol kanalı SINR'ından aynı Shannon formülüyle hesaplamak (§5.4); bunu bir koşuyla doğrulamak. Kısmi yük Faz 2'de | küçük | P1 |
| P7 | **RRC modeli ve X2 gecikmesi** | Testbed'in 63 ms'lik handover süresine yaklaşmak | Gerçek RRC (`UseIdealRrc = false`), `X2LinkDelay` ayarı; süreyi ölçüp eşdeğerlik tablosuna yaz | küçük | P1 |

**Önerilen sıra:** P0 → P5 → P1 (2 hücre, surrogate'ın `legacy` senaryosuyla aynı geometri) → ilk karşılaştırma: aynı sabit ayarlarda ns-3 ve surrogate HO sayıları → P7 → P2 → P3 → (D1 sonrası) 7 hücre → P6 → P4.
**İlk kabul ölçütü (öneri):** P1'in 2 hücreli sürümünde, 4 sabit ayarda (0 dB / 0 ms, 3 dB / 320 ms, 8 dB / 0 ms, 3 dB / 640 ms), surrogate ile ns-3'ün ayar sıralaması aynı ve HO / bölüm farkı açıklanabilir. Kanal henüz birebir değilse (P3 öncesi) bu yalnız "yön" testi sayılır.

> **2026-12-24:** D14 ile ns-3 ana ortam oluyor (koşullu). Sıra değişti: önce hız testi (N5 + N0 + N1'in ilk hâli).

## 8. Deney 17'nin ns-3'te tekrarı (N-D17; Umut'un şartı, 2026-12-02)
**Neden:** Deney 17 kendi modelimizde (surrogate) yapıldı; hızlı sönümleme ve frekans ortalaması (N_f ≈ 5) bizim varsayımımız. Sonuç ns-3'te tekrarlanmadan sözleşmede kesin gerekçe olarak kullanılmaz. Ek değeri: ns-3 sönümlemeyi kaynak bloğu başına (frekans seçici) modellediği ve L1'i her alt çerçevede (1 ms) örneklediği için **N_f varsayımımızı ve 10 ms'lik örneklemenin etkisini doğrudan sınar.**

**Aynı soru:** ölçüme giren dalgalanma (hızlı sönümleme + ölçüm hatası) TTT'yi işe yarar kılıyor mu; en iyi ayar hıza göre değişiyor mu?

**Gerekenler (ns-3 tarafı):**
| İş | Not | Bağımlılık |
|---|---|---|
| Senaryo programı (N1) 4 hücre, L rota, sabit hızlar 2 / 11 / 27 m/s | Deney 17'nin geometrisi; ilk sürüm 2 hücre yerine doğrudan bu olabilir | N0, N5 |
| Sabit (A3, TTT) ayarlarla bölüm koşma | Çalışma sırasında ayar değiştirme (N2) **gerekmez** | — |
| Ölçüm hatası σ = 1.216 dB (L3 girişinde) | ns-3'te ölçüm hatası modeli yok (§5.2 soru 6) → UE RRC'de L3 filtreden önce ekleme | Kod; küçük |
| Hızlı sönümleme, hıza uygun iz | `TraceFadingLossModel`; hazır izler 3 ve 60 km/h (EPA / ETU / EVA). 2 / 11 / 27 m/s için iz üretimi MATLAB betiği istiyor (Octave denenmedi) ya da en yakın hazır izlerle başlanır (3 km/h ≈ yaya; 60 km/h ≈ 17 m/s) | İz üretimi |
| Gölgeleme 36.1 m ilintili (J1) | Hazır değil; N3'teki kayıp modeli (surrogate'ın alanını dosyadan okumak) burada da kullanılabilir. İlk aşamada gölgelemesiz ya da ns-3'ün kendi modeliyle, fark kaydedilerek | N3 (isteğe bağlı) |
| Çıktı | Bölüm başına HO, ping-pong, RLF (ns-3 izlerinden); aynı yorum kuralı | — |

**Kabul:** surrogate ve ns-3'te "TTT faydası"nın yönü ve hızlara göre en iyi TTT'nin deseni aynı mı? Tutmazsa fark (N_f, örnekleme, sönümleme modeli) incelenir ve sözleşmede ns-3'ün sonucu esas alınır.

**Sıra:** N0 → N5 → N1 (4 hücreli L rota sürümü) → N-D17. Planlama bitince diğer modele verilecek görevler arasına eklenir (ölçüm hatası eklemesi ns-3 kodunda küçük bir değişiklik).

## 9. ns-3'e yapılacak ekler ve düzeltmeler: tek liste (2026-12-24)
Umut'un isteğiyle bütün kararlar, akademik iletilenler ve bugünkü kod okuması birlikte tarandı. Bu liste §7 ve §8'deki dağınık işlerin yerine esas alınır. **Durum:** 🗣 onay bekliyor; uygulama deney sözleşmesinden sonra.

### 9.1 `ns3/ho-speed.cc`'de hazır olanlar
7 / 2 hücre ve ISD 500 m, 50 PRB, 2.6 GHz, 36.814 yol kaybı, rastgele kırık çizgi rota, D11 kopma ayarları (−8 / −6 dB, T310 1 s, N310 = N311 = 1), gerçek RRC, L3 k = 4 ve 200 ms L1 (ns-3 varsayılanı), HO / HOF / RLF sayaçları, hızlı derleme.

### 9.2 Düzeltmeler (yanlış ya da kararla uyuşmayan)
| # | Sorun | Dayanak | Düzeltme |
|---|---|---|---|
| F1 | A3 payı **histerezis** olarak veriliyor, ofset 0. srsRAN yaması payı **ofset** olarak yazıyor. Giriş koşulu ve TTT iptali aynı; **çıkış koşulu farklı** (ns-3: Mn + H < Mp, srsRAN: Mn < Mp + H). Ayrıca −1 dB (J4) histerezisle verilemez | `a3-rsrp-handover-algorithm.cc:49–95`; `lte-ue-rrc.cc` EVENT_A3 bloğu; yama satır 146 | Kendi handover algoritmamız: `a3Offset` = pay, `hysteresis` = 0 |
| F2 | **Hazır sönümleme J3'e uymuyor:** iz bütün sinyale uygulanıyor, yani SINR'a ve ondan hesaplanan R / R_best'e de giriyor (J3'ün yasakladığı çift sayım). RLF'ye de giriyor; J3 bunu **açık bırakmış** (sözleşme kararı); hız sabit (3 / 60 km/h); her 0.5 s'de izin rastgele başka yerine atlıyor | `trace-fading-loss-model.cc` `DoCalcRxPowerSpectralDensity`; J3 | Sönümlemeyi UE'nin ölçüm yoluna, hücre başına bağımsız ve hıza bağlı eklemek. Model seçimi §9.6 madde 4 |
| F4 | **Kopma tespiti D11 / TR 36.839'dan farklı.** ns-3: art arda 20 çerçevenin (10 ms) **her biri** Q_out altında olmalı, tek iyi çerçeve sayacı sıfırlıyor. TR: 200 ms'lik kayan pencerenin **ortalaması** < Q_out | `lte-ue-phy.cc:1564` `RlfDetection`; TR 36.839 §5.2.1.2–5.2.1.3 | Kayan pencere ortalaması (Q_in için 100 ms); ns-3 yaması |
| F3 | Rapor aralığı ns-3'te 1024 ms, srsRAN'da 120 ms (`rr0.conf`). HO hazırlığı başarısız olursa yeniden deneme hızını etkiler | aynı dosya; `configs/srsran/rr0.conf` | Aynı değere getirmek (120 ms) |

### 9.3 Ekler
| # | İş | Karar | Eski adı |
|---|---|---|---|
| E1 | Çalışırken A3 / TTT değiştirme (eNB'den yeniden yapılandırma; UE'de TTT sıfırlanması kanıtlanır) | D2, D10 | N2 |
| E2 | Ölçüm hatası σ = 1.216 dB (faktör 0 / 1.216 / 2), L3'ten önce, hücre ve 200 ms örnek başına bağımsız | J2 | N-D17 |
| E3 | Gölgeleme: σ 8 dB, ilinti 36.1 m, siteler arası 0.5; **ortak bölüm dosyasından** (rota, hız, site, gölgeleme; srsRAN ile aynı) | D1, J1 | N3 |
| E4 | **Düzenli ölçüm raporu.** Yalnız A3 raporu varken eNB, UE'nin RSRP / RSRQ'sunu ancak handover anında öğreniyor; D5 gözlemi düzenli rapor istiyor. ns-3 periyodik rapor türünü **desteklemiyor** (`lte-ue-rrc.cc:1826, 1929–1931`: yalnız olay). Öneri: eşiği çok düşük bir **A4 olayı** (komşu eşikten iyi) hep sağlanır ve rapor aralığıyla sürekli tekrarlanır; hazır `A2A4RsrqHandoverAlgorithm` de benzerini kullanıyor. Denenmedi. **Önceki planda yoktu.** `A2A4RsrqHandoverAlgorithm` bunu eşik 0 ile yapıyor (kodda doğrulandı). srsENB'de periyodik rapor da aramada bulunamadı; aynı A4 yolu orada da denenecek | D5 | yeni |
| E5 | Fitness: kontrol kanalı SINR'ından kırpılmış Shannon ile R ve R_best; kapsama yok sayacı | fitness, N6 | N6 |
| E6 | HOF ve ping-pong muhasebesi, CSV izleri; **HOF'u kendi kodumuz TR 36.839 Tanım 3'e göre sayar** (HO komutu geldiğinde T310 çalışıyor; ya da yürütme sonunda hedef SINR < −8 dB). ns-3 birinci durumda T310'u sessizce sıfırlıyor ve hata saymıyor (`lte-ue-rrc.cc` `DoRecvRrcConnectionReconfiguration`), yani dört iz yetmez; izler ek olarak kaydedilir | D11, Karar 6 | N1 |
| E7 | RLF sonrası: ns-3 yeniden kurulum yapmıyor, baştan bağlanıyor. Süre ölçülür, fark raporlanır | Karar 4, 7 | N1 |
| E8 | HO süresi: gerçek RRC var; X2 gecikmesi testbed'in 63 ms'ine göre ayarlanıp ölçülür | N-d | N7 |
| E9 | Python köprüsü (PPO); öneri: kendi ZMQ köprümüz | D9, D14 | N4 |
| E10 | MSE | **D12 açık** | N-f |

### 9.4 Sonra (Faz 2 / 5)
Kısmi yük, düzensiz yerleşim (D1 madde 11), L3 k ve ölçüm bant genişliği faktörleri (Deney 17), 5G NR (isteğe bağlı).

### 9.5 Önerilen sıra
*(İkinci kontrolle düzeltildi: E5 öne alındı, F4 eklendi.)* F1 + F3 + F4 → E6 + E5 → E3 → E2 + F2 → **N-D17** → E7 + E8 → E1 → E4 → E9 → hız yeniden ölçülür. E10, N-D17'den sonra.
**Neden E5 öne geldi:** N-D17'nin yorum kuralı "TTT faydası"na bakıyor; bunun için bir amaç fonksiyonu gerekiyor ve eski v6 ödülü artık kullanılmıyor.
**Neden N-D17 bu noktada:** çalışırken ayar değişikliği ve köprü istemiyor; TTT'nin işe yarayıp yaramadığını büyük işlerden önce gösterir.

**Deney 19'a etkisi:** hız sonucu geçerli (F1 ve F3 hızı değiştirmez; F2 sönümlemeyi ölçüm yoluna taşıyacağı için yük değişebilir, yeniden ölçülecek). O koşulardan ayar sonucu zaten çıkarılmıyor.

### 9.6 İkinci kontrol: akademik depoyla karşılaştırma (2026-12-24)
Okunanlar (akademik depo, yalnız okuma): `sentez/ns3_calismalari.md`, `sentez/tasarim_parametreleri.md`, `makale_notlari/02`, `04`, `05`, `01` ve `03`'ün ilgili kısımları, iletilecekler A–K, ilgili eser notları; TR 36.839'un kendi metni (Tablo 5.2.4.1, §5.2.1, §5.6).

1. **HOF ve kopma tespiti** ns-3'ün hazır hâliyle TR 36.839'a uymuyor → F4 ve E6 (yukarıda). `2026-12-02_kararlar` §1.3'teki "ns-3: dört iz → HOF" eşlemesi eksik; sözleşmede düzeltilecek.
2. **MSE (E10, D12):**
 - Kodlanan 101 öğrenmeli handover çalışmasının hiçbiri 3GPP MSE'yi baseline almıyor (`rq2_sentez.md` §2). nie2015'te kazancın çoğu standart MSE'den geliyor (Şekil 8, ≈).
 - TR 36.839 §5.6.1: yalnız makro hücreli düzende sayım hızı iyi ayırıyor; küçük hücrelerle bozuluyor. Bizim 7 hücre makro düzeni.
 - **Ölçüm (`ho-speed-opt`, 7 hücre, 3 dB / 320 ms, 180 s, 20 tohum; gölgeleme ve sönümleme yok):** HO / bölüm 1.5 m/s: 0–1 (ort. 0.2); 11 m/s: 2–6 (3.85); 26 m/s: 7–14 (9.75). Sınıflar 180 s'lik toplamda örtüşmüyor. Sınır: standart pencere 30–120 s, orada sayılar daha küçük; gölgeleme sayıyı değiştirir. TR'nin eşikleri (120 s'de 7 / 13) 3 sektörlü düzen için; bizde eşik ayarlanmalı.
 - **N-D17'ye bağlı:** MSE yalnız TTT'yi çarpar. En iyi TTT 0 çıkarsa (Deney 17 ön gözlemi) ayarlı MSE, ayarlı sabitle aynı olur. srsUE'de MSE yok; yalnız ns-3'te koşar.
3. **HO süresi (E8):** TR 36.839: hazırlık 50 + yürütme 40 ms. Testbed: rapor → bitiş 63 ms. Öneri: ana değer testbed ölçümü, 90 ms duyarlılık koşusu.
4. **Sönümleme modeli (F2):** aynı Clarke modelini ns-3'e koymak N-D17'yi bağımsız bir sınama olmaktan çıkarır (§8 tam da N_f varsayımını sınamak istiyor). Öneri: ns-3'ün hazır, frekans seçici izini (ETU / EVA) **yalnız ölçüm yolunda**, UE'nin aldığı yola göre ilerleterek kullanmak; Doppler hıza kendiliğinden bağlanır, MATLAB gerekmez. Denenmedi. TR "TU ya da ITU" diyor; ETU'nun TU'ya denkliği doğrulanmadı.
5. **Ölçüm bant genişliği:** ns-3 RSRP'yi 50 PRB'nin hepsinde ortalıyor (`ReceivePss`); legg2010 7 PRB, TR'nin bir tablosu 6 RB. Dar bant dalgalanmayı artırır. Deney 17 kural 3 gereği faktör; ayarlanabilir olmalı.
6. **Ölçüm hatası (E2)** yalnız ölçüm yoluna; TR kalibrasyonda RLF ve HOF kararına hata eklemiyor. Doğrulandı.
7. **L3 k:** legg2010: k = 4'te HO sıklığı TTT'ye az duyarlı, k = 0'da çok duyarlı. Deney 17 ile aynı yönde bağımsız bir işaret; k faktörü önemli.
8. **RLF sonrası (E7):** karşılaştırma değerleri: legg 100 / 200 ms, voigt 200 ms, khan 0.35 s; TS 36.133 sınırı bilinen hücrede ≈ 160 ms + T_SI.
9. **Düzenli rapor (E4):** lacava ve busacca 100 ms'lik periyodik L3 raporu kullanıyor; ns-3'te en yakın seçenekler 120 / 240 ms.
10. **Köprü (E9):** literatürde en sık ns3-gym (8 eser); resmî listesi ns-3.36'da kalıyor (§3). Kendi köprümüzün gerekçesi bu.
11. **K maddelerinin ns-3'e etkisi:** ham sayıların kaydı (K3), eğitim / doğrulama / değerlendirme için ayrı tohum (K7), hız, sönümleme ve hata düzeyi parametre (K4), ızgara kenara dayanırsa genişletme (K2; F1 sonrası ofset −15…+15 dB mümkün), aynı kararlılık kuralları (K1).
12. **Sıra uyarısı:** akademik yol haritası §3c "RQ3 kodlaması ns-3 kodundan önce gelmeli" diyor; dosyası yok, yapılmamış görünüyor. Düzeltmeler (F1–F4) ona bağlı değil; senaryo faktörleri bağlı.
