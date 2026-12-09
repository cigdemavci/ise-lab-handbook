# Tutorial — Capability-Driven Multi-Agent Software Engineering: End-to-End Case Study

[English version](multi-agent-sdlc-case-study.en.md) · [Ana dizin](../WIKI_TOC.md) · [Capability-Based Agent Design](capability-based-agent-design-tutorial.md) · [Video Tracking Workshop](../labs/video-tracking-workshop.md)

## 1. Sistem ve kapsam

Mevcut sentetik meyve takip projesini temel alıyoruz. Starter, Canny/Sobel Strategy, DescriptorPool Flyweight ve EventBus Observer örnekleri içerir. Bu vaka çalışması yeni bir özellik tasarımıdır: geçici örtülme sonrası nesne kimliğini koruma (TRACK-001). Mevcut starter'ın bu özelliği sağladığı varsayılmaz. Gerçek kamera, kişisel veri ve dış servis gerekmez. Başlangıç kurulumunu ve mevcut testleri [atölye kılavuzundan](../labs/video-tracking-workshop.md) çalıştırın.

```mermaid
flowchart LR
  I[Synthetic video] --> D[Detection strategy]
  D --> T[Tracker and association]
  T --> E[Event bus]
  E --> J[JSONL evidence]
  T --> O[Annotated video]
```

## 2. Capability decomposition ve sorumluluk matrisi

P: birincil sorumluluk, S: destek, R: bağımsız inceleme, A: insan onayı, —: atanmamış. Aşağıdaki tablo ölçülmüş model performansı değil, örnek organizasyon tasarımıdır.

| Kabiliyet | Antigravity / Architect | Claude Code / Developer | Codex / Verifier | CI | Human |
|---|:---:|:---:|:---:|:---:|:---:|
| Requirements, architecture, ADR | P | S | R | — | A |
| Algorithm selection | P | S | R | — | A |
| Implementation | — | P | R | — | — |
| Unit test development | S | P | R | — | — |
| Locked contract test design | S | — | R | — | P |
| Security analysis | S | — | P | S | A |
| Verification and validation | S | S | P | S | A |
| Performance and resource audit | S | S | P | S | A |
| CI execution and gates | — | — | R | P | — |
| Release approval | — | — | R | S | A |

İlk rol atamasında platformlar örnektir; gerçek model ailesi/sürümü kayıt altına alınır. Human governance, gereksinim ve kritik tasarım onayı, kilitli testler ve nihai kabulden sorumludur.

## 3. Role cards

| Rol | Input | Output | Sınır |
|---|---|---|---|
| Architect (Antigravity) | Problem, mevcut tasarım | Spec, UML, ADR, arayüz sözleşmesi | Kaynak kodu değiştirmez; öneriler onaya tabidir |
| Developer (Claude Code) | Onaylı spec, ADR, test baseline | Kod, yeni unit test, build kanıtı | Kilitli test ve CI politikasını değiştirmez |
| Independent Assurance Engineer (Codex) | Sabit artifact SHA, spec, CI kanıtı | V&V, güvenlik, test yeterliliği raporu | İncelenen artifact'ı değiştirmez, merge yapmaz |
| Deterministic CI | Commit ve test config | Test sonuçları, exit code, quality gates | Model kararından bağımsız çalışır |
| Human Researcher | Gereksinim, ADR ve kanıt | Onay, ret, escalation | Başarısız/eksik zorunlu kanıtla kabul vermez |

## 4. SDLC ve iş akışları

```mermaid
flowchart TD
  H[Human planning] --> A[Architect: requirements and design]
  A --> G[Human design and locked test approval]
  G --> D[Developer: implementation and unit tests]
  D --> V[Independent verifier]
  D --> C[CI: build and test]
  V --> E[Evidence aggregation]
  C --> E
  E -->|FAIL, budget remains| D
  E -->|INCONCLUSIVE or exhausted budget| X[Human escalation]
  E -->|Scoped PASS| F[Human release approval]
  F --> M[Monitoring and maintenance]
  M --> H
```

CI yalnızca son aşama değildir; geliştirme boyunca etkin PR/push kontrolleri çalışır. Her düzeltme yeni SHA üretir; ilgili review ve CI kanıtları yeniden oluşturulur.

| SDLC aşaması / workflow | Sorumlu | Örnek artifact | Kabul kapısı |
|---|---|---|---|
| Planning | Human | project-plan.md | Scope approval |
| Requirements | Architect | docs/specs/TRACK-001.md | Human validation |
| Design | Architect | docs/adr/ADR-001.md, UML | Design approval |
| Test specification | Human | tests/contract/ | Locked baseline |
| Implementation | Developer | src/ | Build + tests |
| Unit testing | Developer | tests/unit/ | CI |
| Verification | Verifier | verification.json | Evidence review |
| Validation | Verifier + Human | validation.json | Acceptance criteria |
| Integration | CI | CI artifacts | Required checks |
| Release/deployment | CI + Human | Release artifact | Human approval |
| Maintenance | Team | Issues, ADR, telemetry | Regression and drift checks |

Artifact yolları hedef proje şablonuna göre örnektir; starter'ın mevcut dizin yapısını yanlışlıkla değiştirmeyin. Bağlayıcı kapılar için [proje şablonunun kurallarını](https://github.com/cigdemavci/ise-project-template/blob/main/AGENTS.md) izleyin.

## 5. TRACK-001 — Örtülme sonrası yeniden tanıma

Architect, süre sınırı ve eşleştirme toleransı için gerekçeli öneri hazırlar; insan eşikleri ve test oracle'ını koddan önce onaylar. Örnek eğitim kabul kriteri: tek, ayırt edilebilir sentetik nesne N=2 eksik kareden sonra tolerans içinde tekrar görünürse aynı ID korunur; N'den fazla eksik karede iz Lost olur; daha sonra görülen nesne yeni kimlik alır. Birden çok eşleşme belirsizse yanlış kimlik birleştirme yapılmaz, belirsizlik kaydedilir. N ve tolerans bu tutorial için örnek parametrelerdir, doğrulanmış performans sonuçları değildir.

```mermaid
stateDiagram-v2
  [*] --> Detected
  Detected --> Tracking: initialize
  Tracking --> Occluded: missing detection
  Occluded --> Tracking: valid association within budget
  Occluded --> Lost: timeout
  Lost --> [*]
```

| Test | Beklenen davranış |
|---|---|
| Normal takip | Görünür nesnenin ID'si değişmez |
| Bir ve iki eksik kare | Geçerli yeniden eşleşmede aynı ID |
| Üç eksik kare | Lost; eski ID otomatik diriltilmez |
| Belirsiz eşleşme | Kimlik birleştirme yerine açık belirsizlik |
| Algoritma değişimi | Mevcut Strategy regression beklentileri korunur |
| Kaynak sınırı | Süresi dolan izler temizlenir; sınırsız state birikmez |

Developer onaylı tasarıma göre küçük değişikliği ve yeni unit testleri yapar. Codex sınır durumları, ID continuity, güvenlik, state cleanup ve test oracle'ını bağımsız inceler. CI mevcut testleri ve insanın yeni kabul testlerini çalıştırır. Çalışma sonuçları gerçek komut/exit code ve SHA ile kaydedilir.

## 6. Agent interaction protocol

```yaml
task_id: TRACK-001
sender: architect
receiver: developer
inputs:
  specification: docs/specs/TRACK-001.md
  architecture: docs/adr/ADR-001.md
  approved_baseline_sha: null
preconditions:
  - human_design_approval
  - locked_test_baseline
required_outputs:
  - implementation
  - new_unit_tests
  - implementation_report
constraints:
  modify_locked_tests: false
  modify_ci_policy: false
  direct_merge: false
budget:
  max_wall_seconds: null
  max_tokens: null
  max_retries: null
  max_cost_usd: null
on_unconfigured_budget: do_not_start
acceptance:
  - contract_tests_pass
  - independent_review
  - human_approval
on_failure: stop_or_bounded_retry_then_escalate
```

Bu deklaratif örnek tek başına enforce edilmez. Gerçek SHA, sonlu bütçe ve izinler yürütmeden önce belirlenir. Reviewer'a immutable snapshot verilir; rapor yazma alanı kaynak koddan ayrılır. Agent'lar birbirlerine yapılandırılmış artifact aktarır, sadece sohbet mesajı değil.

## 7. Failure handling

| Olay | Sistem tepkisi |
|---|---|
| Test başarısız | Bütçe içinde developer'a dön, yeni SHA'yı yeniden doğrula |
| Mimari ihlal | Architect ve insan incelemesi |
| Güvenlik açığı | Merge engelle ve escalation |
| Model anlaşmazlığı | Bağımsız ek kanıt, gerekirse insan kararı |
| Eksik kanıt | INCONCLUSIVE |
| Yetkisiz işlem | Runtime engeli ve olay kaydı |
| Kaynak aşımı veya tekrarlı hata | Durdur ve insana yönlendir |

PASS yalnızca belirlenmiş kapsam için geçerlidir; model mutabakatı ispat değildir.

## 8. Continuous testing strategy

| Zamanlama | Product testing | Infrastructure testing |
|---|---|---|
| Her PR / main push | Unit/contract/regression, ilgili kalite kapıları | Test lock, risk ve provenance kontrolleri (olaya bağlı) |
| Nightly | Full regression, integration, static analysis | Harness smoke tests |
| Weekly | Mutation ve kapsamlı regresyon | Skill/role conformance, cross-model review, fault recovery |
| Monthly | Kalite ve performans trendi | Model karşılaştırması, kaynak ve ortak hata analizi |

Nightly/weekly/monthly önerilen planlardır, etkin workflow değildir. Projeye özgü komutlar, güvenli test ortamı, sonlu bütçe ve izinler tanımlanmadan otomatik çalıştırma başlatılmaz.

## 9. Model–capability evaluation

| Deney | Architect | Developer | Verifier |
|---|---|---|---|
| A | Antigravity | Claude Code | Codex |
| B | Claude Code | Codex | Antigravity |
| C | Codex | Antigravity | Claude Code |

Aynı görev, oracle, başlangıç SHA, bağımsız review ve bütçelerle karşılaştır. Geniş deneyde altı permütasyonu kullan. Model ailesi, sürümü, süre, maliyet, tekrar sayısı, defect recall, yanlış kabul/ret, ortak hata ve evidence completeness kaydet. Ölçülmemiş skor N/A'dır.

## 10. Öğrenme çıktıları ve teslim

Teslim: capability inventory, responsibility matrix ve ölçülmüş capability matrix; rol ve task contract; SRS/ADR/UML; kod diff; kilitli test baseline; CI logları; bağımsız V&V raporu; kaynak/izin kanıtı; nihai insan kararı. Agent'sız savunmada gereksinim → karar → kod → test → kanıt zincirini açıklayın.

İleri konular: agent interface design, state machine orchestration, separation of duties, observability, configuration management, GSN assurance case, fault injection, context integrity/drift, adaptive model selection ve human accountability.

Bu vaka tasarım ve öğrenci egzersizidir. TRACK-001 implementasyonu, yeni testler, model performansı ve runtime enforcement henüz doğrulanmamıştır. Mevcut starter ve CI politikaları değiştirilmez.

## TRACK-001 görev devrini okumak

TRACK-001 örneğinde mimar, gereksinim belgesi ile tasarım kararını geliştiriciye devreder. Geliştiricinin daha sonra ortaya çıkan bir hatayı uygulamadaki değişikliğe veya değişen beklentiye bağlayabilmesi için sabit bir temel sürüme ihtiyacı vardır.

Örnek sözleşmede temel sürümün SHA değeri ve bütçe sınırları boştur. Başlamadan önce onaylı sürümü belirtin ve sonlu sınırlar tanımlayın. YAML amaçlanan kontrolü tarif eder; kontrolün işlemesi çalıştırıcının ve depo izinlerinin bu kuralı uygulamasına bağlıdır.

Knight ve Leveson bağımsız geliştirilen programları incelemiştir. Bu alıştırmaya aktarabileceğimiz yöntemsel ders, iki inceleyicinin aynı hatalı varsayımı paylaşabilmesidir. Görüş birliğini kabul etmeden önce onaylı sürüme bağlı kanıtı isteyin.

```mermaid
sequenceDiagram
Mimar->>Gelistirici: Onaylı tasarım ve temel sürüm
Gelistirici->>Inceleyici: Sürüm ve test sonuçları
Inceleyici->>Insan: Kanıtlar ve açık sorunlar
```

[Knight & Leveson, An experimental evaluation of the assumption of independence in multi-version programming](https://doi.org/10.18130/V3P499)

[Video tracker ve ajan destekli geliştirme sisteminin yazılım mimarileri](video-tracker-system-architectures.md)
