# Gerçek yığın ve canlı ağ kullanan çalışmalar (RQ4; yol haritası 3.1, 3.3)

*2026-11-19. Görev O (devir 3 §10). Kapsam: çekirdek ve aday tablosunda gerçek protokol yığını, ticari / canlı ağ ya da gerçek RIC kullanan çalışmalar + Görev G'de işaretlenenler + SB1 yeniden elemesinde (`aramalar/sb1_oran_yeniden_eleme_2026-11.tsv`) bulunan bir ilgili kayıt. **Yenilik cümlesi yazılmadı** (görev kuralı).*

**Okuma düzeyi:** çekirdek = tam not (`dogrudan_analiz.csv`); aday = tam metinden hafif kodlama (`rq2_kodlama_aday.csv`); "özet" = yalnız özetten / başlıktan (doğrulanmadı).

| Çalışma | Okuma | Platform | Ayarlanan / kontrol edilen | Öğrenme | Kapalı döngü | Kıyas biçimi | Konum |
|---|---|---|---|---|---|---|---|
| H2096 elmahdy2021novel | aday | canlı ticari 4G (Nokia, Mısır) | hücre başına A3 offset (iç ve frekanslar arası) | denetimli (Random Forest, doğruluk %86) | hayır: tek seferlik öneri, sahada uygulanıyor | önce / sonra; HOSR ≈ +%0.3; kontrol grubu ve istatistik yok | Böl. III, VIII; Tablo IV, VI; Şekil 6 |
| H289 yang2022graphho | aday | canlı operatör ağı, 2100 hücre (Huawei) | hücre çifti CIO | GCN ödül modeli + bandit tarzı keşif + MADS | evet: günlük güncelleme, ağa otomatik yükleme | önce / sonra; PRB kullanımı, indirme hızı; HO başarısızlığı raporlanmıyor | Böl. IV-C; Şekil 5 |
| H1101 joseph2020big | aday (ölçüt dışı) | ticari LTE (Elisa, Finlandiya) | hücre çifti CIO | yok: veri güdümlü kural | yarı: kural sonucu ağa yükleniyor, KPI günlük izleniyor | önce / sonra; RLF %40'a kadar düşüş; erken / geç ve ping-pong ödünleşimi | Böl. IV; Şekil 4–8 |
| H1600 chuai2019collaborative | aday | canlı saha testi, 1755 hücre, 14 gün (Huawei) | güç kontrolü ve çizelgeleme parametreleri (HO değil); veri kümesinde A2 eşiği | işbirlikçi öğrenme | sahada evet (HO dışı) | simülatörde vekil; sahada önce / sonra | Özet; Böl. V; Tablo II |
| H2411 saha2025machine | aday | operatör verisi (≈5 ay, ≈2 milyon örnek; Nokia) | komşuluk başına CIO, TTT | denetimli sinir ağı | hayır: değerlendirme modelle tahmin (canlı uygulama yok) | sahadaki kural tabanlı MRO ile; vekil | Böl. III-F; Böl. IV |
| akdogan2026flexho | çekirdek | OAI uçtan uca testbed (2 gNB) + Open5GS + FlexRIC | HO yapılacak UE kümesi (E2 HO komutu) | federe LSTM yük tahmini | evet (RIC) | eski A2, histerezisli A3, merkezi ML | not dosyası |
| liu2024practice | çekirdek | ticari 5G RAN (H3C, laboratuvar) + Near-RT platform | HO hedef hücresi (A3 parametresi değil) | GNN + RL | evet (E2 CONTROL) | en yüksek RSRP; 20 deneme | Şekil 4; not dosyası |
| lacava2024programmable | çekirdek | ns-O-RAN: gerçek RIC / E2 yazılımı, RAN simülasyonu | UE başına hedef hücre | çevrimdışı RL (REM) | evet (xApp) | RRM, SON1, SON2, CMAB | not dosyası |
| dzaferagic2025ml | çekirdek | OpenIreland ticari O-RAN testbed (gerçek RU / DU / CU, RIC) | yok (kaynak kiralama tahmini) | LSTM | tahmin | uzun süreli satın alma | not dosyası |
| colin2018parallel | çekirdek | gerçek operatör verisi + vekil model | A2 olay eşiği | bağlamsal haydut (Thompson) | hayır (çevrimdışı) | OFUL, mevcut manuel strateji | Böl. VI-B |
| H1088 | özet | O-RAN near-RT RIC (platform belirsiz) | hedef hücre | LSTM | belirsiz | ölçüme dayalı HO | özet |
| H1731 | özet | O-RAN RIC uygulaması (platform belirsiz) | mobilite yönetimi | ML | belirsiz | geleneksel HO | özet |
| XP090 | özet | O-RAN OSC near-RT RIC xApp + OMNeT++ | HO kararı | DL | evet (xApp; RAN simülasyon) | 3GPP | özet |
| H2106 | özet | ns-3 / 5G-LENA + OAI sinyalleşme değerlendirmesi | HO doğrulama (dijital ikiz) | üretici model | belirsiz | — | özet |
| H488 | özet | programlanabilir 6G RAN; O-RAN xApp'e taşınabilirlik | HO tetikleme (karıştırma altında) | RL | belirsiz | statik olay tetikleme | özet |
| R07 | özet | canlı ağ ölçümleri | frekanslar arası HO hedef hücresi | ML | belirsiz | geleneksel prosedür (örtük) | özet |
| DRLCQ (Singh ve ark., GLOBECOM 2025; 10.1109/GLOBECOM59602.2025.11432639; SB1 yeniden eleme) | tam metin (2026-11-19) | sayısal sonuçlar ns-3 benzetiminden; ayrıca "live O-RAN lab testbed" (gerçek gNB'ler, Near-RT RIC, yazılım tanımlı UE hareketlilik emülatörü); yığın / üretici adı verilmiyor | CIO (artır / azalt / koru), 100 ms'de bir E2 kontrolü | DQN (ns-3 izleriyle çevrimdışı eğitim) | evet (xApp; laboratuvarda) | statik [2] ve sezgisel [3] CIO; ns-3'te std ile (koşu sayısı ve test yok); **laboratuvarda sayı raporlanmıyor** (yalnız ölçütler listeleniyor) | Böl. II-E, II-H; Böl. III-A, III-C; Şekil 2–4 |

## Soru: gerçek bir protokol yığınında öğrenmeyle A3 offset / TTT / histerezis ayarlayan çalışma bulundu mu?
- **RL ile, gerçek yığında, A3 offset / TTT / histerezis ayarlayan çalışma: bu kapsamda bulunmadı.** Kapsam: çekirdek (54), aday tablosu (94), G1 aday taraması (Görev G özetleri) ve SB1 kayıtlarının anahtar kelimeli yeniden elemesi (362 kayıt; `aramalar/arama_kaydi.md`, 2026-11-19 bölümü). Bu bir "literatürde yok" iddiası değildir.
- **En yakın çalışmalar (her biri bir koşulu karşılamıyor):**
 - H2096 (elmahdy2021novel): canlı ticari 4G'de **A3 offset**, ama öğrenici denetimli (RL değil) ve tek seferlik.
 - H289 (yang2022graphho): canlı ağda öğrenmeyle kapalı döngü, ama ayarlanan **CIO** (A3 / TTT değil).
 - DRLCQ: **DRL ile CIO**, O-RAN xApp. Tam metin (2026-11-19): xApp gerçek gNB'li bir laboratuvar testbed'ine entegre edilmiş, ama sayısal sonuçlar ns-3 benzetiminden; laboratuvarda sayı raporlanmıyor (Böl. II-H). Ayarlanan CIO (A3 / TTT / Hys değil).
 - H1101: ticari ağda CIO, ama **kural tabanlı**.
 - akdogan2026flexho, liu2024practice: gerçek yığın (OAI, ticari 5G RAN), ama **doğrudan HO kararı** (A3 parametresi değil).
- Durma noktası 2 (devir 3 §10) tetiklenmedi: koşulların üçünü birden (RL + gerçek yığın + A3 / TTT / Hys) karşılayan kayıt yok. DRLCQ tam metni 2026-11-19'da okundu: RL ve laboratuvar entegrasyonu var, ama parametre CIO ve gerçek yığında nicel değerlendirme yok.
