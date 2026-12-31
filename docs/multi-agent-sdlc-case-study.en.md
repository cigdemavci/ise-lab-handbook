# Tutorial — Capability-Driven Multi-Agent Software Engineering: End-to-End Case Study

[Turkish version](multi-agent-sdlc-case-study.md) · [Table of contents](../WIKI_TOC.en.md) · [Capability-Based Agent Design](capability-based-agent-design-tutorial.en.md) · [Video Tracking Workshop](../labs/video-tracking-workshop.en.md)

## 1. System and scope

Use the existing synthetic fruit-tracking starter, which illustrates Canny/Sobel Strategy, DescriptorPool Flyweight and EventBus Observer. This case study proposes a new feature, TRACK-001: retain object identity after temporary occlusion. Do not assume that the starter already implements it. No real camera, personal data or external service is needed. Run the baseline using the [workshop guide](../labs/video-tracking-workshop.en.md).

```mermaid
flowchart LR
  I[Synthetic video] --> D[Detection strategy]
  D --> T[Tracker and association]
  T --> E[Event bus]
  E --> J[JSONL evidence]
  T --> O[Annotated video]
```

## 2. Capability decomposition and responsibility matrix

P: primary, S: support, R: independent review, A: human approval, —: unassigned. This is an organizational design, not measured model performance.

| Capability | Antigravity / Architect | Claude Code / Developer | Codex / Verifier | CI | Human |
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

Platform assignments are examples. Record the actual model family and version. Humans retain responsibility for requirements, critical design approval, locked tests and final acceptance.

## 3. Role cards

| Role | Input | Output | Boundary |
|---|---|---|---|
| Architect (Antigravity) | Problem and existing design | Spec, UML, ADR, interfaces | No source edits; proposals require approval |
| Developer (Claude Code) | Approved spec, ADR, test baseline | Code, new unit tests, build evidence | Cannot modify locked tests or CI policies |
| Independent Assurance Engineer (Codex) | Immutable artifact SHA, spec, CI evidence | V&V, security and test adequacy reports | Cannot edit reviewed artifact or merge |
| Deterministic CI | Commit and test config | Test results, exit codes, quality gates | Independent of model decisions |
| Human Researcher | Requirements, ADR and evidence | Approval, rejection, escalation | No acceptance with failed/missing mandatory evidence |

## 4. SDLC and workflows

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

CI runs throughout development when configured PR/push events occur, not only at the end. Every correction yields a new SHA and requires fresh relevant review and CI evidence.

| SDLC phase / workflow | Owner | Example artifact | Acceptance gate |
|---|---|---|---|
| Planning | Human | project-plan.md | Scope approval |
| Requirements | Architect | docs/specs/TRACK-001.md | Human validation |
| Design | Architect | docs/adr/ADR-001.md, UML | Design approval |
| Test specification | Human | tests/contract/ | Locked baseline |
| Implementation | Developer | src/ | Build and test |
| Unit testing | Developer | tests/unit/ | CI |
| Verification | Verifier | verification.json | Evidence review |
| Validation | Verifier + Human | validation.json | Acceptance criteria |
| Integration | CI | CI artifacts | Required checks |
| Release/deployment | CI + Human | Release artifact | Human approval |
| Maintenance | Team | Issues, ADR, telemetry | Regression and drift checks |

Paths illustrate a target project template; do not inadvertently restructure the starter. Follow the [project agent rules](https://github.com/cigdemavci/ise-project-template/blob/main/AGENTS.md).

## 5. TRACK-001 — Reidentification after occlusion

The architect proposes a timeout and association tolerance with rationale; a human approves thresholds and test oracles before coding. Example teaching criterion: a single distinguishable synthetic object returning within tolerance after at most N=2 missing frames retains its ID; after more than N missing frames the track becomes Lost, and a later detection receives a new ID. Ambiguous matches must not silently merge identities; record uncertainty. N and tolerance are illustrative design parameters, not measured results.

```mermaid
stateDiagram-v2
  [*] --> Detected
  Detected --> Tracking: initialize
  Tracking --> Occluded: missing detection
  Occluded --> Tracking: valid association within budget
  Occluded --> Lost: timeout
  Lost --> [*]
```

| Test | Expected behavior |
|---|---|
| Normal tracking | Visible object retains its ID |
| One or two missing frames | Valid reassociation retains ID |
| Three missing frames | Lost; old ID is not automatically revived |
| Ambiguous match | Explicit uncertainty instead of identity merging |
| Algorithm switch | Existing Strategy regression expectations preserved |
| Resource boundary | Expired tracks cleaned up; no unbounded state accumulation |

The developer implements the approved change and new unit tests. Codex independently examines boundaries, identity continuity, security, state cleanup and test oracles. CI runs baseline and human-authored acceptance tests. Record actual commands, exit codes and artifact SHA.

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

This declarative example is not runtime enforcement. Configure actual SHA, finite budgets and permissions before execution. Give reviewers immutable snapshots and a separate report-writing location. Agents exchange structured engineering artifacts, not just chat messages.

## 7. Failure handling

| Event | System response |
|---|---|
| Test failure | Return to developer within budget; reverify new SHA |
| Architecture violation | Architect and human review |
| Security vulnerability | Block merge and escalate |
| Model disagreement | Independent evidence or human decision |
| Missing evidence | INCONCLUSIVE |
| Unauthorized action | Runtime denial and event record |
| Budget exhaustion or repeated failure | Stop and escalate |

PASS is scoped to stated criteria. Model agreement is not proof.

## 8. Continuous testing strategy

| Frequency | Product testing | Infrastructure testing |
|---|---|---|
| Every PR / main push | Unit/contract/regression and applicable gates | Test lock, risk and provenance checks (event-dependent) |
| Nightly | Full regression, integration, static analysis | Harness smoke tests |
| Weekly | Mutation and extended regression | Skill/role conformance, cross-model review, fault recovery |
| Monthly | Quality and performance trends | Model comparisons, resources and correlated errors |

Nightly/weekly/monthly are proposed schedules, not activated workflows. Configure project commands, safe test environments, finite budgets and permissions before automatic execution.

## 9. Model–capability evaluation

| Experiment | Architect | Developer | Verifier |
|---|---|---|---|
| A | Antigravity | Claude Code | Codex |
| B | Claude Code | Codex | Antigravity |
| C | Codex | Antigravity | Claude Code |

Hold tasks, oracle, baseline SHA, independent review conditions and budgets constant. Use all six permutations for broader experiments. Record model family/version, duration, cost, trial count, defect recall, false acceptance/rejection, common misses and evidence completeness. Mark unmeasured cells N/A.

## 10. Learning outcomes and deliverables

Submit a capability inventory, responsibility matrix and measured capability matrix; role and task contracts; SRS/ADR/UML; code diff; locked test baseline; CI logs; independent V&V report; resource/permission evidence; final human decision. In an agent-free defense, explain the requirement → decision → code → test → evidence chain.

Further topics: agent interface design, state machine orchestration, separation of duties, observability, configuration management, GSN assurance cases, fault injection, context integrity/drift, adaptive model selection and human accountability.

This is a design and student exercise. TRACK-001 implementation, new tests, model performance and runtime enforcement have not been validated. Existing starter and CI policies are unchanged.

## Reading the TRACK-001 handoff

TRACK-001 passes a specification and a design decision from architect to developer. The receiving role needs a fixed baseline to tell whether a later failure reflects the implementation or a changed expectation.

The example contract leaves the baseline SHA and budget unset. Before starting, bind the approved revision and configure finite limits. A declaration in YAML describes the intended control; enforcement requires the runner and repository permissions to implement it.

Knight and Leveson's experiment concerned independently developed programs. Its lesson for this exercise is methodological: two reviewers can share an incorrect assumption. Ask for evidence tied to the approved revision before accepting their agreement.

```mermaid
sequenceDiagram
Architect->>Developer: Approved design and baseline
Developer->>Reviewer: Revision and test results
Reviewer->>Human: Evidence and open issues
```

[Knight & Leveson, An experimental evaluation of the assumption of independence in multi-version programming](https://doi.org/10.18130/V3P499)

[Software architectures of the video tracker and its agent-assisted engineering system](video-tracker-system-architectures.en.md)
