# Kişisel deney günlüğü

Bu sayfa gerçek çalışma oturumlarını kaydeder. Referans ön koşumu `06-deney-sonuclari.md` dosyasındadır. Aşağıdaki ilk kayıt, kullanıcının çalıştırdığı çıktılar ve konuşmada paylaştığı gözlemden oluşturuldu; kullanıcı tarafından onaylanmamış bir zorlanma öyküsü eklenmedi.

## 28 Kasım 2026 - Görev 1 yeniden üretim

| Alan | Kayıt |
|---|---|
| Amaç | 15, 20 ve 30 m/s hız eşiklerinin etkisini karşılaştırmak |
| Girdi | Verilen GNSS CSV’si; kaynak SHA-256: c504be96fc4f92975ce82977dd93ee7f76af50d57a6bbfb85c1b46a9b9350bae |
| Ortam | Kullanıcının Mac’i; Python 3.9.6, NumPy 2.0.2, matplotlib 3.9.4 |
| Komut | `python -m gorev1.compare_thresholds --output results/benim-esik-deneyim --actor kullanici` |
| Ölçülen sonuç | 15/20/30 m/s’de sırasıyla 62/7/5 ölçüm elendi; 70/81/81 sonlu çıktı üretildi |
| Kullanıcının ilk görsel yorumu | “15 ms de ufak tefek şaşmalar olurken 30 ms de gayet temiz ilerliyor” ifadesinin uygunluğu soruldu |
| Birlikte netleştirilen yorum | Birim m/s olmalı; 15 m/s’deki sapma belirgin, 30 m/s bu veri setinde gerçek rotaya daha yakın. Evrensel başarı iddiası yok |
| Kanıt | Yerel `results/benim-esik-deneyim/` çıktıları kontrol edildi; bu klasör henüz Git’e eklenmedi |
| Zorlanılan adım | Kullanıcıdan kişisel açıklama henüz alınmadı |
| Sonraki adım | Görev 2’de gerçek nesne ve koşul geçişleri deneyi |

## 28 Kasım 2026 - Gerçek kamera ile renkli nesne deneyi

| Alan | Kayıt |
|---|---|
| Amaç | Yeşil renk tespiti, uygun durum ve sayaç sıfırlama davranışını görmek |
| Kaynak | Mac kamerası; telefonda gösterilen yeşil renk örneği |
| İlk gözlem | Yüz ve koyu renkli telefon gösterildiğinde kırmızı kutu oluşmadı; KİLİT YOK yazdı |
| Açıklama | Uygulama genel nesne tanıma yapmıyor; yapılandırılan yeşil HSV aralığını arıyor |
| Tespit kanıtı | Paylaşılan 11:59:41 ekran görüntüsünde yeşil bölge kırmızı kutu içinde; KİLİT VAR ve 8,188 s görünüyor |
| Sayaç kaybı ve yeniden başlama | Nesneyi kaldırınca 0’a düşmesi, yeniden gösterince 0’dan başlaması kullanıcı tarafından “evet oldu” yanıtıyla doğrulandı; ayrı kare kaydı yok |
| Parametre durumu | Varsayılan yeşil aralığıyla çalıştırma yönlendirmesi verildi; kullanıcı ayrıca parametre değişikliği bildirmedi |
| Doğrulanan kapsam | Bu ortamda renkli bölge tespiti ve uygun durum; kullanıcı beyanıyla kayıp/yeniden başlama |
| Açık kontroller | Gerçek kamerada tespit sürerken alan dışına çıkma; küçük nesne koşulu. İkinci ışık ek deney olarak açık |
| Kanıtın saklanması | Kişisel kamera görüntüsü repoya yüklenmedi; bu kayıt paylaşılan görüntü ve kullanıcı beyanını özetler |

## 28 Kasım 2026 - Küçük nesne koşulu, sentetik video

| Alan | Kayıt |
|---|---|
| Kaynak | `data/color_demo.avi`; kodla üretilmiş sentetik video |
| Yönlendirilen komut | `python gorev2/color_demo.py --source data/color_demo.avi` |
| İncelenen bölüm | 6-8 saniye: merkezde küçük yeşil daire |
| Beklenen davranış | Nesne tespit edilip kırmızı kutu çizilirken boyut yetersiz olduğu için KİLİT YOK ve süre 0 |
| Kullanıcı doğrulaması | “yaz yaz o da çalışıo” yanıtıyla çalıştığı bildirildi; bu koşuma ait yeni ekran kaydı paylaşılmadı |
| Sonuç sınırı | Sentetik videoda boyut koşulu kullanıcı tarafından doğrulandı; gerçek kamerada küçük nesne deneyi tamamlandı sayılmadı |

## 28 Kasım 2026 - Alan dışı ve boyut kabul kaydı

Codex, `python -m gorev2.verify_demo` komutunu çalıştırarak beş bölümü yeniden doğruladı. Alan dışı bölümde 60/60 karede tespit ve 0/60 karede uygun durum; küçük nesne bölümünde 60/60 karede tespit ve 0/60 karede uygun durum bulundu. İçeri yeniden girişte sayaç 0’dan başladı. Kaynak sentetik videodur; kamera açılmadı. Ayrıntılar: `results/gorev2/acceptance.json`.

README’nin kişisel deney paragrafı, kullanıcının önceki koşumları, paylaşılan görüntüler ve doğrulamalarından derlendi. Kullanıcı adına yeni bir kamera gözlemi üretilmedi. Video bağlantısı, değerlendirici erişimi ve gönderim henüz tamamlanmadı.

## Oturum şablonu

| Alan | Kayıt |
|---|---|
| Tarih ve süre | Doldurulacak |
| Çalışma ID / bağlı gereksinim | Doldurulacak |
| Amaç ve beklenen sonuç | Doldurulacak |
| Girdi / ışık / nesne | Doldurulacak |
| Önceki ve yeni parametre | Doldurulacak |
| Çalıştırdığım komut | Doldurulacak |
| Gözlediğim sonuç | Doldurulacak |
| Kanıt dosyası / bağlantı | Doldurulacak |
| Sorun ve denediğim çözüm | Doldurulacak |
| Kendi cümlelerimle öğrendiğim | Doldurulacak |
| Sonraki adım | Doldurulacak |

## İlk oturumun konusu

Görev 1’i yeniden çalıştır. 30 metre mesafe ile 30 m/s hız eşiğinin 2,5 saniyelik kopuklukta neden farklı karar verdiğini açıkla. `clean` fonksiyonuna gerçek konum verilmediğini kontrol et. Sonuçları inceledikten sonra README’deki kişisel zorlanma alanını yalnız gerçek gözleminle tamamla.
