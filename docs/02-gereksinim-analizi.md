# Gereksinim analizi ve izlenebilirlik

`G`, `T1`, `T2` ödev gereksinimlerini; `D` tasarım kararlarını ifade eder. Durumlar referans uygulamaya aittir. Kişisel inceleme ve gerçek kamera deneyi yol haritasında açık tutulur.

## Ortak teslim gereksinimleri

| ID | Gereksinim | Kabul ölçütü | Kanıt / durum |
|---|---|---|---|
| G01 | En az iki görev | Görev 1 ve 2 kodları mevcut | Referans prototip var |
| G02 | Tek düzenli GitHub deposu | İlgili görevler ve kurulum aynı repoda | Bu repo |
| G03 | Kısa README | Kurulum, video bağlantısı, zorlanılan adım ve çözüm | Kurulum, ad soyad ve yaşanan deneyin özeti hazır; video bağlantısı açık |
| G04 | Kendi sesinle tek video | 3-5 dakika; demo → mantık → kritik kod | Açık |
| G05 | Repo/video ve ad soyad paylaşımı | Değerlendiren kişi bağlantıları açabilir | Açık |

## Görev 1

| ID | Gereksinim | Kabul ölçütü | Kod / doğrulama |
|---|---|---|---|
| T101 | Verilen CSV’yi kullan | Beş kaynak sütun doğru okunur | `run`; veri şeması kontrolü |
| T102 | Sıçramaları ele | Mesafe veya hız eşiği ile karar ve elenme kaydı | `clean`; `jump_does_not_poison_next_point` |
| T103 | NaN ve elenen satırları doldur | İki dayanak arasındaki zamanlara doğrusal interpolasyon | `clean`; `gap_uses_elapsed_time` |
| T104 | Üç rotayı aynı grafikte çiz | Gerçek/ham/temiz farklı renk, metre eksenleri | `results/gorev1/route.png` |
| T105 | Önce/sonra ortalama konum hatasını yaz | Terminalde metre ve örnek sayıları | `metrics.json`, `run` |

## Görev 2

| ID | Gereksinim | Kabul ölçütü | Kod / doğrulama |
|---|---|---|---|
| T201 | Tek renkli nesneyi HSV ve konturla tespit et | Yapay zekâ modeli eğitmeden kutu üretir | `detect`; `detection_and_exact_red_box` |
| T202 | Merkez alanı | Yatay %25’er, dikey %10’ar kenar boşluğu | `annotate`; görüntü kontrolü |
| T203 | Kırmızı kutu, en fazla 3 px | BGR=(0,0,255), 2 px | `annotate`; çizgi piksel testi |
| T204 | Sağ üst sistem saati | HH:MM:SS.mmm; görünür sistem saati | `annotate`; ekran kontrolü |
| T205 | Merkez alan içinde | cx ve cy alan sınırlarında veya içinde | `lock_condition`; sınır testi |
| T206 | Eksenlerden en az birinde ≥%5 | w/W ≥ r VEYA h/H ≥ r; varsayılan r=%6 | `lock_condition`; OR testi |
| T207 | KİLİT VAR ve sayaç | İki koşul birlikte sağlanınca başlar | `LockTimer`; sıfırlama testi |
| T208 | Çalışan kod ve demo | Repo kodu + kişinin sesli gösterimi | Kod var; kişisel video açık |

Alan ve boyut koşulları `python -m gorev2.verify_demo` ile sentetik videoda ayrı doğrulandı. [Kabul kaydında](../results/gorev2/acceptance.json) alan dışındaki 60 karede ve küçük nesneli 60 karede tespit var, uygun durum yok. Bu, nesne kaybından ayrı bir kanıttır. Gerçek kamerada alan/boyut deneyi yapılmış olarak kaydedilmedi. Ödevin kamera **veya** video seçeneği, tüm senaryoların ayrıca gerçek kamerada denenmesini zorunlu kılmaz; sesli gösterim teslimi ise açıktır.

## Ek tasarım gereksinimleri

| ID | Karar | Gerekçe ve kabul |
|---|---|---|
| D01 | Truth yalnız değerlendirmede | `clean` arayüzü gerçek konum almaz |
| D02 | Zaman kesin artan ve sonlu | Tekrar eden/ters zaman hata verir |
| D03 | Eksik uçlarda ekstrapolasyon yok | İki dayanak dışı NaN kalır ve sayılır |
| D04 | Sayaç koşul kesilince sıfırlanır | Kayıp/dışarıda/küçük nesne süre biriktirmez |
| D05 | En büyük geçerli kontur | Çoklu nesnede deterministik seçim; kimlik takibi iddiası yok |
| D06 | Kamera süresi monotonik, dosya süresi kare/FPS | İşleme hızı video deneyinin süresini değiştirmez |

Ödev ortalama hata için sayısal bir başarı sınırı tanımlamaz. Daha düşük hata bu dosyada gözlenen sonuç olarak raporlanır; farklı veride doğrulanmadan genellenmez.
