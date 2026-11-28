# Görev 2 başlangıç çalışması

Bu aşamada amaç tek renkli bir nesneyi bulmak ve konum/boyut koşuluna göre arayüz durumunu gözlemlemek. Hazır prototipi çalıştırmak ile gerçek nesneyle kalibrasyon yapmak ayrı adımlardır.

**Son durum:** Kullanıcı kamerada telefondaki yeşil bölgeyi tespit ettirdi; ekran görüntüsünde KİLİT VAR ve 8,188 s görüldü. Nesne kaldırıldığında ve yeniden gösterildiğinde sayacın sıfırlandığı kullanıcı tarafından doğrulandı. Küçük nesne koşulu ayrıca sentetik videoda kullanıcı tarafından doğrulandı. Gerçek kamerada alan dışı/küçük nesne ve ek ikinci ışık deneyi henüz doğrulanmadı.

## 1. Ön kontrol

28 Kasım 2026 tarihinde Codex tarafından, kullanıcının kurduğu `.venv` ortamında sentetik video yeniden üretildi ve işlendi. Kamera açılmadı. Koşum kayıtları `results/experiments/2026-11-28-gorev2/` klasöründe.

| Sentetik bölüm | Beklenen | Kontrol edilen |
|---|---|---|
| Alan dışındaki büyük nesne | KİLİT YOK, süre 0 | 60 karenin 0’ı uygun |
| Alan içindeki büyük nesne | KİLİT VAR, sayaç ilerler | 90 karenin 90’ı uygun |
| Nesne kayıp | KİLİT YOK, süre 0 | 30 karenin 0’ı uygun |
| İçeride küçük nesne | KİLİT YOK, süre 0 | 60 karenin 0’ı uygun |
| Nesne yeniden büyük ve içeride | Yeni süre 0’dan başlar | 60 karenin 60’ı uygun |

Bu sonuçlar sentetik ön kontroldür; kamera başarısı veya farklı ışıklarda doğruluk yüzdesi değildir.

## 2. Gerçek deneye hazırlan

Yeşil, mümkünse tek renkli ve mat bir nesne seç. İlk deneyi benzer yeşil renk içermeyen bir arka planda, sabit ışıkta yap. Kamera kullanmak istemezsen yalnız nesneyi gösteren kendi kısa videonu da kullanabilirsin.

Terminalde repo kökünde:

```sh
source .venv/bin/activate
python gorev2/color_demo.py --source 0
```

Mac kamera izni sorarsa kullanmak istediğin terminal/uygulama için izin ver. Kamera açılamazsa hata metnini kaydet; kamera indeksini rastgele değiştirmek yerine kaynak sorununu inceleyelim. Çıkış tuşu `q`.

Kendi video dosyan için:

```sh
python gorev2/color_demo.py --source /tam/yol/nesne-videom.mp4
```

## 3. Ekranı tanı

| Ekrandaki öğe | Anlamı |
|---|---|
| Büyük merkez çerçevesi | Koşulun değerlendirildiği alan |
| Nesnenin çevresindeki kırmızı kutu | Seçilen renk konturunun sınırlayıcı kutusu |
| Sağ üst saat | Yerel sistem saati; milisaniye gösterimi |
| KİLİT VAR/YOK ve süre | Merkez ve boyut koşulunun kesintisiz sağlanması |

Kırmızı kutu görünmesi tek başına KİLİT VAR anlamına gelmez. Merkez ve boyut koşulları da sağlanmalıdır.

## 4. İlk gerçek deney sırası

| Adım | Yapacağın hareket | Beklenen |
|---|---|---|
| A | Nesne olmadan başla | İdeal arka planda kutu yok, süre 0 |
| B | Nesneyi büyük tutarak alanın dışına getir | Kutu var; KİLİT YOK |
| C | Aynı nesnenin merkezini çerçevenin içine getir | Yeterli boyuttaysa KİLİT VAR; sayaç ilerler |
| D | Nesneyi tamamen kaldır | KİLİT YOK; sayaç 0 |
| E | Nesneyi tekrar alan içine getir | Sayaç eski süreden değil 0’dan başlar |
| F | Nesne merkezdeyken kameradan uzaklaştır | Hâlâ tespit ediliyorsa küçük kırmızı kutu görülebilir; boyut yetersizse KİLİT YOK |

Çok küçük nesne tespit eşiğinin altına düşerse kutu da kaybolabilir. Bu nedenle “küçük nesne” ve “hiç tespit yok” durumlarını gözlemde ayır.

## 5. İki temel koşul

Bir görüntünün genişliği W, yüksekliği H olsun. Alan X yönünde %25-%75, Y yönünde %10-%90 arasındadır. Sınır dahil kabul edilir.

```text
merkez = (x+w/2, y+h/2)
konum uygun = merkez alan içinde
boyut uygun = w/W >= 0.06 VEYA h/H >= 0.06
durum uygun = konum uygun VE boyut uygun
```

Nesnenin tamamının alan içinde olması gerekmez. Boyut ölçütü görüntü alanının yüzdesi değildir; iki eksenden en az birindeki oranı kontrol eder. %6 uygulamanın varsayılanı; ödevdeki zorunlu alt sınır %5’tir.

## 6. Nesne bulunmazsa HSV’yi anlamlandır

HSV’de H renk tonunu, S doygunluğu, V parlaklığı ifade eder. Başlangıç yeşil aralığı H:40-85, S:80-255, V:60-255’tir. Bu tüm yeşil nesneler ve ışıklar için garanti değildir.

```sh
python gorev2/color_demo.py --source 0 --lower 40 80 60 --upper 85 255 255 --ratio 0.06
```

İlk koşumda nesne bulunmazsa görünümü ve hata/durum bilgisini kaydet. Aynı anda tüm parametreleri değiştirme. Bir aralığı değiştirip etkisini gözlemle; sonra ikinci ışık koşuluna geç. Şimdilik rastgele aralık seçmek yerine ilk gerçek sonucu inceleyelim.

## 7. Deney günlüğüne kaydet

- Nesne ve rengi; arka plan; ışık koşulu.
- Çalıştırdığın komut ve HSV aralığı.
- A-F adımlarında beklenen ile gördüğün sonuç.
- Kutu çıktı mı, durum değişti mi, süre sıfırlandı mı?
- Işık değişince tespit kayboldu mu veya yanlış kutu oluştu mu?

Bir ekran görüntüsü veya kısa kayıt gerekiyorsa yalnız nesne ve arayüzü gösterecek şekilde al; otomatik kayıt bu komutta açık değildir. Kendi gözlemin tamamlanana kadar Sunum rehberindeki Görev 2 anlatımı hazırlık taslağı olarak kalır.
