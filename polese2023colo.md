---
bibkey: polese2023colo
baslik: "ColO-RAN: Developing Machine Learning-Based xApps for Open RAN Closed-Loop Control on Programmable Experimental Platforms"
okuma: tam-metin
rq: [4]
oncelik: A
tarih: 2026-10-20
dogrulama: tam-metin okumasi
---

# polese2023colo

## Tek cümlede
Colosseum SDR emülatörü (256 USRP X310, FPGA tabanlı kanal emülatörü MCHEM) üzerinde srsRAN tabanlı SCOPE ile 7 baz istasyonu/42 UE'lik O-RAN test çerçevesi (ColO-RAN) kuran; DRL tabanlı dilimleme/zamanlama xApp'lerini çevrimdışı veri + çevrimiçi eğitimle geliştirip Arena iç mekan testbed'ine taşıyan çalışma (IEEE TMC 2023; arXiv 2022).

## Bize ilgisi
RQ4 için en yakın platform akrabası: srsRAN + gerçek RF (SDR) + kanal emülasyonu + O-RAN RIC. Bizim srsRAN+ZMQ testbed'imizden farkı MCHEM'in çok yollu sönümleme ve yol kaybını donanımda emüle etmesi (Böl. 3.1) — A17 kısıtımızın (sönümleme yok) nasıl aşılabileceğine dair somut referans. Problem HO değil (dilimleme/zamanlama). Metodolojik değer: (1) statik baseline, xApp'in en sık seçtiği profil olarak seçilmiş — veriye dayalı 'en iyi sabit' yaklaşımına yakın; DRL buna karşı yalnız 'uç durumlarda' ve alt yüzdeliklerde iyileştiriyor (Böl. 5.2, Şekil 6-7) — kalibrasyon vs uyarlama ayrımına örnek; (2) çevrimiçi eğitim sırasında canlı RAN performansı düşüyor (Böl. 6, Şekil 10-11) — RL'in sahada eğitimi argümanına karşı kanıt; (3) Colosseum'da eğitilen model Arena'da (OTA) çalışıyor — sim-to-real örneği. HO, ping-pong, RLF yok.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | RAN dilimleme ve zamanlama (HO değil) |
| platform | Colosseum (SDR + MCHEM kanal emülatörü) + SCOPE/srsRAN + O-RAN near-RT RIC; Arena OTA |
| gercek_yigin | evet (srsRAN yazılım yığını, SDR donanımı; kanal emüle) |
| kontrol_edilen | dilim PRB payları ve dilim başına zamanlayıcı |
| ogrenici | PPO tabanlı DRL + otomatik kodlayıcı; çevrimdışı + çevrimiçi eğitim |
| hucre_ue | 7 BS, 42 UE (Roma senaryosu); Arena 3 UE/BS |
| hiz | belirtilmiyor (Colosseum senaryosu) |
| hizli_sonumleme | evet (MCHEM çok yollu kanal emülasyonu) |
| olcum_gurultusu_l3 | gerçek PHY ölçümleri |
| baseline_listesi | sabit dilim profili (en sık seçilen), RR/PF/WF zamanlayıcılar, DRL varyantları |
| sabit_baseline_ayarli | kısmen (en sık seçilen profil) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | evet (PF/WF zamanlayıcılar) |
| kazanc_ozeti | DRL kapalı döngü tüm baseline'ları geçiyor, en çok alt yüzdeliklerde (Şekil 6-7); çevrimiçi eğitimde canlı performans düşüyor; Arena'ya taşınabilirlik |
| tohum_ga | belirtilmiyor |
| kod_acik | taahhüt ('kabulden sonra açık yayımlanacak'); okunan sürümde bağlantı yok, depo kontrol edilmedi |
| rq | RQ4 |

