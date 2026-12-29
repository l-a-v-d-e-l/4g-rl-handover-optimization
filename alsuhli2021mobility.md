---
bibkey: alsuhli2021mobility
baslik: "Mobility Load Management in Cellular Networks: A DRL Approach (Alsuhli ve ark.)"
okuma: tam-metin
rq: [1, 3]
oncelik: A
tarih: 2026-10-20
dogrulama: tam-metin okumasi
---

# alsuhli2021mobility

## Tek cümlede
LTE'de yük dengeleme için hücre çifti CIO'larını KPI tabanlı durumla (RBU, hücre throughput'u, kullanıcı sayısı, düşük MCS oranı) DDQN (ayrık) ve DDPG/TD3/SAC (sürekli, [-6, 6] dB) ile ayarlayan; ns-3 LTE + SUMO (Kahire, 6 eNB) üzerinde CIO=0 baseline'ına karşı değerlendiren çalışma (IEEE TMC 2021/22 sürümü; CCNC 2020'nin genişletilmişi).

## Bize ilgisi
Platform ve yöntem rigoru açısından iyi referans: ns-3 tam LTE yığını, 10 bağımsız koşu ve %95 GA (Böl. 8), simülatör kodu paylaşılmış [12]. Ancak problem yük dengeleme (MLB/CIO), A3 HO sağlamlığı değil; ping-pong ve RLF ölçülmüyor, A3 Hys=3 dB / TTT=40 ms sabit (Tablo 1). Baseline: tüm CIO=0 (ayarsız). Kritik gözlem: sentetik senaryoda bilinen en iyi politika sabit CIO [6, -6] (dipnot 16) ve DDQN bu sabite yakınsıyor — yani öğrenilen politika aslında doğru seçilmiş bir sabit ayar; 'RL'in kazancı = kalibrasyon' örüntüsünün açık bir örneği (headroom sorusu için örnek). Gerçekçi senaryoda TD3 thr +%13.3, SAC +%10.6, DDPG +%7.1 (Böl. 8.2), engellenmeyen kullanıcı +%7.5; en iyi sabit CIO vektörü aranmamış. Hızlar düşük (yaya 0-3 m/s, SUMO araçları); sönümleme belirtilmiyor. EK (kontrol 2026-10-24): Özette 'ihmal edilebilir kanal kalitesi düşüşü' deniyor; sentetik senaryoda ortalama CQI %15.4 düşüyor (Böl. 8.1.3, Şekil 7) — ihmal edilebilir değil; throughput artışı daha fazla PRB'den geliyor. Sentetik senaryo optimum politika öngörülebilir olacak biçimde kurulmuş (Böl. 7.2: üç hücre bir doğru üzerinde, kullanıcılar orta hücrede); bu, ajanın doğru çalıştığını sınamak için iyi bir tasarım ama 'RL kazancı'nın sabit bir ayardan geldiğini de açıkça gösteriyor. Eğitim maliyeti: 200 bölümlük bir ajan ≈21 saat, neredeyse tamamı ns-3 süresi (dipnot 15). Baseline (CIO=0) karşısında engellenmiş kullanıcı oranı sentetikte %84.5 — yani baseline çok kötü durumda başlatılmış. Yayın: IEEE TMC (DOI 10.1109/tmc.2021.3107458).

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | yük dengeleme (CIO) — MLB |
| platform | ns-3 LTE (tam yığın) + SUMO |
| gercek_yigin | hayir (simülasyon; gerçek site konumları) |
| kontrol_edilen | hücre çifti göreli CIO: ayrık {-6,-3,0,3,6} dB veya sürekli [-6,6] dB |
| ogrenici | DQN/DDQN (deneyim tekrarı, normalizasyon), DDPG, TD3, SAC |
| hucre_ue | sentetik 3 hücre 41 UE; gerçekçi 6 eNB 40 UE (900x1800 m) |
| hiz | yaya 3 m/s (sentetik), 0-3 m/s yaya + SUMO araç (gerçekçi) |
| hizli_sonumleme | belirtilmiyor (COST-Hata yol kaybı) |
| olcum_gurultusu_l3 | belirtilmiyor |
| baseline_listesi | tüm CIO=0; sentetikte bilinen optimum sabit CIO [6,-6]; durum uzayı karşılaştırması (DRL-MLB [16]) |
| sabit_baseline_ayarli | hayir (gerçekçi); sentetikte optimum sabit referans var |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | Gerçekçi: thr TD3 +%13.3, SAC +%10.6, DDPG +%7.1 (CIO=0'a göre), engellenmeyen kullanıcı +%7.5-8; sentetik: DDQN optimum 16.63 Mb/s'ye ulaşıyor, thr %57'ye kadar |
| tohum_ga | 10 bağımsız koşu, %95 GA |
| kod_acik | evet (simülatörler [12]) |
| rq | RQ1,RQ3 |

