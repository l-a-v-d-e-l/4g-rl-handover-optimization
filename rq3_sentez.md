# RQ3 sentezi: uyarlama ne zaman işe yarıyor? (1. ve 2. aşama, 2026-12-24)

**Durum:** 1. aşama bitti (65 eser). 2. aşamada seçilen 13 eser eklendi (§2b, §2c). §1–§5'teki sayılar 1. aşamanındır; güncel sayım `rq3_sayim.txt`'te. Tek kodlayıcı.
**Veri:** [rq3_kodlama.csv](rq3_kodlama.csv) (103 satır), [rq3_ttt.csv](rq3_ttt.csv) (44 eser), sayım: `python3 scripts/rq3_say.py` → [rq3_sayim.txt](rq3_sayim.txt). Kurallar: [rq3_kilavuz.md](rq3_kilavuz.md).
**Okuma:** D3 ve D2 satırları bu turda PDF'ten (metin ya da şekil) kontrol edildi. D1 satırlarının bir kısmı Ekim'deki şekil okumasına, D0 ve KD satırları eski notlara dayanıyor. ≈ işaretli değerler şekilden okundu.

## 1. Kısa cevap
1. **Güçlü kanıt az.** 65 eserin 13'ünde uyarlanan yöntem, ayarlı ya da kısmen ayarlı bir sabitle kıyaslanmış (D3). İkisi yalnız hücreye özel sabit ayar buluyor (tiwana2010, temelli2025). Zamana, hıza ya da yüke göre uyarlayan **11** eser kalıyor.
2. **Bu 11 eserde sonuç karışık:** 2'si yalnız kazanç (altman2014, jansen2010), 4'ü koşula göre değişiyor, 2'si ödünleşim, 2'sinde fark yok, 1'inde en iyi sabit daha iyi (kalntis2026).
3. **Ayarsız sabite karşı ise 27 eserin 24'ü kazanç bildiriyor** (D0). Sonuç, sabitin nasıl seçildiğine bağlı görünüyor. İki grup farklı senaryolar kullandığı için bu bir gözlemdir, nedensellik kanıtı değil.
4. **Ayarlı sabite karşı kazanan, aynı bilgiyi kullanan ve belirsizlik (güven aralığı, test) veren çalışma bu kümede yok.** Belirsizlik veren üç D3 çalışmasından alsuhli2021'de fark yok; simsek2015 ve khan2026'da öğrenici, sabitin görmediği bilgiyi kullanıyor.

## 2. Koşul koşul
### Hız
| Eser | Kıyas | Sonuç |
|---|---|---|
| benzaghta2026 (D3, Şekil 9) | Doğrudan karar veren PPO ↔ o hıza göre ayarlı sabit | 3 km/h: **daha kötü** (PP %32 → %35, RLF ≈%2.5 → ≈%5). 30 ve 60 km/h: daha iyi (60'ta PP %9 → ≈%1). PPO ek bilgi kullanıyor |
| benzaghta2026 (D2, Şekil 3 ve 5) | Hıza özel ayar ↔ ortak ayar, hücre başına | 60 km/h: PP %14 → %9 ama RLF ≈%4.5 → ≈%5.8. 3 km/h: PP %36 → %32, RLF ≈%2 → ≈%2.5. **30 km/h: hıza özel ayar daha kötü** (≈%2 → ≈%7) |
| aynı (ağ geneli tek ayar) | | 60 km/h: PP ≈%48 → ≈%14; RLF ≈%8 → ≈%12.5 |
| mwanje2016 (D3, Şekil 8b) | Hıza göre öğrenen Hys + TTT ↔ en iyi statik ayar | 120 km/h ±%40: ≈%3–6 kazanç. 3, 10, 60 km/h: fark yok. 30 km/h: biraz kötü |
| simsek2015 (D3, Şekil 11) | Ofset öğrenme + hıza duyarlı çizelgeleme ↔ klasik | 3 km/h: HOF aynı. 120 km/h: HOF ≈ 1/3. Kazancın kaynağı ayrışmıyor |

**Okuma:** Üç çalışmada da kazanç yüksek hızda, yaya hızında kazanç yok. Büyüklük için güvenilir tek bir sayı yok. benzaghta2026'nın 30 km/h sonucu mantıken sorunlu: o hıza özel en iyi ayar, aynı senaryoda ortak ayardan kötü olamaz. Eniyileme yakınsamamış ya da iki deneyin senaryosu farklı olabilir. Bu, aynı şekildeki 60 km/h sonucunu da zayıflatıyor.

### Yük
- **Zamanla değişen yük:** altman2014'te dinamik ayar, aynı yöntemle ayarlanmış statik ayardan ≈%1–2 fazla throughput veriyor (Şekil 5; tek koşu).
- **Koşu içinde sabit yük:** munoz2013'te denetleyici, sabit ayar eğrisini geçmiyor (Şekil 14). alsuhli2021'in sentetik senaryosunda öğrenici, bilinen en iyi sabite ulaşıyor ve orada kalıyor (dipnot 16).

### Sönümleme, ölçüm hatası, L3 filtre
- **D3 yalnız bir eser** (kalntis2026, doğrudan ilişkilendirme): Yazarlar oynak SINR'da %89.5 kazanç bildiriyor, ama bu yalnız en iyi koşullu HO ayarına göre. Aynı şekilde en iyi sabit klasik HO ayarı (TTT = 2 dilim) daha düşük pişmanlıkta: ≈10'a karşı ≈13 (Şekil 14b); gerçek izlerde ≈34'e karşı ≈47 (Şekil 15b).
- **nguyen2020 (D1):** Sönümleme arttıkça hatasız offset aralığı daralıyor ([−4, 4] → [−2, 1] dB), ama aralıklar kesişiyor. Yani o geometride tek bir sabit offset bütün düzeylerde yetiyor.
- **Ölçüm hatası ve L3 filtre için D3 ya da D2 yok.**

### Yoğunluk, HetNet, yerleşim
Bu koşulları **değiştirerek** uyarlamayı ayarlı sabitle kıyaslayan eser bu kümede yok. jansen2010 tek bir yerleşimde kazanç veriyor (tek koşu; arama yönleri önceden yapılan tam taramadan).

## 2b. 2. aşamanın ilk 5 eseri (2026-12-24)
**Ana sonuç değişmedi:** yeni D3 ya da D2 yok, D3 hâlâ 13. (Bu 5 eserle toplam 70; güncel toplam §2c'de.)

| Eser | Düzey | Bulgu |
|---|---|---|
| karabulut2020low (Şekil 5) | KD (ayar sabit) | **Ölçüm hatası, sönümleme ve L3'ü ayrı ayrı açıp kapatan bu kümedeki tek eser.** HO / UE / dk: ≈4.7 → ölçüm hatasıyla ≈5.8, sönümlemeyle (yol çeşitliliği 2) ≈90. L3 (100 ms) hepsini ≈2.5'e indiriyor, ama kopma ≈0.6–1.3 → ≈1.8 |
| kollias2015impact (Şekil 2–5) | D1 | Sönümleme yokken HOF'u en düşük yapan TTT, küçük hücrenin uzaklığına bağlı. Uzun TTT ping-pong'u azaltmıyor, artırıyor |
| park2015it (Böl. V-C) | D1 | Sönümleme yokken 60 km/h'de TTT 480 → 80 ms: HOF %65 → 0. PP 85 km/h'de %3 → %7; ≈90 km/h üstünde yön tersine dönüyor |
| riaz2024robust (Şekil 10–12) | D0 | PP ve HOF düşük; ama 20, 80 ve 120 km/h'de RLF klasik A3'ün ≈2 katı. Genel ortalama bunu gizliyor |
| alraih2022robust (Şekil 8–9) | D0 | PP ≈%30 → ≈%1.9; klasik yöntemin ayarı metinde bulunamadı |

**Bizim için üç sonuç:**
1. **Ölçüm hatası ikinci sırada, sönümleme birinci** (tek eser, 28 GHz, 3 ve 30 km/h; bizim 2.6 GHz'e doğrudan taşınamaz). N1'deki sıralamayla uyumlu.
2. **L3 filtresi dalgalanmayı süzerken geciktiriyor.** Yani L3 açıkken TTT'nin süzme işi büyük ölçüde yapılmış olabilir (çıkarım). K = 0 / K = 4 faktörü bunu sınar.
3. **Sönümlemesiz modelde TTT'nin süzdüğü bir dalgalanma yok;** iki eserde de TTT kısalınca HOF düşüyor. Deney 17'deki "en iyi TTT = 0" ile aynı yönde.

**Uyarı:** karabulut2020low'un metni bir yerde "Tα artınca gecikme ve RLF azalır" diyor; bu, kendi Şekil 5'i ve bir önceki cümlesiyle çelişiyor. Yazım hatası gibi duruyor; Şekil 5 esas alındı.

## 2c. 2. aşamanın kalan 8 eseri (2026-12-24)
**Ana sonuç yine değişmedi:** yeni D3 ya da D2 yok. Toplam **78 eser: D3 13, D1 13, D0 30, KD 22.**

### En önemlisi: lee2010effects
Hıza göre TTT seçen yöntemi üç sabit TTT ile kıyaslıyor: 0, 256 ve 5120 ms. Yazarların sonucu "belirgin iyileşme". Ama bu üç değer standardın en küçük, ortanca ve en büyük değeri; hiçbiri senaryoya göre ayarlanmamış.

Yazarların kendi eğrilerinden (Şekil 4 ve 5, makro-makro) ortak **80 ms**'yi okudum. **Bu kıyas bizim; yazarlar yapmamış. Değerler ≈.**

| Hız (km/h) | Hıza özel TTT | RLF / ping-pong (%) | Ortak 80 ms: RLF / ping-pong (%) |
|---|---|---|---|
| 3 | 160 ms | 1.6 / 18.3 | 0.8 / 18.5 |
| 15 | 128 ms | 1.8 / 17.1 | 1.3 / 17.7 |
| 30 | 100 ms | 1.8 / 16.6 | 1.6 / 16.8 |
| 60 | 80 ms | 1.9 / 16.2 | 1.9 / 16.2 |
| 120 | 40 ms | 1.9 / 16.7 | 2.2 / 15.6 |

- **Okuma:** Makro-makro düzende tek bir sabit, hıza özel ayara çok yakın. Yani bildirilen kazancın büyük kısmı, sabitin ayarlanmamış olmasından gelebilir. Bu bizim F2 sorumuzun ("uyarlama ne zaman ayarlı sabiti geçer") küçük bir örneği.
- **Makro-piko düzende durum farklı:** En uygun TTT 256 ile 5120 ms arasında değişiyor (Tablo II). Orada hıza göre ayarlamanın payı daha büyük olabilir; ortak ayarlı sabit denenmemiş.
- **Dikkat:** logaritmik eksenden göz okuması; 120 km/h'de 80 ms, %2 şartını az aşıyor. Sayıma D2 olarak **katılmadı**, D1 kaldı.

### Diğerleri
| Eser | Düzey | Bulgu |
|---|---|---|
| barbera2012improved (Şekil 9) | D0 | Standart MSE'nin (UE'nin HO sayarak hız kestirmesi) ağırlıklı hâliyle TTT ölçekleme: 120 km/h'de RLF ≈64 → ≈24, 3 ve 30 km/h'de fark yok. Sabit 3 dB / 256 ms, ayarlanmamış |
| luan2011handover (Şekil 8–9) | D0 | 350 km/h'de düşük SINR'da HO başarısı ≈0.77 → ≈0.96. Tek UE; sabit, düşük hız ayarı |
| nguyen2020estimation (Şekil 3) | D1 | ns-3; gölgeleme 8 dB, 5 km/h: ping-pong L3 katsayısı 0'da ≈%17.5, 4'te ≈%7, 8–15'te 0. Çok büyük katsayı yüksek hızda ping-pong'u geri getiriyor |
| vasudeva2015impact (Şekil 8) | D1 | Sönümleme, HOF'u 3 km/h'de bile ≈0 → ≈0.11 yapıyor. Kısa TTT iki hâlde de daha az HOF; ping-pong ölçülmemiş |
| vasudeva2014analysis (Şekil 8) | KD | L3 örnekleme aralığı kısalınca HOF azalıyor (sönümleme yok) |
| saad2022performance (Şekil 5, 8) | KD | Dört uyarlamalı yöntem birbiriyle; sabit ayar yok. Ping-pong'u en çok azaltan yöntem RLF'yi ≈2.5 katına çıkarıyor |
| park2016analysis | KD | RSRP ölçüm hatası SINR'a ve gecikme yayılımına bağlı. Sabit σ (J2) bir basitleştirmedir |

**Bizim için:**
1. Hızla ilgili tablo güçlendi: uyarlamanın faydası yüksek hızda bildiriliyor, yaya hızında bildirilmiyor (barbera, önceki üç D3 / D2 çalışmasıyla aynı yönde). Ama yeni eserlerin hiçbiri ayarlı sabitle kıyaslamıyor.
2. L3 katsayısı 4, 8 dB gölgelemede yaya hızında ping-pong'u bitirmiyor (nguyen2020estimation, 1 dB / 256 ms ayarıyla). Yani K = 4 iken de A3 / TTT'ye iş kalıyor.
3. Ölçüm hatası ve L3 için hâlâ D3 ya da D2 yok.

## 3. TTT'nin işlevi
- TTT'yi değiştiren 36 eserin **27'si TTT'nin tek başına ne yaptığını göstermiyor.**
- **Süzüyor** (6): vasudeva2017, lopezperez2012, gannapathy2023, alraih2022, farooq2022, ghoshal2025. En temiz kanıt vasudeva2017: 30 km/h'de TTT 160 → 480 ms ping-pong'u sönümlemeyle ≈0.5 → ≈0.2, sönümlemesiz ≈0.03 → ≈0.02 yapıyor.
- **Yalnız geciktiriyor** (2): munoz2013 (ölçüm hatası yokken) ve nguyen2020 (offsetle yer değiştiriyor).
- **Filtreye bağlı** (1): legg2010; L3 K = 4'te handover sıklığı TTT'ye duyarsız, K = 0'da güçlü bağımlı.
- En iyi TTT'nin taranan alt kenarda çıktığı iki eser var: munoz2013 (100 ms) ve khan2026 (80 ms). **Deney 17'deki "en iyi TTT = 0" ön gözlemi bu yüzden tek başına şaşırtıcı değil**; ölçüm hatası, L3 ve sönümleme açılıp kapatılmadan genellenemez.

## 4. Senaryonun kendisi değişiyor mu?
D3 çalışmalarının bir kısmında uyarlanacak bir değişim yok: munoz2013'te yük koşu içinde sabit, alsuhli2021'in yazarları en iyi politikanın sabit olduğunu yazıyor, diasakos2026'nın yazarları senaryoyu "quasi-stationary" diye niteliyor. Böyle bir senaryoda "fark yok" sonucu, uyarlamanın işe yaramadığını göstermez. **Bizim için:** değişimin olduğu ve olmadığı senaryolar ayrı ayrı raporlanmalı.

## 5. ns-3 senaryosu için sonuç
| Koşul | Literatür | Öneri | Önceden yazılacak beklenti |
|---|---|---|---|
| Hız | D3 + D2, yüksek hızda kazanç | **Faktör:** yaya, orta, yüksek ve karışık | Yaya: kazanç yok. Karışık ve yüksek: küçük kazanç olabilir |
| Hızlı sönümleme | D1; tek D3 uyarlama lehine değil | **Faktör:** kapalı / açık (N_f düzeyleri) | Kapalıyken TTT işe yaramaz; açıkken en iyi TTT > 0 olabilir |
| L3 filtre | D1 (legg2010) | **Faktör:** K = 0 ve K = 4 | K = 4'te TTT'nin etkisi küçük |
| Ölçüm hatası | Bilinmiyor | Ucuzsa faktör; değilse sabit değer ve sınırlılık | Yok (bilinmiyor) |
| Yük, HetNet, yoğunluk | Zayıf ya da yok | Kapsam dışı; sınırlılık | — |

**Kıyas düzeni önerisi:** her senaryoda üç sabit: (a) karışıma göre ayarlı ortak sabit, (b) hıza özel sabit, (c) 3GPP benzeri başvuru ayarı. (a) ile (b) arasındaki fark, uyarlamayla kazanılabilecek payı PPO'dan bağımsız ölçer. benzaghta2026'daki sorunu yaşamamak için (b)'nin (a)'dan kötü çıkmadığı kontrol edilir.

## 6. Sınırlılıklar
- 2. aşama seçilmiş 13 eserdir; RQ3 etiketli diğer eserler okunmadı.
- Küme rastgele değil; oranlar literatüre genellenmez.
- D3 ve D2 çalışmalarının ölçütleri farklı; büyüklükler birleştirilemez.
- benzaghta2026 hız bulgularının ağırlığını taşıyor ve Şekil 5'inde etiket hatası var (siyah çubuk "One-threshold" yazıyor, değerler Şekil 3'ün hücre başına değerleri).
- İkinci kodlayıcı yok.

## Sorular
1. "Uyarlama işe yaramıyor" diyebilir miyiz?
2. Neden 24/27 ile 2/11'i doğrudan kıyaslayamayız?
3. kalntis2026'yı yazarların söylediğinden farklı mı okuyoruz?
4. Bu sonuç projemiz için kötü mü?
5. "İlk biz ayarlı sabitle kıyaslıyoruz" diyebilir miyiz?
6. Lee 2010'daki 80 ms hesabını makalede kullanabilir miyiz?

## Cevaplar
1. Hayır. Kanıt az ve karışık. Söylenebilecek olan: bu 65 eserde, ayarlı sabite karşı, aynı bilgiyle ve belirsizlik vererek kazanç gösteren çalışma bulunamadı.
2. Senaryolar, ölçütler ve yöntemler farklı. Fark, sabitin zayıf seçilmesiyle uyumlu, ama başka nedenler de olabilir.
3. Sayılar yazarların kendi şeklinden ve metninden; gerçek izlerde en iyi klasik HO ayarının %28.2 daha düşük pişmanlıkta olduğunu kendileri de yazıyor (Böl. VIII-B). Yazarlar bu ayarın "takılı kaldığını", kendi yöntemlerinin ise düşmeye devam ettiğini savunuyor. Daha uzun koşu gösterilmediği için bu savunma sınanmamış.
4. Hayır; sorumuzu haklı çıkarıyor. Ama PPO'nun ayarlı sabiti geçememesi gerçek bir olasılık. Makale sorusu ("ne zaman işe yarıyor") iki sonuçta da cevaplanabilir.
5. Hayır. 13 eser bunu bir ölçüde yapmış. Boşluk daha dar: aynı bilgi, eşit bütçe, belirsizlik ve değişen koşulların birlikte sağlanması. Bu da yalnız okuduğumuz küme için söylenebilir.
6. Yalnız dikkatle: "yazarların eğrilerinden okuduğumuza göre" denerek ve ≈ ile. Daha güvenlisi, aynı kıyası kendi ns-3 deneyimizde yapmak (iletilecekler N3: ortak ayarlı sabit ile hıza özel sabit).
