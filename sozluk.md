# Terimler sözlüğü (ekip için)

Rehberli okumada geçen terimler. Her yeni makalede eklenir. Kısa ve sezgisel tanımlar; kesin tanım için 3GPP TS 36.331 / 38.331 ve ilgili makale.

## Hücresel ağ ve handover
| Terim | Açıklama |
|---|---|
| **UE** (User Equipment) | Kullanıcı cihazı (telefon, modem). |
| **eNB / gNB** | 4G (LTE) / 5G (NR) baz istasyonu. |
| **Site / sektör / hücre** | Site: baz istasyonunun bulunduğu yer. Bir site genelde 3 yöne bakan 3 sektörden (hücreden) oluşur. |
| **Serving cell** | UE'nin o an bağlı olduğu hücre. |
| **Handover (HO)** | UE'nin bağlantısının bir hücreden diğerine aktarılması. |
| **NR** (New Radio) | 5G'nin radyo arayüzü. **LTE**: 4G'ninki. |
| **RSRP** (Reference Signal Received Power) | Bir hücreden alınan referans sinyal gücü (dBm). Handover kararının temel ölçümü. |
| **RSRQ / SINR** | Sinyal kalitesi ölçüleri: girişime ve gürültüye göre sinyalin ne kadar temiz olduğu. |
| **Event A3** | "Komşu hücre, mevcut hücreden belirli bir pay kadar daha iyi" koşulu. Sağlanınca UE ölçüm raporu gönderir. Kabaca: komşu RSRP + CIO > kendi RSRP + A3 offset + Hys. |
| **A3 offset** | Komşunun ne kadar daha iyi olması gerektiği (dB). Büyükse handover geç, küçükse erken. **Projemizin ayarladığı parametre.** |
| **Hys** (histerezis) | Sınırda gidip gelmeyi önleyen ek tampon pay (dB). |
| **CIO** (Cell Individual Offset) | Hücre çiftine özel ek pay (dB). Belirli bir komşuya geçişi kolaylaştırır ya da zorlaştırır. **İşaret kuralı makaleye göre değişir:** 3GPP'de CIO komşunun RSRP'sine eklenir (büyük CIO → erken handover). alizadeh2025'te ise eşik tarafına eklenir (büyük CIO → geç handover). Sayıları okurken kurala bakın. |
| **TTT** (Time-To-Trigger) | A3 koşulunun kesintisiz sağlanması gereken süre (ms). Anlık dalgalanmalara kanıp handover yapmayı önler. **Projemizin ayarladığı parametre.** |
| **L3 filtre** | UE'nin RSRP ölçümlerini zaman içinde yumuşatan ortalama filtresi (filtre katsayısı K). |
| **RLF** (Radio Link Failure) | Radyo bağlantısının kopması. |
| **Geç handover** (too-late HO) | UE eski hücrede fazla kalır, sinyal zayıflar, bağlantı kopar. |
| **Erken handover** (too-early HO) | Yeni hücre henüz yeterince güçlü değilken geçilir; orada kopma ya da geri dönüş olur. |
| **Ping-pong** | İki hücre arasında kısa sürede gidip gelme. |
| **Hızlı sönümleme** (fast fading) | Sinyalin milisaniyeler içinde hızla dalgalanması (çok yollu yayılım). TTT'nin önemini belirler. |
| **Gölgeleme** (shadowing) | Bina ve engeller yüzünden sinyalin daha yavaş (metreler ölçeğinde) değişmesi. |
| **Ölçüm gürültüsü** | UE'nin RSRP'yi hatalı ölçmesi. |
| **3GPP** | Mobil iletişim standartlarını yazan kuruluş. |
| **MSE** (Mobility State Estimation) | 3GPP'nin hız ölçeklemesi: UE'nin hızına göre TTT'yi ve histerezisi küçültme. |
| **SON** (Self-Organizing Network) | Ağın kendi kendini ayarlayan özellikleri. |
| **MRO** (Mobility Robustness Optimization) | Handover sağlamlığını otomatik iyileştiren SON fonksiyonu. Kural tabanlı: erken hata çoksa handover'ı geciktirir, geç hata çoksa öne çeker. Bunu 1 dB'lik CIO adımlarıyla yapar; adımın yönü CIO işaret kuralına bağlı. |
| **MLB** (Mobility Load Balancing) | Yük dengeleme: kalabalık hücreden boş hücreye kullanıcı kaydırma. |
| **L2/L3** | Protokol katmanları 2–3 (bağlantı ve kontrol). Handover kararı L3'te (RRC) verilir. |

## Öğrenme ve optimizasyon
| Terim | Açıklama |
|---|---|
| **RL** (Reinforcement Learning) | Pekiştirmeli öğrenme. Ajan durum görür, eylem seçer, ödül alır; ödülü artıran davranışı öğrenir. |
| **Ajan / durum / eylem / ödül** | Karar veren program / ortamın gözlemi / seçilen hareket / başarı puanı. |
| **Politika** (policy) | Ajanın "bu durumda şunu yap" kuralı. |
| **DRL** (Deep RL) | Politikası derin sinir ağıyla temsil edilen RL. |
| **PPO** (Proximal Policy Optimization) | Yaygın bir DRL algoritması. Politikayı küçük, güvenli adımlarla günceller. **Projemizin öğrenicisi.** |
| **A2C** (Advantage Actor-Critic) | PPO'nun daha basit akrabası bir DRL algoritması. |
| **Q-değeri** | Bir durumda bir eylemi yapınca ileride beklenen toplam ödül. |
| **Çevrimdışı (offline) RL** | Canlı deneme yapmadan, önceden kaydedilmiş verilerden öğrenen RL. |
| **Yörünge** (trajectory) | Kayıttaki durum → eylem → ödül dizisi. |
| **DT** (Decision Transformer) | Yörüngeleri dizi gibi okuyup "bu ödülü istiyorsam ne yapmalıyım" sorusunu öğrenen çevrimdışı RL yöntemi. |
| **CQL** (Conservative Q-Learning) | Kayıtta görülmemiş eylemlerin değerini bilerek düşük tahmin eden çevrimdışı RL yöntemi. |
| **Bandit** (multi-armed bandit) | Durum geçişi olmayan, basit RL türü: "hangi seçenek en iyi" sorusunu deneyerek öğrenir. Genelde DRL'den hızlı yakınsar. |
| **BO** (Bayesian Optimization) | Az denemeyle en iyi ayarı bulmaya çalışan kara kutu optimizasyon yöntemi. |
| **Kara kutu** (black-box) optimizasyon | Sistemin içini bilmeden, yalnızca "bu ayarla sonuç ne" diye deneyerek en iyi ayarı arama. |
| **Izgara araması** (grid search) | Tüm ayar kombinasyonlarını düzenli bir ızgarada tek tek deneme. |
| **Optuna / TPE** | Optuna: Python hiperparametre optimizasyon kütüphanesi. TPE (Tree-structured Parzen Estimator): iyi sonuç veren bölgelere daha çok deneme yapan akıllı arama yöntemi. |
| **Hiperparametre** | Öğrenme algoritmasının kendisinin ayarları (öğrenme hızı, ağ boyutu vb.). |
| **Tohum** (seed) | Rastgeleliği belirleyen başlangıç sayısı. Farklı tohumlar = deneyin bağımsız tekrarları. |
| **Std / GA** | Standart sapma (sonuçların dağılması) / güven aralığı (gerçek değerin bulunduğu tahmini aralık). |
| **Medyan** | Sıralanmış sonuçların ortadaki değeri. Uç değerlerden ortalama kadar etkilenmez. |

## Değerlendirme dili
| Terim | Açıklama |
|---|---|
| **Baseline** | Yeni yöntemin karşılaştırıldığı referans yöntem. |
| **Zayıf baseline** | Ayarlanmamış, keyfi seçilmiş sabit değer (ör. 3GPP varsayılanı). Kazancı şişirir. |
| **Güçlü baseline** | O senaryo için en iyi sabit ayar ya da kendini kalibre eden yöntem (MRO). |
| **Headroom** | İyileştirme payı: en iyi sabit ayar ile ulaşılabilecek en iyi sonuç arasındaki fark. |
| **Kalibrasyon kazancı** | Varsayılan ayardan, o ağ için doğru sabit ayara geçmenin kazancı. |
| **Uyarlama (adaptasyon) kazancı** | Ayarı zaman içinde koşullara göre değiştirmenin, en iyi sabit ayara ek kazancı. |
| **ns-3** | Açık kaynak ağ simülatörü (LTE modülü var). |
| **SB3** (Stable-Baselines3) | Hazır RL algoritmaları kütüphanesi (PPO, A2C…). |
| **Sim-to-real gap** | Simülasyonda öğrenilen davranışın gerçek sistemde aynı çalışmaması. |

## Eklenenler (2026-10-24: 2–11 numaralı eserlerden)

### Hücresel ağ ve handover
| Terim | Açıklama | Geçtiği eser |
|---|---|---|
| **HOF** (Handover Failure) | Handover tamamlanamadan bağlantının kopması. Sahada çok düşük (~%0.08). | vasudeva, legg, kalntis |
| **MTBH** (Mean Time Between Handovers) | İki handover arasındaki ortalama süre. Büyükse handover seyrek (iyi). | legg |
| **T310 / Q_out** | Q_out: Bağlantı kalitesinin "kötü" sayıldığı SINR eşiği. T310: SINR bu eşiğin altına düşünce başlayan sayaç; dolarsa RLF ilan edilir. | legg, benzaghta |
| **HetNet** (Heterogeneous Network) | Büyük (makro) ve küçük (piko) hücrelerin birlikte çalıştığı ağ. | vasudeva |
| **MUE / PUE** | Makro hücreye / piko hücreye bağlı kullanıcı. | vasudeva |
| **Kalış süresi** (sojourn / time-of-stay) | UE'nin bir hücrede geçirdiği süre. Ping-pong tanımında kullanılır. | vasudeva, benzaghta |
| **L1 filtre / Td** | L1: RSRP örneklerinin kısa ortalaması (ör. 40 ms × 5). Td: filtrelenmiş değerin üretilme periyodu. | vasudeva, benzaghta |
| **IIR filtre** | Geçmiş değerleri ağırlıklı olarak hatırlayan yumuşatma filtresi. L3 filtre bu türdendir (katsayı K ya da a). | vasudeva, legg |
| **Ped-B / EPA / EVA / ETU** | 3GPP'nin standart çok yollu (hızlı sönümleme) kanal profilleri: yaya, araç, şehir. | legg |
| **Jakes / Rayleigh sönümleme** | Hıza bağlı Doppler ile zamanla değişen hızlı sönümleme modeli. | (öneri) |
| **Nakagami sönümleme** | İstatistiksel bir hızlı sönümleme modeli. | karmakar |
| **Friis** | Serbest uzay yol kaybı formülü. Sönümleme modeli değildir. | karmakar |
| **FSPL** (Free-Space Path Loss) | Serbest uzay yol kaybı. | barker |
| **Doppler** | Hareket nedeniyle sinyal frekansının kayması. | barker, karmakar |
| **AWGN** | Sinyale eklenen basit beyaz gürültü (termal gürültü modeli). | barker |
| **Ray tracing** | Sinyalin binalardan yansıyıp kırılarak yayılmasını 3B harita üzerinde hesaplama (ör. Sionna RT). | benzaghta |
| **3GPP set-1 / set-5** | 3GPP'nin iki uç sabit ayarı. Set-1: TTT 480 ms, offset 3 dB (temkinli). Set-5: TTT 40 ms, offset −1 dB (aceleci). | benzaghta |
| **mmWave** | 24 GHz üstü yüksek frekanslar; çok hızlı ama menzili kısa, engellere hassas. | karmakar |
| **gNB** | 5G baz istasyonu. | karmakar |
| **PRB** (Physical Resource Block) | Radyo kaynağının paylaştırılabilir en küçük birimi. | barker, polese |
| **Dilimleme** (slicing): eMBB / URLLC / mMTC | Aynı fiziksel ağı hizmet türlerine göre sanal dilimlere bölmek: yüksek hız / düşük gecikme / çok sayıda düşük hızlı cihaz. | barker, polese |
| **Zamanlayıcı** (scheduler): RR / PF / WF | PRB'leri kullanıcılara dağıtma kuralı: sırayla / adalet + kanal kalitesi / iyi kanala daha çok. | barker, polese |
| **EN-DC** (E-UTRA–NR Dual Connectivity) | UE'nin aynı anda bir 4G ve bir 5G hücreye bağlı olması. | busacca |
| **PSCell** | EN-DC'de UE'nin bağlı olduğu ana 5G hücresi. | busacca |
| **Trafik yönlendirme** (traffic steering) | Kullanıcıları hangi hücrenin taşıyacağına karar vermek. | busacca |
| **THO** (Traditional Handover) | Geleneksel, A3 + TTT ile tetiklenen handover. | kalntis |
| **CHO** (Conditional Handover) | 5G yöntemi: Ağ aday hücreleri önceden hazırlar, UE koşul sağlanınca kendisi geçer. **CL:** hazırlanan aday sayısı. | kalntis |
| **OTFS** | Hızlı hareket için tasarlanmış bir modülasyon (REM baseline'ının temeli). | karmakar |

### O-RAN ve platform
| Terim | Açıklama | Geçtiği eser |
|---|---|---|
| **O-RAN** (Open RAN) | Baz istasyonu yazılımını parçalara ayırıp aralarına açık arayüzler koyan mimari. | barker, polese, busacca |
| **RIC / near-RT RIC** | Baz istasyonunu dışarıdan izleyip kontrol eden platform; near-RT: 10 ms – 1 s döngü. | barker, polese |
| **xApp** | Near-RT RIC üzerinde çalışan uygulama (ör. RL ajanı). | barker, polese, busacca |
| **E2 arayüzü** | RIC ile baz istasyonu arasındaki standart arayüz (ölçümler ve komutlar). | barker, polese |
| **OSC** | O-RAN Software Community; açık kaynak O-RAN yazılımları. | barker, polese |
| **KPI / KPM** | Temel performans göstergesi / ölçümü. | barker, polese |
| **SDR / USRP** | Yazılım tanımlı radyo / yaygın bir SDR donanımı. | polese |
| **Colosseum / MCHEM** | ABD'de büyük kablosuz ağ emülatörü / FPGA tabanlı kanal emülatörü. | polese |
| **OTA** (over-the-air) | Sinyalin gerçekten havadan gittiği test. | polese |
| **srsRAN 4G / 5G SA** | Açık kaynak protokol yığını; 4G sürümü (bizim kullandığımız) ve bağımsız 5G sürümü. | barker |
| **Open5GS** | Açık kaynak çekirdek ağ yazılımı. | barker |
| **ZMQ** (ZeroMQ) | Programlar arası mesajlaşma; srsRAN'da radyo donanımının yerine yazılım bağlantısı. | barker |
| **GNU Radio** | Açık kaynak sinyal işleme yazılımı (kanal modeli uygulamak için). | barker |
| **ns-O-RAN** | ns-3'ü gerçek bir near-RT RIC'e bağlayan çerçeve. | busacca |

### Öğrenme ve optimizasyon
| Terim | Açıklama | Geçtiği eser |
|---|---|---|
| **Kalman filtresi** | Gürültülü ölçümlerden gerçek değeri ve bir sonraki değeri tahmin eden klasik yöntem. | karmakar |
| **SARSA** | Tablo tabanlı bir RL algoritması (durum-eylem-ödül-durum-eylem). | karmakar |
| **Q-tablosu** | Her durum-eylem çifti için Q-değerini tutan tablo. | karmakar |
| **ε-greedy** | ε olasılıkla rastgele dene (keşif), kalan durumda en iyi bilineni seç (sömürü). | karmakar, busacca |
| **Keşif / sömürü** (exploration / exploitation) | Yeni seçenek denemek / bilinen en iyiyi kullanmak. | karmakar, busacca |
| **Ablasyon** | Yöntemin parçalarını tek tek çıkarıp her birinin katkısını ölçen deney. | karmakar, parragavillamar |
| **Gauss süreci** (GP) | Her nokta için tahmin ve belirsizlik veren istatistiksel model; BO'nun temeli. | benzaghta |
| **HD-BO / TuRBO** | Yüksek boyutlu Bayes optimizasyonu / onun güven bölgesine dayanan bir algoritması. | benzaghta |
| **Aktarım öğrenmesi** (transfer learning) | Bir durumda öğrenileni başka bir durumda başlangıç olarak kullanmak. | benzaghta |
| **DQN / REM** | Q-değerlerini sinir ağıyla öğrenen derin RL / çevrimdışı eğitim için sağlam bir DQN çeşidi. | busacca |
| **Bağlamsal / çok oyunculu bandit** | Bağlama göre seçen bandit / birden fazla ajanın aynı anda seçtiği bandit. | busacca, karmakar |
| **γ** (gamma, indirim katsayısı) | Gelecekteki ödüllere verilen önem. γ = 0 olan PPO pratikte bağlamsal bandit gibidir. | busacca tartışması |
| **Zamansal kredi atama** | Bir ödülün hangi geçmiş eylemden kaynaklandığını bulma problemi. | busacca tartışması |
| **Örnek verimliliği** (sample efficiency) | İyi sonuca ulaşmak için gereken deneme sayısı. | benzaghta, busacca |
| **Entropi** (RL'de) | Politikanın ne kadar rastgele davrandığı. | polese |
| **Otomatik kodlayıcı** (autoencoder) | Çok boyutlu veriyi birkaç sayıya sıkıştıran sinir ağı. | polese |
| **Meta-öğrenme** | Burada: Birkaç basit öğrenicinin (uzman) kararlarını o anki başarılarına göre ağırlıklandıran üst öğrenici. | kalntis |
| **OGD** (Online Gradient Descent) | Her yeni veriyle kararı biraz düzelten çevrimiçi öğrenici. | kalntis |
| **Dinamik pişmanlık** (dynamic regret) | Algoritmanın kaybı ile her an en iyi kararı bilen rakibin kaybı arasındaki fark. Sıfıra yaklaşıyorsa değişen ortama yetişiyor demektir. | kalntis |
| **Oracle** | Her koşulda en iyi kararı önceden bilen hayali politika; üst sınır olarak kullanılır. | edvardsen tartışması |
| **Duvar saati süresi** (wall-clock) | Bir işin gerçek hayatta aldığı süre. | polese |
| **Dijital ikiz** (digital twin) | Gerçek ağın simülasyon kopyası. | benzaghta |
| **Surrogate** | Projemizde srsRAN'siz, aynı kanal, ödül ve gözlem koduyla çalışan hızlı simülasyon ikizi. | proje |

### İstatistik ve tarama yöntemi
| Terim | Açıklama | Geçtiği eser |
|---|---|---|
| **CDF** | "Örneklerin yüzde kaçı şu değerin altında?" eğrisi. | barker, polese |
| **Yüzdelik** (percentile) | Örn. 5. yüzdelik: Sonuçların %5'inin altında kaldığı değer; kötü durumları gösterir. | polese |
| **IQM** | Uç değerler atılarak alınan ortalama (orta %50'nin ortalaması). | agarwal2021 (rliable) |
| **Bootstrap güven aralığı** | Sonuçları yeniden örnekleyerek hesaplanan belirsizlik aralığı. | agarwal2021 |
| **Çatallanan yollar bahçesi** | Sonuçlara bakıp en iyi görünen ölçütü seçerek sonuçları istemeden şişirme. | polese tartışması |
| **Seçim yanlılığı** (cherry-picking) | İddiayı destekleyen örnekleri seçip desteklemeyenleri göstermemek. | karmakar tartışması |
| **SLR / SLM** | Sistematik literatür taraması (belirli soruya derin) / haritalaması (alanın haritası). | parragavillamar |
| **Krippendorff alfa** | İki kodlayıcının uyumunu ölçen istatistik (≥ 0.75 iyi). | parragavillamar |
| **Kitle kaynaklı veri** (crowdsourced) | Kullanıcı telefonlarındaki uygulamaların topladığı ölçümler. | kalntis |
