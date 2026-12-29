---
bibkey: kim2025cooperative
baslik: "Cooperative and Adaptive Load-Aware Handover Optimization in Heterogeneous Networks"
okuma: tam-metin
rq: [1, 2, 4]
oncelik: A
tarih: 2026-10-27
dogrulama: tam-metin okumasi
---

# kim2025cooperative

## Tek cümlede
Kore Üniversitesi'nden bir IEEE OJ-COMS 2025 makalesi (13 sayfa, açık erişim, CC BY 4.0). Her baz istasyonundaki bir ajan, çok amaçlı **Pareto Q-learning** ile CIO ve iletim gücünü (TXP) ayarlıyor (CALAHO). Değer ayrıştırmasıyla takım ödülü veriliyor; Pareto cephesinden ağ durumuna göre bir çözüm seçiliyor. Ayar yapmayan kümelerde TTT, hız ve kenar UE oranına göre bir **kural tablosundan** seçiliyor (Tablo 1). Değerlendirme NetSim'de (ticari simülatör).

## Bize ilgisi
- **Çekirdeğe alındı (A).** Parametre ailesi (CIO; TTT kural tabanlı), RL. O-RAN'a yerleştirme anlatılıyor (non-RT RIC'te eğitim, near-RT RIC'te karar, E2 ile parametre). Ama gerçek bir RIC ya da yığın yok.
- **RQ2 kodlaması:**
 - Sonuçlar, değerleri verilmeyen bir **"sabit HO parametreli referans modele"** göre normalize ediliyor (Şekil 11; referans = 1,0). Sabit baseline var ama ayarsız ve ayrıntısız.
 - Dört MRO yöntemi: QMRO (Q-learning MRO), LC-MRO (sezgisel, aşırı yüklü hücreye HO yasak), FMRO (bulanık Q-learning), AT-MRO (AHP-TOPSIS + Q-learning). Biri klasik uyarlamalı (LC-MRO), diğerleri öğrenici. Ayar emekleri belirtilmiyor.
 - Tohum ya da güven aralığı yok. Bir koşu 60 adım × 0,5 s = **30 s** (Tablo 2).
- **Hıza göre TTT tablosu (Tablo 1):** Düşük hız ve yüksek kenar oranında uzun TTT (512 ms), yüksek hız ve düşük kenar oranında kısa TTT (64 ms). Bu, yöntemin içine gömülü MSE benzeri bir kural. Katkısı ayrıca ölçülmemiş (ablation yok).
- **Sonuçlar (Böl. V-C, referansa göre):** HO −%25, PP −%41,9, RLF −%38,2 (HO oranı 0,75, PP 0,581, RLF 0,618). Ortalama MBS yükü 0,71. Ağ geneli SINR 8,59 dB (QMRO 7,43 dB).

## Eleştirel notlar
1. **Referans sabitin ayarı yok:** CIO, HOM ve TTT değerleri Tablo 2'de verilmiyor. "−%41,9 PP" gibi kazançlar bu belirsiz referansa göre.
2. **Ablation yok:** TXP kontrolü, CIO kontrolü ve TTT tablosunun ayrı katkıları ölçülmemiş. Kazancın ne kadarının TXP'den (parametre ayarı dışı) geldiği bilinmiyor.
3. **İç tutarsızlık:** Metin, SBS'lerde QMRO'nun ortalama SINR'ını 5,23 dB diyor (Böl. V-B); Şekil 8b'de ≈4,1 dB görünüyor (şekilden okuma, ≈).
4. **Çok kısa koşu ve istatistik yok:** 30 s, tek koşu (anlaşılan). Hızlar 15–50 m/s; Rayleigh sönümleme var; Doppler modellenmemiş (Böl. V).
5. "Testbed" ifadesi NetSim + NetSimGym için kullanılıyor; gerçek donanım ya da açık kaynak yığın değil.

## Sorular + Cevaplar
**S1: Bu çalışma bizim boşluk iddiamızı etkiler mi?**
C: Hayır. O-RAN mimarisine yerleştirme anlatılıyor ama değerlendirme ticari bir simülatörde (NetSim). Gerçek yığın ya da RIC yok.

**S2: RQ2'de nasıl kodladık?**
C: Sabit baseline ayarsız (değerleri verilmeyen referans), uyarlamalı klasik ayarsız (LC-MRO), MSE yok (yöntemin kendi TTT kuralı MSE benzeri ama baseline değil), tohum ve belirsizlik yok.

**S3: Bizim için anlamı?**
C: (1) Hıza göre TTT tablosu, bizim "MSE baseline" fikrine benziyor; bu kural tek başına ne kazandırıyor, sorusu bizde de sorulmalı. (2) Birden fazla kontrol değişkeni (CIO + TXP + TTT kuralı) olduğunda, ablation olmadan kazancın kaynağı bilinemez. simsek2015'teki dersin aynısı.

## Tam metin analizi (2026-10-27)
| Alan | Değer |
|---|---|
| problem_turu | yük farkında MRO: CIO + TXP (çok ajanlı); TTT kural tablosu |
| platform | NetSim + NetSimGym (ticari simülatör) |
| gercek_yigin | hayir |
| kontrol_edilen | CIO (−2..2 dB, 1 dB adım), TXP (MBS 42–46, SBS 20–24 dB); TTT 64–512 ms kuralla (Tablo 1–2) |
| ogrenici | Pareto Q-learning + değer ayrıştırma (çok ajanlı, tablo tabanlı) |
| hucre_ue | 5 MBS + 8 SBS; 60 UE (Tablo 2) |
| hiz | 15–50 m/s (Tablo 2) |
| hizli_sonumleme | Rayleigh (Tablo 2); Doppler yok |
| olcum_gurultusu_l3 | belirtilmiyor |
| baseline_listesi | sabit referans (ayrıntısız); QMRO, LC-MRO, FMRO, AT-MRO |
| sabit_baseline_ayarli | hayir (değerler yok) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | evet, ayarsız (LC-MRO) |
| kazanc_ozeti | referansa göre HO −%25, PP −%41,9, RLF −%38,2; MBS yükü −%19,6 (Özet, Böl. V) |
| tohum_ga | yok |
| kod_acik | NetSimGym açık (GitHub, ETRI); CALAHO kodu belirtilmiyor |
| rq | RQ1, RQ2, RQ4 |
