---
bibkey: jansen2010handover
baslik: "Handover Parameter Optimization in LTE Self-Organizing Networks (Jansen ve ark.)"
okuma: tam-metin
rq: [2, 3]
oncelik: A
tarih: 2026-10-20
dogrulama: tam-metin okumasi
---

# jansen2010handover

## Tek cümlede
SOCRATES gerçekçi senaryosunda (operatör verisi, 78 hücre, 50 kullanıcı) histerezis (0-10 dB) ve TTT'yi (16 3GPP değeri) hücre başına eşik/kural tabanlı bir SON algoritmasıyla adım adım ayarlayan ve tek bir sabit noktaya (6 dB, 320 ms) karşı karşılaştıran erken LTE MRO çalışması (IEEE VTC 2010).

## Bize ilgisi
Klasik kural tabanlı MRO'nun referans işi ve 'ayarlı sabit baseline' örneği: başlangıç noktası (6 dB, 320 ms) tüm 336 sabit kombinasyonun taranmasından 'iyi performanslı' olarak seçilmiş (Böl. IV, VI; Şekil 2-3). Sabit noktada çağrı düşmesi sıfır, HO hatası ~%0-2, ping-pong ~%10'a çıkıyor (Şekil 7); optimizasyonla 650 s sonrası HOF ve PP ~0 (Şekil 8). Zaaflar: tek koşu/tek iz (1000 s), istatistik yok; ilk 500 s iki eğri aynı, kazanç yalnız 500-1000 s arasında; gölgeleme sigma 3 dB, hızlı sönümleme yok, hız verilmiyor; optimizasyon yönleri (Şekil 5) önceden yapılan tam taramadan türetilmiş, yani algoritma senaryo bilgisini önceden kullanıyor. Yazarlar sonucun yalnız bu senaryoya özgü olduğunu açıkça yazıyor (Böl. VII). Ping-pong eşiği T_crit=5 s. EK (kontrol 2026-10-24, Şekil 7-8 görüntüden, ≈): Optimize ağda ≈600-650 s arasında ping-pong ≈%7'ye çıkıyor (aynı anda sabit noktada ≈%5-6); metin bu geçici kötüleşmeden söz etmiyor. Sıfıra iniş ≈660 s'den sonra. Algoritma 60 s'de başlıyor ama ilk 500 s iki eğri aynı: başlangıç eşiği %5 ve PP çoğunlukla altında kaldığı için müdahale olmamış. Hedef eşikler her 30 s 'iyi' dönemde %33 düşürülüyor; yani hedef sürekli sıkılaşıyor. HO sayısı ve SINR/throughput raporlanmıyor; PP=0 az HO'dan da kaynaklanıyor olabilir (doğrulanamaz). Başlangıç noktası (6 dB, 320 ms) 'iyi' diye seçilmiş, Şekil 3'te en iyi olduğu yazılmıyor.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | HO parametre (histerezis+TTT) hücre başına SON ayarı |
| platform | SOCRATES sistem simülatörü (operatör verisine dayalı senaryo) |
| gercek_yigin | hayir |
| kontrol_edilen | histerezis 0-10 dB (0.5 dB), TTT 16 3GPP değeri (0-5.12 s); 336 kombinasyon |
| ogrenici | kural/eşik tabanlı SON (öğrenme yok) |
| hucre_ue | 78 hücre (21 ölçülen), 50 kullanıcı, 1.5x1.5 km |
| hiz | belirtilmiyor (SOCRATES hareketlilik verisi) |
| hizli_sonumleme | hayir (log-normal gölgeleme sigma 3 dB) |
| olcum_gurultusu_l3 | hayir; SINR 0.1 s ortalama |
| baseline_listesi | sabit işletim noktası (6 dB, 320 ms) |
| sabit_baseline_ayarli | kısmen (tam taramadan 'iyi' nokta seçilmiş, tüm hücrelerde aynı) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | Sabit noktada PP ~%10'a varan, HOF ~%2'ye varan; optimizasyon sonrası (~650 s'den itibaren) HOF ve PP ~0, çağrı düşmesi 0 (Şekil 7-8) |
| tohum_ga | tek koşu 1000 s; GA yok |
| kod_acik | hayir |
| rq | RQ2,RQ3 |

