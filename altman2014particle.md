---
bibkey: altman2014particle
baslik: Particle Swarm Optimization for Mobility Load Balancing SON in LTE Networks
okuma: tam-metin
rq: [2, 5]
oncelik: B
tarih: 2026-11-26
dogrulama: tam-metin okumasi
---

# altman2014particle: PSO ile yük dengeleme için HO margin denetleyicisi

> **Düzeltme (2026-12-03, tam metin ve Şekil 5 yeniden okundu):** Aşağıdaki "Baseline: yalnız planlama değeri" satırı eksikti. Makalede **PSO ile ayarlanmış statik çözüm** de var. Bu çözüm, yüzeyin planlama yükleriyle bir kez örneklenmesiyle elde ediliyor ve hücre çifti başına sabit bir HM tablosu veriyor. Dinamik kural ona karşı da gösteriliyor (Şekil 5). Şekilden (≈): kalibrasyon kazancı (planlama → statik) ve uyarlama kazancı (statik → dinamik) ikisi de ≈ %2 büyüklüğünde. Üstel yüzeyde b = 6 dB sabit, yalnız a1 ve a2 aranıyor. Senaryoya eklenecekler: 3 MHz (15 PRB), yeniden kullanım 3, sektörlü. Ayrıntı: rehberli okuma #56.

## Tek cümlede
Orange Labs; çok amaçlı PSO, HO margin'i (HM) doğrudan değil, **komşu iki hücrenin yüküne bağlı birkaç parametreli bir denetleyici yüzeyini** (HM = surf(L_i, L_j; p)) ayarlıyor. Bu yüzeyin zamanla örneklenmesi ("dinamik optimizasyon") sabit yüzeyden biraz daha iyi sonuç veriyor.

## Çıkarım
| Alan | Değer | Konum |
|---|---|---|
| Problem | Mobility load balancing (MLB) SON; HM(i, j) ayarı | Özet, Böl. I |
| Ortam | Yarı dinamik sistem düzeyi simülatör (1 s çözünürlüklü Monte Carlo anlıkları) | Böl. IV |
| Hücre ve UE | 45 eNB, yoğun kentsel, ISD 1.5–2 km; FTP, Poisson λ = 5 varış/s | Böl. IV, Tablo I |
| Kanal | Okumura-Hata, 128 + 37.6 log10(R km); log-normal gölgeleme σ = 6 dB; hızlı sönümleme kalite tablosunda örtük | Böl. IV, Tablo I |
| Hareketlilik | Kullanıcıların %40'ı hareketli, 30 km/h | Tablo I |
| HO kuralı | P_i − P_k ≥ HM(k, i) + Hys; Hys = 0 (eşik HM'ye katılmış); TTT yok | Denk. 3 |
| Aranan değişken | Denetleyici yüzeyinin parametreleri p: polinom (b0..b3, Denk. 9) ya da üstel (a1, a2, b; Denk. 10) | Böl. III-C |
| Algoritma | Çok amaçlı PSO; popülasyon 10, 30 iterasyon = **300 fitness değerlendirmesi**; her değerlendirme 2000 s simülasyon; φ = 4.14 | Böl. III-D, IV |
| Fitness | **İki amaç** (Pareto): ağ toplam throughput'u ve erişim olasılığı P_access; ağırlık yok, baskınlık ilişkisiyle (Denk. 12) | Böl. III-B, III-D |
| Kısıt | Yalnız parametre aralıkları (Denk. 5); başarısızlık kısıtı yok | Denk. 5 |
| Statik / dinamik | Statik: yükler sabit (HM0 = 6 dB ile tek koşunun ortalaması). Dinamik: HM her 5 s'de anlık yüklerle yüzeyden örnekleniyor | Böl. III-E, IV |
| Baseline | Planlama değeri HM0 = 6 dB (ayarsız) **ve PSO ile ayarlı statik çözüm** (aynı bütçe; düzeltme 2026-12-03) | Böl. III-E, IV, Şekil 5 |
| Sonuç | Dinamik > statik üstel > statik polinom (Pareto cepheleri, Şekil 5); planlamaya göre throughput ve P_access'te "birkaç yüzde" | Böl. IV, Şekil 5 |
| İstatistik | Tohum sayısı, güven aralığı, test yok | — |
| Metrik | HOF, RLF, ping-pong raporlanmıyor | — |

## Sınırlılıklar
- ~~Baseline ayarlanmamış tek değer~~ (düzeltildi 2026-12-03: PSO ile ayarlı statik çözüm de var). Asıl eksik: her aday tek benzetim, istatistik yok.
- Başarısızlık ölçütleri yok; fitness yalnız throughput ve erişim.
- Tek koşu (görünüşe göre); sonuç "birkaç yüzde" ve Şekil 5'ten okunuyor (≈ 1080 → 1130 kbit/s, P_access ≈ 0.93 → 0.94; şekilden, yaklaşık).

## Bize ilgisi
- **Danışmanın önerisine doğrudan örnek:** Fitness, aday başına simülasyonla hesaplanıyor; metasezgisel algoritma yalnız bu sayıyı görüyor. 300 değerlendirme × 2000 s, değerlendirme bütçesinin büyüklüğü için somut bir sayı.
- **Önemli (projeyi zorluyor):** Metasezgisel yalnız sabit ayar bulmak için değil, **uyarlanan bir kuralın parametrelerini** bulmak için de kullanılabiliyor (durum → parametre yüzeyi). Yani GA / GWO, PPO'ya rakip bir "politika arama" yöntemi olabilir: ör. TTT = f(hız) gibi birkaç parametreli bir kuralı GWO ile ayarlamak. PPO'nun katkısını iddia etmek için bu tür basit bir uyarlanan kuralın da baseline olması gerekebilir.
- Literatürdeki genel eksik burada da var: ayarlanmamış baseline, istatistik yok.

## Atıf için önerilen cümle (İngilizce)
> ~~…compared it only with the planning value~~ (düzeltildi). Güncel öneri rehberli okuma #56'da: "Altman et al. used multi-objective PSO to tune both a static, cell-pair handover-margin table and a load-adaptive rule with the same budget (300 simulated evaluations); the adaptive rule improved throughput and access probability by a few percent, without repeated runs or statistics."

## Snowballing adayları
- Ref. [13] "dynamic PSO" (Böl. III-E), Ref. [8–9] fuzzy Q-learning ile MLB (PSO ile RL'in aynı problemde karşılaştırılması için).
