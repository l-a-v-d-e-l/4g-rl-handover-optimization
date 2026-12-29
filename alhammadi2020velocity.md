---
bibkey: alhammadi2020velocity
baslik: "Velocity-Aware Handover Self-Optimization Management for Next Generation Networks"
okuma: tam-metin
rq: [2, 3]
oncelik: A
tarih: 2026-10-20
dogrulama: tam-metin okumasi
---

# alhammadi2020velocity

## Tek cümlede
UE hızına (düşük/orta/yüksek, eşik 70-90 km/h) ve RSRP farkına göre HOM ve TTT'yi kural tabanlı adımlarla (±1 dB, ±50 ms) uyarlayan hız farkındalıklı SON algoritması; 4G makro + 5G 28 GHz küçük hücre HetNet MATLAB simülasyonunda 40-160 km/h'de altı sabit set ve üç uyarlamalı yönteme karşı (Applied Sciences 2020).

## Bize ilgisi
RQ2 için 'hız-bağımlı klasik uyarlama' baseline'ının tipik örneği (RL değil). Önemli: altı sabit (HOM, TTT) seti değerlendirilmiş (Tablo 4; Set2 = 10 dB/2560 ms en düşük HOP ve PP, Şekil 3-5), ama önerilen algoritma bu en iyi sabit setle doğrudan karşılaştırılmıyor — yalnız diğer uyarlamalı algoritmalarla (Dynamic, Ray, Nie) kıyaslanıyor (Şekil 6-8). Yani 'ayarlı sabit vs uyarlama' sorusu açık kalıyor. '%70'ten fazla iyileşme' iddiası tüm metrikler için genel; RLF şekli log eksende, değerler yalnız şekilden okunabiliyor. Zaaflar: simülasyon süresi zaman ekseninde ~14 s (Şekil 4) — çok kısa; tohum/GA yok; LOS varsayımı ama 8 dB gölgeleme; Nie et al. girişte 'yalnız TTT', sonuçta 'yalnız HOM' ayarlıyor deniyor (çelişki); [DÜZELTME 2026-10-24: 'Tablo 3 değerleri karışık' ifadesi yanlıştı; Tablo 3 düzgün, karışıklık metin çıkarımından kaynaklanmıştı.] Hızlı sönümleme ve L3 filtre yok; ölçüm periyodu 50 ms. kumar2025 bu çalışmayı '>%70' ile alıntılıyor. EK (kontrol 2026-10-24, Şekil 5-8 görüntüden, ≈): Sabit setler için yalnız HOP ve HOPP raporlanıyor, RLF yok. Şekil 5'te Set2 HOPP ≈0.002-0.006; Şekil 7'de önerinin HOPP'u ≈0 (40-80 km/h) ve ≈0.002 (120-160 km/h) — yani ping-pong'da öneri en iyi sabit setle aşağı yukarı aynı düzeyde; Set2'nin RLF bedeli bilinmiyor. Şekil 8 (log eksen): Dynamic ≈0.23-0.37, Ray ≈0.10-0.17, Nie ≈0.38-0.8, öneri ≈0.016 (80/120 km/h), ≈0.057 (160 km/h), 40 km/h'de çubuk eksenin (0.01) altında. Şekil 6: önerinin HOP'u ≈2.5e-4 ile 2e-3, rakipler ≈5e-3 ile 3e-2. Rakiplerin RLF'si (%40-80'e kadar) olağandışı yüksek; 'Dynamic' algoritmanın kaynağı ve tanımı verilmiyor; rakiplerin nasıl ayarlandığı yazılmıyor. RLF artışı 'Doppler etkisi'ne bağlanıyor ama modelde hızlı sönümleme yok. Tablo 2 okuduğum kadarıyla: hız > Vr iken üç koşulda da HOM ve TTT azaltılıyor; adımlar birikirse 120/160 km/h'de parametreler alt sınıra (Set6 benzeri, en yüksek PP) inmeli — bu, önerinin bu hızlarda en düşük PP'yi vermesiyle çelişkili görünüyor (tahmin; adımın ne sıklıkla uygulandığı tam açık değil). Nie aslında hem TTT (MSE) hem HM ayarlıyor; bu makale Nie'yi girişte 'yalnız TTT', sonuçta 'yalnız HOM' diye anlatıyor.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | HO parametre (HOM+TTT) hız-bağımlı kural tabanlı uyarlama |
| platform | MATLAB özel sistem simülasyonu |
| gercek_yigin | hayir |
| kontrol_edilen | HOM 0-10 dB (1 dB adım), TTT 0-5120 ms (50 ms adım); başlangıç 2 dB/100 ms |
| ogrenici | yok (kural tablosu, Tablo 2) |
| hucre_ue | 61 makro (2.1 GHz) + 183 küçük hücre (28 GHz), BS başına 100/200 UE, 8x8 km |
| hiz | 40, 80, 120, 160 km/h (senaryo başına tek hız) |
| hizli_sonumleme | hayir (gölgeleme sigma 8/10 dB, LOS) |
| olcum_gurultusu_l3 | hayir (RSRP ölçümü 50 ms) |
| baseline_listesi | 6 sabit (HOM,TTT) seti; Dynamic, Ray et al., Nie et al. (MSE/EMSE) |
| sabit_baseline_ayarli | sabit setler ayrı raporlanmış ama önerilenle doğrudan kıyaslanmamış |
| mse_karsilastirma | evet (Nie et al.) |
| adaptif_klasik_baseline | evet |
| kazanc_ozeti | Uyarlamalı rakiplere göre HOP, HOPP, RLF'de '>%70' iyileşme (Şekil 6-8); sabit setler arasında Set2 (10 dB/2560 ms) en düşük HOP/PP |
| tohum_ga | belirtilmiyor; GA yok |
| kod_acik | hayir |
| rq | RQ2,RQ3 |

