---
bibkey: parameswaran2022cognitive
baslik: "Cognitive Network Function for Mobility Robustness Optimization in Cellular Networks"
okuma: tam-metin
rq: [1, 2]
oncelik: B
tarih: 2026-12-03
dogrulama: tam-metin okumasi
---

# parameswaran2022cognitive

## Tek cümlede
IEEE WCNC 2022 (TU Ilmenau, 6 sayfa). Hücre başına (Hys, TTT), hücredeki UE hız dağılımına göre her 5 s'de regresyon ya da SVD öneri sistemiyle seçiliyor (RL değil). Kazanç, keşifte bulunan tek ayara karşı bileşik bir KPI'da +%3.7. Bileşenlerde ise HFR düşerken ping-pong artıyor; ortalamalardan hesaplanan KPI sıralamayı tersine çeviriyor.

## Çıkarım
| Alan | Değer | Konum |
|---|---|---|
| Ortam | Nokia Bell Labs C++ LTE simülatörü (kapalı); 7 site × 3 sektör = 21 hücre, ISD 500 m, 10 MHz | Böl. VII-A, Tablo I |
| Kanal | 128.1 + 37.6 log10(d km); gölgeleme 6 dB, 50 m; hızlı sönümleme belirtilmiyor | Tablo I |
| Hareketlilik | Rastgele yürüyüş; 11 senaryo, 5–100 km/h karışımları, 240–360 UE; 200 s / senaryo | Tablo II |
| Bağlam (state) | Hücredeki UE'lerin 5 hız sınıfına dağılımı (ENV ID) | Böl. IV-A |
| Action | 143 (Hys 0–6 dB × 11 TTT 0.128–5.12 s); hücre başına; SON aralığı 5 s | Böl. IV-B |
| Ölçüt | KPI_MRO = (1 − (0.65·HFR + 0.35·PPR))·50 | Denk. 1–4 |
| Öğrenici | Doğrusal regresyon, XGBoost, SVD öneri sistemi (denetimli; RL değil) | Böl. V–VI |
| Baseline | Rastgele keşifte en yüksek ortalama KPI'lı tek ayar: Hys 1 dB, TTT 0.160 s | Böl. VII-B |
| Ayarlı mı? | Kısmen: gürültülü keşiften; tam tarama ve tekrar yok | Böl. VII-B |
| Ana sonuç | SVD: KPI 39.82 → 41.28; HFR 0.131 → 0.109; PPR 0.145 → 0.193; en büyük PPR 0.43 → 0.65 | Tablo IV |
| Yeniden hesap | Ortalama HFR / PPR'den KPI: Default ≈ 43.20, SVD ≈ 43.10, LR ≈ 42.46, XGB ≈ 42.27 (ters sıralama; benim hesabım) | Tablo IV + Denk. 1–2 |
| İstatistik | Tek 2200 s'lik yineleme; tohum / tekrar / GA yok | Böl. VII-A |
| Kod / veri | Yok | — |

## Sınırlılıklar
- Bileşik KPI toplama biçimine (oranların ortalaması / ortalamaların oranı) ve ölçeğe ("1 − x" · 50) bağlı; β keyfi, duyarlılık yok.
- Çevrimiçi değerlendirme eğitim senaryolarında.
- Bilgi asimetrisi (UE hızı); hızlı sönümleme yok.

## Bize ilgisi
- D12'deki "hız sınıfı başına en iyi sabit" baseline'ının öğrenilmiş bir hâli. Tek ayarlı sabite karşı kazancı belirsiz. F2 için Altman ve Deney 12 ile aynı yönde bir işaret (kanıt değil).
- Fitness'ta başarısızlıkların şart olmasının (Karar 3) gerekçesine örnek (`makale_notlari/03` satır 31).
- Sözleşme önerisi: oran ölçütlerinde toplama biçimi yazılsın (ortalamaların oranı esas).
- Rehberli okuma: `sentez/rehberli_okuma_birebir.md` #58.

## Atıf için önerilen cümle (İngilizce)
> Parameswaran et al. [parameswaran2022cognitive] select per-cell hysteresis and TTT from the cell's speed distribution and report a 3.7% gain in a weighted MRO score over the best setting found during random exploration, while the ping-pong ratio increases from 0.145 to 0.193; no repeated runs are reported.

## Snowballing adayları
- Mwanje & Mitschele-Thiel 2014, dağıtık işbirlikçi Q-learning ile hıza duyarlı HO optimizasyonu (ref. [11]).
- Bag ve ark. 2020, SON işlevlerinin koordinasyonu için öneri sistemleri, IEEE TNSM (ref. [5]).
