# Video Tracking — Kalite Modeli ve Test Gerekçeleri

[English version](video-tracking-quality-model.en.md) · [Atölye kılavuzu](video-tracking-workshop.md) · [Testler](video-tracking/tests/test_tracking.py) · [Ana İçindekiler Dizini](../WIKI_TOC.md)

Bu belge, [Video Tracking Workshop](video-tracking-workshop.md) starter projesinin kalite modelini tanımlar. Her kalite gereksinimini (QR) bir teste, bir test oracle'ına ve bir kanıta bağlar. Her testin neyi kanıtladığını ve **neyi kanıtlamadığını** da açıkça yazar.

Dayanaklar:

- **Agent Destekli SDLC — Mühendislik Muhakemesi ve Güvence Kılavuzu v3.4:** Bölüm 2 (bağımsız doğrulama ve test manipülasyonu), Bölüm 3 (spec bir sözleşmedir) ve Bölüm 7 madde 2 (kanıt iddiayla eşleşmelidir).
- **Testing and Continuous Assurance of AI-Native SE Systems** (dahili taslak, 8 Aralık 2026): L1 ürün testi, test oracle mühendisliği, requirements / code / assurance evidence kapsamının ayrı ölçülmesi ve TRACK-001 test spesifikasyonu.
- **ISO/IEC 25010:2023** ürün kalite modeli. Karakteristik adları bu standarttan alınmıştır; modelin kapsamı bu projeye göre daraltılmıştır.

> **Kapsam.** Model `labs/video-tracking/` starter'ını kapsar: sentetik kaynak, renk tabanlı tespit, takip, olay yayını ve MP4/JSONL dışa aktarımı. Agent runtime, multi-agent entegrasyonu ve doğrulayıcı güvenilirliği (taslaktaki L2–L6) bu belgenin kapsamında değildir. Geçici örtülme sonrası kimlik koruma (TRACK-001) ayrı bir tasarım egzersizidir ([vaka çalışması](../docs/multi-agent-sdlc-case-study.md)); starter'ın bu özelliği sağladığı varsayılmaz.

## 1. Risk düzeyi

Kılavuzun risk–kapı matrisine göre starter **düşük risklidir**. Kişisel veri, ağ erişimi veya üretim ortamı yoktur. Değişiklikler anında geri alınabilir. Bu düzeyde zorunlu kapılar deterministik CI ve test dosyası kilididir. Aşağıdaki mutasyon analizi zorunlu bir kapı değildir. Testlerin gerekçelerini sınamak için eğitim amaçlı kullanılır.

## 2. Kalite karakteristikleri ve gereksinimler

| QR | ISO/IEC 25010 karakteristiği → alt karakteristik | Gereksinim | Ölçülebilir özellik / oracle |
| --- | --- | --- | --- |
| **QR-F1** | Fonksiyonel uygunluk → doğruluk | Her iki tespit stratejisi sentetik karedeki üç meyveyi doğru türle bulur. | Bilinen sahne: 2 elma + 1 armut (ground truth). |
| **QR-F2** | Fonksiyonel uygunluk → doğruluk | Sürekli görünen her nesne video boyunca aynı iz kimliğini korur. | Kimlikler `[1, 2, 3]` ve her karede değişmez. |
| **QR-F3** | Fonksiyonel uygunluk → tamlık | İz yaşam döngüsü tanımlıdır: `created → lost → recovered → lost → removed`. | `max_missed=1` ile beklenen olay dizisi. |
| **QR-F4** | Fonksiyonel uygunluk → doğruluk | Kare sınırı uygulanır: istenen sayıdan fazla kare işlenmez. | Üretilen ve okunabilen kare sayısı = istenen sayı. |
| **QR-F5** | Fonksiyonel uygunluk → uygunluk | Sıfır kare isteği dosya oluşmadan reddedilir. | Başarısız çıkış kodu **ve** iki çıktı dosyasının yokluğu. |
| **QR-C1** | Uyumluluk → birlikte çalışabilirlik | MP4 çıktısı OpenCV ile okunur; JSONL her satırda tanımlı alanları ve tipleri taşır. | Kare sayısı, kare boyutu, alan tipleri ve değer kümeleri. |
| **QR-C2** | Uyumluluk → birlikte çalışabilirlik | Olaylar değiştirilemez (immutable) kayıtlardır; aboneler birbirinin gördüğü olayı bozamaz. | Alan atamasında `FrozenInstanceError`. |
| **QR-M1** | Bakım yapılabilirlik → değiştirilebilirlik | Tespit algoritması çalışma sırasında değiştirilebilir (Strategy) ve iz durumu korunur. | Değişimden sonra yeni stratejinin **gerçekten** kullanıldığı ve kimliklerin korunduğu. |
| **QR-M2** | Bakım yapılabilirlik → modülerlik | Olay tüketicileri takip kodundan ayrıktır (Observer). Abonelik kaldırılınca teslimat durur. | Kaldırma öncesi ve sonrası olay sayısı. |
| **QR-M3** | Bakım yapılabilirlik → test edilebilirlik | Testler deterministiktir: kamera, ağ ve rastgelelik gerektirmez. | Aynı girdiyle tekrarlanan koşularda aynı sonuç. |
| **QR-P1** | Performans verimliliği → kaynak kullanımı | Aynı meyve türü tek bir tanımlayıcıyı paylaşır (Flyweight). | Nesne kimliği (`is`) eşitliği. |
| **QR-P2** | Performans verimliliği → kaynak kullanımı | Kaldırılan izler sahne durumundan silinir; durum sınırsız büyümez. | `removed` sonrası `scene.tracks` içinde iz kalmaması. |
| **QR-R1** | Güvenilirlik → hata toleransı | Tek karelik tespit kaybı kimliği bozmaz. Bütçe aşılınca iz kaldırılır. | QR-F3 ile aynı olay dizisi. |
| **QR-R2** | Güvenilirlik → hata toleransı | İz eşleştirmesi uzaklık eşiğiyle sınırlıdır. Eşik dışındaki tespit eski kimliği devralmaz. | Uzak tespitte yeni kimlik. |

**Kapsam dışı karakteristikler.** *Güvenlik* kapsam dışıdır: proje ağ erişimi, gizli bilgi veya kişisel veri işlemez. *Kullanılabilirlik* yalnızca QR-F5'teki hata mesajı ile temsil edilir. *Taşınabilirlik* için pilot, sabitlenmiş bağımlılıklarla Python 3.12'de doğrulanmıştır. Bu inceleme 9/9 sonucunu Python 3.13.18'de ve 31 Aralık 2026'da Python 3.12.3'te (aynı sabit sürümlerle) yeniden aldı; el ile mutant sonucu iki sürümde de 9/15. Diğer platformlar ölçülmemiştir.

## 3. Test gerekçeleri

Her satır şunu söyler: test hangi gereksinimi destekler, oracle nedir, test neyi kanıtlar ve neyi kanıtlamaz. Aynı gerekçe test dosyasında her testin docstring'inde de yer alır.

| Test | QR | Oracle | Neyi kanıtlar | Neyi kanıtlamaz |
| --- | --- | --- | --- | --- |
| `test_p1_001_frame_limit` | QR-F4 | Sabit sayı: 8 karelik kaynaktan 3 kare. | `LimitedSource` kaynağı keser. | `export()`'un kare sınırını uyguladığını. Test `LimitedSource`'u doğrudan çağırır (bkz. M14). |
| `test_p1_002_both_strategies_detect_three_objects` | QR-F1 | Bilinen sahne (ground truth). | Canny ve Sobel aynı karede üç nesneyi doğru türle bulur. | Konum doğruluğunu, gürültüye dayanıklılığı ve boyut filtresinin gerekliliğini (bkz. M13). |
| `test_p1_003_switch_preserves_tracks` | QR-F2, QR-M1 (kısmen) | Kimlik listesi her karede `[1, 2, 3]`. | Algoritma değişim çağrısından sonra iz kimlikleri korunur. | **Değişimin gerçekten gerçekleştiğini.** `change_algorithm` yok sayılsa da test geçer (M07). Strategy iddiası için tek başına yetersiz kanıttır. |
| `test_p2_001_flyweight_identity` | QR-P1 | Nesne kimliği (`is` / `is not`). | Aynı tür tek tanımlayıcıyı paylaşır, farklı türler paylaşmaz. | Bellek tasarrufunun büyüklüğünü. Ölçülmemiştir. |
| `test_p2_002_scene_stays_active` | QR-F2 | Her karede 3 aktif iz ve `[1, 2, 3]`. | Algoritma değişimi olmadan da kimlik sürekliliği. | `p1_003` ile büyük ölçüde örtüşür. Mutantlarda ek bir hata yakalamadı. Değişimsiz referans koşu olarak tutulur. |
| `test_p2_003_lost_recovered_removed` | QR-F3, QR-R1 | El ile yazılmış olay dizisi. | Yaşam döngüsü ve tek karelik kayıp toleransı. | Kaldırılan izin bellekten silindiğini (`active()` yalnızca görünür izleri döndürür, M11). Birden çok nesnede belirsiz eşleşmeyi. |
| `test_p3_001_event_fields_and_immutability` | QR-C2, QR-F2 | Olay türleri, kare kümesi, alan değerleri, `FrozenInstanceError`. | Olay sözleşmesi ve değiştirilemezlik. | Olay sırasının aboneler arasında tutarlılığını. |
| `test_p3_002_unsubscribe_stops_delivery` | QR-M2 | Kaldırma öncesi 3, sonrası hâlâ 3 olay. | Facade üzerinden abonelik iptali teslimatı durdurur. Atölyenin **gereksinim → karar → kanıt** örneğidir. | Aynı aboneliğin iki kez eklenmesini engelleyen kuralı (M09). Son satırdaki `ValueError` beklentisi bir tasarım kararıdır, gereksinim olarak yazılmamıştır (bkz. Bölüm 5). |
| `test_p3_003_mp4_decodes_and_jsonl_has_valid_fields` | QR-C1, QR-F4 (kısmen) | OpenCV ile geri okuma, 12 kare, 36 kayıt, alan tipleri. | Uçtan uca dışa aktarımın okunabilir ve şemaya uygun olduğunu (Canny). | Sobel ile dışa aktarımı. `frames ≠ 12` için kare sınırını (M14). Sıfır kare davranışını (QR-F5). |

**Gereksinimden teste kapsam.** 14 QR'den 8'i en az bir testle tam desteklenir (QR-F1, F2, F3, C1, C2, M2, P1, R1). 3'ü kısmen desteklenir: QR-F4 (yalnızca 12 kare), QR-M1 (değişimin gerçekleştiği doğrulanmıyor) ve QR-M3 (deterministik sentetik girdi var, tekrar koşusu CI'da ölçülmüyor; bu incelemede takım 5 kez art arda 9/9 geçti). QR-P2 ve QR-R2 için test yoktur. QR-F5 bilinçli olarak açık bırakılmış öğrenci görevidir.

## 4. Testlerin kendisinin kanıtı: el ile mutasyon analizi

Kılavuz Bölüm 2'ye göre yeşil test tek başına yeterli değildir: testin hatayı yakalayabildiği de gösterilmelidir. Aşağıdaki 15 mutant, gerçekçi hataları tek tek koda yerleştirir ve test takımını çalıştırır. Betik: [`video-tracking/quality/hand_mutants.py`](video-tracking/quality/hand_mutants.py).

```bash
cd labs/video-tracking
python quality/hand_mutants.py
```

| Mutant | Yerleştirilen hata | Sonuç | Yakalayan testler |
| --- | --- | --- | --- |
| M01 | Eşleştirme uzaklık eşiği kaldırıldı | **Hayatta kaldı** | — |
| M02 | Eşik sıfıra indi (hiç eşleşme yok) | Yakalandı | p1_003, p2_002, p3_001, p3_003 |
| M03 | `max_missed` sınırında off-by-one | Yakalandı | p2_003 |
| M04 | `recovered` yerine `moved` raporlandı | Yakalandı | p2_003 |
| M05 | Facade `unsubscribe` hiçbir şey yapmıyor | Yakalandı | p3_002 |
| M06 | Flyweight önbelleği kapalı | Yakalandı | p2_001 |
| M07 | `change_algorithm` yok sayılıyor | **Hayatta kaldı** | — |
| M08 | Sobel stratejisi bozuk | Yakalandı | p1_002, p1_003 |
| M09 | Aynı abone iki kez eklenebiliyor | **Hayatta kaldı** | — |
| M10 | `lost` olayı yayınlanmıyor | Yakalandı | p2_003 |
| M11 | Kaldırılan iz sahnede kalıyor | **Hayatta kaldı** | — |
| M12 | İz kimliği artırılmıyor | Yakalandı | p1_003, p2_002, p3_001, p3_003 |
| M13 | Boyut filtresi (8×8) kaldırıldı | **Hayatta kaldı** | — |
| M14 | Dışa aktarım kare sınırını yok sayıyor | **Hayatta kaldı** | — |
| M15 | Kimlikler 0'dan başlıyor | Yakalandı | p1_003, p2_002, p2_003, p3_001, p3_003 |

**Sonuç: 15 mutanttan 9'u yakalandı (%60), 6'sı hayatta kaldı.** Commit `0c9c4ea` üzerinde, `requirements.txt` sürümleri ve Python 3.13.18 ile ölçülmüştür. Bu oran el ile seçilmiş mutantlara aittir. Genel bir mutation skoru değildir ve kılavuzdaki eşiklerle (örn. %85) karşılaştırılmamalıdır. Değeri, hangi iddianın kanıtsız kaldığını göstermesidir.

## 5. Açık bulgular ve insan kararı bekleyen konular

Bu inceleme mevcut testlerin hiçbir beklentisini değiştirmedi ve yeni test eklemedi. Kılavuza göre kabul testleri spec'ten ve insan tarafından yazılır. Aşağıdaki öneriler bu yüzden karar için listelenmiştir.

1. **Strategy kanıtı iddiayla eşleşmiyor (M07).** Atölye tablosu `p1_003`'ü Strategy kanıtı olarak gösteriyordu. Test yalnızca kimliklerin korunduğunu gösterir. *Öneri:* değişimden sonra dedektörün kenar fonksiyonunun `sobel` olduğunu doğrulayan bir assert veya iki stratejinin farklı ara çıktı ürettiği bir kare. Bu değişiklikte atölye tablosunun metni testin gerçekten kanıtladığı şeye göre düzeltildi.
2. **Eşleştirme eşiği test edilmiyor (M01, QR-R2).** Sentetik sahnede nesneler 1 piksel/kare hareket ettiği için eşik hiç devreye girmez. *Öneri:* eşiğin dışına sıçrayan bir tespitin yeni kimlik aldığı test. Bu, TRACK-001'deki T05/T06 senaryolarının da ön koşuludur.
3. **Durum temizliği test edilmiyor (M11, QR-P2).** *Öneri:* `p2_003` sonrası `tracker.scene.tracks == {}` kontrolü (TRACK-001 T10 ile uyumlu).
4. **Dışa aktarım kare sınırı yalnızca 12 kare için gözleniyor (M14).** *Öneri:* `export(..., frames=5, ...)` ile 5 kare ve 15 olay. Bu test sıfır kare görevini (QR-F5) çözmez, onunla çakışmaz.
5. **Abone tekilliği (M09) ve boyut filtresi (M13).** Bunlar kodda bulunan ama gereksinim olarak yazılmamış davranışlardır. *Karar:* gereksinime dönüştürülüp test mi edilecek, yoksa kaldırılacak mı?
6. **`p3_002` içindeki `ValueError` beklentisi.** İkinci `unsubscribe` çağrısının hata vermesi `list.remove` davranışından gelir. *Karar:* bu bir sözleşme mi (testte kalır) yoksa uygulama ayrıntısı mı (testten çıkarılır)? Değiştirilirse kilitli testlere dokunulduğu için insan onayı gerekir.
7. **`p2_002` ile `p1_003` örtüşmesi.** Mutantlarda `p2_002` ek bir hata yakalamadı. Değişimsiz referans koşu olarak tutulması önerilir. Silme kararı insana aittir.

## 6. Kapsam ölçüleri ayrı raporlanır

Taslaktaki ilkeye göre üç ölçü birbirinin yerine geçmez:

| Ölçü | Bu projedeki değer | Not |
| --- | --- | --- |
| Gereksinim kapsamı | 8 tam, 3 kısmi, 2 yok, 1 açık görev (14 QR) | Bölüm 3 |
| Kod kapsamı | Dal kapsamıyla %93: `src/tracking.py` %98, `demo.py` %72 (MP4 yazıcısının açılamama yolu ve komut satırı girişi testlerde çalışmıyor). `coverage` 7.18.1, Python 3.12.3, 31 Aralık 2026 | `src/tracking.py` %98 kapsandığı hâlde 15 mutanttan 6'sı hayatta kalıyor: kapsama yüzdesi tek başına kanıt değildir (atölye, Bölüm 3) |
| Güvence kanıtı kapsamı | 9/15 el ile mutant yakalandı | Bölüm 4. Hangi iddianın kanıtsız kaldığını gösterir |

## 7. AI-Native Test Mühendisliği v2.1 kabul kriterleriyle eşleme (Lab Kuralları v2)

[Lab Kuralları v2](../docs/decisions/lab-rules-v2.md) DEC-01'e göre AC01–AC09 **kritiktir** (bağlı oldukları R1, R2, R3 riskleri v2.1 §13.3'te Yüksek öncelikli): bu testleri öğrenci yazar, agent yalnızca önerir. AC10 (export, R4 Orta) ve sıfır kare görevi kritik değildir; agent yazabilir. AC tanımları v2.1 §14'ten alınmıştır.

| v2.1 AC / risk | Kontrol ettiği | İlgili QR | Açık bulguya etkisi |
| --- | --- | --- | --- |
| AC01 / R2 | `max_missed=1`, bir boş kare: `lost`, sonra aynı ID ile `recovered` | QR-F3, QR-R1 | Yok (`p2_003` ile örtüşür) |
| AC02 / R2 | İki boş kare: `lost`, `removed`; geri gelen nesne yeni ID alır | QR-P2, QR-R1 | Bulgu 3'ü kapatır (M11'i yakalar) |
| AC03 / R2 | `max_missed=3`, tam üç kayıp kare: aynı ID, `lost` bir kez | QR-F3, QR-R1 | Yok |
| AC04 / R2 | Tam 25 piksel yer değiştirme: aynı ID, `moved` | QR-R2 | Bulgu 2'nin sınır değeri |
| AC05 / R2 | 26 piksel yer değiştirme: yeni ID, eski iz `lost` | QR-R2 | Bulgu 2'yi kapatır (M01'i yakalar) |
| AC06 / R1 | Aynı koordinatta farklı meyve: yeni ID | QR-F2 | Yok |
| AC07 / R1 | Eşit uzaklıkta aynı sınıftan iki aday: mevcut kod düşük ID'yi seçer | QR-F2 | `p2_003`'te kanıtlanmayan belirsiz eşleştirme durumunu gözlemler; belirsizlik sinyali yeni bir sözleşme gerektirir |
| AC08 / R3 | Tamamen siyah kare, iki strateji: tespit yok | QR-F1 | Yok |
| AC09 / R1 | Kare 3'te Canny → Sobel: kare 0–5'te ID 1, 2, 3 doğru nesnelerde | QR-F2, QR-M1 (kısmen) | **Bulgu 1'i kapatmaz.** Geçişin gerçekten uygulandığını değil, ID'lerin korunduğunu kontrol eder (M07 yine hayatta kalır) |
| AC10 / R4 | 12 kare export: 12 kare, 36 olay, kare 0 `created`, 1–11 `moved` | QR-C1, QR-F4 | Kısmen (yalnızca 12 kare; M14 için `frames ≠ 12` gerekir) |

**Lab içi ölçüm (karar kaydı §4):** v2.1 §16'daki 7 aday test (AC01–AC06, AC08) geçici bir kopyada çalıştırıldı: 16/16 test geçti ve el ile mutant seti **9/15'ten 11/15'e** çıktı (AC05 → M01, AC02 → M11). Kalanlar M07, M09, M13, M14. Aday testler bu depoya **eklenmedi**: kritik oldukları için öğrenci yazar. Bölüm 4'teki 9/15 sonucu depodaki durumu gösterir.
