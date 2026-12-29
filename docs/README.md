# Dokümantasyon

| Dosya | Ne zaman okunur |
|---|---|
| [mimari_ve_calistirma.md](mimari_ve_calistirma.md) | Sistemin bugünkü hali, portlar, kontrol döngüsü, çalıştırma komutları |
| [kurulum_rehberi.md](kurulum_rehberi.md) | Sıfırdan kurulum: Open5GS, yamalı srsRAN, konfigürasyonlar |
| [mvp_demo.md](mvp_demo.md) | MVP demosu: hangi komut, hangi sırayla, ne gösterir |
| [deney_kayitlari.md](deney_kayitlari.md) | Bütün eğitim ve ölçüm deneylerinin kaydı (Deney 1–19) |
| [hatalar_ve_cozumler.md](hatalar_ve_cozumler.md) | Çözülmüş hatalar (H01–H28) ve açık sorunlar (A1–A31) |
| [ns3_notlari.md](ns3_notlari.md) | ns-3 kurulumu, kaynak koddan doğrulanan bulgular, hız ölçümleri, plan |
| [proje_sartnamesi.md](proje_sartnamesi.md) | Başlangıç proje önerisi (uygulamayla farklar başta yazılı) |
| [figures/](figures/) | Erken fazlardan grafikler (tarihsel; geçerli deneylere ait değil) |

## Dokümantasyon kuralları

1. Mimariyi etkileyen bir değişiklik `mimari_ve_calistirma.md`'ye; bulunan ya da çözülen bir hata
   `hatalar_ve_cozumler.md`'ye; biten bir deney `deney_kayitlari.md`'ye yazılır.
2. Sonuç yazarken referans verilir: oracle, en iyi sabit, 3GPP ve rastgele. "Kusursuz",
   "sertifika" gibi kanıtsız ifadeler kullanılmaz.
3. Deney sonuçları ön gözlemdir; kanıt olarak yazılmadan önce ikinci bir ortamda tekrarlanır.
4. Hiçbir dokümana şifre, token veya kişisel anahtar yazılmaz.
