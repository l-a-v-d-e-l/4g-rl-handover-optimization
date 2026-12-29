---
bibkey: khan2026reinforcement
baslik: "Reinforcement learning-assisted time-to-boundary mobility control with selective DAPS for QoS-aware handover in dense HetNets"
okuma: tam-metin + yazarların açık kodu (okundu, çalıştırılmadı)
rq: [1, 2]
oncelik: B
tarih: 2026-12-03
dogrulama: tam-metin okumasi
---

# khan2026reinforcement

## Tek cümlede
Discover Computing (Springer) 2026, 51 sayfa. Tek UE'li, tek boyutlu bir modelde kural kısıtlı tablo Q-learning, her 10 ms'de ölçüm, DAPS ve handover kararı veriyor (doğrudan karar ailesi). Izgarayla ayarlanmış A3-TTT'ye karşı istatistiksel testle anlamlı ama küçük kazanç raporlanıyor (30 eşleştirilmiş koşu, Wilcoxon + Holm). Ablasyon ve kod okuması, kazancın çoğunun mekanizmalardan ve yalnız RL'li şemalara uygulanan 18 s kilitten geldiğini gösteriyor.

## Çıkarım
| Alan | Değer | Konum |
|---|---|---|
| Ortam | Kendi Python simülatörü; tek UE, 1-B hat, ISD 500 m, 12 m/s, 10 ms adım, 600 s | Böl. 3.1, Tablo 2 |
| Kanal | Log-mesafe (üs 3.2), gölgeleme 4.2 dB, hızlı sönümleme dB'de Gauss 2.8 dB, ölçüm gürültüsü 1.9 dB, yalnız hizmet veren bağlantıda 18 dB engelleme | Böl. 3.2.1–3.2.2 |
| Eylem | {IDLE, MEASURE, DAPS_ON, FORCE_HO} (doğrudan karar; A3 ayarı yok) | Denk. 42 |
| Öğrenici | Tablo Q-learning (907 200 durum, ≈ %1 ziyaret); uzman önseli + RL artığı (δ_Q = 0.05) | Böl. 3.6, Tablo 5 |
| Ödül | 10+ terimli şekillendirilmiş ödül | Denk. 59–70, Tablo 1 |
| Baseline | Sabit A3-TTT (2.5 dB / 0.20 s); **ızgarayla ayarlı** A3-TTT (0.08 s / 2.0 dB; 20 noktalı ızgara; seçilen TTT alt kenarda); DAPS hep açık; koşullu HO | Böl. 5.2, Tablo 2, 8 |
| Ayarlı mı? | Evet (ızgara, ayrı doğrulama), ama ızgara kenarı ve ağırlıkları verilmeyen birleşik amaç | Böl. 5.2 |
| Güvenlik kuralları | 0.75 s en az kalma, 80 ms onay, **18 s kilit yalnız RL'li şemalarda** | Denk. 44–55; Tablo 2; kod `is_rl_scheme` |
| Ana sonuç | Ayarlı A3'e karşı gecikme −%1.78 (0.30 ms), P95 −%0.60, kayıp −%25, enerji −%44, sinyalleşme −%89 (p_Holm < 0.001); jitter anlamsız (0.052); ping-pong %0, RLF 0.02 /dk; throughput eşit | Tablo 4, 7 |
| Ablasyon | Kural-yalnız: gecikme 16.79, kayıp 0.221, enerji 23.81, sinyalleşme 2.53 (OURS'tan iyi); ping-pong %3.42; kilit kaldırılınca çöküş (66.98 HO/dk) | Tablo 12 |
| Genelleme | OURS RLF 0.0894 /dk vs ayarlı A3 0.0453, kural-yalnız 0.0200 | Tablo 10 |
| İstatistik | 30 eşleştirilmiş koşu; eğitim tohumları 1001–1500, değerlendirme 20001–20030; %95 GA; Wilcoxon + Holm | Böl. 4.1, 5.1 |
| Kod / veri | Kod GitHub'da (makaledeki bağlantı); veri istek üzerine | "Code / Data availability" |

## Sınırlılıklar
- Bilgi asimetrisi: TTB için konum, yön, hız, sınır; kuyruk durumu.
- Baseline 0.04 s'de ölçüm yapıyor, önerilen yöntem en az 0.20 s arayla. Sinyalleşme ve enerji kazancının kaynağı bu.
- Ping-pong %0 yapısal (kilit 18 s > pencere 3.5 s; kilit yalnız RL'li şemalarda).
- Seyrek olaylarda GA negatife iniyor (ayarlı A3 ping-pong 0.26 ± 0.50).
- Kanal, DAPS ve enerji normalize soyutlamalar.

## Bize ilgisi
- RQ2: "güçlü baseline + istatistik" ölçütlerini birlikte karşılayan üç eserden biri. Değerlendirme protokolü bizim için model.
- Ama kazanç RL'e atfedilemiyor. Bizim "aynı mekanizma, aynı bilgi, aynı uzay" tasarımımızın neden gerektiğinin en iyi örneği.
- Sözleşmeye önerilen iki kural: güvenlik / kararlılık kuralları bütün yöntemlere aynı; ayarlı baseline ızgarası kenara dayanırsa genişletilir.
- Rehberli okuma: `sentez/rehberli_okuma_birebir.md` #57.

## Atıf için önerilen cümle (İngilizce)
> Khan et al. [khan2026reinforcement] report statistically tested gains (30 paired runs, Wilcoxon with Holm correction) of a rule-constrained tabular Q-learning controller over a grid-tuned A3-TTT configuration, but in a single-UE one-dimensional model; their ablation shows that the rule-only variant is not worse in delay, loss, energy and signaling, and the 18 s handover lockout that removes ping-pong is applied only to the RL variants.

## Snowballing adayları
- Lee ve ark., DDQN ile akıllı DAPS handover (5G mmWave), ref. [5].
- Kwong ve ark., DDPG ile HO parametre optimizasyonu, ref. [6]. `kwong2024autonomous` kaynak listesinde var; aynı eser mi, kontrol edilmeli.
