# Mimari ve Çalıştırma

Bu doküman sistemin **bugünkü** halini anlatır. Geçmişte neyin neden değiştiğini (iç çalışma kaydı) kaydeder.

## 1. Bileşenler

```
 ┌──────────── Open5GS EPC (MME 127.0.0.2, SGW/PGW) ────────────┐
 │ S1-MME / S1-U S1-MME / S1-U │
 ┌──────┴──────┐ ┌──────┴──────┐
 │ srsENB 0 │ UDP 5566 ◄── A3,TTT ──┐ ┌── A3,TTT ──► UDP 5567 │ srsENB 1 │
 │ PCI 1, 0x19B│ │ │ │ PCI 2, 0x19C│
 └──┬───────▲──┘ ┌───┴───┴────┐ └──┬───────▲──┘
 TX 2100 RX 2101 │ RL ortamı │ TX 2102 RX 2103
 │ │ │ handover/ │ │ │
 ▼ │ ZMQ IQ (lockstep) │ env.py │ ▼ │
 ┌──────────┴────────────────────────┴──┬─────────┴────────────────────────────┐ │
 │ handover/broker.py ─ DL: g0·s0 + g1·s1 → UE UL: UE → g0, g1 → eNB0/1 │◄─┘
 │ · fizik: path loss + AR(1) shadowing, mesafe/hız · REP 5556 (state/flags) │
 │ · tail -F logs/enb{0,1}.log → HO / RRC bayrakları │
 └──────────────────────────────┬───────────────────────────────────────────────┘
 RX 2200 ▲ TX 2201
 ┌───┴────┐
 │ srsUE │ (ping 10.45.0.1 ile RRC_CONNECTED'da tutulur)
 └────────┘
```

| Bileşen | Dosya | Görev |
|---|---|---|
| Çekirdek ağ | `open5gs/` (submodule), `scripts/launch/run_core.sh` | MME/HSS/SGW/PGW. Abone: IMSI `999700123456789` (`configs/srsran/ue.conf`) |
| eNB'ler | `srsRAN_4G/` + `patches/srsran4g_rrc_udp_ric_listener.patch`, `configs/srsran/enb{0,1}.conf`, `rr{0,1}.conf` | Aynı EARFCN 2850 (intra-frequency), 50 PRB. HO tipi **S1 handover** (srsRAN_4G X2 desteklemez). |
| Broker (taşıma) | `handover/broker.py` | IQ akışlarını lockstep ile aktarır, logları `tail -F` ile izler, durum sunucusu (port 5556) |
| Broker (mantık) | `handover/broker_core.py` | Radyo saati, kanal, serving-cell takibi, RLF, adım muhasebesi. ZMQ'dan bağımsız ve test edilebilir. |
| RL ortamı (testbed) | `handover/env.py` | Gymnasium ortamı. Aksiyonu UDP ile eNB'lere yollar, adım özetini broker'dan alır. |
| RL ortamı (surrogate) | `handover/surrogate.py` | srsUE/srsENB'nin mobilite davranışının saf Python modeli; hızlı ön eğitim ve benchmark için |
| Ortak modüller | `config.py`, `channel.py`, `mobility.py`, `observation.py`, `srslog_events.py`, `policies.py` | Senaryo/ödül parametreleri, kanal, T310 + ping-pong + ödül, gözlem, log ayrıştırma, referans politikalar. **İki ortam da bunları kullanır.** |

## 2. Portlar

| Bileşen | ZMQ | Diğer |
|---|---|---|
| Broker | 2100–2103, 2200–2201 (IQ), **5556** (REP: `step` / `reset` / `get_flags`) | |
| eNB0 (PCI 1) | TX 2100, RX 2101 | UDP **5566** (`5555 + (enb_id & 0xF)`) |
| eNB1 (PCI 2) | TX 2102, RX 2103 | UDP **5567** |
| srsUE | TX 2201, RX 2200 | TUN `srsue0` |

## 3. Kontrol döngüsü (bir RL adımı)
1. **Zaman tabanı = radyo saati.** Broker, UE'ye gönderdiği IQ örneklerini sayar (`örnek / 11.52 MHz`). Fizik her 10 ms radyo zamanında bir ilerler. srsRAN ZMQ modunda duvar saatine bağlı olmadığı için eski `sleep(0.5)` yaklaşımı 0.5 s'lik radyo zamanına karşılık gelmiyordu. `status` cevabındaki `radio_rate` (radyo s / duvar s) bu oranı gösterir.
2. `env.step(a)`: aksiyon önceki istekten farklıysa her iki eNB'ye `"<2·A3_dB>,<TTT enum>"` UDP mesajı gider. Yamalı `rrc.cc`, A3 reportConfig'i günceller ve UE'ye `RRCConnectionReconfiguration` yollar. TS 36.331 §5.5.2.6 gereği (srsUE: `remove_varmeas_report` → `trigger_state.erase`) bu işlem TTT sayacını sıfırlar.
3. Env, broker'ın radyo saati 0.5 s ilerleyene kadar `status` ile bekler, sonra `observe` ister. Broker bu aradaki 10 ms'lik her tick'te şunları yapmıştır:
 - eNB loglarından gelen olayları **srsRAN zaman damgasına göre sıralayıp** uygular (`setup`, `ho_in`, `removed`). Serving cell yalnızca bu olaylardan çıkar; "mesafe < 150 m" gibi varsayımlar yoktur.
 - throughput örnekler (Shannon, serving SINR; HO sonrası 50 ms kesinti),
 - T310 radyo bağlantı izlemesi yapar (SINR < −8 dB'de başlar, > −6 dB'de durur, 1 s dolunca RLF),
 - UE srsRAN'de 1 s'den uzun süre hiçbir hücrede değilse `stack_rlf` işaretler.
4. Ödül (`mobility.compute_reward`): `throughput/100 − 1.0·HO − 5.0·ping-pong − 0.1·reconfig − 50·RLF`. Ping-pong, 1 s içinde önceki hücreye geri dönüştür (TR 36.839 minimum kalma süresi). Bölüm RLF ile ya da 500 m'de biter.
5. Reset: eNB'lere `rr.conf` varsayılanı (3 dB / 480 ms) geri yüklenir, broker kanalı `seed` ile yeni bölüm için üretir. Env, UE'nin cell 0'a bağlandığı **olay ile doğrulanana** kadar bekler (en fazla 120 s, sonra hata verir). Ardından `start` ile hareket başlar.

### Broker protokolü (REQ/REP, port 5556, JSON)
| Komut | Cevap |
|---|---|
| `{"cmd":"status"}` | `radio_time`, `serving_cell`, `moving`, `distance`, `radio_rate` |
| `{"cmd":"reset","seed":S,"speed":V?}` | Hareketi durdurur, d = 0, kanalı `seed`'den üretir |
| `{"cmd":"start"}` | Hareketi başlatır, adım sayaçlarını sıfırlar |
| `{"cmd":"observe"}` | Son çağrıdan beri adım özeti (`summary`), `rsrp`, `sinr`, `distance`, `speed`, `serving_cell`, `time_since_ho`, `stack_rlf` |

Broker her log olayını radyo zamanıyla `logs/broker_events.csv` dosyasına da yazar. `scripts/analysis/calibrate_from_broker_events.py` bu dosyadan HO gecikmelerini ölçer.

### Gözlem ve aksiyon uzayı (`handover/observation.py`)
Ajan her 0.5 s'de 10 özellik görür; hepsi [−1, 1] aralığına ölçeklenir. Aksiyon `MultiDiscrete([16, 16])`: A3 offset (0–15 dB) ve TTT (3GPP'nin 16 değeri).

| # | Özellik | Not |
|---|---|---|
| 1 | Serving RSRP | |
| 2 | En güçlü komşunun RSRP'si | N hücrede en güçlü komşu |
| 3 | Serving SINR | RE başına gürültüyle (H19) |
| 4 | Hız | Ölçek aralığı `MotionConfig`'ten |
| 5 | Serving RSRP eğimi (dB/s) | HO'da sıfırlanır |
| 6 | SINR EMA | |
| 7–8 | Son seçilen A3 ve TTT | |
| 9 | Rota üzerindeki konum | `include_position=False` ile kapatılabilir (ablation) |
| 10 | Son HO'dan beri geçen süre | 2026-10-12'de eklendi: 1 s'lik ping-pong cezası için ajanın bu bilgiyi görmesi gerekir |

V5 (Phase 9) 9 özellik kullanıyordu; 10. özellik eklendiği için eski modeller (`models/archive/`) yeni ortamla uyumlu değil.

### Testbed'e özgü önlemler (2026-10-14 canlı testlerinden)
| Önlem | Nerede | Neden |
|---|---|---|
| Reset'te UE cell 0'a bağlandıktan sonra 6 s radyo zamanı bekleme | `config.UE_SETTLE_S`, `env.reset` | srsUE eski serving hücresini 5 s komşu olarak tutuyor ve sahte A3 raporu üretiyordu (H26) |
| eNB1 DL örnekleri eNB0'ın blok uzunluğuna FIFO ile hizalanıyor | `broker_core.StreamAligner` | Kırpma, UE'nin subframe zamanlamasını kaydırıyordu (H27) |
| IQ hesapları float32/complex64 | `broker_core.mix_dl` | float64 kazanç, blokları iki katına çıkarıyordu (H23) |
| eNB logu her satırda diske yazılıyor | `patches/` (srslog `force_flush`) | HO olayları broker'a gecikmesiz ulaşsın (H24) |
| Serving cell, RNTI ve reestablishment takip edilerek belirleniyor | `srslog_events.ServingCellTracker` | Eski bağlamların silinmesi, yeni bağlantıyı koparmasın |
| IQ thread'i çökerse broker hemen çıkar | `broker.py` | srsRAN lockstep'te sonsuza kadar takılmasın |
| İsteğe bağlı UE alıcı gürültüsü (varsayılan kapalı) | `broker_core.UE_SINR_CEILING_DB` | Denendi, H26'yı çözmedi; ileride gerçekçilik için açılabilir |
| eNB ve UE depodan derlenen binary'lerle çalışıyor | `scripts/launch/run_env.sh` | Sistemdeki eski binary'ler veya başka kopyanın build'i karışmasın (H25) |

Hata ayıklama: `BROKER_DEBUG=1 ./scripts/launch/run_env.sh` DL blok boyutlarını yazdırır; `logs/ue.log` srsUE'nin RRC kararlarını (ölçüm raporları, T310, reestablishment) gösterir.

### Kanal modeli (`handover/channel.py`, `config.ChannelConfig`)
- 3GPP TR 36.814 UMa: `PL = 128.1 + 37.6·log10(d_km)`, RE başına 46 dBm − 10·log10(1200), σ = 8 dB, d_corr = 50 m, hız U(10, 33) m/s.
- Shadowing **konuma bağlı** bir AR(1) alanıdır ve bölüm başında seed'den üretilir. Aynı seed, testbed'de ve surrogate'ta aynı kanalı verir.
- SINR, RE başına gürültüyle hesaplanır: −174 + 10·log10(15 kHz) + 9 dB ≈ **−123 dBm**. (Eski kod 20 MHz'lik −101 dBm'i RE başına RSRP ile karşılaştırıyordu, bkz. H19.)

## 4. Bilinen sınırlamalar (özet)
Ayrıntılar ve durumları: `hatalar_ve_cozumler.md` → "Açık sorunlar".
- RSRP, SINR, T310-RLF ve throughput Python modelinden gelir. srsRAN; ölçüm, L3 filtre, A3/TTT, RRC/S1 sinyalleşmesi ve HO gecikmesini sağlar. srsRAN'in kendisinde bağlantı koparsa bu `stack_rlf` olarak ayrıca sayılır.
- ZMQ kanalında gürültü ve hızlı sönümleme yok; UE yalnızca hücreler arası güç farkını görür.
- Surrogate'ın UE zamanlamaları (ölçüm periyodu 200 ms, HO hazırlık 100 ms, kesinti 50 ms) henüz testbed'den kalibre edilmedi.

## 5. Çalıştırma

```bash
pip install -r requirements.txt
```

Tek komutla tüm testbed (arka planda; loglar `logs/` altına yazılır):

```bash
./scripts/launch/run_env.sh
```

Önce boru hattını doğrulayın (sabit 3GPP politikası, 15 bölüm; HO > 0 olmalı):

```bash
python3 scripts/sanity_check_3gpp.py 15
```

Eğitim / baseline / değerlendirme:

```bash
python3 scripts/train_ppo.py --env srsran --run-name live_v6
```

```bash
python3 scripts/benchmark.py --env srsran --episodes 15 --model models/runs/<run>/final.zip
```

Surrogate (srsRAN gerekmez): önce senaryoda öğrenilecek bir şey olup olmadığını ölçün, sonra eğitin.

```bash
python3 scripts/benchmark.py --grid --episodes 200
```

```bash
python3 scripts/train_ppo.py --env surrogate --steps 1000000 --n-envs 8 --run-name sur_v6
```

```bash
python3 scripts/benchmark.py --episodes 300 --model models/runs/sur_v6/final.zip
```

Testler (srsRAN gerekmez):

```bash
python3 -m unittest discover tests
```

Alternatif: `scripts/launch/run_training_tmux.sh` her bileşeni ayrı bir tmux bölmesinde açar.

**Ön koşullar:** srsenb, `srsRAN_4G/build` içinde yama uygulanmış olarak derlenmiş olmalı (`sudo make install` ile `/usr/local/bin/srsue` da güncellenir). Ayrıntılar: `kurulum_rehberi.md`. Bütün komutlar depo kökünden çalışır; `HANDOVER_LOG_DIR` ile log klasörü değiştirilebilir (bu durumda `enb*.conf` içindeki `filename` da güncellenmelidir).

**Sorun giderme:**
- `Address already in use` → önceki süreçleri durdurun (`run_env.sh` bunu kendisi yapar).
- `logs/enb*.log` boşsa → dosya izinlerini kontrol edin (Hata 14).
- UE bağlanmıyorsa → `logs/ue_out.log`, broker çalışıyor mu?
