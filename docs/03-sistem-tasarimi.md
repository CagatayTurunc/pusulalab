# Sistem tasarımı

## Görev 1 veri sözleşmesi

CSV sütunları: `time_s`, `true_x_m`, `true_y_m`, `gnss_x_m`, `gnss_y_m`. Zaman saniye, X/Y metre cinsindedir. Veriler yerel düzlemde olduğundan enlem/boylam dönüşümü yapılmaz. Bir koordinat sonlu değilse o satırın GNSS konumu eksik kabul edilir.

`clean(t, xy, max_speed)` çıktısı, aynı uzunlukta temiz konumlar ve her satır için `accepted`, `missing` veya `jump` etiketidir. Kaynak CSV değiştirilmez.

## Görev 1 algoritması

1. Şemayı, konum boyutunu ve kesin artan zamanı kontrol et.
2. İlk sonlu ölçümü başlangıç kabul et.
3. Her yeni sonlu ölçüm için son **kabul edilen** noktaya uzaklığı geçen zamana böl.
4. `speed > max_speed` ise sıçrama olarak işaretle; referans noktasını değiştirme.
5. Kabul edilen dayanaklar arasında X ve Y’yi zaman üzerinden ayrı ayrı doğrusal doldur.
6. Gerçek konumu yalnız son aşamada hata hesabına al; grafiği ve satır kararlarını kaydet.

```text
speed = sqrt((x_i-x_j)^2 + (y_i-y_j)^2) / (t_i-t_j)
p(t) = p_a + (t-t_a)/(t_b-t_a) * (p_b-p_a)
error_i = sqrt((x_i-x_true_i)^2 + (y_i-y_true_i)^2)
mean_error = sum(error_i) / evaluated_rows
```

Varsayılan hız sınırı 30 m/s’dir. Ham ardışık ölçümlerden sonlu hızların medyanı yaklaşık 15,60 m/s olduğundan bu açıklanabilir bir başlangıç ayarıdır. Gerçek konum bu ayarı bulmak için kullanılmaz. Sabit 30 m mesafe yerine hız kullanılması, 2,5 saniyelik veri kesintisinden sonra yaklaşık 38,6 m hareketin yanlış elenmesini önler.

İnterpolasyon gelecekteki dayanak noktasını kullanır; yöntem çevrimdışıdır. İlk ölçümün bozuk olması, uzun kesinti veya yavaş kalıcı kayma yöntemin bilinen sınırlılıklarıdır. Uçlarda iki dayanak yoksa çıktı NaN kalır.

## Görev 2 görüntü sözleşmesi ve akış

Girdi `VideoCapture` ile BGR görüntüdür. `detect` çıktısı `(x, y, w, h)` kutusu veya `None` ve ikili maskedir.

1. BGR görüntüyü HSV’ye çevir.
2. Alt/üst HSV aralığıyla maske üret.
3. 3×3 açma işlemiyle küçük gürültüyü azalt.
4. En az 100 px² alanlı konturlar arasından en büyüğünü seç.
5. Kutunun merkezini, görüntüye göre genişlik/yükseklik oranını hesapla.
6. Alan ve boyut koşulu birlikte sağlanırsa durumu ve sayacı güncelle.
7. Alanı, kırmızı kutuyu, sistem saatini ve Türkçe durum yazısını çiz.

```text
AV = [0.25W, 0.75W] × [0.10H, 0.90H]
center = (x+w/2, y+h/2)
inside = center ∈ AV
large = (w/W >= ratio) OR (h/H >= ratio)
active = inside AND large
```

960×540 görüntüde AV köşeleri (240,54), (720,486) olur. %6 için genişlik ≥57,6 px **veya** yükseklik ≥32,4 px yeterlidir. Nesnenin tamamının çerçeve içinde olması gerekmez.

## Yapılandırma

| Parametre | Varsayılan | Neden / değişiklik etkisi |
|---|---|---|
| `--max-speed` | 30 m/s | Küçültmek geçerli hareketi de eleyebilir |
| `--lower`, `--upper` | (40,80,60), (85,255,255) | Yeşil için başlangıç; ışıkta kalibre edilir |
| `--min-area` | 100 px² | Küçük parazitleri eler; çok küçük nesneleri de silebilir |
| `--ratio` | 0.06 | Ödevdeki %6 tavsiyesi; alt sınır %5 |
| Kutu kalınlığı | 2 px | En fazla 3 px isterini sağlar |

Saat `datetime.now()` ile sistem saatinden çizilir. Kamera süresi `time.monotonic()`; dosya süresi kare numarası/FPS üzerinden hesaplanır. Değişken FPS dosyaları için bu yaklaşım yaklaşık süre verir. Türkçe karakterler Pillow ve yerel TTF ile çizilir.
