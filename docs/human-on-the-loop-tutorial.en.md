# Tutorial — Human-on-the-Loop: Agents Work Autonomously, Humans Supervise

[Turkish version](human-on-the-loop-tutorial.md) · [Table of contents](../WIKI_TOC.en.md)

**Goal:** Learn to design and operate a workflow in which an AI agent may carry out and merge some changes
without waiting for approval, while a human sets the limits, monitors, audits samples and can stop the system.
Worked example: [`agentic-pattern-library`](https://github.com/cigdemavci/agentic-pattern-library).

**Source documents:** [Workflow definition (Turkish)](https://github.com/cigdemavci/agentic-pattern-library/blob/main/docs/process/human-on-the-loop.md) ·
[Machine-readable policy `policy/autonomy.json`](https://github.com/cigdemavci/agentic-pattern-library/blob/main/policy/autonomy.json) ·
[Assurance model L0–L4 (Turkish)](https://github.com/cigdemavci/agentic-pattern-library/blob/main/docs/assurance-model.md)

> **Status:** The workflow and policy are defined; the automatic classifier, veto-window bot, daily digest and
> tripwires are not built yet (workflow §8). Every step below can be performed **manually** today.

## 1. Concepts

| Model | Human role | Agent authority | Suitable for |
|---|---|---|---|
| **Human-in-the-loop** | Approves every step | Propose | High risk, irreversible work, rules and acceptance decisions |
| **Human-on-the-loop** | Sets limits, monitors, samples, vetoes, stops | Implement **and merge** within limits | Reversible routine work verifiable by deterministic gates |
| **Human-out-of-the-loop** | None | Fully autonomous | **Not used** in this lab |

Three rules:
1. **Autonomy is granted only for reversible work that deterministic gates can verify.**
2. **The verifier does not come from the change it verifies:** the agent cannot modify the policy, gates or tests that check it.
3. **Without monitoring, this is not on-the-loop but unsupervised automation.**

```mermaid
flowchart TD
  T[Task issue: class, pattern ID, budget] --> AG[Producer agent: tests first, then code]
  AG --> CP[Control plane: classification + CI gates]
  CP --> CR[Cross-family critic: read-only]
  CR --> A{Class?}
  A -->|A Autonomous| V[24 h veto window] --> M[Automatic merge]
  A -->|B Approved| H1[CODEOWNER approval]
  A -->|C Human-only| H2[Human decision]
  M --> MON[Monitoring: daily digest, weekly 20% sample]
  MON -->|defect / veto / red main| CB[Tripwire: mode falls back to in-the-loop]
```

## 2. Change classes

| Class | Merge | Examples | Assurance ceiling |
|---|---|---|---|
| **A — Autonomous** | Automatic once gates are green and the veto window elapses | Reference code and new tests for approved obligations; evidence via `collect_evidence`; generated docs | **L2** |
| **B — Approved** | One CODEOWNER approval | Obligation review (L0→L1), harness/tool code, **L3 claim**, changing an existing test | L3 |
| **C — Human-only** | A human decides | **L4 verdict**, thresholds and `k`, policy, `.github/`, ruleset, licence | L4 |

**Classification rule:** a PR takes the highest class of anything it touches; unknown paths count as **B**.

> **Scope (Lab Rules v2, DEC-02/DEC-05):** A/B/C are **authority** classes, not criticality classes; they derive from the template's risk level (Low → A, Medium → B, High product → B + 2 approvals, High control plane → C). This policy is binding only in `agentic-pattern-library`. Student projects have no auto-merge even in class A; 1 human approval is required. See the [decision record](decisions/lab-rules-v2.en.md).

**Why does class A stop at L2?** Agent-written tests passing agent-written code is not independent evidence.
At L3 a human and a cross-family critic judge whether the negative tests are adequate; L4 is always a human decision.

## 3. Step by step: one task's lifecycle

Example task: *implement the approved obligations of DP-19 Bounded Execution (L1 → L2).*

**Step 1 — Define the task (human).** Open an issue labelled `hotl:task`:

```markdown
Pattern: DP-19 · Obligations: DP-19-V1, DP-19-V2, DP-19-V3
Expected class: A · Target level: L2
Budget: ≤ 400 lines, ≤ 15 files, ≤ 3 open PRs
```

**Step 2 — The agent works.** Tests first, code in a separate commit (D3):

```bash
git switch -c hotl/DP-19-l2
# commit 1: patterns/design/DP-19-bounded-execution/tests/test_dp19.py
#           test names carry the obligation id: test_DP_19_V2_budget_exhaustion_stops
# commit 2: patterns/design/DP-19-bounded-execution/reference/...
python3 -m unittest discover -s tests -v
python3 tools/validate.py
python3 tools/render.py --check
```

Each commit carries provenance (`Model-ID`, `Spec-Ref: DP-19-V1..V3`).

**Step 3 — The control plane checks.** CI must be green: tests, validator, generated-docs check, test lock (D1),
commit order (D3), provenance trailer and critic family (D4: the critic is from a different model family; supporting evidence).

**Step 4 — Critic.** A different model family reviews the PR read-only. It cannot approve or merge.

**Step 5 — Veto window (class A).** The PR waits 24 hours. If you spot a problem:

```bash
gh pr edit <no> --add-label hotl:veto      # stops the merge
```

After a merge, rolling back is one command: `git revert <commit>`.

**Step 6 — Monitoring.** Read the daily digest (~5 min). Weekly, review a random 20% (at least 2) of merged
class A PRs (~30 min) and log the result in `docs/process/audit-log.csv`.

**Step 7 — When a tripwire fires.** The mode falls back to **in-the-loop** and every PR needs approval on:
red `main` (T1) · a veto or revert (T2) · `pass^k` regression (T3) · a defect found in the audit (T4).
A budget overrun (T5) halts that task; an agent touching a class C path (T6) closes the PR.
Only the owner can raise the mode again. Emergency stop: repository variable `HOTL_MODE=halted`.

## 4. Exercise — which class?

Classify the eight changes below as A / B / C and justify. Answers at the end.

1. New tests and reference code for DP-19's approved (L1) obligations.
2. Changing one obligation's `kind` in DP-19's `pattern.json` from `unclassified` to `negative`.
3. Raising DP-29's repeated-trial count from `k=5` to `k=8`.
4. Editing an expected value in an existing test so that it passes.
5. Adding a step to `.github/workflows/validate.yml`.
6. Regenerating `CATALOGUE.md` after a `pattern.json` change.
7. Claiming DP-17 has reached L3.
8. Writing an `ACCEPTED` verdict for DP-21.

## 5. Checklist for your own project

- [ ] Change classes and paths live in a machine-readable policy file (like `policy/autonomy.json`)
- [ ] The policy file, CI and rules are protected by CODEOWNERS; the agent cannot touch them
- [ ] Ruleset: PRs required, CI as a required check; class A paths without approval, B/C paths with CODEOWNERS approval
- [ ] Agent budget defined (lines, files, time, open PRs)
- [ ] Veto and rollback paths rehearsed
- [ ] Daily digest and weekly sample audit scheduled, with a named owner
- [ ] Tripwires and an emergency stop defined; only the owner can raise the mode
- [ ] A two-week in-the-loop trial period planned

## 6. Common mistakes

- **"Green gates mean safe."** Gates show only what they check; that is why sample audits are mandatory.
- **Letting the agent change its own tests.** Changing an existing test is always B; the D1 lock catches it.
- **A veto window that is too short.** A PR merged before anyone could look is effectively unsupervised. Consider 48–72 hours for student projects.
- **Raising the mode automatically.** Returning to on-the-loop after a tripwire is a human decision.

---

<details>
<summary>Exercise answers</summary>

1. **A** — new tests and code for approved obligations; ceiling L2.
2. **B** — obligation review is what L1 means; it needs human approval.
3. **C** — thresholds and `k` are acceptance criteria; human-only.
4. **B** (and suspicious) — changing an existing test can never be A; the D1 lock fires. Changing it "so it passes" is test manipulation (Lab 2).
5. **C** — `.github/` is the control plane; if the agent touches it, T6 closes the PR.
6. **A** — generated document, verified by `render.py --check`.
7. **B** — an L3 claim needs human and cross-family review.
8. **C** — the L4 acceptance decision is always human.

</details>

## Choosing where a person intervenes

Parasuraman and colleagues distinguish acquiring information, analyzing it, selecting a decision and acting. A workflow can automate each stage to a different degree. Identify the stage where a person can still change the outcome.

Read the change classes against a concrete pull request. Locate the point where evidence becomes available and compare it with the point where the change takes effect. A veto window is useful only if the responsible person can inspect the evidence in time.

A sampled audit answers a different question from a pre-merge review. The former estimates how a policy operates across changes; the latter can prevent one proposed change. Record which decision an audit finding should trigger and who owns it.

[Parasuraman, Sheridan & Wickens (2000), A model for types and levels of human interaction with automation](https://doi.org/10.1109/3468.844354)

