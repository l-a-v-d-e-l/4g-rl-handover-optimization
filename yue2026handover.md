---
bibkey: yue2026handover
baslik: "Handover-risk-cue-assisted discrete A3 control for low-mobility multi-cell networks"
okuma: tam-metin
rq: [1, 3]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# yue2026handover

## Tek cümlede
Düşük hızda (1/3/6 m/s) 25 BS'lik 5x5 ızgarada, 63 eylemli (7 TTT x 9 HOM) ayrık DRL ile A3 TTT/HOM ayarı; kural tabanlı 'HO risk ipucu' durum girdisi + zayıf kapsama zorunlu HO (WCFH) emniyeti; tek sabit A3 (TTT 1000 ms, HOM 0.2 dB) ve DDQN/D3QN/CPPO ile karşılaştırma (Computer Networks 2026).

## Bize ilgisi
Bizim rejimimize (düşük hız, hızlı sönümleme yok, ölçüm gürültüsü/L3 yok — Böl. 3.2.1, 4.3.7) en yakın RL-TTT/HOM işi ve son derece temkinli raporlanmış. Kritik noktalar: (1) FTH baseline'ı keyfi tek nokta (1000 ms, 0.2 dB; Tablo 4) — ayarlı sabit baseline yok, FTH'nin PPHO'su 0.59 (Tablo 9) yani bilerek agresif; kazanç büyük olasılıkla 'kötü sabit değerden uzaklaşma' (kalibrasyon kazancı ile uyarlama kazancının ayrılmaması örneği); (2) güvenlikli denetleyici tamamlanan HO sayısını yarıya indiriyor (6 m/s: 1012 -> 485), oranlar HO başına — makale mutlak olay sayısı vermiyor; Tablo 9'dan hesapla (yaklaşık): 6 m/s ping-pong ~568 -> ~185, RLF ~41 -> ~2; 3 m/s ping-pong ~194 -> ~53 — mutlak sayılar da azalıyor, sonuç payda kaymasından ibaret değil; (3) yazarlar ablasyonda value-only/DDQN'in önerilen yöntemi eşleyebildiğini veya geçtiğini açıkça yazıyor (Böl. 4.3.7); (4) 5 tohum, Wilcoxon p=0.0625 (n=5 ile mümkün en küçük değer) — dürüst; (5) 'ns-3.38' adı geçse de radyo modeli kendi analitik formülleri (Denk. 8-14), LTE/NR protokol yığını yok; Algoritma 1'de hareket adımı dt=1 s, A3 değerlendirme aralığı 100 ms — zaman ölçeği tutarsız/belirsiz; gölgeleme delta~N(0,2) adım başına mı yeniden çekiliyor, ilinti mesafesi yok. Kod GitHub'da (URL metinde yok). Kontrol (2026-10-24): Sonuç bölümü ipucu etiketlerinin deterministik olduğunu, kural tabanlı one-hot ipucunun etiketleri birebir yeniden ürettiğini ve CatBoost'un gerekli olmadığını kabul ediyor; kanal 'yol kaybı + gölgeleme' (Böl. 4.3.7). Related Work'te 'düşük hızda RL kazancı ayarsız sabit baseline'a karşı raporlanıyor' örneği.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | HO parametre (TTT+HOM) ayarı + zorunlu HO emniyeti |
| platform | ns-3.38 (hareketlilik/kayıt) + Python 3.11 denetleyici; analitik yol kaybı |
| gercek_yigin | hayir |
| kontrol_edilen | TTT {100..3100 ms, 500 ms adım}, HOM {0.1..4.1 dB, 0.5 dB adım}; 63 eylem |
| ogrenici | değer tabanlı DQN (93-1275-1275-63), DDQN, D3QN, kategorik PPO; CatBoost ipucu |
| hucre_ue | 25 BS (5x5, ~833 m), konfigürasyon başına 10 UE |
| hiz | 1, 3, 6 m/s (ayrı ayrı) |
| hizli_sonumleme | hayir (açıkça dışarıda) |
| olcum_gurultusu_l3 | hayir (açıkça kapsam dışı) |
| baseline_listesi | FTH (1000 ms, 0.2 dB), adaptif sezgisel kural, value-only, DDQN, D3QN, CPPO, ablasyonlar |
| sabit_baseline_ayarli | hayir (başlangıç çifti, gerekçe yok) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | evet (basit kural, kararsız) |
| kazanc_ozeti | FTH'ye göre 3 m/s: PPHO 0.591->0.361, RLF 0.053->0.013, D_RSRP +3.87 dB; 6 m/s: 0.561->0.382, 0.041->0.005, +5.02 dB (Tablo 9); ipucu katkısı omurgaya bağlı, DDQN'de olumsuz (Tablo 8) |
| tohum_ga | 5 tohum (FTH karşılaştırması), 6 tohum (DRL); ort±SS; Wilcoxon p=0.0625 |
| kod_acik | evet (GitHub, URL verilmemiş) |
| rq | RQ1,RQ2,RQ3 |

