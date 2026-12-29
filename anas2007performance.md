---
bibkey: anas2007performance
baslik: "Performance Analysis of Handover Measurements and Layer 3 Filtering for UTRAN LTE"
okuma: tam-metin
rq: [3]
oncelik: B
tarih: 2026-12-24
dogrulama: tam-metin okumasi
---

# anas2007performance

## Tek cümlede
Sönümlemeyi ve kestirim hatasını ayrı ayrı ekleyip ölçüm bandının ve L3 filtrenin (doğrusal / dB) HO sayısına etkisini ölçüyor; hız 3, 30, 120 km/h.

## Sayılar ve konumları
- Sistem simülatörü (ELIISE), 8 site × 3 sektör, ISD 500 m, gölgeleme 8 dB / 50 m, sönümleme TU 20 dal (Tablo 1). HO: marj 2 / 4 / 6 dB; TTT yok; T_m 150 ms (Tablo 2).
- Ölçüm hatası N(0, σ²) dB, L3'ten önce; 6 PRB'de σ = 0.8 dB, 50 PRB'de 0.35 dB (§II-C, Şekil 4).
- 3 km/h'de bant 1.25 → 10 MHz: HO sayısı ≈ %30 az; 120 km/h'de önemsiz (Şekil 6). Daha uzun L3 süzme aynı kazancı veriyor, CIR'dan ≈ 2 dB kaybettiriyor (Şekil 7).
- Doğrusal ve dB süzme neredeyse aynı (Şekil 8, 9).

## Sınırlılıklar
RLF, HOF ve ping-pong oranı yok; TTT yok; tohum / güven aralığı yazılmıyor; gölgeleme siteler arasında ilintisiz.

## Bize ilgisi
Ölçüm zincirimizin (sönümleme + ayrı hata + L3) doğrudan emsali; ölçüm bandının düşük hızda önemli olduğunu gösteriyor. Bkz. `makale_notlari/12_sonumleme_olcum_hatasi_dayanagi.md`.
