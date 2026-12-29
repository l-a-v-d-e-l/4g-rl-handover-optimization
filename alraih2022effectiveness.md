---
bibkey: alraih2022effectiveness
baslik: "Effectiveness of Handover Control Parameters on Handover Performance in 5G and beyond Mobile Networks"
okuma: tam-metin
rq: [3]
oncelik: A
tarih: 2026-10-20
dogrulama: tam-metin okumasi
---

# alraih2022effectiveness

## Tek cümlede
28 GHz mmWave B5G ağında (61 gNB, 200 m, 3GPP UMi) altı sabit HOM/TTT ayarının (0/0'dan 8 dB/4800 ms'ye) 20-200 km/h hızlarda RSRP, ping-pong, RLF, HO kesinti süresi, HO olasılığı ve HO hatası üzerindeki etkisini MATLAB'da tarayan parametre duyarlılık çalışması (Wireless Commun. Mobile Comput. 2022).

## Bize ilgisi
Sabit HOM/TTT ödünleşiminin net bir tablosu (Tablo 3): HCP1 (0 dB, 0 ms) RLF en düşük (%4.8) ama ping-pong %74.8; HCP6 (8 dB, 4800 ms) ping-pong %0 ama RLF %64; orta ayarlar (HCP3-5, 2-8 dB / 320 ms) PP ~%4, RLF ~%22-24. Yazarlar ping-pong'u TTT'nin HOM'dan daha çok etkilediğini söylüyor (Böl. 4.2; HCP3-5 aynı TTT, farklı HOM, benzer PP). Bizim için: kanal modelinde (Tablo 1) yalnız UMi yol kaybı yazıyor; gölgeleme ve hızlı sönümleme belirtilmemiş (DÜZELTME 2026-10-24: 'modellenmiyor' kesin değil, 'belirtilmemiş'; dalgalanmanın kaynağı açıklanmıyor). Buna rağmen TTT=0'da ping-pong %74.8 — mmWave + yüksek hızda TTT=0'ın ping-pong'u patlattığını gösteriyor — en iyi TTT'nin senaryoya (hız, bant, sönümleme) bağlı olduğunun örneği; testbed sonuçları senaryoyla sınırlandırılmalı. Zaaflar: 30 s simülasyon, 20 ölçülen UE, tohum/GA yok; HIT bölümünde metin ters ('HCP1 büyük değerler', 'HCP6 sıfır değerler' — tablo ile çelişiyor, Böl. 4.4); 'genel sonuç %54.94' karma bir ağırlıklandırma; uyarlama/öğrenme yok. EK (kontrol 2026-10-24): Tablo 4'teki bileşik 'overall outcome' HCP6'yı %78.91 ile en iyi gösteriyor, oysa HCP6'da RLF %64 ve HO neredeyse hiç yok (HOP %0.05) — bileşik puan yanıltıcı. HCP6'da HO yokken RLF %64 olması, RLF tanımının (Böl. 3.2.3: HO komutunun çözülememesi) simülatörde gerçekte nasıl sayıldığını belirsiz kılıyor. Metinde başka ters ifadeler de var: Böl. 4.5'te HCP1/HCP6 TTT değerleri ters, 'TTT = 480 seconds' yazım hatası; Böl. 4.2'de HCP3-5 için 'below 70%' tabloyla (%3.8-4.5) uyuşmuyor. HOM/TTT ızgarası tam faktöriyel değil; 'TTT, HOM'dan etkili' sonucu yalnız HOM=8 dB'de TTT ve TTT=320 ms'de HOM değişimine dayanıyor.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | HO parametre duyarlılık analizi (statik tarama) |
| platform | MATLAB R2020b özel sistem simülatörü |
| gercek_yigin | hayir |
| kontrol_edilen | 6 sabit (HOM, TTT): (0,0), (8,60), (2,320), (5,320), (8,320), (8,4800) |
| ogrenici | yok |
| hucre_ue | 61 gNB x 3 sektör, r=200 m, 20 ölçülen UE + 200 trafik UE/hücre |
| hiz | 20, 40, 80, 120, 160, 200 km/h |
| hizli_sonumleme | belirtilmemiş (Tablo 1'de yalnız 3GPP UMi yol kaybı; gölgeleme de yazılmamış) |
| olcum_gurultusu_l3 | hayir |
| baseline_listesi | 6 sabit ayar arası karşılaştırma |
| sabit_baseline_ayarli | çalışmanın kendisi sabit ayar taraması |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | Tablo 3: HCP1 RLF %4.8 / PP %74.8; HCP3-5 PP ~%4 / RLF ~%22-24; HCP6 PP %0 / RLF %64 — net RLF-PP ödünleşimi |
| tohum_ga | 30 s, 20 UE; GA yok |
| kod_acik | hayir |
| rq | RQ3 |

