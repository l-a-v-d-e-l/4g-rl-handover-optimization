---
bibkey: asghari2021reinforcement
baslik: "Reinforcement Learning Based Mobility Load Balancing with the Cell Individual Offset"
okuma: tam-metin
rq: [1, 3]
oncelik: A
tarih: 2026-10-20
dogrulama: tam-metin okumasi
---

# asghari2021reinforcement

## Tek cümlede
Yük dengeleme için hücre çifti CIO'sunu (0-12 dB, 1 dB adım) dört durumlu (ana/komşu hücre aşırı yüklü mü) tablo Q-learning ve SARSA ile seçen; 7 site/21 hücreli sistem simülasyonunda sabit 0, 6 ve 12 dB CIO'ya karşı aşırı yük oranlarıyla değerlendiren kısa konferans makalesi (IEEE VTC2021-Spring).

## Bize ilgisi
Sabit baseline'a karşı RL kazancının 'metrik seçimine' bağlı olduğunun açık örneği: ana hücrenin aşırı yük oranını Q-learning %58, SARSA %56 azaltırken sabit 12 dB %66 azaltıyor (sabit daha iyi); ancak komşuları aşırı yüklemeyi de katan bileşik metrikte (Ct) RL %46-48, sabit 12 dB yalnız %20 iyileştiriyor (Böl. IV, Şekil 2-4). Ara sabit CIO değerleri (ör. 2-4 dB) denenmemiş — bileşik metrikte en iyi sabit değerin RL'e ne kadar yaklaşacağı bilinmiyor; sabit baseline'lar ayarlanmamış uç değerler. Durum uzayı çok kaba (4 durum), zaman çözünürlüğü 27 s (4 km/h yaya, 30 m adım), HO ölçütleri (ping-pong/RLF) yok. 10 tekrar ortalaması, GA yok. Problem MLB, MRO değil. EK (kontrol 2026-10-24; sayılar doğrulandı): (1) Ct = Ca + Cn (eşit ağırlıklı toplam, Denk. 10); RL'in cezası ise εA + β·εN, β = 10 (komşu aşırı yükü 10 kat ağır; Denk. 3). Sabit CIO'lar komşuyu hiç gözetmiyor; bileşik ölçütte sabitlerin kötü çıkması bu yüzden beklenen bir sonuç. Basit bir kural ('komşu aşırı yüklü değilse yüksek CIO, yüklüyse 0') 4 durumlu politikayı büyük ölçüde ifade edebilir; denenmemiş. (2) MLB'ye katılmayan yoğun/orta komşularda aşırı yük her yöntemde ≈%18 artıyor (Böl. IV, Cun); yazarlar 'şaşırtıcı' diyor, açıklamıyor. (3) Şekil 6'nın alt yazısı metinle uyuşmuyor ('1 gün, 1 dakika çözünürlük, 1008 örnek, 100 koşu ortalaması, γc...') — başka bir çalışmadan kalmış gibi; 1 gün x 1 dk = 1440, 1008 değil. (4) Durdurma kuralı: aynı eylem art arda 10 kez seçilirse bölüm biter (Algoritma 4). (5) 3 saat / 27 s = 400 hareket tutarlı. Yazarlar: Asghari, Öztürk, Hämäläinen (kaynaklar.bib).

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | yük dengeleme (CIO) |
| platform | özel sistem simülasyonu |
| gercek_yigin | hayir |
| kontrol_edilen | CIO 0-12 dB (13 ayrık değer), yalnız hafif yüklü komşulara |
| ogrenici | tablo Q-learning ve SARSA (4 durum) |
| hucre_ue | 7 makro site x 3 = 21 hücre, ISD 500 m; hücre başına M=100 x rho hareketli + sabit UE |
| hiz | 4 km/h (27 s'de 30 m adım) |
| hizli_sonumleme | belirtilmiyor |
| olcum_gurultusu_l3 | belirtilmiyor |
| baseline_listesi | sabit CIO 0, 6, 12 dB |
| sabit_baseline_ayarli | hayir (uç değerler) |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | Ana hücre aşırı yük: QL -%58, SARSA -%56, sabit 12 dB -%66, 6 dB -%34; komşu aşırı yük artışı: QL %38, SARSA %42 vs 6 dB %233, 12 dB %374; bileşik Ct: QL -%48, SARSA -%46, 12 dB -%20 (Şekil 2-4) |
| tohum_ga | 10 tekrar ortalaması; GA yok |
| kod_acik | hayir |
| rq | RQ1,RQ2 |

