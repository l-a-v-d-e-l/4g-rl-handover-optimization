---
bibkey: tsampazi2025pandora
baslik: "PandORA: Automated Design and Comprehensive Evaluation of Deep Reinforcement Learning Agents for Open RAN"
okuma: tam-metin
rq: [4, 5]
oncelik: A
tarih: 2026-10-21
dogrulama: tam-metin okumasi
---

# tsampazi2025pandora

## Tek cümlede
Northeastern/Dell'in DRL ajanlarının O-RAN xApp'i olarak otomatik eğitimi, paketlenmesi ve Colosseum'da (srsRAN/SCOPE + SDR + kanal emülatörü) test edilmesi için PandORA çerçevesini sunan; dilimleme/zamanlama kontrolü yapan 23 xApp'i indirim faktörü, eylem uzayı, mimari (PPO/DDPG vb.), ödül tasarımı ve karar zaman ölçeği açısından karşılaştıran çalışma (IEEE TMC; arXiv 2407.11747v2).

## Bize ilgisi
HO değil; RQ4 ve RL tasarım kararları için yöntem referansı. Önemli bulgular: (1) karar zaman ölçeği (RAN kontrol zamanlayıcıları) performansı büyük ölçüde değiştiriyor — daha ince karar aralığı mMTC'yi ~%56, eMBB throughput'unu ~%99'a kadar artırıyor (Özet) — yani RL'in 'ne sıklıkla eylem aldığı' sonuçta belirleyici; bizim PPO'nun A3 parametresini hangi periyotla güncellediği tasarım tartışmasına bağlanabilir; (2) ödül tasarımı dilimler arası rekabeti belirliyor; (3) hareketlilikte iki ayrı xApp tek ortak xApp'ten ~%16 daha iyi eMBB throughput'u (Şekil 16-17). Eğitim verisi açık (8 GB, 89 saat Colosseum KPM). Sınırlılık: sabit/sezgisel baseline ile karşılaştırma ağırlıklı değil (DRL varyantları arası); medyan değerler, GA yok; dilim başına 2 UE ile küçük ölçek; çoğu deney durağan UE. EK (kontrol 2026-10-25): (1) γ-ABLATION VAR (Böl. 5.1): PPO ajanları γ ∈ {0.5, 0.99} ile eğitiliyor; eMBB throughput'unda γ = 0.5 (anlık ödül ağırlıklı) daha iyi; mMTC'de ise en iyi 'Slicing 0.99' — yani en iyi γ dilime/amaca göre değişiyor ve eMBB–mMTC arasında ödünleşim var. Bizim γ-ablation önerimiz için doğrudan bir örnek. (2) RAN kontrol zamanlayıcı setleri (Tablo 5): Set 1 = DU raporu 1 s, KPM log 250 ms, eylem güncelleme 250 ms; Set 2 = hepsi 250 ms; Set 3 = hepsi 100 ms. (3) In-sample değerlendirme Konum 1'de (eğitim verisinin toplandığı yer), tüm UE'ler durağan, >38 saat deney; medyan + 'çoklu tekrarların ortalaması'; out-of-sample değerlendirme Böl. 6'da farklı konumda. (4) DQN varyantları γ = 0.95 ile (Şekil 8-9). Yayın: IEEE TMC (kabul notu, 2024).

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | RAN dilimleme ve zamanlama DRL xApp tasarım değerlendirmesi (HO değil) |
| platform | Colosseum (SDR + MCHEM) + OpenRAN Gym/SCOPE (srsRAN) + near-RT RIC |
| gercek_yigin | evet (srsRAN yazılım yığını, SDR; kanal emüle) |
| kontrol_edilen | dilim PRB payları, dilim zamanlayıcısı, karar zaman ölçeği |
| ogrenici | 23 DRL varyantı (PPO ağırlıklı; farklı gamma, eylem uzayı, hiyerarşi) |
| hucre_ue | in-sample: tek BS, 3 dilim x 2 UE; veri seti 7 BS/42 UE |
| hiz | çoğunlukla durağan; mobil senaryolar (Tablo 10) |
| hizli_sonumleme | evet (Colosseum kanal emülasyonu) |
| olcum_gurultusu_l3 | gerçek PHY ölçümleri |
| baseline_listesi | DRL varyantları arası; sabit politika karşılaştırması sınırlı |
| sabit_baseline_ayarli | hayir |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | İnce karar zaman ölçeğiyle mMTC ~%56, eMBB throughput ~%99'a kadar iyileşme; hareketlilikte 2 xApp tek xApp'e göre eMBB +~%16 (Şekil 16-17) |
| tohum_ga | çoklu tekrar, medyan; GA yok |
| kod_acik | evet (OpenRAN Gym, veri seti açık) |
| rq | RQ4,RQ5 |

