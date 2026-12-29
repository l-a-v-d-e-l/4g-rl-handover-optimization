---
bibkey: busacca2026low
baslik: "A Low-Complexity O-RAN xApp Based on Multi-Armed Bandit to Optimize Traffic Steering Decisions"
okuma: tam-metin
rq: [4, 5]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# busacca2026low

## Tek cümlede
ns-O-RAN'ı (ns-3 EN-DC + gerçek near-RT RIC) çok ajanlı hale getirip her UE için bir epsilon-greedy çok kollu haydut ajanıyla hedef NR hücresini seçen hafif trafik yönlendirme xApp'ini, lacava2024'teki DRL (RIC RL/REM) baseline'ına karşı 14 ve 49 UE senaryolarında değerlendiren çalışma (IEEE INFOCOM 2026).

## Bize ilgisi
RQ5 için doğrudan kanıt: basit, ön eğitimsiz MAB ajanı aynı problemde DRL'i (offline REM) geçiyor — throughput +%11 (14 UE), +%23 (49 UE), yakınsama ~10× hızlı (Böl. IV-B, Şekil 2-4); DRL büyük senaryoda plato yapıp geriliyor. kalntis2026 ve colin2018 ile birlikte 'HO kontrolünde derin RL şart değil; haydut/çevrimiçi öğrenme yeterli ve daha verimli' çizgisini destekliyor — PPO seçimimizin gerekçelendirilmesi gereken bir nokta. Sınırlılık: doğrudan HO kararı (A3 parametresi değil); 3GPP sabit A3/SON baseline'ı bu çalışmada yok (yalnız DRL'e karşı); ping-pong/RLF raporlanmıyor, HO maliyeti ödülde üstel ceza olarak; tohum/GA belirtilmiyor; hız 2-4 m/s.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | doğrudan HO kararı / trafik yönlendirme (UE başına hedef PSCell) |
| platform | ns-O-RAN (ns-3 EN-DC mmWave + O-RAN near-RT RIC, E2SM-KPM/RC), çok ajanlı uyarlama |
| gercek_yigin | kısmen (gerçek RIC yazılımı; RAN simülasyon) |
| kontrol_edilen | UE başına hedef NR hücre (kol); 100 ms raporlama |
| ogrenici | UE başına epsilon-greedy çok oyunculu MAB |
| hucre_ue | çoklu eNB/gNB EN-DC; 14 ve 49 UE |
| hiz | 2-4 m/s rastgele yürüyüş |
| hizli_sonumleme | ns-3 3GPP stokastik kanal |
| olcum_gurultusu_l3 | E2SM-RC L3 ölçüm raporları |
| baseline_listesi | RIC RL (lacava2024; offline REM-DQN) |
| sabit_baseline_ayarli | hayir (klasik baseline yok) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | DRL'e göre throughput +%11 (14 UE), +%23 (49 UE); ~10× hızlı yakınsama (<10 bölüm, 14 UE) (Şekil 2-4); ancak RIC RL ödülü 90. bölümde hâlâ artıyor (yakınsamamış), ortalamanın hangi bölümleri kapsadığı belirsiz; 49 UE'de MAB da ~25-30 bölümde yükseliyor; RIC RL throughput'u 57-88. bölümde tam sabit (~3.3 Mbps, anormal) — şekiller 200 dpi'da incelendi |
| tohum_ga | belirtilmiyor |
| kod_acik | hayir |
| rq | RQ4,RQ5 |

