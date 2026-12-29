---
bibkey: amodei2016concrete
baslik: "Concrete Problems in AI Safety"
okuma: tam-metin (Böl. 2, 4, 6, 7, 9 tam, Böl. 3 ve 5 taranarak, Böl. 8 okunmadı)
rq: [5]
oncelik: C
tarih: 2026-12-04
dogrulama: tam-metin okumasi
---

# amodei2016concrete

## Tek cümlede
arXiv 2016 konum makalesi (hakemli değil, deney yok). RL'de istenmeyen ve zararlı davranışı beş sorunda topluyor (yan etkiler, ödül hilesi, ölçeklenebilir denetim, güvenli keşif, dağılım kayması) ve araştırma yönleri öneriyor.

## Çıkarım
| Alan | Değer | Konum |
|---|---|---|
| Sınıflandırma | Yanlış amaç (yan etki, ödül hilesi); pahalı değerlendirme (denetim); öğrenme süreci (keşif, dağılım kayması) | Böl. 2 |
| Ödül hilesi kaynakları | Kısmen gözlenen hedef, karmaşık sistem, soyut ödül, Goodhart, geri besleme, wireheading | Böl. 4 |
| Önlemler | Çoklu ödül, ödül tavanı, tuzak teli, dikkatli mühendislik vb.; tavan "gözünü kapatma"yı önleyemez | Böl. 4 |
| Güvenli keşif | Riske duyarlı ölçüt, gösterim, benzetimde keşif, sınırlı keşif, güvenilir politika, insan denetimi; pratikte elle kodlanmış kurallar | Böl. 6 |
| Dağılım kayması | Kovaryat kayması, kısmen belirlenmiş model, birden çok dağılımda eğitim + stres testi, sözleşmeli ML | Böl. 7 |

## Sınırlılıklar
- Hakemli değil; öneriler kanıtlanmış değil; örneklerin çoğu güçlü ajanlarla ilgili.

## Bize ilgisi
- Karar 5'in sabit paydası: Goodhart türü "oranı HO ile seyreltme" hilesini kapatıyor.
- Ping-pong (ayrı sınır yok) izlenmeli; ödül dışı ölçütleri her zaman raporlamak (tuzak teli karşılığı); K5 davranış analizi.
- K11 (benzetimde + sınırlı keşif, ayarlı sabite dönüş), K4 (çapraz platform stres testi).
- Atıf kararı (öneri): Related Work'te yok; en fazla Yöntem / Tartışma'da Karar 5 paydası ya da K11 için bir atıf.
- Rehberli okuma: `sentez/rehberli_okuma_birebir.md` #74.

## Atıf için önerilen cümle (İngilizce)
> Normalising the failure-rate constraint by the handover count of a fixed reference setting, rather than by the policy's own handover count, removes an incentive to trigger extra handovers merely to dilute the failure rate, a form of reward hacking [amodei2016concrete].
