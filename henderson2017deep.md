---
bibkey: henderson2017deep
baslik: "Deep Reinforcement Learning that Matters"
okuma: tam-metin
rq: [5]
oncelik: B
tarih: 2026-12-04
dogrulama: tam-metin okumasi
---

# henderson2017deep

## Tek cümlede
AAAI 2018 (arXiv 1709.06560). TRPO, PPO, DDPG ve ACKTR'ın MuJoCo sonuçlarının tohum, hiperparametre, ödül ölçeği, ortam ve kod tabanıyla ne kadar değiştiğini deneyle gösteriyor; çok tohum, güven aralığı, anlamlılık testi, güç analizi, baseline ayarı ve eksiksiz raporlama öneriyor.

## Çıkarım
| Alan | Değer | Konum |
|---|---|---|
| Yöntemler | TRPO, PPO, DDPG, ACKTR (çoğunlukla OpenAI Baselines) | Böl. Experimental Analysis |
| Ortamlar | Hopper, HalfCheetah; ayrıca Walker2d, Swimmer | aynı yer, Şekil 4 |
| Düzen | Ayar başına 5 tohum, bütün deneylerde aynı tohum kümesi; ortalama ± standart hata | aynı yer |
| Tohum etkisi | 10 TRPO koşusu 5 + 5: eğriler ayrışıyor, t = −9.09, p = 0.0016 (bütün eğri üzerinden) | Şekil 5 |
| Mimari | PPO'da (400, 300) güncellemelerin KL'si (64, 64)'ün ortalama 33.52 katı | dipnot 4; Tablo 1–2 |
| Ödül ölçeği | DDPG'de σ̂ < 0.01'de öğrenme başarısız; layer norm etkiyi değiştiriyor | Şekil 3 |
| Anlamlılık örneği | Walker2d ACKTR vs DDPG: t = 1.03, p = 0.334; KS p = 0.697; fark %44.47 (−80.62, 111.72) | Böl. Significance |
| Bootstrap | 10k yineleme, pivotal yöntem; ortam × yöntem ortalama ve %95 GA | Tablo 3 |
| Güç analizi | %25 lift ile bootstrap; kararsız ortamlarda daha çok deneme gerekiyor | Böl. Power Analysis; ek Tablo 14 (okunmadı) |
| Öneriler | Baseline ayarı, çok tohum, GA + anlamlılık, güç analizi, her şeyi raporlama | Discussion and Conclusion |

## Sınırlılıklar
- Kendi deneyleri 5 tohum; belirli bir sayı önerilmiyor.
- Şekil 5'teki t-testi eğri üzerinden (bağımsızlık varsayımı zayıf; benim yorumum).
- Eşleştirilmiş test ve çoklu karşılaştırma düzeltmesi yok.
- Sayılar MuJoCo'ya özgü.

## Bize ilgisi
- K7 (protokol), K8 (ödül ölçeği ve hiperparametreler doğrulamada), K10 (güç analizi), K5 (getiri yerine davranış).
- Ayarsız baseline eleştirimizin RL genelindeki dayanağı.
- Künye: makalede hakemli sürüm `henderson2018deep` (AAAI 32(1), 2018, DOI 10.1609/aaai.v32i1.11694; Crossref ile doğrulandı 2026-12-04). Notlarda anahtar henderson2017deep (arXiv) olarak kalıyor.
- Rehberli okuma: `sentez/rehberli_okuma_birebir.md` #72.

## Atıf için önerilen cümle (İngilizce)
> Henderson et al. [henderson2017deep] showed that deep RL results, including those of PPO, vary substantially with random seeds, hyperparameters, reward scaling and implementation, and recommended reporting results over multiple seeds with confidence intervals and significance tests; we follow this practice with disjoint tuning and evaluation seeds.
