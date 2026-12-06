# Video Tracking Workshop

Bu atölyede sentetik video üzerinde meyve takibi yapan bir Python pilotunu çalıştıracak, bir mimari değişikliği testle doğrulayacak ve sonucu PR kanıtı olarak kaydedeceksiniz. Kamera veya kişisel veri gerekmez. Pilot, atölye ölçütlerinden türetilen bir referans uygulamadır.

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

## 2. Mimariden değişikliğe ilerleyin

| Adım | Öğrenci çıktısı |
| --- | --- |
| Mimariyi okuyun | Kaynak ve tespit (P1), kimlik ve sahne (P2), olay ve çıktı (P3) sorumluluklarını mantıksal, bağımlılık, bileşen ve dağıtım görünümlerinde eşleştirin. |
| Değişiklik seçin | CR-01 için facade üzerinden abonelik kaldırmayı, CR-02 için olay kaydının değiştirilemezliğini inceleyin. Drive’daki delta raporu referans çözümü ve sınırlarını gösterir. |
| Kanıt oluşturun | Seçtiğiniz yeni değişikliği bir issue’ya yazın. Kabul ölçütünü testle bağlayın. Bir regresyon değişikliği için testin önce beklenen nedenle kırmızı, düzeltmeden sonra yeşil olduğunu kaydedin. Sağlanan pilot CR-01 çözümünü içeriyor. |
| PR hazırlayın | Issue bağlantısını, gereksinim → karar → kanıt izini, değişen dosyaları ve test çıktısını yazın. CI ya da insan incelemesi henüz gerçekleşmediyse durumunu açık bırakın. |

## 3. Teslim edin

1. Dört görünüm ve değişiklik gerekçesi.
2. İlgili gereksinim, kod ve test eşlemesi.
3. Test komutları, çıktı doğrulama kaydı ve sürüm bilgisi.
4. Açık doğrulamalar ve varsa ertelenen değişiklik için gerekçe.

Test kapsamı ile açıklanabilirlik kapsamını ayrı raporlayın. Örneğin, abonelik iptalinin kanıtı ilgili testin sonucu ve çağrı zinciridir. Pilotun kapsama yüzdesi bu karara tek başına kanıt oluşturmaz.

[Açıklanabilirlik grafı](https://github.com/cigdemavci/ise-project-template/blob/docs/explainability-graph/docs/architecture/explainability-graph-kilavuzu.md) · [Ana İçindekiler Dizini](../WIKI_TOC.md)
