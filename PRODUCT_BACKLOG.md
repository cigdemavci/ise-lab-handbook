# Product Backlog — ise-lab-handbook

**Durum:** Gereksinim bağlantılı iş envanteri · **Tarih:** 24 Aralık 2026 (Europe/Istanbul)

**Kaynak baseline:** [c903235d58fb](https://github.com/cigdemavci/ise-lab-handbook/tree/c903235d58fbebfb4121f7f80fbb582f8c31ca0b) · **Kapanan işler:** [COMPLETED_WORK.md](COMPLETED_WORK.md)

GitHub issue/PR durumları bu derleme anındaki kayıttır. 8 açık issue, 5 açık PR; 0 kapalı issue, 0 birleştirilmiş ve 0 birleştirilmeden kapatılmış PR tarandı. `state=all`, `per_page=100` koleksiyonları son sayfaya kadar incelendi. Bir issue ve onu gerçekleştiren PR farklı izleme nesneleridir; satır sayıları bağımsız ürün özelliği sayısı değildir.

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

## Kaynak ve güncelleme kuralı

- İşlerin kanonik durumu GitHub issue/PR kayıtlarıdır. Yeni iş, durum değişikliği veya merge sonrasında ilgili satır ve gereksinim bağlantısı aynı dokümantasyon değişikliğinde güncellenmelidir.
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

<!-- task-board-plan-20261224:start -->
## Görev panosu ve proje planı

[TASK_BOARD.md](TASK_BOARD.md) günlük durum ve issue bağlantılarını; [PROJECT_PLAN.md](PROJECT_PLAN.md) kapsam, kilometre taşları, bağımlılıklar ve kabul kanıtını gösterir.

### Issue eşleme güncellemesi — 24 Aralık 2026

Bu bağlantı güncellemesi kaynak satırları kapatmaz veya kaynak tahminleri değiştirmez. Aynı iş kapsamındaki birden çok satır tek issue altında tutulabilir.
<!-- task-board-plan-20261224:end -->
