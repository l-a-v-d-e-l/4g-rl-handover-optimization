# ns-3 kullanan çalışmalar (yol haritası 3.4c)

*2026-11-19. Görev N (devir 3 §10). Amaç: danışmanın istediği ns-3 platformu için literatürde ne kullanıldığını görmek (ana proje kararı değil; araştırma notu).*

## Kapsam ve yöntem
- **Kaynaklar:** çekirdekte `sentez/dogrudan_analiz.csv` → `platform` alanında ns-3 geçen 12 eser (tam not; alanlar o tablodan); aday tablosunda (`rq2_kodlama_aday.csv` → `aciklama`) ns-3 geçen ölçüte uyan 13 eser + ölçüt dışı 3 eser. Adaylar için PDF tam metninde düzenli ifade taraması (ns-3 sürümü, modül, ns3-gym / ns3-ai, HO algoritması, kod bağlantısı, kanal, hücre / UE / hız) ve eşleşen pasajların okunması.
- **Düzeltme:** sundararaju2024advanced (H1107) aday tablosunda "ns-3" diye kodlanmıştı; tam metin "System is simulated in Python" diyor (Böl. IV-A). Kapsamdan çıkarıldı, aday satırı düzeltildi.
- **"bulunamadı"** = bu taramada metinde görülmedi; görüntü olarak gömülü tablo ya da farklı ifade kaçmış olabilir.
- **Kural:** ns-3'ün kendi özellikleri hakkında (ör. LTE modülünde MSE ya da RLF modeli olup olmadığı) makalelerde yazmayan hiçbir şey yazılmadı; bunlar "ns-3 belgelerinden kontrol edilmeli" diye işaretlendi.

## A. Çekirdek (tam not; `dogrudan_analiz.csv`)

| Çalışma | ns-3 / modül | Hücre / UE | Hız | Kanal | Ayarlanan / HO | RL bağlantısı | Kod |
|---|---|---|---|---|---|---|---|
| karmakar2023mobility | ns-3.33 + 5G NR (mmWave) modülü | 50 gNB, hücre başına 10 UE | 50–350 km/h (varsayılan 200) | MmWave3gppPropagationLossModel; log-normal; sönümleme belirsiz | hedef hücre (SARSA), TTT 16 değer, Hys 0–30 dB | belirtilmiyor (notta yok) | hayır |
| yue2026handover | ns-3.38 (hareketlilik / kayıt) + Python denetleyici | 25 BS (5×5), 10 UE | 1, 3, 6 m/s | analitik yol kaybı + gölgeleme; hızlı sönümleme yok (açıkça) | TTT × HOM (63 eylem) | kayıt dosyaları (CSV) üzerinden, çevrimdışı | GitHub (URL verilmemiş) |
| alsuhli2021mobility | ns-3 LTE (tam yığın) + SUMO | sentetik 3 hücre / 41 UE; gerçekçi 6 eNB / 40 UE | 3 m/s; 0–3 m/s + SUMO araç | COST-Hata; sönümleme belirtilmiyor | hücre çifti CIO; A3 Hys 3 dB, TTT 40 ms | ns3-gym | evet ([12]) |
| salvatori2026dual | ns-3 LTE | 8 hücre; 30 hücre / 300 UE | verilmiyor | belirtilmiyor | kenar başına CIO | ns-3-gym (Gymnasium), SB3 | evet |
| edvardsen2022forlorn (G6) | ns-3 LTE | 3 eNB / 12 UE | durağan ya da 14 m/s | ns-3 varsayılanları | eNB iletim gücü (HO değil) | kendi araç takımı (FORLORN; ns3-gym'den farklı IPC) | bağlantı var, depo kontrol edilmedi |
| cai2020parameter | NS-3 | 3 eNB / 50 UE | 60–450 km/h | Friis; sönümleme yok | A2A4 eşik + offset; A3 TTT × Hys | belirtilmiyor | hayır |
| gannapathy2023adaptive (G2) | ns-3 mmWave / EN-DC | LTE makro + mmWave gNB (sayı yok) | 20; 30 / 70 / 110 km/h | 3GPP istatistiksel kanal, sönümleme, Doppler | TTT ve HOM (bulanık; öğrenme yok) | — | hayır |
| nguyen2020geometry (G4) | ns-3 (analitik modelin doğrulaması) | 2 / 4 / 10 küçük hücre | 5, 10, 20 km/h | Rayleigh + log-normal | offset × TTT taraması | — | hayır |
| lacava2024programmable | ns-O-RAN (ns-3 EN-DC mmWave + O-RAN RIC) | 1 eNB + 7 gNB; 42–126 UE | 2–4 m/s | 3GPP UMa | UE başına hedef hücre (doğrudan karar) | xApp (E2) | ns-O-RAN açık |
| vilhena2024enhancing | ns-O-RAN (ns-3 LTE / NR) | 7 site; 50–100 UE | verilmiyor | ns-3 3GPP kanal | hedef eNB (doğrudan) | xApp (PyTorch) | GitHub |
| busacca2026low | ns-O-RAN (EN-DC mmWave) | 14 ve 49 UE | 2–4 m/s | ns-3 3GPP stokastik | hedef NR hücre (MAB) | xApp; E2 raporlama 100 ms | hayır |
| dai2024intelligent | ns-3 5G NR + NGMN trafik | 5 BS / 32–40 UE | 2–5 m/s | 3GPP UMi-StreetCanyon | hedef hücre (doğrudan) | O-RAN xApp tasarımı | hayır |

## B. Aday (tam metinden hafif okuma; RQ2 kodlamasının `aciklama` alanı + metin taraması)

| id (bibkey) | ns-3 / modül | Hücre / UE | Hız | Kanal | Ayarlanan / HO | RL bağlantısı | Kod |
|---|---|---|---|---|---|---|---|
| H548 (jhansi2025adaptive) | ns-3.38 + mmWave modülü | bulunamadı | 1–20 m/s | bulunamadı | TTT, Hys (baseline'lar: sabit TTT/Hys, VAHO, ML) | "NS-3 and OpenAI Gym framework" | açık kod bildirimi yok |
| H751 (kim2023mobility) | ns-3 (sürüm yok) | kare yol (sayı bu okumada alınmadı) | rastgele hızlar | bulunamadı | HOM, TTT (komşuluk başına) | ns3-gym | bulunamadı |
| XP017 (wang2022intelligent) | NS-3 (eğitim verisi üretimi; sürüm yok) | 50 kullanıcı (trende); eNB sayısı tabloda 2 görünüyor (sütun hizası belirsiz) | 108–453.6 km/h | Friis; PfFfMacScheduler; ideal RRC | A3 TTT × Hys (GAN ile seçim) | RL yok (GAN; NS-3 taraması veri kaynağı) | bulunamadı |
| XP031 (zhou2025adaptive) | NS-3 (sürüm yok) | 2 gNB; ≤ 60 UE | 108–444 km/h | "realistic propagation" (model adı bulunamadı) | TTT × Hy (GAN) | "NS-3 simulation feedback" (özel) | bulunamadı |
| H538 (alsuhli2021deep) | NS-3 | 3 eNB | otobüs 20 m/s + durağan | bulunamadı | CIO + iletim gücü; A3 TTT 40 ms, Hys 3 dB | ns3-gym | bulunamadı |
| H639 (alsuhli2021optimized) | NS-3 LENA | 6 eNB / 40 SUMO UE | 0–3 m/s yaya + araç | bulunamadı | CIO + iletim gücü | ns3-gym | yalnız Stable Baselines bağlantısı |
| H684 (aboelwafa2022self) | NS-3 LENA | 3 eNB / 42 UE | sabit hızla rastgele | bulunamadı | CIO + güç + MIMO | ns3-gym | bulunamadı |
| H774 (elgharably2025hierarchical) | NS-3 LTE (genişletilmiş) + SUMO | 6 eNB (operatör konumları) | 0–3 m/s yaya + araç | tabloda yol kaybı modeli satırı var (değer bu okumada alınmadı) | CIO (hiyerarşik çok ajan) | ns3-gym | GitHub |
| H2104 (abouamasha2025load) | NS-3 LTE + SUMO | 6 eNB | 0–3 m/s yaya + araç | bulunamadı | CIO + MIMO | ns3-gym | GitHub |
| H1093 (iturriarivera2021qos) | ns-3 (LTE; Baldo ve ark. simülatörüne atıf) | 3 eNB / 30–50 UE | kullanıcıların %0–30'u 20 m/s | log-distance, 95 + 27 log10(d[km]) | BS başına CIO; A3 | OpenAI Gym (ns3-gym'e atıf) | bulunamadı |
| H2110 (hidalgoluque2025digital) | ns-3 mmWave + ns3-ai | 1 LTE eNB + 3 NR gNB (NSA) | bulunamadı | 3GPP TR 38.901 | HO kararı (doğrudan, DQL) | ns3-ai (değiştirilmiş) | bulunamadı |
| H348 (buhurcu2024reinforcement) | NS-3 | 4 BS (senaryo 1) | 10 m/s | bulunamadı | CIO; Event A3 | bulunamadı | yalnız "NS-3 açık kaynak" notu |
| H2410 (allias2026enhancing) | NS-3 (görüntüden) | 3 makro eNB / 3 UE | UE1 16.67 m/s | bulunamadı | HM, TTT (XGBoost + kural; RL yok) | — | bulunamadı |

**Ölçüt dışı, yalnız platform notu:** H1043 (NS-3, 3 eNB, CIO; kullanıcılar durağan), H1625 (NS-3, CRE ofseti; istatistiksel öğrenme), R34 (NS-3 + SUMO + e2sim, O-RAN xApp ile HO; RQ4 için).

## Özet
- **Sayı:** ns-3 kullanan 25 çalışma (çekirdek 12, aday 13; ölçüt dışı 3 ayrıca). 
- **Modül:** LTE / LENA modülü (CIO / yük dengeleme çalışmaları; özellikle Kahire grubu H538, H639, H684, H774, H2104 ve alsuhli2021mobility) ve mmWave / EN-DC modülü (karmakar, gannapathy, jhansi, hidalgoluque, ns-O-RAN çalışmaları) iki ana grup. "5G-LENA" adı taramada geçmedi.
- **RL bağlantısı:** ns3-gym en sık (8 eser); ns3-ai 1 (H2110); ns-O-RAN çalışmaları xApp / E2 üzerinden (3); bazıları çevrimdışı kayıt (yue2026) ya da belirtmiyor.
- **A3 offset / Hys / TTT ayarlayanlar (bizim problemimize en yakın):** karmakar2023, yue2026, cai2020, H548, H751, XP017, XP031, H2410 (öğrenmesiz gannapathy2023 ve tarama nguyen2020 ek olarak). Bunların çoğunda kanal modeli zayıf belirtilmiş (Friis ya da yalnız yol kaybı; yue2026 hızlı sönümlemeyi açıkça dışarıda bırakıyor).
- **Kod:** açık kod veren 7 eser (alsuhli2021mobility, salvatori, yue (URL yok), vilhena, H774, H2104, lacava ns-O-RAN); A3/TTT ayarlayanlardan yalnız yue2026 kod bildiriyor.

## Sorular
1. ns-3'te A3 / TTT ayarı için hangi yığın literatürde örnek?
2. ns-3 çalışmalarının kanal / hareketlilik varsayımları bizim senaryo kararı (D1) için ne söylüyor?
3. Hangi ns-3 özellikleri makalelerden değil, ns-3 belgelerinden kontrol edilmeli?

## Cevaplar
##### 1. A3 / TTT için yığın
- Doğrudan örnekler: karmakar2023 (ns-3.33 + 5G NR modülü; TTT ve Hys, hedef hücre), yue2026 (ns-3.38, çevrimdışı kayıt + Python denetleyici), H751 (ns3-gym ile HOM / TTT), H548 (ns-3.38 + mmWave). LTE tarafında ns3-gym + LENA yolu CIO çalışmalarında olgun (Kahire grubu açık kod veriyor). Bizim srsRAN LTE testbed'imize en yakın eşleşme LTE modülü + ns3-gym görünüyor (yorum; deneme yapılmadı).

##### 2. Senaryo varsayımları
- Hızlar 1 m/s yayadan 450 km/h trene kadar geniş; çoğu çalışma tek ya da birkaç hız ayrı ayrı. Kanal modeli çoğunda Friis ya da yol kaybı; hızlı sönümleme yalnız birkaçında açık (nguyen2020, gannapathy). Fitness Karar 6'daki "sönümleme olmadan ping-pong üretilmez" zayıflığı ns-3 çalışmalarında da geçerli olabilir; sönümleme modeli ns-3'te ayrıca açılmalı (ns-3 belgelerinden kontrol edilmeli).

##### 3. ns-3 belgelerinden kontrol edilmesi gerekenler (makalelerde yok)
- LTE modülünün RLF modeli (T310 / N310 / Q_out desteği ve varsayılanları), MSE (hız ölçekleme) desteği, A3 olayında TTT değerinin çalışırken değiştirilip değiştirilemediği ve sayaç sıfırlama davranışı, L3 filtre katsayısının ayarlanabilirliği. Bunlar ana projenin ns-3 kararından önce resmî ns-3 belgelerinden okunmalı.
