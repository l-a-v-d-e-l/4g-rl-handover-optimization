---
bibkey: liu2024practice
baslik: "A Practice on Open RAN Intelligent Platform for Efficient Load Balancing"
okuma: tam-metin
rq: [1, 4]
oncelik: A
tarih: 2026-10-27
dogrulama: tam-metin okumasi
---

# liu2024practice

## Tek cümlede
China Unicom Araştırma Enstitüsü ve Intel'den bir IUCC 2024 bildirisi (6 sayfa). Near-RT RIC üzerinde çalışan bir Bağlantı Yönetimi xApp'i (CM xApp; GNN + RL, Orhan ve ark. 2021'e dayanıyor), A3 ölçüm raporu gelince **HO hedef hücresini** seçip E2 CONTROL ile baz istasyonuna bildiriyor. Laboratuvarda **gerçek bir 5G RAN** (H3C) ve hafif çekirdek ağ ile 3 hücre ve bir AGV (otonom taşıyıcı) üzerinde 20'şer denemeyle test ediliyor. Ek olarak 7 hücreli bir RAN simülatöründe sonuç veriliyor.

## Bize ilgisi
- **Çekirdeğe alındı (A), RQ4 için.** Gerçek bir 5G RAN ve RIC üzerinde, öğrenmeye dayalı HO kontrolü yapan nadir bir çalışma. Ama **doğrudan karar ailesinde**: xApp hedef hücreyi seçiyor; A3 parametrelerini (offset, TTT) değiştirmiyor (Böl. IV, Şekil 4).
 - **Boşluk iddiamızı destekliyor:** Gerçek yığındaki HO çalışmaları doğrudan karar veriyor; A3 parametresi ayarlamıyor. Bu, akdogan2026flexho ve dzaferagic2025ml'den sonra aynı örüntüye bir örnek daha.
- **Mekanizma (Böl. IV, Şekil 4):** gNB, A3 olayını RIC'e bildiriyor ve bir zamanlayıcı başlatıyor. Süre dolmadan CONTROL gelirse xApp'in hedefi uygulanıyor. Gelmezse en güçlü hücreye geçiliyor ve RIC'e CONTROL FAILURE gönderiliyor. Bu, RIC gecikmesine karşı güvenli bir geri dönüş tasarımı; bizim UDP ile parametre gönderme yolumuz için de bir fikir.
- **Sonuçlar:**
 - **Laboratuvar (Tablo II):** 20 denemenin hepsinde klasik yöntem AGV'yi yüklü B hücresine, xApp ise C hücresine geçiriyor. Senaryo bilerek kurulmuş: B neredeyse tam yüklü, RSRP'si C'den iyi (Böl. IV).
 - **Simülasyon (Tablo III, 7 hücre, 140 UE):** En yüksek RSRP'ye göre ağ throughput'u +%5,7, yük dengeleme +%23, hücre kenarı UE hızı +%231.

## Eleştirel notlar
1. **Sonuç ölçütü çok sınırlı:** Laboratuvar sonucu yalnız "hangi hücreye geçti" (20/20). Throughput ve video oynatma karşılaştırması anlatılıyor ama sayı verilmiyor (Böl. V).
2. **Baseline zayıf:** Yalnız en yüksek RSRP kuralı (varsayılan, ayarsız). Yük farkında klasik bir yöntem (ör. CIO ile MLB) yok.
3. **Bilgi asimetrisi:** xApp hücre yükünü ve UE hızlarını görüyor; baseline yalnız RSRP'yi.
4. **RL ayrıntısı yok:** GNN + RL modelinin eğitimi, ödülü, verisi bu bildiride anlatılmıyor (Orhan ve ark. 2021'e atıf; havuzda H128, B).
5. Simülatör belirtilmiyor ("RAN Simulator"); "yük dengeleme +%23" ölçütünün tanımı yok.

## Sorular + Cevaplar
**S1: Bu, "gerçek yığında RL ile HO" yapılmış demek mi? Boşluğumuz kapanıyor mu?**
C: Gerçek bir 5G RAN'da RIC üzerinden öğrenmeye dayalı HO kontrolü yapılmış. Ama kontrol edilen şey **hedef hücre**; A3 parametreleri değil. Bizim boşluk ifademiz ("gerçek yığında standart A3 parametrelerini RL ile ayarlayan çalışma bulamadık") bu çalışmayla çelişmiyor; aksine "gerçek yığın çalışmaları doğrudan karar veriyor" örüntüsünü güçlendiriyor.

**S2: RQ2'de nasıl kodladık?**
C: Doğrudan karar ailesi; sabit baseline ayarsız (en yüksek RSRP); MSE ve uyarlamalı klasik yok; 20 deneme (tekrar sayısı belli) ama belirsizlik gösterimi yok; bilgi asimetrisi bayrağı.

**S3: Bizim için anlamı?**
C: (1) Related Work E'de (platformlar) ticari 5G RAN üzerinde bir RIC örneği olarak anılabilir. (2) RIC kararı gecikirse varsayılana dönen zamanlayıcı tasarımı, gerçek yığında güvenli kontrol için iyi bir örnek.

## Tam metin analizi (2026-10-27)
| Alan | Değer |
|---|---|
| problem_turu | HO hedef seçimi (yük dengeleme), O-RAN xApp |
| platform | laboratuvar: H3C 5G RAN + hafif 5G çekirdek + Smart Edge Open (Intel) Near-RT platform; ayrıca 7 hücreli RAN simülatörü |
| gercek_yigin | evet (ticari 5G RAN, 3 RRU, 3,3–3,6 GHz) |
| kontrol_edilen | HO hedef hücresi (E2 CONTROL); A3 parametresi değil |
| ogrenici | GNN + RL (Orhan ve ark. 2021); eğitim ayrıntısı yok |
| hucre_ue | lab: 3 hücre, 1 AGV + birkaç sabit UE; sim: 7 hücre, 140 UE |
| hiz | AGV ≈1,6 m/s |
| hizli_sonumleme | gerçek kanal (lab) |
| olcum_gurultusu_l3 | gerçek ölçüm (lab) |
| baseline_listesi | en yüksek RSRP (varsayılan) |
| sabit_baseline_ayarli | hayir |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | lab: 20/20 C hücresine (klasik 20/20 B); sim: throughput +%5,7, yük dengeleme +%23, kenar UE hızı +%231 (Tablo II–III) |
| tohum_ga | 20 deneme (lab); belirsizlik yok |
| kod_acik | hayir |
| rq | RQ1, RQ4 |
