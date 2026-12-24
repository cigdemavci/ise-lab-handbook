# ISE Lab Handbook — Kalite modeli

- **Belge sürümü:** 1.0
- **Durum:** Taslak; proje bağlamında kabul ve doğrulama gerekir.
- **Tarih:** 2026-12-24
- **İncelenen temel:** `cigdemavci/ise-lab-handbook`, `main`, commit `140890d9ebab7f40db5ad14fd5e0d9362b1f06a4`.
- **Güncel ölçüm durumu:** `NOT_EVALUATED`. Bu değişiklik belge/model çalışmasıdır; test veya benchmark koşusu üretmez.

## Kapsam ve olgunluk

Kalite nesnesi öğrenci rehberi, rubrik, alıştırma talimatları ve video-tracking örnek yazılımıdır. Öğrencilerin yetenek veya başarı sonuçları bu belgeyle ölçülmüş sayılmaz.

Ders/laboratuvar belgeleri ve video-tracking referans kodu/testleri vardır. Pedagojik etkililik için gerçekleşmiş pilot sonucu burada üretilmemiştir. Açık PR #1'deki pilot-protokol taslağı ayrı çalışmadır.

Bu model [ISO/IEC 25010:2023 ürün kalite modeli](https://www.iso.org/standard/78176.html) boyutlarından esinlenen bir uyarlamadır. [ISO/IEC 25023:2016 ölçüm bağlamı](https://www.iso.org/standard/35747.html) doğrultusunda ölçüm yükü, birim, kapsam ve bağlamsal hedef birlikte kaydedilir. Bu atıflar standart uygunluğu veya sertifikasyon beyanı değildir. Araştırma/doküman kalitesi ve yazılım ürün kalitesi kendi kapsamlarında değerlendirilir; süreç capability/SPICE seviyesi bu tablolardan hesaplanmaz.

## Kaynak temeli ve eşik yetkisi

P1-001…P3-003 adları mevcut test tanımlayıcılarıdır; bağımsız onaylı gereksinim kümesi diye yorumlanmaz. Rubrik ve Lab 4'ün sayısal öğretim koşulları aynen korunur. Bekleyen pilot PR eşikleri ana dalın onaylanmış ölçümleri olarak alınmaz. BREQ bağlantıları güncel backlog'un taslak/onaysız kayıtlarıdır; kaynak işlerin kapsamını veya cevap anahtarı yayın kararını tamamlanmış yapmaz.

| Kaynak | Sabit revizyonlu belge/kod | Kullanım |
|---|---|---|
| S1 | [README.md](https://github.com/cigdemavci/ise-lab-handbook/blob/140890d9ebab7f40db5ad14fd5e0d9362b1f06a4/README.md) | Öğrenci giriş akışı ve kaynak dizini |
| S2 | [rubric/competency-rubric-tr.md](https://github.com/cigdemavci/ise-lab-handbook/blob/140890d9ebab7f40db5ad14fd5e0d9362b1f06a4/rubric/competency-rubric-tr.md) | 6 boyut/100 puan, 5 dakikalık savunma, en az 3/4 açıklama koşulu |
| S3 | [labs/video-tracking-workshop.md](https://github.com/cigdemavci/ise-lab-handbook/blob/140890d9ebab7f40db5ad14fd5e0d9362b1f06a4/labs/video-tracking-workshop.md) | Video çalışma ve gereksinim→karar→kanıt pratiği |
| S4 | [labs/video-tracking/tests/test_tracking.py](https://github.com/cigdemavci/ise-lab-handbook/blob/140890d9ebab7f40db5ad14fd5e0d9362b1f06a4/labs/video-tracking/tests/test_tracking.py) | P1/P2/P3 adlandırmalı referans testleri |
| S5 | [labs/lab-04-pass-k-eval.md](https://github.com/cigdemavci/ise-lab-handbook/blob/140890d9ebab7f40db5ad14fd5e0d9362b1f06a4/labs/lab-04-pass-k-eval.md) | 10 görev, en az 3 sınır/negatif, k=5 |
| S6 | [docs/ai-native/w16-quality-gates.md](https://github.com/cigdemavci/ise-lab-handbook/blob/140890d9ebab7f40db5ad14fd5e0d9362b1f06a4/docs/ai-native/w16-quality-gates.md) | Kalite kapıları öğretim içeriği |
| S7 | [PRODUCT_BACKLOG.md](https://github.com/cigdemavci/ise-lab-handbook/blob/140890d9ebab7f40db5ad14fd5e0d9362b1f06a4/PRODUCT_BACKLOG.md) | İlgili BREQ-I010/I011/P001/P002/P003 taslak bağları |

`existing` kaynağın mevcut koşulunu ifade eder; kaynağın taslak/onay durumunu değiştirmez. `proposed` bu modelde önerilen ölçülebilir koşuldur. `calibration-required` sayı atanmadan önce görev, ortam, varyans ve karar maliyetinin belirlenmesini gerektirir. Mevcut kaynak eşiği bu belgeyle gevşetilmez. Sıfır ihlal/%100 gibi hedefler yalnız tabloda tanımlanan sonlu yükte yorumlanır.

## QA — Kalite özellikleri

Kritiklik, özelliğin bu ürün/araştırma bağlamındaki önemidir; iş önceliği veya süreç yetenek puanı değildir.

| QA kimliği | Özellik | İlgili kalite boyutu | Kritiklik | Gerekçe |
|---|---|---|---|---|
| QA-LAB-01 | Öğrenme akışının bütünlüğü | İşlevsel uygunluk | Yüksek | Amaç, ön koşul, adım ve teslim kanıtı öğrencinin uygulayabileceği kadar açık olmalıdır. |
| QA-LAB-02 | Teknik doğruluk ve kanıt izlenebilirliği | Güvenilirlik | Yüksek | Komut ve örnekler güncel kaynakla bağ kurmalıdır. |
| QA-LAB-03 | Örnek yazılımın davranışı | İşlevsel uygunluk; uyumluluk | Yüksek | Takip durumları ve olaylar talimatlarla aynı sözleşmeyi izlemelidir. |
| QA-LAB-04 | Değerlendirme tutarlılığı | Güvenilirlik | Yüksek | Rubrik ağırlıkları ve sözlü savunma kuralı açıklamasız değişmemelidir. |
| QA-LAB-05 | Anlaşılır ve erişilebilir sunum | Etkileşim yeteneği | Yüksek | Yeni öğrenci hedefi, sınırı ve kanıtı karıştırmadan görevi bulabilmelidir. |
| QA-LAB-06 | Sürüm ve dil bakımı | Bakım yapılabilirlik; esneklik | Orta | Türkçe/İngilizce ve şablon bağımlılığı farkları görünür olmalıdır. |
| QA-LAB-07 | Öğrenci kanıtının gizliliği ve ölçüm dürüstlüğü | Güvenlik; araştırma kanıt kalitesi | Yüksek | Örnekler gerçek öğrenci verisi gerektirmemeli; tek koşu geniş başarı iddiası olmamalıdır. |

## QC — Kalite kısıtları ve ölçüm sözleşmesi

| QC kimliği | QA bağı | Kaynak gereksinim/ölçüt/iş | Metrik, birim ve yük | Hedef ve köken |
|---|---|---|---|---|
| QC-LAB-01 | QA-LAB-01 | S1/S3/S5/S6 öğretim akışı; S7 BREQ-I011, BREQ-P003 (taslak) | Yeni/değişen lab metninde amaç, ön koşul/ortam, uygulanabilir adım, beklenen çıktı ve teslim kanıtı eksikliği; birim: eksik alan/lab. | 0 açıklamasız eksik alan; proposed. |
| QC-LAB-02 | QA-LAB-02 | S3 gereksinim→karar→kanıt örneği; S7 BREQ-I011, BREQ-P002 (taslak) | Talimat, gözlenen kaynak/test ve beklenen davranış arasında kopuk iz; birim: kopuk örnek. | 0 kopuk iz; proposed. Başarılı çalıştırma beyanına gerçek koşu kanıtı gerekir. |
| QC-LAB-03 | QA-LAB-03 | S4 P1/P2/P3 test tanımları | Kare sınırı, strategy geçişi, track durumları, immutable olay, unsubscribe ve JSONL/MP4 olumsuz senaryolarında sözleşme uyuşmazlığı; birim: test vakası. | 0 beklenen sözleşme uyuşmazlığı; existing test beklentisi, yeni test sonucu değildir. |
| QC-LAB-04 | QA-LAB-04 | S2 rubrik matrisi/savunma; S7 BREQ-P001 (taslak) | Rubrik toplamı puan ve savunma cevap sayısı; kapsam: ilgili değerlendirme formu. | 100 puan (15/20/20/15/15/15); 5 dakika, en az 3/4 soru açıklanamazsa revizyon. existing kaynak koşulları. |
| QC-LAB-05 | QA-LAB-05 | S1 başlangıç yolu; S3/S6; S7 BREQ-P001 (taslak) | Temsili öğrencinin hedef lab/teslim ölçütünü bulma süresi dakika, yanlış adım ve açıklama sorusu sayısı. | T_FIND_LAB ve okunabilirlik hedefi calibration-required; henüz pilot ölçüm yok. |
| QC-LAB-06 | QA-LAB-06 | S1 dil bağlantıları; S2; S5 | Değişen normatif talimatta dil/sürüm farkının açıklanmamış olması; birim: açıklamasız fark. | 0 açıklamasız normatif fark; proposed. Çeviri gerideyse kapsam/sürüm notu gerekir. |
| QC-LAB-07 | QA-LAB-07 | S2 kanıt kaynakları; S5 eval; S7 BREQ-I010 (taslak) | Paylaşılan örnekte izinsiz öğrenci kimliği/özel veri, kayıtsız cevap anahtarı erişim kararı veya koşu dayanağı olmayan sonuç beyanı; birim: bulgu. | 0 çözülmemiş bulgu; proposed. |
| QC-LAB-08 | QA-LAB-02 | S5 Lab 4 görev/teslim kriteri; S7 BREQ-P001 (taslak) | Proje eval setindeki görev ve sınır/negatif görev sayısı, görev başına tekrar; birim: görev/koşu. | 10 görev; en az 3 sınır/negatif; k=5; existing. pass@1, pass@5 ve pass^5 ayrı raporlanır. |

## Doğrulama ve kanıt durumu

`OBS` bir yöntem, test veya komutun kaynakta gözlendiğini belirtir; başarılı koşu anlamına gelmez. `PLANNED` henüz gerçekleşmemiş doğrulama işinin kararlı kimliğidir; var olan bir test dosyası gibi gösterilmez. Bir QC'de ikisi birlikteyse mevcut kanıt kapsamı ve kalan boşluk ayrı kaydedilir.

| QC | Doğrulama kaydı | Yöntem ve mevcut sınır | Sorumlu rol | Bu temelde sonuç |
|---|---|---|---|---|
| QC-LAB-01 | PLANNED-LAB-01 | Değişen laboratuvar için yeni öğrenci rolüyle metin incelemesi; çözümle öğrenciye bırakılan görev açık ayrılır. | Ders/lab sorumlusu | NOT_EVALUATED |
| QC-LAB-02 | PLANNED-LAB-02 | Komutların doğru çalışma dizini ve bağımlılıklarla temiz ortamda yürütülmesi; ortam/commit/stdout kayıtları. Bu doküman çalışmasında koşulmadı. | Lab bakım sorumlusu | NOT_EVALUATED |
| QC-LAB-03 | OBS-LAB-03 | S4 `test_p1_001_frame_limit`, `test_p2_003_lost_recovered_removed`, `test_p3_002_unsubscribe_stops_delivery`, `test_p3_003_mp4_decodes_and_jsonl_has_valid_fields` ve ilgili paket. | Doğrulama sorumlusu | NOT_EVALUATED |
| QC-LAB-04 | PLANNED-LAB-04 | Form tutarlılığı ve örnek kanıtlarla iki değerlendiricinin yorum farkını kaydetme; öğrenciye başarı atanmamıştır. | Ders/lab sorumlusu | NOT_EVALUATED |
| QC-LAB-05 | PLANNED-LAB-05 | Yeni kullanıcı görevleri, klavye ile gezinme ve anlaşılır bağlantı metni incelemesi; yardımcı araç kullanımını kaydetme. | Dokümantasyon sorumlusu | NOT_EVALUATED |
| QC-LAB-06 | PLANNED-LAB-06 | Türkçe asıl ile mevcut İngilizce karşılıkların etki listesini çıkarma; bağımlı şablon sürümünü kaydetme. | Dokümantasyon sorumlusu | NOT_EVALUATED |
| QC-LAB-07 | PLANNED-LAB-07 | Sentetik/anonim örnek incelemesi ve sonuç→koşu kaydı→source SHA bağlantısı; kişi puanları bu modelde tutulmaz. | Ders/lab sorumlusu | NOT_EVALUATED |
| QC-LAB-08 | PLANNED-LAB-08 | Gerçek proje eval seti, baseline/candidate raporu ve ADR; örnek oranlar gerçekleşmiş öğrenci sonucu sayılmaz. | Lab bakım sorumlusu | NOT_EVALUATED |

## Kalibrasyon ve sorumluluk

Kurulum süresi, anlaşılabilirlik ve değerlendirici uyumu için ilgili pilot protokolüyle tek ölçüm temeli korunur. Ders/lab sorumlusu görev kümesi, öğrenci deneyimi, yardım düzeyi ve anonim toplama yöntemini belirler; sayısal yeni kabul eşiği pilot/inceleme revizyonundan önce sonuçlara bakılarak seçilmez. Bu model pending pilot eşiklerini değiştirmez.

Tablolardaki roller sorumluluk önerisidir; kişi ataması veya yeni onay yetkisi oluşturmaz. Araştırma/ürün sorumlusu kapsam ve kabul kararını mevcut yetki düzeniyle yönetir; ilgili bakım sorumlusu değişiklik/etki kaydını, doğrulama sorumlusu ölçüm yöntemini ve kanıt yeterliliğini takip eder. Bağımsız değerlendirme gereken kaynak koşulları korunur. Sayısal eşik henüz yoksa ilgili sonuç `NOT_EVALUATED` ya da gerekçeli açık boşluk olarak kalır.

## Ödünleşimler

- Daha ayrıntılı talimat başlangıcı kolaylaştırırken öğrencinin muhakemesini gizleyebilir; sağlanan çözüm ile açık görev ayrılır.
- Teknik test başarısı ile öğrenme sonucu ayrı kanıttır; rubrik ve sözlü savunma koşulları yeşil CI'a indirgenmez.
- Öğrenci kanıtı değerlendirmeyi güçlendirir; kamuya açık örneklerin anonimliği ve izin kapsamı korunur.

## İzlenebilirlik, kabul ve temel güncelleme

Her uygulama/değişiklik kaydı şu zinciri taşır: **kaynak gereksinim veya taslak backlog ID → QA → QC → ilgili ADR/arayüz kararı → uygulama/değişiklik commit'i → test/ölçüm ve kanıt artefaktı → kararın bağlandığı revizyon**. ADR/arayüz kaydı uygulanmıyorsa gerekçesi belirtilir. Kaynakta ID yoksa sabit revizyonlu bölüm kullanılır; mevcut olmayan gereksinim uydurulmaz.

| Kanıt kaydında zorunlu bilgi | İçerik |
|---|---|
| Kapsam | QC, kaynak ID/bölüm, model sürümü, repo/commit, bileşen ve kullanım profili |
| Ölçüm | Metrik/birim, yük/örnek kümesi, N, seed, konfigürasyon, ortam/araç sürümü; gerekiyorsa dağılım/güven aralığı |
| Sonuç | Ham kanıt yolu/URI ve bütünlük özeti, gözlenen değer, threshold sürümü, `NOT_EVALUATED` / `MEASURED_PASS` / `MEASURED_FAIL`; uygulanmıyorsa gerekçe |
| Karar | Mevcut yetkili rolün kararı, kapsadığı kesin revizyon ve açık sınırlamalar; bu taslakta karar sahibi/onayı doldurulmamıştır |

Modelin belgelenmesi ile QC'nin karşılanması ayrı kayıtlardır. Bir uygulama kabulü, gerekli QC'lerin bağlamı ve aynı revizyonlu kanıtı değerlendirildiğinde mevcut proje sürecine göre verilir. Eksik kanıt veya kalibrasyon gerektiren hedef olumlu sonuç olarak işaretlenmez. Düşük riskli belge değişikliğinde anlamlı içerik, bağlantı ve ID kontrolü yeterli olabilir; çalıştırılabilir davranışın kabulünde ilgili birim/entegrasyon/regresyon veya deney kanıtı gerekir. Bu belge tek başına CI/operasyonel zorlama kurmaz.

Gereksinim, arayüz, bağımlılık, dataset/model/prompt, ölçüm aracı, görev yükü, donanım veya hedef değiştiğinde etkilenen QA/QC ve kanıtlar gözden geçirilir. Kaynak SHA değişince eski koşu otomatik güncel sayılmaz. Eşik değişikliği gerekçe, önceki/yeni değer, etki ve mevcut yetkiyle alınan karar revizyonuna bağlanır. QA/QC kimlikleri yeniden kullanılmaz; kaldırılan kayıt yerine geçen kimlikle tarihçede tutulur.

Bakım göstergeleri: QA→QC bağında boşluk sayısı, planlanmış/gözlenmiş/ölçülmüş QC sayısı, eski revizyona bağlı kanıt sayısı, kalibrasyon bekleyen parametreler ve kapanan doğrulama boşlukları. Başlangıç ölçümü olmadan tasarruf, üstünlük veya geçiş oranı raporlanmaz.
