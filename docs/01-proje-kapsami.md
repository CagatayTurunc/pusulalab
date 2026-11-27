# Proje kapsamı

PusulaLab, iki bağımsız masaüstü deneyi üzerinden temel veri ve görüntü işleme becerilerini gösterir. Çıktılar çalışan kod, ölçülen sonuç, gerekçeli tasarım ve kişinin kendi anlatımıdır.

## Kaynak ve öncelik

| Kaynak | Sağladığı bilgi | Kullanım sınırı |
|---|---|---|
| Kullanıcının verdiği ödev PDF’si, sayfa 2 | İki görevin işlevleri ve en az iki görev seçimi | Bu çalışmanın görev kapsamı |
| Aynı PDF, sayfa 3 | GitHub, kısa README ve sesli video | Teslim kontrolü |
| Paylaşılan WhatsApp duyurusu | 30 Kasım teslimi, özgün anlatım ve öğrenme beklentisi | Kişisel çalışma süreci |
| Verilen CSV | Konum verisi, gerçek rota ve GNSS ölçümleri | Görev 1 girdisi ve değerlendirmesi |

Tam yarışma şartnamesi sağlanmadı. Bu nedenle buradaki tasarım, ödevde yazılı kurallara göre değerlendirilir. Kaynak PDF, özel iletişim bilgileri ve ekran görüntüsü repoya eklenmedi; CSV yalnız bu özel çalışma deposunda tutuluyor.

## Kapsam

**Görev 1:** Sıçramalı/eksik konum verisini eşiğe göre işaretle, iç boşlukları doldur, üç rotayı karşılaştır ve ortalama konum hatasını hesapla.

**Görev 2:** Kamera veya videodaki tek renkli masaüstü nesnesini HSV ve konturla bul; merkez alanı, kutu, sistem saati ve koşula bağlı süreyi göster.

## Başarı ölçütleri

- Zorunlu işlevler `02-gereksinim-analizi.md` içindeki ölçülebilir ölçütleri sağlar.
- Temizleme algoritması gerçek konumu kullanmaz; değerlendirme ayrı yapılır.
- Parametrelerin neden seçildiği ve değiştiklerinde ne olduğu açıklanabilir.
- Gerçek deney ile sentetik ön kontrol birbirinden ayırt edilir.
- Çalıştırma yönergesi, kişisel deneyim ve 3-5 dakikalık sesli video teslim edilir.

## Açık noktalar

| Belirsizlik | Mevcut yaklaşım |
|---|---|
| PDF videoda 4 adım der, 3 madde listeler | Listelenen demo, mantık ve kod incelemesi kapsanır; sona kısa gözlem eklenir |
| 30 Kasım teslim saati belirtilmemiş | Kayıt 29 Kasımda hazırlanır; 30 Kasım son dakikaya bırakılmaz |
| Sayaç kesintisinde davranış tanımlı değil | Kesintisiz süre seçildi; koşul kesilince sıfırlanır |
| Alan sınırındaki merkez için eşitlik tanımlı değil | Sınır dahil kabul edilir ve test edilir |
| Sabit başarı süresi verilmemiş | Ek bir “N saniye sonra başarı” kuralı üretilmez |
