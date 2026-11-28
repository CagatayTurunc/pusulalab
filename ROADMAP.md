# PusulaLab yol haritası

Aşamalar takvimden önce çıkış ölçütlerine göre kapanır. Referans kodun bulunması, kişisel çalışmanın tamamlandığı anlamına gelmez. Son güncelleme: 28 Kasım 2026.

| Aşama | Hedef tarih | Çıkış ölçütü | Durum |
|---|---|---|---|
| M0 Kapsam ve analiz | 27 Kasım | İsterler kimlikli, belirsizlikler yazılı | İlk sürüm hazır |
| M1 Tasarım ve mimari | 27-28 Kasım | Akışlar, modüller, parametreler ve karar gerekçeleri anlaşılır | İlk sürüm hazır; kişisel inceleme açık |
| M2 Görev 1 deneyi | 28 Kasım | Kod yeniden çalıştırılmış; eşik etkisi kendi ifadelerinle açıklanmış | Üç eşik Codex ile yeniden üretildi; kişisel inceleme açık |
| M3 Görev 2 deneyi | 28-29 Kasım | Kendi nesnen/kendi videonla alan, boyut, kayıp ve ışık testleri | Sentetik ön kontrol var; gerçek deney açık |
| M4 Doğrulama | 29 Kasım | Otomatik testler ve gerçek deney kanıtları ilişkilendirilmiş | Yerel testler geçti; gerçek deney açık |
| M5 Anlatım ve teslim | 29-30 Kasım | Kişisel README, 3-5 dk sesli demo ve erişilebilir bağlantılar | Açık |

## Sıradaki çalışma

28 Kasım koşumu: [Görev 1 başlangıç notu](docs/10-gorev1-baslangic.md). Üç ayar ayrı klasörlerde yeniden üretildi; ortak örnek kümesi karşılaştırıldı ve hata ortalamaları bağımsız doğrulandı. Aşağıdaki kutular kullanıcının kişisel çalışmasına ait olduğundan açık kalır.

- [ ] `docs/01` ve `docs/02` dosyalarını oku; her isterin neyi ölçtüğünü kendi cümlelerinle anlat.
- [ ] Sanal ortamı kendi terminalinde kur; testi ve Görev 1 komutunu çalıştır.
- [ ] `results/gorev1/metrics.json` değerlerini kontrol et; 73 ve 81 satırlık karşılaştırmanın farkını açıkla.
- [ ] 15, 20 ve 30 m/s ayarlarını farklı çıktı klasörlerinde dene; günlükte beklenen/gözlenen sonucu yaz.
- [ ] Görev 2’de kendi nesnenle deneye geç; HSV aralığını ve ışık koşulunu kaydet.

## Görev listesi ve bağımlılıklar

| İş | Ön koşul | Tamamlanma kanıtı |
|---|---|---|
| W01 İsterleri kişisel inceleme | M0 | Belirsizlikler ve açıklama notu |
| W02 Kurulum ve yeniden üretim | W01 | Çalıştırılan komutlar, ortam bilgisi |
| W03 GNSS eşik deneyi | W02 | Üç ayarın metriği ve kendi yorumun |
| W04 HSV kalibrasyonu | W02 | İki ışık koşulu, aralıklar ve görüntüler |
| W05 Gerçek video kabul testleri | W04 | Alan dışı/içi, küçük/kayıp nesne kanıtı |
| W06 README ve sesli anlatım | W03, W05 | Kişisel açıklamalar ve tek video |
| W07 Son erişim kontrolü | W06 | Repo/video değerlendiren kişi tarafından açılabiliyor |

## Çalışma disiplini

Her oturumda tek bir açık iş seç. Amacı ve beklediğin sonucu günlüğe yaz; çalıştır, gözlemini kaydet ve yalnız gerçek değişiklikleri commit et. Commit mesajı örnekleri: `docs: GNSS eşik deneyinin gözlemlerini ekle`, `fix: kamera kaynak hatasını açıkla`.

Görev 3, model eğitimi ve araç kontrolü bu teslimin kapsamına dahil değil. Yeni iş, mevcut iki görevin kabul ölçütlerini tamamlamaya katkı sağlıyorsa eklenir.
