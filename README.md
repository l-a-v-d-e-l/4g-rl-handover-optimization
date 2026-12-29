# Reinforcement Learning-Based Handover Parameter Optimization on an Open-Source LTE Testbed

**Çankaya Üniversitesi — Yazılım Mühendisliği Bölümü**
SENG 491 / 492 Bitirme Projesi · Grup 09 · Danışman: Dr. Niayesh Gharaei

Berkay Geçik · Efe İnözü · İsmail Bağ · Mertcan Güler · Umut Kovayçin · Zeynep Beril Yılmaz

---

## Proje özeti

LTE/5G şebekelerinde bir kullanıcı bir hücreden diğerine geçerken (**handover**) kararı Event A3
tetikler: komşu hücre, servis veren hücreden **A3 offset** kadar güçlü olmalı ve bu koşul
**TTT (time-to-trigger)** süresince sürmelidir. Bu iki parametre bugün operatörlerde elle, sabit
seçilir. Sabit seçildiği için de hızlı giden bir kullanıcı için geç, yavaş giden bir kullanıcı için
erken kalır: geç kalırsa bağlantı kopar (RLF), erken davranırsa kullanıcı iki hücre arasında gidip
gelir (ping-pong).

Bu proje şunu ölçüyor: **A3 offset ve TTT'yi bölüm içinde değiştiren bir pekiştirmeli öğrenme
politikası (PPO), iyi seçilmiş bir sabit ayardan gerçekten daha iyi mi?** Soru, iyimser bir
simülasyonda değil, üç ayrı ortamda ve hepsinde aynı senaryo dosyaları ve aynı puanlama
fonksiyonuyla soruluyor:

| Ortam | Rolü |
|---|---|
| **srsRAN 4G + Open5GS testbed** | Gerçek LTE protokol yığını, ZeroMQ üzerinden radyo (donanımsız). Sadakat ölçümü ve kalibrasyon. |
| **ns-3 (LTE modülü)** | Ana deney ortamı: gerçek zamandan ~30 kat hızlı, 7 hücreye ölçeklenebilir. |
| **Python surrogate** | Hızlı yardımcı ortam; kod hata ayıklama ve ön tarama. |

Projenin ayırt edici yanı tam burada: literatürdeki RL tabanlı handover çalışmalarının çoğu
yalnızca bir sistem seviyesi simülatörde kalıyor ve kendini sadece 3GPP varsayılanıyla
kıyaslıyor. Biz hem **gerçek protokol yığınında** çalışıyoruz hem de **ayarlanmış sabit ayarı**
baseline olarak alıyoruz — ki bu, çok daha zor geçilen bir çubuktur.

## Bugünkü durum (MVP, 2026-12-28)

Çalışır durumda olanlar:

- ✅ **Canlı LTE testbed'i uçtan uca çalışıyor.** İki srsENB + srsUE + Open5GS, ZeroMQ üzerinden;
  sabit 3GPP politikasıyla 5/5 bölüm başarılı, RLF yok. Radyo/duvar saati oranı 0.92–0.95,
  handover kesinti süresi 63 ms (Deney 11, 13, 14, 18).
- ✅ **Çalışma sırasında parametre değiştirme.** Yamalı srsENB, A3 offset ve TTT'yi UDP üzerinden
  canlı kabul ediyor (`patches/srsran4g_rrc_udp_ric_listener.patch`).
- ✅ **Ortak çekirdek.** Senaryo, kanal, ödül, gözlem ve referans politikalar tek yerde
  (`handover/config.py` ve yanındaki modüller); testbed ve surrogate aynı Gymnasium arayüzünü
  paylaşıyor ve aynı tohumda aynı sonucu veriyor (HO/bölüm 1.40 = 1.40).
- ✅ **ns-3 7 hücreli senaryo ölçüldü:** ana koşulda gerçek zamanın 30.5 katı; 12 paralel işlemle
  toplam ≈ 250 kat (Deney 19).
- ✅ **Referans politikalar ve tarama:** 256 sabit ayarın tamamı taranabiliyor; oracle, en iyi
  sabit, 3GPP ve rastgele referanslarıyla karşılaştırma yapılıyor.
- ✅ **Test takımı:** `python3 -m unittest discover tests` — srsRAN gerektirmez.
- ✅ **Literatür taraması tamamlandı:** PRISMA tabanlı protokol, 54 çekirdek eser (`literatur/`).

Henüz olmayanlar (SENG 492 kapsamı):

- ⬜ PPO henüz en iyi sabit ayarı geçmedi. Nedenlerinden biri teşhis edildi: her ayar değişikliği
  TTT sayacını sıfırlıyor, sık değişiklik handover'ı bastırıyor (açık sorun A21). Çözüm yönü
  olay tetiklemeli karar (D2).
- ⬜ 7 hücreli ana senaryo, GA / GWO aramaları ve platformlar arası eşdeğerlik tablosu.
- ⬜ Hızlı sönümleme ve ölçüm hatasının ns-3'te tekrarı (N-D17).

Ölçülen bir ön bulgu, projenin yönünü belirledi: **adaptasyonun kazanç alanı sanılandan dar.**
Hıza göre uyarlamanın kazanç alanı ölçülen senaryolarda ≈ 0; bölüme göre uyarlamanın üst sınırı
2 hücrede %1–2, 4 hücrede %4–6. Buna karşılık iyi seçilmiş bir **sabit** ayar, 3GPP varsayılanını
4 hücrede %7–12 geçiyor (Deney 12, 15). Bu negatif sonuç projenin bir başarısızlığı değil,
raporlanabilir bir bulgusu: literatürdeki kazanç iddialarının çoğu zayıf baseline'lara karşı
ölçülmüş (bkz. `literatur/sentez/rq2_sentez.md`).

## Hızlı başlangıç

srsRAN ve Open5GS yalnızca canlı testbed için gerekir; surrogate ve karşılaştırmalar onlarsız
çalışır. Bütün komutlar depo kökünden çalıştırılır.

```bash
python3 -m venv .venv
.venv/bin/pip install torch --index-url https://download.pytorch.org/whl/cpu
.venv/bin/pip install -r requirements.txt
source .venv/bin/activate
```

**srsRAN gerektirmeyen yol (birkaç dakika):**

```bash
python3 -m unittest discover tests          # test takımı
python3 scripts/benchmark.py --episodes 200 # politika karşılaştırması
python3 scripts/benchmark.py --grid --episodes 200   # adaptasyon kazanç alanı
```

**Canlı testbed:** önce [docs/kurulum_rehberi.md](docs/kurulum_rehberi.md) (submodule'ler, yama,
srsRAN derlemesi, Open5GS abonesi), sonra:

```bash
./scripts/launch/run_env.sh                 # testbed'i başlat
python3 scripts/sanity_check_3gpp.py 15     # ön kontrol: HO > 0 ve dolu loglar
python3 scripts/train_ppo.py --env srsran --run-name live_v6
```

Demo akışı ve ne göstereceğiniz: [docs/mvp_demo.md](docs/mvp_demo.md).

## Depo yapısı

```
handover/            Çekirdek Python paketi
  env.py               Gymnasium ortamı: srsRAN testbed'i (UDP → eNB, ZMQ ← broker)
  broker.py            ZMQ IQ aktarımı ve log takibi
  broker_core.py       Radyo saati, serving-cell takibi, RLF, adım muhasebesi
  surrogate.py         srsRAN'siz eşdeğer ortam
  config.py scenarios.py channel.py motion.py mobility.py observation.py
  srslog_events.py policies.py    Ortak senaryo, kanal, ödül, gözlem, referans politikalar
scripts/
  train_ppo.py         PPO eğitimi (--env surrogate|srsran)
  benchmark.py         Eşleştirilmiş politika karşılaştırması (--grid: kazanç alanı)
  sanity_check_3gpp.py Canlı testbed ön kontrolü
  launch/              Testbed başlatma betikleri
  analysis/            Kalibrasyon, sabit ayar taraması, hız ölçümleri
tests/                 Birim ve uçtan uca testler (srsRAN gerekmez)
configs/srsran/        enb0/1, rr0/1, sib, rb, ue konfigürasyonları
patches/               srsRAN_4G RRC UDP dinleyici yaması
ns3/                   ns-3 senaryo programı ve derleme betiği
colab/                 Colab üzerinde eğitim ve değerlendirme
results/               Örnek sonuç dosyaları
docs/                  Dokümantasyon (giriş: docs/README.md)
literatur/             Sistematik literatür taraması (giriş: literatur/README.md)
```

## Dokümanlar

| Belge | İçerik |
|---|---|
| [docs/mimari_ve_calistirma.md](docs/mimari_ve_calistirma.md) | Sistemin bugünkü hali, portlar, kontrol döngüsü |
| [docs/kurulum_rehberi.md](docs/kurulum_rehberi.md) | Sıfırdan kurulum |
| [docs/mvp_demo.md](docs/mvp_demo.md) | MVP demo akışı |
| [docs/deney_kayitlari.md](docs/deney_kayitlari.md) | Bütün deneylerin kaydı ve sonuçları |
| [docs/hatalar_ve_cozumler.md](docs/hatalar_ve_cozumler.md) | Çözülmüş hatalar ve açık sorunlar |
| [docs/ns3_notlari.md](docs/ns3_notlari.md) | ns-3 kurulumu, bulgular, plan |
| [docs/proje_sartnamesi.md](docs/proje_sartnamesi.md) | Başlangıç proje önerisi |
| [literatur/](literatur/README.md) | Tarama protokolü, arama kayıtları, sentez, eser notları |
| [belgeler/](belgeler/README.md) | Ders teslim belgeleri: öneri, SRS v1.1, proje planı, SDD v1.1, sunum |

## Lisans ve bağımlılıklar

Proje yalnızca açık kaynak bileşenler kullanır: srsRAN 4G (AGPLv3), Open5GS (AGPLv3),
ns-3 (GPLv2), Stable-Baselines3 ve Gymnasium (MIT), PyTorch (BSD). srsRAN, Open5GS ve ns-3
bu depoda bulunmaz; kurulum rehberindeki adımlarla ayrıca kurulur.
