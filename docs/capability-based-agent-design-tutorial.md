# Tutorial — Capability-Based Agent Design, Skill Matrix ve Continuous Assurance

[English version](capability-based-agent-design-tutorial.en.md) · [Ana dizin](../WIKI_TOC.md) · [Portable Agent Skills tutorial](portable-agent-skills-tutorial.md)

**Amaç:** Yazılım mühendisliği görevlerini gerekli kabiliyetlere ayırmak, ölçülebilir bir skill matrix oluşturmak, roller ile yetkileri ayırmak ve bağımsız agent'ları kanıt temelli CI akışına yerleştirmek. Bu isteğe bağlı eğitim modülüdür; mevcut AGENTS.md, kilitli testler ve zorunlu CI politikaları değişmez.

## 1. Model seçmeden önce kabiliyetleri tanımla

Bir agent, yalnızca bir LLM değildir. Agent tasarımı; model, rol, skill, araçlar, bağlam, izinler, yürütme bütçesi ve kabul kriterlerinden oluşur. **Önce görevi ve gerekli kabiliyeti belirle; sonra modeli, araçları ve skill'leri seç.** Model markasını kabiliyet veya yetki ile eşitleme.

| Kabiliyet | Ölçülebilir çıktı | Örnek değerlendirme |
|---|---|---|
| Requirements engineering | Kabul kriterleri ve izlenebilir spec | Eksik/çelişkili gereksinimleri tespit etme |
| Architecture design | Alternatifler, ADR, trade-off | Kısıtlara uyum ve karar gerekçesi |
| Implementation | Onaylı kod değişikliği | Bağımsız test başarısı ve diff uygunluğu |
| Verification | Kanıta bağlı review bulguları | Hata yakalama, yanlış kabul/ret |
| Validation | Kullanım senaryosu değerlendirmesi | Kabul kriterleri ve amaç uyumu |
| Security review | Tehdit modeli ve bulgular | Sentetik güvenlik hatası yakalama |
| Resource auditing | Bütçe ve yürütme kanıtı | Limit ihlali tespiti ve eksik telemetri |

## 2. Agent skill matrix oluştur

P = birincil sorumluluk, S = destek, R = bağımsız inceleme, — = atanmadı. Bu bir **sorumluluk matrisi**, ölçülmüş performans tablosu değildir.

| Skill | Architect | Developer | Verifier | Deterministik CI |
|---|:---:|:---:|:---:|:---:|
| Requirements, ADR, architecture | P | S | R | — |
| Threat modeling | P | S | R | — |
| Implementation, refactoring | — | P | R | — |
| Unit test generation | S | P | R | — |
| Contract test önerisi | P | — | R | — |
| Validation | P | S | R | — |
| Regression, static review | S | S | P | — |
| Security verification | S | — | P | — |
| Traceability | P | S | R | — |
| Resource auditing | S | S | P | — |
| Test execution, quality gates, test lock | — | — | R | P |
| Evidence aggregation | S | S | P | S |

Kilitli sözleşme, regresyon ve negatif testleri insan yazar/onaylar; agent'lar değiştiremez. İnsan, gereksinim ve kritik tasarım onayı ile nihai kabulden sorumludur.

### 2.1 Kabiliyet ölçüm matrisi

Aynı görev, artifact revision, kabul kriteri ve bütçe kullan. Her hücreye tekrar sayısını, doğrulanmış başarı oranını, gözlenen hata tipini ve kanıt referansını kaydet. Ölçülmemiş hücreye N/A yaz; tahmini skor verme.

| Model/platform ve sürüm | Architecture | Implementation | Verification | Cost / verified task |
|---|---|---|---|---|
| Antigravity / seçilen model | N/A | N/A | N/A | N/A |
| Claude Code / seçilen model | N/A | N/A | N/A | N/A |
| Codex / seçilen model | N/A | N/A | N/A | N/A |

Önce küçük bir pilot ile gözlem topla. Daha sonra rol atamasını ölçülmüş görev uyumu, güvence gereksinimi ve bütçeye göre yap; aynı model ailesinden bir reviewer'ı farklı aile kanıtı olarak sayma.

## 3. Rol sözleşmesi ve yetki matrisi

Başlangıç hipotezi: Antigravity = Architect; Claude Code = Developer; Codex = Independent Verifier. Bu sabit model üstünlüğü iddiası değildir. Gerçek model ailesi ve sürümünü kaydet.

| Yetki | Architect | Developer | Verifier |
|---|:---:|:---:|:---:|
| Kaynak kod okuma | Evet | Evet | Evet |
| Spec/ADR önerme | Evet | Evet | Evet |
| Onaylı kaynak kodu değiştirme | Hayır | Evet | Hayır |
| Yeni unit test yazma | Hayır | Evet | Hayır |
| Kilitli test / CI politikası değiştirme | Hayır | Hayır | Hayır |
| İzole ortamda test çalıştırma | Evet | Evet | Evet |
| Ayrı rapor üretme | Evet | Evet | Evet |
| Nihai kabul / main'e doğrudan yazma | Hayır | Hayır | Hayır |

Örnek deklaratif rol sözleşmesi (eğitim şablonu; runtime tarafından henüz uygulanmaz):

```yaml
role: independent-verifier
skills:
  - verification-engineer
  - security-reviewer
  - resource-auditor
inputs:
  - approved_spec
  - immutable_artifact_sha
  - ci_evidence
permissions:
  reviewed_source_write: false
  isolated_report_write: true
  merge: false
budget:
  max_wall_seconds: null
  max_tokens: null
  max_retries: null
  max_cost_usd: null
on_unconfigured_budget: do_not_start
on_budget_exhaustion: stop_and_escalate
output: structured_evidence_report
```

Gerçek sınırları sandbox, araç izinleri, Git erişimi, branch protection ve harness enforce etmelidir. YAML veya Markdown tek başına güvenlik sınırı değildir.

## 4. Agent'ları iş akışına yerleştir

```mermaid
flowchart TD
  H[Human requirements] --> A[Architect: spec and ADR]
  A --> G[Human design and locked test approval]
  G --> D[Developer: approved implementation]
  D --> V[Independent verifier]
  D --> C[Deterministic CI]
  V --> E[Evidence decision]
  C --> E
  E -->|FAIL and budget remains| D
  E -->|Missing evidence or exhausted budget| X[Human escalation]
  E -->|Scoped PASS| F[Human acceptance and archive]
```

Reviewer, immutable artifact üzerinde çalışır; ilk değerlendirme bağımsızdır. CI ve review aynı SHA'ya bağlanır. FAIL veya eksik zorunlu kanıt ile merge yapılmaz. Her retry sonrasında yeni artifact SHA için doğrulama yeniden çalışır. Model mutabakatı tek başına doğruluk kanıtı değildir.

## 5. Continuous assurance planı

Mevcut [CI şablonu](https://github.com/cigdemavci/ise-project-template/blob/main/docs/ci/assurance-gates.yml) PR ve main push olaylarına dayalıdır. Kurulumun her projede etkin olduğunu kontrol et. Aşağıdaki periyotlar örnek hedef plandır; scheduled workflow etkinleştirilmiş değildir.

| Periyot | Önerilen kontroller | Executor |
|---|---|---|
| PR / main push | Mevcut test suite ve olaya/risk sınıfına bağlı kapılar | GitHub Actions |
| Nightly | Regresyon, integration, static analysis, dependency audit | Project CI |
| Weekly | Cross-model review, mutation, role/skill conformance, fault recovery | Harness + CI |
| Monthly | Model karşılaştırması, maliyet, ortak hatalar ve politika incelemesi | Araştırmacı + harness |

Projeye özgü test komutları ve süre/hesaplama bütçeleri belirlenmeden scheduled workflow başlatma. Plan ile gerçekten çalışan enforcement'ı ayrı raporla.

## 6. Uygulama ve deney

1. Sentetik bir geliştirme görevi seç; insan tarafından yazılmış spec ve test oracle hazırla.
2. Kabiliyetleri belirle, skill matrix ve üç rol sözleşmesini Git'te versiyonla.
3. Platform adaptörlerini ayarla; gerçek model/sürüm, araç izinleri, bütçe ve skill revision kaydet.
4. Ayrı oturumlarda architect, developer ve verifier rollerini çalıştır. Reviewer'ın artifact yazma ve merge yetkisi olmadığını güvenli test ortamında doğrula.
5. CI kanıtını topla; PASS / FAIL / INCONCLUSIVE kararını gerekçelendir ve insana sun.
6. Rol atamalarını değiştir: A = Gemini/Claude/Codex, B = Claude/Codex/Gemini, C = Codex/Gemini/Claude (architect/developer/verifier sırasıyla). Daha kapsamlı deney için altı permütasyonu kullan.
7. Skill discovery, role conformance, izin reddi, bütçe aşımı, hata kurtarma, yapılandırılmış rapor, context drift ve tekrarlı yürütme senaryolarını değerlendir. Gerçek ihlal veya eksik telemetriyi saklama.

## 7. Teslim ve başarı ölçütleri

- Capability inventory, responsibility skill matrix, evidence-based capability matrix, role contracts ve permission matrix.
- Git SHA, spec/ADR, test sonuçları, bağımsız review raporu ve insan kararı.
- Ölçülmüş başarı, yanlış kabul/ret, ortak hata, süre, mevcut token/maliyet telemetrisi; belirsizlik ve eksik veri.
- Periyodik test planı ve hangi kontrollerin gerçekten etkinleştirildiğini gösteren kanıt.
- Kısa agent'sız savunma: neden bu role bu skill ve yetkileri atadın? Model değişirse ne değişir?

Yalnızca sentetik veya paylaşımı onaylanmış materyal kullan. Bu modül, kabiliyet temelli agent tasarımını öğretmek için önerilen bir protokoldür; model performansı veya çalışan runtime enforcement henüz doğrulanmamıştır.

## Rol tasarımı

Kabiliyet, bir rolün yapabileceği işi tanımlar. Yetki ise belirli bir çıktı üzerinde izin verilen eylemi gösterir. Geliştirici bir testi inceleyebilecek beceriye sahip olsa bile rol sözleşmesi onayı bağımsız inceleyiciye bırakabilir.

Matrisin her satırını bir tasarım kararı olarak okuyun. Bir test değişikliğini kimin önerdiğini, inceleyicinin hangi temel sürümü aldığını ve sonucu kimin onaylayabildiğini belirleyin. Eksik yetkiyi eksik teknik beceriden ayrı kaydedin.

Parasuraman ve arkadaşları analiz, karar seçimi ve eylemin otomasyonunu ayırır. Bunu matrise uyguladığınızda, değişiklik önerme yetkisinin neden uygulama yetkisi gerektirmediğini açıklayabilirsiniz.

```mermaid
classDiagram
Rol --> Kabiliyet
Rol --> Yetki
Yetki --> Cikti
```

[Parasuraman, Sheridan & Wickens (2000), A model for types and levels of human interaction with automation](https://doi.org/10.1109/3468.844354)

## Sonraki tutorial — Uçtan uca örnek

[Multi-Agent SDLC Case Study: Video Tracking](multi-agent-sdlc-case-study.md) — kabiliyet matrisini gerçek bir geliştirme görevi, artifact handoff ve CI iş akışına uygula.
