# Standards & Regulatory Tailoring — ise-lab-handbook

**Baseline:** v0.1 · 2026-12-24 · **Durum:** önerilen araştırma tailoring'i, PI/PA incelemesi bekliyor.

**Kapsam:** ISE laboratuvar öğrenci/araştırma onboarding ve agent-assisted SDLC guidance.

## 1. Uygulanabilirlik kararı

Kılavuz sertifika, canlı CI kanıtı veya öğrenci not karar sistemi değil.

Bu belge sertifikasyon/uygunluk beyanı, hukuki görüş veya test sonucu değildir. Standartlar sözleşme veya mevzuatla zorunlu kılınmadıkça mühendislik referansıdır. Yasal yükümlülükler tailoring kararıyla kaldırılamaz; yürürlük, ülke, veri, intended purpose ve rol bazında yetkili inceleme gerekir.

- **A:** seçilen araştırma/tasarım hedefi; kanıt doğrulanmadı.
- **T:** seçili süreç/kontrol ile sınırlı; tam standart uygunluğu aranmaz.
- **K:** kapsam tetiklenince değerlendirme/uygulama; bu iterasyonda açık.
- **N:** mevcut kapsamda uygulanmaz, kapsam değişirse yeniden değerlendir.

## 2. Tailored standards applicability matrix

| ID | Referans | Karar | Projeye özgü uygulama / gerekçe | Beklenen doğrulama kanıtı |
|---|---|---|---|---|
| ST-ISELABHANDBO-01 | [ISO/IEC 33004:2015](https://www.iso.org/standard/54178.html) | T — seçili | Guidance, process outcome ve assessment evidence arasını ayır. | Süreç/rehber eşleme tablosu |
| ST-ISELABHANDBO-02 | [NIST SP 800-218 SSDF v1.1](https://csrc.nist.gov/Pubs/sp/800/218/Final) | T — seçili | Öğrenci workflow, CI security, dependency ve access governance. | Onboarding kontrol listesi |
| ST-ISELABHANDBO-03 | [ISO/IEC/IEEE 15026-2:2022](https://www.iso.org/standard/80625.html) | T — seçili | Review/gate/human approval kararlarının kanıtını gerçek uygulamadan ayır. | Örnek kanıt şablonu |
| ST-ISELABHANDBO-04 | [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/) | T — seçili | Public web dokümanlarının erişilebilirliği. | Navigation/accessibility check |
| ST-ISELABHANDBO-05 | [ISO/IEC/IEEE 12207:2026](https://www.iso.org/standard/90219.html) | T — seçili | Araştırma/rehber/demo için tanımlama, sürüm, review ve V&V; üretim işletme süreçleri yok. | Baseline, review ve değişiklik kaydı |
| ST-ISELABHANDBO-06 | [ISO/IEC/IEEE 29148:2018](https://www.iso.org/standard/72089.html) | T — seçili | Araştırma/işlev amaçlarını ölçülebilir kabul kriterine dönüştür; üretim şartnamesi iddiası yok. | Kapsam, RQ veya acceptance criteria |
| ST-ISELABHANDBO-07 | [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html) | T — seçili | Uygunsa boundary, concern, interface ve view; belge kataloğunda deployment zorunlu değil. | Boundary/ADR veya şema |

## 3. Regulatory applicability register

| ID | Düzenleme | Durum ve tetikleyici | Gerekli değerlendirme / kanıt |
|---|---|---|---|
| REG-ISELABHANDBO-01 | [TR 6698 KVKK](https://www.kvkk.gov.tr/Icerik/6649/Personal-Data-Protection-Law) | K — Türkiye'de kişisel veri işlenirse (depo/CI logları ve kullanıcı verileri dahil). | Veri envanteri, amaç/hukuki sebep, minimizasyon, erişim, imha ve aktarım değerlendirmesi. |
| REG-ISELABHANDBO-02 | [AB GDPR (2016/679)](https://eur-lex.europa.eu/eli/reg/2016/679) | K — AB kapsam koşulları sağlanıp kişisel veri işlenirse; araştırma tek başına muafiyet değildir. | Art. 3 kapsam, controller/processor, hukuki dayanak, gerekiyorsa DPIA ve transfer kararı. |
| REG-ISELABHANDBO-03 | [AB AI Act (2024/1689)](https://eur-lex.europa.eu/eli/reg/2024/1689) | K — AB AI Act coğrafi/işlevsel kapsamı; yalnız bilimsel AR-GE için özel geliştirme/kullanım ve piyasaya sunum öncesi AR-GE istisnaları ayrı incelenir; gerçek dünya testinde otomatik istisna varsayılmaz. | Intended purpose, Art. 2 kapsamı, Art. 5/6 ve Annex III risk/yasak kontrolü; risk, data, oversight, kayıt ve teknik dosya planı. |

Bilimsel AR-GE niteliğini ve gerçek pilot öncesi kullanım sınıflandırmasını belgeleyin; AI Act kapsam dışılığı diğer hukuk yükümlülüklerini kaldırmaz. Sektör, ülke, sözleşme ve dağıtım değiştiğinde lisans/IP, veri kullanım sözleşmesi, etik kurul, bilgi güvenliği ve gerektiğinde ürün/kurum mevzuatı ayrıca taranır.

## 4. Traceability ve doğrulama

**Mevcut depo referansları (başlangıç noktaları, doğrulanmış uygunluk kanıtı değildir):**

- [README.md](README.md)
- [docs/ai-native/w04-specification.en.md](docs/ai-native/w04-specification.en.md)
- [docs/ai-native/w04-specification.md](docs/ai-native/w04-specification.md)
- [docs/ai-native/w07-architecture-constraints.en.md](docs/ai-native/w07-architecture-constraints.en.md)
- [docs/ai-native/w07-architecture-constraints.md](docs/ai-native/w07-architecture-constraints.md)
- [docs/ai-native/w16-quality-gates.en.md](docs/ai-native/w16-quality-gates.en.md)
- [docs/ai-native/w16-quality-gates.md](docs/ai-native/w16-quality-gates.md)

**İncelenecek mevcut test adayları (çalıştırılmadı):**

- [labs/video-tracking/tests/test_tracking.py](labs/video-tracking/tests/test_tracking.py)

Her ST/REG ID için takip: **ID → requirement/quality constraint → ADR/ICD veya process → test/review ID → immutable evidence/CI run → karar**. Mevcut requirement/test ID'si henüz eşlenmemişse OPEN olarak kalır; uydurma eşleme yapılmaz. Matris satırları backlog kabul kriterlerine dönüştürülebilir; değişiklik kontrolüyle güncellenir.

## 5. Review ve gate

| Kapı | Sorumlu rol | Çıkış koşulu |
|---|---|---|
| G0 — applicability | PI / Project Lead; gerektiğinde hukuk/etik | Scope, jurisdiction, data class, intended purpose, A/T/K/N gerekçeleri onaylı |
| G1 — design | Architecture/Engineering Lead + PA | ST/REG→requirements/quality constraints ve ADR/ICD; risk kontrolleri ve test yöntemi |
| G2 — verification | V&V / bağımsız reviewer | Test/inceleme kanıtı, negatif/regression senaryoları; eksik/başarısız kanıt için nonconformance, owner ve düzeltme |
| G3 — release/pilot | PI + PA + yetkili kurum/domain/hukuk gerektiğinde | Koşullu REG tetikleyicileri tekrar incelendi; geçerli sürüm ve gerçek veri/dağıtım izinleri doğrulandı |

Repo CI kullanılıyorsa değişiklikler PR ve zorunlu test/approval gate'leriyle alınır. Regulatory değerlendirme tamamlanmadan ilgili gerçek kişisel/hassas veri, saha/klinik/operasyonel pilot veya piyasaya sunum yapılmaz. Satır kapatılmadan resmi standardın geçerli edisyonu, uygulanacak maddesi ve kanıtı tam metin üzerinden doğrulanır. Resmi açık katalog/rehber/kanunlar kaynak alınmıştır; lisanslı standartların tam madde metinleri incelenmemiştir.

**Change trigger:** yeni mimari/ICD, AI model veya veri seti, cloud/dağıtık dağıtım, yeni ülke, kullanıcı grubu, amaç, dış tedarikçi, regülasyon/edisyon değişimi veya pilot. Tailoring kararı configuration management kapsamında sürümlenir.
