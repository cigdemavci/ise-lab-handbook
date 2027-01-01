# Product Backlog — ise-lab-handbook

**Durum:** Gereksinim bağlantılı iş envanteri · **Tarih:** 1 Ocak 2027 (Europe/Istanbul)

**Kaynak baseline:** [c903235d58fb](https://github.com/cigdemavci/ise-lab-handbook/tree/c903235d58fbebfb4121f7f80fbb582f8c31ca0b) · **Kapanan işler:** [COMPLETED_WORK.md](COMPLETED_WORK.md)

GitHub issue/PR durumları 1 Ocak 2027 tarihli, bu düzeltme PR'ı açılmadan önceki API anlık görüntüsüdür: **9 açık issue, 10 açık PR (4 taslak, 6 inceleme), 0 kapalı issue, 1 birleştirilmiş PR (#14), 0 birleştirilmeden kapatılmış PR**. Issue ve PR koleksiyonları ayrı sorgulandı (limit 100; her koleksiyonda limitin altında sonuç). [Canlı issue listesi](https://github.com/cigdemavci/ise-lab-handbook/issues) · [Canlı PR listesi](https://github.com/cigdemavci/ise-lab-handbook/pulls). İlk 24 Aralık baseline'ı aşağıda korundu; yeni kayıtlar ayrı eklendi. Bu düzeltme PR'ı snapshot sonrasında açılır, canlı listeye dahildir. Bir issue ve onu gerçekleştiren PR farklı izleme nesneleridir; satır sayıları bağımsız ürün özelliği sayısı değildir.

Kaynak önceliği ve atamalar kaynak kayıttan alınır; belirtilmeyenler atanmış/onaylanmış sayılmaz. Plan önceliği, efor, Major/Minor, kritiklik ve sıra bu güncellemede mevcut kapsama dayanarak atanmış ilk planlama değerleridir. Açık PR'lar inceleme işidir; ürünün teslim edildiğini göstermez. Bu belgeler canlı GitHub durumunun yerine geçen onay kaydı değildir.

## Efor, öncelik ve kritiklik ölçeği

**Planlama güncellemesi:** 24 Aralık 2026. Aşağıdaki değerler mevcut iş/kabul kapsamından çıkarılan ilk mühendislik tahminleridir; ölçülmüş süre, gerçekleşmiş efor veya teslim tarihi taahhüdü değildir. Kullanıcının bu güncelleme talebi doğrultusunda planlama alanlarına atanmıştır; kaynak issue önceliği, atanan kişi, gereksinim onayı ve iş durumu ayrı tutulur.

| Alan | Ölçek / yorum |
| --- | --- |
| Kalan efor (kişi-gün) | 1 kişi-gün = 8 saat etkin çalışma. Aralık; analiz, uygulama veya belge üretimi, ilgili testler ve bir inceleme/düzeltme turunu kapsar. Onay bekleme, donanım kuyruğu ve gözetimsiz deney çalışma süresi hariçtir. Araştırma belirsizliğinde aralık geniş tutulur; ilk teknik inceleme/deney sonrası güncellenir. |
| Plan önceliği | P0: güvenli kullanım, gönderim veya mevcut teslimi engelleyen iş; P1: sonraki çalışma diliminde ele alınacak ana gereksinim veya bağımlılık; P2: planlı normal geliştirme/doğrulama; P3: mevcut teslimin dışında isteğe bağlı iyileştirme. |
| Major / Minor | Major: temel davranış, mimari, arayüz/veri sözleşmesi, deney tasarımı veya ana bilimsel iddiayı değiştiren/genişleten iş. Minor: bu sözleşme ve iddiaları değiştirmeyen yerel düzeltme, belge veya bakım işi. Bu alan sürüm numarası veya hata şiddeti değildir. Küçük eforlu bir iş Major olabilir. |
| Kritiklik | Kritik: güvenli kullanım, veri bütünlüğü veya ana bilimsel sonucun geçerliliği için engelleyici risk. Yüksek: ana işlevi, güvenilirliği veya kabul kanıtını önemli ölçüde etkiler. Orta: etkisi sınırlı, yönetilebilir bağımlılık ya da kalite riski. Düşük: ağırlıkla sunum, bakım veya kolaylık etkisi. |
| Sıra ve gerekçe | Proje içi önerilen ele alma sırası; bağımlılık, teslim değeri ve risk gerekçesiyle birlikte verilir. Önkoşul niteliğindeki P1/P2 iş, bağımlı P0 işin tamamlanmasından önce başlayabilir. |

Kaynak önceliği bulunan kayıtlarda bu değer korunur; **Plan önceliği** bu güncellemenin planlama kararıdır. Kritiklik ile öncelik birbirinin otomatik karşılığı değildir. Açık PR satırlarının eforu kalan inceleme/uyarlama işidir; ilişkili issue'nun toplam kapsamına dahildir ve proje toplamına ikinci kez eklenmemelidir. Tamamlanan kayıtların gerçekleşmiş eforu geriye dönük uydurulmaz; açık iş durumları bu tahmin güncellemesiyle değiştirilmez.

## Açık işler

| İş | Durum | Kaynak önceliği | Atanan | Gereksinim / kaynak ihtiyaç | Kabul veya sonraki kanıt | Kalan efor (kişi-gün) | Plan önceliği | Major / Minor | Kritiklik | Sıra ve gerekçe |
|---|---|---|---|---|---|---|---|---|---|---|
| [Issue #4 — SCM-BASELINE-001: Git yönetişim temel çizgisi onayı](https://github.com/cigdemavci/ise-lab-handbook/issues/4) | AÇIK | öncelik: P0 | @cigdemavci | [SCM-01–SCM-08 / önerilen yönetişim gereksinimleri](https://github.com/cigdemavci/ise-lab-handbook/blob/67ca5c84f29cdf478f5404a53c9bbdcec2e045ee/docs/git-governance-policy.md#L38) | Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. | 1–2 | P0 | Major | Kritik | 03 — SCM-01–08 politika kapsamı ve revision bazlı karar dosyasını incele; #6 ve PR #5 ortak politika incelemesi bu aralıktadır, teknik ruleset uygulaması #9 kapsamındadır. |
| [Issue #6 — [SCM Decision] Approve Laboratory Git Governance & SCM Baseline (SCM-01..SCM-08)](https://github.com/cigdemavci/ise-lab-handbook/issues/6) | AÇIK | öncelik: P0 | @cigdemavci | [SCM-01–SCM-08 / önerilen yönetişim gereksinimleri](https://github.com/cigdemavci/ise-lab-handbook/blob/67ca5c84f29cdf478f5404a53c9bbdcec2e045ee/docs/git-governance-policy.md#L38) | Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. | 0.25–0.5 | P0 | Minor | Kritik | 06 — #7/#9 teknik kanıtından sonra merkezi SCM kararını #4 ile uzlaştır; aynı politika/onay incelemesi #4 içinde sayılır, ayrı teslim veya mükerrer onay eforu oluşturmaz. |
| [Issue #7 — Aksiyon 1.1–1.2: Ajan için ayrı GitHub hesabı açmak](https://github.com/cigdemavci/ise-lab-handbook/issues/7) | AÇIK | öncelik: P0 | @cigdemavci | [SCM-01–SCM-08 / önerilen yönetişim gereksinimleri](https://github.com/cigdemavci/ise-lab-handbook/blob/67ca5c84f29cdf478f5404a53c9bbdcec2e045ee/docs/git-governance-policy.md#L70) | Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. | 0.5–1 | P0 | Major | Yüksek | 04 — Ayrı ajan kimliği, dar depo yetkisi ve örnek PR yazarı doğrulaması güvenilir onay akışını açar; sağlayıcı engeli/davet bekleme süresi efora dahil değildir. |
| [Issue #8 — [Action] Lab Status Wiki (2026-12-13) dağıtımı, Faculty Pro Ruleset doğrulaması ve Drive/rclone hijyeni](https://github.com/cigdemavci/ise-lab-handbook/issues/8) | AÇIK | öncelik: P1 | @cigdemavci | [BREQ-I008 (taslak)](PRODUCT_BACKLOG.md#breq-i008) | Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. | 1–2 | P1 | Minor | Orta | 12 — Wiki dağıtım kararı ve Drive/rclone hijyeninin kalan kapsam/kanıt koordinasyonu; #4/#6 politika incelemesi ve #9 ruleset teknik doğrulaması yeniden sayılmaz. |
| [Issue #9 — RM-A02 — Main ruleset ve ikinci insan inceleyici](https://github.com/cigdemavci/ise-lab-handbook/issues/9) | AÇIK | öncelik: P0 | @cigdemavci | [SCM-01–SCM-08 / önerilen yönetişim gereksinimleri](https://github.com/cigdemavci/ise-lab-handbook/blob/67ca5c84f29cdf478f5404a53c9bbdcec2e045ee/docs/git-governance-policy.md#L70) | Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. | 1–2 | P0 | Major | Kritik | 05 — #7 kimliği sonrası gerçek hesapta main korumaları, ikinci insan inceleyici ve negatif push/self-approval kanıtını doğrula; politika kararı #4/#6 ile ayrı tutulur. |
| [Issue #10 — Aksiyon 2.5 kararı: asistan rehberindeki cevap anahtarları herkese açık depoda kalsın mı?](https://github.com/cigdemavci/ise-lab-handbook/issues/10) | AÇIK | öncelik: P1 | @cigdemavci | [BREQ-I010 (taslak)](PRODUCT_BACKLOG.md#breq-i010) | Karar bu issue'da yazılı ve PR 1 karara uygun hale gelmiş. | 0.25–0.75 | P0 | Minor | Yüksek | 08 — PR #1 yayımlanmadan cevap anahtarlarının erişim/yayın yeri kararı ve buna bağlı sınırlı düzeltme hazırlanır; kullanıcı kararı verildiği varsayılmaz. |
| [Issue #11 — Aksiyon 4.8 / RM-A14: Öğrenciler için Git yönetişimi lab'ı](https://github.com/cigdemavci/ise-lab-handbook/issues/11) | AÇIK | öncelik: P2 | Atanmamış | [BREQ-I011 (taslak)](PRODUCT_BACKLOG.md#breq-i011) | Lab belgesi main'de; alıştırma temiz bir depoda baştan sona bir kez çalıştırıldı. | 2–4 | P2 | Major | Orta | 13 — PR #5 sonrası öğrenci alıştırması, yanlış PR örnekleri ve rubrik hazırlanıp temiz depoda bir uçtan uca prova yapılır. |
| [Issue #12 — Proje planı: ise-lab-handbook (Aralık 2026 → )](https://github.com/cigdemavci/ise-lab-handbook/issues/12) | AÇIK | Belirtilmemiş | @cigdemavci | [BREQ-I012 (taslak)](PRODUCT_BACKLOG.md#breq-i012) | Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. | 0.5–1.5 | P1 | Minor | Orta | 01 — Yalnız aşama/bağımlılık ve açık PR kapanış planı koordinasyonu; listedeki alt işlerin eforunu içeren bir üst toplam değildir. |
| [PR #1 — TA guide with answer keys, pilot kit, Lab 4 stochastic warm-up](https://github.com/cigdemavci/ise-lab-handbook/pull/1) | AÇIK PR / inceleme | öncelik: P1 | Atanmamış | [BREQ-P001 (taslak)](PRODUCT_BACKLOG.md#breq-p001) | Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. | 1–2.5 | P1 | Major | Yüksek | 09 — #10 yayın kararından sonra TA rehberi, pilot kiti ve stokastik alıştırmanın kalan pedagojik/teknik incelemesi; #10 erişim kararı/redaksiyonu bu aralıkta yeniden sayılmaz. |
| [PR #2 — Faz 0: W kaynakça düzeltmeleri ve Lab-01 okuma bölümü](https://github.com/cigdemavci/ise-lab-handbook/pull/2) | AÇIK PR / inceleme | öncelik: P1 | Atanmamış | [BREQ-P002 (taslak)](PRODUCT_BACKLOG.md#breq-p002) | Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. | 0.5–1 | P1 | Minor | Orta | 10 — Kaynak proje planındaki PR #1 → #2 sırasıyla kaynakça doğruluğu, Lab-01 okuma bağı ve bağlantı düzeltmelerini incele. |
| [PR #3 — Faz 1: W şablonu ve W11–W18 yeniden yazımı](https://github.com/cigdemavci/ise-lab-handbook/pull/3) | TASLAK PR | öncelik: P1 | Atanmamış | [BREQ-P003 (taslak)](PRODUCT_BACKLOG.md#breq-p003) | Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. | 1.5–3 | P1 | Major | Orta | 11 — PR #2 sonrasında W şablonu ve W11–W18 taslağını öğrenme/kabul amaçları ve haftalar arası tutarlılık bakımından incele; sekiz bölüm baştan yazılmaz. |
| [PR #5 — Git yönetişim politikası (SCM temel çizgisi, TR/EN)](https://github.com/cigdemavci/ise-lab-handbook/pull/5) | TASLAK PR | öncelik: P0 | @cigdemavci | [SCM-01–SCM-08 / önerilen yönetişim gereksinimleri](https://github.com/cigdemavci/ise-lab-handbook/blob/67ca5c84f29cdf478f5404a53c9bbdcec2e045ee/docs/git-governance-policy.md#L38) | Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. | 0.5–1 | P0 | Major | Kritik | 07 — #4/#6 karar ve #9 teknik kanıtıyla TR/EN politika metninin kalan incelemesi tamamlanır; ortak efor #4 kapsamındadır. |
| [PR #13 — docs: project-specific process tailoring](https://github.com/cigdemavci/ise-lab-handbook/pull/13) | TASLAK PR | Belirtilmemiş | Atanmamış | [BREQ-P013 (taslak)](PRODUCT_BACKLOG.md#breq-p013) | Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. | 0.5–1 | P1 | Minor | Orta | 02 — El kitabı ve eğitim materyali kapsamına uygun süreç seçimleri, koşullu kapılar ve kanıt eksikleri belge üzerinde karşılaştırılır. |
| [PR #15 — docs: tailor applicable standards and regulations](https://github.com/cigdemavci/ise-lab-handbook/pull/15) | AÇIK PR / inceleme | Belirtilmemiş | Atanmamış | [BREQ-P015 (taslak)](PRODUCT_BACKLOG.md#breq-p015) | PI/PA kapsamı ve yükümlülükleri incelemeli; belge otomatik uygunluk kanıtı değildir. | Tahmin bekliyor | Belirlenmedi | Belirlenmedi | Belirlenmedi | Önce kapsam/bağımlılık incelemesi; mevcut plan sırası korunur. |
| [PR #16 — docs: task board and project execution plan](https://github.com/cigdemavci/ise-lab-handbook/pull/16) | AÇIK PR / inceleme | Belirtilmemiş | Atanmamış | [BREQ-P016 (taslak)](PRODUCT_BACKLOG.md#breq-p016) | Issue/PR, gereksinim ve durum bağlantıları incelenmeli; #12 ile kapsam örtüşmesi kontrol edilmeli. | Tahmin bekliyor | Belirlenmedi | Belirlenmedi | Belirlenmedi | Önce kapsam/bağımlılık incelemesi; mevcut plan sırası korunur. |
| [PR #17 — docs: proje kalite modeli, özellikleri ve kısıtları](https://github.com/cigdemavci/ise-lab-handbook/pull/17) | AÇIK PR / inceleme | Belirtilmemiş | Atanmamış | [BREQ-P017 (taslak)](PRODUCT_BACKLOG.md#breq-p017) | QA/QC bağlantıları ve kanıt kapsamı incelenmeli; ölçülmemiş QC'ler açık kalmalı. | Tahmin bekliyor | Belirlenmedi | Belirlenmedi | Belirlenmedi | Önce kapsam/bağımlılık incelemesi; mevcut plan sırası korunur. |
| [PR #18 — Lab Kuralları v2: karar kaydı, kalite modeli ve tutarlılık düzeltmeleri](https://github.com/cigdemavci/ise-lab-handbook/pull/18) | AÇIK PR / inceleme | Belirtilmemiş | Atanmamış | [BREQ-P018 (taslak)](PRODUCT_BACKLOG.md#breq-p018) | Bekleyen insan kararları ve bağımsız D4 incelemesi gerekir; TC-005 ile çakışan onboarding değişiklikleri uzlaştırılmalı. | Tahmin bekliyor | Belirlenmedi | Belirlenmedi | Belirlenmedi | Önce kapsam/bağımlılık incelemesi; mevcut plan sırası korunur. |
| [PR #19 — test(video-tracking): add candidate AI-native tests AC01–AC10](https://github.com/cigdemavci/ise-lab-handbook/pull/19) | TASLAK PR | Belirtilmemiş | Atanmamış | [BREQ-P019 (taslak)](PRODUCT_BACKLOG.md#breq-p019) | Aday gereksinimler ve test yazarlığı bağımsız değerlendirilerek kabul edilmeli; bildirilen testler kaynak PR kanıtıdır. | Tahmin bekliyor | Belirlenmedi | Belirlenmedi | Belirlenmedi | Önce kapsam/bağımlılık incelemesi; mevcut plan sırası korunur. |
| [Issue #20 — [TC][AF] Align onboarding CI activation and revision-aware smoke-test expectations](https://github.com/cigdemavci/ise-lab-handbook/issues/20) | AÇIK | Belirtilmemiş | Atanmamış | [BREQ-I020 (taslak)](PRODUCT_BACKLOG.md#breq-i020) | Aynı revision, TR/EN tutarlılığı, geçici proje smoke test ve gerçek test sayısı/sonuç kanıtı. | Tahmin bekliyor | Belirlenmedi | Belirlenmedi | Belirlenmedi | Önce kapsam/bağımlılık incelemesi; mevcut plan sırası korunur. |

## Efor sayımı ve bağımlılık notları

Sıra sütunu proje içi önerilen ele alma sırasıdır; mevcut iş tablosunun kaynak sırası korunmuştur. Hazırlık işleri paralel ilerleyebilir; bağlı işlerin kabulü önkoşulları sağlanmadan tamamlanmış sayılmaz.

- Issue #12 yalnız koordinasyondur. Issue #4 ve #6 aynı SCM temel çizgisi kararını farklı kayıtlarda izler; #6 ve PR #5 ortak politika incelemesi #4 eforunda sayılır. Issue #9 ayrı teknik doğrulama işidir.
- PR #1 eforu kalan rehber/pilot incelemesidir. Issue #10 yalnız yayın/erişim kararını ve buna bağlı redaksiyonu kapsar; aynı redaksiyon PR #1 eforuna tekrar dahil edilmez.
- Kaynak proje planının PR #5 → #1 → #2 → #3 sırası ve PR #1 öncesi cevap anahtarı kararı korunmuştur. Başka repo güvence incelemeleri el kitabı eforuna ikinci kez eklenmez.

Kapsam örtüşmeleri ve dış proje bağımlılıkları nedeniyle satırlar körlemesine toplanarak tek bir portföy teslim süresi çıkarılmaz.

## Değişiklik kaydı

| Tarih | Değişiklik | Dayanak / sınır |
| --- | --- | --- |
| 24 Aralık 2026 | 13 açık işe kalan efor aralığı, plan önceliği, Major/Minor, kritiklik ve gerekçeli sıra eklendi; Öncelik sütunu Kaynak önceliği olarak adlandırıldı. | Kullanıcının planlama güncellemesi talebi ve mevcut iş/kabul kapsamı. Kaynak kimlik, durum, atama, bağlantı ve gereksinim/kabul metinleri korundu; gereksinim veya merge onayı verilmedi. |
| 1 Ocak 2027 | TC-006: API envanteriyle uzlaştırıldı; #15–19 ve #20 eklendi, #14 merge kaydı COMPLETED_WORK'a işlendi. | Yeni kayıtların efor/plan önceliği tahmini yapılmadı. Snapshot öncesi 9 issue + 10 PR; kaynak kayıtlar canlıdır. |

## Kaynak ve güncelleme kuralı

- İşlerin kanonik durumu GitHub issue/PR kayıtlarıdır. Her haftalık durum raporunda issue ve PR koleksiyonlarını ayrı sorgulayarak tarihli snapshot yenile; kapanmış PR için merged_at/merge SHA doğrula, kaynak sayıları ve satır kimliklerini karşılaştır. Yeni PR açıldıktan sonra snapshot'ın canlı durumdan ayrılabileceğini belirt. Planlanan, incelemede, merged, tested ve accepted farklı kanıt durumlarıdır; test ve kabul bilinmiyorsa açıkça belirtilir. Yeni iş, durum değişikliği veya merge sonrasında ilgili satır ve gereksinim bağlantısı aynı dokümantasyon değişikliğinde güncellenmelidir.
- Kapanış kaydına issue sonucu, birleşen PR/commit, tarih ve kabul/kanıt bağlantısı birlikte yazılır. `not_planned`, duplicate veya birleştirilmeden kapatma, tamamlanmış ürün teslimi olarak sayılmaz.
- Kod veya eski test çıktısının bulunması tek başına gereksinim kabulü sayılmaz. Bu görevde üretim kodu/test değişikliği veya yeni test çalıştırması yapılmadı.
- [Proje kapsamı / README.md](https://github.com/cigdemavci/ise-lab-handbook/blob/c903235d58fbebfb4121f7f80fbb582f8c31ca0b/README.md)

## Taslak gereksinim eşleme kaydı

Aşağıdaki `BREQ-*` kimlikleri bu belge için oluşturulan **izleme adaylarıdır**; mevcut veya insan tarafından onaylanmış SRS kimliği değildir. Her aday kaynak işin ifade ettiği ihtiyacı gösterir. İlgili ölçülebilir SRS/kabul kriteri onaylandığında bu bağlantı onunla değiştirilmelidir. Bir adayın kapalı PR ile ilişkisi gereksinimin kabul edildiği anlamına gelmez.

### BREQ-I012

- **İhtiyaç:** Git yönetişimi, ajan kimliği, onay düzeni ve eğitim materyali işleri kaynak aşamalar ve kapanış kanıtlarıyla izlenmelidir.
- **Kaynak:** [Issue #12](https://github.com/cigdemavci/ise-lab-handbook/issues/12)
- **Durum:** Taslak/onaysız; kaynak iş kapsamından türetilmiştir.
- **Kabul/karar:** Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli.

### BREQ-I011

- **İhtiyaç:** Git yönetişimi için adım adım öğrenci alıştırması, olumsuz örnekler ve rubrik hazırlanmalı; alıştırma temiz depoda çalıştırılarak doğrulanmalıdır.
- **Kaynak:** [Issue #11](https://github.com/cigdemavci/ise-lab-handbook/issues/11)
- **Durum:** Taslak/onaysız; kaynak iş kapsamından türetilmiştir.
- **Kabul/karar:** Lab belgesi main'de; alıştırma temiz bir depoda baştan sona bir kez çalıştırıldı.

### BREQ-I010

- **İhtiyaç:** Asistan rehberindeki cevap anahtarlarının yayın yeri sahip kararıyla belirlenmeli ve rehber bu karara uygun hale getirilmelidir.
- **Kaynak:** [Issue #10](https://github.com/cigdemavci/ise-lab-handbook/issues/10)
- **Durum:** Taslak/onaysız; kaynak iş kapsamından türetilmiştir.
- **Kabul/karar:** Karar bu issue'da yazılı ve PR 1 karara uygun hale gelmiş.

### BREQ-I008

- **İhtiyaç:** Durum wiki’sinin dağıtım kararı, gerçek hesap yetkileri ve kaynak dosya hijyeni ilgili issue’da kanıt ve sahip kararına bağlanmalıdır.
- **Kaynak:** [Issue #8](https://github.com/cigdemavci/ise-lab-handbook/issues/8)
- **Durum:** Taslak/onaysız; kaynak iş kapsamından türetilmiştir.
- **Kabul/karar:** Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli.

### BREQ-P013

- **İhtiyaç:** Projenin kapsam ve olgunluğuna uygun süreç seçimi, koşullu uygulama, evre kapıları ve inceleme düzeni belgelenmeli; seçilen süreç ile uygulanmış kanıt ayrı gösterilmelidir.
- **Kaynak:** [PR #13](https://github.com/cigdemavci/ise-lab-handbook/pull/13)
- **Durum:** Taslak/onaysız; kaynak iş kapsamından türetilmiştir.
- **Kabul/karar:** Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli.

### BREQ-P003

- **İhtiyaç:** Kaynak iş kapsamı: Faz 1: W şablonu ve W11–W18 yeniden yazımı. Ayrıntılı kabul ve kapsam kaynak kayıtta korunur.
- **Kaynak:** [PR #3](https://github.com/cigdemavci/ise-lab-handbook/pull/3)
- **Durum:** Taslak/onaysız; kaynak iş kapsamından türetilmiştir.
- **Kabul/karar:** Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli.

### BREQ-P002

- **İhtiyaç:** Kaynak iş kapsamı: Faz 0: W kaynakça düzeltmeleri ve Lab-01 okuma bölümü. Ayrıntılı kabul ve kapsam kaynak kayıtta korunur.
- **Kaynak:** [PR #2](https://github.com/cigdemavci/ise-lab-handbook/pull/2)
- **Durum:** Taslak/onaysız; kaynak iş kapsamından türetilmiştir.
- **Kabul/karar:** Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli.

### BREQ-P001

- **İhtiyaç:** Kaynak iş kapsamı: TA guide with answer keys, pilot kit, Lab 4 stochastic warm-up. Ayrıntılı kabul ve kapsam kaynak kayıtta korunur.
- **Kaynak:** [PR #1](https://github.com/cigdemavci/ise-lab-handbook/pull/1)
- **Durum:** Taslak/onaysız; kaynak iş kapsamından türetilmiştir.
- **Kabul/karar:** Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli.

### BREQ-P015

- **İhtiyaç:** Standart ve mevzuat uygulanabilirlik kaydı.
- **Kaynak:** [PR #15](https://github.com/cigdemavci/ise-lab-handbook/pull/15)
- **Durum:** Taslak/onaysız; kaynak sözleşme değildir.
- **Kabul/karar:** PI/PA kapsamı ve yükümlülükleri incelemeli; belge otomatik uygunluk kanıtı değildir.

### BREQ-P016

- **İhtiyaç:** Günlük görev panosu ve proje yürütme planı.
- **Kaynak:** [PR #16](https://github.com/cigdemavci/ise-lab-handbook/pull/16)
- **Durum:** Taslak/onaysız; kaynak sözleşme değildir.
- **Kabul/karar:** Issue/PR, gereksinim ve durum bağlantıları incelenmeli; #12 ile kapsam örtüşmesi kontrol edilmeli.

### BREQ-P017

- **İhtiyaç:** Ölçülebilir kalite modeli ve kısıtlar.
- **Kaynak:** [PR #17](https://github.com/cigdemavci/ise-lab-handbook/pull/17)
- **Durum:** Taslak/onaysız; kaynak sözleşme değildir.
- **Kabul/karar:** QA/QC bağlantıları ve kanıt kapsamı incelenmeli; ölçülmemiş QC'ler açık kalmalı.

### BREQ-P018

- **İhtiyaç:** Lab Kuralları v2 ve tutarlılık düzeltmeleri.
- **Kaynak:** [PR #18](https://github.com/cigdemavci/ise-lab-handbook/pull/18)
- **Durum:** Taslak/onaysız; kaynak sözleşme değildir.
- **Kabul/karar:** Bekleyen insan kararları ve bağımsız D4 incelemesi gerekir; TC-005 ile çakışan onboarding değişiklikleri uzlaştırılmalı.

### BREQ-P019

- **İhtiyaç:** Video tracking AC01–AC10 aday testleri.
- **Kaynak:** [PR #19](https://github.com/cigdemavci/ise-lab-handbook/pull/19)
- **Durum:** Taslak/onaysız; kaynak sözleşme değildir.
- **Kabul/karar:** Aday gereksinimler ve test yazarlığı bağımsız değerlendirilerek kabul edilmeli; bildirilen testler kaynak PR kanıtıdır.

### BREQ-I020

- **İhtiyaç:** TC-005 onboarding ve revision bazlı smoke-test tutarlılığı.
- **Kaynak:** [Issue #20](https://github.com/cigdemavci/ise-lab-handbook/issues/20)
- **Durum:** Taslak/onaysız; kaynak sözleşme değildir.
- **Kabul/karar:** Aynı revision, TR/EN tutarlılığı, geçici proje smoke test ve gerçek test sayısı/sonuç kanıtı.
