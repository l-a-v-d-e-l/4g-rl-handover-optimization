---
bibkey: dzaferagic2025ml
baslik: "ML-based Handover Prediction over a Real O-RAN Deployment using RIC (Dzaferagic ve ark.)"
okuma: tam-metin
rq: [4]
oncelik: A
tarih: 2026-10-20
dogrulama: tam-metin okumasi
---

# dzaferagic2025ml

## Tek cümlede
OpenIreland ticari O-RAN testbed'inde (7.2 bölme, 1 CU/4 DU/4 RU, 3.85-3.95 GHz lisanslı, ticari near-RT RIC) E2SM-KPM ile toplanan gerçek RSRP/RSRQ/SINR verisiyle (40 000 örnek, 1 s, ~11 saat) LSTM tabanlı HO olayı tahmini yapan ve bunu kaynak kiralama maliyetine bağlayan çalışma (arXiv 2404.19671v1, 2024).

## Bize ilgisi
RQ4 için gerçek ağ/gerçek RIC örneği: ticari çok-üreticili O-RAN üzerinde E2 ile UE ölçümü toplamak mümkün ve yapılmış (Böl. III-A). Ancak HO kontrolü yok — yalnız HO 'tahmini' (sınıflandırma); A3 parametresi, ping-pong, RLF yok. Sonuç: 9 s ufukta precision ~0.75, recall ~0.88 civarı (Şekil 5-7); maliyet karşılaştırması 'uzun süreli kaynak satın alma'ya karşı >%80 azalma — çok zayıf bir referans. Yazarlar basit eşik tahmininin yetmeyeceğini savunuyor ama eşik/A3 tabanlı tahmin baseline'ı test edilmiyor. Tek veri seti, GA yok. [DÜZELTME 2026-10-25: '60/20/20 rastgele bölme' ifadesi tam metinde bulunamadı (büyük olasılıkla ikincil ozet kaynaklı); metin yalnız 'doğrulama kümesi'nden söz ediyor. Model seçimi (Şekil 7, kırmızı yıldız) VE raporlanan precision (≈%80) aynı doğrulama kümesinde — ayrı bir test sonucu yok; iyimser. Bölmenin rastgele mi zamana göre mi yapıldığı yazılmamış; ardışık 1 s örneklerde rastgele bölme zaman sızıntısı yaratır (risk, doğrulanamadı).] Bizim için: gerçek ağdan HO verisi toplama yöntemi ve 1 s KPM çözünürlüğü kısıtı (TTT ölçeğinin altında) not edilmeli. EK (kontrol 2026-10-25): 40 000 örneğin 4350'si (%≈10) HO içeriyor; 11 saatte 4350 HO, kabaca 9 saniyede bir HO demek — UE sayısı ve hareket düzeni yazılmadığı için bu yüksek oranın nedeni (çok UE mi, ping-pong mu) anlaşılamıyor. Girdi 12 özellik (sunan + 3 komşu hücre için RSRP/RSRQ/SINR); LSTM 32-64-32, dropout %10, tekrarlayan dropout %50; sınıf ağırlıkları ufka bağlı. Yazarlar 'basit eşik yalnız iki BS ve düz hareket için yeter' diyor (Böl. III-B) ama eşik baseline'ını test etmiyor.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | HO olayı tahmini (kontrol değil) |
| platform | OpenIreland ticari O-RAN testbed (gerçek RU/DU/CU, ticari RIC ve çekirdek) |
| gercek_yigin | evet (ticari 5G, lisanslı spektrum, gerçek UE) |
| kontrol_edilen | yok (tahmin; kaynak kiralama kararı p_t) |
| ogrenici | LSTM (3 katman 32/64/32), sınıf ağırlıklı |
| hucre_ue | 4 RU (1 iç, 3 dış), UE sayısı belirtilmiyor |
| hiz | belirtilmiyor (yaya/araç varsayımı ~6 m/s) |
| hizli_sonumleme | gerçek kanal |
| olcum_gurultusu_l3 | gerçek ölçümler (1 s KPM çözünürlüğü) |
| baseline_listesi | uzun süreli kaynak satın alma (maliyet); eşik baseline'ı yok |
| sabit_baseline_ayarli | uygulanamaz |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | 9 s ufuk, 10 s geçmiş: yüksek recall (~0.88) / precision (~0.75); maliyet >%80 azalma (uzun süreli kiralamaya göre) |
| tohum_ga | tek veri seti; bölme oranı yazılmamış; model seçimi ve raporlama doğrulama kümesinde; GA yok |
| kod_acik | hayir |
| rq | RQ4 |

