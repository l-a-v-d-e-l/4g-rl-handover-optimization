---
bibkey: benzaghta2026data
baslik: "Data-Driven Cellular Mobility Management Via Bayesian Optimization and Reinforcement Learning"
okuma: tam-metin
rq: [2, 3, 5]
oncelik: A
tarih: 2026-10-20
dogrulama: tam-metin okumasi
---

# benzaghta2026data

## Tek cümlede
Aynı Londra ray-tracing senaryosunda (30 hücre) A3/TTT'yi hücre başına HD-BO (TuRBO) ile ayarlamayı ve parametresiz, doğrudan HO kararı veren PPO'yu karşılaştırıyor; ikisi benzer ping-pong/RLF sağlıyor (yazarlar "comparable" diyor; ping-pong 3 km/h'de PPO %35, HD-BO %32; 30 km/h'de %5'e karşı %7; 60 km/h'de PPO ≈ %0; Böl. IV-C, Şekil 9) ama PPO daha fazla iterasyon istiyor (metin '10–250×'; Tablo III'te gerçek aralık ~2–233×, RLF öncelikli ağırlıkta 2–6×); hızlar arası ve yer→hava aktarım öğrenmesini inceliyor.

## Bize ilgisi
RQ3 ve RQ5 için en değerli eserlerden biri. (1) Hız adaptasyonunun headroom'u ölçülmüş (Şekil 5): 60 km/h'de PP — hücre başına hıza özel %9, hücre başına ortak (tüm hızlar) %14, tek global ayar (tüm hızlar ve hücreler) %48; 3 km/h: %32 / %36 / %43. Yani hücre başına ayar varken hıza göre adaptasyonun kazancı küçük (4–5 puan), tek global ayarda büyük. Testbed tasarımı için: tek global ayar ve dalgalanmayan bir kanalla hız uyarlamasının değeri test edilemeyebilir; hücre çeşitliliği ve kanal dalgalanması gereksinim (A17). (2) PPO ≈ BO performans, ama 30 km/h'de 14.000'e karşı 60 iterasyon (Tablo III) → 'RL gerekli mi?' sorusunda parametre ayarı için BO'nun yeterli olduğuna güçlü kanıt; PPO durumunda sokak ve BS kimliği gibi ayrıcalıklı bilgiler var. (3) Yaya hızında yüksek TTT gerekiyor (aktarım öğrenmesi 3 km/h'de başarısız, §III-E) → dalgalı kanalda TTT'nin işlevi var. (4) Metin-şekil çelişkisi: metin 'PPO tüm hızlarda daha düşük RLF' diyor, Şekil 9'da 3 km/h'de PPO RLF ~%5,2 > set-1 ~%4,6 > HD-BO ~%2,5. (5) Şekil 5 göstergesinde etiket tutarsızlığı (siyah çubuk 'tek-eşik, tek hız' ama değerler hücre başına). Tohum/GA yok.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | HO parametre optimizasyonu (BO) + doğrudan HO kararı (DRL) |
| platform | Sionna RT ray-tracing + sistem seviyesi simülasyon (gerçek Londra yerleşimi, 30 hücre); UAV koridorları |
| gercek_yigin | hayır |
| kontrol_edilen | BO: hücre başına A3 [−1,3] dB, TTT [40,480] ms; PPO: kal/HO ikili aksiyon |
| ogrenici | TuRBO (HD-BO); PPO (aktör 256-128-256, γ=0.95) |
| hucre_ue | 30 hücre; 5 cadde + hava koridorları |
| hiz | 3, 30, 60 km/h; ayrı ve karışık (portföy) |
| hizli_sonumleme | ray-tracing çok yollu (statik); zamansal süreç belirsiz |
| olcum_gurultusu_l3 | L1 (40 ms×5) + L3 IIR 200 ms tanımlı |
| baseline_listesi | 3GPP set-1, set-5; tek-eşik HD-BO; HD-BO vs PPO |
| sabit_baseline_ayarli | 3GPP setleri hayır; tek-eşik HD-BO ağ geneli ayarlı sabit |
| mse_karsilastirma | hayır |
| adaptif_klasik_baseline | hayır |
| kazanc_ozeti | PP set-1'e göre: tek-eşik %20–57, hücre başına %35–73 azalma; hız adaptasyonu headroom'u hücre başına 4–5 puan, global ayarda 11–39 puan (Şekil 5); PPO ≈ HD-BO, ~2–233× daha çok iterasyon (Tablo III; metin '10–250×'); Şekil 5'te etiket hatası, 30 km/h anomalisi ve w tutarsızlığı — hız headroom sayıları temkinli |
| tohum_ga | yok |
| kod_acik | yalnızca açık TuRBO deposu |
| rq | 2;3;5 |

