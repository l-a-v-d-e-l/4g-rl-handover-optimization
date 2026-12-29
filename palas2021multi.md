---
bibkey: palas2021multi
baslik: "Multi-criteria handover mobility management in 5G cellular network"
okuma: tam-metin
rq: [1, 2]
oncelik: A
tarih: 2026-10-25
dogrulama: tam-metin okumasi
---

# palas2021multi

## Tek cümlede
5G HetNet'te (1 makro + 50 küçük hücre, MATLAB) hedef küçük hücreyi çok ölçütlü karar yöntemiyle (E-MOORA: entropi ağırlıklandırma + vektör normalizasyonlu MOORA; ölçütler SINR, kullanıcı hareket olasılığı, gecikme, kullanıcı iletim gücü, hücre yükü) seçen ve tetikleme noktalarını (Hys, TTT) hıza göre Q-learning ile ayarlayan; klasik SINR tabanlı HO ve iki MCDM yöntemine (PE-TOPSIS, GRA-HO) karşı 0–70 km/h'de değerlendiren çalışma (Computer Communications 174, 2021, s. 81–91).

## Bize ilgisi
- **Neden önemli:** Derleme karşılaştırmasıyla bulundu (2026-10-25 yeniden eleme, P-107). Parametre ayarı ailesinde (Hys + TTT) bir RL çalışması; 50 atıf (OpenAlex). Ama RL bileşeni çalışmanın küçük bir parçası. Asıl katkı hedef hücre seçimi (MCDM).
- **Q-learning kısmı zayıf tanımlı (Böl. 4.5, Tablo 2, Algoritma 1):**
 - Durum: kullanıcı hızı (12 aralık, 0–70+ km/h).
 - Eylem: Hys–TTT çiftleri, Tablo 2'deki "varsayılan" aralıklardan. Örnek: 0–4 km/h → Hys 3.0 dB, TTT 0–5.5 s; 64–70+ km/h → Hys 0–0.5 dB, TTT 0–0.16 s.
 - **Ödül tanımlanmamış:** Yalnız "görevin başarıyla tamamlanması için anlık ödül" deniyor. α, γ, ε değerleri yok.
 - Pratikte bu, 3GPP MSE'ye benzer bir **hız → (Hys, TTT) arama tablosu**. Tablo 2'deki aralıkların kendisi zaten hıza göre azalan bir ölçekleme.
 - Q-learning'in katkısı ayrıca ölçülmemiş (**ablation yok**). E-MOORA'nın hedef hücre seçimiyle birlikte veriliyor.
- **Baseline'lar (Böl. 5):**
 - Klasik "network-controlled" HO [40] (yalnız SINR; Hys/TTT değerleri verilmiyor).
 - PE-TOPSIS [7] ve GRA-HO [27]. Bunlar MCDM hedef seçim yöntemleri; Q-learning tetiklemesi yok.
 - Ayarlanmış sabit Hys/TTT ya da MSE baseline'ı yok.
- **Sonuçlar (Şekil 3–4; değerler görüntüden, ≈):**
 - HO sayısı (eksen "Number of handovers / sec"): 70 km/h'de E-MOORA ≈39, PE-TOPSIS ≈52, GRA-HO ≈46, klasik ≈64.
 - RLF olasılığı (eksen "%" diyor, değerler 0–0.6): 70 km/h'de E-MOORA ≈0.34, klasik ≈0.6.
 - Throughput: 30 km/h üstünde yöntemler birbirine yaklaşıyor (yazarlar da bunu söylüyor, Böl. 5.3.1).
 - Sonuç bölümü: PE-TOPSIS'e göre RLF −%20 ve throughput +%15; GRA-HO'ya göre −%25 ve +%20 (Böl. 6).
- **Bilgi asimetrisi:** Hedef seçimi "kullanıcı hareket olasılığı"nı (UMP) kullanıyor. UMP, geçmiş veriden hedef konum ve rota tahminine dayanıyor (Böl. 3–4). Klasik baseline bu bilgiyi görmüyor.
- **İç tutarsızlıklar:**
 - Makro hücre yarıçapı Tablo 3'te 500 m, Böl. 5.1 metninde 1000 m.
 - Tablo 2'de TTT "0.0–5.5 s"; 3GPP'nin en büyük TTT değeri 5.12 s.
 - RLF tanımı (HO anında hedef hücrenin SINR'ı eşiğin altında) aslında bir HO başarısızlığı tanımı.
 - "Handover / sn" eksenindeki değerler (≈64/s) kullanıcı başına olamayacak kadar yüksek; birim belirsiz.
- **İstatistik:** 50 koşu (farklı tohumlar), 600 s simülasyon (Böl. 5.1). Şekillerde hata çubuğu ya da güven aralığı yok.
- **Kanal:** Gölgeleme σ = 8 dB (makro) / 10 dB (küçük hücre) (Tablo 3). Hızlı sönümleme ve ölçüm süzgeci yazılmamış.
- **RQ2 kodu:**
 - sabit_baseline = ayarsız (klasik HO'nun değerleri yok)
 - mse = hayır (ama Q-learning eylem tablosu hıza bağlı bir ölçekleme)
 - uyarlamalı klasik = yok
 - tohum = 50; belirsizlik = yok; başarısızlık ölçütü = HOF (RLF diye tanımlı) + HO sayısı
 - bayraklar: bilgi asimetrisi, iç tutarsızlık, ödül tanımsız

## Tam metin analizi (2026-10-25)
| Alan | Değer |
|---|---|
| problem_turu | HO hedef seçimi (MCDM) + HO parametre (Hys + TTT) hıza göre Q-learning ayarı |
| platform | MATLAB sistem simülasyonu |
| gercek_yigin | hayir |
| kontrol_edilen | hedef küçük hücre (E-MOORA) ve (Hys, TTT) çiftleri (Tablo 2; hız durumuna göre) |
| ogrenici | tablo Q-learning (durum: hız 12 aralık; ödül tanımsız) + E-MOORA (MCDM, öğrenme yok) |
| hucre_ue | 1 makro + 50 küçük hücre, 1000 x 1000 m; küçük hücre başına 0–50 UE (ana deney 35) |
| hiz | 0–70 km/h (deney başına) |
| hizli_sonumleme | belirtilmiyor (gölgeleme sigma 8 / 10 dB) |
| olcum_gurultusu_l3 | belirtilmiyor |
| baseline_listesi | klasik SINR tabanlı HO [40], PE-TOPSIS [7], GRA-HO [27] |
| sabit_baseline_ayarli | hayir (klasik HO'nun Hys/TTT değerleri verilmiyor) |
| mse_karsilastirma | hayir (Q-learning eylem tablosu kendisi hıza bağlı ölçekleme) |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | Böl. 6: PE-TOPSIS'e göre RLF -%20, throughput +%15; GRA-HO'ya göre -%25 / +%20. Şekil 3 (≈): 70 km/h'de HO E-MOORA ~39 vs klasik ~64; RLF ~0.34 vs ~0.6 |
| tohum_ga | 50 koşu (farklı tohum), 600 s; GA / hata çubuğu yok |
| kod_acik | hayir |
| rq | RQ1,RQ2 |
