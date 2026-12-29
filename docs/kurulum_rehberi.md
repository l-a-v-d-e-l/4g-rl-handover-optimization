# Sıfırdan Kurulum Rehberi

Bu rehber, testbed'i donanım (USRP) olmadan ZeroMQ üzerinden tamamen yazılımla kurmayı anlatır. Sistemin çalışma mantığı için: `mimari_ve_calistirma.md`.

> 2026-10-11 düzeltmesi: Önceki sürümde yanlış olan değerler güncellendi. IMSI, gain değerleri, `time_adv_nsamples`, "3GPP Urban Macro" iddiası ve gain sınırı.

## 1. Gereksinimler
- **Test edilen sistem:** Ubuntu 26.04 LTS (Python 3.14, GCC 15) — 2026-10-29. Daha önce Ubuntu 24.04'te de çalıştı. ≥ 8 çekirdek önerilir (iki eNB + UE + Python broker aynı anda çalışır).
- srsRAN paketleri:

 ```bash
 sudo apt-get install -y build-essential cmake libfftw3-dev libmbedtls-dev libboost-program-options-dev libconfig++-dev libsctp-dev libzmq3-dev
 ```

- Open5GS paketleri (Ubuntu 26.04 adlarıyla; `libgcrypt-dev` burada `libgcrypt20-dev`, MongoDB C sürücüsü 2.x'tir ve Open5GS bunu `mongoc2` olarak bulur):

 ```bash
 sudo apt-get install -y meson ninja-build flex bison pkg-config libgnutls28-dev libgcrypt20-dev libssl-dev libidn-dev libmongoc-dev libbson-dev libyaml-dev libnghttp2-dev libmicrohttpd-dev libcurl4-gnutls-dev libtins-dev libtalloc-dev
 ```

 MongoDB sunucusu da kurulu ve çalışır olmalı (`systemctl is-active mongod`).
- **Python ortamı:** Ubuntu 24.04 ve sonrası sistem Python'una pip ile paket kurdurmaz. Proje kökünde sanal ortam kullanılır; launcher script'leri `.venv` varsa onu kullanır. torch'un CPU sürümü yeterlidir (GPU gerekmez, indirme çok daha küçük):

 ```bash
 python3 -m venv .venv && .venv/bin/pip install torch --index-url https://download.pytorch.org/whl/cpu && .venv/bin/pip install -r requirements.txt
 ```

 Bundan sonraki bütün `python3 ...` komutlarını `.venv/bin/python ...` ile ya da `source .venv/bin/activate` sonrasında çalıştırın.

> **Ubuntu sürüm yükseltmesinden sonra (2026-10-29 deneyimi):** Python'un ana sürümü değiştiğinde `.venv` yeniden kurulmalıdır. Sistem kütüphanelerinin sürümleri (boost, mbedtls, libconfig++, mongoc) değiştiği için srsRAN ve Open5GS **yeniden derlenmelidir**: `cmake --fresh -S srsRAN_4G -B srsRAN_4G/build -DCMAKE_BUILD_TYPE=Release && cmake --build srsRAN_4G/build --target srsenb srsue -j$(nproc)` ve Open5GS için temiz bir `meson setup build --prefix=$PWD/install --buildtype=release && ninja -C build install` (önce `install/etc` yedeklenmeli). Bozuk binary'leri bulmak için: `ldd <binary> | grep "not found"`.

Submodule'leri çekin:

```bash
git submodule update --init open5gs srsRAN_4G
```

## 2. Çekirdek ağ (Open5GS)
1. `open5gs/` submodule'ünü kaynaktan derleyip `open5gs/install/` altına kurun (meson `--prefix=$(pwd)/install`). `scripts/launch/run_core.sh` bileşenleri buradan başlatır. **`build/` ya da `install/` klasörünü başka bir kopyadan taşımayın:** meson prefix'i ve binary'lerin RUNPATH'i mutlak yol tutar. 2026-10-29'a kadar bu kopyanın Open5GS binary'leri kütüphanelerini `Simulasyon_Diski` kopyasından yüklüyordu (H28). Kontrol: `readelf -d open5gs/install/bin/open5gs-mmed | grep RUNPATH`.
2. Aboneyi ekleyin (WebUI ya da `open5gs-dbctl`):
 - IMSI `999700123456789`, MCC/MNC `999/70`
 - K ve OPc: `configs/srsran/ue.conf` içindeki `[usim]` değerleri (test SIM'i)
 - APN `internet`
3. MME `127.0.0.2` adresini dinlemeli. eNB'ler S1-C için `127.0.1.1` ve `127.0.1.2` adreslerine bağlanır.

## 3. srsRAN_4G + dinamik RRC yaması (kritik)
Yama iki şey yapar: (1) eNB'ye dinamik A3/TTT için UDP dinleyici ekler, (2) eNB logunu her satırda diske yazar, böylece broker HO olaylarını gecikmesiz görür (H24). Testbed eNB'yi ve UE'yi **depodan derlenen** binary'lerle çalıştırır.

Orijinal srsENB, A3/TTT değerlerini yalnızca açılışta okur. Yama, `rrc.cc` içine her eNB'de `5555 + (enb_id & 0xF)` portunu dinleyen bir UDP thread'i ekler. Gelen `"<a3_raw>,<ttt_enum>"` mesajı `task_sched.defer_task` ile stack thread'inde uygulanır ve bağlı UE'lere `RRCConnectionReconfiguration` gönderilir.

Yamayı uygulayın:

```bash
git -C srsRAN_4G apply ../patches/srsran4g_rrc_udp_ric_listener.patch
```

Derleyin:

```bash
cmake -S srsRAN_4G -B srsRAN_4G/build -DCMAKE_BUILD_TYPE=Release && cmake --build srsRAN_4G/build --target srsenb srsue -j"$(nproc)"
```

> `build/` klasörünü başka bir kopyadan taşımayın: CMake önbelleği mutlak kaynak yolunu tutar ve yanlış kaynakları derler (H25).

srsUE'yi `/usr/local/bin` altına kurun:

```bash
sudo cmake --install srsRAN_4G/build
```

> ⚠️ `run_env.sh`, eNB'yi `srsRAN_4G/build/...` içinden, UE'yi ise PATH'teki `srsue` ile başlatır. Yamayı derledikten sonra `install` adımını atlarsanız eski bir binary çalışır ve ajanın komutları yok sayılır (Temmuz 2026'daki "Silent Handover Failure" vakası).

## 4. Konfigürasyon (`configs/srsran/`)
| Dosya | Önemli ayarlar |
|---|---|
| `enb0.conf` / `enb1.conf` | `enb_id` 0x19B / 0x19C, ZMQ TX 2100/2102, RX 2101/2103, `tx_gain = rx_gain = 50`, `rrc_level = info`, log → `logs/enb{0,1}.log` |
| `rr0.conf` / `rr1.conf` | PCI 1 / 2, `ho_active = true`, komşu ECI, A3 raporu: `a3_offset = 6` **ham ASN.1 birimidir (0.5 dB), yani 3 dB**; `hysteresis = 0`, başlangıç TTT 480 ms, `report_amount = -1`. Ajan çalışınca bu değerler UDP ile ezilir. |
| `ue.conf` | ZMQ TX 2201 / RX 2200, `base_srate=11.52e6` (50 PRB). `time_adv_nsamples` şu an **kapalı** (yorum satırı); lockstep broker ile gerek kalmadı. |
| `sib.conf`, `rb.conf` | srsRAN varsayılanları |

Konfigürasyonlardaki yollar **depo köküne göredir**. srsenb her zaman depo kökünden çalıştırılmalıdır. Aksi halde dosyayı bulamaz ve sessizce `/etc/srsran/rr.conf` dosyasına düşer; bu durumda HO konfigürasyonu kaybolur.

## 5. ZMQ broker (`handover/broker.py`)
- **Lockstep zorunlu:** UL thread'i, UE'den tek bir parça istemeden önce **her iki** eNB'nin isteğini bekler. Asimetrik okuma UE PHY'sinde DL/UL oranını bozar ve `Attach failed` hatasına yol açar.
- **Kanal modeli** (`handover/channel.py`): 3GPP TR 36.814 UMa yol kaybı, σ = 8 dB ve d_corr = 50 m ile konuma bağlı shadowing, RE başına gürültü (≈ −123 dBm). Ayrıntı: `mimari_ve_calistirma.md` §3.
- Kazanç `g = 10^((RSRP+44)/20)`. ZMQ'da gürültü olmadığından UE yalnızca hücreler arası farkı görür; gain sınırı yoktur (eski "0.60 sınırı / integer overflow" teorisi yanlıştı).
- **Radyo saati:** Broker IQ örneklerini sayar. Fizik ve RL adımları radyo zamanında ilerler (duvar saatinde değil).
- HO tespiti: `tail -F logs/enb{0,1}.log` ile `successfully handovered` satırları takip edilir. Bu satırı **hedef** eNB yazar.

## 6. RL ortamı
- Aksiyon `MultiDiscrete([16, 16])` → A3 ∈ {0…15} dB, TTT ∈ 3GPP'nin 16 değeri.
- Gözlem 9 boyutludur ve [−1, 1] aralığına normalize edilir (bkz. `handover/env.py`).
- Ödül ve RLF modeli: `makale_ve_metodoloji_notlari.md` ve `handover/env.py` içindeki açıklamalar.

## 7. İlk çalıştırma ve doğrulama
```bash
./scripts/launch/run_env.sh
```

```bash
python3 scripts/sanity_check_3gpp.py 15
```

Sanity gate'in **HO > 0** ve dolu `logs/enb*.log` raporlaması gerekir. Bu kontrol geçilmeden uzun eğitime başlamayın (Phase 9.2'de 8.6 saat boşa gitti).

`sudo` gerektiren komutlar için şifreyi script'e yazmak yerine `sudoers` içinde dar kapsamlı bir `NOPASSWD` kuralı tanımlayın (srsenb, srsue, pkill, open5gs).
