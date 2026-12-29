# Tasarım parametreleri: literatürde kullanılan değerler (ana projenin Q5, Q6)

*2026-11-19. Tablo: [tasarim_parametreleri.csv](tasarim_parametreleri.csv) (107 eser: çekirdek G1 30 + G2 6 + sayılan aday G1 71). Görev M (devir 3 §10).*

## Yöntem ve sınırlılık
- Her PDF'in tam metni (`pdftotext`) düzenli ifadelerle tarandı: ping-pong + süre, T310, N310, Q_out / Q_in, kesinti / yürütme süresi, yeniden kurulum, "RLF'den sonra", L3 filtre katsayısı, ölçüm / raporlama periyodu, HOF / RLF / düşme hedefi. İkinci, daha geniş bir taramayla RLF süresi ve ping-pong penceresi yeniden arandı.
- Eşleşen 60 eserin pasajları ve tabloları (`pdftotext -layout`) tek tek okundu; değerler bu okumadan. jansen2010handover Şekil 5–6 sayfa görüntüsünden doğrulandı.
- **Sınırlılık:** Düzenli ifadenin yakalamadığı bir ifade biçimi ya da görüntü olarak gömülü bir tablo varsa değer "yok" görünür. Yani "yok" = "bu taramada metinde bulunmadı". Bir eser (allias2026enhancing / H2410) metin katmanı olmadığı için taranamadı; huang2022joint (XP066) yalnız Tablo II ve sonuç sayfalarının görüntüsünden okundu.
- Okuma düzeyi: tam metin, tek okuyucu. Değerler birincil metinden; ama makaleye girecek her sayı yeniden PDF'ten kontrol edilmeli (çalışma kuralları §1.4).
- Adlandırma farkları korunur: bir eser süresi "T310" diye değil "RLF detection time" ya da "time window" diye veriyorsa hücrede bu yazılı.

## Sütun özetleri

| Sütun | Değer veren eser (/107) | Değerler | En sık |
|---|---|---|---|
| `pp_esigi` | 12 (+ yue2026: tanımlı, değer bulunamadı) | 1 s: voigt, lopezperez ("e.g."), benzaghta2026, moses, zhinuk · 2 s: huang2022self · 5 s: jansen, klein, mwanje, marialtozano, sundararaju (pencere), eskandarpour | 5 s (6), 1 s (5) |
| `basarisizlik_hedefi` | 5 | jansen: başlangıç %5 (kayan); klein: CDR %1.25, HFR %2.5, PHR %5; nie2015: HOF oranı eşiği %9; munoz2013: bulanık sınıflama %2–%7 (çağrı başına); yang2022graphho: ping-pong değişimi < %5 (kısıt) | tek bir değer yok |
| `T310` (ya da RLF algılama süresi) | 11 | 1 s: lopezperez, benzaghta2026, klein, riaz, voigt (1000 ms), palas ("time window") · 0.70 s: khan · 500 ms: nguyen2021 (τR), munoz2013 · 200 ms: marialtozano · 50 ms: shahid | 1 s (6) |
| `N310` | 1 | zhinuk: ardışık 3 TTI (N310 diye adlandırılmamış). farooq2024, hegazy2016, junejo2026 N310'u tanımlıyor ama değer vermiyor | — |
| `Qout` (RLF eşiği) | 10 | SINR −8 dB: lopezperez, benzaghta2026, voigt, palas · −6 dB: zhinuk · −6.9 dB: munoz2013 · −4 dB: nguyen2021 · −2.2 dB: khan · RSRP −100 dBm: marialtozano · RSRQ −12 dB: shahid | −8 dB (4) |
| `Qin` | 3 | −6 dB: lopezperez, voigt · −3 dB: zhinuk | −6 dB |
| `ho_kesinti_suresi` | 9 | HO yürütme 10 ms: liu2021intelligent, liu2021reinforcement · hazırlık 20 ms: liu2021autonomous · yürütme 40 ms: lopezperez, voigt · 50 ms: alhammadi · 50–70 ms: moses · hazırlık 250 ms: klein · yürütme 0.25 s: jansen | 40 ms / 10 ms |
| `yeniden_baglanma_suresi` | 2 | voigt: RLF kurtarma 200 ms · khan: 0.35 s | — |
| `rlf_sonrasi` | 5 | devam: voigt, khan, nguyen2021 · bitiyor (çağrı düşüyor; benzetim sürüyor): jansen, munoz2013 | — |
| `l3_filtre_K` | 2 | lopezperez: K = 4 / 1 / 0 (profillere göre), Tablo 1'de a = 0.5 · mwanje2016: katsayı 6 | — |
| `olcum_periyodu` | 10 | 40 ms: lopezperez (örnek), riaz, khan · 50 ms: alhammadi · 100 ms: munoz2013 (rapor), lacava, busacca (E2) · 200 ms: benzaghta2026 (L3) · jansen: SINR penceresi 0.1 s · klein: KPI güncelleme 1 s (ölçüm değil) | 40 ms / 100 ms |

- **Kaynak zinciri dikkat:** benzaghta2026'nın Q_out −8 dB, T310 1 s, Tp 1 s değerleri "as per [34]" diye veriliyor; lopezperez de aynı değerleri 3GPP belgelerine dayandırıyor. Yani −8 dB / 1 s değerlerinin sıklığı bağımsız tekrar değil, ortak bir 3GPP değerlendirme varsayımının yayılması olabilir (tahmin; [34]'ün TR 36.839 olup olmadığı kontrol edilmedi).
- **Ping-pong eşiği ikiye bölünüyor:** 1 s (3GPP tarzı değerlendirme çalışmaları) ve 5 s (SON / MRO geleneği: jansen, klein, mwanje). Karar 6'daki "1 s + dağılım" seçimi her iki grupla karşılaştırmaya izin veriyor.

## Q6: jansen2010handover MRO kuralının yeniden kurulabilir ayrıntısı
*Kaynak: jansen2010handover, tam metin; Şekil 5 ve 6 sayfa görüntüsünden doğrulandı (s. 4).*

- **Göstergeler (HPI):** HOF oranı = başarısız / (başarısız + başarılı) HO (Denk. 3); ping-pong oranı = PP / (PP + PP olmayan + başarısız HO) (Denk. 4; PP: T_crit = 5 s içinde kaynak hücreye dönüş); çağrı düşme oranı = düşen / kabul edilen çağrı (Denk. 5) (s. 2).
- **Kontrol parametreleri:** Hys 0–10 dB, 0.5 dB adım (21 değer); TTT 3GPP'nin 16 değeri (0–5.12 s); 336 çalışma noktası (s. 2).
- **Hedef eşikleri:** başlangıç %5 (üç gösterge için); operatör politikası ağırlıkları (HOF, PP, düşme) = (1, 0.5, 2). Göstergeler "good performance time" = 30 s boyunca hedefin altında kalırsa hedefler %33 düşürülür; düşme oranı ile diğer göstergelerden en az biri hedefi aşarsa hedefler %33 artırılır (s. 4, Şekil 6).
- **Tetik:** bir gösterge hedefi "bad performance time" = 10 s boyunca aşarsa hücrenin çalışma noktası değiştirilir. Gösterge ortalama penceresi 60 s (Şekil 6).
- **Adım:** her optimizasyonda Hys ve/veya TTT yalnız bir kademe (s. 4).
- **Yön tablosu (Şekil 5):**

 | Gösterge | Hys | TTT | Eylem |
 |---|---|---|---|
 | HOF oranı | < 5 dB | — | ↑ TTT |
 | | 5–7 dB | — | ↑ TTT & ↑ HYS |
 | | > 7 dB | — | ↑ HYS |
 | Ping-pong oranı | < 2.5 dB | — | ↑ TTT |
 | | 2.5–5.5 dB | — | ↑ TTT & ↑ HYS |
 | | > 5.5 dB | — | ↑ HYS |
 | Çağrı düşme oranı | > 6 dB | > 0.6 s | ↓ TTT & ↓ HYS |
 | | ≤ 6 dB | > 0.6 s | ↓ TTT |
 | | > 7.5 dB | ≤ 0.6 s | ↓ TTT & ↓ HYS |
 | | 3.5–6.5 dB | ≤ 0.6 s | ↑ HYS |
 | | < 3.5 dB | ≤ 0.6 s | ↑ TTT & ↑ HYS |

- **Başlangıç:** Hys 6 dB, TTT 320 ms (bütün hücreler; "good system performance for a fixed handover operating point", s. 4).
- **Benzetim:** 1000 s, adım 0.01 s, 50 UE, 78 hücre (21 ölçülen), HO yürütme 0.25 s, min. SINR −6.5 dB (Şekil 6).
- **Yeniden kurarken belirsiz kalanlar:** HOF'un hangi koşulda sayıldığı (yalnız "Min. SINR threshold" parametresi var); iki göstergenin aynı anda farklı yön önermesi durumunda öncelik (metin yalnız "operator policy" ağırlıklarından söz ediyor); Şekil 5'teki aralıkların kesişmesi (düşme oranında 3.5–6.5 dB ile > 6 dB ve > 7.5 dB satırları örtüşüyor). Bunlar kendi uygulamamızda karar olarak yazılmalı.

## Sorular
1. Testbed'deki T310 = 200 ms, N310 = 1 literatürde nerede duruyor?
2. Ping-pong eşiği için hangi değer savunulabilir?
3. Kopma eşiği (Karar 5) için literatürde doğrudan kullanılabilir bir hedef var mı?
4. RLF sonrası davranış (Karar 4) için literatür ne gösteriyor?
5. jansen kuralı "ayarlı uyarlamalı klasik baseline" olarak doğrudan kullanılabilir mi?

## Cevaplar
##### 1. T310 / N310
- Değer veren 11 eserin 6'sında 1 s; 200 ms yalnız bir eserde (marialtozano, RSRP tabanlı). Testbed'in 200 ms'si literatürdeki en sık değerden 5 kat kısa ve N310 = 1 tek bir senkron dışı göstergeyle sayacı başlatıyor; kopma oranı bu yüzden literatürdeki çalışmalardan yüksek çıkabilir (tahmin; ölçülmedi).
- N310 için literatürde neredeyse hiç değer yok (1 eser, adı farklı). Standart aralıklar TS 36.331'de (`01_fitness_fonksiyonu.md` Karar 7). 3GPP'nin değerlendirme varsayımı TR 36.839'dan okunmadı (Görev L bekliyor).

##### 2. Ping-pong eşiği
- İki gelenek var: 1 s (5 eser; 3GPP tarzı HetNet değerlendirmeleri) ve 5 s (6 eser; SON / MRO çalışmaları). Tek bir "standart" değer literatürde görünmüyor. Karar 6'daki "1 s + kalma süresi dağılımı" ikisiyle de karşılaştırılabilir; 5 s'deki oran da ayrıca raporlanabilir.

##### 3. Kopma hedefi
- Doğrudan kullanılabilir bir hedef yok. Değerler başlangıç eşiği (jansen %5, kayan), KPI hedefi (klein; düşme %1.25, HOF %2.5), algoritma eşiği (nie %9) ya da bulanık sınıflama (munoz %2–%7). Birimler çoğunlukla HO ya da çağrı başına; Karar 5'teki ε zaman başına olduğu için dönüştürme gerekir (p × referans HO sayısı).

##### 4. RLF sonrası
- Davranışı yazan yalnız 5 eser var: üçü bağlantının sürdüğünü (kurtarma süresi 200–350 ms, sonra yeni hücreye bağlanma), ikisi çağrının düştüğünü (çağrı tabanlı trafik; benzetim sürüyor) varsayıyor. Hiçbiri bölümü RLF'de bitirmiyor. Karar 4 ("RLF bölümü bitirmez") bu açıdan literatürle uyumlu; kurtarma süresi için iki değer (200 ms, 0.35 s) karşılaştırma noktası olabilir.

##### 5. jansen kuralı baseline olarak
- Kural yeniden kurulabilecek kadar ayrıntılı (Q6). Ama Şekil 5'teki aralıklar örtüşüyor ve HOF koşulu tanımsız; uygulamada karar gerektiriyor. "Ayarlı" sayılması için eşiklerin (başlangıç hedefi, 30 s / 10 s süreleri, ±%33) bizim senaryoda PPO ile eşit emekle ayarlanması gerekir (rq2_sentez §6.4 hedef satırı).
