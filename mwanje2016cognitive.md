---
bibkey: mwanje2016cognitive
baslik: "Cognitive Cellular Networks: A Q-Learning Framework for Self-Organizing Networks"
okuma: tam-metin
rq: [1, 2]
oncelik: B
tarih: 2026-12-03
dogrulama: tam-metin okumasi
---

# mwanje2016cognitive

## Tek cümlede
IEEE TNSM 2016 (Nokia / TU Ilmenau, 14 sayfa). QMRO, hücrenin ortalama hızına göre (Hys, TTT) seçiyor. Güncelleme anlık ödülle ve eylem durumu değiştirmiyor, yani fiilen bir bağlamsal haydut; üç aşamalı arama bitince ayar dondurulup hız durumu başına sabit bir tablo kalıyor. Sonuçta sabit referansa "eşdeğer", yalnız hızların geniş dağıldığı 120 km/h'de biraz daha iyi (yalnız şekilde, istatistik yok).

## Çıkarım
| Alan | Değer | Konum |
|---|---|---|
| Ortam | Nokia Bell Labs + IKR tabanlı C++ LTE sistem simülatörü; 7 × 3 = 21 hücre, ISD 500 m, wrap-around | Böl. IV, Şekil 3 |
| Ölçüm / HO modeli | A3; L1 100 örneklik ortalama (200 ms); L3 katsayı 6; RLF T310 ile; PP süresi 5 s | Böl. IV-B, V-A |
| Hareketlilik | 5 senaryo 3 / 10 / 30 / 60 / 120 km/h; hızlar ±%40 değişiyor; 120 × 200 s | Böl. IV-C, V-E, Tablo IV |
| State | Hücre ortalama hızı, 13 bant (hız bilindiği varsayılıyor) | Tablo III, Böl. V-C1 |
| Action | 143 (Hys 0–6 dB × TTT; metinde 11 diyor, 12 değer listeliyor) | Böl. V-C2 |
| Reward | −(0.2·P + 0.3·F_E + 0.5·F_L) / NH; erken RLF yoksa w = (0.4, 0, 0.6) | Denk. 9, Böl. V-C3 |
| Öğrenici | İşbirlikçi Q-learning, **anlık ödül** (Denk. 8); R1–R3 araması; öğrenme sonunda ayar donduruluyor | Böl. V-C, V-D, Alg. 2 |
| Baseline | Ref: Tablo III'teki "best static settings" (aralık; sabit hızlı taramalardan tahmin) | Böl. V-E, Tablo III |
| Ayarlı mı? | Kısmen | — |
| Ana sonuç | Sonunda Ref'e "eşdeğer"; 120 km/h'de ≈ −0.1 HOAP (≈ %6 iyi); öğrenme sırasında HOAP ≈ 2.5 kat kötü (≈, şekilden) | Böl. V-E, Şekil 8–9 |
| İstatistik | Yok; sayı yok | — |
| Kod / veri | Yok | — |

## Sınırlılıklar
- Fiilen durum başına arama (bandit). Referans belirsiz ve senaryo için taranmamış.
- Sonuçlar yalnız şekilde. Ağırlıklar öznel ve duruma göre değişiyor.
- Hız bilgisi ve "kapsama sorunu yok" varsayımı.

## Bize ilgisi
- F2: hız durumuna göre tablo, iyi bir sabite karşı yalnız hızların çok değiştiği yerde küçük fark (işaret, kanıt değil).
- D2'deki bandit / tek seferlik seçim ucunun literatürdeki örneği.
- Şekil 5: en iyi ayar hıza göre değişiyor (D12 güçlü rakip); düşük TTT'ler ayırt edilemiyor (A22 ile tutarlı).
- Yerinde keşif maliyeti; testbed eğitimi için surrogate ön eğitimini destekliyor.
- Rehberli okuma: `sentez/rehberli_okuma_birebir.md` #60.

## Atıf için önerilen cümle (İngilizce)
> Mwanje et al. [mwanje2016cognitive] learn hysteresis and TTT per cell-speed state with a Q-learning update on the immediate reward, so that the search ends in a fixed per-state table; after learning it becomes equivalent to the static reference and is better only at 120 km/h, where user speeds vary widely, with results shown only in figures and without statistics.

## Snowballing adayları
- Mwanje & Mitschele-Thiel, ISCC 2014 (ref. [13]; QMRO bildirisi, H584) ve PIMRC 2013 (ref. [14]; QLB, H574). Bu sürümle birleştirilmiş.
- Lorca & Sierra, LTE'de basit hız kestirimi, IFIP WD 2013 (ref. [32]); hız kestirimi için.
- Jansen ve ark. 2010/2011, ağırlıklı performansa dayalı HO parametre optimizasyonu (ref. [27]–[28]); jansen2010handover kaynakçamızda.
