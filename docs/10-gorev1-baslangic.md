# Görev 1 başlangıç çalışması

28 Kasım 2026 tarihinde Codex tarafından yürütülen gereksinim incelemesi ve yeniden üretim kaydı. Kişisel deney günlüğü ayrı tutulur. Bu oturumun amacı, çalışan çözümün neyi neden yaptığını anlaşılır ve tekrarlanabilir hale getirmektir.

## Önce problemi sadeleştirelim

Elimizde konum ölçümleri var. Bazıları eksik, bazıları gerçek hareketten çok uzak sıçrıyor. Yapılacak iş; güvenilmeyen ölçümleri işaretlemek, iki geçerli ölçüm arasındaki boşlukları doldurmak ve sonucu gerçek rotayla değerlendirmektir.

| Veri | Anlamı | Kullanıldığı yer |
|---|---|---|
| `time_s` | Ölçüm zamanı, saniye | Hız hesabı ve interpolasyon |
| `gnss_x_m`, `gnss_y_m` | Temizlenecek ölçüm, metre | `clean` fonksiyonunun girdisi |
| `true_x_m`, `true_y_m` | Değerlendirme için gerçek konum | Hata hesabı ve grafik |

**Gerçek konum algoritmanın cevap anahtarıdır. Temizleme içinde kullanılmaz.** `clean(t, xy, max_speed)` yalnız zaman, ham konum ve hız eşiği alır.

## İsterden koda geçiş

| İster | Kodda bakılacak yer | Bu koşumdaki kanıt |
|---|---|---|
| T101 CSV kullanımı | `run`: sütun denetimi ve `genfromtxt` | Her koşum 81 satır |
| T102 sıçrama eleme | `clean`: `last`, `speed`, eşik | 30 m/s’de 5 sıçrama |
| T103 doldurma | `np.interp`, kabul maskesi | 30 m/s’de doldurulamayan 0 |
| T104 karşılaştırmalı grafik | `run`: üç `ax.plot` çağrısı | Her eşik klasöründe `route.png` |
| T105 ortalama konum hatası | `error_raw`, `error_fixed`, örnek maskeleri | `metrics.json` ve `terminal.txt` |

## Üç kritik kavram

### Son satır yerine son kabul edilen ölçüm

Bir ölçüm sıçrama diye elendiğinde `last` değişmez. Sonraki normal ölçüm bu bozuk noktayla karşılaştırılsaydı o da yanlışlıkla elenebilirdi. Kodda `continue`, `last = i` satırından önce çalışır.

### Mesafe ile hızın farkı

6,5 s’de kabul edilen ölçüm `(98,41; 0,18)`; 9,0 s’de `(136,97; -1,21)` metredir. Aralarında dört boş satır vardır.

```text
mesafe = sqrt((136.97-98.41)^2 + (-1.21-0.18)^2) = 38.5850 m
geçen zaman = 9.0-6.5 = 2.5 s
hız = 38.5850 / 2.5 = 15.4340 m/s
```

“30 metreden fazla hareketi ele” kuralı bu noktayı reddeder. “30 m/s’den hızlı hareketi ele” kuralı kabul eder. PDF mesafe veya hız eşiğine izin verdiği için bu tercih bir ister değişikliği değildir.

### İnterpolasyon tahmini konum üretir

7,0 s, iki dayanak arasındaki sürenin %20’sindedir. X için `98.41 + 0.2*(136.97-98.41) = 106.122`; Y için `0.18 + 0.2*(-1.21-0.18) = -0.098` hesaplanır. Bunlar GNSS dayanaklarından türetilen tahminlerdir; gerçek rota değerleri kopyalanmaz. Gelecekteki dayanak kullanıldığı için çözüm çevrimdışıdır.

## Deneyi yeniden çalıştırma

Sanal ortam etkinken repo kökünde:

```sh
python -m gorev1.compare_thresholds --output results/benim-esik-deneyim --actor kullanici
```

Komut 15, 20, 30 m/s ayarlarını ayrı klasörlere kaydeder. Her klasörde grafik, satır kararları, metrikler ve terminal kaydı vardır. `comparison.json`, kaynak dosyanın SHA-256 özetini, Python/paket sürümlerini ve karşılaştırma kümesini içerir. Kaydedilen `actor` koşumu yapanı belirtir; bir öğrenme iddiası değildir.

Bu oturumun komutu:

```sh
python -m gorev1.compare_thresholds --output results/experiments/2026-11-28-gorev1 --actor Codex
```

## Ölçülen sonuçlar

| Eşik | Elenen ölçüm | Değerlendirilebilir temiz çıktı | Kendi sonlu çıktılarında hata | Üç koşum ve ham veride ortak 62 satırda hata |
|---|---|---|---|---|
| 15 m/s | 62 | 70/81 | 11,0404 m | 10,4624 m |
| 20 m/s | 7 | 81/81 | 1,1188 m | 1,2220 m |
| 30 m/s | 5 | 81/81 | 1,1470 m | 1,2315 m |

**Kümeler farklıysa hata sayıları tek başına yeterli değildir.** 15 m/s’nin son 11 satırında iki taraflı dayanak yoktur; çıktı NaN kalır. Ortak 62 satır sütunu aynı zamanları karşılaştırır. Bu ortak kümenin zamanları JSON’da yazılıdır. Önceki 73 satırlık ham/temiz karşılaştırmayla bu yeni 62 satırlık kümeyi karıştırmamak gerekir.

20 m/s ayarı, 30 m/s’ye göre 6,5 ve 13,5 saniyedeki iki ölçümü daha eler. Bu iki ölçümün gerçek konuma uzaklığı küçük olduğu halde yerel hız gürültüsü eşiği aşmıştır. Bu dosyada hata biraz düşse de “20 her zaman en iyi” sonucu çıkarılamaz. Varsayılan 30 m/s bu deneyden sonra değiştirilmedi.

15 m/s ayarı yalnız çok sayıda normal ölçümü elemekle kalmaz; 34,5 s’deki sıçramayı da kabul eder. Uzun süre güncellenmeyen referans ve büyüyen zaman farkı, basit hız kapısının neden tüm bozuk ölçümleri yakalayamayacağını gösterir.

30 m/s koşumunda ham hata 73 satırda **6,5455 m**, temiz hata aynı 73 satırda **1,1653 m** oldu. Tüm 81 temiz satırın ortalaması **1,1470 m**. Bunlar aynı metriğin farklı örnek kümeleridir.

![30 m/s koşumunda üç rota](../results/experiments/2026-11-28-gorev1/speed-30/route.png)

## Doğrulama

- Mevcut 7 otomatik test tekrar geçti.
- Üç koşumun hata ortalamaları, çıktı CSV’sinden Python standart kütüphanesindeki `math.hypot` ile bağımsız hesaplandı; JSON değerleriyle 1e-12 mutlak toleransta uyuştu.
- Kaynak CSV değişmedi; dosya özeti deney kaydına eklendi.

## Senin tamamlayacağın kısa çalışma

1. Yukarıdaki komutu kendi terminalinde çalıştır.
2. `clean` içindeki `last`, `continue`, `accepted` ve `np.interp` adımlarını kendi cümlelerinle açıkla.
3. Bir grafik ve bir satır kararı seç; beklediğinle gözlediğini deney günlüğüne yaz.
4. Videoda “Neden 30 metre yerine hız kullandım?” sorusunu örnekle anlatabilecek hale gel.

Kişisel deney incelemesi bitince Görev 2’de kendi nesnenle HSV deneyi aşamasına geçilir.
