---
bibkey: farooq2024holistic
baslik: "Holistic Mobility Management leveraging Risk Averse Reinforcement Learning"
okuma: tam-metin
rq: [1, 2, 5]
oncelik: A
tarih: 2026-10-27
dogrulama: tam-metin okumasi
---

# farooq2024holistic

## Tek cümlede
Oklahoma Üniversitesi (Imran grubu) ve Futurewei'den bir PIMRC 2024 bildirisi (6 sayfa). Soft actor-critic (SAC), beş HO parametresini (A3 TTT, A3 offset, A5 TTT, A5Δ, A2 eşiği) dört KPI'nın (HOF, HO gecikmesi, sinyalleşme, RLF) ağırlıklı hedef fonksiyonuna göre seçiyor. Eğitim, canlı ağ yerine "dijital ikiz" olarak kullanılan kalibre bir sistem seviyesi simülatörde yapılıyor. RL, **kaba kuvvet aramayla** (tüm ızgara = aynı senaryo için en iyi sabit ayar) karşılaştırılıyor.

## Bize ilgisi
- **Çekirdeğe alındı (A).** Bizim aileden (A3 offset + TTT, RL), ve RQ2 için kritik:
 - **Ayarlı sabit baseline var.** Karşılaştırma, aynı senaryoda kaba kuvvetle bulunan en iyi parametre kombinasyonuyla. Bu, parametre ailesinde ayarlı sabit kıyas yapan ilk çalışma (sayımımızda; 0/13 → 1/17).
 - **Sonuç, ayarlı sabit baseline'ın gerekli olduğunu gösteriyor:** RL, kaba kuvvetin bulduğu optimuma **yaklaşıyor ama geçmiyor**: "modest reduction in the objective function value" (Böl. III-B). Tek ayar üreten bir yöntem ızgara optimumunu tanım gereği geçemez; bu yüzden sonuç, uyarlamanın işe yaramadığına dair kanıt değildir (düzeltme 2026-11-15). Kazancı daha hızlı yakınsama: eşit ağırlıkta <2500 epok, kaba kuvvette 21.000 iterasyon; yazarlar "7 kat" diyor (Böl. III-B, Şekil 3).
- **Önemli ayrım:** Buradaki RL aslında bir **kalibrasyon** aracı. Durum yalnız ortalama RSRP, SINR ve throughput; ödül hedef fonksiyonun kendisi. Ajan bir sabit ayar buluyor; zamanla uyarlama test edilmiyor. Yani RL burada BO'nun yaptığı işi yapıyor ve kıyas "uyarlama mı kalibrasyon mu" değil, "hangi optimizasyon yöntemi daha verimli".
 - benzaghta2026data ile karşılaştırma: Orada BO, PPO'dan çok daha az iterasyonla aynı sonuca varıyordu (60'a karşı ≈14.000). Burada RL kaba kuvvetten hızlı; BO ile kıyas yok. İkisi birlikte okunduğunda: **Kalibrasyon için RL, kaba kuvvetten iyi ama BO'dan kötü olabilir** (iki ayrı çalışma, farklı senaryolar; yalnız örüntü).
- **Bulgu (Şekil 1, Böl. II-C):** A2/A5'in en iyi değeri A3 ayarına göre kayıyor. Parametreleri ayrı ayrı optimize etmek alt-optimal. Bizim eylem uzayı tartışmasına (offset ve TTT birlikte mi?) dolaylı destek.
- **Bulgu (Şekil 4):** Sinyalleşme yükü ile RLF arasında güçlü bir ödünleşim var: Sinyalleşmeyi azaltmak için HO'yu geciktiren ayarlar RLF'yi artırıyor. HOF ve gecikme birçok kombinasyonda düşük kalıyor (çok sayıda eşdeğer optimum; legg2010'daki "parametreler birbirinin yerine geçiyor" bulgusuyla uyumlu).

## Eleştirel notlar
1. **Birim belirsizliği:** RL "epok", kaba kuvvet "iterasyon" olarak sayılıyor. Bir epokun kaç simülasyon değerlendirmesine denk geldiği yazılmıyor. "7 kat" bu yüzden doğrudan karşılaştırılabilir olmayabilir (doğrulanamadı).
2. **Kayıp miktarı verilmiyor:** "Modest reduction" yalnız şekilde (Şekil 3); sayı yok.
3. **İstatistik yok:** Tohum, koşu sayısı, güven aralığı yok. Şekil 3'te tek koşunun ham değerleri ve 50 epokluk kayan ortalama var.
4. **Dijital ikiz = simülatör:** SyntheticNET (gerçek ölçümlerle kalibre edildiği söyleniyor), Atoll ışın izleme, SUMO hareketliliği; Manhattan'da 2 makro + 7 küçük hücre, 60 UE (Tablo I). Canlı ağda doğrulama yok.
5. **Hız, hızlı sönümleme, L3 filtre** belirtilmiyor. Gölgeleme dağınıklığa bağlı log-normal.
6. A3 histerezisi denklemde var ama eylemde yok (sabit; değeri yazılmamış).

## Sorular + Cevaplar
**S1: Bu çalışma "RL, ayarlı sabitten iyi" mi diyor?**
C: Hayır. RL'in bulduğu ayar, kaba kuvvetin bulduğu optimumdan biraz kötü. Avantaj yalnız hız (daha az değerlendirme). Aslında bu, "iyi ayarlanmış sabit, RL'in ulaşmaya çalıştığı hedef" demek.

**S2: Neden bunu RQ2'de "ayarlı sabit baseline" olarak kodluyoruz?**
C: Kaba kuvvet, aynı senaryoda tüm parametre ızgarasını tarıyor; sonuç, o senaryo için en iyi sabit ayar. Bu, kodlama kılavuzumuzdaki "ayarlı" tanımına uyuyor. Fark şu: Burada RL de bir sabit ayar üretiyor; yani kıyas uyarlama değil, optimizasyon verimliliği.

**S3: Bizim projemiz için anlamı ne?**
C: (1) PPO'yu en iyi sabite karşı kıyaslarken, PPO'nun zamanla ayar **değiştirip değiştirmediğini** ayrıca göstermeliyiz. Değiştirmiyorsa yaptığı iş kalibrasyondur ve BO gibi daha verimli yöntemlerle kıyaslanmalı. (2) Örnek verimliliği ölçerken birim (bölüm, simülasyon değerlendirmesi, duvar saati) açıkça tanımlanmalı.

**S4: "Risk averse" ne demek burada?**
C: RL'in canlı ağda deneme-yanılmayla eğitilmesinin KPI'ları bozma riskine karşı, eğitimin dijital ikizde yapılması. Algoritmanın kendisi riske duyarlı (CVaR gibi) değil; standart SAC.

## Tam metin analizi (2026-10-27)
| Alan | Değer |
|---|---|
| problem_turu | HO parametre ayarı (A2/A3/A5), çok amaçlı (HOF, gecikme, sinyalleşme, RLF) |
| platform | sistem seviyesi simülatör (SyntheticNET) + Atoll ışın izleme + SUMO ("dijital ikiz") |
| gercek_yigin | hayir |
| kontrol_edilen | A3 TTT, A3 offset (0–10 dB), A5 TTT, A5Δ (−20..20), A2 eşiği (−75..−115 dBm); TTT 64–640 ms (Tablo II) |
| ogrenici | SAC |
| hucre_ue | 2 makro (3 sektör) + 7 küçük hücre; 60 UE; Manhattan 938×697 m (Tablo I) |
| hiz | belirtilmiyor (SUMO yol hareketi) |
| hizli_sonumleme | belirtilmiyor |
| olcum_gurultusu_l3 | belirtilmiyor |
| baseline_listesi | kaba kuvvet arama (tam ızgara) |
| sabit_baseline_ayarli | evet (kaba kuvvet = aynı senaryoda en iyi sabit) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | RL <2500–3000 epok vs kaba kuvvet 21.000 iterasyon ("7 kat hızlı"); hedef değeri biraz kötü (sayı yok) (Böl. III-B, Şekil 3) |
| tohum_ga | yok |
| kod_acik | hayir |
| rq | RQ1, RQ2, RQ5 |
