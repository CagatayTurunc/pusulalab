# Tasarım karar kaydı

Bu kayıt, ilk prototipteki kararları ve bunları yeniden değerlendireceğimiz koşulları açıklar. Öğrenci tarafından kişisel inceleme aşaması açıktır.

| Karar | Seçim ve gerekçe | Sınır / yeniden değerlendirme koşulu |
|---|---|---|
| ADR01 Sıçrama filtresi | Son kabul edilen noktaya göre hız; kopukluk süresini hesaba katar | İlk nokta bozuksa ve uzun kesintide güvenilirlik azalır |
| ADR02 Boşluk doldurma | Zamana göre doğrusal interpolasyon; ödevin basitlik hedefiyle uyumlu | Gelecek ölçüm gerekir; gerçek zaman hedefinde değişir |
| ADR03 Parametre yönetimi | Komut satırından eşikler ve HSV aralıkları | Deney sayısı artarsa yapılandırma dosyası düşünülebilir |
| ADR04 Boyut eşiği | Varsayılan %6; ödevde tavsiye edilen değer | Alt sınır %5; kendi deneyinde gerekçe kaydet |
| ADR05 Süre ve saat | Kamera monotonik süre; videoda kaynak FPS; ekranda sistem saati | Değişken FPS kaynakta zaman damgası gerekir |
| ADR06 Çoklu kontur | En büyük geçerli kontur; kolay açıklanabilir seçim | Aynı renkli iki nesnede kimlik korunmaz |
| ADR07 Türkçe metin | Pillow + sistem TTF | Taşınabilirlik için --font ile açık yol |
| ADR08 Başlangıç görünürlüğü | Özel GitHub deposu | Teslimde değerlendiricinin erişimi ayrıca tamamlanmalı |
| ADR09 Kanıtın kökeni | Sentetik veri/video açık etiketli; kişisel kayıt ayrı | Yeni deneyin tarihini ve kaynağını kaydet |

Karar değiştirirken nedenini, bağlı gereksinimi, test etkisini ve gözlenen sonucu aynı commit içinde güncelle.
