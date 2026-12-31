# Lab Rules v2 — Decision Record

[Türkçe sürüm](lab-rules-v2.md) · [English index](../../WIKI_TOC.en.md) · [Changelog](../../CHANGELOG.md)

- **Date:** 2026-12-08
- **Status:** Proposed. Awaiting human approval and merge (branch `claude/lab-rules-v2`). The single list of pending decisions is in the [Turkish record, Section 6](lab-rules-v2.md#6-bekleyen-insan-kararları).
- **Previous version:** branch `archive/v1.0` (`main` @ `c2106b2`). For `ise-project-template`, the previous version is tag `v1.1`.
- **Decision owner:** the lab lead (Dr. Çiğdem Avcı). This record was prepared by an agent (Claude). It has had no independent review from a different model family (D4 open).

The Turkish record is the reference text; this is a faithful summary of each decision. Sources and limitations are listed in full in the Turkish version, Section 5.

## Problem

Lab rules contradicted each other or had unclear scope:

- Who writes negative and acceptance tests?
- How do risk levels (Low/Medium/High) relate to HOTL classes (A/B/C)?
- What does D4 mean?
- How is a locked test changed?
- Which rule set applies where?

Test counts, guide version, page numbers and defence durations also disagreed between documents.

## Decision process

1. Inventoried the existing rules: handbook, `ise-project-template` (118/118 tests run), HOTL tutorial, rubric.
2. Used the lab's own sources: Assurance Guide v3.4 and AI-Native Test Engineering v2.1.
3. Ran an industry scan on 2026-12-08. Most sources are vendor blogs, preprints or practitioner pieces; the only standard-grade anchor is DO-178C's independence principle. The findings were treated as directional, not conclusive.
4. Wrote down the alternatives for each decision and measured in the lab where possible.
5. Applied the changes on a new branch, with the previous version kept on an archive branch.

## Decisions

**DEC-01 — Test authorship follows criticality.** The test for a critical requirement is written by the student (a human). Non-critical tests may be written by the agent.

A test is critical if any of these holds:
- it guards a change the template's risk classifier rates **High**;
- its requirement is **High** priority in the risk analysis (v2.1 §13.3);
- it lives in `tests/contract|regression|negative/`.

For critical tests the student writes both the oracle and the code; the agent may only propose. Agent-written tests count as supporting evidence only.

*Rationale:*
- DO-178C requires verification independence that grows with criticality.
- 80.2% of agent-authored test patches carry weak or no oracle signals (arXiv 2606.18168, preprint).
- Fowler: tests written by the same process as the code inherit its assumptions.
- v2.1 §3.2: AI-generated code, tests and passing results are not independent verification on their own.

*Video tracking:* R1/R2/R3/R5 are High, so AC01–AC09 are critical and written by the student. R4 (export) is Medium, so AC10 and the zero-frame task may be done by the agent; the workshop instruction stands.

**DEC-02 — Risk level and HOTL class are separate axes.** The HOTL class is an *authority* class derived from the risk level; it is not a criticality class.

| Risk level | HOTL class | Student projects | Lab lead's repositories |
|---|---|---|---|
| Low | A | Green gates + **1 human approval**; no auto-merge | Green gates + 24 h veto window, then auto-merge |
| Medium | B | 1 senior/advisor approval | 1 CODEOWNER approval |
| High (product: auth, payments, personal data, schema) | B with 2 approvals | Plan first; architecture + security approval | Same |
| High (control plane: CI, rules, thresholds, acceptance) | C | Human only | Human only |
| Unclassified path | B | Approval required | Approval required |

*Rationale:*
- Microsoft Learn: at the lowest tier, agents open PRs but do not merge.
- Augment Code: the merge decision stays behind human approval.
- PagerDuty: anything not covered by a written policy goes to a human.
- GitHub: the requester's approval does not count for Copilot PRs.
- The template's `low: min_approvals 1` was already binding.

**DEC-03 — D4** means the model critic comes from a *different family* than the model that wrote the code. Its evidence is the model family recorded in the provenance trailer. D4 is always supporting evidence, never a merge reason on its own. The HOTL tutorial wording is corrected.

*Rationale:*
- A cross-family reviewer finds partly different defects (41.2% overlap, arXiv 2610.01471).
- Overall superiority is not shown, and errors correlate even across providers.
- This is consistent with guide v3.4 §2 and v2.1 §15.3.

**DEC-04 — A locked test is changed only through a ruleset bypass.** The bypass is used by the advisor after CODEOWNERS review. Bypass mode is `pull_request`, never `always` or `exempt`.

The dead `ALLOW_LOCKED_TEST_CHANGE` reference is removed: no code read it. The template's example ruleset is changed from `always` to `pull_request`.

*Rationale:*
- GitHub: a normal bypass is an explicit break-glass action with prominent audit signals; `exempt` skips silently.
- An environment variable can be flipped from inside the change it guards.

**DEC-05 — Rule-set hierarchy.**
1. Principles (not binding): guide v3.4 and v2.1.
2. Binding enforcement: CI, ruleset and CODEOWNERS. This always wins.
3. Repository `AGENTS.md`: the template's in student projects; the new handbook `AGENTS.md` in the handbook; the HOTL policy only in `agentic-pattern-library`. The nearest `AGENTS.md` wins.
4. Tool files (CLAUDE.md, GEMINI.md, hooks): local only.
5. User chat instructions override 3–4 but never 2.

*Rationale:* the AGENTS.md specification ("nearest file wins; explicit chat prompts override everything") and differing tool behaviour. That is why the binding decision stays in CI.

**DEC-06 — Video tracking test layout.** No files are moved.
- The 9 existing tests are the baseline suite. The agent may not change their assertions.
- Critical tests (AC01–AC09) are written by the student in `tests/test_ai_native_tracking.py` (v2.1 §15.2).
- This reverses my earlier proposal to split the tests into `tests/unit` and `tests/negative`, which would break the workshop commands and v2.1's pinned traceability.

**DEC-07 — Consistency fixes.**
- Template tests: "all tests OK (118 in v1.1)" instead of a fixed number.
- Guide version: v3.4.
- Page references per v3.4: S1 pp. 4–5, S2 5–7, S3 7–8, S4 8–9, S5 9–10, S6 10–11, S8 13–14.
- Oral defence: 3 min weekly; 5 min at term end, with the rubric's 3-of-4 rule.

## In-lab evidence

The 7 candidate AC tests from v2.1 §16 were run on a scratch copy:
- 16/16 tests passed (Python 3.13.18).
- The hand mutant set went from **9/15 to 11/15** killed: AC05 kills M01, AC02 kills M11.
- Survivors: M07, M09, M13, M14.

The candidate tests were **not** added to the repository: under DEC-01 they are critical and the student writes them. This run shows the decision is workable; it is not an independent replication.
