---
bibkey: niasar2021mobility
baslik: "Mobility management in HetNets consider on QOS and improve Throughput"
okuma: tam-metin
rq: [1]
oncelik: B
tarih: 2026-10-25
dogrulama: tam-metin okumasi
---

# niasar2021mobility

## Tek cümlede
İki katmanlı HetNet'te (makro + 4 piko) baz istasyonlarının hücre kapsama genişletme (CRE) ofsetini çok kollu haydut (MAB) ve "tatmin tabanlı" öğrenmeyle uzun vadede öğrendiği, kısa vadede ise hız, QoS ve geçmiş hıza göre çizelgeleme yapan yük dengeleme / hareketlilik yönetimi yöntemi (IEEE CCWC 2021, s. 1354–1359).

## Bize ilgisi
- **Çekirdeğe alınmadı (B).** Gerekçe:
 1. Yöntem büyük ölçüde **Simsek, Bennis ve Güvenç (2015, EURASIP JWCN)** çalışmasının ([11]) yeniden anlatımı. MAB ve tatmin tabanlı öğrenmeyle CRE ofseti ve bağlam farkındalıklı çizelgeleme o çalışmada var. Bu çalışmanın eklediği şey servis türüne göre önceliklendirme.
 2. **Raporlama çok zayıf:**
 - Ödül / fayda yalnız "Denk. 5'teki geri besleme" diye anılıyor.
 - Eylem kümesi (CRE değerleri), keşif yöntemi ve hiperparametreler verilmemiş.
 - Hız aralığı, TTT ve histerezis değerleri yok.
 - Metinde sayısal sonuç yok; yalnız iki şekil (Şekil 4–5).
 - Çeviri kaynaklı terim bozuklukları var: "tissue-aware" = context-aware, "rows" = tiers.
 3. **Baseline yalnız [11]** (yani bir öğrenici). Sabit CRE ofseti, 3GPP varsayılanı ya da MRO yok.
 4. **Senaryo dar:** 1 makro + 4 piko; 30 UE, pikoların 60 m yakınında (HO sayısını artırmak için). İstatistik yok.
- **Asıl önemli çıkarım:** Parametre ailesinde (CRE ofseti = hücreye özgü offset) öğrenmeye dayalı çalışmanın **kaynağı Simsek ve ark. 2015**.
 - Havuzda H1033 olarak B öncelikli, açık erişim (DOI 10.1186/s13638-015-0244-2).
 - Bu çalışmada da "başarımın TTT'ye bağlı olduğu, küçük TTT'de BS'nin CRE stratejisini yakınsamadan uyarlamak zorunda kaldığı" gözlemi var (Böl. IV; büyük olasılıkla [11]'den aktarılmış, **doğrulamadım**).
 - **Öneri:** Simsek ve ark. 2015 tam metinden okunup çekirdek (A) adayı olarak değerlendirilsin.
- **Yazarların kendi önceki çalışması:** [2] WISPNET 2017, "Mobility robustness optimization in the heterogeneous network with applying load balancing & SON". Havuzda olup olmadığına **bakmadım**.

## Tam metin analizi (2026-10-25)
| Alan | Değer |
|---|---|
| problem_turu | HO / yük dengeleme: CRE ofseti öğrenme + bağlam farkındalıklı çizelgeleme |
| platform | sistem düzeyi simülasyon (araç belirtilmiyor) |
| gercek_yigin | hayir |
| kontrol_edilen | baz istasyonu başına CRE ofseti (değer kümesi verilmiyor) + RB çizelgeleme |
| ogrenici | MAB ve tatmin tabanlı öğrenme (Simsek 2015 çizgisi) |
| hucre_ue | 1 makro + 4 piko; makro başına 30 UE (pikoların 60 m yakınında) |
| hiz | rastgele (km/h; aralık verilmiyor) |
| hizli_sonumleme | belirtilmiyor |
| olcum_gurultusu_l3 | L1 (40 ms, 5 örnek) ve L3 (200 ms) süzgeç anlatılıyor (3GPP TR 36.839'dan) |
| baseline_listesi | yalnız [11] (Simsek ve ark. 2015, öğrenici) |
| sabit_baseline_ayarli | hayir (sabit baseline yok) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | metinde sayı yok; Şekil 4 (toplam hız), Şekil 5 (HOF / PP, TTT'ye göre) |
| tohum_ga | belirtilmiyor |
| kod_acik | hayir |
| rq | RQ1 |
