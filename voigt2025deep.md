---
bibkey: voigt2025deep
baslik: "A Deep Reinforcement Learning-Based Approach for Adaptive Handover Protocols (Voigt; Gu; Rost; SCC 2025)"
okuma: tam-metin
rq: [1, 2, 3]
oncelik: A
tarih: 2026-10-20
dogrulama: tam-metin okumasi
---

# voigt2025deep

## Tek cümlede
Vienna 5G SLS + QuaDRiGa ile Karlsruhe şehir merkezinde (5 makro BS) üretilen RSRP/SINR izleri üzerinde, doğrudan hedef BS'yi seçen (A3/TTT ayarlamayan) bir PPO ajanı eğitiyor; 50 km/h'de eğitilip 3/30/50 km/h'de test edilen ajanın tek bir değerlendirme izinde 3GPP protokolünden daha az HOF ve daha yüksek normalize veri hızı verdiğini raporluyor.

## Bize ilgisi
DÜZELTME: 14 Ekim listesindeki 'bize en yakın iş: PPO ile 3GPP karşılaştırması' tanımı yanıltıcı; PPO parametre değil doğrudan HO kararı (BS indeksi) veriyor (§IV-D). RQ2/RQ5 için zayıf kanıt örneği: Şekil 5 yalnızca 'one evaluation data set' (5 test rotasından biri) için; olay sayıları çok küçük (3GPP HOF 0/3/7, PPO PP 1/3/0) ve Γ farkı <1,5 puan; baseline tek, ayarlanmamış 3GPP konfigürasyonu (TTT 160 ms, Hys 1 dB, offset 2 dB); tohum/GA yok. A17: veriler Fourier ile 120 ms→10 ms enterpole edilip 2 s hareketli ortalama ile yumuşatılmış (§V-A) → hızlı sönümleme büyük ölçüde silinmiş. Kodu açık (GitHub) → yeniden üretilebilirlik açısından değerli; Stable-Baselines3 kullanıyor (bizimle aynı). Kontrol (2026-10-24): değerlendirme 5 test izinde yapıldığı söyleniyor (Böl. V-A) ama yalnızca biri gösteriliyor (Şekil 5); PPO hiperparametreleri Weights & Biases ile ayarlanmış (Böl. V-B, Tablo II), 3GPP baseline parametreleri ise literatürden sabit — ayar emeği asimetrik; ödül, UE'nin 'en güçlü BS'ye bağlı olmasını ödüllendiriyor (Böl. III-E), yani ajana 'en güçlü hücre' bilgisi ödül üzerinden veriliyor; eğitimde HOF/PP olursa bölüm baştan başlatılıyor.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | doğrudan HO kararı (hedef BS seçimi) |
| platform | Vienna 5G SLS + QuaDRiGa izleri (Karlsruhe, OSM) + Python ortamı |
| gercek_yigin | hayır |
| kontrol_edilen | hedef BS indeksi (A3/TTT yok) |
| ogrenici | PPO (SB3), 64-128-64 |
| hucre_ue | 5 makro BS, tek UE, 15 iz (10 eğitim/5 test) |
| hiz | eğitim 50 km/h; test 3, 30, 50 km/h |
| hizli_sonumleme | QuaDRiGa; ancak 2 s hareketli ortalama ile yumuşatılmış |
| olcum_gurultusu_l3 | 3GPP L3 yok; 2 s MA filtresi veriye uygulanmış |
| baseline_listesi | tek 3GPP A2/A3 protokolü (TTT 160 ms, Hys 1 dB, offset 2 dB) |
| sabit_baseline_ayarli | hayır (literatürden sabit) |
| mse_karsilastirma | hayır |
| adaptif_klasik_baseline | hayır |
| kazanc_ozeti | tek izde: 3GPP HOF 0/3/7, PPO HOF 0/0/0; PPO PP 1/3/0; Γ PPO ~99,85–99,95 vs 3GPP ~98,5–99,6 |
| tohum_ga | yok (tek iz gösterilmiş) |
| kod_acik | evet (GitHub kit-cel/HandoverOptimDRL) |
| rq | 1;2;5 |

