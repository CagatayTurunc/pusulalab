# Sunum

PusulaLab | Çalışma ve anlatım rehberi | 28 Kasım 2026

Bu rehber, ekranda gösterdiğin şey ile söylediğin cümlenin birbiriyle tutarlı olmasını sağlar. Örnek cümleleri anlamını öğrendikten sonra kendi konuşma biçimine uyarla. Altı sayfanın tamamını videoda okumayacaksın; bunlar prova ve çalışma notlarıdır.

### Şu an neyi gerçekten söyleyebilirsin?

Görev 1’i Mac’inde üç eşikle çalıştırdın. Görev 2’de telefondaki yeşil bölge kırmızı kutuyla bulundu; KİLİT VAR ve 8,188 s görüldü. Kaldırıp yeniden gösterdiğinde sayacın sıfırlandığını doğruladın. Küçük nesne koşulunu sentetik videoda da doğruladın. Gerçek kamera alan/boyut kontrolleri ve sesli video açık; ikinci ışık ek deney.

### Önerilen video sırası - toplam yaklaşık 4 dakika 30 saniye

| Süre | Ekran ve içerik |
| --- | --- |
| 0:00-0:15 | Kısa tanıtım; hangi iki görevi seçtiğin |
| 0:15-0:55 | Görev 1 canlı koşumu; terminal ve üç rota |
| 0:55-1:40 | Görev 2 canlı demo; alan dışı, alan içi, kayıp/küçük nesne |
| 1:40-2:40 | İki algoritmanın mantığı; sade ve adım adım |
| 2:40-3:55 | Kritik kodlar ve parametrelerin nedenleri |
| 3:55-4:30 | Kendi gözlemin, gerçek zorlanman ve sınırlılıklar |

### Nasıl söylemelisin?

Önce neyi çözdüğünü söyle, sonra yaptığın işlemi, en son sonucu göster. Bir cümlede bir ana fikir anlat. Grafikte konuştuğun çizgiyi fareyle işaret et; aynı anda uzun kod kaydırma. Sayıları okurken durakla: “Otuz metre bölü saniye.”

> “Merhaba, ben [ad soyad]. Bu çalışmada GNSS veri temizleme ve renkli nesne tespiti görevlerini ele aldım. Önce çalışan çıktıları, ardından algoritma mantığını ve parametreleri göstereceğim.”

Köşeli parantezli alanlar sana aittir. Kod katkısı ve destek kullanımı sorulursa yaptığın katkıyı, aldığın desteği ve hangi adımları kendin doğruladığını açıkça belirt. “Kodun tamamını tek başıma yazdım” gibi doğrulanmayan bir ifade kullanma.

---

## Görev 1 demo anlatımı

### Ekranda göster

Önce terminalde tek koşumu çalıştır; ardından results/sunum-gorev1/route.png dosyasını aç. Grafik üzerinde siyah, kırmızı ve mavi çizgileri sırayla işaret et.

```sh
python gorev1/clean_gnss.py --max-speed 30 --output results/sunum-gorev1
```

### Örnek anlatım - yaklaşık 35-40 saniye

> “Veri dosyasında zaman, gerçek konum ve GNSS ölçümleri bulunuyor. Amacım eksik ve sıçramalı ölçümleri işleyerek gerçek rotaya daha yakın bir sonuç elde etmek. Siyah çizgi gerçek rotayı, kırmızı çizgi ham ölçümleri, mavi çizgi temizlenmiş rotayı gösteriyor. Bu koşumda sekiz eksik satır ve beş sıçrama işlendi. Aynı yetmiş üç satırda ortalama hata yaklaşık altı virgül elli beş metreden bir virgül on yedi metreye düştü.”

### Rakamları karıştırma

| Karşılaştırma | Ham hata | Temiz hata |
| --- | --- | --- |
| Aynı 73 satır | 6,5455 m | 1,1653 m |
| Tüm mevcut çıktılar | 6,5455 m / 73 satır | 1,1470 m / 81 satır |

Kısa sunumda ilk satırı kullanmak daha anlaşılır: aynı satırları karşılaştırırsın. Tüm temiz çıktının 1,1470 m değerini söylersen 81 satırdan hesaplandığını da belirt. Eksik ham satırlara sıfır hata verilmez.

### Bilmen gereken

Her satırdaki hata, tahmin ile gerçek konum arasındaki iki boyutlu mesafedir. Ortalama hata, bu mesafelerin toplamının değerlendirilen satır sayısına bölünmesidir. Gerçek konum temizleme algoritmasına verilmez; yalnız karşılaştırmada kullanılır.

### Grafiğe bakarak kendi gözlemini anlat

> “15 m/s eşiğinde çok sayıda geçerli ölçüm de elendiği için temizlenen rotada belirgin sapmalar gördüm. 30 m/s eşiğinde ise normal hareket daha iyi korundu ve rota gerçek rotaya daha yakın ilerledi. Bu sonucu bu veri seti için söylüyorum.”

Grafikteki yakınlık görsel kanıttır; metrikler sayısal kanıttır. İkisini birlikte kullan. “Tamamen hatasız” yerine “gerçek rotaya daha yakın” de.

---

## Görev 1 mantık ve kod

### Ekranda göster

gorev1/clean_gnss.py içindeki clean fonksiyonunu aç. Sırayla last değişkenini, speed hesabını, eşik koşulunu ve np.interp çağrısını göster. Tüm dosyayı satır satır okumak gerekmez.

> “Ölçümleri son kabul edilen noktaya göre kontrol ediyorum. İki nokta arasındaki mesafeyi geçen zamana bölerek hızı hesaplıyorum. Hız eşikten büyükse ölçümü eliyorum ve referans noktasını değiştirmiyorum. Sonra iki geçerli ölçüm arasındaki boşlukları zamana göre doğrusal interpolasyonla dolduruyorum.”

### Neden sabit mesafe yerine hız?

> “Veri kesintisinde ölçümler arasındaki süre uzuyor. Örneğin iki buçuk saniyede yaklaşık otuz sekiz virgül altı metre hareket var. Bu otuz metreden fazla ama hız yaklaşık on beş virgül dört metre bölü saniye. Bu yüzden yalnız mesafeye bakmak geçerli hareketi de reddedebilir.”

### Eşik deneyini gösterirken

| Eşik | Elenen | Sonlu çıktı | Yorum |
| --- | --- | --- | --- |
| 15 m/s | 62 | 70/81 | Normal ölçümler de elendi; rota bozuldu |
| 20 m/s | 7 | 81/81 | İki ek ölçüm elendi |
| 30 m/s | 5 | 81/81 | Varsayılan ayar korundu |

20 m/s’nin tüm çıktı hatası 1,1188 m; 30 m/s’nin 1,1470 m. Küçük farkı saklama. Tek dosyada daha düşük hata, farklı veride daha iyi sonuç garantisi değildir. 15 m/s ile diğerlerini hata üzerinden kıyaslarken örnek sayılarının farklı olduğunu belirt; ortak 62 satırlık karşılaştırma comparison.json içinde vardır.

### Kodda dört anahtar

last: son kabul edilen ölçümün indeksi. continue: sıçrama kararından sonra referansı değiştirmeden sonraki satıra geçiş. accepted: dayanak olarak kullanılacak ölçümler. np.interp: iki dayanak arasını zaman oranına göre doldurma.

### Bir sınırlılık cümlesi

> “İnterpolasyon gelecekteki geçerli ölçümü de kullandığından bu çözüm çevrimdışı. Başta veya sonda iki dayanak yoksa sessizce tahmin üretmiyorum; sonucu eksik bırakıyorum.”

---

## Görev 2 demo ve anlatım

Kamerada yeşil tespit ve uygun durum görüldü; kayıp/yeniden başlama kullanıcı tarafından doğrulandı. Küçük nesne koşulu sentetik videoda doğrulandı. Gerçek kamera alan/boyut ve ek ışık kontrolleri açık. Demo cümlelerini gösterdiğin durumla eşleştir.

### Ekranda göster

```sh
python gorev2/color_demo.py --source 0
```

Kendi tek renkli nesneni kullan. Önce alan dışında tut; sonra merkeze getir; ardından kaldır veya küçült. Her hareketten sonra durum ve sayaç değişiminin görünmesi için kısa süre bekle. Kamera yerine kendi kısa videonun yolunu --source ile verebilirsin.

### Demo sırasında - ancak ekranda doğrulandıysa söyle

> “Burada tek renkli nesne HSV renk aralığı ve kontur yöntemiyle bulunuyor. Nesnenin merkezi alan içinde ve boyutu yeterliyken KİLİT VAR yazısı çıkıyor, süre sayacı başlıyor. Nesne kaybolduğunda veya koşullardan biri bozulduğunda sayaç sıfırlanıyor. Sağ üstte milisaniye gösterimli sistem saati yer alıyor.”

### Mantığı anlatırken

> “Önce görüntüyü HSV’ye çevirip seçilen renk için maske oluşturuyorum. Küçük gürültüleri azaltıp uygun konturlar arasından en büyüğünü seçiyorum. Kutunun merkezini ve görüntüye göre boyutunu hesaplayarak koşulları kontrol ediyorum.”

### Bilmen gereken ölçüler

| Kural | Doğru anlatım |
| --- | --- |
| Merkez alanı | Yatayda kenarlardan %25’er, dikeyde %10’ar boşluk |
| Nesne konumu | Kutunun merkezi alanın içinde; tüm nesne şartı yok |
| Boyut | Genişlik veya yükseklik oranından en az biri yeterli |
| Eşik | En az %5; uygulamanın varsayılanı %6 |
| Kutu | Kırmızı, BGR=(0,0,255), 2 piksel kalınlık |

### Kodda gösterilecek yerler

detect: HSV, maske ve kontur. lock_condition: merkez ve “veya” koşulu. LockTimer.update: kesintisiz süre ve sıfırlama. annotate: alan, kırmızı kutu, saat ve Türkçe yazı.

Küçük nesne için söyleyebileceğin cümle: “Boyut koşulunu kontrollü sentetik videoda denedim. Nesne merkezde tespit edilse de yeterince büyük olmadığında KİLİT YOK kaldı.” Kendi kamera ve ışık deneyini bundan ayrı anlat.

---

## Olası sorular ve yanıtlar

### Neden 30 m/s seçtin?

> “Bu veri setindeki normal hareketin üzerinde pay bırakan bir başlangıç eşiği olarak kullandım. 15, 20 ve 30 ayarlarını çalıştırıp etkilerini karşılaştırdım. 30 ayarı beş sıçramayı eledi; farklı veri için yeniden değerlendirmek gerekir.”

### 20 m/s daha düşük hata veriyorsa neden onu seçmedin?

> “Evet, bu dosyada biraz daha düşük hata verdi ama iki ek ölçümü de eledi. Tek veri setindeki en düşük hataya göre genelleme yapmak istemiyorum. Seçim gerekçesini ve ölçüm kaybını birlikte değerlendiriyorum.”

### Neden önceki ham noktayı kullanmadın?

> “Önceki ham nokta sıçramalı olabilir. Onu referans alırsam ardından gelen normal ölçümü de yanlış eleyebilirim. Bu nedenle son kabul edilen noktayı tutuyorum.”

### İnterpolasyon gerçek konumu geri mi getiriyor?

> “Hayır. İki geçerli GNSS ölçümü arasında tahmin üretiyor. Gerçek konumu yalnız sonucu değerlendirmek için kullanıyorum.”

### Bu nesne takip sistemi mi?

> “Her karede renkli nesneyi tespit ediyor ve en büyük konturu seçiyor. Aynı nesnenin kimliğini kareler boyunca koruyan bir takip algoritması içermiyor.”

### Saat ve süre neden farklı kaynaktan geliyor?

> “Ekrandaki saat sistem saatidir. Kamera süresini, sistem saati ayarından etkilenmemesi için monotonik saatten hesaplıyorum. Dosya videosunda süre kare sayısı ve FPS üzerinden geliyor.”

### Bilmiyorsan nasıl yanıtlamalısın?

“Bunu henüz denemedim; şu deneyi yaparak kontrol edebilirim” demek yeterlidir. Örneğin farklı ışıkta başarı yüzdesini ölçmediysen sayı verme. İlk sonlu GNSS noktasını güvenilir kabul etmenin bir sınırlılık olduğunu söyleyebilirsin.

---

## Prova ve kişisel notlar

### Çalışma yöntemi

1. Önce sayfa 2’yi okuyup Görev 1’i çalıştır. Metni kapatıp problemi, yöntemi ve sonucu üç cümlede anlat. 2. Sayfa 3’teki hız örneğini hesap makinesiyle doğrula. 3. Görev 2’yi gerçekten çalıştırıp sayfa 4’teki durum değişimlerini gözle. 4. Süre tutarak tek deneme kaydı al; 3-5 dakika aralığına göre kısalt.

### Konuşurken düzeltmen gereken ifadeler

| Kaçın | Bunun yerine |
| --- | --- |
| 15 ms / 30 ms | 15 m/s / 30 m/s; metre bölü saniye |
| Ufak tefek şaşma | 15 m/s’de çok sayıda ölçüm elendi ve belirgin sapma oluştu |
| Tamamen hatasız | Bu veri setinde gerçek rotaya daha yakın |
| 30 her zaman en iyi | Bu deneyde daha uygun sonuç verdi |
| Yatay ve dikey en az %6 | Yatay veya dikey eksenlerden en az birinde %6 |
| Kendi deneyim gibi sentetik sonucu anlatma | Verinin ve videonun kaynağını açıkça söyle |

### Kapanış için kendi deneyinle doldur

> “Bu çalışmada en çok [gerçekten zorlandığın konu] üzerinde durdum. Önce [gerçekten denediğin yaklaşım] denedim; [gözlediğin sonuç] gördüm. Sonra [yaptığın değişiklik] uyguladım. Bu deneyden [kendi öğrendiğin nokta] sonucunu çıkardım. Sonraki adımım [somut iyileştirme] olacak.”

Gerçek gözlem örneğin: “İlk denemede yüzümü ve koyu telefonu gösterdiğimde kutu oluşmadı. Telefonda yeşil bir örnek gösterince tespit oluştu. Böylece uygulamanın seçilen rengi aradığını gördüm.” GNSS için: “Eşiği küçültmek her zaman daha temiz sonuç vermedi.” Bunları kendi konuşma biçimine uyarla.

### Kayıt öncesi kontrol

[ ] Terminal ve grafikler hazır. [ ] İki görev de çalışıyor. [ ] Yazılar ve saat okunuyor. [ ] Gerçek/sentetik kaynaklar ayrılmış. [ ] Kendi sesim var. [ ] Kritik parametreleri nedenleriyle açıklıyorum. [ ] Süre 3-5 dakika. [ ] README ve video bağlantısı tamam.

### Bu rehberin dayandığı kayıtlar

Kaynaklar: kullanıcının 28 Kasım GNSS çıktıları (results/benim-esik-deneyim/comparison.json), kamera ekran görüntüsü ve sayaç sıfırlama beyanı; gorev1/clean_gnss.py, gorev2/color_demo.py; sağlanan ödev PDF’si ve docs/07-kullanim-ve-teslim.md. Kişisel kamera görüntüleri repoya eklenmedi. Rehber yapay zekâ desteğiyle hazırlanmıştır; kendi anlatımın ve açık deneylerin yerine geçmez.
