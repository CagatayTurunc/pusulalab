# İlk deney sonuçları

Bu sayfa 27 Kasım 2026’da referans prototip üzerinde çalıştırılan yerel ön doğrulamayı kaydeder. Kullanıcının kişisel öğrenme günlüğü veya gerçek kamera deneyi değildir. Kaynak metrikler `results/` altındadır.

## Görev 1

| Ölçüm | Sonuç |
|---|---|
| Kaynak satır / zaman | 81 / 0-40 s; örnek aralığı 0,5 s |
| Eksik satır | 8 |
| Sıçrama | 5; 4,0 / 11,5 / 18,5 / 25,0 / 34,5 s |
| Kabul edilen dayanak | 68 |
| Ham ortalama hata | 6,5455 m; 73 satır |
| Temiz ortalama hata | 1,1470 m; 81 satır |
| Ortak 73 satırdaki temiz hata | 1,1653 m |
| Doldurulamayan çıktı | 0 |

Ham veri eksik satırlarda hata veremez. Bu nedenle 73 ham ve 81 temiz örneği tek karşılaştırma gibi sunmak yerine ortak 73 örnekteki değeri ayrıca veriyoruz.

![Gerçek, ham ve temiz rota](../results/gorev1/route.png)

## Eşik duyarlılığı

| Eşik m/s | Elenen | Sonlu çıktı | Ortalama hata m |
|---|---|---|---|
| 15 | 62 | 70/81 | 11,0404 |
| 20 | 7 | 81/81 | 1,1188 |
| 25 | 5 | 81/81 | 1,1470 |
| 30 | 5 | 81/81 | 1,1470 |
| 40 | 5 | 81/81 | 1,1470 |
| 60 | 5 | 81/81 | 1,1470 |

15 m/s ayarı normal hareketi de elemiştir. 20 m/s bu dosyada daha düşük hata verse de iki ek ölçümü eler; bu, başka verilerde daha iyi olacağını göstermez. Kaynak: `results/gorev1/sensitivity.json`.

## Görev 2

Sentetik videoda 300 karenin 150’si koşulu sağladı. Beş bölümde uygun kare sayısı sırasıyla **0, 90, 0, 0, 60**; en uzun süre **2,967 s** oldu. Kaynak: `results/gorev2/validation.json`.

![Sentetik videoda alan içindeki renkli nesne](../results/gorev2/inside.png)

Bu görüntüde saat, 27 Kasım ön koşumunda kaydedilen sistem saatidir. Gerçek kamera ve iki ışık koşulu deneyi henüz yapılmadı.

## Test ve ortam

7/7 birim testi geçti. Log: `results/test_log.txt`. Doğrudan paket sürümleri: `requirements-tested.txt`. Yerel ön koşum Python 3.12 ile yapıldı; başka platformlarda kullanıcı yeniden üretimi açık.
