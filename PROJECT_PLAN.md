# PROJECT PLAN — ise-lab-handbook

**Belge:** PP-001 / v0.1 · **Tarih:** 2026-12-24 · **Durum:** Öneri / proje sorumlusu onayı bekliyor  
**İnceleme baseline:** `0d1f48cb2e79eff064b47c04d72e23ae0c244f5e` (review branch; merge/approval anlamına gelmez)  
**Yaşam döngüsü profili:** handbook

## 1. Amaç ve kapsam

Public lab onboarding and engineering guidance.

Odak: Reviewable instructional material, reference consistency, example reproducibility; no student records.

Başarı ölçütü: Review documentation links and examples, require human acceptance before publishing changes.

Mevcut kapsam korunur. Yeni araştırma sorusu, gerçek veri, üretim dağıtımı veya fon/ekip taahhüdü ayrı onay olmadan bu planın parçası değildir.

## 2. Planın kaynakları ve yönetişim

- [README.md](README.md)
- [PROCESS_TAILORING.md](PROCESS_TAILORING.md)
- [docs/process/PROCESS_IMPLEMENTATION.md](docs/process/PROCESS_IMPLEMENTATION.md)
- [docs/visual-architecture-uml.md](docs/visual-architecture-uml.md)
- [GitHub açık işler ve canlı durum](https://github.com/cigdemavci/ise-lab-handbook/issues?q=is%3Aissue+is%3Aopen)
- [Mevcut tailoring ve süreç kontrolü inceleme PR'ı](https://github.com/cigdemavci/ise-lab-handbook/pull/13)
- Mevcut plan kaydı: [#12](https://github.com/cigdemavci/ise-lab-handbook/issues/12) — Proje planı: ise-lab-handbook (Aralık 2026 → )

Bu belge mevcut teknik/alt proje planlarının yerine geçmez; onları proje düzeyinde WBS, bağımlılık, risk ve kabul ile bağlar. Mevcut #12: 20 Aralık 2026 (Aşama 1, durum teyit/replan), 10 Ocak 2027 (Aşama 2), 30 Haziran 2027 (Aşama 4).

## 3. WBS ve kilometre taşları

| Work package | Çıktı / iş | Hedef faz | Öncelik (öneri) | Issue bağlantıları | Kabul / exit gate |
|---|---|---|---|---|---|
| WP-01 | Governance ve kararlar | Aşama 1 | P0 | [#12](https://github.com/cigdemavci/ise-lab-handbook/issues/12), [#7](https://github.com/cigdemavci/ise-lab-handbook/issues/7), [#9](https://github.com/cigdemavci/ise-lab-handbook/issues/9), [#6](https://github.com/cigdemavci/ise-lab-handbook/issues/6), [#4](https://github.com/cigdemavci/ise-lab-handbook/issues/4), [#10](https://github.com/cigdemavci/ise-lab-handbook/issues/10) | Ruleset/SCM kararı ve yayımlanabilir öğretim içeriği onayı. |
| WP-02 | Materyal ve iş akışı | Aşama 2 | P1 | [#8](https://github.com/cigdemavci/ise-lab-handbook/issues/8), [#11](https://github.com/cigdemavci/ise-lab-handbook/issues/11) | Bağlantı, Git eğitim örnekleri ve öğretim materyali review. |
| WP-03 | Ölçüm ve bakım | Aşama 4 | P2 | Planlanmış iş; issue henüz doğrulanmadı | Mevcut milestone korunur; hatalı/eskimiş link ve içerik kaydı. |

**Kritik yol:** WP-01 → WP-02 → WP-03. Bu sıra plan önerisidir; paralel iş/iş bağımlılıkları ilgili issue ve mevcut planla teyit edilir. CI/SCM, risk ve dokümantasyon her fazda yürür; blokaj kapatılmadan sonraki faz kabul edilmez.

## 4. İş izlenebilirliği ve sorumluluklar

24 Aralık 2026 GitHub arama anlık görüntüsü: 8 açık issue. Atama bilgisi canlı issue'dan alınmıştır; bu belge kişi ataması yapmaz. Mevcut açık işlerde atama görülen GitHub hesapları: @cigdemavci.

| WBS | Açık iş | Mevcut assignee | Durum |
|---|---|---|---|
| WP-01 | [#12](https://github.com/cigdemavci/ise-lab-handbook/issues/12) Proje planı: ise-lab-handbook (Aralık 2026 → ) | @cigdemavci | Açık |
| WP-01 | [#7](https://github.com/cigdemavci/ise-lab-handbook/issues/7) Aksiyon 1.1–1.2: Ajan için ayrı GitHub hesabı açmak | @cigdemavci | Açık |
| WP-01 | [#9](https://github.com/cigdemavci/ise-lab-handbook/issues/9) RM-A02 — Main ruleset ve ikinci insan inceleyici | @cigdemavci | Açık |
| WP-01 | [#6](https://github.com/cigdemavci/ise-lab-handbook/issues/6) [SCM Decision] Approve Laboratory Git Governance & SCM Baseline (SCM-01..SCM-08) | @cigdemavci | Açık |
| WP-01 | [#4](https://github.com/cigdemavci/ise-lab-handbook/issues/4) SCM-BASELINE-001: Git yönetişim temel çizgisi onayı | @cigdemavci | Açık |
| WP-01 | [#10](https://github.com/cigdemavci/ise-lab-handbook/issues/10) Aksiyon 2.5 kararı: asistan rehberindeki cevap anahtarları herkese açık depoda kalsın mı? | @cigdemavci | Açık |
| WP-02 | [#8](https://github.com/cigdemavci/ise-lab-handbook/issues/8) [Action] Lab Status Wiki (2026-12-13) dağıtımı, Faculty Pro Ruleset doğrulaması ve Drive/rclone hijyeni | @cigdemavci | Açık |
| WP-02 | [#11](https://github.com/cigdemavci/ise-lab-handbook/issues/11) Aksiyon 4.8 / RM-A14: Öğrenciler için Git yönetişimi lab'ı | Atanmamış | Açık |

- Proje yürütücüsü: kapsam, kaynak, risk, milestone ve kabul kararlarını onaylar.
- İş sahibi: issue kriterini, tahmini eforu, branch/PR ve teslim kanıtını günceller; mevcut GitHub ataması esas alınır.
- Bağımsız reviewer: risk seviyesine uygun değerlendirme yapar; yazarın kendi onayı yeterli değildir.
- GitHub issue, PR ve commit referansları değişiklik/SPR/kanıt kaydıdır; issue kapanışı tamamlanma iddiası değildir, kabul kanıtı gerekir.

## 5. Kaynak, risk, varsayım ve bağımlılık

Kapasite, bütçe, kesin bitiş ve yeni personel ataması: mevcut onaylı kaynak varsa o geçerli; bu planla yeni taahhüt verilmez. İlk review'da efor/availability teyidi ve kaynak çakışmaları kontrol edilir.

| Risk/bağımlılık | Aksiyon | Owner (rol) |
|---|---|---|
| Güncel olmayan veya yetkisiz yayın; bağlantı kontrolü, insan review. | İlgili WBS çıkış kriterini kanıtla, açık SPR/issue kapanana kadar kabul verme. | Proje sorumlusu / bağımsız doğrulayıcı |
| Eksik veya eskimiş kaynak/kanıt | Yalnız yetkili kaynak, revision ve eksik kayıt; sonuç uydurma yok. | İş sahibi |
| CI/merge kontrolü ve insan onayı | Mevcut workflow başarısı ile native required check enforcement ayrı doğrulanır; risk kapısı geçilmeden merge yok. | Repo yöneticisi / reviewer |
| Kaynak ve takvim belirsizliği | İlk plan review'da tarihler, bağımlılık ve efor onaylanır; sapma RAID kaydına girer. | Proje yürütücüsü |

## 6. İzleme, kontrol ve kapanış

- Haftalık kontrol: issue durumları, milestone sapması, block/RAID, test ve bağımsız review sonucu. Kritik risk veya scope değişiminde yeniden planla.
- Ölçüm: planlanan/kabul edilen iş paketi sayısı, açık SPR, risk yaşlandırması, requirement→test→evidence bağları ve mevcut aşamaya uygun CI koşumları. Açık iş sayısından tamamlanma yüzdesi türetilmez.
- Çıkış: ilgili kabul kriterleri, exact SHA/rapor ve onay kaydı; eksik veya doğrulanmamış işler açık kalır. Araştırma teslimi, yayın veya dağıtım ayrı karardır.
- Sonraki review: WP-01 / Governance ve kararlar; proje sahibi başlangıç ve kapasiteyi teyit eder.

**Onay:** bekliyor. Belge değişiklikleri PR ile; milestone/issue tarihleri ve atamaları canlı sistemde yetkili kişi tarafından güncellenir.

## Organizasyon ve rol dağılımı

[ORGANIZATION.md](ORGANIZATION.md) — proje organizasyon şeması, mevcut atamalar, ortak fonksiyonlar, RACI ve bağımsız onay sınırları. Görev ve rol onayı canlı kayıtlarda ayrı yürütülür.
