---
bibkey: jhansi2025adaptive
baslik: "Adaptive Time-to-Trigger and Hysteresis Control in a Deep Reinforcement and Edge-Aware Smart Handover Framework for Intelligent Mobility Management in 5G and Beyond"
okuma: tam-metin
rq: [1, 2]
oncelik: B
tarih: 2026-12-04
dogrulama: tam-metin okumasi
---

# jhansi2025adaptive

## Tek cümlede
ICRTEECT 2025 (SR Üniv., 6 sayfa). ns-3 mmWave'de, durumunda gerçek UE hızı ve komşu hücrelere mesafe bulunan bir DQN, TTT (0–160 ms, 20 ms adım) ve Hys (0–6 dB) seçiyor. Ayarsız ve kendi içinde çelişkili baseline'lara karşı büyük kazançlar raporlanıyor. Yöntem tanımı tutarsız (DQN / A3C / SARSA).

## Çıkarım
| Alan | Değer | Konum |
|---|---|---|
| Ortam | ns-3.38 + mmWave, TensorFlow; 1 makro + piko / femto; 1000 × 1000 m; Gauss–Markov 1–20 m/s | Böl. IV |
| State | RSRP, UE hızı (IMU / GPS), komşulara mesafe, top-k SINR, mevcut TTT / Hys | Böl. III-A, IV-A |
| Action | TTT 0–160 ms (20 ms adım; 3GPP dışı) × Hys 0–6 dB (1 dB) | Böl. IV-A |
| Reward | Sözel (gereksiz HO cezası; throughput, düşük kayıp ve gecikme ödülü); formül yok | Böl. IV-A |
| Öğrenici | DQN 128-64-32 (Böl. III-D'de "DQN ya da A3C", Böl. VI'da "SARSA"); ayrıca kural tabanlı TTT (Denk. 4) | Böl. III–VI |
| Baseline | Sabit 80 ms / 2 dB; VAHO (tabloda 80 ms / 3 dB sabit); statik NN (sonuçlarda yok) | Böl. IV-C, Tablo I |
| Ana sonuç | HSR %97.4 / 89.2 / 85.7; PP %1.3 / 4.1 / 6.7; thr 32.5 / 26.8 / 24.1 Mbps; kayıp 0.9 / 1.7 / 2.6 %; HO gecikmesi 45.2 / 64.5 / 71.3 ms | Tablo I |
| İstatistik | "100 koşu ortalaması"; dağılım yok | Böl. IV-B |

## Sınırlılıklar
- Bilgi asimetrisi; ayarsız ve çelişkili baseline; belirsiz yöntem; standart dışı TTT; ödül formülü yok.

## Bize ilgisi
- D5'in gerekçesi için bilgi asimetrisi örneği (`makale_notlari/03` satır 82; atıf doğru).
- Eylem uzayı standart kümeden ve ayırt edilebilen TTT'lerden (D2, A22).
- Rehberli okuma: `sentez/rehberli_okuma_birebir.md` #70.

## Atıf için önerilen cümle (İngilizce)
> Jhansi et al. [jhansi2025adaptive] select TTT and hysteresis with a DQN in ns-3 whose state includes the true UE velocity and the distance to neighbouring cells, information not available to the fixed baselines; the TTT action set uses 20 ms steps outside the 3GPP set, and no dispersion over the 100 reported runs is given.
