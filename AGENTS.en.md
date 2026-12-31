# AGENTS.md — ise-lab-handbook (English)

[Türkçe sürüm (reference text)](AGENTS.md) · Rationale: [Lab Rules v2 — Decision Record](docs/decisions/lab-rules-v2.en.md).

> This file is an instruction, not a security boundary. The binding decision is in branch protection and human approval.

## 1. Which rule set applies? (DEC-05)

1. **Principles:** Agent-Assisted SDLC Assurance Guide v3.4 and AI-Native Test Engineering v2.1. Reference material, not binding.
2. **Binding:** branch protection, CODEOWNERS and human approval. If this file conflicts with them, they win.
3. **This file:** applies in the handbook repository. If a subdirectory has its own AGENTS.md, the one nearest to the edited file applies.
4. **Student projects:** the AGENTS.md and CI in `ise-project-template` apply, not this file.
5. **HOTL policy** (`policy/autonomy.json`, classes A/B/C, veto window): binding only in `agentic-pattern-library`.

## 2. Risk levels in this repository

| Level | Example paths | Rule |
|---|---|---|
| Low | `docs/`, `labs/*.md`, `WIKI_TOC*.md`, `README*.md` | The agent may edit; merges with 1 human approval. No auto-merge (DEC-02). |
| Medium | `labs/video-tracking/src/`, `demo.py`, `requirements.txt`, `labs/video-tracking/quality/` | Plan first; 1 advisor approval. For dependency changes, verify the package exists. |
| High | `rubric/`, `AGENTS*.md`, `docs/decisions/`, assertions in existing tests | Proposal only; a human decides. |

An unclassified path counts as Medium.

## 3. Test rules (DEC-01, DEC-06)

- **The student writes critical tests.** A critical test is tied to a High-priority requirement. In video tracking these are AC01–AC09 (risks R1, R2, R3). The agent only proposes them and does not write them to a file.
- **The agent may write non-critical tests.** In video tracking: AC10, the zero-frame task and export tests. Agent-written tests are supporting evidence.
- **The baseline suite is protected.** Do not change, delete or skip assertions of existing tests in `labs/video-tracking/tests/test_tracking.py`. Only justification docstrings may be updated.
- New critical tests go in `labs/video-tracking/tests/test_ai_native_tracking.py`.

## 4. Other rules

- Update the TR and EN versions of the tests and documents you change together.
- Support every result you claim with a command you ran. Do not write "verified" for something you did not run.
- Read a source before you cite or map it; do not leave verification to the reader.
- Add a LOG entry to `docs/process/agent-log.md` for each piece of agent work.
- Keep pending human decisions in one place: [decision record, Section 6](docs/decisions/lab-rules-v2.md#6-bekleyen-insan-kararları). Link to it; do not copy it.
- If you reverse an earlier proposal, say so explicitly in the record.
