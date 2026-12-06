# Video Tracking Workshop

Bu atölyede sentetik video üzerinde meyve takibi yapan bir Python pilotunu çalıştıracak, bir mimari değişikliği testle doğrulayacak ve sonucu PR kanıtı olarak kaydedeceksiniz. Kamera veya kişisel veri gerekmez. Pilot, atölye ölçütlerinden türetilen bir referans uygulamadır.

## Başlangıç dosyaları

- [Kaynak kodu, testler, mimari raporlar ve demo kanıtları (Drive)](https://drive.google.com/drive/folders/1xNXI49pTDUujXl4DRQYRta8DaU8e66Ej)
- [Pilot uygulama ve doğrulama raporu (Google Docs)](https://docs.google.com/document/d/1GYQ-RQWo95hEbs2HE-eobv7ycvjLrmDjp-MhTI0QhCo/edit)
- [Öğrenci Hızlı Başlangıç Kartı](../docs/student-quickstart.md)

Drive dosyaları için ders kapsamında yetkilendirilmiş hesabınızı kullanın. Erişim gerekiyorsa eğitmene bildirin.

## 1. Pilotu çalıştırın

Drive’daki **Kaynak kodu ve testler** klasöründen dosyaları alıp aşağıdaki klasör düzenine yerleştirin. Python 3.12 ile doğrulanan pilotta bağımlılık sürümleri `requirements.txt` içinde sabitlenmiştir.

```text
video-tracking/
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

Her MP4’ü OpenCV ile geri okuyup kareleri sayın. JSONL olaylarının kare numaralarını, olay türlerini ve iz kimliklerini doğrulayın. Referans koşuda her algoritmada 12 okunabilir kare, 36 olay ve 1–3 iz kimlikleri gözlendi.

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
