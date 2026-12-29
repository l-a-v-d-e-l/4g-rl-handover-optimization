# Tarama Protokolü

> **Durum: ONAYLANDI (2026-10-20).** Önceki durum: taslak. Araştırma soruları, kriterler ve sorgular kullanıcıyla birlikte onaylanınca "ONAYLANDI" olarak işaretlenir. Bundan sonraki değişiklikler aşağıdaki değişiklik günlüğüne yazılır. Protokol aramadan *önce* sabitlenir ki tarama sonuca göre şekillenmesin.

Yöntem PRISMA 2020 akışının sadeleştirilmiş bir sürümü: protokol → arama → başlık/özet eleme → tam metin eleme → çıkarım → sentez. Ek olarak geriye ve ileriye atıf taraması (snowballing) yapılır (Wohlin 2014 tarzı).

## 1. Araştırma soruları
Projenin durumundan türetildi (Deney 10–12: dört senaryoda da adaptasyon headroom'u ≈ 0, en iyi TTT her yerde 0; açık sorunlar A15 ve A17).

| RQ | Soru | Projede neye karar verdirir? |
|---|---|---|
| **RQ1** | Handover parametrelerini (hysteresis/A3 offset, TTT, CIO) ya da HO kararını öğrenmeye dayalı yöntemlerle ayarlayan çalışmalar hangi state, action, reward ve öğrenici tasarımlarını kullanıyor? | Yöntem seçimi; Related Work'ün omurgası |
| **RQ2** | Raporlanan kazançlar **hangi baseline'lara** karşı ölçülmüş? Ayarlanmış (tuned) sabit ayar, 3GPP hız ölçeklemesi (MSE) ya da klasik MRO/SON kullanılmış mı? Kaç seed ve hangi istatistik kullanılmış? | Negatif sonucumuz bir katkıya dönüşebilir mi? |
| **RQ3** | Hangi senaryo koşullarında (hız karışımı, hızlı sönümleme, ölçüm gürültüsü/L3 filtreleme, hücre yükü, HetNet/yoğunluk, yerleşim) adaptif ayar sabit ayardan anlamlı kazanç sağlıyor? Bu modellerde TTT'nin işlevi nasıl kurulmuş? | Pozitif headroom'lu senaryo tasarımı (A15, A17) |
| **RQ4** | Hangi değerlendirme ortamları kullanılmış (sistem seviyesi simülatör, ns-3, emülatör, srsRAN/OAI, Colosseum, O-RAN RIC)? Gerçek protokol yığını üzerinde RL ile HO parametre kontrolü yapan bir çalışma var mı? Sim-to-real ve sadakat nasıl ölçülmüş? | Yenilik iddiası; testbed'in konumlandırılması |
| **RQ5** | Bir problemin RL'e uygunluğu ya da adaptasyon headroom'u eğitimden önce nasıl değerlendiriliyor? MDP mi, contextual bandit mi, Bayesian optimizasyon mu? RL değerlendirmesinde hangi istatistik pratikleri öneriliyor? | "Headroom-first" yöntem katkısının dayanağı |

**Arka plan kaynakları** (sistematik aramaya girmez, doğrudan eklenir): 3GPP TS 36.331, TR 36.839, TR 38.901, TS 38.331; O-RAN mimarisi; PPO; srsRAN/OAI platform makaleleri.

## 2. Dahil etme ve dışlama kriterleri
**Dahil:**
- D1: Hücresel ağlarda (LTE, 5G NR, B5G) handover veya mobilite parametresi optimizasyonu ya da HO kararı.
- D2: Öğrenmeye dayalı (RL/DRL, bandit, ML) **ya da** adaptif/klasik MRO yöntemi. Klasik yöntemler RQ2 için baseline kaynağı olarak dahil edilir.
 - *Netleştirme (2026-10-25):* "Klasik yöntem", handover parametrelerini (A3 offset, histerezis / HOM, TTT, CIO, hücre kapsama genişletme ofseti) **uyarlayan ya da optimize eden** yöntemdir (MRO / SON, uyarlamalı kural, hız ölçeklemesi, parametre optimizasyonu). Öğrenmesiz **sabit** HO karar algoritmaları (CoMP, MCDM ile hedef seçimi, oyun teorisi, konuma dayalı kurallar) ve HO'yu yalnız **tahmin eden** (kontrol etmeyen) çalışmalar D2 dışıdır. Öğrenmeye dayalı HO kararı (tahmine dayalı proaktif karar dahil) D2 içindedir.
- D3: Nicel bir değerlendirme var (simülasyon, emülasyon, testbed ya da saha).
- D4: Hakemli yayın ya da arXiv ön baskısı. Ön baskılar ayrıca işaretlenir.
- D5: 2010–2026, İngilizce.

**Dışla:**
- X1: LEO/uydu (NTN), UAV (hava UE'si ya da uçan baz istasyonu), V2V/sidelink ve Wi-Fi handover'ı. Bunlar silinmez; `durum = ilgili-kapsam-disi` olarak listede kalır ve Related Work'te tek cümleyle anılır. **Araçlı UE'nin karasal hücreler arasındaki handover'ı dahildir** (değişken hız ve otoyol profillerimize yakın).
- X2: Yalnızca mmWave beam yönetimi (hücreler arası HO yok).
- X3: Nicel değerlendirme içermeyen pozisyon/vizyon yazıları. Survey'ler dışlanmaz; snowballing kaynağı olarak tutulur.
- X4: Tam metne erişilemeyen ve özetinden RQ'lara yanıt çıkmayan çalışmalar. (Okul hesabıyla ücretli yayınlara erişim olduğu için nadir olması beklenir.)

**RQ4 ve RQ5 için ayrı genişletme:** Testbed/RIC çalışmaları HO dışı kontrol problemleri de içerse dahil edilir (platform karşılaştırması için). RL metodolojisi çalışmaları hücresel olmasa da dahil edilir.

## 3. Kaynaklar (veritabanları)
| Veritabanı | Nasıl | Kim |
|---|---|---|
| OpenAlex | API (2026-10-20 aramaları; `aramalar/arama_kaydi.md` #1–13) | tek kodlayıcı |
| Semantic Scholar | `scripts/kaynak.py ara` (API) | tek kodlayıcı |
| arXiv | API ve web. **Ayrı bir arama yapılmadı** (arama kaydında yok); arXiv eserleri OpenAlex / Semantic Scholar ve snowballing üzerinden geldi. | tek kodlayıcı |
| IEEE Xplore | Metadata Search API (`scripts/kaynak.py --vt xp ara`; 2026-10-27'den itibaren), tam metin üniversite erişimiyle | tek kodlayıcı arar, kullanıcı indirir |
| Google Scholar | elle (bot koruması var). **Arama yapılmadı.** | Kullanıcı, isteğe bağlı |
| Snowballing | `scripts/kaynak.py atif` (geri ve ileri) | tek kodlayıcı |

## 4. Arama sorguları
Her sorgu `aramalar/arama_kaydi.md` dosyasına tarih ve sonuç sayısıyla kaydedilir.

| ID | RQ | Sorgu |
|---|---|---|
| S1 | 1, 2 | `reinforcement learning handover parameter optimization time-to-trigger hysteresis` |
| S2 | 1, 2 | `deep reinforcement learning mobility robustness optimization LTE 5G` |
| S3 | 1, 3 | `cell individual offset reinforcement learning load balancing handover` |
| S4 | 2 | `self-organizing network handover parameter optimization adaptive time-to-trigger` |
| S5 | 3 | `mobility state estimation speed-dependent time-to-trigger scaling` |
| S6 | 3 | `handover performance fast fading layer 3 filtering time-to-trigger ping-pong` |
| S7 | 4 | `srsRAN handover testbed` · `OpenAirInterface handover reinforcement learning` · `O-RAN xApp handover reinforcement learning` |
| S8 | 4 | `sim-to-real reinforcement learning radio access network testbed digital twin` |
| S9 | 5 | `contextual bandit handover` · `Bayesian optimization handover parameters` |
| S10 | 1 | `machine learning handover management survey 5G` (survey'leri yakalamak için) |

**İncelenen sonuç sayısı:** OpenAlex ve Semantic Scholar'da her sorgunun alaka sırasındaki **ilk 50 sonucu** incelendi (daha az sonuç varsa tamamı). IEEE Xplore Boolean sorgularında (XB1–XB6) sonuçların **tamamı** incelendi.

## 5. Eleme ve çıkarım
- **Başlık/özet eleme:** tek kodlayıcı yapar, kriter numarasıyla gerekçelendirir (`kaynak_listesi.csv` → `eleme_nedeni`). Kararsız kalınanlar kullanıcıya sorulur.
- **Öncelik:** A = çekirdek (tam metin okunur), B = özet düzeyi okuma yeterli, C = yalnızca künye (tabloda bir satır).
- **G1 / çekirdek adayı ölçütü (2026-11-15):** Öğrenmeye dayalı bir yöntemle (RL, haydut, çevrimiçi öğrenme, denetimli ML) handover parametresi ayarlayan ya da handover kararı veren **ve** önerisini en az bir baseline'a karşı nicel olarak kıyaslayan her çalışma G1 adayıdır. Bu ölçüte uyan her dahil eser, önceliğinden bağımsız olarak RQ2 alanları (baseline türü, MSE, uyarlamalı klasik yöntem, tohum, belirsizlik, başarısızlık ölçütü) için tam metinden kodlanır. Tam not yalnızca A eserler için yazılır.
 - **Aile, dar tanım:** A3 offset / histerezis (HOM) / TTT'yi ayarlayanlar.
 - **Aile, geniş tanım:** Dar tanıma CIO, CRE ofseti ve ölçüm eşikleri (A2, A5 vb.) eklenir.
 - Doğrudan HO kararı veren çalışmalar ayrı bir aile olarak sayılır.
 - **Ölçütün uygulanması (2026-11-15, kullanıcı onayı):**
 - *Hareketlilik:* Kıyas, UE'lerin hareket ettiği (simülasyon, iz verisi ya da gerçek ağ) bir değerlendirmede yapılmış olmalıdır. Hareketsiz kullanıcılarla yapılan tek anlık yük dengeleme gibi değerlendirmeler ölçüte uymaz. Hangi başarım ölçütünün kullanıldığı ölçütün parçası **değildir**; `basarisizlik_olcutu` alanında kodlanır (yalnızca throughput ya da yük ölçen çalışmalar dışlanmaz).
 - *"Öğrenmeye dayalı" sayılma:* Yazarların adlandırması esas alınır: yöntemi öğrenme / makine öğrenmesi olarak adlandırıyorlarsa uyar, adlandırmıyorlarsa (ör. yalnızca "regresyon modeli" ya da kural tabanlı MRO) uymaz; yöntemin gerçekten öğrenme olup olmadığı tartılmaz. Başka makalelerden alınan sayılarla yapılan kıyas da "nicel kıyas" koşulunu sağlar, ama baseline alanlarında kodlanmaz (`alinti_kiyas`). Fiilen ızgara taraması ya da artımsal arama olan yöntemler `kalibrasyon` bayrağıyla işaretlenir ve sayımlar bu eserlerle ve onlarsız, iki biçimde raporlanır.
 - *Uymayanlar silinmez:* `olcute_uyum = hayir` ve nedeniyle (konum belirtilerek) tabloda kalır.
 - **Sürüm kuralı (2026-11-15, kullanıcı onayı):** Aynı çalışmanın birden fazla sürümü bir kez sayılır. "Aynı çalışma": aynı yöntem ve aynı değerlendirme senaryosu; sonuçlar örtüşüyor. Aynı grubun farklı yöntem ya da farklı senaryo içeren yayınları ayrı çalışmadır. Esas alınan sürümün sırası: dergi > konferans > ön baskı; tür aynıysa daha kapsamlı olan; kapsam da aynıysa sonraki. Kodlama elde olan sürümden yapıldıysa bu (`pdf_surumu`) kaydedilir. Karar tam metinden verilir; yazar ya da başlık benzerliği yetmez.
- **Çıkarım:** `sablonlar/makale_notu.md` şablonuyla ve ortak soru setiyle yapılır.
- **Durma kuralı:** Snowballing, yeni dahil edilen eser çıkmayan bir tura kadar devam eder.

## 6. Değişiklik günlüğü
| Tarih | Değişiklik | Neden |
|---|---|---|
| 2026-10-20 | Taslak oluşturuldu | — |
| 2026-10-20 | X1 netleşti: araçlı HO dahil; LEO, UAV, V2V/sidelink ve Wi-Fi etiketli olarak kapsam dışı | Kullanıcı kararı |
| 2026-10-20 | Protokol onaylandı (yıl 2010–2026, S1–S10) | Kullanıcı onayı |
| 2026-10-20 | Danışman yönlendirmesi: literatür taranacak, bulgular haftalık sunulacak; bu aşamada kod beklenmiyor | 16 Ekim sonrası danışman görüşmesi |
| 2026-10-20 | Snowballing tur 2 yalnızca tur 1'de çıkan yeni çekirdek (A) eserlerden yapılır (9 eser; B/C eserlerden yapılmaz). | Tur 1'de dahil edilen 395 eserin %80'i C düzeyinde; verim düşüyor. A+B'den tur 2 binlerce yeni eser getirir. Kullanıcı kararı. Durma kuralından bilinçli sapma; makalenin yöntem bölümünde belirtilecek. |
| 2026-10-25 | X1'deki "dikey HO" netleşti (kullanıcı onayı, 2026-10-25): Wi-Fi / farklı RAT'lar arası geçişi kasteder. Aynı hücresel sistem içindeki katmanlar arası HO (ör. LTE-A makro–femto) X1 değildir. Derleme karşılaştırmasından çıkan 13 eser özet düzeyinde yeniden elendi (12 dahil, 1 elendi). | Başlık elemesinde (SB1) tutarsız uygulama tespit edildi (`sentez/derleme_karsilastirma.md` §2.3). |
| 2026-10-25 | D2 netleşti: klasik yöntem = HO parametresi uyarlayan / optimize eden yöntem; sabit karar algoritmaları ve yalnız tahmin yapan çalışmalar D2 dışı (kullanıcı onayı, 2026-10-25). | Başlık elemesi kontrolünde 56 sınır eser çıktı; ölçütün tutarlı uygulanması için. |
| 2026-10-27 | IEEE Xplore, Metadata API ile tarandı: S1–S10 birebir + Xplore'a uyarlanmış 6 Boolean sorgu (XB1–XB6; kavram blokları, sonuçların tamamı). Ayrıntı: `aramalar/arama_kaydi.md`. | Xplore düz sorguda her kelimeyi zorunlu tuttuğu için birebir sorgular 73 sonuç verdi; veritabanına özgü sözdizimine uyarlama sistematik taramalarda olağan. Kullanıcı isteği ("detaylı arama"). |
| 2026-11-15 | Belge uygulamayla uyumlu hâle getirildi: OpenAlex veritabanı tablosuna eklendi; arXiv ve Google Scholar'da ayrı arama yapılmadığı yazıldı; ilk 50 sonuç kuralı §4'e yazıldı; §2 ve §4 başlıklarındaki "taslak" ifadesi kaldırıldı. Ölçütlerde değişiklik yok. | Genel inceleme raporu A5 (`oturum_ozetleri/2026-11-15_genel_inceleme.md`). |
| 2026-11-15 | §5'e G1 / çekirdek adayı ölçütü ve aile tanımları (dar / geniş) eklendi. Ölçüte uyan B ve C eserler RQ2 alanları için tam metinden kodlanacak. | RQ2 paydası okumak için seçilen eserlere dayanıyordu; seçim ölçütü yazılı değildi (rapor A3). Kullanıcı onayı, 2026-11-15. |
| 2026-11-15 | §5'e ölçütün uygulanmasına ilişkin üç açıklama (hareketlilik koşulu; yazarların adlandırması esas, `kalibrasyon` bayrağı ve çift sayım; uymayanların tabloda kalması) ve sürüm kuralı eklendi. | İlk 6 adayın tam metin kodlamasında çıkan sınır durumlar (H711: hareketlilik yok; H2098 / H920: iki konferans sürümü, yöntem fiilen ızgara taraması). Denetim 1; kullanıcı onayı. |
| 2026-11-15 | §5 adlandırma kuralı iki yönlü yazıldı ("yeterlidir" → "esas alınır"); alıntı kıyasın ölçütü sağladığı ama baseline olarak kodlanmadığı eklendi. | Denetim 2: H969 (regresyon, yazarlar ML demiyor) ve H2098 / kumar2025 (alıntı kıyas) için kural tek yönlü kalmıştı. |
