---
bibkey: singh2026intelligent
baslik: "Intelligent optimization of handover control parameters for beyond 5G networks using fuzzy logic and differential evolution algorithm"
okuma: tam-metin
rq: [2, 5]
oncelik: C
tarih: 2026-12-04
dogrulama: tam-metin okumasi
---

# singh2026intelligent

## Tek cümlede
Physica Scripta 2026 (IET Lucknow, 20 sayfa). Diferansiyel evrim, HOM ve TTT'yi ya elle yazılmış kapalı bir fonksiyona (HOM² + HOM + TTT; en küçük değeri apaçık (0, 0) köşesinde) ya da 6 kurallı bir bulanık sistemin çıktısına göre arıyor. Ağ benzetimi tanımlanmıyor; yazarlar eseri "theoretical research" diye niteliyor.

## Çıkarım
| Alan | Değer | Konum |
|---|---|---|
| Ortam | MATLAB; topoloji, kanal, UE, süre, tekrar **verilmiyor** | Böl. 5 |
| Aranan | HOM ∈ [0, 10] dB, TTT ∈ [0, 4800] ms (sürekli) | Böl. 4.1 |
| Fitness (DEA / PSO) | Rate_HOF = HOM² + HOM + TTT (Lema 2021 [14] Denk. 9; P = 1) | Denk. 1 |
| Fitness (FL-DEA) | Mamdani FIS(HOM, TTT, hız) → HOF + HOPP; 6 elle yazılmış kural | Tablo 6–9 |
| Algoritmalar | DE (N = 30, CR = 0.9, F = 0.8, 50 / 100 iter.), PSO (w = 0.7, c₁ = 1.5, c₂ = 2.0), FLC | Tablo 2, 11, 12 |
| Hız | 30–270 m/s (108–972 km/h) | Tablo 3, 7, 12 |
| Baseline | FLC, PSO, DEA (sabit / 3GPP yok) | Böl. 5 |
| Ana sonuç | FL-DEA: HOF −%77.68 / −%58.52 / −%49.98 (FL / PSO / DEA); HOPP −%56.96 / −%67.67 / −%41.47; 90 m/s'de RLF 0.0181 | Böl. 5.6, 5.8 |
| İstatistik | Yok | — |
| Veri / kod | Paylaşılmıyor | Data availability |

## Sınırlılıklar
- Denk. 1'in en küçük değeri köşede; algoritma karşılaştırması anlamsız. Birim sorunu.
- FL-DEA döngüsel; sonuçların hesaplanışı belirsiz; benzetim tanımı yok; gerçek dışı değer aralıkları.

## Bize ilgisi
- Okunan dört metasezgisel eserden ikisi (weng, singh) adayları formülle puanlıyor. Bizim "aynı fitness, aynı benzetim, aynı bütçe" tasarımımız bu kümede ayırt edici (yalnız okunan eserlerle sınırlı).
- Rehberli okuma: `sentez/rehberli_okuma_birebir.md` #65.

## Atıf için önerilen cümle (İngilizce)
> Singh and Chauhan [singh2026intelligent] tune HOM and TTT with differential evolution whose fitness is either a closed-form function of HOM and TTT or the output of a hand-written fuzzy rule base; no network simulation setup is specified.

## Snowballing adayları
- Lema 2021, "Handover performance evaluation under dynamic user characteristics", Wirel. Pers. Commun. 120 (ref. [14]): PSO ile HOM / TTT; Denk. 1'in kaynağı. Fitness'ın orada nasıl türetildiği kontrol edilebilir (metasezgisel kümesinde yok).
