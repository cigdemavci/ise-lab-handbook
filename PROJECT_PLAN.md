# Project Plan — ise-lab-handbook

**Sürüm:** 1.0 · **Tarih:** 24 Aralık 2026 (Europe/Istanbul) · **Durum:** yürütme ve kabul planı taslağı.

[Görev panosu](TASK_BOARD.md) · [Product backlog](PRODUCT_BACKLOG.md) · [Geçmiş kapanış kayıtları](COMPLETED_WORK.md)

## 1. Amaç ve kapsam

Araştırmacı ve öğrencilerin laboratuvar süreçlerini, güvence altyapısını ve eğitim materyallerini doğru kullanmasını sağlamak.

Git yönetişimi, hesap/inceleme düzeni, rehberlerin yayın kapsamı ve eğitim/atölye materyallerinin tutarlılığı.

## 2. Mevcut temel çizgi

Kaynak: [cigdemavci/ise-lab-handbook @ 140890d9ebab](https://github.com/cigdemavci/ise-lab-handbook/tree/140890d9ebab7f40db5ad14fd5e0d9362b1f06a4). Güncel backlog ve açık issue/PR kayıtları planın dayanağıdır. Yeni bir plan dosyasının eklenmesi mevcut araştırma, test, deployment veya insan onayının tamamlandığını göstermez.

Mevcut proje planı issue’su [#12](https://github.com/cigdemavci/ise-lab-handbook/issues/12) ana koordinasyon kaydıdır. Oradaki tarihler açıkça taslaktır; geçmiş 20 Aralık 2026 hedefi tamamlanmış kabul edilmez. Aşağıdaki sıra o planı Markdown belgeye taşır ve güncel kanıt ihtiyacını açıklar.

## 3. Çıktılar ve kabul

İncelenmiş TR/EN rehber, yayın/erişim karar kaydı, kaynakça düzeltmeleri ve temiz ortamda lab uygulama kanıtı.

- Her işin requirement/backlog kaydı ve takip issue’su bağlantılıdır.
- Sonuç, girdi/ortam ve commit/revision ile birlikte kaydedilir; başarısız sonuç veya eksik kanıt açık tutulur.
- Riskli politika, test kilidi veya runtime değişikliği gerekiyorsa kendi yetki ve inceleme sürecinden geçer.
- Bir iş ancak kabul ölçütü karşılanıp gerekli inceleme/kapanış kanıtı kaydedildiğinde Done olur.

## 4. Kilometre taşları ve bağımlılıklar

| Kapı | İş paketi | Hedef / zamanlama | Önkoşul | Takip | Çıkış kanıtı |
| --- | --- | --- | --- | --- | --- |
| M1 | Hesap, Ruleset ve SCM karar kapsamı | Kaynak taslak hedef 2026-12-20; yeniden planlama gerekli | Yetkili sahip ve ikinci inceleyici | [#4](https://github.com/cigdemavci/ise-lab-handbook/issues/4), [#6](https://github.com/cigdemavci/ise-lab-handbook/issues/6), [#7](https://github.com/cigdemavci/ise-lab-handbook/issues/7), [#9](https://github.com/cigdemavci/ise-lab-handbook/issues/9) | Gözlenen kontroller ve revision bağlantılı karar |
| M2 | Politika ve yayın kararını tamamla | Kaynak taslak hedef 2027-01-10 | M1; cevap anahtarı erişim kararı | [#5](https://github.com/cigdemavci/ise-lab-handbook/pull/5), [#10](https://github.com/cigdemavci/ise-lab-handbook/issues/10) | TR/EN politika ve yayın kapsamı kararı |
| M3 | Rehberlerin sıralı incelemesi | M2 sonrası: PR #1 → #2 → #3 | M2 ve kaynakça/öğrenme amaçları | [#1](https://github.com/cigdemavci/ise-lab-handbook/pull/1), [#2](https://github.com/cigdemavci/ise-lab-handbook/pull/2), [#3](https://github.com/cigdemavci/ise-lab-handbook/pull/3) | Tutarlı öğretim materyali, kaynakça ve uygun erişim |
| M4 | Öğrenci labı ve kullanım kanıtı | Kaynak taslak hedef 2027-06-30 | M3 ve yürürlükteki Git politikası | [#11](https://github.com/cigdemavci/ise-lab-handbook/issues/11), [#8](https://github.com/cigdemavci/ise-lab-handbook/issues/8) | Temiz ortamda uçtan uca alıştırma, rubrik ve açık geri bildirim |

## 5. Sorumluluk, kapasite ve efor

Mevcut GitHub assignee kayıtları panoya taşınır. Atanmamış işler atanmamış bırakılmıştır; belge yeni bir kişiye iş yükü atamaz. İş sahibi uygulama ve kanıtı, bağımsız inceleyici kabul incelemesini, proje/lab sorumlusu kapsam ve kaynak kararını üstlenir; isimler mevcut atama veya ayrı kayıtla teyit edilir.

Backlogdaki kişi-gün aralıkları ilk planlama tahminidir. Takvim süresiyle aynı değildir; veri/donanım erişimi, inceleme ve onay beklemesi ayrıca değerlendirilir. Birbiriyle örtüşen issue–PR, üst plan–alt iş ve aynı bulgu kayıtlarının eforu iki kez toplanmaz. Kaynakta olmayan efor, bütçe, son tarih ve kapasite TBD bırakılır.

## 6. Risk ve karar kaydı

| Risk / belirsizlik | Plan içindeki karşılığı |
| --- | --- |
| Cevap anahtarlarının yayın kararının atlanması veya yönergedeki bir kontrolün gerçekten uygulanıyor sanılması. | Kabul kanıtı ve iddia sınırı kaynak revisionı ile birlikte incelenir. |
| Sorumlu veya kapasite teyit edilmemiş iş | Ready’ye alınmadan sahibi ve uygulanabilir zaman dilimi belirlenir. |
| Üst/alt proje, veri veya dış kaynak bağımlılığı | Engel issue’da kaydedilir; plan kaydı çalışmayı tamamlandı saymaz. |
| Önceki dokümanın değişmesi veya PR’ın kapanması | Güncel branch/issue durumu okunur; kaynak ve linkler aynı değişiklikte güncellenir. |

## 7. Yürütme ve bakım

Her çalışma diliminin başında Ready işleri ve engeller gözden geçirilir. Bir iş başlatılınca issue kaydı ve pano; kapsam/öncelik değişince backlog ve plan; teslimde ise ilgili PR/kanıt bağlantısı güncellenir. İnceleme ve kapanış gereklilikleri mevcut depo kurallarıyla yürütülür. Bu Markdown panosu için otomatik GitHub Projects veya otomatik senkronizasyon kurulmuş değildir.

## Değişiklik kaydı

| Tarih | Değişiklik | Kanıt sınırı |
| --- | --- | --- |
| 2026-12-24 | Projeye özel plan, görev panosu ve ilgili issue eşlemeleri eklendi. | Kaynak iş durumları, gereksinimler ve önceki ayrıntılı planlar korundu; yeni ürün/test/onay sonucu üretilmedi. |
