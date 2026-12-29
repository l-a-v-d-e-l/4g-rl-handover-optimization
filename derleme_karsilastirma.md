# Taramamızın iki derlemeyle karşılaştırılması

- **Tarih:** 2026-10-25
- **Karşılaştırılan derlemeler:**
 - **parragavillamar2025systematic:** *A Systematic Literature Mapping of Machine Learning for Handover Optimization in Cellular Networks*, IEEE Access 13, 2025. Notumuz: [notlar/parragavillamar2025systematic.md](../notlar/parragavillamar2025systematic.md).
 - **ankome2026reactive:** Sistematik derleme (anlatısal sentez), MAKE 8:133, 2026. Notumuz: [notlar/ankome2026reactive.md](../notlar/ankome2026reactive.md).
- **Yöntem:**
 - İki derlemenin kaynakçası tam metinden çıkarıldı (parragavillamar 120, ankome 55 kaynak).
 - Başlıklar `scripts/derleme_eslestir.py` ile bizim havuzla eşleştirildi:
 - `kaynak_listesi.csv`,
 - `aramalar/eleme_*.tsv` (başlık ve özet eleme kararları ve gerekçeleri),
 - `aramalar/sonuclar/*.tsv` (ham arama sonuçları).
 - Eşleşme skorlarının tamamı ≥ 0.97 (neredeyse birebir başlık).
 - Ayrıntılı çıktılar: [derleme_eslesme/](derleme_eslesme/) (`*_refs.tsv` kaynakça, `*_eslesme.tsv` sonuç).

---

## 1. Kapsam ve yöntem karşılaştırması

| | **Bizim tarama** | **parragavillamar2025** | **ankome2026** |
|---|---|---|---|
| Tür | Sistematik tarama + çekirdek eserlerde derin okuma | Sistematik literatür haritalaması (SLM) | Sistematik derleme (PRISMA 2020, anlatısal sentez) |
| Veritabanları | OpenAlex, Semantic Scholar, arXiv, Crossref + iki tur snowballing + Deep Research kontrolü | Yalnız Scopus | IEEE Xplore, ScienceDirect, SpringerLink, MDPI, ACM, Saga Univ. Library, Google Scholar |
| Tarih | 2010–2026 (aramalar 2026-10-20) | Arama 19 Eylül 2023 | 2010–2025 |
| Sayılar | Dahil havuz 760; çekirdek 47 (tam metin; 2026-10-27 itibarıyla 54) | 2 772 kayıt → 86 birincil çalışma | 429 kayıt → 49 çalışma (PRISMA sayıları iç tutarsız; notumuzda) |
| Kodlama güvenilirliği | tek kodlayıcı; sınırlılık olarak raporlanıyor | Çift kodlama, Krippendorff α ≥ 0.75 (pilot) | Belirtilmiyor (notumuza göre tek kişilik) |
| Odak | RL ile A3 parametre ayarı; baseline titizliği (RQ2); kazancın koşulları (RQ3); platform / testbed (RQ4); RL'e uygunluk ve alternatifler (RQ5) | ML türleri, veri türü, HCP'ler, KPI'lar | ML / RL / FL / SDN; gizlilik ve mimari |
| Baseline titizliği | Ana araştırma sorusu (RQ2); eser başına kodlandı | Tartışmada vurgulanıyor (Böl. VI-B): RL çoğunlukla titiz baseline ve ablation olmadan | Tartışmada vurgulanıyor (Böl. 3.5): makaleye özgü baseline'lar; meta-analiz imkânsız |
| Testbed / gerçek yığın | Ayrı bir araştırma sorusu (RQ4) | Metinde "testbed", "srsRAN", "OpenAirInterface", "O-RAN" geçmiyor | O-RAN yalnız gelecek yön olarak; testbed boyutu yok |
| Çoğaltma paketi | Depo (kapalı; yalnız ekip) | Var (Mendeley Data, CC BY 4.0) | Yok |

---

## 2. Kaynakça eşleşmesi

### 2.1 Özet tablo
| Durum | parragavillamar (120 kaynak) | ankome (55 kaynak) |
|---|---|---|
| Bizim çekirdek kümemizde (47) | 5 | 3 |
| Dahil havuzumuzda (760) | 72 | 21 |
| Arka plan olarak listemizde | 1 | 1 |
| **Toplam: listemizde** | **78 (%65)** | **25 (51 başlıklı kaynağın %49'u)** |
| Elemede elendi | 32 | 19 |
| Elemede "ilgili-kapsam-dışı" (X1: Wi-Fi, UAV, dikey HO vb.) | 3 | 7 |
| Aramada çıktı ama elemeye girmedi (ilk 50'nin dışında) | 2 | 0 |
| **Hiç görülmedi** | **5** (biri ders kitabı) | **0** |
| Başlık çıkarılamadı (web sayfası, kitap, 3GPP) | 0 | 4 |

- **Ortak çekirdek eserler:**
 - parragavillamar: alhammadi2020, yajnanarayana2020, farooq2022, he2023, karmakar2023.
 - ankome: benzaghta2025, kumar2025, yajnanarayana2020.
### 2.1b parragavillamar'ın kesin 86 birincil çalışması (2026-10-25)
- **Kaynak:** Yazarların çoğaltma paketi, Mendeley Data, DOI 10.17632/vjchyb977w.1, CC BY 4.0. Kullanıcı onayıyla indirildi; zip depoya eklenmedi.
- **İşlem:** `3_Classification scheme/Final Results_database.xlsx` dosyasından 86 başlık çıkarıldı (`scripts/xlsx_oku.py`), sonra aynı eşleştiriciden geçirildi. Çıktılar: [derleme_eslesme/par86_eslesme.tsv](derleme_eslesme/par86_eslesme.tsv).

| Durum | 86 birincil çalışma |
|---|---|
| Çekirdek kümemizde | 3 (he2023, yajnanarayana, karmakar) |
| Dahil havuzumuzda | 60 |
| **Toplam: listemizde** | **63 (%73)** |
| Elemede elendi | 18 |
| Elemede "ilgili-kapsam-dışı" | 1 |
| Aramada çıktı, elemeye girmedi | 2 |
| **Hiç görülmedi** | **2** ("Efficient handover algorithm in 5G networks using deep learning"; "Predicting handoffs in 3G networks") |

- **Not:** farooq ve alhammadi, parragavillamar'ın kaynakçasında var ama 86 birincil çalışma arasında yok; başka bağlamda atıf almışlar.

### 2.2 Hiç görmediğimiz eserler (parragavillamar)
| No | Başlık | Değerlendirme |
|---|---|---|
| 13 | Realtime mobile bandwidth and handoff predictions in 4G/5G networks | HO tahmini (kontrol değil); kapsamımızın kenarında |
| 31 | Mitchell, *Machine Learning* (ders kitabı) | Arka plan; ilgisiz |
| 35 | Handoff using machine learning techniques (IJISRT) | Düşük profilli dergi; HO tahmini |
| 47 | Predicting handoffs in 3G networks | 3G, tahmin; kapsam dışı (LTE/5G değil) |
| 108 | Efficient handover algorithm in 5G networks using deep learning | **Olası aday**; özeti görülmeli |

ankome'nin başlıklı kaynaklarının hepsi aramalarımızda görülmüş.

### 2.3 Yeniden değerlendirme adayları (13 eser; elemede elenen ya da elemeye girmeyen)
Aşağıdakiler başlık düzeyinde "D1 değil" (ya da X1) diye elendi ya da hiç elemeye girmedi. **P-11, A-4, A-16, A-47 dışındakilerin hepsi parragavillamar'ın 86 birincil çalışması arasında** (§2.1b). Başlıkları D1'e (hücresel HO optimizasyonu / kararı) uyabilir; **özet düzeyinde yeniden bakılmalı**:

| Kaynak | Başlık | Bizdeki durum | Neden yeniden bakılmalı |
|---|---|---|---|
| P-56 / A-49 | Deep learning based localization and HO optimization in 5G NR networks | Başlıkta elendi (SB1) | **İki derlemede de var**; HO optimizasyonu başlıkta açık |
| P-100 | The SMART handoff policy for millimeter wave heterogeneous cellular networks | Başlıkta elendi | Hücresel HetNet handover politikası |
| P-107 | Multi-criteria handover mobility management in 5G cellular network | Başlıkta elendi | Hücresel HO kararı |
| P-26 | Reducing latency: Improving handover procedure using machine learning | Başlıkta elendi | ML ile HO prosedürü |
| P-11 | Study on optimization of handoff process using fuzzy logic for mobile communication | Başlıkta elendi | Klasik uyarlamalı (D2; RQ2 baseline kaynağı) |
| P-49 | Partially blind handovers for mmWave NR aided by sub-6 GHz LTE signaling | Başlıkta elendi | Hücreler arası HO kararı olabilir (X2 sınırı) |
| P-55 | A kernel methods approach to reducing handover occurrences within LTE | Aramada çıktı, elemeye girmedi | LTE'de HO sayısını azaltma |
| P-60 | An adaptive fuzzy handover triggering approach for LTE | Aramada çıktı, elemeye girmedi | **Uyarlamalı tetikleme (RQ2 için klasik baseline örneği)** |
| A-4 | Federated Learning Based Proactive Handover in Millimeter-Wave Vehicular Networks | Başlıkta elendi | Araçlı UE'nin karasal hücreler arası HO'su X1 istisnasında **dahil** |
| A-16 | An Intelligent Energy-Efficient Handover Scheme Based on CoMP for Heterogeneous Network | Başlıkta elendi | Hücresel HetNet handover |
| A-47 | Reinforcement Learning-Based Joint Handover and Beam Tracking in Millimeter-Wave Networks | Başlıkta elendi | Hücreler arası HO içeriyorsa X2'ye takılmaz |
| P-108 | Efficient handover algorithm in 5G networks using deep learning | Hiç görülmedi | §2.2 |
| P-2 | Q-learning vertical handover scheme in two-tier LTE—A networks | Başlıkta "X1: dikey HO" | İki katmanlı LTE-A (makro / küçük hücre) hücresel bir senaryo; "dikey" Wi-Fi anlamında olmayabilir |

- **Değerlendirme (tahmin):** Bunların çoğu, çekirdek sorularımıza (A3 parametre ayarı, baseline titizliği, testbed) doğrudan yanıt vermeyen HO tahmini / karar çalışmaları. Büyük olasılıkla B ya da C önceliğinde dahil edilirler; **çekirdek kümeyi değiştirmeleri beklenmez**. Ama eleme kararlarımızın tutarlılığı için yeniden bakılmaları gerekir.
- **Gözlem:** Başlık elemesinde muhafazakâr davrandığımızı yazmıştık (arama_kaydi: "şüpheli eserler dahil edildi"). Snowballing (SB1) elemesinde ise bazı sınır durumlarda daha katı davranılmış görünüyor. Bu bir tutarlılık riski.


### 2.3b Yeniden eleme sonucu (özet düzeyi, 2026-10-25)
**Kayıt:** [../aramalar/eleme_ozet_yeniden_2026-10-25.tsv](../aramalar/eleme_ozet_yeniden_2026-10-25.tsv). Dahil edilenler `kaynak_listesi.csv`'de R01–R12.

| Kod | Karar | Öncelik | Kısa gerekçe |
|---|---|---|---|
| P-107 | dahil | **A adayı** | Q-learning ile TTT + Hys ayarı (5G HetNet). **Parametre ayarı ailesi.** Özet bulunamadı; karar parragavillamar kodlamasına dayanıyor (ikincil). Tam metin gerekli (Elsevier, ücretli). |
| P-60 | dahil | B | Uyarlamalı bulanık HO tetikleme (LTE SON); RQ2 için klasik uyarlamalı baseline kaynağı |
| P-56/A-49 | dahil | B | DL ile HO kararı + konum tahmini (doğrudan karar) |
| P-100 | dahil | B | RL tabanlı HO politikası, mmWave HetNet |
| A-16 | dahil | B | PPO ile CoMP tabanlı HO |
| P-108 | dahil | B | DNN ile HO kararı; RLF ve ping-pong raporlanıyor |
| P-26 | dahil | C | ML ile frekanslar arası HO'da ölçüm süresini kısaltma; canlı ağ verisi |
| P-49 | dahil | C | sub-6 → mmWave HO başarı tahmini |
| P-55 | dahil-dogrulanmadi | C | Denetimsiz ML ile gereksiz HO azaltma; özet ve DOI yok |
| A-4 | dahil | C | FL ile proaktif HO, araç ağları (karasal) |
| A-47 | dahil | C | RL ile ortak HO + ışın takibi; hücreler arası HO var |
| P-2 | dahil | C | Q-learning ile makro–femto HO kararı (katmanlar arası, hücresel) |
| P-11 | **elendi** | — | X3: kısa genel bakış, nicel değerlendirme yok |

- **Sonuç:** 13 adaydan 12'si dahil. Başlık elemesindeki sınır kararların gerçekten tutarsız olduğu doğrulandı.
- **Güncelleme (2026-10-25):** P-107 tam metinden okundu → `palas2021multi` ([not](../notlar/palas2021multi.md)). Çekirdeğe ve RQ2 kodlamasına eklendi: Parametre ailesi 12 çalışma, ayarlanmış sabit baseline yine 0/12.
- **En önemli kayıp:** P-107. Parametre ayarı ailesinde (bizim ailemiz) bir RL çalışması. Tam metni okunup RQ2 kodlamasına eklenirse, ailedeki çalışma sayısı 11'den 12'ye çıkar. Ayarlı sabit baseline kullanıp kullanmadığı ise henüz bilinmiyor.
- **Diğerleri:** Çoğu doğrudan karar ya da tahmin çalışması. Related Work'teki iki aile ayrımını değiştirmiyorlar; örnek sayısını artırıyorlar.

### 2.4 Ters yön: bizim çekirdek eserlerimiz derlemelerde var mı?
- **parragavillamar** (arama Eylül 2023):
 - Bu tarihten önce yayımlanmış ve öğrenmeye dayalı HO çekirdek eserlerimizden 9'u var: yajnanarayana, karmakar, he2023, farooq, alsuhli, asghari, colin, decarvalho, lacava.
 - Bunlardan **4'ünü** kaynakçasında anıyor (yajnanarayana, karmakar, he2023, farooq).
 - Anmadıkları:
 - Yük dengeleme (CIO) odaklı alsuhli ve asghari.
 - colin (A2 eşiği, haydut).
 - Yalnız arXiv'de olan decarvalho.
 - lacava (O-RAN).
 - Açıklama (tahmin): Yalnız Scopus kullanmaları (arXiv yok) ve "HO optimizasyonu" tanımının yük dengeleme ile platform çalışmalarını dışarıda bırakması.
- **ankome:** 2010–2025 aralığında çok sayıda çekirdek eserimizi anmıyor. Yalnız 3 ortak eser var; 49 çalışmalık küçük bir derleme ve FL/SDN odaklı.

---

## 3. Bulguların karşılaştırması

| Konu | parragavillamar | ankome | Bizim RQ2 / RQ4 bulgularımız |
|---|---|---|---|
| RL'de baseline titizliği | "RL çoğunlukla titiz karşılaştırmalı baseline ve ablation olmadan uygulanıyor; iyileşmenin öğrenmeden mi, senaryo/parametre ayarından mı geldiği değerlendirilemiyor" (Böl. VI-B; notumuzdaki özet) | Sonuçlar makaleye özgü baseline'lara göre yüzde; birleştirilemiyor (Böl. 3.5) | **Nicel:** 23 öğrenmeye dayalı çalışmanın 1'inde ayarlı sabit, 1'inde MSE; parametre ayarı ailesinde ayarlı sabit 0/11; güçlü baseline + istatistik 2/23 ([rq2_sentez.md](rq2_sentez.md)) |
| Veri / ortam | Simüle veri %82.6, gerçek veri %11.6 | Simülasyon ağırlıklı | Platform türleri RQ4'te ayrıca (simülatör / ns-3–ns-O-RAN / gerçek yığın) |
| Testbed / gerçek yığın | Ele alınmıyor | Ele alınmıyor (O-RAN gelecek yön) | RQ4: lacava, tsampazi, akdogan, dzaferagic, barker, polese... |
| HCP'ler | TTT %48.5, HOM %24.2, CIO %12.1 (HCP çalışmaları içinde) | — | Parametre ayarı ve doğrudan karar aileleri ayrı (11 / 11) |
| RL alternatifleri | — | — | RQ5: haydut, BO, çevrimiçi öğrenme (colin, kalntis, busacca, benzaghta, decarvalho) |

---

## 4. Taramamızın konumu (katkı ve sınırlılıklar)

**Güçlü yanlar:**
1. Daha geniş ve daha güncel havuz: 760 dahil, 2026'ya kadar, arXiv dahil, iki tur snowballing.
2. İki derlemenin kaynakçasındaki eserlerin büyük çoğunluğu aramalarımızda görülmüş. Hiç görülmeyen 5 eser var (parragavillamar); bunların çekirdek sorularımıza etkisi düşük görünüyor.
3. Derlemelerin **nitel** olarak işaret ettiği baseline sorununu (parragavillamar Böl. VI-B, ankome Böl. 3.5) **nicel** olarak kodladık (RQ2).
4. Testbed / gerçek yığın boyutu (RQ4) ve RL'e alternatifler (RQ5), iki derlemede de ele alınmayan boyutlar.

**Zayıf yanlar:**
1. **Tek kodlayıcı.** parragavillamar çift kodlama ve uyum katsayısı raporluyor; biz raporlamıyoruz. En azından bir alt kümede ikinci kodlayıcı önerilir.
2. **Eleme tutarlılığı:** §2.3'teki adaylar, başlık elemesinde bazı sınır durumlarının dışarıda kaldığını gösteriyor.
3. **Çekirdek seçimi:** Çekirdek eserler (bu karşılaştırma yazılırken 47, bugün 54), sorularımıza göre seçildi. Derlemeler daha geniş bir "ML ile HO" kümesini kapsıyor. Sayımlarımız "çekirdek kümemizde" diye sınırlandırılmalı.

---

## 5. Açık işler
1. ~~parragavillamar'ın kesin 86 listesi~~ → tamamlandı (§2.1b).
2. ~~§2.3'teki 13 aday~~ → yeniden elendi (§2.3b): 12 dahil, 1 elendi. **Yeni iş:** P-107'nin tam metni (kullanıcı indirmeli; Elsevier) ve SB1 başlık elemesinden rastgele bir örneklemin yeniden kontrolü.
3. **İkinci kodlayıcı:** RQ2 kodlamasının bir alt kümesi için ekipten bir kişi.

---

## 6. Sorular

1. İki derleme ile karşılaştırınca taramamızın "yeni" olduğu iddia edilebilecek yanları neler? Bunu nasıl, hangi sınırlarla yazmalıyız?
2. §2.3'teki yeniden değerlendirme adayları taramanın güvenilirliği hakkında ne söylüyor? Ne yapmalıyız?
3. parragavillamar'ın çift kodlama ve uyum katsayısı raporlaması karşısında bizim tek kodlayıcı sınırlılığımızı nasıl ele almalıyız?

## 7. Cevaplar

##### 1. Taramamızın yeni yanları ve yazımı
- **İddia edilebilecekler:**
 1. **Baseline titizliğinin nicel kodlanması:** İki derleme de sorunu nitel olarak işaret ediyor. Biz eser başına kodlayıp saydık. Örnek: "parametre ayarı yapan 11 çalışmanın hiçbiri ayarlanmış sabit bir baseline kullanmıyor".
 2. **Testbed / gerçek yığın boyutu:** İki derlemede de yok; biz ayrı bir araştırma sorusu olarak ele aldık.
 3. **RL'e alternatiflerin karşılaştırılması** (haydut, BO, çevrimiçi öğrenme): İki derlemede de ayrı bir başlık değil.
 4. **Güncellik:** 2024–2026 O-RAN ve testbed çalışmaları (parragavillamar'ın Eylül 2023 kesiminden sonra).
- **Yazım kalıbı (çalışma kuralları §1.5):** "İki yakın tarihli derlemede [parragavillamar2025, ankome2026] baseline titizliği nitel olarak tartışılmakta, ancak eser düzeyinde kodlanmamaktadır; gerçek protokol yığını üzerindeki değerlendirmeler ise ayrı bir boyut olarak ele alınmamaktadır." Bu, **yalnız bu iki derleme** hakkında bir iddia; "literatürde hiç yok" demiyor.
- **Dikkat:** Derlemelerin metninde aradığımız terimlerin (testbed, srsRAN, O-RAN) geçmemesi, tam metin aramasıyla kontrol edildi (notlarda tarih ve terimler var). Bu kontrol makalede "derlemelerin kapsamında yer almıyor" biçiminde yazılabilir.

##### 2. Yeniden değerlendirme adayları ne söylüyor?
- **Söylediği:** Aramalarımız eserleri **bulmuş** (kapsama iyi), ama başlık elemesinde bazı sınır durumlarını dışarıda bırakmışız. Yani sorun "bulamama" değil, "eleme kararı".
- **Risk düzeyi (tahmin):** Düşük-orta. Adayların çoğu HO tahmini ya da genel HO kararı; çekirdek sorularımıza (A3 ayarı, baseline titizliği, testbed) doğrudan katkıları sınırlı görünüyor. Ama iki derlemede birden geçen bir eserin (localization + HO optimization) elenmiş olması, eleme ölçütünün tutarlı uygulanıp uygulanmadığını sorgulatır.
- **Ne yapmalıyız:**
 1. 13 adayı özet düzeyinde yeniden elemek; kararları gerekçesiyle kaydetmek.
 2. SB1 başlık elemesinden rastgele bir örneklemi (ör. "D1 değil" denen 30 eser) yeniden kontrol etmek; tutarsızlık oranını ölçmek.
 3. Sonucu makalenin yöntem bölümünde dürüstçe raporlamak (ör. "yeniden eleme sonucunda X eser eklendi").

##### 3. Tek kodlayıcı sınırlılığı
- **Sorun:** Kodlama kararlarını (ör. "ayarlı" mı "kısmen" mi) tek kişi verdi. Hatalar ve yorum farkları tespit edilmeden kalabilir. parragavillamar bu konuda bizden daha güçlü.
- **Öneriler:**
 1. **İkinci kodlayıcı:** Ekipten bir kişi, kodlama kılavuzunu ([rq2_sentez.md §1](rq2_sentez.md)) okuyup 8–10 eserlik rastgele bir alt kümeyi **bağımsız** kodlasın. Uyum oranı (ve küçük örneklemde Cohen'in kappası) raporlansın.
 2. **Anlaşmazlık çözümü:** Farklı kodlanan eserler birlikte tartışılıp kılavuz netleştirilsin.
 3. **Şeffaflık:** Kodlama dosyası ve kanıt konumları zaten var (`rq2_kodlama.csv`); makalenin ek materyali olarak yayımlanabilir.
- **Yapılamazsa:** Makalede "tek kodlayıcı; kanıt konumlarıyla birlikte kodlama dosyası paylaşılmıştır" diye açıkça sınırlılık yazılmalı.
