---
bibkey: zhu2020research
baslik: "Research on Adaptive Handover Scheme Based on Improved Genetic Algorithm"
okuma: tam-metin (denklemler s. 559 ve şekiller s. 561 görüntüden)
rq: [2, 5]
oncelik: C
tarih: 2026-12-04
dogrulama: tam-metin okumasi
---

# zhu2020research

## Tek cümlede
Procedia CS 2020 (ICMIR-2019, Kunming; 6 sayfa). Yüksek hızlı trende hıza göre histerezis bir genetik algoritmayla seçiliyor. Ama yazıldığı hâliyle fayda ve fitness fonksiyonları (Denk. 13–14) aranan histerezise bağlı değil. Sonuçlar iki hücreli analitik bir modelden, sabit 3 dB'ye karşı, yalnız eğri olarak veriliyor.

## Çıkarım
| Alan | Değer | Konum |
|---|---|---|
| Ortam | Analitik model; tek tren, 2 baz istasyonu (4.8 km aralık), 2 GHz, 1 MHz, ölçüm 500 ms, yürütme 0.5 s | Böl. 2, Tablo 1 |
| Hız | 200 / 350 / 500 km/h | Böl. 4–5 |
| Aranan | Histerezis U ∈ 0–20 dB | Böl. 3 |
| Fitness | Fayda f = (α + β)Vt / 3600; fitness Poisson birikimli olasılığı; U ile bağ yazılmamış | Denk. 13–14 |
| GA | Popülasyon 200, 200 iter., çaprazlama 0.25, mutasyon 0.01, rulet | Tablo 2 |
| Baseline | Sabit 3 dB ("traditional") | Tablo 1, Böl. 4 |
| Ana sonuç | Histerezis 20 → ≈ 2.2 dB (mesafe ve hızla); tetiklenme ve başarı oranı 3 dB'den erken artıyor (yalnız eğri) | Şekil 3–5 |
| İstatistik | Yok | — |

## Sınırlılıklar
- Fitness karar değişkenine bağlı değil (yazıldığı hâliyle); analitik model; sonuç tanım gereği; ping-pong bedeli yok.

## Bize ilgisi
- Okunan 5 metasezgisel eserden 3'ü (weng, singh, zhu) fitness'ı benzetimle hesaplamıyor. Bizim "aynı fitness + bölümler" tasarımımız bu kümede ayırt edici.
- Öneri: GA / GWO uygulamasında fitness'ın karar değişkenine duyarlılığı için bir birim testi.
- Hıza göre histerezisin yönü 3GPP ile tutarlı (klein #62'nin tersi).
- Rehberli okuma: `sentez/rehberli_okuma_birebir.md` #66.

## Atıf için önerilen cümle (İngilizce)
> Zhu and Peng [zhu2020research] select a speed-dependent hysteresis for high-speed trains with a genetic algorithm, but the reported benefit and fitness functions do not depend on the hysteresis being optimized, and results come from an analytical two-cell model against a fixed 3 dB setting.
