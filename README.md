# PusulaLab

**Çağatay Turunç** · KTÜ Uzay Kulübü · Savaşan İHA Avcı Drone takım seçimi · Yazılım

Seçilen çalışmalar: **Görev 1: GNSS veri temizleme** ve **Görev 2: HSV ile renkli nesne tespiti**. Görev 1’de hız eşiği ve doğrusal interpolasyon kullanılır; gerçek konum yalnız değerlendirmeye girer. Görev 2’de tek renkli nesne konturla bulunur; merkez alanı ve boyut koşuluna göre durum ve kesintisiz süre gösterilir.

## Çalıştırma

Komutlar repo kökünde çalıştırılır. Python 3.10+ önerilir; kullanıcı koşumu Python 3.9.6 ile de doğrulandı.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python gorev1/clean_gnss.py
python gorev2/make_demo.py
python gorev2/color_demo.py --source data/color_demo.avi
python -m gorev2.verify_demo
python -m unittest discover -s tests -v
```

Kamera için `python gorev2/color_demo.py --source 0`; çıkış `q`. Windows etkinleştirme: `.venv\Scripts\activate`. Bağımlılıklar: NumPy, matplotlib, OpenCV ve Pillow. [Kullanım ayrıntıları](docs/07-kullanim-ve-teslim.md).

## Deney sırasında öğrendiklerim

15, 20 ve 30 m/s eşiklerini kendi bilgisayarımda çalıştırdım. 15 m/s’de çok sayıda geçerli ölçüm de elendi ve rota belirgin biçimde bozuldu; 30 m/s bu veri setinde gerçek rotaya daha yakın sonuç verdi. Kamera denemesinde ilk olarak yüzümü ve koyu telefonu gösterdiğimde kırmızı kutu oluşmadı. Telefonda yeşil bir örnek gösterince tespit ve sayaç çalıştı; nesneyi kaldırıp yeniden gösterince sayaç sıfırdan başladı. Böylece uygulamanın herhangi bir nesneyi değil, seçilen renk aralığını aradığını gördüm. Küçük nesne davranışını kontrollü sentetik videoda gözlemledim.

## Kanıt ve teslim

- Görev 1: varsayılan ayarda 8 eksik satır ve 5 sıçrama işlendi; aynı 73 satırda hata **6,5455 m → 1,1653 m**. [İlk sonuçlar](docs/06-deney-sonuclari.md).
- Görev 2: alan dışı, alan içi, kayıp ve küçük nesne için [sentetik video kabul kaydı](results/gorev2/acceptance.json). Gerçek kamerada yeşil tespit ve sayaç sıfırlama ayrıca doğrulandı; alan/boyut kamera kontrolleri henüz kaydedilmedi.
- **Anlatım videosu:** [Videonun bulunduğu Google Drive klasörü](https://drive.google.com/drive/folders/1c7qtcAL0MwXC5zkdZo_pZUjFzx77u0d7).
- Repo şu anda özel; teslimde değerlendirici erişimi ve bağlantı paylaşımı tamamlanacak.

[Yol haritası](ROADMAP.md) · [Gereksinimler](docs/02-gereksinim-analizi.md) · [Sistem tasarımı](docs/03-sistem-tasarimi.md) · [Mimari](docs/04-mimari.md) · [Deney günlüğü](docs/08-deney-gunlugu.md) · [Sunum rehberi](docs/Sunum.md)

Kod ve belgeler yapay zekâ desteğiyle hazırlandı. Kişisel koşumlar, paylaşılan kamera gözlemleri ve sentetik kanıtlar deney günlüğünde ayrı kaydedildi.
