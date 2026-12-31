# Tutorial — Capability-Based Agent Design, Skill Matrix and Continuous Assurance

[Turkish version](capability-based-agent-design-tutorial.md) · [Table of contents](../WIKI_TOC.en.md) · [Portable Agent Skills tutorial](portable-agent-skills-tutorial.en.md)

**Goal:** Decompose software engineering work into required capabilities, construct skill matrices, assign independent roles and permissions, and integrate agents into an evidence-based CI workflow. This optional module does not replace AGENTS.md, locked tests or mandatory CI gates.

## 1. Define capabilities before choosing models

An agent is a model combined with a role, skills, tools, context, permissions, execution budget and acceptance criteria. Define the task and required capabilities first; then select the model, tools and skills. A vendor label is not a capability or permission.

| Capability | Observable output | Example evaluation |
|---|---|---|
| Requirements engineering | Acceptance criteria and traceable spec | Detect missing/conflicting requirements |
| Architecture design | Alternatives, ADR and trade-offs | Constraint satisfaction and rationale |
| Implementation | Approved code change | Independent tests and diff compliance |
| Verification | Evidence-linked review findings | Defect detection and false decisions |
| Validation | Intended-use assessment | Acceptance criteria and fitness for purpose |
| Security review | Threat model and findings | Detect seeded synthetic security defects |
| Resource auditing | Budget and execution evidence | Detect limits exceeded or missing telemetry |

## 2. Construct an agent skill matrix

P = primary responsibility, S = support, R = independent review, — = unassigned. This is a responsibility matrix, not a measured capability ranking.

| Skill | Architect | Developer | Verifier | Deterministic CI |
|---|:---:|:---:|:---:|:---:|
| Requirements, ADR, architecture | P | S | R | — |
| Threat modeling | P | S | R | — |
| Implementation, refactoring | — | P | R | — |
| Unit test generation | S | P | R | — |
| Contract test proposal | P | — | R | — |
| Validation | P | S | R | — |
| Regression, static review | S | S | P | — |
| Security verification | S | — | P | — |
| Traceability | P | S | R | — |
| Resource auditing | S | S | P | — |
| Test execution, quality gates, test lock | — | — | R | P |
| Evidence aggregation | S | S | P | S |

Humans write/approve locked contract, regression and negative tests. Agents must not modify them. Humans retain responsibility for requirements, critical design approval and final acceptance.

### 2.1 Evidence-based capability matrix

Use identical tasks, artifact revisions, acceptance criteria and budgets. Record trial count, verified success rate, observed failure types and evidence references in each cell. Use N/A for unmeasured capabilities; do not invent scores.

| Model/platform and version | Architecture | Implementation | Verification | Cost / verified task |
|---|---|---|---|---|
| Antigravity / selected model | N/A | N/A | N/A | N/A |
| Claude Code / selected model | N/A | N/A | N/A | N/A |
| Codex / selected model | N/A | N/A | N/A | N/A |

Run a small pilot first. Assign roles according to measured task fit, assurance needs and budget; do not count a same-family reviewer as different-family evidence.

## 3. Role contracts and permission matrix

Initial hypothesis: Antigravity as Architect, Claude Code as Developer, Codex as Independent Verifier. This is not a claim of model superiority. Record actual model family and version.

| Permission | Architect | Developer | Verifier |
|---|:---:|:---:|:---:|
| Read source | Yes | Yes | Yes |
| Propose spec/ADR | Yes | Yes | Yes |
| Modify approved source | No | Yes | No |
| Write new unit tests | No | Yes | No |
| Modify locked tests or CI policy | No | No | No |
| Run isolated tests | Yes | Yes | Yes |
| Produce separate report | Yes | Yes | Yes |
| Final acceptance or direct main write | No | No | No |

Example declarative role contract (training template, not enforced at runtime):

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

Enforce boundaries with sandboxing, tool permissions, Git access, branch protection and harness controls. YAML and Markdown are not security boundaries.

## 4. Place agents in the workflow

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

Reviewers inspect immutable artifacts independently. Bind CI and review to the same SHA. Failed or missing required evidence prevents merge. Repeat verification for the new artifact SHA after each retry. Model agreement alone is not proof.

## 5. Continuous assurance plan

The existing [CI template](https://github.com/cigdemavci/ise-project-template/blob/main/docs/ci/assurance-gates.yml) is event-driven for pull requests and main pushes. Verify activation in each project. The following is a proposed schedule, not an activated workflow.

| Frequency | Proposed checks | Executor |
|---|---|---|
| PR / main push | Existing test suite and event/risk-dependent gates | GitHub Actions |
| Nightly | Regression, integration, static analysis, dependency audit | Project CI |
| Weekly | Cross-model review, mutation, role/skill conformance, fault recovery | Harness + CI |
| Monthly | Model comparison, costs, common errors and policy review | Researcher + harness |

Do not launch scheduled workflows until project-specific commands and finite budgets are configured. Distinguish schedule proposals from implemented enforcement.

## 6. Exercise and experiment

1. Choose a synthetic development task, human-authored spec and test oracle.
2. Identify capabilities; version the skill matrix and three role contracts in Git.
3. Configure platform adapters; record actual model/version, permissions, budget and skill revision.
4. Run architect, developer and verifier in separate sessions. Verify that the reviewer cannot write the artifact or merge in a safe test environment.
5. Collect CI evidence; justify PASS / FAIL / INCONCLUSIVE and submit for human decision.
6. Rotate assignments: A = Gemini/Claude/Codex, B = Claude/Codex/Gemini, C = Codex/Gemini/Claude (architect/developer/verifier). Use all six permutations for a broader study.
7. Evaluate skill discovery, role conformance, permission denial, budget exhaustion, failure recovery, structured reporting, context drift and repeated execution. Record observed violations and missing telemetry.

## 7. Deliverables and assessment

- Capability inventory, responsibility skill matrix, evidence-based capability matrix, role contracts and permission matrix.
- Git SHA, spec/ADR, test results, independent review report and human decision.
- Measured success, false acceptance/rejection, common errors, time, available token/cost telemetry and uncertainty.
- Scheduled test plan and evidence of which checks are actually active.
- Brief agent-free defense: why these capabilities and permissions for each role? What changes when the model changes?

Use synthetic or explicitly approved material only. This module proposes a capability-based agent design exercise; model performance and runtime enforcement have not yet been validated.

## Role design

A capability describes the work a role can perform. A permission identifies an action it can take on an artifact. A developer may be capable of reviewing a test while the role contract reserves approval for an independent reviewer.

Read each matrix row as a design decision. For a test change, identify who proposes it, which baseline the reviewer receives and who can approve the result. Record any missing permission separately from missing technical skill.

Parasuraman and colleagues distinguish automation of analysis, decision selection and action. Apply that distinction to the matrix: a role allowed to recommend a change need not have authority to execute it.

```mermaid
classDiagram
Role --> Capability
Role --> Permission
Permission --> Artifact
```

[Parasuraman, Sheridan & Wickens (2000), A model for types and levels of human interaction with automation](https://doi.org/10.1109/3468.844354)

## Next tutorial — End-to-end example

[Multi-Agent SDLC Case Study: Video Tracking](multi-agent-sdlc-case-study.en.md) — apply the capability matrix to a development task, artifact handoffs and CI workflows.
