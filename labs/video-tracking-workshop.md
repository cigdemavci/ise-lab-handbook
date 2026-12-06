# Video Tracking Workshop

Bu atölyede hazır bir Python projesi üzerinde **agent destekli bir değişikliği nasıl yöneteceğinizi** öğreneceksiniz. Beklenen davranışı tanımlayacak, agent’ın planını inceleyecek, değişikliği test edecek ve PR’da kanıt sunacaksınız. Örnek proje sentetik videoda meyve takibi yapar. Kamera veya kişisel veri gerekmez.

## Başlangıç dosyaları

- [Kaynak kodu](video-tracking/src/tracking.py) · [Testler](video-tracking/tests/test_tracking.py)
- [Demo betiği](video-tracking/demo.py) · [Bağımlılıklar](video-tracking/requirements.txt)
- [Öğrenci Hızlı Başlangıç Kartı](../docs/student-quickstart.md)

Bu dosyalar depodan doğrudan indirilebilir. Ders kapsamında ek raporlar ve pilot logları için [Drive arşivini](https://drive.google.com/drive/folders/1xNXI49pTDUujXl4DRQYRta8DaU8e66Ej) kullanabilirsiniz.

## 1. Pilotu çalıştırın

Depoyu klonlayıp `labs/video-tracking/` klasörüne girin veya dört dosyayı aşağıdaki düzenle indirin. Python 3.12 ile doğrulanan pilotta bağımlılık sürümleri `requirements.txt` içinde sabitlenmiştir.

```text
labs/video-tracking/
├── demo.py
├── requirements.txt
├── src/
│   └── tracking.py
└── tests/
    └── test_tracking.py
```

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
mkdir -p out
python demo.py --algorithm canny --frames 12 --output out/canny.mp4 --events out/canny.jsonl
python demo.py --algorithm sobel --frames 12 --output out/sobel.mp4 --events out/sobel.jsonl
```

Windows PowerShell’de ortamı `.venv\Scripts\Activate.ps1` ile etkinleştirin. Çıktı klasörünü `mkdir out` ile oluşturun ve aynı test ve demo komutlarını çalıştırın.

Her MP4’ü OpenCV ile geri okuyup kareleri sayın. JSONL olaylarının kare numaralarını, olay türlerini ve iz kimliklerini doğrulayın. Referans koşuda her algoritmada 12 okunabilir kare, 36 olay ve 1–3 iz kimlikleri gözlendi.

## Kodla final başlıklarını eşleştirin

| Kavram | Kodda nerede? | Testte neye bakmalı? |
| --- | --- | --- |
| **Strategy** | `TrackingFacade.change_algorithm`, Canny ile Sobel arasında seçim yapar. | `test_p1_003_switch_preserves_tracks` algoritma değişse de iz kimliklerinin korunduğunu kontrol eder. |
| **Flyweight** | `DescriptorPool.get`, aynı meyve türü için aynı tanımlayıcıyı döndürür. | `test_p2_001_flyweight_identity`, aynı türün nesneyi paylaştığını ve farklı türlerin paylaşmadığını kontrol eder. |
| **Observer** | `EventBus.publish` abonelere bildirim yapar. `TrackingFacade.unsubscribe` aboneliği kaldırır. | `test_p3_002_unsubscribe_stops_delivery`, abonelik kaldırılmadan önce olay geldiğini ve sonrasında gelmediğini kontrol eder. |

### Abonelik nasıl çalışır?

**Abone**, bir olay olduğunda çağrılmak üzere sisteme kaydedilen fonksiyondur. Örneğin demoda olayları JSONL dosyasına yazan fonksiyon, `TrackingFacade.subscribe` ile kaydedilir. Takipçi bir meyveyi ilk kez gördüğünde veya konumunu güncellediğinde bir olay üretir. `EventBus`, olayı kayıtlı fonksiyonlara iletir. `unsubscribe` bir fonksiyonu listeden çıkarır. Takip devam eder ve o fonksiyona sonraki olaylar iletilmez.

Bir **kare**, videodaki tek bir görüntüdür. Abonelik testinde, ilk kare işlenince kayıtçı üç olay alır. Kayıtçı abonelikten çıkarılır ve ikinci kare takip koduna verilir. Kayıtçının listesinde hâlâ üç olay varsa test geçer.

**Bir örneği baştan sona izleyin.** Önce Canny demosunu çalıştırın. Ardından, atölye klasöründen `python -m unittest discover -s tests -k unsubscribe -v` komutuyla abonelik testini tek başına çalıştırın. Gereksinim, abonelik kaldırıldıktan sonra yeni olay gelmemesidir. Karar, kaldırma işlemini facade üzerinden olay dağıtıcısına iletmektir. Kanıt, ikinci kare işlendiğinde kaldırılan abonenin olay sayısının artmamasıdır. Sağlanan sürüm düzeltmeyi içerdiği için test yeşil çalışır.

## 2. Framework’ü bir değişiklik üzerinde uygulayın

**Örnek görev** — Kullanıcı `--frames 0` verdiğinde demo anlaşılır bir hata göstermeli ve yeni çıktı dosyası oluşturmamalı. Pozitif kare sayısıyla mevcut çalışma korunmalı. Başlangıç sürümünde sıfır kare isteği başarı koduyla dönüyor ve çıktı dosyaları oluşuyor. Bu davranışı kendi kopyanızda gözlemleyin.

| Adım | Öğrencinin kararı | Agent ile yapılacak iş |
| --- | --- | --- |
| **1. Tanımla** | Issue veya lab notuna beklenen davranışı, kabul ölçütünü ve değişikliğin sınırını yaz. | Agent’tan mevcut kod ve testlerin nerede olduğunu göstermesini iste. |
| **2. Planı incele** | Yaklaşımı, etkilenen dosyaları ve doğrulama adımlarını gözden geçir. Düzenlemeye ne zaman başlanacağına karar ver. | Agent, değişiklik yapmadan önce küçük bir plan ve sınır durumu testleri önersin. |
| **3. Uygula ve doğrula** | Negatif testin önce beklenen nedenle başarısız olduğunu, sonra geçtiğini ve normal demo koşusunun çalıştığını kontrol et. | Onaylanan değişikliği ve yeni testi uygulat. Testi geçsin diye mevcut testleri gevşetme. Testleri kendin yeniden çalıştır ve Git diff’ini oku. |
| **4. Kanıtı paylaş** | PR veya lab notuna gereksinimi, kararını, test sonucunu ve eksik kanıt varsa onu yaz. Yayımlama ve birleştirme kararını ekip incelemesiyle ver. | Agent’tan taslak bir özet isteyebilirsin. Yalnızca gerçekten gözlediğin sonuçları kaydet. |

İlk agent istemi örneği:

> Şimdilik dosyaları düzenleme. `--frames 0` girildiğinde demoda ne olduğunu incele. Bu girdinin uyarıyla reddedilmesi ve yeni MP4 veya JSONL oluşturmaması için küçük bir plan öner. Hangi dosyaları etkileyeceğini ve pozitif bir örnekle birlikte nasıl test edeceğini söyle.

Abonelik testi, **gereksinim → karar → kanıt** ilişkisinin tamamlanmış örneğidir. Sıfır kare görevi ise aynı akışı baştan uygulamanız için açık bırakılmıştır. [Proje şablonunun agent kuralları](https://github.com/cigdemavci/ise-project-template/blob/main/AGENTS.md)

## 3. Teslim edin

1. Issue veya lab notundaki kısa gereksinim ve kabul ölçütü.
2. Agent’ın ilk planından bir karar ve bunu neden kabul ettiğiniz veya değiştirdiğiniz.
3. Test komutları ve gözlenen sonuç. Bir PR açtıysanız bağlantısını ekleyin.

Test kapsamı ile açıklanabilirlik kapsamını ayrı raporlayın. Örneğin, abonelik iptalinin kanıtı ilgili testin sonucu ve çağrı zinciridir. Pilotun kapsama yüzdesi bu karara tek başına kanıt oluşturmaz.

[Açıklanabilirlik grafı](https://github.com/cigdemavci/ise-project-template/blob/docs/explainability-graph/docs/architecture/explainability-graph-kilavuzu.md) · [Ana İçindekiler Dizini](../WIKI_TOC.md)
