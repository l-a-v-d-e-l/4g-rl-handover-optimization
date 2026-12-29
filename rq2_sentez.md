# RQ2 sentezi: Raporlanan kazançlar hangi baseline'lara karşı ölçülmüş?

**RQ2 (protokol.md):** Raporlanan kazançlar hangi baseline'lara karşı ölçülmüş? Ayarlanmış (tuned) sabit ayar, 3GPP hız ölçeklemesi (MSE) ya da klasik MRO/SON kullanılmış mı? Kaç tohum ve hangi istatistik kullanılmış?

- **Tarih:** 2026-10-25 (güncelleme aynı gün: palas2021multi ve simsek2015mobility eklendi, G1 23 → 25)
- **Güncelleme 2026-11-15b (payda genişletildi; yol haritası 1.6):** Çekirdek dışındaki parametre ailesi adayları tam metinden kodlandı (`rq2_kodlama_aday.csv`; teslim raporu, denetim 5). G1 paydası 30 → 101 (çekirdek 30 + aday 71). **Eski sayılar artık kullanılmaz:** "G1 = 30", "ayarlı sabit 2/30", "parametre ailesinde 1/17" (2026-10-27) ve "0/13" (2026-10-25). Bunlar yalnızca çekirdek kümeye dayanıyordu ve parametre ailesinin paydası eksikti (genel inceleme A3). 2026-11-15 tarihli geçici uyarı maddesi kaldırıldı; içeriği: `rq2_kodlama.csv` geriye dönük düzeltildi (karmakar2023 ve palas2021 `aile = ikisi`; kumar2025 `mse = hayir`; he2023 `PP+HOF`), çekirdekte parametre ailesi 17 → 15 + ikisi 3, güçlü baseline 8 → 7 oldu.
- **Düzeltme 2026-11-15c (Görev K):** H881'in ayarladığı parametre CIO çıktı; `aile_tanim` dar → geniş. Parametre ailesinde dar 46 → 45, geniş 34 → 35 (aday 37 → 36, 25 → 26). Ayarlı / kısmen listesi değişmedi.
- **Güncelleme 2026-10-27:** IEEE Xplore kontrol aramasından 5 eser çekirdeğe alındı (farooq2024holistic, temelli2025supervised, kim2025cooperative, cai2020parameter, liu2024practice); G1 25 → 30. O günkü sayım: parametre ailesinde ayarlı sabit 0/13 → 1/17 (farooq2024holistic). *(2026-11-15b ile geçersiz.)*
- **Düzeltme 2026-11-15:** "Öğrenici sabiti geçmiyor" ifadesi benzaghta2026 için fazla kesindi; tam metinden yeniden okundu ve düzeltildi (genel inceleme raporu A1, A2).
- **Kodlayan:** tek kodlayıcı (sınırlılıklara bakın)
- **Kaynaklar:** `notlar/<bibkey>.md` (rehberli okuma kontrolleri dahil), `sentez/dogrudan_analiz.csv` ve aday PDF'leri
- **Kodlama:** [rq2_kodlama.csv](rq2_kodlama.csv) (çekirdek, 54 satır) ve [rq2_kodlama_aday.csv](rq2_kodlama_aday.csv) (aday, 94 satır)
- **Sayım:** `python3 scripts/rq2_say_birlesik.py --kaydet` → [rq2_sayim_2026-11.txt](rq2_sayim_2026-11.txt). Yalnız çekirdek için eski kip: `python3 scripts/rq2_say.py G1 G2 G3`. Bu dosyadaki tüm sayılar betik çıktısından alındı; elle sayılmadı.

---

## 1. Kodlama kılavuzu

### 1.1 Gruplar (payda)
**İki okuma düzeyi var; sayılar her yerde ayrı verilir:**
- **Çekirdek:** 54 eser (47 + 2026-10-25'te eklenen palas2021multi ve simsek2015mobility + 2026-10-27'de Xplore'dan eklenen 5 eser). Her biri için tam not var (`notlar/`). Öncelik A seçimiyle geldi.
- **Aday:** Çekirdek dışında, G1 aday taramasında (`aramalar/g1_aday_taramasi_2026-11.tsv`) özetten parametre ailesine ya da "aile belirsiz"e düşen kayıtlar. 94 kayıt tam metinden kodlandı: **tam metinden, RQ2 alanları için hafif kodlama; tek kodlayıcı; ikinci kodlayıcı uyumu henüz ölçülmedi.** 77'si ölçüte uyuyor, 17'si uymuyor. Sürüm olarak sayılmayan 4 satır (H920, H584, H574, H1712) çıkınca **sayılan aday: G1 71, G3 2.**
- Aday filtresi (betikte): `olcute_uyum = evet`; `surum` alanı `ayni_calisma` ile başlamıyor ve "bu satır sayılmaz" içermiyor.

**Asıl sayım G1 üzerinden.**

| Grup | Tanım | Çekirdek | Aday | Toplam | Eserler (çekirdek) |
|---|---|---|---|---|---|
| **G1** | Handover / mobilite kontrolü için **öğrenmeye dayalı** yöntem (RL, haydut, çevrimiçi öğrenme, denetimli ML), hareketli UE'lerle bir baseline'a karşı nicel değerlendirme (protokol §5) | 30 | 71 | **101** | voigt, karmakar, shi, yue, yajnanarayana, alsuhli, lacava, kumar, salvatori, colin, kalntis2025, he2023, asghari, kalntis2026, dai, vilhena, shafi, istiaque, alizadeh, akdogan, busacca, badshah, benzaghta2026, palas2021multi, simsek2015mobility, farooq2024holistic, temelli2025supervised, kim2025cooperative, cai2020parameter, liu2024practice |
| G1x | G1 tanımına uyuyor ama künyesi doğrulanmamış (tez); sayıma **girmez** | 1 | 0 | 1 | ebrahimzadehgonbadi2025novel |
| G2 | Öğrenmesiz **uyarlamalı kural** (MRO/SON, MSE, bulanık mantık) | 6 | 0 | 6 | jansen, nie, alhammadi, gannapathy, munoz, lopezperez |
| G3 | **Kalibrasyon** yöntemi (en iyi sabiti çevrimdışı arayan BO / vekil model / sezgisel arama) | 3 | 2 | 5 | benzaghta2025, decarvalhorodrigues, farooq2022; aday: H1639 (umarbinfarooq2022data), H1653 (shodamola2020machine) |
| G4 | Statik tarama ya da analitik model | 4 | 0 | 4 | legg, vasudeva, nguyen, alraih |
| G5 | Saha ölçümü | 2 | 0 | 2 | deng, ghoshal |
| G6 | Handover dışı (platform / RL yöntemi) | 5 | 0 | 5 | barker, polese, tsampazi, edvardsen, mcmanus |
| G7 | Handover tahmini (kontrol yok) | 1 | 0 | 1 | dzaferagic |
| G8 | Derleme | 2 | 0 | 2 | parragavillamar, ankome |

- Aday G3'e üç kayıt geçti (H1639, H1712, H1653; denetim 4 G3 önceliği); H1712, H1639'un konferans sürümü olduğu için sayılmıyor.
- Aday tablosunda çekirdek dışı G2, G4–G8 eserleri kodlanmadı (kapsam yalnız G1 adayları); o sütunlardaki 0'lar "yok" değil "kodlanmadı" anlamındadır.

**Aile (G1 içinde):**

| Aile | Çekirdek | Aday | Toplam |
|---|---|---|---|
| Parametre ayarı (A3 / TTT / CIO / eşik / HOM; bizim ailemiz) | 15 | 58 | 73 |
| İkisi birden | 3 | 4 | 7 |
| **Parametre ailesi (parametre + ikisi)** | **18** | **62** | **80** |
| · dar tanım (A3 offset / Hys / HOM / TTT) | 9 | 36 | 45 |
| · geniş tanım (CIO, eşikler vb.) | 9 | 26 | 35 |
| Doğrudan handover kararı | 12 | 9 | 21 |

### 1.2 Değişkenler ve kod tanımları
| Değişken | Kodlar | Tanım |
|---|---|---|
| `sabit_baseline` | **ayarli** | Sabit ayar, **bu senaryo için** tarama ya da optimizasyonla bulunmuş ve öneriyle doğrudan kıyaslanmış. |
| | **kismen** | Sabit ayar senaryoya kısmen uyarlanmış: birkaç standart konfigürasyonun en iyisi, yalnız bir alt senaryoda bilinen optimum, ya da baseline'ın kendisi dengeli bir sabit noktaya yakınsıyor. |
| | **ayarsiz** | Sabit ayar var ama varsayılan / literatür / üretici / operatör değeri, uç değerler ya da değeri yazılmamış. |
| | **yok** | Sabit parametreli bir baseline hiç yok (yalnız öğreniciler, oracle ya da parametresiz kural). |
| `mse` | evet / hayir | 3GPP hız ölçeklemesi (MSE) ya da türevi (EMSE) baseline olarak var mı. |
| `uyarlamali_klasik` | ayarli / ayarsiz / yok | Öğrenmesiz uyarlamalı yöntem (MRO kuralı, dinamik TTT, bulanık mantık, MSE) var mı; ayarlanmış mı. |
| `yalniz_ogrenen_veya_oracle` | evet / hayir | Baseline'ların **tamamı** öğrenici ya da oracle mı. |
| `tohum` | sayı / coklu-sayisiz / yok | Bağımsız koşu, tohum ya da tekrar sayısı. |
| `belirsizlik` | GA / std / bant / test / yok | Güven aralığı, standart sapma, gölgeli bant ya da anlamlılık testi. |
| `basarisizlik_olcutu` | PP+RLF / PP+HOF / ... / yalniz_PP / yok | Ödünleşimin iki tarafı (ping-pong ve RLF/HOF) ölçülmüş mü. `yalniz_PP` (2026-11-15): yalnızca ping-pong (HO sayısıyla birlikte olabilir); RLF, HOF ya da erken/geç HO yok. |
| `aile_tanim` | dar / genis / uygulanamaz | Parametre ailesinde ayarlanan şey A3 offset / Hys / HOM / TTT mi (dar), yoksa CIO, eşik vb. mi (geniş). Parametre HOM adıyla ayarlanıyorsa dar (denetim 1). |
| `bayraklar` | serbest liste | Kontrollerde bulunan değerlendirme sorunları (aşağıda). |
| `sonuc_ayarliya_karsi` (yalnız aday tablosu) | benzer / ogrenici_iyi / kiyas_gecersiz | Ayarlı ya da kısmen ayarlı sabite karşı sonuç. Çekirdekte bu sütun yok; sonuç §2.1 metninde. |

**"Güçlü baseline" (birleşik ölçüt):** Ayarlı ya da kısmen ayarlı sabit, **veya** MSE, **veya** ayarlı uyarlamalı klasik yöntem.

**Bayraklar:**
- `bilgi_asimetrisi`: Öneri, baseline'ın kullanmadığı bir bilgiyi (yük, konum, link ışını, hız) kullanıyor.
- `dongusel`: Ödül ile değerlendirme ölçütü aynı.
- `karsi_olgusal_yok`: Kayıtlı veride eylemin sonucu gözlenemiyor.
- `ic_tutarsizlik`: Metin, şekil ya da tablo çelişkisi.
- `ayar_emegi_asimetrik`: Öneri ayarlanmış, baseline ayarlanmamış (açıkça belirtilmiş).
- `odul_tanimsiz`: Ödül fonksiyonu tanımlanmamış.
- `offpolicy_vekil`: Değerlendirme, veriden öğrenilmiş bir vekil modelle yapılmış.
- `kendi_varyantina_karsi`: Ana kıyas, yöntemin kendi varyantına karşı.
- `butce_esitsiz`: Yöntemler eşit olmayan bütçelerle karşılaştırılmış.
- `kotu_baslangic`: Kazanç kötü bir başlangıç noktasına göre raporlanmış.
- `kalibrasyon`: Öğrenici fiilen tek bir sabit ayar üretiyor (durum ortam dinamiğini taşımıyor ya da çıktı bir başlangıç/tablo yapılandırması); zamanla uyarlama test edilmiyor. (2026-10-27)
- `birim_belirsiz`: Örnek verimliliği kıyasında birimler (epok, iterasyon) eşdeğer değil ya da tanımsız. (2026-10-27)
- `tek_kosu`: Sonuçlar tek bir kısa koşudan. (2026-10-27)
- `alinti_kiyas`: Kıyaslanan sayılar başka makalelerden alınmış; yazarlar o yöntemi kendi senaryolarında çalıştırmamış. (2026-11-15)

**Kodlama kuralları (2026-11-15, denetim 1):**
- Bir baseline ancak yazarlar onu **kendi senaryolarında çalıştırdıysa** kodlanır (`sabit_baseline`, `mse`, `uyarlamali_klasik`). Başka makalelerden alınan sayılar baseline sayılmaz; `alinti_kiyas` bayrağı konur.
- `kalibrasyon` bayrağı, yazarların öğrenme diye adlandırdığı ama fiilen ızgara taraması ya da artımsal arama olan yöntemleri de kapsar (hıza göre birer sabit ayar üretenler dahil). Sayımlar bu bayrağı taşıyan eserlerle ve onlarsız verilir (§2.6).
- **G3 önceliği (denetim 4):** Yöntemi vekil model / BO / sezgisel arama ile **en iyi sabit ayarı çevrimdışı arayan** çalışmalar, yazarlar "makine öğrenmesi" dese bile G3'tür (§1.1'deki tanım) ve G1 paydasına girmez (ör. farooq2022machine, H1639, H1653). G1 içindeki `kalibrasyon` bayrağı, çevrimiçi öğrenici / RL olarak sunulan ama fiilen tek ayar üreten yöntemler içindir (ör. H828, H2098).
- `belirsizlik` alanında birleşik kodlar yazılabilir (`GA+test`, `std+test`). `belirsiz` hiçbir alanda geçerli bir kod değildir; eser yeniden okunur.
- **Bu kurallar çekirdekteki 30 G1 satırına kısmen geriye dönük uygulandı** (2026-11-15, commit 1a6f4e2: karmakar, palas, he2023, farooq2022, kumar2025; istiaque2025 `diger`). Hâlâ yapılmayan: hareketlilik koşulunun (protokol §5) 30 çekirdek satırında tek tek doğrulanması.

---

## 2. Sonuçlar (G1: çekirdek 30 + aday 71 = 101)

*Aday sütunu tam metinden hafif kodlamadır (tek kodlayıcı; ikinci kodlayıcı uyumu henüz ölçülmedi). Kaynak: [rq2_sayim_2026-11.txt](rq2_sayim_2026-11.txt), bölüm A.*

### 2.1 Baseline türleri
| Ölçüt | Çekirdek (n = 30) | Aday (n = 71) | Toplam (n = 101) |
|---|---|---|---|
| **Ayarlı sabit baseline** | 2 (benzaghta2026, farooq2024) | 3 (H828, H1940, H827) | **5** |
| Kısmen ayarlı sabit | 5 (alsuhli, kalntis2026, alizadeh, simsek, temelli) | 2 (H944, XP100) | 7 |
| Ayarsız sabit | 17 | 52 | 69 |
| Sabit baseline yok | 6 | 14 | 20 |
| **3GPP MSE baseline** | 0 | 0 | **0** |
| Uyarlamalı klasik: ayarlı | 2 (alizadeh, temelli) | 1 (H753) | 3 |
| Uyarlamalı klasik: ayarsız | 5 | 34 | 39 |
| Baseline'ların tamamı öğrenici / oracle | 4 (he2023, dai, busacca, badshah) | 5 (H1052, H42, H2104, H24, H413) | 9 |
| **En az bir güçlü baseline** | 7 | 6 | **13** |

- Güçlü baseline listesi: alsuhli, kalntis2026, alizadeh, benzaghta2026, simsek, farooq2024, temelli; H828 (diasakos2026deep), H944 (mwanje2016cognitive), H1940 (parameswaran2022cognitive), H753 (shahid2026mobility), XP100 (tiwana2010statistical), H827 (khan2026reinforcement).
- Çekirdekte MSE artık 0: kumar2025'in EMSE'si başka makaleden alıntı (`alinti_kiyas`; 2026-11-15).
- **Aday tablosunda da MSE 0 (2026-12-03, Umut onayı):** H1063 (klein2013fuzzy) `mse = evet → hayir`. VC TTT hızlı kullanıcılara 320 ms veriyor (REF 160 ms); 3GPP ölçeklemesi TTT'yi sf ≤ 1 ile kısaltıyor (TS 36.331 §5.5.6.2). Yön ters ve tek sabit değer. Sonuç: kodlanan 101 G1 çalışmasının hiçbirinde 3GPP MSE baseline olarak yok. Güçlü baseline 14 → 13 (klein'ın tek güçlü ölçütü MSE'ydi). Rehberli okuma #62; sayım `scripts/rq2_say_birlesik.py --kaydet` ile yenilendi.

**Aileye göre sabit baseline:**

| Alt küme | n (çek. / aday / top.) | ayarlı | kısmen | ayarsız | yok |
|---|---|---|---|---|---|
| **Parametre ailesi** (parametre + ikisi) | 18 / 62 / **80** | 2 / 2 / **4** | 4 / 2 / **6** | 10 / 45 / 55 | 2 / 13 / 15 |
| · dar tanım | 9 / 36 / 45 | 1 / 2 / 3 | 1 / 1 / 2 | 5 / 28 / 33 | 2 / 5 / 7 |
| Doğrudan karar | 12 / 9 / 21 | 0 / 1 / 1 | 1 / 0 / 1 | 7 / 7 / 14 | 4 / 1 / 5 |

**Ana cümle (Türkçe taslak):** "Şu ana kadar kodlanan parametre ailesi çalışmalarında ayarlı ya da kısmen ayarlı sabitle kıyas nadirdir (80 çalışmadan 10'u; çekirdekte 18'den 6'sı, adaylarda 62'den 4'ü) ve bunların hiçbiri öğrenicinin üstünlüğünü anlamlılık testiyle göstermez. Aday tablosundaki dört çalışmanın ikisinde sonuç benzerdir (H828, H944), ikisinde istatistiksiz küçük bir kazanç raporlanır (H1940, XP100). Doğrudan karar ailesinde bir çalışma (H827) istatistik testli kazanç raporlar; ablasyonu kazancın çoğunun öğrenmeden değil eklenen mekanizmalardan geldiğini gösterir."
- *Neden "anlamlılık testiyle":* 10 çalışmanın hiçbirinde `belirsizlik` kodu test içermiyor (tablodan). Çekirdekteki üç kısmen ayarlı çalışma GA ya da std veriyor (alsuhli GA, simsek GA, alizadeh std); bunların sabite karşı farkının GA ile ayrışıp ayrışmadığı bu yenilemede yeniden okunmadı. Bu yüzden "istatistikle göstermez" genellemesi çekirdeğin tamamı için yazılmaz.
- **Yazılmayacak cümleler:** "öğrenici ayarlı sabiti geçemez / hiç geçmiyor"; "literatürde yok"; "ilk".

**Ayarlı sabite karşı sonuç: çekirdek (2026-10-27; düzeltme 2026-11-15):** Ayarlı sabitle kıyaslayan iki çekirdek çalışmanın hiçbiri, zamanla uyarlamanın iyi ayarlanmış bir sabite üstünlüğünü göstermiyor.
- benzaghta2026: PPO, BO ile ayarlanmış sabitle benzer sonuç veriyor; yazarlar "comparable" diyor (Böl. IV-C, Şekil 9). Ping-pong: 3 km/h'de PPO %35, HD-BO %32; 30 km/h'de PPO %5, HD-BO %7 (yazarlar: PPO "slightly better"); 60 km/h'de PPO ≈ %0. Tohum ve güven aralığı yok. PPO çok daha fazla iterasyon istiyor (Tablo III; 30 km/h'de 14.000'e karşı 60).
- farooq2024: SAC da tek bir sabit ayar üretiyor; kaba kuvvetin bulduğu ızgara optimumuna yaklaşıyor ama **tanım gereği onu geçemez** ("near-optimal", "modest reduction"; Böl. III-B, Şekil 3). Avantajı yalnız ≈7 kat daha az değerlendirme (birimler belirsiz).
- İki çalışmada da öğrenici fiilen bir **kalibrasyon** aracı olarak kullanılıyor; zamanla uyarlamanın sabite karşı değeri test edilmiyor.
- Çekirdekteki kısmen ayarlı dört parametre ailesi çalışmasının sonucu §3'te (madde 1, 2, 9, 11).

**Ayarlı ya da kısmen ayarlı sabite karşı sonuç: aday, parametre ailesi (2026-11-15b; tam metinden hafif kodlama):**
- **H828 (diasakos2026deep), ayarlı → benzer.** Eylem kümesinin beş sabit histerezis değerinin her biri baseline olarak çalıştırılmış: "The Fixed-hyst(k) schemes apply static hysteresis margins from a discrete set {H₀,…,H₄}, which also defines the discrete action space of both DQN and PPO." (Böl. III-E). Tablo IV (HO başarısı / HOF): PPO = DQN 0.7509 / 124.55; Fixed-hyst(0) 0.7423 / 128.85. İki ajan da aynı düşük histerezis politikasına yakınsıyor (`kalibrasyon`). Tohum ve belirsizlik yok.
- **H944 (mwanje2016cognitive), kısmen → benzer (120 km/h'de öğrenici iyi).** Referans, sabit hızlı parametre taramasından alınan en iyi statik ayar ("the best static settings as obtained from table III in the parameters sensitivity analysis"; Böl. V-E). Değerlendirme senaryosunda hızlar değiştiği için referans bu senaryo için taranmamış (`kismen`). Öğrenici referansa "eventually equivalent"; hızların geniş dağıldığı 120 km/h'de öğrenmeden sonra "consistently better" (Şekil 8b; sayı ve istatistik yok).
- **H1940 (parameswaran2022cognitive), ayarlı → öğrenici iyi (bileşik KPI'da, küçük).** Baseline, rastgele keşif aşamasında en yüksek ortalama KPI'yı veren ayar (Hys 1 dB, TTT 160 ms; Böl. VII-B). Tablo IV: KPI_MRO 39.82 → 41.28 (+%3.7); HFR 0.131 → 0.109; PPR 0.145 → 0.193 (kötüleşme). İstatistik yok.
- **XP100 (tiwana2010statistical), kısmen → öğrenici iyi.** Referans HM = 6 dB, önceki bir yayında ([10]) aynı ağ için taranmış ("varying it uniformly from 0.05 to 12 in steps of 0.15 for all the eNBs"; Böl. V-A), ama farklı bir ölçüt bileşimiyle (PPR + BCR + DCR) ve tek ağ geneli sabit olarak. Ayrı bir arıza senaryosu yok: eNB 13, bu referansla kötü çalıştığı için örnek olarak seçilmiş (Böl. V-B; düzeltme 2026-12-03, rehberli okuma #61). Sorunlu eNB'nin BCR'si %9.52 → %4.73 (Böl. V). İstatistik yok.

**Doğrudan karar ailesi: H827 (khan2026reinforcement), ayarlı → öğrenici iyi (istatistik testli).**
- **Tasarım:** Tablo Q-learning + uzman önsel; eylemler {IDLE, MEASURE, DAPS_ON, FORCE_HO}; A3 parametresi ayarlamıyor. Baseline "Optimized A3-TTT", doğrulama ızgarasından seçilmiş: "The best validation configuration uses TTT = 0.08 s and offset = 2.0 dB" (Böl. 5.2).
- **İstatistik:** 30 eşleştirilmiş koşu, %95 GA, iki yönlü Wilcoxon + Holm (Böl. 5.1). Tablo 4 (Optimized A3-TTT → öneri): HO oranı 0.93 → 0.68 /dk; ping-pong %0.26 → %0.00; RLF 0.04 → 0.02 /dk; sinyalleşme 27.10 → 3.05 mesaj/s; enerji/Mbit 65.71 → 36.99.
- **Ablasyon (Böl. 6, Tablo 12):** RL'siz kural varyantı (Rule-TTB-SDAPS-NoRL) gecikme 16.79 ms, enerji 23.81, sinyalleşme 2.53 ile tam yöntemden kötü değil; ping-pong %3.42, HO oranı 1.10 /dk. RL'nin görünen katkısı ağırlıkla ping-pong ve HO oranında (denetim 5 Tablo 12'yi okudu).
- **Üç kayıt:** (1) Seçilen TTT ızgaranın alt kenarında; optimum ızgaranın dışında olabilir. (2) Tek UE, tek boyutlu soyut senaryo (Böl. 4). (3) Bilgi asimetrisi: öneri TTB, kuyruk ve gecikme bilgisini kullanıyor; baseline kullanmıyor.
- **Anlamı:** "Öğrenici ayarlı sabiti hiç geçmiyor" yazılamaz. Ama bu kazanç parametre ayarı ailesinden değil ve çoğu öğrenmeden gelmiyor.

**Duyarlılık (H60):** H60'ın referansı (HM = 6 dB) XP100 ile aynı yayından geliyor; H60 metni taramayı anlatmadığı için `ayarsiz`. `kismen` sayılırsa parametre ailesinde ayarlı ya da kısmen ayarlı 10 → 11 (aday 4 → 5); yalnız kısmen 6 → 7 (betik bölüm C).

### 2.2 İstatistik
| Ölçüt | Çekirdek (n = 30) | Aday (n = 71) | Toplam (n = 101) |
|---|---|---|---|
| Tohum / tekrar bilgisi var | 11 | 14 | 25 |
| Tohum sayısı belli | 8 | 13 | 21 |
| Tohum yok | 19 | 57 | 76 |
| · parametre ailesinde tohum yok | 10 / 18 | 52 / 62 | 62 / 80 |
| Belirsizlik gösterimi (GA / std / bant / test) | 6 | 6 | 12 |
| · parametre ailesinde | 5 / 18 | 4 / 62 | 9 / 80 |
| Anlamlılık testi | 1 (yue: std + Wilcoxon; n = 5 ile p ≥ 0.0625) | 1 (H827: GA + Wilcoxon + Holm) | 2 |
| **Güçlü baseline + sayısı belli tohum + belirsizlik** | 2 (alsuhli, alizadeh) | 1 (H827) | **3** |

- Çekirdekte tohum sayısı belli 8: karmakar (100 × 2 s), yue (5–6), alsuhli (10), asghari (10), vilhena (33), alizadeh (2 + 2), palas (50), liu (20 deneme).
- Adayda tohum sayısı belli 13: H548 (100), H573 (200), H549 (1), H944 (120), H1107 (100), H881 (50), H273 (50), H538 (5), H639 (10), H546 (10), H1093 (15), H827 (30), XP082 (500). H549'daki "1" tek koşudur; betik onu "sayısı belli" sayıyor (eski kiple tutarlı).
- Belirsizlik gösterimi: çekirdekte yue (std + test), alsuhli (GA), salvatori (bant), vilhena (GA), alizadeh (std), simsek (GA); adayda H573 (std), H549 (std), H273 (bant), H546 (GA), H1093 (GA), H827 (GA + test).

### 2.3 Ödünleşimin iki tarafı (`basarisizlik_olcutu`)
| Kod | Çekirdek | Aday | Toplam | · parametre ailesi (top.) |
|---|---|---|---|---|
| Hem ping-pong hem RLF (PP+RLF) | 3 | 13 | 16 | 15 |
| Ping-pong + HOF | 5 | 12 | 17 | 13 |
| Yalnız ping-pong (`yalniz_PP`) | 0 | 5 | 5 | 5 |
| Yalnız HOF | 3 | 5 | 8 | 7 |
| HOF + RLF | 1 | 1 | 2 | 2 |
| HO başarısı | 1 | 5 | 6 | 5 |
| Yalnız HO sayısı | 2 | 4 | 6 | 3 |
| Erken + geç HO | 2 | 0 | 2 | 2 |
| HO başarısı + paket kaybı | 1 | 0 | 1 | 0 |
| Diğer | 1 | 10 | 11 | 10 |
| Hiçbir başarısızlık ölçütü yok | 11 | 16 | 27 | 18 |

### 2.4 Değerlendirme sorunları (bayraklar; eser sayısı)
| Bayrak | Çekirdek | Aday | Toplam |
|---|---|---|---|
| Bilgi asimetrisi | 9 | 12 | 21 |
| İç tutarsızlık | 7 | 5 | 12 |
| Kendi varyantına karşı | 1 | 9 | 10 |
| Kalibrasyon (öğrenici tek sabit ayar üretiyor) | 3 (farooq2024, temelli, cai) | 4 (H2098, H2096, H828, XP017) | 7 |
| Off-policy vekil | 1 | 5 | 6 |
| Döngüsel (ödül = ölçüt) | 2 | 3 | 5 |
| Karşı-olgusal sonuç yok | 2 | 3 | 5 |
| Tek koşu | 1 | 4 | 5 |
| Alıntı kıyas | 1 (kumar) | 2 (H2098, H698) | 3 |
| Ödül tanımsız | 2 | 0 | 2 |
| Kötü başlangıç | 0 | 2 | 2 |
| Ayar emeği asimetrik | 1 | 0 | 1 |
| Birim belirsiz | 1 | 0 | 1 |

- Adayda en sık sorun "kendi varyantına karşı" (9 / 71): ana kıyas yöntemin kendi ablasyonlarına ya da önceki sürümüne karşı (ör. Mısır grubunun H538, H639, H684, H2104 çalışmaları).

### 2.5 Karşılaştırma grupları (G2, G3)
- **G2, uyarlamalı kurallar (n = 6, yalnız çekirdek):**
 - Güçlü baseline 5 / 6 (jansen, nie, alhammadi, munoz, lopezperez). MSE 2 / 6 (nie, alhammadi).
 - Tohum sayısı belli 1 / 6 (lopezperez, 100 drop); belirsizlik gösterimi 0 / 6.
- **G3, kalibrasyon yöntemleri (çekirdek 3 + aday 2 = 5):** Yöntemlerin kendisi ayarlı sabiti arıyor. Çekirdekte verimlilik iddiaları eşit olmayan bütçelerle (2 / 3: decarvalho, farooq). Adaydaki H1639 ve H1653 aramayı vekil model üzerinde yapıyor; kıyas `kiyas_gecersiz` kodlandı (`offpolicy_vekil`).
- **Gözlem:** Öğrenmesiz uyarlamalı çalışmalar (G2) güçlü baseline'ı öğrenmeye dayalı çalışmalardan **daha sık** kullanıyor (5/6'ya karşı 13/101; 2026-12-03 öncesi 14/101). Ama G2 küçük ve yalnız çekirdekte; istatistik açısından onlar da zayıf.

### 2.6 Çift sayım: `kalibrasyon` bayraklı çalışmalar çıkarılınca
*Kaynak: betik bölüm B. Çıkarılanlar: farooq2024, temelli, cai (çekirdek); H2098, H2096, H828, XP017 (aday).*

| Ölçüt | Bayraklılar dahil (çek. / aday / top.) | Bayraklılar hariç (çek. / aday / top.) |
|---|---|---|
| G1 | 30 / 71 / 101 | 27 / 67 / 94 |
| Parametre ailesi | 18 / 62 / 80 | 15 / 58 / 73 |
| · dar / geniş (toplam) | 45 / 35 | 40 / 33 |
| Parametre ailesinde ayarlı sabit | 2 / 2 / 4 | 1 / 1 / 2 |
| Parametre ailesinde kısmen ayarlı sabit | 4 / 2 / 6 | 3 / 2 / 5 |
| Parametre ailesinde ayarlı ya da kısmen | 6 / 4 / 10 | 4 / 3 / 7 |
| Dar tanımda ayarlı ya da kısmen | 2 / 3 / 5 | 1 / 2 / 3 |
| Güçlü baseline (bütün G1) | 7 / 6 / 13 | 5 / 5 / 10 |
| Parametre ailesinde tohum yok | 10 / 52 / 62 | 7 / 48 / 55 |

- **Neden ayrı:** Bayraklı çalışmalarda öğrenici fiilen tek bir sabit ayar üretiyor; "ayarlı sabite karşı" kıyas orada "uyarlama vs sabit" değil, "iki kalibrasyon yönteminin verimliliği" kıyasıdır. Bayraklılar çıkınca, **zamanla uyarlayan** bir öğreniciyi ayarlı sabitle kıyaslayan parametre ailesi çalışması 2'ye iner (benzaghta2026, H1940); kısmen ayarlılarla 7.

---

## 3. Sınırda kalan kodlar ve belirsizlikler
**Çekirdek:**
1. **alsuhli → kısmen:** Optimum sabit CIO yalnız sentetik senaryoda biliniyor ve RL ona yakınsıyor. Gerçekçi senaryoda yalnız CIO = 0 var.
2. **alizadeh → sabit "kısmen", uyarlamalı "ayarlı":** Endüstri tipi MRO kuralı, fiilen kalibre edilmiş bir sabit CIO'ya yakınsıyor. İkisi birden işaretlendi.
3. **kalntis2026 → kısmen:** Birkaç 3GPP (CL, TTT) konfigürasyonunun en iyisi raporlanıyor. Tam tarama değil.
4. **kumar → MSE hayır (2026-11-15):** EMSE sayıları başka makaleden alıntı; yazarlar kendi senaryolarında çalıştırmamış (`alinti_kiyas`). 2026-10-27'de "MSE evet, iyimser kod" olarak sayılıyordu.
5. **karmakar → ayarsız:** Baseline'lar (REM, CMAB) başka mekanizmalar. İçlerindeki statik TTT/Hys değerleri verilmiyor. "Statik" bilgisi özet düzeyi okumandan; **doğrulamadım**.
6. **lacava, salvatori → ayarsız:** RRM ve SON eşikleri sabit ve literatürden. SON2 / Δ-CIO uyarlamalı ama ayarlanmamış.
7. **benzaghta2026 → ayarlı:** HD-BO ile hücre başına ve tek eşikli sabitler aranıyor. Çekirdekte tam ayarlı ve kalibrasyon bayraksız tek örnek.
8. **palas2021multi → ayarsız, MSE hayır:** Klasik HO'nun Hys/TTT değerleri verilmiyor. Q-learning'in eylem tablosu (Tablo 2) kendisi hıza bağlı bir ölçekleme (MSE benzeri), ama MSE bir baseline olarak yok. Q-learning'in katkısı ayrıca ölçülmemiş.
9. **simsek2015mobility → kısmen:** Klasik HO için ortak sabit REB değerleri (0, 3, 6, 9 dB) gösterilmiş; ama hücre başına değil ve öğrenicinin eylem aralığı 18 dB'ye kadar. HOF karşılaştırmasında klasik CRE'siz. Olumlu: Yalnız-uzun-vadeli ablation var.
10. **farooq2024 → ayarlı (2026-10-27):** Kaba kuvvet tüm ızgarayı tarıyor; aynı senaryo için en iyi sabit. Ama SAC'in kendisi de bir sabit ayar üretiyor; kıyas "uyarlama vs sabit" değil, "iki kalibrasyon yönteminin verimliliği". `kalibrasyon` bayrağı bu yüzden.
11. **temelli → sabit kısmen, uyarlamalı ayarlı:** Ağ geneli sabit HOM yalnız 0/3/8 dB; H-MRO en iyi başlangıçla (8 dB) kıyaslanıyor. Öğrenici denetimli (RL değil) ve bir başlangıç yapılandırması üretiyor.
12. **kim2025 → sabit ayarsız:** Sonuçlar değerleri verilmeyen bir sabit referansa normalize. LC-MRO uyarlamalı klasik (ayarsız). Yöntemin kendi hıza göre TTT tablosu MSE benzeri ama baseline değil.
13. **cai → ayarsız, kalibrasyon:** "3GPP önerilen" sabitin değerleri yok. Q-learning'in durumu ortamı temsil etmiyor; fiilen hız başına arama.
14. **liu → doğrudan, ayarsız:** Gerçek 5G RAN; xApp hedef hücre seçiyor. Baseline en yüksek RSRP. 20 deneme (tohum sayısı belli) ama belirsizlik yok.
15. **Tohum "yok" kodları:** Metinde tohum / tekrar bilgisine rastlanmayanlar. Tam metinde gözden kaçmış bir cümle olabilir (tek okuma).

**Aday (2026-11-15b):**

16. **H60 (tiwana2014self) / XP100 (tiwana2010statistical):** Aynı grup, aynı referans HM = 6 dB. XP100 taramanın aynı ağ için yapıldığını alıntılıyor → `kismen`; H60 taramayı anlatmıyor → `ayarsiz` (duyarlılık §2.1).
17. **H2098 (adel2018optimization):** "Q-learning" fiilen her hız için HOM × TTT ızgarasının tamamını simüle ediyor; hız başına tek ayar (`kalibrasyon`). Tablo 3'teki literatür satırları alıntı görünüyor (`alinti_kiyas`); "Standard LTE" satırının yazarlarca çalıştırıldığı varsayımıyla `ayarsiz`. H920 bunun önceki sürümü, sayılmıyor.
18. **H1063 (klein2013fuzzy) → MSE hayır (2026-12-03'te evet'ten düzeltildi; Umut onayı):** VC TTT (yüksek hızlılara sabit 320 ms; REF 160 ms) yazarlarca çalıştırılmış (Böl. IV-A/B). Ama 3GPP ölçeklemesinin (TS 36.331 §5.5.6.2; sf-Medium / sf-High ≤ 1, yani TTT kısalır) ters yönünde ve tek sabit değer; MSE ya da türevi sayılmaz. Rehberli okuma #62.
19. **H881 (narmeen2025deep) → geniş (Görev K, 2026-11-15):** Öğrenici yalnız UE hızını tahmin ediyor; HO ayarını bulanık mantık yapıyor. Tam metin yeniden okundu: bulanık denetleyicinin çıkışı hücreye özgü CIO (Böl. III-C, s. 4). `aile_tanim` dar → geniş; aday dar 37 → 36, geniş 25 → 26.
20. **Alıntı kıyaslar:** kumar2025 (çekirdek), H2098, H698. Alıntılanan yöntemler baseline sayılmadı.
21. **Metin ve yöntem örtüşmeleri (yazarlar farklı; sürüm sayılmadı, ayrı sayıldı):** H579 ↔ H944; H1622 ↔ H182; H698 ↔ H947. Ayrıca aynı grubun farklı çalışmaları: H1709 ↔ H1381, Mısır grubu (H538, H639, H684, H774, H2104). Sentezde bunlar bağımsız kanıt gibi ağırlıklandırılmamalı.

---

## 4. Sınırlılıklar
- **Tek kodlayıcı:** Kodlamayı tek kodlayıcı yaptı. Aday tablosu için denetçi (ana oturum) yaklaşık 15 eserin ilgili pasajlarını PDF'ten okudu; ayarlı / kısmen kodlarının tamamı denetlendi; 94 satırın çoğu ikinci bir gözle okunmadı. **İkinci kodlayıcı uyumu henüz ölçülmedi** (Aşama 2'de zorunlu).
- **İki okuma düzeyi:** Çekirdek 30 G1 eseri tam notla; aday 71 eseri tam metinden yalnız RQ2 alanları için hafif kodlamayla. Sayılar bu yüzden her yerde çekirdek / aday / toplam diye ayrı verilir.
- **Doğrudan karar ailesi eksik:** Çekirdek dışındaki doğrudan karar adayları tam metinden kodlanmadı (G1 aday taramasında doğrudan karar ailesi: özetten 92 uyuyor (B 32, C 60), 26 belirsiz (B 6, C 20); `aramalar/g1_aday_taramasi_2026-11.tsv`, arama kaydı 1.3b). Doğrudan karar ailesi sayıları (12 + 9) bu yüzden ailenin tamamını temsil etmez. Örneklem listesi Görev P'de hazırlandı; kapsam kararı Umut'ta.
- **Erişilemeyenler:** H2097 (SPIE, erişim yok) ve H21 (DOI'siz tez) kodlanmadı.
- **Sürüm:** 12 aday ön baskıdan kodlandı (yayımlanmış sürüme erişilemedi ya da ön baskı açıktı); yayımlanmış sürümle sayılar farklı olabilir. 2 aday (H2410, XP066) metin katmanı olmadığı için sayfa görüntülerinden okundu.
- **Özet sınıflaması iyimser:** Özette "uyuyor" denen adayların yaklaşık %10'u tam metinde ölçüt dışı çıktı (60'tan 6'sı; teslim raporu §4). Kodlanmamış doğrudan karar adayları için de benzer bir kayıp beklenmeli.
- **Örneklem:** Çekirdek öncelik A seçimiyle geldi; aday kümesi G1 aday taramasının (2026-11) parametre ailesi kayıtlarıdır. İkisi birlikte bile bütün literatürü temsil etmeyebilir. Sayımlar "şu ana kadar kodlanan çalışmalarda" diye raporlanmalı.
- **Kod sınırları yoruma açık:** Özellikle "kısmen" kodu. Sınırda kalanlar §3'te tek tek yazıldı.
- **Ölçüt değil uygulama:** Kodlar, makalenin **ne raporladığına** dayanıyor; yapılmış ama yazılmamış bir şey "yok" görünür.

---

## 5. Sorular

1. RQ2'nin ana sonucu nedir? Tek cümlede nasıl yazılır ve hangi koşullarla birlikte yazılmalı?
2. Bu sonuç, bizim "headroom ≈ 0" tipi bir bulgumuz olursa onu nasıl bir **katkıya** dönüştürebilir?
3. Neden öğrenmesiz uyarlamalı çalışmalar (G2), öğrenmeye dayalı çalışmalardan daha sık güçlü baseline kullanıyor olabilir?
4. Kendi deney tasarımımız bu tablonun neresinde durmalı? Hangi kodları "evet" yapmalıyız?
5. H827 anlatıyı değiştiriyor mu?
6. `kalibrasyon` bayraklı çalışmalar neden ayrı sayılıyor?
7. Dar ve geniş tanım neden ayrı?
8. Payda 30'dan 101'e çıkınca sonuç neden değişmedi de cümle değişti?

## 6. Cevaplar

##### 1. Ana sonuç ve yazımı
- **Ana sonuç (2026-11-15b):** Şu ana kadar kodlanan 101 öğrenmeye dayalı handover çalışmasının (çekirdek 30 + aday 71) 5'i öneriyi senaryoya göre **ayarlanmış** bir sabit ayarla, 7'si kısmen ayarlı bir sabitle kıyaslıyor; 69'unda sabit ayarsız, 20'sinde sabit baseline yok. 3GPP MSE yalnız 1 çalışmada (iyimser kod). Hem güçlü bir baseline hem de tekrar istatistiği (tohum sayısı + belirsizlik) raporlayan 3 çalışma var.
- **Parametre ailesinde** (bizim ailemiz, n = 80): ayarlı 4, kısmen ayarlı 6; toplam 10. `kalibrasyon` bayraklılar çıkınca 7 / 73.
- **Ayarlı sabite karşı sonuç:** Bu 10 çalışmanın hiçbiri öğrenicinin üstünlüğünü anlamlılık testiyle göstermiyor. Adaylarda ikisinde sonuç benzer (H828, H944), ikisinde istatistiksiz küçük kazanç (H1940, XP100); çekirdekte benzaghta2026 benzer, farooq2024'te öğrenici de sabit üretiyor.
- **Örnek cümle (Türkçe taslak):** §2.1'deki ana cümle.
- **Yazılması gereken koşullar:**
 - "Şu ana kadar kodlanan çalışmalarda"; "tek kodlayıcı; aday çalışmalar tam metinden hafif kodlama; ikinci kodlayıcı uyumu henüz ölçülmedi".
 - Kod tanımı: "ayarlı = bu senaryo için tarama veya optimizasyonla bulunmuş".
 - Literatürün tamamı hakkında genelleme değil.

##### 2. Negatif bulgunun katkıya dönüşmesi
- **Mantık:** Literatürdeki kazançların çoğu ayarsız baseline'lara karşı (parametre ailesinde 80 çalışmadan 55'i ayarsız sabit, 15'i sabitsiz). Bu kazançların ne kadarının **kalibrasyondan** (iyi bir sabite yerleşmek), ne kadarının **uyarlamadan** geldiği bilinmiyor.
- **Bizim olası katkımız:**
 1. Aynı problemde PPO'yu, **ayarlanmış sabit**, MSE ve kural tabanlı baseline'lara karşı, yeterli tohumla ve güven aralığıyla değerlendirmek.
 2. Sonuç "headroom küçük" çıkarsa bile, bu literatürdeki büyük kazançların bir kısmının kalibrasyondan geldiğine dair **somut bir kanıt** olur. Destekleyen literatür örnekleri:
 - alsuhli: Sentetik senaryoda RL, optimum sabite yakınsıyor.
 - alizadeh: RL'in MRO'ya göre kazancı birkaç yüzde.
 - nie: Kazancın çoğu standart MSE'den.
 - benzaghta2026: PPO ≈ BO, ama çok daha fazla iterasyonla.
 - farooq2024: SAC, kaba kuvvetin bulduğu en iyi sabitten biraz kötü.
 - temelli: Kazanç hücre çifti başına (mekânsal) kalibrasyondan.
 - H828: PPO ve DQN, ayarlı sabit histerezisle aynı yere yakınsıyor.
 - H944: Ayarlı referansa "eventually equivalent"; avantaj yalnız hızların geniş dağıldığı senaryoda.
 3. Bu, "**headroom-first**" (önce kazanılabilecek payı ölç, sonra RL) yöntem önerisinin dayanağı olur (RQ5).
- **Dikkat:** Bu çerçeve, bizim deneylerimiz tamamlandığında geçerli olur. Şu an erken deneylerimiz kanıt değil; yalnız tasarım gereksinimi.

##### 3. G2 neden daha sık güçlü baseline kullanıyor? (yorum; tahmin)
- **Olası nedenler:**
 1. **Gelenek:** SON/MRO literatürü (2010–2015) operatör pratiğine yakın; parametre taramaları ve standart mekanizmalar (MSE) doğal referans.
 2. **Yöntemin doğası:** Kural tabanlı yöntemler zaten sabit noktalar etrafında tasarlanıyor; tarama yapmak yöntemin bir parçası.
 3. **RL literatüründe odak kayması:** Öğrenmeye dayalı çalışmalar çoğunlukla başka öğrenicilerle ya da "3GPP varsayılanı" ile kıyaslıyor (adaylarda 9 çalışmada ana kıyas yöntemin kendi varyantına karşı). Öğrenicinin mimarisi ön planda, problemin zorluğu (headroom) arka planda.
- **Not:** G2 küçük (n = 6) ve yalnız çekirdekte kodlandı. Bu bir eğilim gözlemi, kanıtlanmış bir fark değil.

##### 4. Kendi tasarımımız bu tabloda nerede durmalı?
Hedef satır:

| Değişken | Hedef kod | Nasıl |
|---|---|---|
| sabit_baseline | **ayarli** | Offset × TTT tam ızgara (ve/veya BO), PPO'nun ödülüyle aynı amaçla, senaryo başına ve genel; seçilen değer ızgaranın kenarında kalmamalı (H827 dersi) |
| mse | **evet** | 3GPP MSE ya da hız sınıfı başına en iyi sabit |
| uyarlamali_klasik | **ayarli** | Basit MRO / eşik kuralı (jansen tarzı), eşikleri eşit emekle ayarlanmış |
| yalniz_ogrenen | hayir | Ek olarak bir haydut baseline'ı ve γ = 0 ablation'ı |
| tohum | ≥ 10 | yue'daki Wilcoxon sınırı: 5 tohumla p ≥ 0.0625 |
| belirsizlik | GA + test | %95 GA ve uygun bir anlamlılık testi (H827'deki eşli Wilcoxon + Holm bir örnek) |
| basarisizlik_olcutu | PP+RLF | Ayrıca HO sayısı ve throughput; mutlak sayılar |
| bayraklar | boş | Bilgi asimetrisi yok (baseline'lar aynı bilgiyi kullanabilmeli), ödül ≠ değerlendirme ölçütü, iç tutarlılık kontrolü; kazancın kural yapısından mı öğrenmeden mi geldiğini gösteren ablasyon |

Şu ana kadar kodlanan 101 G1 çalışmasından hiçbiri bu satırın tamamını karşılamıyor (güçlü baseline + sayılı tohum + belirsizlik yalnız 3'ünde var; bunlardan H827 doğrudan karar ailesinde ve bilgi asimetrisi bayraklı). Bunu makalede iddia etmek için yine "kodladığımız çalışmalarda" kaydı gerekir.

##### 5. H827 anlatıyı değiştiriyor mu?
- **Evet, bir cümleyi:** "Öğrenici ayarlı sabiti hiç geçmiyor" artık yazılamaz. H827, doğrulama ızgarasıyla ayarlanmış A3-TTT'ye karşı 30 eşli koşu ve Wilcoxon + Holm ile anlamlı iyileşme raporluyor.
- **Hayır, ana yönü:** (a) H827 parametre ailesinde değil; A3 parametresi ayarlamıyor, doğrudan karar veriyor. (b) Ablasyonda RL'siz kural varyantı gecikme, enerji ve sinyalleşmede tam yöntemden kötü değil; kazancın çoğu TTB, seçici DAPS ve ölçüm bastırma gibi eklenen mekanizmalardan. (c) Seçilen TTT ızgaranın kenarında ve senaryo tek UE, tek boyutlu.
- **Bize dersi:** Ayarlı baseline'ın ızgarası optimumu içine almalı; kazancın kaynağı ablasyonla ayrılmalı.

##### 6. `kalibrasyon` bayraklı çalışmalar neden ayrı sayılıyor?
- Bu çalışmalarda yazarlar yöntemi öğrenme (Q-learning, SAC, PPO) olarak adlandırıyor; adlandırma kuralı gereği G1'de sayılıyorlar (protokol §5). Ama öğrenici fiilen **tek bir sabit ayar** üretiyor (ör. H2098 hız başına tüm ızgarayı simüle ediyor; H828'de iki ajan da tek bir histerezise yakınsıyor).
- Böyle bir çalışmada "ayarlı sabite karşı benzer" sonucu beklenen şeydir: iki yöntem de aynı sabiti arıyor. Bu, "zamanla uyarlama sabiti geçer mi" sorusu hakkında bilgi taşımaz.
- Bu yüzden sayılar iki kez verilir (§2.6). Bayraklılar çıkınca parametre ailesinde ayarlı ya da kısmen ayarlı sabitle kıyaslayan çalışma 10 → 7; tam ayarlı 4 → 2 (benzaghta2026, H1940).

##### 7. Dar ve geniş tanım neden ayrı?
- Projemiz A3 offset ve TTT'yi ayarlıyor. Dar tanım (A3 offset / Hys / HOM / TTT) doğrudan aynı problemi çözen çalışmalardır (45 / 80). Geniş tanım (CIO, yük dengeleme eşikleri vb.; 35 / 80) çoğunlukla yük dengeleme amaçlı ve başarım ölçütleri farklı.
- "Bizim problemimizde" iddiası dar tanımdan, "parametre ayarı literatüründe" iddiası parametre ailesinin tamamından yazılmalı. Dar tanımda ayarlı ya da kısmen ayarlı sabit: 5 / 45 (kalibrasyonsuz 3 / 40).

##### 8. Payda 30'dan 101'e çıkınca sonuç neden değişmedi de cümle değişti?
- **Yön değişmedi:** Ayarlı ya da kısmen ayarlı sabitle kıyas nadir kaldı (parametre ailesinde 10 / 80) ve aday tablosundaki yeni örneklerin hiçbiri istatistikle desteklenen bir üstünlük göstermiyor.
- **Cümle değişti:** (a) "1/17" artık savunulamaz; payda eksikti. (b) Ayarlı / kısmen sayısı tek haneden iki haneye çıktı; "yalnız bir çalışma" denemez. (c) H827 nedeniyle "hiç geçmiyor" denemez. (d) Aday kodlaması hafif okumaya dayandığı için cümle iki okuma düzeyini ayırarak yazılmalı.
