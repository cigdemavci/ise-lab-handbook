# Agent Log

Append-only record of agent work in this repository. Each entry: date, request, HOTL class, branch/PR, commits, done, verification, not done, human decision pending.

## LOG-0001 — Video tracking: quality model and test justifications

- **Date:** 2026-12-08
- **Request:** Review the object tracking testing example, create a quality model if none exists, and update the existing video tracking tests' justifications using the Drive guide on AI-assisted testing.
- **HOTL class:** B — documentation and test docstrings only; no product code and no test expectation changed. Human review before merge.
- **Branch / PR:** `claude/video-tracking-quality-model` (no PR opened)
- **Commits:** see branch history
- **Sources read:** *Agent Destekli SDLC — Mühendislik Muhakemesi ve Güvence Kılavuzu v3.4* (Drive, full text); *Testing and Continuous Assurance of AI-Native SE Systems* internal draft (Drive, full text); `labs/video-tracking/` source, tests and workshop guides.
- **Done:**
  - Added `labs/video-tracking-quality-model.md` and `.en.md`: ISO/IEC 25010-based model with 14 quality requirements, per-test justification (oracle, proves, does not prove), hand mutation results, open findings and separate coverage measures.
  - Added justification docstrings to all 9 tests in `labs/video-tracking/tests/test_tracking.py`.
  - Added `labs/video-tracking/quality/hand_mutants.py` (15 hand-written mutants, runs on temporary copies).
  - Corrected the Strategy row in both workshop guides: `test_p1_003` does not show that the switch took effect.
  - Linked the quality model from `WIKI_TOC.md` and `WIKI_TOC.en.md`.
- **Verification:**
  - Pinned requirements installed; `python -m unittest discover -s tests -v`: 9/9 pass on Python 3.13.18, five consecutive runs.
  - Demo: Canny and Sobel, 12 frames each, 36 events, track IDs {1, 2, 3}. `--frames 0` still exits 0 and creates both files (the intended student exercise, unchanged).
  - AST comparison of the test file before and after: identical apart from docstrings.
  - `python quality/hand_mutants.py`: 9/15 killed; survivors M01, M07, M09, M11, M13, M14.
- **Not done:** No new tests, no change to test expectations, no fix for the zero-frame task. Not run on Python 3.12 (the pilot's version). Code coverage not measured.
- **Human decision pending:** The seven items in Section 5 of the quality model (Strategy evidence, association gate test, state clean-up test, export frame limit test, M09/M13 as requirements, the `ValueError` expectation, keeping `p2_002`).

## LOG-0002 — Lab Rules v2: decisions and application

- **Date:** 2026-12-08
- **Request:** Look at current industry practice, follow a decision process, write the rationale, apply it, keep the previous version and commit as a new version.
- **Risk / HOTL class:** High (rules, `AGENTS.md`, `docs/decisions/`, rubric) → human decision required; nothing merged.
- **Branch / PR:** `claude/lab-rules-v2` (no PR opened). Previous version: branch `archive/v1.0` (`c2106b2`). Pushing a tag was blocked by the proxy, so a branch is used instead.
- **Done:** decision record DEC-01..07 (TR/EN); handbook `AGENTS.md`; HOTL tutorial D4 wording and scope note; README, quick-start, labs index, TOC, lab-02, rubric consistency fixes; workshop and quality-model notes (§7 AC mapping); `CHANGELOG.md`.
- **Verification:** see the commit message; video-tracking tests and `hand_mutants.py` rerun; template suite rerun after its companion change.
- **Reversal:** DEC-06 reverses my earlier proposal to split the video tracking tests into `tests/unit` and `tests/negative`.
- **Not done:** no critical test written (student's work under DEC-01); no independent cross-family review (D4 open); industry sources are mostly vendor blogs and preprints.
- **Human decision pending:** see the single list in [the decision record, Section 6](../decisions/lab-rules-v2.md#6-bekleyen-insan-kararları) (not copied here, to avoid drift).

## LOG-0003 — Process clean-up after a waste review

- **Date:** 2026-12-08
- **Request:** Identify inefficiencies and reduce waste; then "hallet" (apply the four proposed fixes).
- **Risk:** Low (docs) and High for `AGENTS.md` / `docs/decisions/` (proposal only; nothing merged).
- **Branch:** `claude/lab-rules-v2`.
- **Done:**
  - Read AI-Native Test Engineering v2.1 §13–§16 in full and rewrote quality model §7 (TR/EN). Corrections: AC definitions are in §14, not §13; AC01–AC05 belong to risk R2 (AC01/AC02 were wrongly tagged R1); AC07 and AC09 are now mapped; AC09 does **not** close finding 1 (M07), because it checks ID retention, not that the switch took effect.
  - Made decision record Section 6 the single list of pending human decisions; LOG-0002 and the Drive to-do list link to it instead of copying it.
  - Added `AGENTS.en.md` so the handbook's own TR/EN rule applies to its agent rules.
  - Drive: the v2 to-do list is the single live copy (the user had already filed it in a folder); v1 is kept as the previous version.
- **Verification:** relative links and anchors in touched files checked; video-tracking tests and hand mutants unchanged (docs only).

## LOG-0004 — Lab Rules v2: status check and gaps closed (2026-12-31)

- **Date:** 2026-12-31
- **Request:** "son duruma bak eksikleri tamamla" (check the current state, complete what is missing).
- **Risk class:** Low for docs; the branch syncs touch High paths (`AGENTS*.md`, `docs/decisions/`) only through merges, nothing merged to `main`.
- **Branch / base / head:** `claude/lab-rules-v2`; base `origin/main` @ `f63eb49`; previous head `44433b1`. Template: `claude/lab-rules-v2`, base `origin/main` @ `34f3c3c`, head `42f6d95`.
- **Done:**
  - Merged `main` into the handbook branch (43 commits). Conflicts in `README.md`, `README.en.md` (kept main's removal of the template row, commit `ca9811f`) and `WIKI_TOC.md` (kept both rows). No stale DEC-07 strings came back with the merge.
  - Merged `main` into the template branch (no conflicts).
  - K6: ran the video tracking suite on Python 3.12.3 with the pinned versions: 9/9 pass, hand mutants 9/15. Branch coverage 93% (`src/tracking.py` 98%, `demo.py` 72%), coverage.py 7.18.1 in a scratch venv; no project dependency added. Recorded in quality model §2 and §6 (TR/EN).
  - K2: read the live ruleset (ID 28847935): bypass mode is still `always`. Recorded in decision record §6; not changed (owner's setting).
- **Verification:** template suite 118/118 OK after the merge; handbook links and anchors in the touched files resolve, except `WIKI_TOC.md#5-araştırma-ve-ampirik-deney-belgeleri`, which is already broken on `main` and not part of this work.
- **Status:** EVIDENCE_READY (K6); K1–K5 remain human decisions.
- **Independent reviewer:** none (D4 still open).
- **Rollback:** reset the branches to `44433b1` (handbook) and `b518696` (template); `main` is untouched.
- **Not done:** the master plan in `agentic-pattern-library` was not read (repository not attached to this session).
- **PRs (opened at the user's request, 2026-12-31):** [cigdemavci/ise-lab-handbook#18](https://github.com/cigdemavci/ise-lab-handbook/pull/18) and [cigdemavci/ise-project-template#39](https://github.com/cigdemavci/ise-project-template/pull/39). Not merged.
- **Human decision pending:** [decision record, Section 6](../decisions/lab-rules-v2.md#6-bekleyen-insan-kararları).
