# Agent Destekli SDLC — Görsel Mimari, UML Diyagramları, Bağımlılıklar ve İş Akışları

> **Dr. Çiğdem Avcı Research Lab** · TOBB ETÜ Bilgisayar Mühendisliği Bölümü  
> **Kapsam:** `github.com/cigdemavci` üzerindeki tüm Agent Destekli SDLC güvence altyapısı (v3.4 uyumlu)  
> **Hızlı Başlangıç:** Öğrenciler için tek sayfalık özet → [**Öğrenci Hızlı Başlangıç Kılavuzu (`student-quickstart.md`)**](student-quickstart.md)

Bu belge, laboratuvarımızda kullanılan **Agent Destekli Yazılım Geliştirme Yaşam Döngüsü (Agent-Assisted SDLC)** mimarisini, depo/betik bağımlılıklarını ve uçtan uca iş akışlarını **5 standart UML / süreç diyagramıyla** görselleştirir. Tüm diyagramlar GitHub üzerinde yerel (vektörel) olarak çizilir ve doğrudan ders/toplantı sunumlarında kullanılabilir.

---


## UML — Türkçe / English

### Türkçe

Kesikli oklar CI bileşeninin kullandığı doğrulama bileşenlerine yönelir. Aktivite görünümü insan incelemeli PR yolunu ve düzeltme döngülerini gösterir.

![Bileşen diyagramı](uml/component.tr.svg)

[Bileşen diyagramı · PlantUML](uml/component.tr.puml)

![Aktivite diyagramı](uml/activity.tr.svg)

[Aktivite diyagramı · PlantUML](uml/activity.tr.puml)

### English

Dashed arrows point from the CI component to the verification components it uses. The activity view follows a human-reviewed pull request, including revision loops.

![Component diagram](uml/component.en.svg)

[Component diagram · PlantUML](uml/component.en.puml)

![Activity diagram](uml/activity.en.svg)

[Activity diagram · PlantUML](uml/activity.en.puml)


## 1. GitHub Ekosistemi ve Bileşen Bağımlılık Diyagramı (UML Component & Dependency)

Aşağıdaki diyagram `github.com/cigdemavci` hesabındaki tüm açık repoların ve `ise-project-template` içindeki kural, hook, CI kapısı ve politika dosyalarının birbirine nasıl bağımlı olduğunu gösterir:

```mermaid
flowchart TB
    subgraph Portal["GitHub Vitrin ve Egitim Katmani"]
        PROF["cigdemavci Profil README"]
        HB["ise-lab-handbook - Rehber, 5 Lab ve Bolum 8 Rubrigi"]
        D1["agent-sdlc-assurance-demonstrator - Canli SDLC Demo"]
        D2["ise-infrastructure-demonstrator - 3 Arastirma Hatti Demo"]
        D3["research-lab-demonstrator - ECAGP, 6G O-RAN, ClinAssure"]
    end

    subgraph Template["ise-project-template - Tek Tikla Proje Sablonu"]
        AGENTS["AGENTS.md - Tek Kaynak Kurallar"]
        ADAPT["Arac Adaptorleri: GEMINI.md, CLAUDE.md, .codex/config.toml"]
        HOOKS["Yerel Hook ve Sandbox: .agents/hooks.json, .claude/settings.json"]
        GITHOOK[".githooks/prepare-commit-msg - Koken Trailer Uretici"]

        subgraph Policies["Politika ve Sablonlar - CODEOWNERS Korumali"]
            ALLOW[".github/allowed-packages.txt"]
            EXCL["docs/policy/excluded-mutants.md"]
            TPL["docs/templates: Spec, ADR, GSN, Rubric"]
            OWN[".github/CODEOWNERS + Branch Protection"]
        end

        subgraph CIGates["Baglayici CI Kapilari - assurance-gates.yml"]
            RISK["classify_risk.py - Yol + Anlamsal Yukseltici"]
            SEC["scan_secret_content.py - Gomulu Anahtar Tarama"]
            LOCK["check_test_lock.py - D1 Test-Diff Kilidi"]
            DEPS["check_dependencies.py - Slopsquatting Kapisi"]
            PROV["verify_provenance_trailer.py - Koken ve D4 Farkli Aile"]
            MUT["run_diff_mutation.py - Sn2/D2 AST Mutation"]
            ORD["check_commit_order.py - D3 Testler Koddan Once"]
        end

        subgraph Analytics["Olcum, Eval ve Arastirma Katmani"]
            DRIFT["check_cumulative_drift.py - 14g %35 Suruklenme"]
            SCHED["scheduled-audits.yml - Haftalik Drift + Aylik FN Denetimi"]
            EVAL["run_pass_k_eval.py - Bolum 4 pass^k Eval"]
            METRICS["collect_sdlc_metrics.py - Bolum 6 Oncu/Geride Kalan"]
            APPH["cross-family-critic.yml + analyze_appendix_h.py - Ek H"]
        end
    end

    STU["Ogrenci Proje Reposu - Use this template"]

    PROF --> HB
    PROF --> D1
    PROF --> D2
    PROF --> D3
    HB --> STU
    Template -. "Use this template" .-> STU

    AGENTS --> ADAPT
    ADAPT --> HOOKS
    GITHOOK --> PROV
    GITHOOK --> DRIFT
    GITHOOK --> METRICS

    ALLOW --> DEPS
    EXCL --> MUT
    TPL --> RISK
    OWN --> CIGates

    RISK -->|"Orta veya Yuksek Risk"| MUT
    RISK -->|"Yuksek Risk"| ORD
    RISK -->|"risk-classification.json"| SCHED
    DRIFT --> SCHED
    PROV --> APPH
```

---

## 2. Uçtan Uca Agent Destekli SDLC Süreci (UML Activity / Process Flow)

Bir özelliğin veya araştırma görevinin fikirden üretime ve geri besleme döngüsüne kadar izlediği **7 aşamalı zorunlu süreç**:

```mermaid
flowchart TD
    S0(["Baslangic: Yeni Gorev ve Temiz Dal / Oturum"])
    S1["1. Spec Dondurma - docs/templates/spec-template.md"]
    S2["2. Kilitli Testleri Koddan Once Yaz ve Commit Et - D3"]
    S3{"3. Risk Sinifi Nedir?"}

    L1["Dusuk Risk: Otonom Agent Modu"]
    M1["Orta Risk: Onayli Duzenleme + Bagimlilik Kontrolu"]
    H1["Yuksek Risk: Once Plan Modu + ADR + GSN/Defeater D1-D5"]

    S4["4. Agent Gelistirme - Yerel Hook ve Sandbox Hizli Geri Bildirim"]
    S5["5. Commit + Koken Trailer - prepare-commit-msg + gitsign"]
    S6["6. Baglayici CI Kapilari - Secret, D1 Test Kilidi, Deps, D4 Koken, Sn2 Mutation, D3 Sira"]
    G_CI{"CI Tum Kapilar Yesil mi?"}

    S7["7. Ek H Salt-Okunur Farkli Aile Elestirmen - Sn4 Yardimci Kanit"]
    S8["8. Insan / CODEOWNERS Incelemesi + 3-5 dk Agentsiz Sozlu Savunma"]
    G_HUM{"Insan Onayi ve Anlama Borcu Temiz mi?"}

    S9["9. Merge + Canary / Izleme"]
    G_OPS{"Operasyonel Hata / Regresyon Var mi?"}
    RB["Once Geri Al - Rollback First"]
    RULE["Kok Nedeni Kurala Donustur: AGENTS.md, Spec veya CI Guncelle"]
    DONE(["Basarili Teslim + Donemlik SDLC Metrik Kaydi"])

    S0 --> S1 --> S2 --> S3
    S3 -->|"UI / Dokuman"| L1 --> S4
    S3 -->|"Is Mantigi / Lockfile"| M1 --> S4
    S3 -->|"Auth / Odeme / CI / Ag / PII"| H1 --> S4

    S4 --> S5 --> S6 --> G_CI
    G_CI -->|"Hayir: Ihlal Duzelt"| S4
    G_CI -->|"Evet"| S7 --> S8 --> G_HUM
    G_HUM -->|"Hayir: Revizyon"| S4
    G_HUM -->|"Evet"| S9 --> G_OPS
    G_OPS -->|"Evet"| RB --> RULE --> S1
    G_OPS -->|"Hayir"| DONE
```

---

## 3. Aktörler Arası PR ve Güvence Etkileşimi (UML Sequence Diagram)

Öğrenci, Üretici Agent (A), Yerel Hook/Sandbox, Bağlayıcı GitHub Actions CI, Farklı Aile Eleştirmen Agent (B) ve Danışman/CODEOWNERS arasındaki zaman sıralı etkileşim:

```mermaid
sequenceDiagram
    autonumber
    actor Stu as Ogrenci (Insan)
    participant AgA as Uretici Agent (A)
    participant Loc as Yerel Hook / Sandbox
    participant CI as GitHub Actions (Baglayici CI)
    participant AgB as Elestirmen Agent (B - Farkli Aile)
    actor Adv as Danisman / CODEOWNERS

    Stu->>Stu: Spec yaz ve tests/contract + negative testlerini ilk commit yap (D3)
    Stu->>AgA: Temiz oturumda gorevi ver (1 gorev = 1 oturum)
    AgA->>Loc: Dosya duzenleme / komut cagrisi

    alt Kilitli test veya .env erisimi
        Loc-->>AgA: DENY (exit 2 - fail-closed hizli engel)
    else Normal src/ duzenlemesi
        Loc-->>AgA: ALLOW
    end

    Stu->>CI: Dal push + PR ac (Model-ID & Provenance trailer ile)
    CI->>CI: classify_risk.py + scan_secret_content.py
    CI->>CI: check_test_lock.py (D1) + check_dependencies.py
    CI->>CI: verify_provenance_trailer.py (D4)
    CI->>CI: Orta/Yuksek ise run_diff_mutation.py (Sn2/D2)
    CI->>CI: Yuksek ise check_commit_order.py (D3)

    alt Herhangi bir CI kapisi basarisiz (or. sed -i veya git mv baypasi)
        CI-->>Stu: KIRMIZI - Merge kilitli (Step Summary ile tam rapor)
        Note over Stu,CI: PR aciklamasi duzenlenirse 'edited' olayi CI'i yeniden calistirir
    else Tum deterministik CI kapilari YESIL
        CI->>AgB: Salt-okunur diff gonder (Ek H - PR onaylayamaz)
        AgB-->>Adv: Yapilandirilmis JSON bulgu yorumu (Sn4 yardimci kanit)
        Stu->>Adv: 3-5 dk agentsiz sozlu savunma + ADR/GSN sunumu
        Adv->>CI: CODEOWNERS onayi -> Merge
    end

    Note over Stu,Adv: Mesru kilitli test guncellemesi: CI kirmizi kalir; CODEOWNERS incelemesi sonrasi yalnizca Danisman Ruleset Bypass ile birlestirir.
```

---

## 4. Pull Request Yaşam Döngüsü Durum Makinesi (UML State Diagram)

Bir PR'ın hangi durumlardan geçtiğini ve hangi olaylarla geri döndüğünü gösteren durum diyagramı:

```mermaid
stateDiagram-v2
    [*] --> SpecFrozen : Spec ve kabul kriterleri donduruldu
    SpecFrozen --> LockedTestsCommitted : Kilitli testler ilk commit (D3)
    LockedTestsCommitted --> AgentImplementation : Temiz oturumda gelistirme

    AgentImplementation --> LocalBlocked : Hook / Sandbox engeli (.env veya kilitli test)
    LocalBlocked --> AgentImplementation : Kurala uygun yeniden duzenleme

    AgentImplementation --> CIRunning : Push / PR acildi veya PR edited
    CIRunning --> CIRejected : D1 / D2 / D3 / D4 / Secret / Paket ihlali
    CIRejected --> AgentImplementation : Duzeltme commit veya PR aciklama guncelleme

    CIRejected --> AdvisorBypassMerge : Mesru kilitli test degisikligi + CODEOWNERS + Ruleset Bypass
    CIRunning --> CrossFamilyReview : Tum deterministik CI kapilari yesil

    CrossFamilyReview --> HumanDefenseReview : Sn4 yorumu eklendi (salt-okunur)
    HumanDefenseReview --> RevisionRequired : Anlama borcu veya mimari eksik
    RevisionRequired --> AgentImplementation : Revizyon

    HumanDefenseReview --> MergedCanary : Onay + Merge
    AdvisorBypassMerge --> MergedCanary

    MergedCanary --> RollbackFirst : Canary hata orani esigi asti
    RollbackFirst --> RuleUpdated : Kok neden AGENTS.md / Spec / CI kuralina donustu
    RuleUpdated --> SpecFrozen

    MergedCanary --> StableRelease : Izleme penceresi temiz
    StableRelease --> [*]
```

---

## 5. Güvence, Kanıt ve Ölçüm Alan Modeli (UML Class Diagram)

Kılavuzdaki kavramsal varlıkların (`PullRequest`, `RiskClassification`, `ProvenanceTrailer`, `GSNArgument`, `Defeater`, `PassKEval`, `CompetencyRubric`) ilişkileri:

```mermaid
classDiagram
    class PullRequest {
        +int number
        +string branch
        +string prBody
        +string specRef
        +string riskLevel
        +bool mergeAllowed
    }

    class RiskClassification {
        +string level
        +string[] pathReasons
        +string[] semanticEscalators
        +bool enforcesHighRiskBody
        +exportJsonArtifact()
    }

    class ProvenanceTrailer {
        +string provenanceTag
        +string agentHarness
        +string modelId
        +string contextRef
        +string verification
        +bool signatureVerified
        +detectModelFamily()
    }

    class DeterministicGateSuite {
        +bool secretContentClean
        +bool testDiffLockClean
        +bool dependenciesAllowed
        +bool commitOrderTestsFirst
        +float diffMutationScore
    }

    class GSNArgument {
        +string topClaimG0
        +string contextC0
        +string strategyS0
        +string[] subClaims
        +bool allDefeatersRefuted()
    }

    class Defeater {
        +string id
        +string targetEvidence
        +string refutationEvidence
        +bool isDeterministic
        +bool refuted
    }

    class CrossFamilyCritic {
        +string criticModelFamily
        +bool readOnlyOnly
        +json structuredFindings
    }

    class PassKEvalReport {
        +int taskCount
        +int kTrials
        +float passAt1
        +float passAtK
        +float passPowK
        +float outputVariance
        +bool passesBaselineGate()
    }

    class CompetencyRubric {
        +int securityScore
        +int verificationScore
        +int contextScore
        +int evalScore
        +int governanceScore
        +int provenanceScore
        +bool passedAgentFreeDefense
    }

    PullRequest "1" --> "1" RiskClassification : classified by
    PullRequest "1" --> "1..*" ProvenanceTrailer : records
    PullRequest "1" --> "1" DeterministicGateSuite : gated by
    PullRequest "1" --> "0..1" GSNArgument : required on HIGH risk
    PullRequest "1" --> "0..1" CrossFamilyCritic : advisory Sn4
    PullRequest "1" --> "0..1" CompetencyRubric : evaluated with
    GSNArgument "1" *-- "5" Defeater : tracks D1..D5
    DeterministicGateSuite ..> Defeater : refutes D1, D2, D3
    ProvenanceTrailer ..> Defeater : refutes D4
    CrossFamilyCritic ..> ProvenanceTrailer : checks family != producer
    PassKEvalReport ..> PullRequest : gates model/AGENTS.md updates
```

---

## 6. Kritik Bağımlılık Matrisi ("Bu Parça Eksikse Ne Bozulur?")

| Bileşen | Bağımlı Olduğu Önkoşul | Eksik Olursa Ne Olur? |
| :--- | :--- | :--- |
| **Tüm CI Kapıları** | `docs/ci/assurance-gates.yml` → `.github/workflows/assurance-gates.yml` + Branch Protection | CI hiç tetiklenmez; yerel hook `sed -i` ile atlanabilir, koruma bağlayıcı olmaz. |
| **CODEOWNERS Koruması** | `.github/CODEOWNERS` içinde repoda **yazma yetkili** danışman + *Require review from Code Owners* | Kilitli test ve CI/hook dosyaları onaysız değiştirilebilir. |
| **Meşru Kilitli Test Güncellemesi** | GitHub Ruleset **Bypass list** (yalnızca danışman) | CI kilitli testte her zaman kırmızı kaldığı için gerçek spec güncellemeleri merge edilemez. |
| **Kümülatif Sürüklenme & SDLC Metrikleri** | `.githooks/prepare-commit-msg` (köken trailer'ları) | Commit'ler `untagged` kalır; agent kaynaklı satır oranı ve köken kırılımı ölçülemez. |
| **`D2` Mutation Kapısı** | `src/**/*.py` değişikliği + `docs/policy/excluded-mutants.md` | Zayıf testler fark edilmez; eşdeğer mutantlar kayıt altına alınamaz. |
| **`D3` Commit Sırası Kapısı** | Yüksek riskte testlerin `src/` kodundan *önce* ayrı commit edilmesi | Test ve kod aynı hatalı spec yorumundan türeyebilir; CI `D3 İHLALİ` verir. |
| **`D4` Farklı Aile Eleştirmen (`Sn4`)** | Üretici `Model-ID` ≠ eleştirmen model ailesi | Aynı aileden inceleme yalnızca bağlam bağımsızlığı sağlar; `D4` başarısız olur. |
| **Anlama Borcu Koruması** | 3–5 dk agent'sız sözlü savunma + [Bölüm 8 Rubriği](../rubric/competency-rubric-tr.md) | CI yeşil olsa bile öğrencinin açıklayamadığı AI kodu projeye girer. |
