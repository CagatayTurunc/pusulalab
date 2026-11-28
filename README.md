# PusulaLab

KTÜ Uzay Kulübü takım seçimi için **Görev 1: GNSS veri temizleme** ve **Görev 2: HSV ile renkli nesne tespiti** çalışma deposu. Amaç, problemden gereksinime, tasarımdan deney kanıtına izlenebilir bir süreç kurmaktır.

**Durum:** Analiz ve ilk tasarım hazır; referans prototip 7 yerel testten geçti. Kullanıcı GNSS eşiklerini çalıştırdı; gerçek kamerada yeşil tespiti ve sayaç sıfırlamayı doğruladı. Küçük nesne koşulu sentetik videoda da doğrulandı; gerçek kamerada alan/boyut kontrolleri ve kişisel anlatım açık. **Son teslim:** 30 Kasım 2026; saat duyuruda belirtilmedi.

## Başlangıç sırası

1. [Proje kapsamı](docs/01-proje-kapsami.md)
2. [Gereksinim analizi ve izlenebilirlik](docs/02-gereksinim-analizi.md)
3. [Sistem tasarımı](docs/03-sistem-tasarimi.md)
4. [Yazılım mimarisi ve diyagramlar](docs/04-mimari.md)
5. [Yol haritası ve açık işler](ROADMAP.md)
6. [Doğrulama planı](docs/05-dogrulama-plani.md) ve [ilk sonuçlar](docs/06-deney-sonuclari.md)

**İlk çalışma:** [Görev 1’i adım adım incele ve eşik deneyini yeniden üret](docs/10-gorev1-baslangic.md).

**Sıradaki deney:** [Görev 2 kamera/nesne çalışması](docs/11-gorev2-baslangic.md): arayüzü tanıma, alan ve boyut deneyi, sayaç sıfırlama, HSV ve ışık gözlemi.

**Anlatım provası:** [Sunum çalışma rehberi](docs/Sunum.md) · [PDF sürümü](docs/Sunum.pdf). Ekranda gösterilecek adımlar, örnek cümleler ve olası sorular; Görev 2 bölümü gerçek deneyle tamamlanacak.

## Çalıştırma

Python 3.10+ önerilir; komutlar repo kökünde çalıştırılır.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python gorev1/clean_gnss.py
python gorev2/make_demo.py
python gorev2/color_demo.py --source data/color_demo.avi
python -m unittest discover -s tests -v
```

Windows etkinleştirme: `.venv\Scripts\activate`. Kamera için `--source 0`; arayüzde çıkış `q`. [Kurulum ayrıntıları](docs/07-kullanim-ve-teslim.md).

## Kişisel çalışma ve teslim

- Ad soyad / seçilen çalışma alanı: **Doldurulacak**
- Kendi sesimle 3-5 dakikalık video: **Eklenecek**
- Zorlandığım adım, denediğim çözüm ve öğrendiklerim: **Gerçek deneyden sonra kendi ifadelerimle yazılacak**

Çalışma kaydı: [deney günlüğü](docs/08-deney-gunlugu.md). Tasarım gerekçeleri: [karar kaydı](docs/09-tasarim-kararlari.md). Sentetik testler gerçek kamera deneyi olarak sunulmaz.
