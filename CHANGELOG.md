# Changelog

## v2.0 — Lab Rules v2 (2026-12-08, proposed)

Branch `claude/lab-rules-v2`. Decisions and rationale: [docs/decisions/lab-rules-v2.md](docs/decisions/lab-rules-v2.md) ([English](docs/decisions/lab-rules-v2.en.md)).

- DEC-01: test authorship follows criticality (critical → student; non-critical → agent, supporting evidence).
- DEC-02: risk level and HOTL class are separate axes; no auto-merge in student projects.
- DEC-03: D4 = critic from a different model family; supporting evidence only. HOTL tutorial wording fixed.
- DEC-04: locked tests change only through a ruleset bypass in `pull_request` mode.
- DEC-05: rule-set hierarchy; new handbook `AGENTS.md`.
- DEC-06: video tracking test layout unchanged; critical tests go in `tests/test_ai_native_tracking.py`.
- DEC-07: consistency fixes (guide v3.4, page references, test counts, defence durations).
- Includes the video tracking quality model and test justifications (LOG-0001).
- Companion change in `ise-project-template` on branch `claude/lab-rules-v2` (ADR-004).

## v1.0 — previous version

Branch `archive/v1.0` = `main` @ `c2106b2`. For `ise-project-template`, the previous version is tag `v1.1`.
