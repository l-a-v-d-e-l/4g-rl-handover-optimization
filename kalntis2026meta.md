---
bibkey: kalntis2026meta
baslik: "Meta-Learning-Based Handover Management in NextG O-RAN"
okuma: tam-metin
rq: [3, 4]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# kalntis2026meta

## Tek cümlede
Telefónica'nın ülke çapı verisiyle (13.5K hücre, 40M kullanıcı) geleneksel HO (THO) ve koşullu HO (CHO) sorunlarını analiz edip, hücre hazırlama/ilişkilendirme/HO türü seçimini ortak bir çevrimiçi öğrenme problemi olarak kuran ve meta-öğrenici (CONTRA, evrensel pişmanlıksız) ile O-RAN xApp'i olarak çözen; 3GPP eşik tabanlı THO/CHO ve REINFORCE/DQN/PPO baseline'larına karşı değerlendiren çalışma (arXiv 2512.22022v1, 2025).

## Bize ilgisi
İki yönden önemli: (1) gerçek ağ istatistikleri — medyan HOF oranı ~%0.08, HO gecikmesi ~62 ms (15:00 tepe), frekanslar arası HO'larda HOF ×2.4 (%0.26 vs %0.11); hareketlerin %20'sinde SINR 1 s içinde ≥%100 değişiyor (Böl. IV) — gerçek kanalın hızlı dalgalandığı kanıtı; ANCAK bu SINR için (girişim + sönümleme). Aynı bölümde RSRP'nin (A3'ün kullandığı ölçüm) çok daha kararlı olduğu belirtiliyor: orta hızlı hareketlerin %20'sinde RSRP 1 s'de >%4 değişiyor (Böl. IV-A). Ayrıca SINR değişkenliği hızla artmıyor (<3.5 GHz). A17 için destek dolaylı; RSRP dalgalanması için doğrudan kanıt değil (2026-10-24 kontrolü). (2) RQ5: PPO dahil RL baseline'ları açıkça zayıf bulunuyor — RL'ler tek geçişte negatif/düşük fayda; gerçek SINR senaryosunda 2k/500/500 bölüm sonra bile REINFORCE/DQN/PPO CONTRA'nın %54.9/%52.6/%76.6'sına ulaşıyor (Böl. VIII-C) — RL'in örnek verimsizliği ve tekrarlı erişim gerektirmesi argümanı (benzaghta2026'daki PPO'nun BO'dan ~2–233× fazla iterasyon istemesi bulgusuyla tutarlı; Tablo III). Dikkat: RL baseline'ları yazarlarca başka görevlerden uyarlanmış (adil olmayabilir); değerlendirme yine kitle kaynaklı SINR tabanlı simülasyon; A3/TTT doğrudan ayarlanmıyor ama 3GPP CHO (CL, TTT) eşik baseline'ları var. Kod GitHub'da (github.com/MikeKalnt/...). Künye: IEEE JSAC 2026; okunan sürüm arXiv 2512.22022v1. RL baseline'larının durumu yalnızca geçmiş SINR'ler (hız vb. bilerek dışarıda), eylem uzayı sıkıştırılmış (2J); yazarlar RL'e 'tekrarlı erişim' verildiğini belirtiyor (Böl. VIII-C). 3GPP baseline'larında TTT slot cinsinden (2, 8 slot).

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | ortak THO/CHO orkestrasyonu: ilişkilendirme + CHO hücre hazırlama + HO türü seçimi |
| platform | operatör verisi (analiz) + kitle kaynaklı SINR tabanlı simülasyon |
| gercek_yigin | veri gerçek; kontrol simülasyon (O-RAN xApp tasarımı) |
| kontrol_edilen | UE-hücre ilişkilendirmesi, CHO hazırlık kümesi, HO türü |
| ogrenici | meta-öğrenme (OGD uzmanları + meta-öğrenici), dinamik pişmanlık garantili |
| hucre_ue | oynak senaryo ve gerçek: 100 hücre (20 site), 160 km², 73k ölçüm; regret için I=20, RL kıyası I=100 |
| hiz | kitle kaynaklı hareketlilik |
| hizli_sonumleme | gerçek ölçülen SINR (1 s); oynak senaryoda [0,30] dB, 10 slotta bir değişim |
| olcum_gurultusu_l3 | uygulanamaz |
| baseline_listesi | 3GPP THO (TTT) ve CHO (CL, TTT) eşik tabanlı; REINFORCE, DQN, PPO; Oracle |
| sabit_baseline_ayarli | kısmen (birden çok 3GPP (CL, TTT) konfigürasyonu, en iyisi raporlanıyor) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | Oynak senaryoda en iyi 3GPP CHO'ya göre dinamik pişmanlık %89.5 düşük; RL'ler çok bölüm sonra CONTRA'nın %54.9 (REINFORCE), %52.6 (DQN), %76.6 (PPO) faydasına ulaşıyor (Şekil 14-18) |
| tohum_ga | belirtilmiyor |
| kod_acik | evet (GitHub) |
| rq | RQ4,RQ5 |

