---
bibkey: decarvalhorodrigues2023mobility
baslik: "Towards Mobility Management with Multi-Objective Bayesian Optimization"
okuma: tam-metin
rq: [5]
oncelik: A
tarih: 2026-10-20
dogrulama: tam-metin okumasi
---

# decarvalhorodrigues2023mobility

## Tek cümlede
Nokia Bell Labs'in 3GPP iç mekan fabrika (InF) kanallarında tek bir HO eşiğini (-5..10 dB) çok amaçlı Bayesçi optimizasyonla (BoTorch, qEHVI, GP Matérn 5/2) erken ve geç HO sayısını birlikte en aza indirecek şekilde seçtiği ve tam aramayla karşılaştırdığı kısa çalışma (arXiv 2301.10635v1, 2023).

## Bize ilgisi
Doğrudan 'sabit parametrenin veriyle kalibrasyonu' yaklaşımı — 'kazancın büyük kısmı kalibrasyondan' örüntüsünün yöntemsel karşılığı: uyarlama değil, en iyi sabit eşiği az örnekle bulma. Benzaghta (BO) çizgisinin MRO'daki erken örneği. Önemli itiraflar: tam arama sıfır hataya daha yakın çözüm buluyor; MOBO yalnız daha az örnek ve 'güvenli keşif' avantajı sağlıyor (Böl. IV-V). Ancak arama uzayı yalnız 16 değer — tam arama zaten ucuz; BO'nun örnek verimliliği iddiası bu ölçekte zayıf. TTT yok, küçük ölçekli sönümleme ortalanmış (büyük ölçek + gölgeleme 4-7.2 dB), 5 km/h, 40x40 m, 10 UE/4 BS; 300 MC tekrarı (tam arama), 10 MOBO denemesi, GA bantları var. EK (kontrol 2026-10-24, Şekil 4-6 görüntüden, ≈): (1) Bütçeler eşit değil: tam arama 16 değer x 300 MC = 4800 koşu; MOBO döngüsü 25 parti x 4 nokta = 100 değerlendirme. Eşit bütçeli bir ızgara (ör. değer başına ≈6 MC) denenmemiş; 'örnek verimliliği' bu yüzden kanıtlanmış değil. (2) Şekil 5'teki log HV farkı, gerçek Pareto cephesine değil referans noktasına (200,200) göre; eğrinin düzleşmesi yakınsamayı gösteriyor ama 'Pareto optimal' olduğunu göstermiyor. (3) Şekil 6: geç HO ≈65-130, erken HO ≈0-12 — iki amaç çok dengesiz; problem pratikte geç HO'yu azaltmaya indirgeniyor. Şekil 6'da her alt senaryoda 'HO threshold = 0 dB' etiketi var, metinde açıklanmıyor. (4) Şekil 4'te tam aramanın bazı örnekleri ≈300 geç HO'ya çıkıyor; MOBO örnekleri ≈200'ün altında. (5) Tablo II kanal modelini 'InF-DH' ve BS yüksekliğini 8 m veriyor, sonuçlar ise dört alt senaryo için.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | HO eşiği (tek parametre) statik kalibrasyonu, çok amaçlı |
| platform | özel sistem simülasyonu (3GPP TR 38.901 InF kanal) + BoTorch |
| gercek_yigin | hayir |
| kontrol_edilen | HO eşiği (A3 offset benzeri) -5..10 dB, 1 dB |
| ogrenici | çok amaçlı Bayesçi optimizasyon (GP + qEHVI) |
| hucre_ue | 4 BS, 10 UE, 40x40 m fabrika |
| hiz | 5 km/h |
| hizli_sonumleme | hayir (küçük ölçek ortalanmış; gölgeleme sigma 4-7.2 dB) |
| olcum_gurultusu_l3 | hayir |
| baseline_listesi | tam arama (16 eşik x 300 MC) |
| sabit_baseline_ayarli | evet (tam arama en iyi sabiti buluyor; yöntem de sabit arıyor) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | MOBO <50 iterasyonda Pareto cephesine yakınsıyor, 200 hata sınırını hiç aşmıyor; tam arama sıfıra daha yakın çözüm buluyor (Şekil 4-5) |
| tohum_ga | 10 MOBO denemesi, GA bantlı; tam arama 300 MC |
| kod_acik | hayir |
| rq | RQ2,RQ5 |

