---
bibkey: lopezperez2012mobility
baslik: "Mobility Management Challenges in 3GPP Heterogeneous Networks (López-Pérez; Güvenç; Chu)"
okuma: tam-metin
rq: [3]
oncelik: A
tarih: 2026-10-20
dogrulama: tam-metin okumasi
---

# lopezperez2012mobility

## Tek cümlede
3GPP TR 36.839 varsayımlarıyla (19 eNB/57 sektör, sektör başına 4 piko, Rayleigh TU + ilintili gölgeleme) beş sabit HO profilinin (TTT/A3 offset/K) HO hatası ve ping-pong oranlarını 3-120 km/h'de karşılaştıran ve hıza göre kaynak koordinasyonu (MB-ICIC) öneren IEEE Commun. Mag. 2012 makalesi.

## Bize ilgisi
A17 ve RQ3 için temel 3GPP referansı: hızlı sönümleme + L3 filtre varken HO parametreleri devasa fark yaratıyor — 3 km/h'de ping-pong Set-5'te (TTT 40 ms, -1 dB, K=0) ~%50 (RE) / ~%30 (RE yok), Set-1/2'de ~%0 (Şekil 4b); HO hatası 120 km/h'de Set-1 (no RE) >%80, Set-5 ~%3 (Şekil 4a). Düşük hızda ping-pong, yüksek hızda hata baskın — hız-bağımlı TTT gerekçesi (Böl. 'HetNet mobility performance'). Ancak setler TTT, offset ve K'yı BİRLİKTE değiştiriyor; TTT'nin tek başına etkisi ayrıştırılamıyor. Ayrıca Tablo 1'de L3 katsayısı a=0.5 (yalnız K=4'e karşılık gelir) iken setlerde K=0/1/4 — tutarsızlık; düşük hız için 'büyük TTT (ör. Set-2)' öneriliyor ama Set-2'nin TTT'si Set-3 ile aynı (160 ms), farkı offset/K. MB-ICIC kazançları (%5.5/10 @60, %13/12 @120 km/h) en iyi sabit profil Set-3'e karşı — 'en iyi sabit ayara karşı karşılaştırma' örneği (bizim istediğimiz baseline disiplini), fakat göreli mi mutlak mı belirsiz. 100 drop x 200 s; GA yok.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | HetNet hareketlilik analizi + kaynak koordinasyonu (MB-ICIC) |
| platform | 3GPP TR 36.839 sistem düzeyi simülatör (adı verilmiyor) |
| gercek_yigin | hayir |
| kontrol_edilen | 5 sabit profil: TTT 480/160/160/80/40 ms, offset 3/3/2/1/-1 dB, K 4/4/1/1/0; RE 8 dB; ABSF |
| ogrenici | yok (kural: >60 km/h ABSF, düşük hız büyük TTT) |
| hucre_ue | 19 eNB/57 sektör ISD 500 m, sektör başına 4 piko; UE sayısı verilmiyor |
| hiz | 3, 30, 60, 120 km/h (karışık, UE başına sabit) |
| hizli_sonumleme | evet (Rayleigh, typical urban 6 ışın; gölgeleme 8/10 dB, ilinti 25 m) |
| olcum_gurultusu_l3 | L1 (40 ms x5) + L3 IIR (200 ms) evet; Tablo 1 a=0.5 vs setlerde K 0/1/4 tutarsız |
| baseline_listesi | 5 profil x (RE yok/eICIC yok) ve (RE + eICIC); MB-ICIC Set-3 (en iyi sabit) referansına karşı |
| sabit_baseline_ayarli | evet (5 profil arasından en iyi ödünleşim Set-3 referans alındı) |
| mse_karsilastirma | hayir (MSE yalnız kavramsal tartışma) |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | MB-ICIC, Set-3'e göre: 60 km/h HOF -%5.5, PP -%10; 120 km/h -%13, -%12 (Böl. MB-ICIC); sabit profiller arası fark: 3 km/h PP %0-50, 120 km/h HOF %3->%80 (Şekil 4) |
| tohum_ga | 100 piko drop x 200 s; GA yok |
| kod_acik | hayir |
| rq | RQ2,RQ3,RQ4 |

