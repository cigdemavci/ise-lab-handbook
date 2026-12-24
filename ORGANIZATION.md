# Project Organization & Roles — ise-lab-handbook

**ORG-001 / v0.1 · 2026-12-24 · Durum:** proje düzeyinde review/atama teyidi bekliyor. Kaynakta açıkça tanımlanan mevcut roller korunmuştur. **GitHub görev ataması, proje yöneticisi/takım üyeliği veya depo yetkisi anlamına gelmez.**

[Proje planı](PROJECT_PLAN.md) · [Process Tailoring](PROCESS_TAILORING.md) · [Canlı issue kayıtları](https://github.com/cigdemavci/ise-lab-handbook/issues?q=is%3Aissue+is%3Aopen)

## 1. Organizasyon şeması

```mermaid
flowchart TB
    PI["YÜR — Dr. Çiğdem Avcı / akademik gözetim"]
    PS["PS — Proje sorumlusu — Atama bekliyor — yürütücü onayı gerekli"]
    PI ---|Kapsam, rol ve teslim kararı| PS
    subgraph WP["Proje iş bölümü — görev rolleri, personel ataması değildir"]
      direction TB
      W1["Handbook / onboarding maintainer"]
      W2["Governance content reviewer"]
      W3["Public release reviewer"]
    end
    PS ---|Onaylı kapsamda koordinasyon| WP
    subgraph LS["Ortak laboratuvar fonksiyonları — eş düzey / danışma"]
      direction LR
      L1["KOO — Laboratuvar koordinatörü"]
      L2["TL — Takım lideri / koordinatör yardımcısı"]
      L3["YS — Yazılım ve sistem mühendisliği Ar-Ge lideri"]
      L4["KG — Kalite güvence lideri"]
    end
    LS -.-|Standart, planlama ve destek| PS
    BV["BV — Bağımsız doğrulayıcı / atama bekliyor"]
    BV -.-|Kanıtı bağımsız değerlendirir| WP
    BV -.-|Kalite sonucu| LS
```

Şema iş bölümü ve koordinasyonu gösterir; kıdem, hiyerarşiye bağlı akademik otorite, işe alım veya yeni erişim izni anlamına gelmez.

## 2. Rol ve kişi kaydı

| Rol | Mevcut kişi / atama durumu | Sorumluluk ve karar sınırı |
|---|---|---|
| YÜR — Yürütücü / PI | Dr. Çiğdem Avcı (laboratuvar rolü) | Akademik yön, proje kapsamı, üyelik, risk kabulü ve yayın kararı. |
| PS — Proje sorumlusu | Atama bekliyor — yürütücü onayı gerekli | Onaylı kapsamda teknik yol, iş sırası, risk ve teslim koordinasyonu; kapsam/yazar/erişim değişikliği için PI onayı. |
| Handbook / onboarding maintainer | İş paketi rolü (kişi ataması teyit bekliyor) | Kılavuz, eğitim örneği ve repo linkleri |
| Governance content reviewer | İş paketi rolü (kişi ataması teyit bekliyor) | SCM, role ve approval politikası |
| Public release reviewer | İş paketi rolü (kişi ataması teyit bekliyor) | Yetkili öğretim içeriği ve yayın onayı |
| BV — Bağımsız doğrulayıcı | Atama ve kapasite teyidi bekleniyor | Gereksinim, test/ölçüm, provenance ve kabul kanıtını bağımsız inceleme; kendi işini onaylamaz. |
| SCM / GitHub depo yöneticisi | Yetki ayrı doğrulanır; bu belge atama yapmaz | Branch ruleset, required checks, erişim ve release sonrası kontrol. |
| Araştırmacı / geliştirici | Yalnız mevcut issue ataması veya PI onaylı üyelik | Atanmış işin implementation/documentation/test kanıtını teslim eder; rol başlığıyla authorship kazanılmaz. |
| Yapay zekâ ajanı | İnsan sorumluluğu altında sınırlı araç rolü | Taslak, test ve analiz desteği; onay, yetki verme, üyelik, öğrenci değerlendirmesi veya yayın kararı vermez. |

### Ortak fonksiyonlar (proje personeli ataması değildir)

| Fonksiyon | Lab rol kaydı | Projeye destek |
|---|---|---|
| KOO — Laboratuvar koordinatörü | [Lab organizasyon kaydı](https://github.com/cigdemavci/ise-lab-handbook/blob/main/docs/ise-lab-organization.md) | Takvim, kaynak ve engel takibi; kişi için kapasite/iş paketi onayı gereklidir. |
| TL — Takım lideri / koordinatör yardımcısı | [Lab organizasyon kaydı](https://github.com/cigdemavci/ise-lab-handbook/blob/main/docs/ise-lab-organization.md) | Haftalık iş dağılımı ve ekip koordinasyonu; kişi için kapasite/iş paketi onayı gereklidir. |
| YS — Yazılım ve sistem mühendisliği Ar-Ge lideri | [Lab organizasyon kaydı](https://github.com/cigdemavci/ise-lab-handbook/blob/main/docs/ise-lab-organization.md) | Mimari ve ortak mühendislik standartları; kişi için kapasite/iş paketi onayı gereklidir. |
| KG — Kalite güvence lideri | [Lab organizasyon kaydı](https://github.com/cigdemavci/ise-lab-handbook/blob/main/docs/ise-lab-organization.md) | Kabul ölçütü, kanıt ve kalite kapısı; kişi için kapasite/iş paketi onayı gereklidir. |

Mevcut docs/ise-lab-organization.md labın üst organizasyonudur; bu dosya sadece handbook projesinin organizasyonudur.

## 3. RACI — faaliyet bazında sorumluluk

R = işi yürütür, A = nihai hesap veren/karar sahibi, C = danışılır, I = bilgilendirilir. PS/BV/iş rolü henüz atanmamışsa RACI rol önerisidir; iş otomatik başlatılmaz. İki bağımsız onay gerektiren HIGH değişikliklerde süreç politikası önceliklidir.

| Faaliyet | YÜR | PS/PGM | İş paketi sorumlusu | KOO/TL | KG | BV | SCM |
|---|---|---|---|---|---|---|---|
| Kapsam, risk kabulü, üyelik, bütçe kararı | A | R | C | C | C | I | I |
| Proje planı / WBS / iş dağılımı | C | A | R | R | C | I | I |
| Gereksinim ve teknik karar/ADR | C | A | R | I | C | C | I |
| Uygulama / araştırma ve test hazırlığı | I | A | R | I | C | C | C |
| Bağımsız V&V ve kanıt incelemesi | I | C | C | I | A | R | C |
| SPR triage ve düzeltme takibi | I | A | R | C | C | C | I |
| Ruleset / CI yapılandırma ve yürürlüğe alma | A | C | C | I | C | C | R |
| Faz/teslim/yayın kararı | A | R | C | I | C | C | C |

YS ve YZ ilgili teknik karar ve araştırma metodunda danışılır; PÖ yalnız teklif kapsamı oluşursa koordinasyon sağlar. RACI'deki KG kalite kararını kendi işinde veremez; bağımsız kişi seçimi PI kararına eskale edilir. Proje sorumlusu rolü boşsa PI proje giriş/atama kararını verir; bu çizelge fiili devir değildir.

## 4. Mevcut GitHub görev atamaları

GitHub anlık görüntüsü: 8 açık issue; 7 en az bir assignee olan issue; 1 atanmamış. Birden çok assignee, ortak görev sahipliği olabilir; kişi bazlı rol/üyelik çıkarımı yapılmaz.

| GitHub hesabı | Atanmış açık issue'lar | Statü |
|---|---|---|
| @cigdemavci | [#12](https://github.com/cigdemavci/ise-lab-handbook/issues/12), [#10](https://github.com/cigdemavci/ise-lab-handbook/issues/10), [#9](https://github.com/cigdemavci/ise-lab-handbook/issues/9), [#8](https://github.com/cigdemavci/ise-lab-handbook/issues/8), [#7](https://github.com/cigdemavci/ise-lab-handbook/issues/7), [#6](https://github.com/cigdemavci/ise-lab-handbook/issues/6), [#4](https://github.com/cigdemavci/ise-lab-handbook/issues/4) | Mevcut issue ataması; yeni görev/rol verilmedi |
| Atanmamış | [#11](https://github.com/cigdemavci/ise-lab-handbook/issues/11) | İş sahibi teyit bekliyor |

### WBS rol bağlantısı

| İş paketi | Koordinasyon | Uygulama / kanıt | Kabul |
|---|---|---|---|
| WP-01 — Governance ve kararlar | PS — Proje sorumlusu | İlgili iş paketi sorumlusu ve mevcut issue assignee'leri; boşsa PI teyidi | KG ve bağımsız BV; faz çıkışı YÜR |
| WP-02 — Materyal ve iş akışı | PS — Proje sorumlusu | İlgili iş paketi sorumlusu ve mevcut issue assignee'leri; boşsa PI teyidi | KG ve bağımsız BV; faz çıkışı YÜR |
| WP-03 — Ölçüm ve bakım | PS — Proje sorumlusu | İlgili iş paketi sorumlusu ve mevcut issue assignee'leri; boşsa PI teyidi | KG ve bağımsız BV; faz çıkışı YÜR |

## 5. İşleyiş ve atama kontrolü

- Haftalık: PS/PGM iş sahibi, WBS, engel ve bağımlılıkları gözden geçirir; KOO/TL ortak kapasite/çakışma takibine destek verir.
- Rol değişikliği: issue/karar kaydı, ekip üyesi kabulü ve PI onayı. Yetki, erişim veya CODEOWNERS değişimi bağımsız risk review ile ayrı işlem yapılır.
- Bir kişi birden fazla rol alabilir; yazar kendi işini bağımsız kabul edemez. Bağımsız reviewer yoksa onay/merge/yayın bekler.
- Konuk araştırmacı katkısı kapsam, süre, veri ve erişim açısından ayrı onaylanır; isim veya iş ataması authorship belirlemez.
- Kişisel yetkinlik düzeyi veya değerlendirme formu bu repo/issue içinde tutulmaz.

**Kaynak:** [ISE Lab public organization](https://github.com/cigdemavci/ise-lab-handbook/blob/main/docs/ise-lab-organization.md) · [issue snapshot](https://github.com/cigdemavci/ise-lab-handbook/issues?q=is%3Aissue+is%3Aopen) · [Proje planı](PROJECT_PLAN.md).
