---
bibkey: mcmanus2024effects
baslik: "On the Effects of Modeling on the Sim-to-Real Transfer Gap in Twinning the POWDER Platform"
okuma: tam-metin
rq: [4]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# mcmanus2024effects

## Tek cümlede
POWDER (NSF PAWR) testbed'inin Utah kampüsü için dijital ikizini UBSim'de kurup üç standart yol kaybı modeliyle (Friis, ECC-33, Ericsson) üretilen sentetik veriyle eğitilen ESN politikalarının gerçek (OTA) ölçümlerde ne kadar bozulduğunu (sim-to-real açığı) iki görevde ölçen kısa çalışma (arXiv 2408.14465v2, 2024).

## Bize ilgisi
HO değil; RQ4 'simülasyondan gerçeğe aktarım' tartışması için nicel kanıt: SINR tahmininde OTA ile eğitilen model MAE 2.011 dB, sentetikle eğitilenler 4.957 (Friis), 5.047 (Ericsson), 5.643 (ECC) — yaklaşık 2.5-2.8 kat kötü (Böl. V, Şekil 4); Gold kod seçiminde sentetik modeller neredeyse rastgele veya tek sınıfa çöküyor (Şekil 5). Ericsson modeli varsayılan katsayılarla uymamış, ölçüme göre yeniden ayarlanmış (dipnot 1). Mesaj: simülasyonda eğitilen veri güdümlü politikalar gerçek ağa doğrudan taşınmıyor; kanal modeli seçimi belirleyici. Bizim srsRAN/ZMQ testbed'imizin (gerçek yığın, sentetik kanal) konumlandırılmasında ve 'testbed sonucu gerçek RF'e genellenir mi' sınırlılığında atıf için uygun. Ölçek küçük (7 çatı düğümü, 10 tekrar), GA yok. Kontrol (2026-10-24): Künye IEEE Globecom Workshops 2024. Metin içi tutarsızlıklar: Şekil 4 panelleri yanlış harflerle anılıyor (üç model de '4(c)'); ECC için hem 'yol kaybını düşük tahmin ediyor' hem 'yüksek tahmin ediyor' deniyor (Böl. III-E). Ericsson katsayıları toplanan OTA verisine göre ayarlanmış (dipnot 1) ve sentetik veri en iyi Ericsson'da örtüşüyor (Şekil 2), buna rağmen Ericsson verisiyle eğitilen model Friis'ten kötü (MAE 5.047'ye karşı 4.957): veriye yakın sentetik veri, iyi politika garantisi değil.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | sim-to-real açığı ölçümü (SINR tahmini, protokol parametresi seçimi) |
| platform | POWDER OTA testbed (USRP, CBRS 3.55-3.7 GHz) + UBSim dijital ikiz |
| gercek_yigin | evet (OTA ölçümler, SDR) |
| kontrol_edilen | DSSS Gold kod uzunluğu (görev 2) |
| ogrenici | Echo State Network (denetimli) |
| hucre_ue | 7 çatı düğümü (nokta-nokta bağlantılar) |
| hiz | sabit düğümler |
| hizli_sonumleme | gerçek kanal (OTA) |
| olcum_gurultusu_l3 | gerçek ölçüm (10 tekrar ortalaması) |
| baseline_listesi | OTA ile eğitilen model (gerçek-gerçek) vs üç sentetik model |
| sabit_baseline_ayarli | uygulanamaz |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | SINR MAE: OTA 2.011, Friis 4.957, Ericsson 5.047, ECC 5.643 (Şekil 4) |
| tohum_ga | belirtilmiyor |
| kod_acik | kısmen (UBSim açık kaynak) |
| rq | RQ4 |

