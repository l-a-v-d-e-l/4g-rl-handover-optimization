---
bibkey: agarwal2021deep
baslik: "Deep Reinforcement Learning at the Edge of the Statistical Precipice"
okuma: tam-metin
rq: [5]
oncelik: B
tarih: 2026-12-04
dogrulama: tam-metin okumasi
---

# agarwal2021deep

## Tek cümlede
NeurIPS 2021 (Outstanding Paper). Az koşulu (3–10) derin RL değerlendirmesinde nokta tahminlerinin yanıltıcı olduğunu Atari 100k'da 100'er koşuyla gösteriyor; katmanlı bootstrap GA, skor dağılımları, IQM ve iyileşme olasılığı öneriyor, ikili anlamlılık testlerinden kaçınmayı savunuyor (`rliable`).

## Çıkarım
| Alan | Değer | Konum |
|---|---|---|
| Durum | RL'de 5 ya da daha az koşu yaygın; Atari 100k'da çoğunlukla 3 ya da 5 | Şekil 1, Böl. 3 |
| Vaka | Atari 100k, 5 algoritma × 100 koşu, 3–100 koşulu alt örneklem | Böl. 3 |
| Medyan yanlılığı | SPR: 5 ve 100 koşulu medyan farkı (+0.03) iyileşmenin (+0.08) ≈ %36'sı | Şekil 3 |
| Gerekli koşu | Medyan için 50–100; %25 lift 25 koşu, %10 lift 100 koşu; lift 0'da 100 koşuda %20'ye varan sapma | Şekil 2 sağ, Şekil 4 |
| Protokol | "En yüksek skor" ile "eğitim sonu" çok farklı; CURL / SUNRISE kazancının çoğu protokolden | Şekil 5 |
| GA kapsaması | Yüzdelik katmanlı bootstrap N = 10'dan itibaren iyi; 3 koşuda dar | Şekil 6 |
| Öneriler | Katmanlı bootstrap GA, skor dağılımı, IQM, optimallik açığı, P(X > Y) (Mann–Whitney) | Tablo 1, Böl. 4 |
| Test tutumu | İkili anlamlılık testlerinden kaçın; GA ve etki büyüklüğü | Böl. 2 Remark, Böl. 6 |
| Diğer | Bildirilen bazı iyileşmeler yalnız %50–70 olası (Procgen) | Şekil 12 |

## Sınırlılıklar
- Çok görevli kıyaslar için; bizde görev (senaryo) sayısı az.
- Eşleştirilmiş tasarımı ele almıyor.
- Sayılar Atari'ye özgü.

## Bize ilgisi
- K7 ile gerilim: ana sonuç eşleştirilmiş farkın bootstrap GA'sı + P(fark > 0); Wilcoxon + Holm ikincil (öneri, karar Umut'ta).
- K1 (aynı protokol), K10 (tohum sayısı; 10 alt sınır önerisi), bütün koşuların yayımlanması.
- IQM yalnız L / T için; ε uç olaylarla ilgili olduğu için kırpılmaz.
- Künye: NeurIPS 2021 sürümünün DOI'si yok (Crossref 2026-12-04); arXiv girdisi kalıyor.
- Rehberli okuma: `sentez/rehberli_okuma_birebir.md` #73.

## Atıf için önerilen cümle (İngilizce)
> Agarwal et al. [agarwal2021deep] showed that point estimates from a handful of runs can reverse published conclusions in deep RL and recommended interval estimates via stratified bootstrap, robust aggregates such as the interquartile mean, and the probability of improvement instead of dichotomous significance tests; we report paired bootstrap confidence intervals of the per-seed differences between methods.
