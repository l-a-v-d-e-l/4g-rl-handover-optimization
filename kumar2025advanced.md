---
bibkey: kumar2025advanced
baslik: "Advanced Handover Optimization (AHO) using deep reinforcement learning in 5G Networks"
okuma: tam-metin
rq: [1, 2]
oncelik: A
tarih: 2026-10-20
dogrulama: tam-metin okumasi
---

# kumar2025advanced

## Tek cümlede
DDPG ile UE başına HOM'u ayarlayan (TTT de anılıyor ama eylem yalnız HOM) 5G UDN simülasyon çalışması; MATLAB/PyTorch ortamında 10-60 km/h'de FCA, AHA ve EMSE uyarlamalı baseline'larına karşı NOH, HOF, PPHP, throughput ve gecikme raporluyor (J. King Saud Univ. CIS 2025).

## Bize ilgisi
Kalite uyarısı — sentezde dikkatle ve yalnız 'uyarlamalı klasik baseline kullanan örnek' olarak anılmalı; sayıları alıntılanmamalı. Ciddi tutarsızlıklar: başlık/özet HOM+TTT diyor, yöntem yalnız HOM (Böl. 3.3); aktör çıkışı 0-50 aralığında sigmoid iken HOM aralığı 0-10 dB (Böl. 3.3.2 vs Denk. 6); Tablo 3'te birimler eksik (bant genişliği '100/200', güç '30/20'), mmWave için BS arası 1000 m; throughput '208.78 bit/s' (Böl. 5); sonuç bölümündeki yüzdeler (%35.2 PPHP, %28.7 HOF, %22.5 thr, %17.9 OP) metin ve şekillerde izlenemiyor; sonuç metninde 'önerilen grup ile karşılaştırma grubu arasında' gibi anlamsız ifadeler; veri erişilebilirliği 'kaggle.com' (genel adres) diyor ama veri simülasyon. Durum (HOP, OP, PPHP) ve ödül tanımı belirsiz; tohum/GA yok. Olumlu tek yön: baseline'lar uyarlamalı klasik yöntemler (FCA, AHA, EMSE — EMSE = nie2015enhanced) — ama sabit ayarlı baseline yok. EK (kontrol 2026-10-25; tüm tutarsızlıklar tam metinde doğrulandı): (1) 'reward' (ödül) kelimesi tam metinde HİÇ geçmiyor — DDPG kullanan bir çalışmada ödül fonksiyonu tanımlanmamış; actor girdisi HOP, OP, PPHP (Böl. 3.3.2). (2) Sonuç bölümünde uyarlamalı FCA ve AHA 'static schemes' diye anılıyor. (3) HOF: önerilen 1.18, diğerleri 1.65-2.0 (birim yok); 1 − 1.18/2.0 ≈ %41 olur, 'en fazla %28.7' ifadesiyle uyuşmuyor (1 − 1.18/1.65 ≈ %28.5). PPHP'de '%35.2 azalma' ile '10 km/h'de %18.6'dan 60 km/h'de %47.9'a' ifadesinin ilişkisi belirsiz. (4) İlgili çalışmalarda Nie ('2014') 'yalnız hıza göre TTT' diye anlatılıyor; nie2015 HO türüne göre TTT ve pikoda HM de ayarlıyor. Alhammadi'nin '%70'ten fazla' iddiası aynen aktarılıyor. Yayın: J. King Saud Univ. CIS 37:115 (2025), DOI 10.1007/s44443-025-00124-0.

**Düzeltme 2026-11-15:** FCA, AHA ve EMSE'nin yazarların kendi senaryosunda çalıştırıldığına dair bir ifade tam metinde bulunamadı; metin "compared with the results of the existing models" diyor (sonuç bölümü, Tablo 3 sonrası). Alıntı olduğu kesin değil. Yeni kodlama kuralına göre (`rq2_sentez.md` §1.2) RQ2 tablosunda `mse = hayir`, `uyarlamali_klasik = yok`, bayrak `alinti_kiyas`. Aşağıdaki tabloda `mse_karsilastirma` ve `adaptif_klasik_baseline` alanları ilk okumadaki hâliyle duruyor.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | HO parametre (HOM; TTT anılıyor) UE başına ayarı |
| platform | MATLAB + PyTorch simülasyon (özel) |
| gercek_yigin | hayir |
| kontrol_edilen | HOM (sürekli; aralık tutarsız: 0-10 dB vs aktör 0-50) |
| ogrenici | DDPG (400/300 nöron) |
| hucre_ue | FR1 36 / FR2 49 hücre, 50 UE, 6x6 km |
| hiz | 10-60 km/h (rastgele yol noktası) |
| hizli_sonumleme | belirtilmiyor (Gauss gürültü) |
| olcum_gurultusu_l3 | 'Gauss gürültü' anılıyor, model ayrıntısı yok |
| baseline_listesi | FCA (bulanık), AHA (uyarlamalı), EMSE (hız durumu tahmini) |
| sabit_baseline_ayarli | hayir (sabit baseline yok) |
| mse_karsilastirma | evet (EMSE, nie2015) |
| adaptif_klasik_baseline | evet (FCA, AHA, EMSE) |
| kazanc_ozeti | Sonuçta PPHP -%35.2, HOF -%28.7 (60 km/h), thr +%22.5 iddia ediliyor; metin/şekillerle izlenemiyor — güvenilmez |
| tohum_ga | 10 test turu; GA yok |
| kod_acik | hayir |
| rq | RQ1,RQ2 |

