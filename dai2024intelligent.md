---
bibkey: dai2024intelligent
baslik: "Intelligent Handover Management Enabled by O-RAN and Deep Reinforcement Learning"
okuma: tam-metin
rq: [4]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# dai2024intelligent

## Tek cümlede
Kullanıcı ve hücre KPI'larından oluşan dizisel durumu çift yönlü rezervuar hesaplama (Echo State Network) ile işleyen PPO ajanıyla UE başına doğrudan hedef hücre seçen, O-RAN xApp'i olarak tasarlanan ama ns-3'te (5 BS, 32-40 UE) değerlendirilen kısa konferans makalesi (IEEE VTC2024-Fall).

## Bize ilgisi
PPO kullanan HO işi olarak RQ5 için listeye girer; ancak doğrudan HO kararı (A3 parametresi değil) ve throughput odaklı. Kritik eksik: hiçbir 3GPP A3/kural tabanlı baseline yok — yalnız iki DRL baseline (DQN [11], DQN+ESN) ile karşılaştırılıyor (Böl. IV-B); dolayısıyla 'RL'in klasik HO'ya üstünlüğü' hakkında kanıt sunmuyor. Toplam throughput +%52.4 (DQN'e göre), +%54.1 (DEQN'e göre) (Şekil 3); ping-pong, RLF, HO sayısı raporlanmıyor. O-RAN uyumu iddiası tasarım düzeyinde; gerçek RIC/E2 kullanılmamış. İç tutarsızlık: sızıntı oranı Tablo I'de 0.7, metinde 0.4; ödül denkleminde alpha2 iki kez. Eğitim ve test farklı tohumlarla (olumlu), ama tek koşu sonuçları, GA yok. Hız 2-5 m/s, UMi-StreetCanyon. EK (kontrol 2026-10-25): (1) Ödül (Denk. 10) düzeylerin değil adımdan adıma DEĞİŞİMİN log farkı (log B_t − log B_{t−1}, log SE_t − log SE_{t−1}) + RSRQ eşik terimi; indirimsiz toplamda ilk iki terim teleskoplanıp log B_T − log B_0'a iner (kendi çıkarımım; γ < 1'de tam değil). Yani ajan ortalama throughput'u değil, değişimi ödüllendiren bir sinyal alıyor. (2) HO sayısı açıkça kısıtlanmıyor; yazarlar 'HO sıklığı throughput'u dolaylı etkiler' diyor (Böl. II). (3) 5 BS, 1000 m yarıçaplı çemberin ÜZERİNDE, kullanıcılar çemberin içinde — alışılmadık bir yerleşim; Senaryo 1'de 32 kullanıcının 9'u (önerilende) RSRQ > −20 dB koşulunu sağlamıyor. (4) Throughput farkları kısmen hücrelere düşen kullanıcı sayısından: DEQN 5. hücreye, DQN 2. hücreye az UE atıyor (Şekil 6) — yük dağılımı farkı. (5) Senaryo 2 (40 UE, farklı trafik karışımı): RSRQ koşulunu sağlayan kullanıcı 31 / 28 / 22 (öneri / DEQN / DQN). (6) α3 tanımlanıyor ama denklemde α2 iki kez kullanılıyor (doğrulandı). Sızıntı oranı Tablo I'de 0.7, metinde 0.4 (doğrulandı).

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | doğrudan HO kararı (UE başına hedef hücre) |
| platform | ns-3 (5G NR, NGMN trafik eklentisi); O-RAN xApp tasarımı |
| gercek_yigin | hayir |
| kontrol_edilen | UE başına hedef hücre (N=5 eylem), 500 ms kontrol aralığı |
| ogrenici | PPO + çift yönlü Echo State Network (rezervuar hesaplama) |
| hucre_ue | 5 BS (1000 m yarıçaplı çember üzerinde), 32 UE (test 2: 40 UE) |
| hiz | 2-5 m/s rastgele yürüyüş |
| hizli_sonumleme | 3GPP UMi-StreetCanyon kanal (ns-3) |
| olcum_gurultusu_l3 | belirtilmiyor |
| baseline_listesi | DQN (MLP) [11], DEQN (DQN + ESN) |
| sabit_baseline_ayarli | hayir (klasik baseline yok) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | Toplam ort. hücre throughput'u DQN'e göre +%52.4, DEQN'e göre +%54.1; RSRQ>-20 dB kullanıcı sayısı 23 vs 19 (Şekil 3-4) |
| tohum_ga | eğitim/test farklı tohum; GA yok |
| kod_acik | hayir |
| rq | RQ1,RQ5 |

