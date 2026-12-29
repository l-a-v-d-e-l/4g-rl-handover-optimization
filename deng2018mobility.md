---
bibkey: deng2018mobility
baslik: "Mobility Support in Cellular Networks: A Measurement Study on Its Configurations and Implications"
okuma: tam-metin
rq: [2, 3]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# deng2018mobility

## Tek cümlede
Cihaz tarafı MMLab aracıyla 30 operatörün (Kuzey Amerika, Avrupa, Asya) 32 000+ hücresinden HO konfigürasyonlarını ve 18 700+ HO örneğini toplayıp politika tabanlı HO'nun pratikte nasıl yapılandırıldığını ve veri performansına etkisini inceleyen ilk küresel ölçüm çalışması (ACM IMC 2018).

## Bize ilgisi
ghoshal2025'in öncülü; sahadaki A3 değer aralıkları için referans: T-Mobile'da A3 offset -1..15 dB (baskın 3-5 dB), histerezis 0-5 dB (baskın 1 dB); AT&T'de offset 0-5 dB, histerezis 1-2.5 dB; AT&T aktif durum HO'larının %67.4'ü A3, %26.1'i A5; T-Mobile'da %67.7 A3 (Böl. 4.1). Konfigürasyonun performansa etkisi 'rasyonel': aynı operatörde (iki tekil örnek) A3 offset 12 dB iken HO öncesi minimum throughput 437 kbps, 5 dB iken 2.2 Mbps (5 kat fark, Şekil 7) — geç HO'nun maliyetinin somut saha örneği. Mesaj: operatörler aşırı karmaşık ve çeşitli konfigürasyonlar kullanıyor; tek beden herkese uyar varsayılan yok — 'hangi baseline?' sorusunda 3GPP varsayılanından çok sahadaki dağılımın referans alınması gerektiği argümanı. Sınırlılık: 2018 LTE ağırlıklı; ölçüm gözlemsel; [DÜZELTME 2026-10-24: TTT verisi var — AT&T'de T_reportTrigger 40-1280 ms aralığında ve çeşitliliği yüksek (Simpson 0.78, CV 0.84; Böl. 5, Şekil 14, s. 155); çubuk yükseklikleri şekilden güvenilir okunamıyor.] EK (kontrol 2026-10-24): AT&T'de A3 offset 0-5 dB, baskın 3 dB (Böl. 4.1); A3 histerezisi hücreler arasında sabit tutulup offset değiştiriliyor (s. 155). 5 dB vs 12 dB throughput farkı (437 kbps vs 2.2 Mbps, %80.1 düşüş) iki tekil HO örneğinden (Şekil 7; farklı rotalar, 1 s / 100 ms kutular), kontrollü bir karşılaştırma değil; toplu karşılaştırma Şekil 8'de 'temsili konfigürasyonlar' için. Kod ve veri 'yayımlanacak' deniyor (dipnot 1); yayımlandığını doğrulamadım.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | operasyonel ağ HO konfigürasyon ölçüm çalışması |
| platform | gerçek ticari ağlar (30 operatör), cihaz tarafı MMLab aracı |
| gercek_yigin | evet (ticari LTE, 2G/3G dahil) |
| kontrol_edilen | yok (gözlemsel) |
| ogrenici | yok |
| hucre_ue | 32 000+ hücre (D2), 18 700+ HO (D1) |
| hiz | şehir içi sürüş/yaya (gönüllüler) |
| hizli_sonumleme | gerçek kanal |
| olcum_gurultusu_l3 | gerçek L3 ölçümleri |
| baseline_listesi | konfigürasyonlar ve operatörler arası karşılaştırma |
| sabit_baseline_ayarli | uygulanamaz |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | A3 offset -1..15 dB (baskın 3-5), hys 0-5 (baskın 1); A3 HO'ların %67'si; offset 12 vs 5 dB'de HO öncesi min. throughput 437 kbps vs 2.2 Mbps (Şekil 7) |
| tohum_ga | uygulanamaz (ölçüm) |
| kod_acik | MMLab aracı (yazarlara göre) |
| rq | RQ3,RQ4 |

