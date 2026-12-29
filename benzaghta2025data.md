---
bibkey: benzaghta2025data
baslik: "Data-Driven Design of 3GPP Handover Parameters with Bayesian Optimization and Transfer Learning"
okuma: tam-metin
rq: [2, 3, 5]
oncelik: A
tarih: 2026-10-20
dogrulama: tam-metin okumasi
---

# benzaghta2025data

## Tek cümlede
Londra'daki gerçek bir 30 hücrelik şebekenin yerleşimini Sionna RT ray-tracing ile simüle edip A3-offset ve TTT'yi hücre başına (60 değişken) yüksek boyutlu Bayesian optimizasyonla (TuRBO) seçiyor; 3GPP set-1'e göre ping-pong'u %20–73 azaltıyor, hızlar arası aktarım öğrenmesiyle veri ihtiyacını düşürüyor.

## Bize ilgisi
RQ5 için 'RL'siz güçlü rakip': aynı parametreler (A3, TTT), öğrenme yerine kara-kutu BO, MDP yok. RQ2: baseline'lar 3GPP set-1/set-5 uç varsayılanları (ayarlanmamış); ama 'tek-eşik HD-BO' fiilen ağ genelinde ayarlanmış sabit ayar → hücre başına ayarın kazancı var (PP 3 km/h: %39,5→%32; 60 km/h: %14→%9; Şekil 2). RQ3: 3 km/h için ayarlanmış konfigürasyon 30 km/h'de ping-pong'u ~8× artırıyor (Şekil 3) → bu senaryoda (ray tracing kanalı) hıza özgü ayar önemli görünüyor; uyarlama sorusunun kanal ve senaryoya bağlı olduğunun örneği; ancak bizim ölçtüğümüz fark (tüm hızlar için ortak ayar vs hız başına ayar) raporlanmamış. Yürüme hızında bile ping-pong ~%32 (en iyi ayarla) → ray-traced sokak kanalında güçlü dalgalanma; TTT'nin işlevinin ortaya çıktığı rejim (A17). 'Real-world deployment' ifadesi abartılı: yerleşim gerçek, değerlendirme simülasyon. Seçilen optimal TTT değerleri raporlanmamış. Kontrol (2026-10-24): Künye IEEE PIMRC 2025; benzaghta2026data'nın (TMLCN) konferans öncülü — Şekil 2/3/4 dergi sürümündeki Şekil 3/4/6 ile aynı sonuçlar; dergi PPO ve UAV kısmını ekliyor. Şekil 3'teki '3 km/h ayarı 30 km/h'de ping-pong'u 8× artırıyor' sonucu için yazarların açıklaması ('yüksek hızlar zamanında HO için daha kısa TTT ister', Böl. IV-A) RLF'yi açıklar, ping-pong artışını açıklamaz — açıklama ile ölçüt uyuşmuyor.

## Tam metin analizi (2026-10-21)
| Alan | Değer |
|---|---|
| problem_turu | HO parametre optimizasyonu (çevrimdışı, site-özel) |
| platform | Sionna RT ray-tracing + sistem seviyesi simülasyon (gerçek Londra yerleşimi, 30 hücre) |
| gercek_yigin | hayır |
| kontrol_edilen | hücre başına A3-offset [−1, 3] dB ve TTT [40, 480] ms (60 değişken) |
| ogrenici | yüksek boyutlu BO (TuRBO, GP + Thompson örnekleme), aktarım öğrenmesi |
| hucre_ue | 30 hücre (10 site), 5 cadde üzerinde UE'ler (sayı yok) |
| hiz | 3, 30, 60 km/h (ayrı ayrı; ortak optimizasyon da var) |
| hizli_sonumleme | ray-tracing çok yollu (statik); zamansal sönümleme süreci belirsiz |
| olcum_gurultusu_l3 | L1 (40 ms × 5) + L3 IIR (200 ms) filtre tanımlı |
| baseline_listesi | 3GPP set-1 (3 dB/480 ms), set-5 (−1 dB/40 ms), tek-eşik HD-BO |
| sabit_baseline_ayarli | 3GPP setleri hayır; tek-eşik HD-BO = ağ geneli ayarlanmış sabit (dolaylı evet) |
| mse_karsilastirma | hayır |
| adaptif_klasik_baseline | hayır |
| kazanc_ozeti | set-1'e göre PP: tek-eşik %20 (3 km/h)–%57 (60 km/h), hücre başına %35–%73; RLF de düşüyor. Ortak-hız vs hız-başına farkı yok |
| tohum_ga | yok |
| kod_acik | yalnızca açık TuRBO deposu |
| rq | 2;3;5 |

