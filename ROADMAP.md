# PusulaLab yol haritası

Aşamalar takvimden önce çıkış ölçütlerine göre kapanır. Referans kodun bulunması, kişisel çalışmanın tamamlandığı anlamına gelmez. Son güncelleme: 28 Kasım 2026.

| Aşama | Hedef tarih | Çıkış ölçütü | Durum |
|---|---|---|---|
| M0 Kapsam ve analiz | 27 Kasım | İsterler kimlikli, belirsizlikler yazılı | İlk sürüm hazır |
| M1 Tasarım ve mimari | 27-28 Kasım | Akışlar, modüller, parametreler ve karar gerekçeleri anlaşılır | İlk sürüm hazır; kişisel inceleme açık |
| M2 Görev 1 deneyi | 28 Kasım | Kod yeniden çalıştırılmış; eşik etkisi kendi ifadelerinle açıklanmış | Kullanıcı üç eşiği çalıştırdı; görsel gözlem günlüğe kaydedildi; kişisel açıklama geliştiriliyor |
| M3 Görev 2 deneyi | 28-29 Kasım | Kendi nesnen/kendi videonla alan, boyut, kayıp ve ışık testleri | Kamerada yeşil tespit ve uygun durum görüldü; kullanıcı sayaç sıfırlamayı doğruladı. Küçük nesne sentetik videoda doğrulandı; gerçek kamera alan/boyut ve ek ışık kontrolleri açık |
| M4 Doğrulama | 29 Kasım | Otomatik testler ve gerçek deney kanıtları ilişkilendirilmiş | Yerel testler geçti; gerçek deney açık |
| M5 Anlatım ve teslim | 29-30 Kasım | Kişisel README, 3-5 dk sesli demo ve erişilebilir bağlantılar | Açık |

## Sıradaki çalışma

Görev 1 ve kamera deneyindeki doğrulanan adımlar [deney günlüğüne](docs/08-deney-gunlugu.md) işlendi. Küçük nesne davranışı sentetik videoda kullanıcı tarafından doğrulandı. Gerçek kameradaki alan/boyut gözlemleri açık; ikinci ışık koşulu ek doğrulamadır. Sonrasında kişisel README ve sesli video tamamlanacak.

- [ ] `docs/01` ve `docs/02` dosyalarını oku; her isterin neyi ölçtüğünü kendi cümlelerinle anlat.
- [x] Kullanıcı kendi terminalinde sanal ortamı kurup Görev 1 eşik deneyini çalıştırdı; çıktılar kontrol edildi.
- [ ] Otomatik test komutunu kullanıcı olarak çalıştır ve sonuçlarını incele.
- [ ] `results/gorev1/metrics.json` değerlerini kontrol et; 73 ve 81 satırlık karşılaştırmanın farkını açıkla.
- [x] 15, 20 ve 30 m/s ayarları farklı çıktı klasörlerinde çalıştırıldı; ilk gözlem günlüğe kaydedildi.
- [x] Gerçek kamera kaynağında telefondaki yeşil örnek tespit edildi; uygun durumda sayaç görüldü.
- [x] Nesneyi kaldırınca ve yeniden gösterince sayaç sıfırlaması kullanıcı tarafından doğrulandı.
- [x] Küçük nesne koşulu sentetik videoda kullanıcı tarafından doğrulandı.
- [ ] Gerçek kamerada tespit sürerken alan dışına taşı; küçük nesne davranışını ayrıca gözle.
- [ ] İsteğe bağlı ek kontrol: ikinci ışık koşulundaki davranışı kaydet.

## Görev listesi ve bağımlılıklar

| İş | Ön koşul | Tamamlanma kanıtı |
|---|---|---|
| W01 İsterleri kişisel inceleme | M0 | Belirsizlikler ve açıklama notu |
| W02 Kurulum ve yeniden üretim | W01 | Çalıştırılan komutlar, ortam bilgisi |
| W03 GNSS eşik deneyi | W02 | Üç ayarın metriği ve kendi yorumun |
| W04 HSV kalibrasyonu | W02 | İki ışık koşulu, aralıklar ve görüntüler |
| W05 Gerçek video kabul testleri | W04 | Alan dışı/içi, küçük/kayıp nesne kanıtı |
| W06 README ve sesli anlatım | W03, W05 | Kişisel açıklamalar ve tek video |
| W07 Son erişim kontrolü | W06 | Repo/video değerlendiren kişi tarafından açılabiliyor |

## Çalışma disiplini

Her oturumda tek bir açık iş seç. Amacı ve beklediğin sonucu günlüğe yaz; çalıştır, gözlemini kaydet ve yalnız gerçek değişiklikleri commit et. Commit mesajı örnekleri: `docs: GNSS eşik deneyinin gözlemlerini ekle`, `fix: kamera kaynak hatasını açıkla`.

Görev 3, model eğitimi ve araç kontrolü bu teslimin kapsamına dahil değil. Yeni iş, mevcut iki görevin kabul ölçütlerini tamamlamaya katkı sağlıyorsa eklenir.
