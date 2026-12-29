# RQ3 kodlama kılavuzu (2026-12-24)

**Durum:** ✅ Umut onayladı (2026-12-24): ana iddialar yalnız D3 ve D2; önce 65 eser; kazanç beklenmeyen koşullar da denenir. Kodlama başladı.

**RQ3 (protokol.md):** Hangi senaryo koşullarında (hız karışımı, hızlı sönümleme, ölçüm gürültüsü / L3 filtre, hücre yükü, HetNet / yoğunluk, yerleşim) uyarlanan ayar, sabit ayardan anlamlı kazanç sağlıyor? Bu modellerde TTT'nin işlevi nasıl kurulmuş?

**Ne için:** ns-3 senaryosu ve deney sözleşmesi. Hangi koşullar faktör olarak denenmeli, literatüre göre nerede kazanç beklenir ve nerede beklenmez.

## 1. Temel zorluk
Çalışmaların çoğu "uyarlanan yöntem, ayarsız sabitten iyi" diyor (RQ2: 101 çalışmanın yalnız 12'sinde ayarlı ya da kısmen ayarlı sabit var). Böyle bir sonuç, kazancın **uyarlamadan mı yoksa sabitin kötü seçilmesinden mi** geldiğini söylemez. Bu yüzden her bulgu, ne kadar kanıt taşıdığıyla birlikte kodlanır.

## 2. Kanıt düzeyi (en önemli alan)
| Kod | Karşılaştırma | RQ3 için ne söyler |
|---|---|---|
| **D3** | Uyarlanan yöntem ↔ aynı senaryoda ayarlı (ya da kısmen ayarlı) sabit | Uyarlamanın kazancını doğrudan ölçer |
| **D2** | Koşula özel en iyi sabit ↔ bütün koşullara ortak en iyi sabit | Uyarlamayla kazanılabilecek payı (headroom) ölçer |
| **D1** | Sabit ayar taraması: en iyi ayar koşula göre değişiyor mu? | Yalnız ipucu. En iyi ayar değişse de ortak ayarın kaybı küçük olabilir |
| **D0** | Uyarlanan yöntem ↔ ayarsız sabit | RQ3'e cevap vermez; ayrı sayılır |

**Kural:** "Şu koşulda uyarlama kazandırıyor / kazandırmıyor" cümlesi yalnız D3 ve D2'ye dayanır. D1 "olabilir" diliyle yazılır. D0 yalnız sayısıyla verilir.

## 3. Kodlama birimi
Bir satır = **eser × karşılaştırma × koşul**. Bir çalışma 3 ve 120 km/h için ayrı sonuç veriyorsa iki satır olur. Özet sayımlarda ise her eser, her koşul için en çok bir kez sayılır; çok satırlı bir çalışma sonucu ağırlaştırmaz.

## 4. Alanlar
### 4.1 Karşılaştırma tablosu (`rq3_kodlama.csv`)
| Alan | Kodlar | Açıklama |
|---|---|---|
| `kanit` | D3 / D2 / D1 / D0 | §2 |
| `sabit_gucu` | ayarli / kismen / ayarsiz | RQ2 tanımı ve kodu aynen |
| `uyarlama_ekseni` | zaman / hiz / yuk / hucre / karma | Ayar neye göre değişiyor. **`hucre` tek başına zamanla uyarlama değildir:** her hücreye ayrı ama değişmeyen ayar kalibrasyondur |
| `parametre` | A3 / Hys / TTT / A3+TTT / CIO / dogrudan / diger | Ne ayarlanıyor |
| `kosul` | hiz_tek, hiz_karisik, sonumleme, olcum_hatasi, L3, yuk, yogunluk, hetnet, yerlesim | Sonucun bağlandığı koşul |
| `kosul_degeri` | serbest | Örn. "120 km/h, ±%40" |
| `kosul_tarandi` | evet / hayir | Yazarlar koşulu değiştirip karşılaştırdı mı, yoksa koşul yalnız senaryoda mı var |
| `yon` | kazanc / fark_yok / zarar / odunlesim | Yazarların verdiği sayıya göre. `odunlesim`: bir ölçüt iyileşirken diğeri kötüleşiyor |
| `buyukluk` | sayı + ölçüt | Mutlak ve göreli; şekilden okunduysa ≈ |
| `belirsizlik` | GA / std / test / yok | RQ2 kodu |
| `bayraklar` | RQ2 listesi | Örn. bilgi asimetrisi, tek koşu |
| `konum` | bölüm / tablo / şekil | Zorunlu |

### 4.2 TTT tablosu (`rq3_ttt.csv`; TTT'yi değiştiren her eser, eser başına bir satır)
| Alan | Kodlar |
|---|---|
| `dalgalanma` | hizli_sonumleme / olcum_hatasi / ikisi / yok / belirsiz |
| `l3` | K değeri / yok / belirsiz |
| `ttt_araligi` | denenen değerler |
| `en_iyi_ttt` | alt_kenar / ic / ust_kenar / kosula_bagli / belirsiz |
| `ttt_islevi` | suzuyor (ping-pong azalıyor) / yalniz_geciktiriyor / etkisiz / test_edilmemis |
| `konum` | zorunlu |

Bu tablo Deney 17'deki "en iyi TTT = 0" ön gözleminin literatürde hangi modellerle görüldüğünü gösterir.

## 5. Karar kuralları
1. `yon`, yazarların yorumuna göre değil, tablodaki / şekildeki sayıya göre kodlanır. Metin ile şekil çelişirse şekil / tablo esas alınır, `ic_tutarsizlik` konur.
2. Belirsizlik verilmemişse küçük farklar için "anlamlı" denmez; `yon` sayıya göre, `belirsizlik = yok` yazılır.
3. Metinde yazmayan koşul "yok" değil **"belirsiz"** kodlanır.
4. Koşul taranmamışsa (`kosul_tarandi = hayir`) sonuç o koşula bağlanamaz.
5. En iyi ayar ızgaranın kenarındaysa not edilir.
6. Sabit ayar başka hız için ayarlanıp burada kullanılmışsa D3 değildir (o koşul için ayarsız).
7. Çalışma, RQ2'de bulunan bilgi asimetrisi ya da eşit olmayan bütçe bayrağını taşıyorsa D3 satırında da belirtilir ve sayım bu satırlarla / bu satırlarsız verilir.

## 6. Hangi eserler
- **1. aşama, 65 eser (hepsinin PDF'i yerelde):**
 - çekirdek G1–G5: 45;
 - ayarlı sabit ya da ayarlı uyarlamalı kural içeren aday çalışmalar: 8;
 - rehberli okunan ilgili eserler: 12 (altman, klein, nguyen2021, joseph, yang2022, gures, singh2025, singh2026, zhu, fang, weng, jhansi).
- **2. aşama, boşluk doldurma:** RQ3 etiketli ama okunmamış 77 eser var. Hepsi okunmaz. 1. aşama sonunda boş kalan koşullar için özetten seçilir. İlk adaylar başlıklarından: H2613 (sönümlemenin etkisi), H2612 (L3 filtre), H2597 (ölçüm hatası), H560 ve H1086 (TTT), H962 (hıza göre MRO), H1476 (hıza göre ayrışan ayar), XP062 (değişken hız).
- **Okuma:** Eski notlar başlangıç noktasıdır; D3 ve D2 satırlarındaki her sayı PDF'ten yeniden kontrol edilir.

## 7. Örnek kodlama (deneme; mevcut notlardan, PDF'ten yeniden kontrol edilmedi)
| Eser | kanit | eksen | koşul | yon | büyüklük | Neden böyle kodlandı |
|---|---|---|---|---|---|---|
| benzaghta2026 | D2 | hiz | 60 km/h, ayar hücre başına | kazanc | ping-pong ≈ %14 → %9 (Şekil 5) | Hıza özel ayar, ortak ayardan iyi. İstatistik yok, şekilde etiket tutarsızlığı var |
| altman2014 | D3 | yuk | hücre yükü | kazanc | ≈ %2 (Şekil 5) | Aynı bütçeyle ayarlı sabite karşı. Tek koşu; kopma ve ping-pong ölçülmemiş |
| mwanje2016 | D3, sabit `kismen` | hiz | 120 km/h ± %40 | kazanc | ≈ %6 (Şekil 8–9) | Diğer hızlar ayrı satır: `fark_yok` |
| munoz2013 | D3 | karma | yük, hız | fark_yok | Şekil 14 | Denetleyici, sabit ayar eğrisinin üstüne çıkmıyor |
| legg2010 | D1 | — | L3 filtre, hız | — | en iyi ile en kötü ayar farkı %10–20 | Uyarlama yok. TTT tablosunda: K = 4'te TTT etkisiz, K = 0'da etkili |

Bu beş örnek kılavuzu denemek içindir; sonuç sayılmaz.

## 8. Sonuçlar senaryoya nasıl bağlanacak (kodlamadan önce yazıldı)
| Literatür ne derse | Senaryoda ne yapılır |
|---|---|
| Bir koşulda D3 / D2 kazancı var | O koşul ns-3'te **faktör** olur ve kazancın görülmediği düzeyi de denenir |
| Kazanç yok | O koşul da en az bir düzeyle tutulur; beklenti "kazanç yok" diye önceden yazılır |
| Yalnız D1 / D0 var, ya da çelişkili | "Bilinmiyor" yazılır; ucuzsa faktör, pahalıysa sabit değer ve sınırlılık |
| TTT yalnız belirli sönümleme / filtre altında işliyor | O ayarlar N-D17'nin faktörleri olur (L3 k, N_f) |

**Dürüstlük kuralı:** Senaryo, PPO kazansın diye seçilmez. Kazanç beklenen ve beklenmeyen koşullar birlikte denenir; makalenin sorusu "uyarlama **ne zaman** işe yarıyor".

**Kapsam dışı kalacaklar:** Senaryomuz tek kullanıcılı ve tek katmanlı. Yük ve HetNet kodlanır ama bizde sınanmaz; makalede sınırlılık olarak yazılır.

## 9. Çıktılar
- `sentez/rq3_kodlama.csv`, `sentez/rq3_ttt.csv`, sayım betiği ve `sentez/rq3_sentez.md` (sonunda sorular + cevaplar).
- ns-3 için bir sayfalık koşul listesi → `ana_projeye_iletilecekler.md`.

## 10. Sınırlılıklar
- tek kodlayıcı. RQ2'nin ikinci kodlayıcısına RQ3'ten de D3 / D2 satırlarından bir örneklem verilmesi önerilir.
- 1. aşama kümesi rastgele değil, önceliğe göre seçildi; oranlar bütün literatüre genellenmez.
- D3 ve D2 satırı az çıkacak. Bu yüzden sonuç "kaç çalışma kazandı" oylaması olarak değil, koşul koşul anlatılarak yazılır.

## 11. Kodlama sırasında yapılan eklemeler (2026-12-24)
Kılavuzun kuralları değişmedi; iki boşluk dolduruldu. Umut'un görmesi gerekir.
- **`KD` (kapsam dışı) kodu:** Dört düzeyin hiçbirine girmeyen eserler için. Örnek: uyarlanan yöntem yalnız başka bir uyarlamalı kurala ya da öğreniciye karşı denenmiş; ya da yöntem tek bir sabit ayar buluyor (kalibrasyon). Nedeni `not` alanında.
- **İki ek alan:** `pdf_kontrol` (`sekil` / `metin`: bu turda PDF'ten bakıldı; `sekil_onceki`: Ekim'deki şekil okuması; `yok (eski not)`) ve `not`.
- D1 satırlarında uyarlama olmadığı için `sabit_gucu = uygulanamaz`, `yon` boş.
- §7'deki deneme kodlaması yerine CSV geçerlidir. Değişenler: benzaghta2026 60 km/h `kazanc` → `odunlesim` (RLF ters yönde); munoz2013 koşulu yalnız yük (hız için sabit eğriyle kıyas yok); mwanje2016 30 km/h `fark_yok` → `zarar`.
