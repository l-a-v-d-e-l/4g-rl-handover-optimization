---
bibkey: klein2013fuzzy
baslik: "Fuzzy Q-Learning for Mobility Robustness Optimization in Wireless Networks"
okuma: tam-metin
rq: [1, 2]
oncelik: C
tarih: 2026-12-03
dogrulama: tam-metin okumasi
---

# klein2013fuzzy

## Tek cümlede
IEEE Globecom Workshops 2013 (Kaiserslautern, 6 sayfa). Bulanık Q-learning, KPI hatalarına göre sektör başına HYS / TTT'yi ya da hücre çifti başına CIO'yu ayarlıyor. Senaryo: hızlı sönümleme, otoyolda konvoylar, kapsama delikleri ve kapanan bir sektör. Sabit TTT, eğilime dayalı MRO ve hıza göre TTT baseline'larıyla kıyaslanıyor. Sonuçlar yalnız sektör başına şekillerde; hıza göre TTT baseline'ı 3GPP ölçeklemesinin ters yönünde.

## Çıkarım
| Alan | Değer | Konum |
|---|---|---|
| Ortam | LTE sistem düzeyi simülatör; 3 sektörlü makro, 500 m; 2 GHz / 10 MHz; 10 ms zaman adımı | Böl. IV-A, Tablo III |
| Kanal | Gölgeleme 8 dB / 50 m; **hızlı sönümleme 2 kollu Rayleigh** | Tablo III |
| Hareketlilik | 780 otoyol kullanıcısı, 120 km/h, konvoy; sektör başına 5 yavaş kullanıcı; kapsama delikleri; %5'ten sonra bir sektör kapalı | Böl. IV-A, Şekil 3 |
| State | CDR, HFR, PHR'nin hedefe göre göreli hatası + HYS büyüklüğü (bulanık etiketler) | Böl. III, Tablo I |
| Action | 8 kural × 3 aday eylem: HYS / TTT ↑↓ (FQL_HYS) ya da CIO (FQL_CIO) | Tablo I |
| Reward | Σ w_m (KPI*_m − KPI_m); hedefler {%1.25, %2.5, %5}, ağırlıklar {4, 2, 1} | Denk. 8, Tablo III |
| Öğrenici | Bulanık Q-learning (Glorennec & Jouffe), λ = 0.9, γ = 0.95, κ = 0.01; en iyi eylem ε = 0.8 olasılıkla | Böl. III, Tablo II |
| Baseline | REF (TTT 160 ms), VC TTT (hızlıya 320 ms), TBHOA / TBHOA2 ([2]) | Böl. IV-B |
| Ayarlı mı? | Hayır | — |
| MSE? | VC TTT var ama **3GPP yönünün tersi** (TS 36.331 §5.5.6.2: sf ≤ 1) | Böl. IV-B |
| Ölçütler | CDR, HFR, PHR, OPI (ödülle aynı ağırlıklar), memnun kullanıcı, erken HO toplamı | Denk. 2–4, 15; Şekil 4–9 |
| Ana sonuç | FQL çoğu sektörde HFR / PHR'de daha iyi, her sektörde değil; geç handover hiç gözlenmemiş; VC TTT'ye karşı kazanç düşük | Böl. IV-B, V |
| İstatistik | Yok; sayı yok | — |

## Sınırlılıklar
- Ayarsız baseline'lar; tek yönlü (yalnız erken HO) senaryo.
- Elle tasarlanmış kural tablosu; ablasyon yok; ödül = değerlendirme ölçütü.
- Sonuçlar yalnız şekilde.

## Bize ilgisi
- MSE: literatürde 3GPP hız ölçeklemesini baseline olarak kullanan çalışma fiilen yok (kodlanmış küme içinde). D12 planı bir katkı. RQ2 "mse = evet" ve Related Work satır 60 yeniden değerlendirilmeli (Umut onayına bırakıldı).
- Erken / geç RLF ayrımının teşhis değeri (öneri).
- Sönümlemeli bir MRO senaryosu örneği (K3 bağlamı).
- Rehberli okuma: `sentez/rehberli_okuma_birebir.md` #62.

## Atıf için önerilen cümle (İngilizce)
> Klein et al. [klein2013fuzzy] tune hysteresis/TTT or CIO with fuzzy Q-learning in a highway scenario with fast fading and a failed sector, and compare against a fixed TTT, a trend-based MRO algorithm and a velocity-class TTT that lengthens TTT for fast users—the opposite direction of 3GPP speed scaling; results are shown per sector in figures only, without statistics.

## Snowballing adayları
- Viering ve ark., ISWCS 2011, "MRO beyond Doppler effect and WSS assumption" (ref. [8]): ağ geneli / hücre / hücre çifti düzeyinde MRO karşılaştırması; konuma özgü parametrelerin kazancı. K6 ve tiwana2010 bağlamında ilginç.
- Ren ve ark., VTC 2013, sokağa özgü handover optimizasyonu (ref. [9]).
- Jansen ve ark. 2010 (ref. [2]) = TBHOA; jansen2010handover kaynakçamızda.
