---
bibkey: yajnanarayana20205g
baslik: "5G Handover using Reinforcement Learning (Yajnanarayana; Rydén; Hévizi)"
okuma: tam-metin
rq: [1, 5]
oncelik: A
tarih: 2026-10-20
dogrulama: tam-metin okumasi
---

# yajnanarayana20205g

## Tek cümlede
Ericsson'un HO hedef seçimini merkezi bir bağlamsal çok kollu haydut (CMAB, tablo Q-learning) olarak kurduğu, bağlamı erişim-ışını RSRP'leri, ödülü HO sonrası bağlantı-ışını RSRP'si olan ve üç sentetik/ITU UMa ortamında A3 (Delta=0, TTT=0) yöntemine karşı 0.3-0.7 dB ortalama ışın kazancı raporlayan çalışma (arXiv 1904.02572v4, 2020).

## Bize ilgisi
Doğrudan HO kararı (hedef baz istasyonu seçimi) yapan RL'in erken ve çok atıf alan örneği; A3 parametresi ayarlamıyor, dolayısıyla bizim problemimizden farklı sınıf (RQ1 sınıflandırması için). Baseline bilerek Delta=0, TTT=0 seçilmiş, çünkü RL ping-pong'u cezalandırmıyor (Böl. V) — ping-pong, RLF ve HO sayısı ölçülmüyor; tek metrik ortalama link-ışın gücü. Eğitim çevrimdışı (epsilon=1 rastgele yürüyüş), çalışma sırasında saf sömürü ve en yakın bağlam (Öklid) eşlemesi. Hızlı sönümleme, gürültü, hız yok; 10 bölüm (10 000 adım), GA yok. karmakar2023'ün 'CMAB' baseline'ı budur. EK (kontrol 2026-10-24): (1) Algoritma 1'de Q-tablosu yalnız (durum, eylem) için ortalama anlık ödülle güncelleniyor (bootstrap / γ yok); yani 'Q-learning' adı verilse de yöntem bir bağlamsal haydut ortalama tahmincisi — özetteki 'uzun vadeli fayda' ifadesiyle uyuşmuyor. (2) Bilgi asimetrisi: baseline (Algoritma 2) yalnız erişim ışını RSRP'sini görüyor; CMAB, eğitimde gözlenen link-ışını RSRP'sini (ödül) Q-tablosunda saklıyor. Kazanç, öğrenmeden çok link-ışını bilgisinin kullanılmasından gelebilir; link-ışını ölçümünü kullanan öğrenmesiz bir kural denenmemiş. (3) Env-3 (WINNER UMa) kazancı metinde 0.3-0.5 dB; özetteki 0.3-0.7 dB tüm ortamları kapsıyor. (4) Eğitim ve değerlendirme aynı ortamda; genelleme test edilmiyor. (5) Metinde ε değerleri bir yerde ters yazılmış ('offline training (ε=0) ... online exploitation (ε=1)'); Algoritma 1 açıklamasında eğitimde ε=1.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | doğrudan HO kararı (hedef BS seçimi) |
| platform | sistem emülatörü sentetik veri + ITU/WINNER UMa ortamı |
| gercek_yigin | hayir |
| kontrol_edilen | hedef BS (kol); A3 parametresi değil |
| ogrenici | CMAB, tablo Q-learning (çevrimdışı rastgele keşif + çevrimiçi sömürü) |
| hucre_ue | Env-1/2 sentetik (2-7 BS), Env-3: 7 site/21 BS, 1 erişim + 8 link ışını |
| hiz | belirtilmiyor (yarı-deterministik adımlı hareket) |
| hizli_sonumleme | hayir (yol kaybı üssü 3.1 / WINNER UMa) |
| olcum_gurultusu_l3 | hayir |
| baseline_listesi | 3GPP erişim-ışını A3 (Delta=0, TTT=0) |
| sabit_baseline_ayarli | hayir (bilerek 0/0) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | Ortalama link-ışın gücü kazancı 0.3-0.7 dB (pratik ortamlar), tüm bölümlerde pozitif (Şekil 8-9) |
| tohum_ga | 10 bölüm x 10 000 adım; GA yok |
| kod_acik | hayir |
| rq | RQ1,RQ5 |

