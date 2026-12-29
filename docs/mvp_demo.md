# MVP demosu

Bu belge, projenin MVP'sini danışman sunumunda göstermek için hazırlanmış demo akışıdır.
Üç bölümden oluşur; hepsini göstermek ~20 dakika sürer. Canlı testbed'e erişim yoksa
Bölüm A ve C tek başına anlamlı bir demodur ve srsRAN gerektirmez.

> **Önce:** `source .venv/bin/activate` ve bütün komutlar depo kökünden.

---

## Bölüm A — Ortak çekirdek ve testler (srsRAN gerekmez, ~2 dk)

**Ne gösteriyor:** sistemin iskeleti ayakta; testbed ve surrogate aynı sözleşmeyi paylaşıyor.

```bash
python3 -m unittest discover tests
```

Beklenen: bütün testler geçer. Takımda ortam–broker protokolünü gerçek ZeroMQ üzerinden sahte
bir testbed'le uçtan uca sınayan bir test de var (`tests/test_env_fake_testbed.py`) — anlatırken
bunu vurgulayın, çünkü testbed olmadan protokolün doğruluğunu gösteren parça budur.

**Anlatım notu (30 sn):** "Senaryo, kanal, ödül ve gözlem tanımı tek yerde; srsRAN ortamı ile
hızlı Python ortamı aynı Gymnasium arayüzünü uyguluyor. Bu yüzden aynı tohumda aynı sonucu
veriyorlar, ve bir ortamda bulduğumuzu diğerinde doğrulayabiliyoruz."

---

## Bölüm B — Canlı LTE testbed'i (srsRAN + Open5GS, ~8 dk)

**Ne gösteriyor:** gerçek LTE protokol yığını üzerinde handover oluyor ve parametreler çalışma
sırasında değişebiliyor. Projenin en ayırt edici parçası budur.

İki terminal açın.

**Terminal 1 — testbed'i başlatın:**

```bash
./scripts/launch/run_env.sh
```

Beklenen: Open5GS çekirdek ağı, iki srsENB ve srsUE sırayla açılır; UE'nin bağlandığını
(`attached`) gösteren satırlar akar. Bu terminal açık kalır.

**Terminal 2 — ön kontrol kapısı:**

```bash
python3 scripts/sanity_check_3gpp.py 5
```

Beklenen çıktı, sabit 3GPP politikasıyla 5 bölüm koşar ve şu özeti yazar:

```
                         testbed   surrogate
success %                  100.0       100.0
RLF %                        0.0         0.0
handovers / episode         1.40        1.40
radio time / wall time: 0.92 (1.0 = real time)
>>> [GATE PASSED] <<<
```

**Sunumda burada durun ve şu üç satırı gösterin:**

1. `success 100 %`, `RLF 0` — testbed çalışıyor, bağlantı kopmuyor.
2. `handovers / episode 1.40 = 1.40` — gerçek LTE yığını ile Python modelimiz **aynı** sonucu
   veriyor. Model sadakatinin ölçüsü bu.
3. `radio time / wall time 0.92` — gerçek zamanın %92'si hızında koşuyoruz; bu, testbed'in
   neden eğitim için değil doğrulama için kullanıldığını açıklar (1 milyon adımlık eğitim
   testbed'de haftalar sürerdi, ns-3'te ~5 saat).

**İsteğe bağlı — çalışma sırasında parametre değişimi:** yamalı srsENB, A3 offset ve TTT'yi UDP
ile canlı kabul ediyor. Log'da ajanın gönderdiği yeni ayar sonrası RRC yeniden yapılandırma
mesajlarını gösterin.

> Testbed `sudo` ister ve CPU'yu yoğun kullanır. Sunumdan önce bir kez prova edin; `performance`
> güç profilinde çalıştırın, aksi halde hız oranı 0.49'a kadar düşer (Deney 13–14).

---

## Bölüm C — Asıl araştırma sorusu: adaptasyon işe yarıyor mu? (srsRAN gerekmez, ~6 dk)

**Ne gösteriyor:** projenin bilimsel çıktısı. Bu, sunumun en önemli parçası.

**1. Politika karşılaştırması:**

```bash
python3 scripts/benchmark.py --scenario corner4_var --episodes 200
```

Beklenen: oracle, en iyi sabit, 3GPP (A3=3 dB, TTT=320 ms) ve rastgele politikaların
ortalama getirileri, %95 güven aralıklarıyla bir tabloda.

**2. Kazanç alanı (headroom):**

```bash
python3 scripts/benchmark.py --scenario corner4_var --episodes 200 --grid
```

Beklenen: arama tohumlarında en iyi sabit ayar seçilir, **ayrı** değerlendirme tohumlarında
raporlanır ve son satırda hıza göre uyarlamanın en iyi sabit ayar üzerindeki kazancı güven
aralığıyla yazılır.

**Anlatım notu (2 dk) — demonun fikri burada:**

> "Beklediğimiz sonuç 'RL kazanır' idi. Ölçtüğümüzde hıza göre uyarlamanın kazanç alanı
> istatistiksel olarak sıfır çıktı. Bölüme göre uyarlamanın üst sınırı bile 2 hücrede %1–2,
> 4 hücrede %4–6. Buna karşılık iyi seçilmiş bir sabit ayar, 3GPP varsayılanını 4 hücrede
> %7–12 geçiyor. Yani kazancın büyük kısmı adaptasyondan değil, **doğru sabit ayardan**
> geliyor. Literatür taramamız bunun nedenini gösterdi: RL tabanlı handover çalışmalarının
> çoğu kendini ayarlanmamış 3GPP varsayılanıyla kıyaslıyor. Biz ayarlanmış sabit ayarı
> baseline aldığımız için çubuğu yükseğe koyduk. SENG 492'de kazanç alanının pozitif olduğu
> senaryoyu (7 hücre, hızlı sönümleme, ölçüm hatası) kuruyoruz."

**3. Sabit ayar taraması (isteğe bağlı, uzun):**

```bash
python3 scripts/analysis/fixed_sweep.py sweep --scenario corner4_var --episodes 150
```

---

## Video çekim planı

Hedef: **6–8 dakikalık** tek parça ekran kaydı. Araç: OBS Studio (ekran + mikrofon) veya
terminal için `asciinema rec demo.cast`.

| # | Süre | Ekran | Anlatım |
|---|---|---|---|
| 1 | 0:00–0:40 | Slayt: başlık, problem tek cümle | Handover nedir, A3 offset ve TTT neden önemli, soru ne |
| 2 | 0:40–1:10 | `tree -L 2` veya README | Depo yapısı: ortak çekirdek, üç ortam, literatür |
| 3 | 1:10–1:50 | `python3 -m unittest discover tests` | Testler geçiyor; ortam–broker protokolü uçtan uca sınanıyor |
| 4 | 1:50–3:30 | Terminal 1: `run_env.sh` (hızlandırılmış) + Terminal 2: `sanity_check_3gpp.py 5` | Gerçek LTE yığını ayakta; 5/5 başarı, RLF 0 |
| 5 | 3:30–4:10 | Aynı çıktıda `1.40 = 1.40` ve `0.92` satırlarını büyüt | Sadakat ve hız: testbed doğrulama için, ns-3 eğitim için |
| 6 | 4:10–5:40 | `benchmark.py --grid` çıktısı | Asıl bulgu: adaptasyonun kazanç alanı dar, sabit ayar güçlü baseline |
| 7 | 5:40–6:30 | Slayt: SENG 492 planı | 7 hücre, GA/GWO, PPO eğitimi, platformlar arası eşdeğerlik |

**Çekim ipuçları**

- Terminal yazı tipini en az 16 pt yapın; koyu zemin üzerine açık renk.
- `run_env.sh` kurulumu ~30 sn sürüyor: kaydı kesmeyin, montajda hızlandırın ve ekrana
  "hızlandırıldı ×4" yazın.
- Uzun koşuları (`--episodes 200`) önceden çalıştırıp çıktıyı bir dosyaya alın; kayıtta
  `cat` ile gösterip "bu koşu 4 dakika sürüyor, çıktısı şu" diyebilirsiniz. Sahte çıktı
  üretmeyin — gerçek koşunun kaydını gösterin.
- Her bölümün başında komutu yazarken birkaç saniye bekleyin; izleyici komutu okusun.
- Sesi ayrı kaydedip üstüne bindirmek, canlı anlatımdan daha temiz çıkar.
