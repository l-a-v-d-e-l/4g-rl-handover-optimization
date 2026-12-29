---
bibkey: alizadeh2025offline
baslik: "Offline Reinforcement Learning for Mobility Robustness Optimization"
okuma: tam-metin
rq: [1, 5]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# alizadeh2025offline

## Tek cümlede
Ericsson Research'ün kural tabanlı MRO'nun hücre çifti CIO ayarını (±1 dB adım, -8..+8 dB) aynı amaçla, çevrimdışı toplanan yörüngelerden Decision Transformer ve Conservative Q-Learning ile öğrendiği; tescilli L2/L3 olay tabanlı NR simülatöründe (7 site/21 hücre, 3.5 GHz) kural tabanlı MRO ile karşılaştırdığı çalışma (arXiv 2506.22793v1, 2025).

## Bize ilgisi
Projemiz için en önemli 'dürüst baseline' örneklerinden: baseline endüstride kullanılan kural tabanlı MRO (erken/geç sorunlar dengesine göre CIO ±1) — yani ayarlı uyarlamalı klasik yöntem. Sonuç: RL kazancı küçük — eğitim kümesinde ortalama +%1.2 (DT) / +%0.2 (CQL-fltr29), belirli yük/hız senaryolarında +%4.1..+%6, görülmemiş senaryolarda +%4..+%7, DT bir durumda -%1 (Tablo III, V). Kritik gözlem: yük 0.7'de DT'nin yakınsadığı CIO -3/-2 dB, MRO'nunki -2 veya {-3,-2} — fiilen aynı çalışma noktası (0.4/50'de DT -4, MRO -3; Tablo III); erken ve geç sorun eğrileri CIO ≈ -3 dB'de kesişiyor (Şekil 2 orta) ve küresel offset +3 dB ile toplam 0 dB — yani 'doğru kalibre edilmiş tek bir offset' (örüntü: kazancın çoğu kalibrasyonda, uyarlamadan kalan pay birkaç yüzde; erken aşamadaki ön deneyimiz bununla çelişmiyor ama kanıt sayılmaz). Ek: CQL ham veriyle kötü (-%10.3), hiç hata görülmediği için yanıltıcı biçimde yüksek ödüllü yörüngeler (yazarlara göre 300 s simülasyonun kısalığından) elle ayıklanınca iyileşiyor; CIO işaret kuralı: Denk. 1'de CIO eşik tarafında (3GPP'nin tersi); TTT 160 ms sabit; 2 eğitim + 2 doğrulama tohumu, GA yok, std veriliyor. RL'in asıl avantajı olarak 'aynı veriyle farklı ödüller' esnekliği öne sürülüyor (CIO cezalı ödülle +%5.3'e kadar).

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | MRO: hücre çifti CIO ayarı (HO sağlamlığı) |
| platform | Ericsson tescilli olay tabanlı L2/L3 NR simülatörü |
| gercek_yigin | hayir |
| kontrol_edilen | tek hücre çifti grubu için CIO, eylem {-1,0,+1} dB, aralık -8..+8 dB; A3 offset 3 dB, Hys 1 dB, TTT 160 ms sabit |
| ogrenici | çevrimdışı RL: Decision Transformer (K=4), Conservative Q-Learning (d3rlpy) |
| hucre_ue | 7 site x 3 = 21 hücre; yük 1'de ~600 UE '3 hücreden hizmet alıyor' (Böl. IV); yarısı iç mekan durağan; koşu 300 s |
| hiz | eğitim 4/50/120 km/h, doğrulama 25/85 km/h |
| hizli_sonumleme | belirtilmiyor (tescilli simülatör) |
| olcum_gurultusu_l3 | belirtilmiyor |
| baseline_listesi | kural tabanlı MRO (endüstri tipi), RND/UP/DOWN veri toplama politikaları |
| sabit_baseline_ayarli | evet (kural tabanlı MRO dengeli çalışma noktasına yakınsıyor) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | evet (kural tabanlı MRO) |
| kazanc_ozeti | Eğitim kümesinde DT +%1.2, CQL-fltr29 +%0.2; belirli senaryolarda +%4.1..+%6; görülmemiş hız/yükte +%4..+%7, DT bir durumda -%1; yakınsanan CIO MRO ile neredeyse aynı (Tablo III-V, Şekil 4) |
| tohum_ga | eğitim tohumu 1-2, doğrulama 3-4; std var, GA yok |
| kod_acik | hayir (açık kütüphaneler kullanılmış) |
| rq | RQ1,RQ2,RQ5 |

