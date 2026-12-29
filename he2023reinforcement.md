---
bibkey: he2023reinforcement
baslik: "A Reinforcement Learning Handover Parameter Adaptation Method Based on LSTM-Aided Digital Twin for UDN"
okuma: tam-metin
rq: [3]
oncelik: A
tarih: 2026-10-20
dogrulama: tam-metin okumasi
---

# he2023reinforcement

## Tek cümlede
UDN'de durumu 'sönümleme standart sapması' (1-4 dB), eylemi (Hys, TTT) çifti olan DQN ile HO parametresi seçen; HO hatası ve ping-pong'u RSRP dizisinden tahmin eden LSTM 'dijital ikiz' ile sanal ödül üreterek yakınsamayı hızlandıran çalışma (Sensors 2023).

## Bize ilgisi
A17 açısından kavramsal olarak en doğrudan iş: en iyi (Hys, TTT)'nin sönümleme şiddetine bağlı olduğunu açıkça modelliyor — az sönümlemede agresif (düşük Hys/TTT), çok sönümlemede tutucu (yüksek Hys/TTT) parametre gerektiğini savunuyor (Böl. 3). Bu, 'uyarlamanın değeri sönümleme değişkenliğinden doğar' argümanını destekliyor; testbed'e kanal dalgalanması eklemek için gerekçe. Kazanç sönümleme arttıkça büyüyor: 3-4 dB aralığında etkin HO oranı ~%16, 1-2 dB'de ~%7 iyileşme (Böl. 5; kontrol 2026-10-24: Şekil 15 tartışmasına göre bu %7-16 **rastgele parametre stratejisine** göre; DQN'e göre %2-3). Zaaflar: baseline'lar sıradan DQN ve rastgele parametre stratejisi (+%10.9) — sabit 3GPP ayarı veya sönümleme düzeyine göre ayarlanmış sabit tablo yok (oysa durum tek boyutlu, basit bir arama tablosu karşılaştırması doğal olurdu); etkin HO oranı DTe-DQN %83.1 vs DQN %80.4; simülasyon ayrıntıları çok az (Tablo 1'de yalnız algoritma parametreleri ve ISD 50 m — görüntüden kontrol edildi; hız, hücre sayısı, sönümleme modeli yok); tohum/GA yok.

## Tam metin analizi (2026-10-22)
| Alan | Değer |
|---|---|
| problem_turu | HO parametre (Hys+TTT) seçimi, sönümleme düzeyine koşullu |
| platform | özel simülasyon platformu (ayrıntı yok) |
| gercek_yigin | hayir |
| kontrol_edilen | (Hys, TTT) ayrık kombinasyonları |
| ogrenici | DQN + LSTM tabanlı dijital ikiz (sanal ödül), 'DTe-DQN' |
| hucre_ue | UDN, ISD 50 m (diğerleri belirtilmiyor) |
| hiz | belirtilmiyor |
| hizli_sonumleme | sönümleme std 1-4 dB durum değişkeni (model ayrıntısı yok) |
| olcum_gurultusu_l3 | belirtilmiyor |
| baseline_listesi | sıradan DQN, rastgele parametre stratejisi |
| sabit_baseline_ayarli | hayir |
| mse_karsilastirma | hayir |
| adaptif_klasik_baseline | hayir |
| kazanc_ozeti | Etkin HO oranı DTe-DQN %83.1 vs DQN %80.4 (+%2.7), rastgeleye göre +%10.9; 3-4 dB sönümlemede ~%16, 1-2 dB'de ~%7 iyileşme (Şekil 7, 12) |
| tohum_ga | belirtilmiyor |
| kod_acik | hayir |
| rq | RQ3 |

