# Sistematik literatür taraması

Bu klasör, projenin literatür ve pazar incelemesi aşamasının (SENG 491, Hafta 4–7) çıktılarını
içerir. Yöntem, PRISMA 2020 akışının sadeleştirilmiş bir sürümüdür: protokol → arama →
başlık/özet eleme → tam metin eleme → çıkarım → sentez; ayrıca geriye ve ileriye atıf taraması
(snowballing). Protokol aramadan **önce** sabitlenmiştir.

## Araştırma soruları

| RQ | Soru |
|---|---|
| RQ1 | Handover parametrelerini öğrenmeye dayalı yöntemlerle ayarlayan çalışmalar hangi state, action, reward ve öğrenici tasarımlarını kullanıyor? |
| RQ2 | Raporlanan kazançlar hangi baseline'lara karşı ölçülmüş? Ayarlanmış sabit ayar, 3GPP hız ölçeklemesi (MSE) ya da klasik MRO/SON kullanılmış mı? |
| RQ3 | Hangi senaryo koşullarında adaptif ayar sabit ayardan anlamlı kazanç sağlıyor? TTT'nin işlevi nasıl kurulmuş? |
| RQ4 | Hangi değerlendirme ortamları kullanılmış? Gerçek protokol yığını üzerinde RL ile HO parametre kontrolü yapan bir çalışma var mı? |

## Dosyalar

| Yol | İçerik |
|---|---|
| [protokol.md](protokol.md) | Tarama protokolü: RQ'lar, dahil/hariç ölçütleri, veri tabanları, sorgular, değişiklik günlüğü |
| [aramalar/](aramalar/) | Arama kaydı, aday havuzları, başlık/özet eleme tabloları, ham sonuç TSV'leri |
| [notlar/](notlar/) | Çekirdek eserlerin tek tek okuma notları (`<bibkey>.md`), 92 dosya |
| [sentez/](sentez/) | RQ2 ve RQ3 sentezleri, kodlama tabloları, related work taslağı ve kaynak haritası, platform karşılaştırması, sözlük |
| [kaynaklar.bib](kaynaklar.bib) | Doğrulanmış kaynakça (BibTeX) |
| [kaynak_listesi.csv](kaynak_listesi.csv) | Taranan bütün kayıtların künye ve durum listesi |
| [kaynakca_kontrol/](kaynakca_kontrol/) | Kaynakça bağlantılarının kontrol çıktısı |

## Projeye etkisi (özet)

- **RQ2'nin ana bulgusu:** literatürdeki kazanç iddialarının büyük kısmı zayıf baseline'lara karşı
  ölçülmüş; ayarlanmış sabit ayarla karşılaştıran çalışma azınlıkta. Bu, projenin baseline
  seçimini belirledi: oracle / en iyi sabit / 3GPP / rastgele.
- **RQ3:** TTT'nin işlevi (dalgalanmayı süzmek) ancak hızlı sönümleme ve ölçüm hatası varken
  ortaya çıkıyor. Kendi kanal modelimizde bunlar başta yoktu; eklenmesi karara bağlandı.
- **RQ4:** gerçek protokol yığını üzerinde çalışma sırasında A3/TTT kontrolü yapan çalışma
  bulunamadı. Projenin yenilik iddiası buraya dayanıyor.

## Sınırlılıklar

Kodlamayı tek kodlayıcı yaptı; ikinci kodlayıcı uyumu henüz ölçülmedi (SENG 492'de zorunlu).
İki okuma düzeyi kullanıldı: çekirdek eserler tam notla, aday eserler tam metinden yalnız ilgili
alanlar için hafif kodlamayla. Sayılar bu yüzden her yerde çekirdek / aday / toplam diye ayrı
verilir.
