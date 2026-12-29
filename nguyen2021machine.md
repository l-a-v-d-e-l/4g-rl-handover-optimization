---
bibkey: nguyen2021machine
baslik: "Machine Learning–Based Mobility Robustness Optimization Under Dynamic Cellular Networks"
okuma: tam-metin
rq: [1, 2]
oncelik: B
tarih: 2026-12-04
dogrulama: tam-metin okumasi
---

# nguyen2021machine

## Tek cümlede
IEEE Access 2021 (Ulsan). Küçük hücreler açılıp kapandıkça cSON, önceki Q tablolarını ya da geometrik bir modelden çıkan optimum tahminini gönderiyor; dSON'lar RLF / HO oranı %1'i aşınca kural gibi bir durum algılamasıyla ve tablo Q + softmax ile TTT ve CIO'yu ayarlıyor. Baseline'lar yalnız öğreniciler; kazanç büyük ölçüde topoloji değişikliğinin önceden bilinmesinden.

## Çıkarım
| Alan | Değer | Konum |
|---|---|---|
| Ortam | Kendi benzetimi; 12 küçük hücre, 4 topoloji × 20 dk; Manhattan 5 ve 30 km/h, 200 UE; RWP 5 km/h ek deney | Böl. V-A, V-C |
| Kanal | α 4.33; log-normal σ 6 dB + Rayleigh; 23 dBm; Qout −4 dB, τR 500 ms | Böl. V-A |
| State | 4 durum (CIO±, TTT±), too-late ile too-early + ping-pong oranlarının karşılaştırmasından (Algoritma 6) | Böl. IV-B |
| Action | TTT 0–480 ms, CIO −4..4 dB (1 dB; ek deneyde 0.5 dB); softmax τ = 1 | Böl. V-A, Denk. 13 |
| Maliyet | Rij = too-late / HO + (ping-pong + too-early) / HO; RLF / HO ≤ %1 ise eylem yok | Denk. 8–11, Algoritma 4 |
| Öğrenici | Tablo Q (yalnız eyleme bağlı), β 0.1, λ 0.95; Denk. 14'te max (maliyet en küçüklemesinde) | Denk. 12–14 |
| Ön bilgi | Topoloji değişince önceki Q tabloları ya da geometrik (Apollon çemberi) optimum tahmini, 3GPP değerlerine yuvarlanmış | Algoritma 1–3 |
| Baseline | MRO-ABC [6], MRO-Q [16]; varsayılan 256 ms / 3 dB / 0 / 0 yalnız başlangıç; sabit ayar yok | Böl. V-A |
| Ana sonuç | Uyarlama süresi 5 km/h 0.25 / 4.75 / 6 dk; 30 km/h 0.75 / 3.25 / 2.25 dk. Sağlama oranı 5 km/h %93.75 / 72.5 / 22.5; 30 km/h MRO-ML %96.25 | Böl. V-B (Tablo 1–4, metin) |
| İstatistik | Tekrar sayısı, dağılım, test yok | — |

## Sınırlılıklar
- Kazancın kaynağı (önceden haber + model) ile öğrenme ayrılmıyor; ablasyon yok.
- Sabit / ayarlı baseline yok.
- Hangi parametrelerin ayarlandığı tutarsız (giriş: TTT, Hys, CIO; algoritma: TTT, CIO; problem: A3Offset de).
- "416.7% iyileşme" aslında 4.17 kat.

## Bize ilgisi
- %1 RLF hedefi: HO başına; bizim ε zaman başına (Karar 5). Literatür noktası, payda farkıyla.
- Algoritma 4 + 6: K6 basit uyarlamalı kural baseline'ının tarifi.
- Denk. 3: tek komşuda A3 offset ≡ CIO ≡ Hys.
- `makale_notlari/03` satır 55: RLF'de benzetim kesilmiyor (bölüm kavramı yok); atıf bu anlamda doğru.
- Rehberli okuma: `sentez/rehberli_okuma_birebir.md` #71.

## Atıf için önerilen cümle (İngilizce)
> Nguyen and Kwon [nguyen2021machine] combine a geometry-based estimate of the optimal offset with tabular Q-learning to adapt TTT and CIO after small-cell on/off events; their gain in adaptation time stems largely from prior knowledge of the topology change, which the learning baselines do not receive, and no fixed or tuned baseline is evaluated.
