---
bibkey: ghoshal2025handover
baslik: "Handover Configurations in Operational 5G Networks: Diversity, Evolution, and Impact on Performance"
okuma: tam-metin
rq: [2, 3]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# ghoshal2025handover

## Tek cümlede
ABD'nin üç büyük operatöründe (Verizon, T-Mobile, AT&T) 27 ayı kapsayan dört kıtalararası sürüşle (15 000+ km, ~48 000 HO) LTE/5G HO olaylarını, konfigürasyon parametrelerinin çeşitliliğini ve evrimini ve bunların HO öncesi/sonrası performansa etkisini ölçen büyük ölçüm çalışması (arXiv 2511.03116v2, 2025; 48 426 HO, 3 telefon eşzamanlı, Qualcomm Diag).

## Bize ilgisi
Gerçek ağ referans değerleri (RQ3/RQ4 ve tartışma için kritik): A3, LTE→LTE HO'ların %80-86'sını, 5G→5G bant içi HO'ların %79-96'sını tetikliyor (Tablo IV; metinde bant içi 5G için %67-100). Baskın A3 konfigürasyonları (Δ+H yani offset+histerezis toplamı, TTT), Şekil 19a (görüntüden kontrol edildi 2026-10-24): AT&T (8, 640) %89, (4, 320) %7; T-Mobile (8, 640) %53, (10, 640) %33, (10, 320) %10; Verizon (6, 256) %72, (8, 256) %14, (8, 480) %7 (Böl. VII-A1). A3 ping-pong oranı sahada yüksek: Verizon %25, AT&T/T-Mobile %15-16 (Şekil 21a); DİKKAT: ping-pong penceresi 15 s (benzaghta'da 1 s), oranlar başka çalışmalarla doğrudan kıyaslanamaz. Şekil 21b: T-Mobile (10,320) ~%24 vs (10,640) ~%16 — aynı offset'te uzun TTT ping-pong'u azaltıyor (farklı bölgeler, karıştırıcı var); daha uzun TTT çoğunlukla ping-pong'u azaltıyor ama AT&T'de çok farklı iki ayar benzer ping-pong veriyor — 'A3 ayarının etkisini öngörmek kolay değil' (Şekil 21). A3 HO'ların ≥%98'i RSRP'yi artırıyor ama yatay (bant içi) HO'ların %40-50'sinde 1 s önce/sonra throughput düşüyor; RSRP ile throughput arasında ilişki yok denecek kadar zayıf (Böl. VII-B, Şekil 26). Bizim için çıkarım: operatörler sahada büyük offset (6-10 dB) ve uzun TTT (256-640 ms) kullanıyor — bu pratik, sahada TTT'yi gerekli kılan dalgalanmaların (sönümleme, ölçüm gürültüsü) varlığına işaret ediyor; testbed'de bunlar olmadığı için (A17) kanal modeli bir tasarım gereksinimi. Ayrıca 'operatör varsayılanı' baseline'ı için gerçekçi değer kaynağı. Sınırlılık: yalnız ABD, UE tarafı ölçüm (XCAL benzeri), operatör iç mantığı görünmez; HO kararının nedenselliği çıkarımsal.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | operasyonel ağ HO konfigürasyon ölçüm çalışması |
| platform | gerçek ticari ağlar (ABD, 3 operatör), UE tarafı sürüş testi |
| gercek_yigin | evet (ticari LTE/5G NSA/SA) |
| kontrol_edilen | yok (gözlemsel); A3/A5/B1 parametre çeşitliliği analizi |
| ogrenici | yok |
| hucre_ue | ülke çapı; 18 653 / 14 091 / 15 682 HO (V/T/A) |
| hiz | otoyol ve şehir sürüşü |
| hizli_sonumleme | gerçek kanal |
| olcum_gurultusu_l3 | gerçek L3 ölçümleri (UE raporları) |
| baseline_listesi | operatörler ve konfigürasyonlar arası karşılaştırma |
| sabit_baseline_ayarli | uygulanamaz |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | Baskın A3 ayarları (8,640), (10,640), (6,256), (8,256); A3 ping-pong %15-25; olay raporlarının %69-87'si HO tetiklemiyor; yatay HO'ların ~yarısı throughput düşüşü (Böl. IV-VII) |
| tohum_ga | uygulanamaz (ölçüm) |
| kod_acik | veri seti yayımlanıyor (yazarlara göre) |
| rq | RQ3,RQ4 |

