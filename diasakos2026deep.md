---
bibkey: diasakos2026deep
baslik: "Deep Reinforcement Learning for Handover Optimization in 5G Networks"
okuma: tam-metin
rq: [1, 2]
oncelik: B
tarih: 2026-12-03
dogrulama: tam-metin okumasi
---

# diasakos2026deep

## Tek cümlede
ICUFN 2026 (Patras, 6 sayfa). Soyut bir Gymnasium ortamında PPO ve DQN, ağ geneli tek bir histerezis seviyesi seçiyor. Eylem kümesinin beş seviyesinin her biri sabit baseline olarak da koşulmuş. İki ajan da en iyi sabit seviyeye yakınsıyor ve onunla neredeyse aynı sonucu veriyor; yazarlar bunu senaryonun yarı durağan olmasına bağlıyor.

## Çıkarım
| Alan | Değer | Konum |
|---|---|---|
| Ortam | Kendi Gymnasium ortamı; 5 gNB, 100 UE, 0–100 birim soyut alan; 3GPP yığını soyut; TTT yok | Böl. IV, Tablo I |
| Kanal | 1/d^α yol kaybı + "log-normal fading" (Böl. IV); Böl. VI "shadowing ve fast fading modellenmedi" diyor (çelişki) | Böl. IV, VI |
| State | 100 UE × 6: konum (x, y, z), hız, hizmet veren gNB, boş alan | Böl. III-A |
| Action | Ağ geneli histerezis seviyesi {H₀..H₄}; değerler verilmiyor | Böl. III-A, III-E |
| Reward | a·başarı − b·başarısızlık + c·SINR + d·throughput + η·adalet; S0–S5, S1 sonuçlara bakılarak seçilmiş | Denk. 1, Böl. III-D |
| Öğrenici | PPO ve DQN (Stable-Baselines3), 500k adım | Böl. III, Tablo II–III |
| Baseline | Fixed-hyst(0..4) (eylem kümesinin tamamı), Adaptive-Hyst, A3-Smoothed-Hyst, Nearest-BS, SINR-based | Böl. III-C, III-E |
| Ayarlı mı? | Evet: eylem uzayının tam taraması | Böl. III-E |
| Ölçütler | Başarı oranı = başarılı olay / **karar adımı**; başarısızlık = SINR < eşik; SINR; log2(1 + SINR); Jain | Böl. III-D |
| Ana sonuç | PPO = DQN: 0.7509 / 124.55 / 0.1841 / 98.33 / 0.8918; Fixed-hyst(0): 0.7423 / 128.85 / 0.1852 / 97.58 / 0.8973 | Tablo IV |
| İstatistik | Tohum, tekrar, GA yok | — |
| Kod / veri | "Reproducible framework" deniyor ama bağlantı yok | Özet |

## Sınırlılıklar
- Kalibrasyon: ajanlar en iyi sabite yakınsıyor; fark gürültü olabilir.
- Ölçüt tanımları agresif ayarı kayırıyor; ping-pong raporlanmıyor.
- "Sabit bozulur, PPO sağlam" iddiası test edilmiyor.
- Ödül ayarı sonuca göre seçilmiş; parametre değerleri yok; sönümleme çelişkisi.

## Bize ilgisi
- F2 için en temiz literatür örneği: durağan senaryoda PPO en iyi sabiti yeniden keşfediyor. Deney 12 (headroom ≈ 0) ile aynı yönde.
- Sözleşme önerileri: dağılım kayması testi; PPO'nun seçtiği (A3, TTT) dağılımı ve en sık seçilen sabitle eşleştirilmiş kıyas; ölçüt paydaları açık.
- Rehberli okuma: `sentez/rehberli_okuma_birebir.md` #59.

## Atıf için önerilen cümle (İngilizce)
> Diasakos et al. [diasakos2026deep] run every level of their discrete global hysteresis action set as a fixed baseline; PPO and DQN both converge to the best fixed level and match it within a small margin, which the authors attribute to the quasi-stationary scenario.

## Snowballing adayları
- Ref. [3] = voigt2025deep (zaten çekirdekte; DOI aynı).
- Liu, Kwong ve ark., ultra yoğun ağlarda RL ile uyarlamalı handover, Proc. SPIE 2020 (ref. [5]); kwong2024autonomous ile ilişkisi kontrol edilebilir.
