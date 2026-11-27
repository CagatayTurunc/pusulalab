# Kullanım ve teslim

## Kurulum

Repo kökünde README komutlarıyla sanal ortam kur. `requirements.txt` desteklenen sürüm aralıklarını, `requirements-tested.txt` ön koşumun doğrudan paket sürümlerini içerir. İkinci dosya tüm geçişli bağımlılıkları kilitlemez.

```sh
python gorev1/clean_gnss.py --input data/temel_gorev1_gnss_verisi.csv --max-speed 30 --output results/benim-gorev1
python gorev2/make_demo.py
python gorev2/color_demo.py --source data/color_demo.avi
python gorev2/color_demo.py --source 0 --ratio 0.06 --lower 40 80 60 --upper 85 255 255
```

Video veya kamera kaynağı açılamazsa dosya yolunu/kamera iznini kontrol et. Türkçe font otomatik bulunamazsa `--font /tam/yol/font.ttf` kullan. Kamera izni ve gerçek nesne deneyi kullanıcı tarafından tamamlanır. Videolar `.gitignore` ile dışlanır; sentetik videoyu koddan yeniden üret.

## Video akışı

| Süre | İçerik |
|---|---|
| 0:00-1:30 | İki görevin canlı çalışması; terminal, grafik ve durum geçişleri |
| 1:30-2:35 | Hız eşiği, interpolasyon, HSV ve kontur mantığı |
| 2:35-3:50 | Kritik fonksiyonlar; 30 m/s, %6, AV sınırları ve sayaç |
| 3:50-4:20 | Kendi deneyin, zorlandığın adım ve sınırlılıklar |

Kendi sesinle tek kayıt oluştur; kamera görüntüsü isteğe bağlıdır. Hazır birinci tekil şahıs metni okumak yerine gerçek gözlemlerini anlat.

## Teslim kontrolü

- [ ] README’de ad soyad, video bağlantısı ve gerçek zorlanma/çözüm özeti var.
- [ ] Kendi ortamımda iki görev çalıştı; ilgili kanıtları kaydettim.
- [ ] Video 3-5 dakika ve kendi sesimle.
- [ ] YouTube liste dışı veya erişilebilir Drive bağlantısı açılıyor.
- [ ] Değerlendiren kişi GitHub reposuna erişebiliyor; repo şu anda özel.
- [ ] Ad soyad, repo ve video bağlantısını ödevde belirtilen alıcıya ilettim.

## Teknik başvuru kaynakları

- [NumPy interp](https://numpy.org/doc/stable/reference/generated/numpy.interp.html): zamana göre doğrusal interpolasyon.
- [OpenCV HSV ve inRange](https://docs.opencv.org/4.x/da/d97/tutorial_threshold_inRange.html): renk maskesi.
- [OpenCV kontur kutuları](https://docs.opencv.org/4.x/da/d0c/tutorial_bounding_rects_circles.html): kontur ve boundingRect.
- [Python monotonic](https://docs.python.org/3/library/time.html#time.monotonic): geri gitmeyen süre kaynağı.
- [Python datetime](https://docs.python.org/3/library/datetime.html): sistem saatini biçimlendirme.

Teknik bağlantılar ilk çalışma sırasında 27 Kasım 2026 tarihinde incelendi. Ödevin kaynağı kullanıcının sağladığı PDF ve duyurudur.
