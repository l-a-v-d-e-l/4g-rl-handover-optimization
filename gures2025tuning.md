---
bibkey: gures2025tuning
baslik: "Tuning of Handover Control Parameters Using Whale Optimization Algorithm in Mobile Networks"
okuma: tam-metin
rq: [2, 5]
oncelik: B
tarih: 2026-12-03
dogrulama: tam-metin okumasi
---

# gures2025tuning

## Tek cümlede
IEEE CSCN 2025 (ÇTÜ Prag / Türk Telekom Ar-Ge; TÜBİTAK 1515). Uyarlanan popülasyonlu balina optimizasyonu (AP-WOA), bütün baz istasyonları için HOM ve TTT'yi arıyor; hedef hücre TOPSIS ile seçiliyor. Serbest uzay yol kaybı olan bir benzetimde, uyarlamalı bir klasik yönteme ve başka bir (kırsal demiryolu) çalışmadan alınmış sabit ayara karşı büyük kazançlar raporlanıyor; ablasyon ve belirsizlik yok.

## Çıkarım
| Alan | Değer | Konum |
|---|---|---|
| Ortam | MATLAB; 1000 × 1000 m; makro + küçük hücre (MHCP / PHP); 2 GHz, 100 MHz; 23 / 15 dBm | Böl. V-A, Tablo I |
| Kanal | Serbest uzay yol kaybı (92.45 + 20 log d + 20 log f); gölgeleme / sönümleme yok | Böl. V-A |
| Hareketlilik | 150 UE; rastgele noktalı yürüyüş ve küme hareketi; 5 / 25 / 60 km/h | Böl. V-A |
| Aranan | Baz istasyonu başına HOM ∈ {−6…6} dB, TTT ∈ {120…480} ms; Hys = 3 dB sabit | Böl. III, Tablo I |
| Fitness | (1 / c_req)·ortalama kapasite − μ·n_h; μ = 100 kb. Problemdeki kapasite şartı fitness'ta yok | Denk. 11–12 |
| Algoritma | AP-WOA, 20 balina; T_max ve durgunluk eşiği verilmiyor | Alg. 1, Tablo I |
| Ek bileşen | TOPSIS hedef seçimi (RSRP, SINR, yük) | Böl. II-D |
| Baseline | Adaptive (SOMNet, Alhammadi 2024); Fixed (Atik 2024 kırsal demiryolu çalışmasının en iyisi: HOM + Hys 8 dB, TTT 240 ms) | Böl. V-B |
| Ayarlı mı? | Hayır (Fixed başka senaryodan) | Böl. V-B |
| Ana sonuç | Kapasite +%47 / +%142 (yürüme), +%34 / +%93 (araç); RLF −%60 / −%80, −%40 / −%67; HO −%24.2 (araç, Adaptive'e göre) | Böl. V-C, Şekil 2–4 |
| İstatistik | 25 koşu ortalaması; belirsizlik / test yok | Böl. V-A |

## Sınırlılıklar
- AP-WOA ve TOPSIS birlikte; ablasyon yok. Sabit baseline ayarsız.
- Fitness–problem uyuşmazlığı; optimizasyon akışı ve bütçesi belirsiz.
- Gerçekçi olmayan kanal (TTT'nin işlevi yok).

## Bize ilgisi
- K6 için örnek: büyük uzayda (baz istasyonu başına) metasezgisel gerekçeli; weng #63 ile birlikte "küçük uzayda tarama, büyük uzayda metasezgisel".
- "Tek değişken" ilkesi ve ablasyon (K1); sabit baseline kendi senaryomuzda ayarlanır (H1).
- Türk Telekom Ar-Ge'nin bu konuda çalıştığına dair bilgi (danışman için not).
- Rehberli okuma: `sentez/rehberli_okuma_birebir.md` #64.

## Atıf için önerilen cümle (İngilizce)
> Gures and Yazici [gures2025tuning] tune per-base-station HOM and TTT with an adaptive-population whale optimization algorithm, but combine it with a TOPSIS-based target-cell selection without an ablation, use a fixed baseline taken from a different (rural railway) study, and model free-space path loss without shadowing or fading.

## Snowballing adayları
- Alhammadi ve ark., "SOMNet: Self-optimizing mobility management for resilient 5G HetNets", Eng. Sci. Technol. Int. J. 52, 2024 (ref. [17]); alhammadi2020velocity ile aynı grup, farklı eser.
- Gures ve ark., IEEE Access 2020, 5G HetNet hareketlilik yönetimi derlemesi (ref. [1]).
- Atik ve ark., WiMob 2024, kırsal demiryolu HO parametre ayarı (ref. [18]).
