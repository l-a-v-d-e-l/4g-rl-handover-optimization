---
bibkey: lee2025velocity
baslik: "Velocity-Aware Handover Optimization Based on O-RAN Architecture"
okuma: tam-metin
rq: [2, 4]
oncelik: elendi (X3)
tarih: 2026-10-27
dogrulama: tam-metin okumasi
---

# lee2025velocity

## Tek cümlede
ETRI'den (Kore) 2 sayfalık bir kavram bildirisi (IEEE ICTC 2025, s. 699–700). O-RAN'da bir rApp, O1 üzerinden topladığı istatistiklerle bir hız eşiği ve hız bandına özgü HO parametreleri (CIO, TTT, histerezis) üretiyor. Bir xApp ise eşiği aşan UE'lere bu parametreleri E2 üzerinden **UE başına** uyguluyor.

## Bize ilgisi
- **Elendi (X3: nicel değerlendirme yok).** Bildiride deney, simülasyon, sayı ya da şekilden okunan bir sonuç yok. Yalnız mimari şekli (Şekil 1) ve "beklenen faydalar" listesi (Böl. IV) var.
 - Yazarlar doğrulamayı gelecek işe bırakıyor: Çerçeveyi "NS-3 tabanlı O-RAN simülatörlerinde" gerçekleyip kazançları nicel olarak doğrulamayı planlıyorlar (Böl. IV).
 - RL de yalnız gelecek iş olarak anılıyor: Politikanın gözlenen sonuçlara göre otonom iyileştirilmesi (Böl. IV).
- **Boşluk iddiasına etkisi:** Bu bildiri, "gerçek yığında RL ile A3 parametresi ayarlayan çalışma bulamadık" iddiamızı **zayıflatmıyor**. Gerçek yığın yok, RL yok, değerlendirme yok.
 - Ama fikir olarak bize yakın: A3 parametrelerinin O-RAN üzerinden çalışma sırasında, UE başına değiştirilmesi (Böl. III-B: "real-time adaptation of Event A3 thresholds").
 - Bu, parametre ayarı ailesinin O-RAN'da uygulanabilir görüldüğünü gösteren bir işaret. Protokol gereği (X3) Related Work'te atıf almaz; ileride değerlendirmeli bir sürümü çıkarsa yeniden bakılmalı.
- **Yöntemin ayrıntıları (yalnız tasarım):**
 - rApp: Hız eşiği, MRO sorunu görülmeyen UE'ler ayrılarak belirleniyor. Parametre kombinasyonları "regresyon modelleri ya da basit ML (karar ağacı, k-means)" ile türetiliyor (Böl. III-A). Hangisinin kullanıldığı belirtilmiyor.
 - xApp: Eşik etrafında histerezis bölgesi var (parametrenin sık sık değişmesini önlemek için). UE yavaşlayınca, ayarlanabilir bir gecikmeden sonra varsayılan parametreler geri yükleniyor (Böl. III-B).
- **Bizim için küçük bir tasarım notu:** "Parametre değişikliğinde salınımı önlemek için eşik histerezisi ve geri dönüş gecikmesi" fikri, eylemlerin sık değişmesine karşı bir önlem olarak not edilebilir. Kanıt değil, yalnız öneri.

## Sorular + Cevaplar
**S1: Bu çalışma "gerçek O-RAN'da HO parametresi ayarlayan bir çalışma" sayılır mı?**
C: Hayır. Bir mimari önerisi; hiçbir platformda gerçeklenmemiş. Yazarlar NS-3 tabanlı simülasyonu bile gelecek iş olarak yazıyor (Böl. IV).

**S2: RL kullanıyor mu?**
C: Hayır. Politika üretimi için regresyon ya da basit ML öneriliyor (Böl. III-A); RL yalnız gelecek iş (Böl. IV).

**S3: Neden çekirdek değil, hatta neden elendi?**
C: Protokolün X3 ölçütü: nicel değerlendirme içermeyen pozisyon/vizyon yazıları dışlanır. Bildiride hiçbir sayısal sonuç yok.

**S4: Bize yine de bir faydası var mı?**
C: Var, ama küçük. Fikrimizin (A3 parametrelerini çalışma sırasında değiştirmek) O-RAN topluluğunda doğal görüldüğünü gösteriyor. Ayrıca parametre salınımına karşı eşik histerezisi önerisi var. Makalede atıf almaz.

## Tam metin analizi (2026-10-27)
| Alan | Değer |
|---|---|
| problem_turu | MRO: hız bandına göre UE başına HO parametresi (CIO, TTT, histerezis) |
| platform | yok (yalnız mimari; NS-3 O-RAN simülasyonu gelecek iş) |
| gercek_yigin | hayir |
| kontrol_edilen | UE başına CIO, TTT, histerezis (E2 ile, xApp) |
| ogrenici | yok (regresyon / basit ML önerisi; RL gelecek iş) |
| hucre_ue | belirtilmiyor |
| hiz | belirtilmiyor (yalnız "hız eşiği") |
| hizli_sonumleme | yok |
| olcum_gurultusu_l3 | yok |
| baseline_listesi | yok |
| sabit_baseline_ayarli | hayir |
| mse_karsilastirma | hayir (3GPP MSE anılmıyor) |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | sayı yok; yalnız beklenen faydalar (Böl. IV) |
| tohum_ga | yok |
| kod_acik | hayir |
| rq | RQ2, RQ4 (yalnız bağlam) |
