# Proje Önerisi ve Teknik Şartname

> **Uygulama ile farklar (2026-10-11):** (1) Ajan $Hys$ değil **A3 offset** (0–15 dB) ve TTT (3GPP'nin 16 değeri) seçiyor; hysteresis 0 dB'de sabit. (2) Gözlem uzayı 4 değil 9 boyutlu (bkz. `handover/env.py`). (3) Aksiyon uzayı sürekli değil `MultiDiscrete([16,16])`. (4) Baseline kodda A3 = 3 dB / TTT = 320 ms, `rr*.conf` içinde 3 dB / 480 ms; aşağıdaki "Hys = 2 dB, TTT = 256 ms" değeri hiç uygulanmadı. Tek bir baseline seçilmeli (açık sorun A10). (5) Çekirdek ağda MME/SGW/PGW için Open5GS kullanılıyor; iki eNB arasında S1 handover yapılıyor.

## Proje Başlığı
* **Türkçe:** Reinforcement Learning Tabanlı Öngörülü Handover Karar Sistemi için Açık Kaynak 4G LTE/B5G Test Ortamı
* **İngilizce:** Reinforcement Learning-Based Predictive Handover Decision System Using an Open-Source 4G LTE/B5G Testbed

---

## 1. Özet ve Projenin Amacı (Abstract & Objective)
Bu proje, hücresel haberleşme şebekelerinde (4G LTE ve B5G - Beyond 5G) mobilite yönetimini (Mobility Management) optimize etmek amacıyla, Yapay Zekâ Destekli Radyo Erişim Şebekesi (AI-Native RAN) konseptine dayalı akıllı bir handover mekanizması geliştirmeyi hedeflemektedir.

Geleneksel 3GPP standartlarında tanımlanan handover kararları (özellikle **Event A3**), yalnızca anlık sinyal seviyelerine (RSRP/RSRQ) ve statik olarak belirlenmiş eşik değerlerine dayanmaktadır. Bu durum; yüksek mobilite senaryolarında **Ping-Pong Handover, Geç Handover (Too Late HO)** ve **Radyo Bağlantı Kesintilerine (Radio Link Failure - RLF)** yol açmaktadır.

Projenin temel amacı, Event A3 mekanizmasını pekiştirmeli öğrenme (**Reinforcement Learning - RL**) mimarisiyle destekleyen öngörülü bir karar katmanı geliştirmektir. Geliştirilen PPO (Proximal Policy Optimization) ajanı, doğrudan handover emri vermek yerine, geleneksel Event A3 parametrelerini ($Hys$ ve $TTT$) ortamın dinamiklerine göre optimize ederek (Mobility Robustness Optimization) şebeke kararlılığını artırmayı hedefler.

---

## 2. Sistem Mimarisi ve Test Ortamı (System Architecture)

Sistem, Ubuntu Linux tabanlı ortamda tamamen yazılımsal olarak emüle edilmiş bir LTE ağından (E-UTRAN ve EPC) oluşacaktır.

### 2.1. Ağ Bileşenleri ve Yazılım Katmanları
* **Çekirdek Şebeke - EPC (Open5GS):** Projede kontrol düzlemi için **MME (Mobility Management Entity)**, kullanıcı veri trafiği için ise **SGW/PGW** aktif olarak konfigüre edilecektir.
* **Radyo Erişim Şebekesi - RAN (srsRAN_4G):** C++ ile yazılmış, tam yığın (L1/L2/L3) bir eNB (baz istasyonu) ve UE (kullanıcı ekipmanı) yazılımıdır. İki adet bağımsız LTE eNB hücresi ve bir adet sanal UE koşturulacaktır.
* **Sanal RF Katmanı (ZeroMQ):** Fiziksel donanımlar (USRP) yerine, eNB ve UE arasındaki fiziksel (PHY) katman haberleşmesi I/Q sinyal örnekleri üzerinden ZMQ TCP soketleriyle sağlanacaktır.

### 2.2. Yazılımsal Mobilite Emülatörü (ZMQ Broker / Channel Emulator)
Donanım olmadan UE'nin hareketini simüle etmek için eNB'ler ile UE arasına Python dilinde yazılmış dinamik bir ZMQ Kanal Emülatörü konumlandırılacaktır:
* UE'nin zamana bağlı mesafe değişimi hesaplanarak anlık alınan güç (RSRP) şu formüle göre manipüle edilir:
 $$P_{rx}(t) = P_{tx} - PL(d(t)) - X_{\sigma}$$
* Bu zayıflatma sayesinde srsUE, fiziksel olarak hareket ediyormuş gibi Event A3 Measurement Report (Ölçüm Raporu) üretecektir.

### 2.3. AI Karar Katmanı (AI Control Layer)
srsRAN'in L3 (RRC) katmanından anlık RSRP değerlerini okuyan ve PPO modelinin ürettiği $Hys$ ile $TTT$ aksiyonlarını srsRAN konfigürasyonuna enjekte eden bir Python kontrolörü tasarlanacaktır.

---

## 3. RL (PPO) Ajan Tasarımı

### 3.1. Gözlem Uzayı (State Space - $\mathcal{S}$)
Boyutluluk lanetini önlemek için yalnızca birincil öngörücü göstergeler kullanılır:
1. $RSRP_{Serving}$ (dBm): Mevcut hücre sinyal gücü.
2. $RSRP_{Target}$ (dBm): Hedef hücre sinyal gücü.
3. $RSRQ_{Serving}$ (dB): Sinyal kalitesi göstergesi.
4. $UE_{Speed}$ (km/h): UE'nin anlık hareket hızı.

### 3.2. Aksiyon Uzayı (Action Space - $\mathcal{A}$)
Aksiyon uzayı sürekli (continuous) değerlerden oluşur ve 3GPP standartlarını (Event A3) manipüle eder:
* **Action 1:** $Hys$ (Hysteresis) $\in [0.0, 10.0]$ dB.
* **Action 2:** $TTT$ (Time-To-Trigger) $\in [0, 512]$ ms aralığındaki 3GPP indeksleri.

### 3.3. Ödül Fonksiyonu Tasarımı (Reward Function - $\mathcal{R}$)
Sistem çok amaçlı (multi-objective) bir optimizasyon üzerine kurgulanmıştır:
$$\mathcal{R}_t = w_1 \cdot \mathcal{T}_{\text{norm}} - w_2 \cdot \mathcal{P}_{\text{loss}} - w_3 \cdot \mathbb{I}_{\text{PingPong}} - w_4 \cdot \mathbb{I}_{\text{RLF}}$$

---

## 4. Deney Tasarımı ve Karşılaştırmalı Analiz

1. **Baseline Senaryo:** Sabit 3GPP Event A3 parametrelerine sahip klasik şebeke ($Hys = 2dB$, $TTT = 256ms$).
2. **AI-Native Senaryo:** PPO tabanlı dinamik optimizasyon katmanına sahip şebeke.

**Karşılaştırılacak Metrikler:** Ortalama Throughput, Uçtan Uca Gecikme, Handover Sayısı, Ping-Pong Oranı, Servis Kesinti Süresi.

---

## 5. Revize Edilmiş Proje İş Takvimi (Temmuz 2026 - Mayıs 2027)

* **Faz 1: Çekirdek Şebeke ve İlk PoC (Temmuz - Ağustos 2026)**
 * Open5GS'in EPC (LTE) modunda kurulması ve srsRAN_4G derlenmesi. 
 * ZMQ üzerinden tek eNB ve tek UE'nin bağlanıp internete çıkarılması.
* **Faz 2: Mobilite ve Kanal Emülasyonu (Eylül - Ekim 2026)**
 * Python tabanlı ZMQ Broker (fading ve path-loss simülasyonu) yazılması.
 * İki eNB arasında başarılı LTE Event A3 handover işleminin gerçekleştirilmesi ve pcap loglarının alınması.
* **Faz 3: AI Model Entegrasyonu (Kasım - Aralık 2026)**
 * Python ile srsRAN log parser'ının yazılması.
 * Stable-Baselines3 kütüphanesi ile PPO ajanının ZMQ Broker'a bağlanması.
* **Faz 4: Eğitim, Simülasyon ve Veri Toplama (Ocak - Mart 2027)**
 * PPO ajanının reward (ödül) parametrelerinin kalibre edilmesi. 
 * Eğitim süreçlerinin (training episodes) koşturulması ve baseline klasik ağ ile metrik karşılaştırmalarının yapılması.

