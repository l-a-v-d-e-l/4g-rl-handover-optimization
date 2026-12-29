---
bibkey: singh2025drlcq
baslik: "DRLCQ: Deep Reinforcement Learning based Call Quality Enhancement in O-RAN"
okuma: tam-metin
rq: [1, 2, 3]
oncelik: A
tarih: 2026-12-03
dogrulama: tam-metin okumasi
---

# singh2025drlcq

## Tek cümlede
Samsung'un GLOBECOM 2025 bildirisi (5 sayfa, s. 4048–4052). Near-RT RIC'te çalışan bir DQN xApp'i, çağrı sessizliklerini azaltmak için CIO'yu her 100 ms'de bir artırıyor, azaltıyor ya da koruyor. Eğitim ns-3 izleriyle çevrimdışı yapılmış; xApp gerçek gNB'li bir O-RAN laboratuvarına entegre edilmiş. Bütün sayısal sonuçlar ns-3'ten ve ayarsız bir statik baseline'a karşı.

## Çıkarım
| Alan | Değer | Konum |
|---|---|---|
| Problem | VoNR/VoLTE çağrı sessizliği (> 400 ms RTP kaybı) ve MOS | Böl. I |
| Ortam | ns-3 (sonuçlar); "live O-RAN lab testbed" (yalnız entegrasyon, sayı yok) | Böl. III-A; II-H |
| Hücre ve UE sayısı, yerleşim | Verilmiyor ("realistic … cell layouts") | Böl. III-A |
| Kanal modeli | Verilmiyor (sönümleme, ölçüm hatası ve L3 filtre bilinmiyor) | Böl. III-A |
| Hareketlilik | Senaryolardan biri "yüksek hareketlilik", 120 km/h'ye kadar | Böl. III-A |
| State | 11 KPI (RTP kaybı, RTT, jitter, HO başarı oranı, ping-pong, HARQ hatası, PRB kullanımı, zamanlama gecikmesi, SINR, IP throughput, CQI); çağrı sessizliğiyle Pearson ilintisi \|ρ\| > 0.4 olanlar | Böl. II-B, Denk. 1 |
| Action | CIO artır / azalt / koru (\|A\| = 3); adım ve aralık verilmiyor; 100 ms'de bir | Böl. II-C, II-F |
| Reward | r = ΔMOS − α·ΔCallMutes; α grid search ile (1 MOS puanı ≡ %10 sessizlik azalması) | Böl. II-C |
| Öğrenici | DQN (öğrenme hızı 0.0005, γ 0.95, tampon 50k, yığın 64, hedef ağ 500 adımda bir, ε 1.0→0.1 10k adımda); senaryo başına 100k adım; hiperparametre taraması yapılmış | Tablo I; Böl. III-B |
| Baseline'lar | Statik [2] (alraih2022effectiveness); sezgisel [3] (Mbulwa ve ark. 2023) | Böl. I, III-C |
| **Sabit baseline ayarlanmış mı?** | **Hayır.** Değerler bile verilmiyor | Böl. III-C |
| **MSE ile karşılaştırma?** | Hayır | — |
| Metrikler | MOS (kendi doğrusal modelleri, katsayılar verilmiyor); sessizlik azalması (%); ping-pong azalması (%); "azalma"nın referansı tanımsız | Böl. II-G, III-C |
| Ana sonuç | MOS 3.95 ± 0.08 / 1.57 ± 0.10 / 2.13 ± 0.10 (yüksek hız; DRLCQ / statik / sezgisel). Sessizlik azalması %22.8 / %5.4 / %10.4 ve ping-pong azalması %21.4 / %6.2 / %9.1 (zamana göre değişen yük). Şekillerde beş senaryonun değerleri neredeyse aynı (≈) | Böl. III-C; Şekil 2–4 |
| İstatistik | "Multiple independent simulation runs"; sayı yok. Std hata çubukları var. "İstatistiksel olarak anlamlı" iddiası yalnız küçük std'ye dayanıyor | Böl. III-C, III-D |
| Kod / veri | Yok | — |

## Sınırlılıklar
- Laboratuvar bölümünde sayı yok; özet ve sonuç bölümü laboratuvarda gösterilmiş gibi yazıyor (Böl. I katkılar, IV).
- "Ortalama ≈ %85 MOS iyileşmesi" (Böl. III-C-1), şekildeki ≈ 3.9 / ≈ 1.5 oranıyla (≈ +%150) uyuşmuyor; özette "up to 85%".
- Lemma 1 (Böl. II-D), tablo tabanlı Q-learning'in yakınsama sonucunu fonksiyon yaklaşımlı DQN'e uyguluyor.
- α ve γ harfleri iki farklı anlamda kullanılıyor (ödül / MOS modeli; indirim / gecikme katsayısı).

## Bize ilgisi
- **RQ3 (platform):** Gerçek yığına en yakın RL + HO parametresi örneği. Ama gerçek yığında nicel değerlendirme yok. Boşluk ifadesi "gerçek yığında nicel sonuçlu, A3 offset + TTT" diye dar yazılmalı.
- **RQ2 (baseline):** Ayarsız ve tanımsız statik baseline; ayar emeği asimetrik. Örüntüye bir örnek daha.
- **Parametre ilişkisi:** CIO (Ocn), A3 giriş koşulunda a3-Offset ile aynı eşitsizlikte (TS 36.331 §5.5.4.4). Hücre çifti başına bir A3 eşik kaydırması; TTT'ye dokunmuyor.
- Rehberli okuma: `sentez/rehberli_okuma_birebir.md` #55.

## Atıf için önerilen cümle (İngilizce)
> Singh et al. [DRLCQ] tune the CIO with a DQN xApp and integrate it into an O-RAN lab testbed, but report quantitative results only from ns-3 simulation and against an untuned static configuration.

## Snowballing adayları
- Mbulwa ve ark., "Self-optimization of handover control parameters for 5G wireless networks and beyond", IEEE Access, 2023 (sezgisel baseline [3]). Metasezgisel aramasında (2026-11-26) analitik yöntem diye elenen mbulwa2023 ile aynı eser olup olmadığı kontrol edilmeli.
- Hoffmann ve ark., "Open RAN xApps design and evaluation: Lessons learnt and identified challenges", IEEE JSAC, 2023 ([7]; xApp değerlendirme dersleri, platform tartışması için).
