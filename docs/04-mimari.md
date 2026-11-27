# Yazılım mimarisi

İki deney bağımsız çalışır. Girdi/çıktı işlemleri, saf karar fonksiyonları ve arayüz çizimi ayrıdır. Böylece kamera açmadan veya grafik penceresi kullanmadan temel mantık test edilebilir.

## Bileşenler ve veri akışı

```mermaid
flowchart TD
  CSV[CSV dosyası] --> READ[Şema ve zaman denetimi]
  READ --> CLEAN[clean: hız eşiği ve interpolasyon]
  CLEAN --> LABEL[Temiz rota ve satır etiketleri]
  LABEL --> METRICS[Hata hesabı ve çıktı]
  TRUTH[Gerçek konum] --> METRICS
  METRICS --> OUTPUT[PNG + CSV + JSON]
  CAMERA[Kamera veya video] --> CAP[VideoCapture]
  CAP --> DETECT[detect: HSV ve kontur]
  DETECT --> BOX[Kutu veya None]
  BOX --> CONDITION[lock_condition: merkez ve oran]
  CONDITION --> TIMER[LockTimer]
  BOX --> DRAW[annotate]
  TIMER --> DRAW
  CLOCK[Sistem saati] --> DRAW
  DRAW --> SCREEN[Pencere veya AVI]
```

Gerçek konumdan `clean` bileşenine bağlantı bulunmaz. Bu sınır D01 gereksiniminin mimari karşılığıdır.

## Modül sorumlulukları

| Dosya / bileşen | Sorumluluk | Dış etki |
|---|---|---|
| `gorev1/clean_gnss.py::clean` | Zaman denetimi, sıçrama kararı, doldurma | Dosya/kamera erişimi yok |
| `gorev1/clean_gnss.py::run` | CSV okuma, metrik, grafik, kayıt | Dosya okur/yazar, terminale yazar |
| `gorev2/color_demo.py::detect` | Renk maskesi ve kutu | Girdi kareden sonuç üretir |
| `lock_condition` | Geometrik koşul | Durum saklamaz |
| `LockTimer` | Kesintisiz süre | Başlangıç zamanını saklar |
| `annotate` | Alan, kutu, saat ve yazı | Görüntüyü işaretler |
| `gorev2/make_demo.py` | Etiketli sentetik video | Yerel AVI üretir |
| `tests/test_cases.py` | Sınır ve karar testleri | Yerel doğrulama |

## Sayaç durum makinesi

```mermaid
stateDiagram-v2
  [*] --> KilitYok
  KilitYok --> KilitVar: merkez ve boyut uygun / başlangıcı kaydet
  KilitVar --> KilitVar: koşul sürüyor / süreyi güncelle
  KilitVar --> KilitYok: nesne yok veya koşul bozuk / sıfırla
  KilitYok --> KilitYok: koşul uygun değil / süre 0
```

Bu, tek renkli nesne tespitidir; nesne kimliğini kareler boyunca izleme iddiası taşımaz. Aynı renkli iki nesne varsa seçilen en büyük kontur değişebilir.

## Çalışma ortamı ve hata davranışı

Tek Python süreci yerel bilgisayarda çalışır. NumPy sayısal hesaplamayı, matplotlib grafiği, OpenCV görüntü işlemeyi, Pillow Türkçe metni sağlar. Ağ servisi veya veri tabanı gerekmez.

- Şema/zaman hatasında Görev 1 açıklayıcı hata verir.
- İki geçerli dayanak bulunamazsa interpolasyon reddedilir.
- Kamera/video açılmazsa kaynak veya izin hatası gösterilir.
- Kare okunamazsa döngü kapanır; kaynak ve video yazıcısı serbest bırakılır.
- Yazı tipi yoksa `--font` ile TTF yolu istenir.

Bu mimari masaüstü ödevleriyle sınırlıdır; araç yönlendirme veya fiziksel temas kontrolü içermez.
