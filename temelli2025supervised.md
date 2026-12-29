---
bibkey: temelli2025supervised
baslik: "Supervised Learning-Based Parameter Configuration for Cell-Pair-Specific Mobility Robustness Optimization"
okuma: tam-metin
rq: [1, 2, 3]
oncelik: A
tarih: 2026-10-27
dogrulama: tam-metin okumasi
---

# temelli2025supervised

## Tek cümlede
Nokia Standards ve TU München'den bir PIMRC 2025 bildirisi (6 sayfa). Bir MLP sınıflandırıcı, baz istasyonlarının konum ve azimutundan bir hücre çifti için HO'nun "erken / geç / başarılı" olma olasılığını tahmin ediyor. Bu tahminle ızgara aramasıyla **hücre çifti başına HOM'un başlangıç değeri** seçiliyor (SL-MRO). Böylece klasik sezgisel MRO'nun (H-MRO) yakınsama süresi ve başlangıç değerine bağımlılığı ortadan kalkıyor. TTT ağ genelinde sabit.

## Bize ilgisi
- **Çekirdeğe alındı (A).** Parametre ailesi (HOM), öğrenmeye dayalı (denetimli; RL değil) ve RQ2 için iyi bir baseline seti var:
 - **Ağ geneli sabit HOM:** 0 / 3 / 8 dB (FNW). Yalnız üç değer, yani **kısmen ayarlı**.
 - **Sezgisel MRO** (H-MRO; 1 dB adım, 1 s KPI periyodu), üç başlangıç değeriyle. En iyi başlangıçla (8 dB) kıyaslanıyor. Klasik uyarlamalı baseline, "ayarlı" sayılabilir.
- **Bulgu (Tablo III):** Hücre çiftine özgü ayar (H-MRO(8 dB), SL-MRO), ağ geneli en iyi sabitten (FNW(8 dB)) daha az mobilite sorunu veriyor. Fark büyük ölçüde **yanlış hücreye HO** (HWC) sorunundan geliyor:
 - FNW, HWC'yi 0,87/UE/dk'nın altına indiremiyor (en iyi FNW(3 dB)).
 - Hücre çiftine özgü yöntemler 0,20'nin altına indiriyor (0,14–0,19).
 - Toplamlar (TEH + PPH + HWC + TLH; **bizim hesabımız**, tablodaki sayılardan): FNW(8) ≈1,97; H-MRO(8) ≈1,16; SL-MRO_F ≈1,32; SL-MRO_H ≈1,29.
 - Bu, benzaghta2026'daki "kazancın büyük kısmı hücre başına kalibrasyondan" bulgusuyla uyumlu: **Mekânsal kalibrasyon** önemli.
- **Zaman uyarlaması değil:** SL-MRO bir **başlangıç yapılandırması** öneriyor; çalışma sırasında değiştirmiyor. Yazarların kendi tablosu (Tablo IV) bunu "çevrimiçi eğitim maliyeti yok" diye avantaj olarak sunuyor.
- **H-MRO'nun zayıflığı (Şekil 5):** Açgözlü (greedy) olduğu için yerel minimuma takılabiliyor. H-MRO(0 dB) ve H-MRO(3 dB) optimumun belirgin üstünde kalıyor. Bizim "kural tabanlı MRO" baseline'ımızın da başlangıca duyarlı olabileceğini gösteriyor.

## Eleştirel notlar
1. **Tek kısa koşu:** Simülasyon 60 s (2 s ısınma), 320 UE (Tablo I). Tohum, tekrar, güven aralığı yok. Yazarlar daha uzun simülasyonun hesaplama nedeniyle pratik olmadığını belirtiyor (Böl. III).
2. **Sabit ızgara kaba:** Yalnız 0/3/8 dB. Hücre çifti başına en iyi sabit (ör. tam aramayla) yok; bu, SL-MRO'nun bulmaya çalıştığı şeyin üst sınırı olurdu.
3. **TTT sabit**, değeri yazılmamış. Hızlı sönümleme belirtilmiyor (sistem seviyesi simülatör, Pedersen ve ark. 2024'e atıf).
4. **Tablo III sütun sırası:** pdftotext çıktısında sayılar satır satır okundu. Bu sıra metindeki ifadelerle tutarlı (FNW HWC ≥0,87; hücre çifti yöntemleri <0,20; TLH 0,69–0,97). Yine de makaleye sayı girecekse PDF'te görsel olarak kontrol edilmeli.

## Sorular + Cevaplar
**S1: Bu çalışma "öğrenme, ayarlı sabitten iyi" mi diyor?**
C: Kısmen. Hücre çifti başına ayar (öğrenilmiş ya da MRO ile bulunmuş), ağ geneli en iyi sabitten iyi. Ama bu "zamanla uyarlama" değil; mekânsal kalibrasyon. SL-MRO'nun H-MRO'ya üstünlüğü yalnız yakınsama süresinde; nihai performans benzer.

**S2: RQ2'de nasıl kodladık?**
C: Sabit baseline "kısmen" (üç ağ geneli değer), uyarlamalı klasik "ayarlı" (en iyi başlangıçlı H-MRO), MSE yok, tohum ve belirsizlik yok.

**S3: Bizim için anlamı?**
C: (1) Baseline setimizde "ağ geneli en iyi sabit" ile "hücre başına en iyi sabit" ayrı olmalı. (2) Kural tabanlı MRO baseline'ı birkaç başlangıç değeriyle çalıştırılmalı; tek bir başlangıç zayıf baseline olabilir. (3) Bizim iki hücreli senaryoda hücre çifti tek; bu çalışmanın ana kazanç kaynağı (HWC, üçüncü hücre) bizde yok. Bu, bizim senaryoda kazanç payının küçük olabileceğinin bir başka işareti.

## Tam metin analizi (2026-10-27)
| Alan | Değer |
|---|---|
| problem_turu | MRO: hücre çifti başına HOM başlangıç yapılandırması |
| platform | sistem seviyesi simülatör (Nokia; Manhattan ızgarası) |
| gercek_yigin | hayir |
| kontrol_edilen | hücre çifti HOM (−6..9 dB, 1 dB adım); TTT ağ geneli sabit |
| ogrenici | denetimli (MLP sınıflandırıcı) + ızgara arama |
| hucre_ue | 16 site × 2 sektör = 32 hücre; 320 UE (Tablo I) |
| hiz | %25 düşük (0–20 km/h), %50 orta (0–60), %25 yüksek (110–130) |
| hizli_sonumleme | belirtilmiyor |
| olcum_gurultusu_l3 | L3 filtreli RSRP (Denk. 1); filtre katsayısı yok |
| baseline_listesi | ağ geneli sabit HOM 0/3/8 dB; H-MRO (başlangıç 0/3/8 dB) |
| sabit_baseline_ayarli | kismen (3 değer) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | evet, en iyi başlangıçla (H-MRO 8 dB) |
| kazanc_ozeti | SL-MRO ≈ en iyi H-MRO; hücre çifti yöntemleri HWC'yi <0,20/UE/dk'ya indiriyor, FNW ≥0,87 (Tablo III, Şekil 5) |
| tohum_ga | yok (tek 60 s koşu) |
| kod_acik | hayir |
| rq | RQ1, RQ2, RQ3 |
