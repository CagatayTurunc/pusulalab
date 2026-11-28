# Doğrulama planı

Doğrulama üç kanıta dayanır: saf mantık testleri, tekrarlanabilir sentetik video ve kişinin kendi nesnesiyle yaptığı gerçek deney. Bir katmandaki sonuç diğerinin yerine geçmez.

## Otomatik testler

Komut: `python -m unittest discover -s tests -v`.

| Test yöntemi | Bağlı ister | Beklenen |
|---|---|---|
| `test_gap_uses_elapsed_time` | T102, T103 | Kopukluk sonrası geçerli ölçüm kabul; iç boşluk doğrusal |
| `test_jump_does_not_poison_next_point` | T102 | Sıçrama elenir; sonraki normal ölçüm kabul |
| `test_edges_not_extrapolated` | D03 | Uçta eksik çıktı NaN |
| `test_bad_time_or_too_few_anchors` | D02, D03 | Hatalı zaman/yetersiz dayanak ValueError |
| `test_center_and_or_condition_and_edges` | T205, T206 | Sınır dahil; tek eksen yeterli; küçük/dışarıda/kayıp reddedilir |
| `test_timer_is_continuous_and_resets` | T207, D04 | Süre ilerler, kesilince sıfırlanır |
| `test_detection_and_exact_red_box` | T201, T203 | Yeşil kutu bulunur; kırmızı piksel BGR=(0,0,255) |

## Sentetik entegrasyon

```sh
python gorev2/make_demo.py
python gorev2/color_demo.py --source data/color_demo.avi --headless --output results/gorev2/annotated.avi
python -m gorev2.verify_demo
```

| Aralık | Senaryo | Beklenen uygun kare |
|---|---|---|
| 0-2 s | Alan dışı nesne | 0/60 |
| 2-5 s | İçeride yeterli boyut | 90/90 |
| 5-6 s | Kayıp nesne | 0/30 |
| 6-8 s | Küçük nesne | 0/60 |
| 8-10 s | Tekrar uygun nesne | 60/60 |

300 kare/30 FPS girdide en uzun bölüm 90 karedir. Sayaç ilk karede 0’dan başladığı için gösterilen en yüksek süre 89/30=2,967 s olur.

`verify_demo` yalnız durum sayısını değil, her bölümde nesnenin tespit edilip edilmediğini de doğrular. Alan dışındaki ve küçük nesneli bölümlerde 60/60 tespit olmasına rağmen uygun durum 0/60 olmalıdır. Kabul kaydı: `results/gorev2/acceptance.json`. Bu kanıt sentetik videoya aittir; gerçek kamera test listesi ayrı tutulur.

## Gerçek deney kabul listesi

- [ ] AV köşelerini kendi görüntü çözünürlüğünden hesapla ve karşılaştır (T202).
- [ ] Sağ üst saatin HH:MM:SS.mmm biçiminde okunabildiğini göster (T204).
- [ ] Nesneyi alan dışına çıkar; durumu ve sayacı gözle (T205, T207).
- [ ] Merkez içerideyken nesneyi küçült; oran koşulunu gözle (T206).
- [ ] Nesneyi tamamen kaldır ve yeniden getir; sayaç yeniden 0’dan başlasın (D04).
- [ ] İki ışık koşulunda HSV aralığını, gözlemi ve ekran görüntüsünü kaydet.
- [ ] Benzer renkli arka plan/iki nesneyle en büyük kontur sınırlılığını gözle.
- [ ] Kamera açılamadığında hata mesajını kontrol et.

## Görev 1 deney listesi

- [ ] Kendi çalıştırmanda 81 satır, 8 eksik ve varsayılan ayarda 5 sıçramayı doğrula.
- [ ] 15, 20, 30 m/s eşiklerini ayrı klasörlere yaz; elenen satır ve hata farkını açıkla.
- [ ] Aynı satırlardaki hata ile tüm temiz çıktının hatasını ayrı yorumla.
- [ ] Gerçek konumu değiştirmeden/algoritmaya katmadan temizleme fonksiyonunun girişini incele.

Koşumun tarihi, Python/paket sürümleri, komutları ve sonuçları deney günlüğünde saklanır. Önceki logu yeni deney yapılmış gibi değiştirmek yerine yeni tarihli kayıt eklenir.
