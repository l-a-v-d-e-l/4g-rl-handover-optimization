---
bibkey: barker2025real
baslik: "REAL: Reinforcement Learning-Enabled xApps for Experimental Closed-Loop Optimization in O-RAN with OSC RIC and srsRAN"
okuma: tam-metin
rq: [4]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# barker2025real

## Tek cümlede
OSC near-RT RIC + srsRAN 5G + Open5GS + GNU Radio/ZMQ kanal emülasyonundan oluşan tek-gNB testbed'inde PPO ile dilim düzeyinde PRB ayırma yapan bir xApp; metin PPO'nun tüm dilimlerde DQN ve dört kural tabanlı ayırmadan üstün olduğunu söylüyor, ancak kendi Şekil 2b'si eMBB'de 3GPP-PF'nin daha iyi olduğunu gösteriyor.

## Bize ilgisi
Yenilik iddiamızı ÇÜRÜTMÜYOR: handover yok, kontrol edilen şey PRB/dilim (§III–IV). Platform olarak en yakın iş (srsRAN + ZMQ + GNU Radio kanal + PPO, çevrimiçi eğitim); Related Work'te 'srsRAN+RL kapalı döngü, HO dışı' örneği. ZMQ ölçek sınırı (>3 eşzamanlı UE'de doyma, §IV-B, §V-B) tek-UE tercihimizi destekleyen bağımsız gözlem. RQ2/RQ5 için güçlü örnek: sonuçlar yalnızca CDF ile, sayı/tohum/GA yok ve metindeki 'PPO tüm dilimlerde üstün' iddiası Şekil 2b ile çelişiyor (eMBB'de 3GPP-PF eğrisi sağda; PPO/DQN örneklerin ~%40'ında hedefin altında, 3GPP-PF ~%10; tek kodlayıcı şekli 300 dpi inceledi).

## Tam metin analizi (2026-10-21)
| Alan | Değer |
|---|---|
| problem_turu | RAN dilimleme / PRB ayırma (HO değil) |
| platform | testbed: OSC RIC + srsRAN 5G SA + Open5GS + GNU Radio (ZMQ), tek PC |
| gercek_yigin | evet (srsRAN gNB/UE, E2 RC) |
| kontrol_edilen | dilim başına DL PRB kotası (E2 RC) |
| ogrenici | PPO (çevrimiçi, ön-eğitimli); DQN karşılaştırma |
| hucre_ue | 1 gNB, 12 UE (aynı anda 3 aktif) |
| hiz | 40 km/h (URLLC, 2 eMBB) ve sabit |
| hizli_sonumleme | hayır (sabit tek-dallı kompleks kazanç + Doppler faz) |
| olcum_gurultusu_l3 | AWGN (kanal gürültüsü); ölçüm hatası/L3 yok |
| baseline_listesi | DQN, eşit, orantılı, ön-ayırmalı orantılı, 3GPP-PF |
| sabit_baseline_ayarli | uygulanamaz (kural tabanlı ayırma) |
| mse_karsilastirma | uygulanamaz |
| adaptif_klasik_baseline | evet (orantılı ayırmalar, PF) |
| kazanc_ozeti | metin: PPO tüm dilimlerde üstün (nitel); Şekil 2 (300 dpi yeniden okundu): 2a URLLC gecikmesinde 3GPP-PF en iyi; 2b eMBB'de hedef altı oranı PPO ~%42, DQN ~%40, Equal ~%32, Prop/Pre-Alloc ~%22, 3GPP-PF ~%8 (PPO/DQN en kötü iki); 2c mMTC'de PPO iki eksen yorumunda da en iyi değil → iddia-kanıt çelişkisi üç dilimde |
| tohum_ga | yok |
| kod_acik | açık kaynak vurgusu var, kendi kod bağlantısı yok |
| rq | 4;2 |

