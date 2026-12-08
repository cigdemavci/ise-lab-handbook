# W06 — Long-running agents

[Türkçe](w06-long-running.md) · [Wiki](../../WIKI_TOC.en.md)

**Status:** Educational reading and exercise, 2026-12-08. Not a production or compliance claim.

## Practical guideline

Persist task state and candidate revision at checkpoints; restart and check that completed side effects are not repeated.

## Student exercise

Use a disposable toy repository or the existing student lab. Record the initial revision and environment, define expected behavior before changing anything, perform the guideline above, and record one normal and one negative case. Compare against a simpler baseline without AI where applicable. Submit an ADR explaining the trade-off and actual evidence; mark missing evidence INCONCLUSIVE. Never include credentials, private data or unpublished research.

## Reading and evidence

- [Topic-specific reference](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) — consult its scope and publication type; vendor reports are not independent controlled experiments.
- [Related academic reading](https://doi.org/10.1016/j.jss.2024.112278) — background, not proof of the proposed exercise or universal effectiveness.

The exercise is a teaching suggestion, not a reported experimental result. Model versions, task mix and environment limit generalization.
