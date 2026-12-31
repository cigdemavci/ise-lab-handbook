# Video Tracking Workshop

[English version](video-tracking-workshop.en.md)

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

Her testin hangi kalite gereksinimini desteklediği, oracle'ı ve neyi kanıtlamadığı [Kalite Modeli ve Test Gerekçeleri](video-tracking-quality-model.md) belgesinde ve test docstring'lerinde yazılıdır.

| Kavram | Kodda nerede? | Testte neye bakmalı? |
| --- | --- | --- |
| **Strategy** | `TrackingFacade.change_algorithm`, Canny ile Sobel arasında seçim yapar. | `test_p1_002_both_strategies_detect_three_objects` iki stratejinin de sahneyi bulduğunu kontrol eder. `test_p1_003_switch_preserves_tracks`, değişim çağrısından sonra iz kimliklerinin korunduğunu kontrol eder. Değişimin gerçekten uygulandığını kanıtlamaz: çağrı yok sayılsa da geçer ([kalite modeli](video-tracking-quality-model.md#5-açık-bulgular-ve-insan-kararı-bekleyen-konular), M07). |
| **Flyweight** | `DescriptorPool.get`, aynı meyve türü için aynı tanımlayıcıyı döndürür. | `test_p2_001_flyweight_identity`, aynı türün nesneyi paylaştığını ve farklı türlerin paylaşmadığını kontrol eder. |
| **Observer** | `EventBus.publish` abonelere bildirim yapar. `TrackingFacade.unsubscribe` aboneliği kaldırır. | `test_p3_002_unsubscribe_stops_delivery`, abonelik kaldırılmadan önce olay geldiğini ve sonrasında gelmediğini kontrol eder. |

### Abonelik nasıl çalışır?

**Abone**, bir olay olduğunda çağrılmak üzere sisteme kaydedilen fonksiyondur. Örneğin demoda olayları JSONL dosyasına yazan fonksiyon, `TrackingFacade.subscribe` ile kaydedilir. Takipçi bir meyveyi ilk kez gördüğünde veya konumunu güncellediğinde bir olay üretir. `EventBus`, olayı kayıtlı fonksiyonlara iletir. `unsubscribe` bir fonksiyonu listeden çıkarır. Takip devam eder ve o fonksiyona sonraki olaylar iletilmez.

Bir **kare**, videodaki tek bir görüntüdür. Abonelik testinde, ilk kare işlenince kayıtçı üç olay alır. Kayıtçı abonelikten çıkarılır ve ikinci kare takip koduna verilir. Kayıtçının listesinde hâlâ üç olay varsa test geçer.

**Bir örneği baştan sona izleyin.** Önce Canny demosunu çalıştırın. Ardından, atölye klasöründen `python -m unittest discover -s tests -k unsubscribe -v` komutuyla abonelik testini tek başına çalıştırın. Gereksinim, abonelik kaldırıldıktan sonra yeni olay gelmemesidir. Karar, kaldırma işlemini facade üzerinden olay dağıtıcısına iletmektir. Kanıt, ikinci kare işlendiğinde kaldırılan abonenin olay sayısının artmamasıdır. Sağlanan sürüm düzeltmeyi içerdiği için test yeşil çalışır.

## 2. Framework’ü bir değişiklik üzerinde uygulayın

Bir **kare**, videoyu oluşturan tek bir görüntüdür. Normal demo komutundaki `--frames 12`, programa 12 görüntü işlemesini söyler. Program işlenen görüntüleri bir MP4 dosyasına, takip sırasında oluşan bildirimleri ise bir JSONL dosyasına yazar.

**Göreviniz:** Program hiç görüntü işlemeden bir video üretmeye çalışırsa ne olacağını kontrol edin. `--frames 0` seçeneği, programa sıfır görüntü işlemesini söyler. Bu isteği, program dosya oluşturmadan önce reddedecek küçük bir değişikliği agent’la birlikte yapacaksınız.

### 1. Önce hatayı gözlemleyin

Kurulum bölümündeki komutları çalıştırdıktan sonra, aynı klasörde şu denemeyi yapın:

```bash
python demo.py --algorithm canny --frames 0 --output out/ilk-sifir.mp4 --events out/ilk-sifir.jsonl
```

Başlangıç sürümü isteği kabul eder ve iki dosya oluşturur. Bunu not edin. Ardından beklediğiniz sonucu yazın: **Program anlaşılır bir hata vermeli, başarısızlık durumuyla kapanmalı ve iki dosyadan hiçbirini oluşturmamalı.** `--frames 12` ile normal çalışma korunmalı.

### 2. Agent’a önce inceleme görevi verin

`labs/video-tracking/` klasörünü kodlama agent’ınızda açın. İlk mesajınız şu olabilir:

> Şimdilik dosyaları değiştirme. `demo.py` dosyasını oku. Kare sayısının nerede alındığını ve MP4 ile JSONL dosyalarının nerede oluşturulduğunu göster. Sıfır kare isteğini dosyalar oluşmadan reddetmek için küçük bir değişiklik ve bir test planı öner.

Planı okuyun. Agent’ın yalnızca bu hatayı hedeflediğini, kontrolü dosyalar oluşmadan önce yapacağını ve geçerli bir girdiyi de deneyeceğini kontrol edin.

### 3. Önce testi, sonra düzeltmeyi yaptırın

Agent’a önce **sıfır kare için bir test** eklemesini söyleyin. Test hem programın başarısızlık durumunu hem de iki dosyanın oluşmadığını kontrol etmeli. Bu testin başlangıçta neden başarısız olduğunu görün. Sonra küçük düzeltmeyi uygulamasına izin verin ve kod farkını gözden geçirin. Agent’ın yeni test eklemesi, mevcut beklentileri değiştirmesini gerektirmez.

> **Neden bu testi agent yazabilir?** [Lab Kuralları v2, DEC-01](../docs/decisions/lab-rules-v2.md#dec-01--test-yazarlığı-kritikliğe-bağlıdır): sıfır kare davranışı export riskine (R4, Orta) bağlıdır, kritik değildir. Agent’ın yazdığı test yardımcı kanıttır; kodu siz incelersiniz. Kimlik, eşik ve tespit davranışının kabul testlerini (v2.1 AC01–AC09) ise **siz** yazarsınız; bkz. [kalite modeli §7](video-tracking-quality-model.md#7-ai-native-test-mühendisliği-v21-kabul-kriterleriyle-eşleme-lab-kuralları-v2).

### 4. İki koşuyu kendiniz tekrar edin

Daha önce kullanılmamış çıktı adları seçin. Sonra testleri ve iki denemeyi çalıştırın:

```bash
python -m unittest discover -s tests -v
python demo.py --algorithm canny --frames 0 --output out/kontrol-sifir.mp4 --events out/kontrol-sifir.jsonl
python demo.py --algorithm canny --frames 12 --output out/kontrol-oniki.mp4 --events out/kontrol-oniki.jsonl
```

İkinci komutta **hata mesajı görünmeli ve `kontrol-sifir` dosyaları oluşmamalı**. Üçüncü komutta normal video ve olay dosyası oluşmalı. Sıfır kare koşusunda programın hata vermesi tek başına yeterli kanıt değildir. Sonucun diğer yarısı, iki dosyanın da oluşmadığını gözlemlemektir.

Abonelik testi, **gereksinim → karar → kanıt** ilişkisinin tamamlanmış örneğidir. Sıfır kare görevi aynı akışı sizin uygulamanız için açık bırakılmıştır. [Proje şablonunun agent kuralları](https://github.com/cigdemavci/ise-project-template/blob/main/AGENTS.md)

## 3. Teslim edin

- Küçük kod değişikliği ve eklediğiniz test.
- Agent’a verdiğiniz ilk mesaj ve planında kabul ettiğiniz veya değiştirdiğiniz bir karar.
- Düzeltme öncesi ve sonrası gözleminiz. Hangi komutu çalıştırdığınızı ve sonucu nasıl kontrol ettiğinizi yazın.

Test kapsamı ile açıklanabilirlik kapsamını ayrı raporlayın. Örneğin, abonelik iptalinin kanıtı ilgili testin sonucu ve çağrı zinciridir. Pilotun kapsama yüzdesi bu karara tek başına kanıt oluşturmaz.

[Açıklanabilirlik grafı](https://github.com/cigdemavci/ise-project-template/blob/docs/explainability-graph/docs/architecture/explainability-graph-kilavuzu.md) · [Ana İçindekiler Dizini](../WIKI_TOC.md)

## İleri seviye tutorial

[End-to-End Multi-Agent SDLC Case Study](../docs/multi-agent-sdlc-case-study.md) — geçici örtülme sonrası nesne kimliği koruma için ayrı, önerilen tasarım egzersizi.

## Takip sonucunu hangi kanıtla yorumlarız?

İki nesne birbirinin önünden geçerken sistem her karede ikisinin de konumunu doğru bulabilir, fakat geçişten sonra kimliklerini birbirine atayabilir. Luiten ve çalışma arkadaşlarının HOTA değerlendirme çerçevesi tespit, ilişkilendirme ve konumlandırma başarısını ayırt eder. Bu ayrım, tek karede ikna edici görünen bir sonucun zaman içinde neden hatalı bir yörünge üretebildiğini açıklar.

Atölyede görüntü işleme stratejisi değiştirildiğinde daha dar bir mühendislik sorusunu inceleyebilirsiniz. Değişiklik öncesindeki iz kimliğini kaydedin ve sonrasında aynı nesneye hangi kimliğin atandığını karşılaştırın. Yalnızca ekranda kaç nesne bulunduğunu saymak, iki kimliğin yer değiştirmesini gözden kaçırır.

Başarılı bir regresyon testi seçilen kare dizisi ve yapılandırma için kanıt sağlar. Sonucun başka koşullara taşınıp taşınmadığını araştırmak için geçiş açısını değiştirebilir veya nesnelerden birini kısa süre örterek yörüngelerin nerede ayrıştığını inceleyebilirsiniz. HOTA skoru raporlamak ayrıca etiketlenmiş referans verisi ve uygun bir değerlendirme işlemi gerektirir.

```mermaid
flowchart TD
A["İki nesne kesişir"] --> B["Konumları kontrol et"]
A --> C["Kareler arası kimlikleri karşılaştır"]
B --> D["İki nesne de tespit edildi"]
C --> E["Kimlik korundu veya değişti"]
```

**Kaynak** — Luiten et al., [HOTA: A Higher Order Metric for Evaluating Multi-Object Tracking](https://arxiv.org/abs/2009.07736).

[Video tracker ve ajan destekli geliştirme sisteminin yazılım mimarileri](../docs/video-tracker-system-architectures.md)
