---
bibkey: simsek2015mobility
baslik: "Mobility management in HetNets: a learning-based perspective"
okuma: tam-metin
rq: [1, 2, 3, 5]
oncelik: A
tarih: 2026-10-25
dogrulama: tam-metin okumasi
---

# simsek2015mobility

## Tek cümlede
LTE-A HetNet'te (3GPP konfigürasyon #4b; 1 makro / 3 sektör, sektör başına 1–3 piko) her baz istasyonunun hücre kapsama genişletme (CRE / REB) ofsetini çok kollu haydut (UCB) ya da tatmin tabanlı öğrenmeyle uzun vadede öğrendiği; kısa vadede ise hız ve X2 ile paylaşılan geçmiş veri hızına göre bağlam farkındalıklı çizelgeleme yaptığı; klasik 3GPP HO + PF çizelgeleyiciye karşı throughput, HOF ve PP'yi değerlendiren çalışma (EURASIP JWCN 2015:26; açık erişim).

## Bize ilgisi
- **Parametre ailesinde öğrenmeye dayalı erken ve özgün bir örnek.** Eylem: hücreye özgü ofset (CRE bias).
 - Piko: {0, 3, 6, 9, 12, 15, 18} dB; makro: {0, 3, 6} dB (Böl. 6.1).
 - Öğrenme haydut düzeyinde (durum yok); her BS kendi ofsetini öğreniyor. niasar2021mobility bu çalışmanın yeniden anlatımı.
- **Olumlu: Bileşenleri ayıran bir ablation var (Böl. 7.1, Şekil 6).**
 - "Yalnız uzun vadeli" (CRE öğrenme + PF çizelgeleyici) ile "uzun + kısa vadeli" (CRE öğrenme + bağlam farkındalıklı çizelgeleyici) ayrı gösteriliyor.
 - Yalnız CRE öğrenmesi:
 - MAB'da hücre kenarı throughput'u klasikle benzer.
 - Ortalama throughput artışı MAB'da %12, tatmin tabanlıda %37.
 - Çizelgeleyici eklenince: hücre kenarı %39 / %80, ortalama %43 / %75.
 - Yani **kazancın büyük kısmı öğrenmesiz, bilgi paylaşımlı çizelgeleyiciden**. Ofset öğrenmesinin katkısı daha küçük.
- **Baseline:**
 - Klasik HO (3GPP L1/L3 süzgeç, Hys + TTT) + PF çizelgeleyici, makro–piko bilgi paylaşımı yok.
 - Klasik için birkaç **sabit ortak REB** değeri (βp ∈ {0, 3, 6, 9} dB) gösteriliyor (Şekil 6–7, 9).
 - Ama sabit ayar tüm pikolar için ortak ve 9 dB'de kesiliyor. Öğrenicinin eylem kümesi 18 dB'ye kadar; hücre başına ayarlı sabit yok.
 - HOF karşılaştırmasında klasiğin "kapsama genişletmesiz" olduğu yazıyor (Böl. 7.2). Yani en kötü sabite (CRE = 0) göre.
- **HOF / PP (Şekil 11–12):**
 - 3 km/h'de HOF farkı yok.
 - 120 km/h, TTT = 40 ms'de HOF: MAB, klasiğin ≈1/3'ü.
 - Yüksek hızda PP en fazla yarıya iniyor; düşük hızda PP benzer.
 - TTT ∈ {40, 80, 160, 480} ms; hızlar ayrı ayrı (her koşuda tek hız).
- **TTT ile öğrenmenin etkileşimi (Böl. 7.1, Şekil 8):** Toplam hız TTT'ye bağlı. Küçük TTT'de HO hızlı oluyor ve BS, yük değişimine öğrenme yakınsamadan uyum sağlamak zorunda kalıyor. Bizim karar periyodu ve TTT etkileşimi için ilgili bir gözlem.
- **Kanal:** 3GPP varsayımlarına göre hızlı sönümleme + gölgeleme (Böl. 7). L1 (40 ms, 5 örnek) ve L3 süzgeç (Böl. 3.1). A17 açısından dalgalı kanal.
- **İstatistik:** Toplam hız için %95 GA tablosu var (Tablo 2). Koşu sayısı yazılmamış.
- **Bilgi asimetrisi:** Önerilen çizelgeleyici UE hızını ve X2 üzerinden paylaşılan geçmiş hızı kullanıyor; klasik baseline'da bilgi paylaşımı yok.
- **RQ2 kodu:**
 - sabit_baseline = kısmen (ortak sabit REB taraması 0–9 dB)
 - mse = hayır; uyarlamalı klasik = yok
 - tohum = çoklu (sayı yok); belirsizlik = GA
 - başarısızlık ölçütü = PP + HOF
 - bayrak: bilgi asimetrisi
 - Olumlu: ablation (uzun / kısa vadeli ayrımı)

## Tam metin analizi (2026-10-25)
| Alan | Değer |
|---|---|
| problem_turu | HO parametre (hücreye özgü CRE ofseti) öğrenme + bağlam farkındalıklı çizelgeleme |
| platform | sistem düzeyi simülasyon (3GPP HetNet #4b) |
| gercek_yigin | hayir |
| kontrol_edilen | BS başına CRE ofseti: piko {0..18} dB (3 dB adım), makro {0,3,6} dB; RB çizelgeleme |
| ogrenici | MAB (UCB) ve tatmin tabanlı öğrenme (durumsuz, BS başına) |
| hucre_ue | 1 makro (3 sektör), sektör başına 1-3 piko; sektör başına 10-50 UE (pikoların 60 m yakınında) |
| hiz | 3, 30, 60, 120 km/h (karışık; HOF/PP deneyinde koşu başına tek hız) |
| hizli_sonumleme | evet (3GPP varsayımları; gölgeleme dahil) |
| olcum_gurultusu_l3 | L1 (40 ms, 5 örnek) + L3 süzgeç |
| baseline_listesi | klasik 3GPP HO + PF çizelgeleyici, ortak sabit REB 0/3/6/9 dB; yalnız uzun vadeli (PF ile) ablation |
| sabit_baseline_ayarli | kısmen (ortak sabit REB taraması 0-9 dB; hücre başına değil; HOF kıyasında CRE=0) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | Hücre kenarı thr +%39 (MAB) / +%80 (tatmin), ortalama +%43 / +%75; yalnız CRE öğrenmesi ortalama +%12 / +%37, MAB hücre kenarında ≈ klasik (Böl. 7.1); 120 km/h TTT 40 ms HOF MAB ≈ klasiğin 1/3'ü; PP yüksek hızda en fazla yarıya (Şekil 11-12) |
| tohum_ga | toplam hız için %95 GA (Tablo 2); koşu sayısı yok |
| kod_acik | hayir |
| rq | RQ1,RQ2,RQ3,RQ5 |
