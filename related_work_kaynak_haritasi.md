# Related Work kaynak haritası (taslak v0.4, 2026-11-15)

Bu dosya, [related_work_en.md](related_work_en.md) taslağındaki her paragrafın ve sayının hangi nota ve hangi konuma dayandığını gösterir. Bir cümle değiştirildiğinde buradaki karşılığı da güncellenmeli.

**Genel kurallar (çalışma kuralları §1):**
- Atıflar yalnız `kaynaklar.bib`'deki bibkey'lerle. 53 çekirdek eserin hepsi bib'de (palas2021multi, simsek2015mobility ve 2026-10-27'de Xplore'dan eklenen 5 eser dahil); ebrahimzadehgonbadi2025novel yok ve atıf almıyor.
- Sayılar rehberli okuma kontrollerinden (2026-10-22/25). "≈" ile yazılanlar şekilden okunmuş değerler.
- "İlk / hiç yok" iddiası kullanılmadı; E bölümünün son paragrafı açık bir kapsam notu taşıyor.
- kumar2025advanced yalnız sayım içinde (MSE baseline'ı var) anılıyor. Sayıları kullanılmıyor (not: kalite uyarısı). *(v0.4: kumar2025'in EMSE'si alıntı kıyas olduğu için MSE sayımından çıktı (2026-11-15); taslakta artık atıf almıyor.)*
- **v0.4 (2026-11-15):** B bölümünün sayıları birleşik sayımdan: [rq2_sayim_2026-11.txt](rq2_sayim_2026-11.txt) (`python3 scripts/rq2_say_birlesik.py`). Yeni atıflar aday tablosundaki ([rq2_kodlama_aday.csv](rq2_kodlama_aday.csv)) çalışmalara; hepsi `kaynak.py bib` ile eklendi (Görev H). Aday çalışmalar tam metinden yalnız RQ2 alanları için hafif kodlandı (tek kodlayıcı); konumlar `kanit_konumu` / `ayarli_kanit` sütunlarından ve teslim raporu §3'ten.

---

## A. İki aile
| Cümle / iddia | Kaynak ve konum |
|---|---|
| Doğrudan karar ailesi ve örnekleri | [rq2_kodlama.csv](rq2_kodlama.csv) `aile=dogrudan`; ilgili notların "Tek cümlede" bölümleri |
| Parametre ayarı ailesi ve örnekleri | `aile=parametre`; colin: A2 eşiği (Böl. VI-B); cai (A3 TTT/Hys, Böl. III-B); farooq2024 (A2/A3/A5, Tablo II); kim2025 (CIO + TXP, Tablo 2); temelli (hücre çifti HOM, Böl. IV) |
| Kural tabanlı SON/MRO öncülleri | jansen (Böl. V, Şekil 4–5), nie (Böl. 3, Denk. 1), alhammadi (Böl. 3.2, Tablo 2), munoz (FLC), gannapathy (Denk. 6) |
| RL en yaygın paradigma (%46.5); TTT en sık hedeflenen parametre (HCP çalışmalarının %48.5'i) | parragavillamar Böl. V-I (not) |
| İki ailenin konuşlandırılabilirlik farkı | Kendi yorumumuz. Destekleyen: yajnanarayana 32 (S3 tablosu), dzaferagic 44 ve akdogan 46 (RIC çözünürlüğü) |

## B. Baseline ve titizlik
| Cümle / iddia | Kaynak ve konum |
|---|---|
| "is often implemented without rigorous comparative baselines or ablation studies" | parragavillamar, tam metin (Böl. VI-B civarı; metin satırı kontrol edildi 2026-10-25) |
| Makaleye özgü baseline'lar, meta-analiz yapılamıyor | ankome Böl. 3.5 (not) |
| ~~30 çalışma; ayarlı 2, kısmen 5, ayarsız 17, yok 6; parametre ailesinde 1/17; MSE 1; tohum sayısı 8; belirsizlik 6; ikisi birden 2~~ (2026-10-27; v0.4'te geçersiz) | eski: `python3 scripts/rq2_say.py G1 G2` |
| **v0.4:** 101 çalışma (çekirdek 30 + aday 71); ayarlı 5, kısmen 7, ayarsız 69, sabitsiz 20, tamamı öğrenici/oracle 9; parametre ailesinde 80'den ayarlı 4 + kısmen 6; hiçbirinde anlamlılık testi yok; kalibrasyon bayraklılar çıkınca zamanla uyarlayan öğrenici + tam ayarlı sabit 2; MSE 0 (2026-12-03'e kadar 1: klein2013fuzzy, düzeltildi; güçlü baseline 14 → 13); tohum sayısı belli 21; parametre ailesinde tohum bilgisi yok 62/80; belirsizlik 12; güçlü + tohum + belirsizlik 3; G2'de güçlü baseline 5/6 (yalnız çekirdek) | [rq2_sayim_2026-11.txt](rq2_sayim_2026-11.txt) bölüm A ve B; [rq2_sentez.md](rq2_sentez.md) §2.1, §2.2, §2.6 |
| diasakos2026deep (H828): DQN ve PPO, eylem kümesini de oluşturan sabit histerezislerin en iyisiyle aynı düşük histerezise yakınsıyor; sonuç benzer | Böl. III-E (sabit ayar tanımı); Tablo IV (PPO = DQN HO başarısı 0.7509, HOF 124.55; Fixed-hyst(0) 0.7423, 128.85); Böl. V ("comparable to the best manually tuned static policy"); **ek (2026-12-03, #59):** yazarlar senaryoyu "quasi-stationary" diye niteliyor (Böl. V); "başarı oranı" paydası karar adımı (Böl. III-D); tohum yok |
| parameswaran2022cognitive (H1940): bileşik KPI +%3.7, ping-pong artıyor | Böl. VII-B (baseline = rastgele keşifte en iyi ayar, Hys 1 dB / TTT 160 ms); Tablo IV (KPI_MRO 39.82 → 41.28; HFR 0.131 → 0.109; PPR 0.145 → 0.193); **ek (2026-12-03, #58):** ortalama HFR / PPR'den Denk. 1–2 ile hesaplanan KPI ters sıralama veriyor (Default ≈ 43.20 > SVD ≈ 43.10; bizim hesabımız); baseline gürültülü rastgele keşiften seçilmiş tek ayar |
| mwanje2016cognitive (H944): en iyi statik ayara "eventually equivalent"; 120 km/h'de daha iyi | Böl. V-E (referans = Tablo III duyarlılık analizindeki en iyi statik ayar); Şekil 8b (sayı ve istatistik yok); **ek (2026-12-03, #60):** Q-güncellemesi anlık ödülle, eylem durumu değiştirmiyor (Denk. 8, Böl. V-C; bağlamsal haydut); öğrenme sonunda ayar donduruluyor (Alg. 2); Tablo III aralık veriyor; 120 km/h farkı ≈ −0.1 HOAP (≈ %6, şekilden) |
| tiwana2010statistical (XP100): kısmen ayarlı referans (HM = 6 dB) | Böl. V-A (önceki yayında [10] ağ geneli tarama, 0.05–12 dB / 0.15 dB; PPR + BCR + DCR bileşiği); Böl. V-C (sorunlu eNB'nin BCR'si %9.52 → %4.73); **ek (2026-12-03, #61):** bölüm numaraları düzeltildi (referans V-A'da); ayrı arıza senaryosu yok, eNB 13 örnek olarak seçilmiş (V-B); ping-pong / DCR raporlanmıyor; 12 değerlendirme (Tablo II) |
| khan2026reinforcement (H827): ızgarayla ayarlı A3-TTT'ye karşı istatistik testli kazanç; ablasyon; ızgara kenarı; tek UE | Böl. 5.2 (TTT = 0.08 s, offset = 2.0 dB); Böl. 5.1 (30 eşli koşu, %95 GA, Wilcoxon + Holm); Tablo 4; Böl. 6, Tablo 12 (Rule-TTB-SDAPS-NoRL: gecikme 16.79 ms, enerji 23.81, sinyalleşme 2.53, ping-pong %3.42, HO 1.10 /dk; denetim 5 okudu); Böl. 4 (tek UE, tek boyut); **ek (2026-12-03, rehberli okuma #57):** 18 s kilit yalnız RL'li şemalarda (Tablo 2; yazarların kodu `is_rl_scheme`), ping-pong penceresi 3.5 s → ping-pong %0 yapısal |
| klein2013fuzzy (H1063): tek MSE benzeri baseline (VC TTT) | Böl. IV-A ("a scheme that assigns TTT values based on velocity estimates (VC TTT) ... was implemented, too"); iyimser kod (rq2_sentez §3 madde 18); **ek (2026-12-03, #62):** VC TTT hızlı kullanıcılara 320 ms veriyor, REF 160 ms (Böl. IV-B). 3GPP ölçeklemesi (TS 36.331 §5.5.6.2, sf ≤ 1) TTT'yi kısaltıyor; yön ters. Satır 60 ve "mse = evet" kodu yeniden değerlendirilmeli (Umut onayı) |
| Ayarlı sabite karşı iki çalışmada da zamanla uyarlamanın üstünlüğü gösterilmiyor (düzeltme 2026-11-15) | benzaghta2026 Böl. IV-C, Şekil 9 ("comparable"; PP 3 km/h %35 vs %32, 30 km/h %5 vs %7), Tablo III (iterasyon); farooq2024 Böl. III-B, Şekil 3 ("near-optimal", "modest reduction", sayı yok; SAC da tek sabit ayar üretiyor) (kontrol 2026-11-15) |
| farooq2024: SAC, kaba kuvvet optimumundan biraz kötü; <2500 epok vs 21.000 iterasyon | farooq2024holistic Böl. III-B, Şekil 3 (epok/iterasyon birimi belirsiz; notta yazılı) |
| simsek: yalnız CRE öğrenmesi ortalama thr +%12 (MAB), hücre kenarı ≈ klasik; kazancın çoğu çizelgeleyiciden | simsek2015mobility Böl. 7.1, Şekil 6 (kontrol 2026-10-25) | [rq2_sentez.md](rq2_sentez.md) §2; `python3 scripts/rq2_say.py G1 G2` |
| 5 tohumla Wilcoxon p = 0.0625 | yue Böl. 4.3.7 (not; kontrol 2026-10-24) |
| alizadeh: kural tabanlı MRO'ya göre ortalama ≈+%1.2; aynı CIO çalışma noktası | alizadeh Tablo III, V; Şekil 2 (not) |
| mwanje2016cognitive: öğrenici en iyi statik ayara eşdeğer; yalnız hızların geniş dağıldığı 120 km/h'de daha iyi (v0.4) | Böl. V-E; Şekil 8b |
| alsuhli: DQN optimum sabit CIO'ya yakınsıyor | alsuhli Böl. 8.1, dipnot 16 (kontrol 2026-10-24) |
| nie: kazancın çoğu standart MSE'den | nie Şekil 8 (görüntüden, ≈; kontrol 2026-10-24) |
| Bilgi asimetrisi örnekleri | lacava (yük; Böl. 4–5), yajnanarayana (link ışını; Algoritma 1), vilhena (mesafe; Böl. 3.2) |
| Döngüsel değerlendirme, karşı-olgusal sonuç yok | shafi (Algoritma 1, Tablo II), istiaque (Tablo 2, 4–6) |
| Bileşik puan neredeyse hiç HO yapmayan ayarı ödüllendiriyor | alraih Tablo 3–4 (HCP6: RLF %64, HOP %0.05, bileşik %78.91) |

## C. Uyarlama ne zaman işe yarar?
| Cümle / iddia | Kaynak ve konum |
|---|---|
| Sabit ayarlarda ping-pong ile RLF ödünleşimi | alraih Tablo 3 |
| En iyi offset / TTT / L3 süzgeç birleşimi hıza göre değişiyor | legg (CSV `kazanc_ozeti`: 20 m/s'de en iyi {4 dB, 64 ms, K = 4}; en iyi ve en kötü arası MTBH farkı) |
| TTT ve L3'ün hızlı sönümlemeyle ilişkisi | vasudeva (sönümlemeli 120 km/h, Td etkisi; Şekil 13) |
| Geometriye dayalı optimal offset aralığı | nguyen (not) |
| Sönümleme düzeyine göre Hys/TTT | he2023 Böl. 3 |
| Hücre başına ayar varken hız uyarlamasının katkısı birkaç puan, tek global ayarda büyük | benzaghta2026 Şekil 5 (not; etiket tutarsızlığı notta yazılı) |
| Hücre çifti HOM, yanlış hücreye HO'yu 3 ağ geneli sabitin en iyisinden belirgin az veriyor (0,14–0,19 vs ≥0,87 /UE/dk) | temelli2025supervised Tablo III (pdftotext; metinle tutarlı; görsel kontrol önerilir) |
| A3 offset −1..15 dB ve 0..5 dB; TTT 40–1280 ms | deng Böl. 4.1 (Şekil 5), Böl. 5 (Şekil 14) (kontrol 2026-10-24) |
| 5G ölçümleri | ghoshal (not) |

## D. Kalibrasyon ve hafif alternatifler
| Cümle / iddia | Kaynak ve konum |
|---|---|
| MOBO, HD-BO + aktarım, vekil + SA | decarvalho (Böl. II–IV), benzaghta2025 (not), farooq2022 (Böl. V, Tablo III) |
| Denetimli öğrenmeyle başlangıç HOM, en iyi başlangıçlı MRO ile benzer | temelli2025supervised Böl. V-C, Şekil 5, Tablo III (kontrol 2026-10-27) |
| PPO ≈ BO; 30 km/h'de ≈14 000'e karşı 60 iterasyon | benzaghta2026 Tablo III (not) |
| Thompson örneklemesi | colin Böl. V–VI |
| MAB, DRL xApp'ini geçiyor | busacca Böl. IV-B, Şekil 2–4 (not) |
| REINFORCE / DQN / PPO önerilen öğrenicinin %52.6–76.6'sında | kalntis2026 Böl. VIII-C (not: 54.9 / 52.6 / 76.6) |
| γ ve karar zaman ölçeğinin etkisi | tsampazi Böl. 5.1, 5.5, Tablo 5 (kontrol 2026-10-25) |
| RL'i çevrimdışı optimuma karşı kıyaslama çerçevesi | edvardsen (not) |

## E. Platformlar
| Cümle / iddia | Kaynak ve konum |
|---|---|
| Simüle veri ağırlıklı (%82.6) | parragavillamar Böl. V (not) |
| Özel simülatörler | alraih (MATLAB), alhammadi (MATLAB), shi (not) |
| ns-3 / ns-O-RAN | alsuhli, salvatori, dai (ns-3); lacava (Böl. 3), vilhena (Böl. 4) |
| Gerçek yığınlar | tsampazi ve polese (Colosseum + SCOPE/srsRAN), barker (srsRAN + ZMQ, tek PC), akdogan (OAI + FlexRIC + Open5GS), dzaferagic (ticari O-RAN, OpenIreland), liu2024 (H3C ticari 5G RAN + near-RT RIC, CM xApp; Böl. IV, Şekil 4–6) |
| 1 s ve 100 ms ölçüm çözünürlüğü | dzaferagic Böl. III-A; akdogan Böl. IV (kontrol 2026-10-25) |
| Sim-to-real ölçümü | mcmanus (not) |
| Gerçek yığındaki HO çalışmaları A3 parametresi ayarlamıyor | akdogan (doğrudan HO komutu), liu2024 (xApp hedef hücre seçiyor; Şekil 4), lacava (doğrudan PSCell), dzaferagic (yalnız tahmin), tsampazi / polese / barker (HO değil). lee2025velocity (O-RAN ile UE başına A3 parametresi) yalnız değerlendirmesiz bir öneri, X3 ile elendi. **Kapsam:** çekirdek kümemiz ve kayıtlı aramalar (OpenAlex, Semantic Scholar, snowballing, IEEE Xplore Boolean kontrolü; Ekim 2026) |
| (v0.4) Çekirdek dışında operatör ağlarında otomatik HO parametre ayarı: elmahdy2021novel, yang2022graphho, joseph2020big; hepsi önce/sonra kıyası, kontrol grubu yok; açık yazılım yığını değil | elmahdy2021novel (H2096): Böl. III (planlı A3 offset değişiklikleri), Tablo IV (RF doğruluk %86), Böl. VIII ve Şekil 6 ("a gain of around 0.3 %" HOSR); yang2022graphho (H289): Böl. IV-C (2100 hücre, günlük CIO güncellemesi), Şekil 5 (HO başarısızlığı raporlanmıyor); joseph2020big (H1101): Böl. IV, Şekil 4–8 (kural tabanlı CIO; RLF %40'a kadar düşüş, ping-pong artışı). Tam metinden hafif kodlama (aday tablosu). Görev O tablosu: [platform_gercek_yigin.md](platform_gercek_yigin.md) |

---

## Sorular

1. Related Work'ün ana mesajı tek cümleyle nedir? Bu mesaj deney sonuçlarımız ne çıkarsa çıksın geçerli kalır mı?
2. "Gerçek yığın üzerinde A3 parametresi ayarlayan çalışma bulamadık" ifadesini makalede nasıl yazmalıyız? Hangi riskler var?
3. Taslakta hangi kısımlar en zayıf? Danışmana göstermeden önce neyi güçlendirmeliyiz?

## Cevaplar

##### 1. Ana mesaj
- **Tek cümle (taslak):** "Öğrenmeye dayalı handover optimizasyonunda raporlanan kazançlar çoğunlukla ayarlanmamış sabit ayarlara ya da yalnız başka öğrenicilere karşı ölçülmüştür; daha güçlü referanslar kullanıldığında kazançlar küçülmekte, parametre ayarı ise BO veya haydut gibi daha hafif yöntemlerle de yapılabilmektedir. Gerçek protokol yığınları üzerindeki çalışmalar ise doğrudan karar ya da başka kontrol problemlerine odaklanmaktadır."
- **Sonuçlarımızdan bağımsız mı?** Büyük ölçüde evet. Mesaj literatürün durumunu anlatıyor:
 - Sonuçlarımız **pozitif** çıkarsa: "Güçlü baseline'lara karşı bile kazanç var" diye konumlanırız.
 - Sonuçlarımız **negatif** (headroom ≈ 0) çıkarsa: "Literatürdeki kazançların bir kısmı kalibrasyondan geliyor olabilir; bizim titiz değerlendirmemiz bunu gösteriyor" diye konumlanırız.
 - İki durumda da B bölümü işimizin gerekçesi olur. Değişecek olan yalnız F bölümü.

##### 2. "Bulamadık" ifadesinin yazımı
- **Kalıp (çalışma kuralları §1.5):** "OpenAlex, Semantic Scholar, arXiv ve Crossref'te, [sorgu listesi] ile, 2026-10-20 tarihinde yaptığımız aramalarda ve iki tur snowballing'de, gerçek bir protokol yığını üzerinde RL ile A3 offset ve TTT ayarı yapan bir çalışma bulunamamıştır."
- **Riskler:**
 1. **Kapsam dışı kaynaklar:** IEEE Xplore'da doğrudan arama yapılmadı (README'de isteğe bağlı iş olarak duruyor). Bir IEEE Xplore kontrol araması bu riski azaltır.
 2. **Zaman:** Alan hızlı ilerliyor (2026 makaleleri çok). Makale gönderilmeden önce aramalar güncellenmeli.
 3. **Tanım sınırı:** "Gerçek yığın" ve "A3 parametresi ayarı" tanımları açıkça yazılmalı. Ör. barker (srsRAN + ZMQ) gerçek yığın ama dilimleme; alizadeh CIO ayarlıyor ama simülasyonda.
 4. **§2.3 adayları** ([derleme_karsilastirma.md](derleme_karsilastirma.md)): Yeniden eleme bitmeden bu ifade kesinleşmemeli.

##### 3. Taslağın zayıf yerleri
1. **A bölümündeki konuşlandırılabilirlik argümanı:** Kendi yorumumuz; daha iyi bir kaynakla (3GPP SON/MRO belgeleri, O-RAN zaman ölçekleri) desteklenmeli. 3GPP belgeleri listede "arka-plan" olarak var; ilgili bölümler kontrol edilmeli.
2. **C bölümündeki legg ve vasudeva cümleleri:** Genel ifadeler; somut bir sonuçla (ör. vasudeva'nın sönümlemeli 120 km/h bulgusu) güçlendirilebilir. Önce notlardaki konumlar yeniden kontrol edilmeli.
3. **RQ2 sayıları tek kodlayıcı:** İkinci kodlayıcı kontrolü yapılmadan sayılar "ön sonuç" olarak sunulmalı.
4. **ghoshal ve edvardsen:** Bu iki eser taslakta yalnız birer cümleyle geçiyor; notlardaki ayrıntılarla genişletilebilir (ghoshal'ın baskın A3 ayarları ve ping-pong oranları gibi).
5. **Uzunluk:** IEEE makalelerinde Related Work çoğunlukla 0.75–1 sütun civarında olur (hafızadan, tahmin; hedef dergi/konferansın kurallarına bakılmalı). Bu taslak daha uzun; son sürümde B ve E bölümleri kısaltılmalı. Uzun sürüm tez / rapor için saklanabilir.
