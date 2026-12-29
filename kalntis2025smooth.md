---
bibkey: kalntis2025smooth
baslik: "Smooth Handovers via Smoothed Online Learning"
okuma: tam-metin
rq: [3, 4]
oncelik: A
tarih: 2026-10-20
dogrulama: tam-metin okumasi
---

# kalntis2025smooth

## Tek cümlede
Bir Avrupa operatörünün ülke çapı 1 haftalık HO verisini (≈40M UE, >370k BS, günde >1.7 milyar HO) analiz edip HO gecikmelerinin RAT ve cihaz türüne bağlı olduğunu gösteren, ardından UE-BS ilişkilendirmesini geleceği bilmeden çalışan, dinamik pişmanlık garantili düzleştirilmiş çevrimiçi öğrenme (meta-öğrenici + uzmanlar, LDA) ile çözen çalışma (arXiv 2501.08099v1, 2025).

## Bize ilgisi
İki katkı: (1) gerçek ağ ölçüm bulguları (RQ4/arka plan): 4G/5G-NSA içi HO medyan gecikmesi ~50 ms, 3G'ye 400-950 ms, 2G'ye 750-1100 ms (Böl. III, Şekil 3); HOF artışı paket kaybıyla ilişkili (regresyonla, %1 HOF artışı -> %0.6 paket kaybı artışı). (2) RQ5 için RL'e alternatif: kuramsal garantili çevrimiçi öğrenme; yazarlar DRL HO yaklaşımlarının 'esasen sezgisellere dayandığını' savunuyor (Böl. II). Ancak problem doğrudan ilişkilendirme (A3 parametresi değil); değerlendirme simülasyon: kitle kaynaklı SINR ölçümleri + Gauss-Markov hareketlilik, 25 BS, 1000 UE. '×79.6 daha düşük HO maliyeti' kendi varyantına (LDA 2-norm) karşı — abartılı başlık; Max SINR'a göre throughput %4.4 düşük, toplam amaç %39-171 yüksek (Şekil 8). Standart A3/TTT baseline'ı yok, ping-pong doğrudan ölçülmüyor. EK (kontrol 2026-10-24): (1) ×67.7/×79.6, LDA'nın kendi HO maliyeti tanımıyla (UE/HO türüne özgü gecikme ağırlıklı A-normu) ölçülüyor; LDA 2-norm bu maliyeti optimize etmediği için kıyas tasarım gereği LDA lehine. (2) Böl. VII'de 'normalize kümülatif throughput tüm algoritmalarda aynı, throughput feda edilmiyor' deniyor; hemen ardından Max SINR'ın %4.4 daha yüksek throughput sağladığı yazıyor — iç gerilim. (3) Toplam amaçtaki %39/%171 farkı yazarların seçtiği γ'ya (5 / 20) bağlı; γ büyüdükçe HO maliyeti ağırlığı ve dolayısıyla fark büyüyor. (4) Gerçekçi senaryo: kitle kaynaklı SINR (saniyelik, konumlu), 25 BS (en çok verisi olan), 1000 UE, T = 10k slot, Gauss-Markov a = 0.5, hız 1-28 m/s; UE'ler hareket edince en yakın kayıtlı ölçümün SINR'ı kullanılıyor (yaklaşık; ayrıntı Böl. VII). (5) Paket kaybı regresyonu: HO'larda %1 artış -> paket kaybında %0.02, HOF'ta %1 artış -> %0.6 artış (kovaryatlar kontrol edilerek; Böl. III). Tohum/tekrar sayısı yazılmamış. Yayın yeri: yalnız arXiv (kaynaklar.bib).

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | doğrudan UE-BS ilişkilendirme (HO kararı) + ülke çapı HO ölçüm analizi |
| platform | operatör verisi (analiz) + kitle kaynaklı SINR tabanlı simülasyon (değerlendirme) |
| gercek_yigin | veri gerçek; kontrol simülasyon |
| kontrol_edilen | UE-BS ilişkilendirmesi (sürekli gevşetme + nicemleme) |
| ogrenici | düzleştirilmiş çevrimiçi öğrenme: OGD uzmanları + Hedge meta-öğrenici (LDA), dinamik pişmanlık sınırı |
| hucre_ue | sentetik 10 BS/100 UE; gerçekçi 25 BS/1000 UE |
| hiz | 1-28 m/s (Gauss-Markov) |
| hizli_sonumleme | gerçek ölçülen SINR (1 s çözünürlük) |
| olcum_gurultusu_l3 | uygulanamaz |
| baseline_listesi | Max SINR (önceki slot), LDA 2-norm, Random, Oracle |
| sabit_baseline_ayarli | hayir |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | HO maliyeti LDA 2-norm'a göre ×67.7-79.6 düşük; Max SINR'a göre thr -%4.4, toplam amaç %39 (gamma=5) / %171 (gamma=20) daha iyi (Şekil 8) |
| tohum_ga | belirtilmiyor |
| kod_acik | hayir |
| rq | RQ3,RQ4,RQ5 |

