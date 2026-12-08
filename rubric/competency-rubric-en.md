# Section 8 — 6-Dimension Behavioral Competency Rubric & Agent-Free Defense Form

> 🇹🇷 **[Türkçe Rubrik (`competency-rubric-tr.md`)](competency-rubric-tr.md)** · 🇬🇧 **English (Active)**  
> **Source:** *Agent-Assisted SDLC — Engineering Judgment & Assurance Guide (Section 8, pp. 13–14)*  
> **Use:** Undergraduate capstone courses, MSc/PhD lab evaluations, and weekly PR / thesis defenses at TOBB ETÜ.

This rubric measures **observable engineering behavior**, not years of experience or lines of code generated. Assessment is grounded in **PR history, CI gate logs, ADR/GSN records, and a 5-minute agent-free oral defense**.

---

## 1. 6-Dimension Evaluation Matrix (Total: 100 Points)

| Dimension (Weight) | Level 1: Operator *(0–40%)* | Level 2: Verifier *(41–75%)* | Level 3: System Designer *(76–100%)* | Evidence Source |
| :--- | :--- | :--- | :--- | :--- |
| **1. Security** *(15 pts)* | Runs agents with default permissions; does not verify suggested package names. | Applies least privilege; verifies new dependencies (`allowed-packages.txt`) and untrusted inputs. | Embeds sandbox, egress, `.env` isolation, and MCP trust boundaries into project architecture. | Hook logs, `check_dependencies.py`, git history |
| **2. Verification** *(20 pts)* | Treats agent-generated green tests as independent proof. | Catches test manipulation, deleted assertions, and API hallucinations. | Writes locked contract/negative tests before code (`D3`), enforces CI test-diff lock (`D1`) and cross-family critic (`D4`). | `check_test_lock.py`, `check_commit_order.py`, PR history |
| **3. Context & Maintenance** *(20 pts)* | Uses short prompts to produce large, unexplained PRs (*comprehension debt*). | Writes Specs before coding; can explain every line in the PR and audits comprehension debt. | Manages `AGENTS.md` architecture, cumulative drift thresholds, and *"rollback first → turn root cause into a rule"* culture. | `AGENTS.md`, `docs/specs/`, `check_cumulative_drift.py`, oral defense |
| **4. Eval & Trade-offs** *(15 pts)* | Trusts single-run success (`pass@1`). | Documents cost, latency, and accuracy trade-offs in an ADR. | Maintains a `pass^k` eval suite (`run_pass_k_eval.py`) with regression gate and measures router error risk. | `evals/`, `docs/adr/` |
| **5. Human & Governance** *(15 pts)* | Rubber-stamps PRs in seconds; skips privacy and license checks. | Follows log masking and license policies; can debug without AI agents. | Designs team practices against automation bias & skill atrophy plus regulatory readiness (EU AI Act). | Lab 5 debug log, masking/license audit |
| **6. Provenance & Measurement** *(15 pts)* | Tracks only speed and PR count. | Records provenance tags (`Provenance`); tracks rollbacks and root causes. | Reads leading & lagging metrics against a saved baseline; decides High-Risk merges via GSN + Defeater cases. | `verify_provenance_trailer.py`, `collect_sdlc_metrics.py`, GSN case |

---

## 2. 5-Minute Agent-Free Oral Defense Protocol (Comprehension Debt Filter)

> **When?** This protocol is for the end-of-term (final) defense. Weekly lab PRs use a short 3-minute defense without this scoring table ([Lab Rules v2, DEC-07](../docs/decisions/lab-rules-v2.en.md)).

> ⚠️ **Red-Line Rule:** If a student cannot answer at least 3 of the 4 questions below about their own PR without AI assistance, the submission returns for revision due to *Comprehension Debt* — even if CI is green.

- **Student:** `_____________________` · **Project / PR:** `#_____` · **Date:** `____-__-__`
- **Q1 (Architecture & Trade-off — 1 min):** Explain the primary design choice in this PR and why at least one alternative was rejected.
- **Q2 (Boundary & Negative Test — 1.5 min):** What failure/attack does this `tests/negative/` or `tests/contract/` test prevent, and which exact code lines enforce it?
- **Q3 (Incident & Rollback — 1.5 min):** If this change causes a production incident, what is your first 5-minute action and which permanent rule prevents recurrence?
- **Q4 (Live Trace / Mini Debug — 1 min):** Walk through this 15-line block step by step for the given edge-case input.

### Scoring Summary
| Criterion | Score | Notes |
| :--- | :---: | :--- |
| Dim 1 — Security *(15)* | `___ / 15` | |
| Dim 2 — Verification *(20)* | `___ / 20` | |
| Dim 3 — Context & Maintenance *(20)* | `___ / 20` | |
| Dim 4 — Eval & Trade-offs *(15)* | `___ / 15` | |
| Dim 5 — Human & Governance *(15)* | `___ / 15` | |
| Dim 6 — Provenance & Measurement *(15)* | `___ / 15` | |
| **TOTAL** | **`___ / 100`** | **Agent-Free Defense:** ☐ Pass · ☐ Revision Required |
