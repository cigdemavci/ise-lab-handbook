# Tutorial — Portable Agent Skills and Cross-Model Assurance

[Turkish version](portable-agent-skills-tutorial.md) · [Table of contents](../WIKI_TOC.en.md)

**Goal:** Use the same engineering role definition with Antigravity, Claude Code and Codex, collect independent review evidence, and complement it with CI. This optional tutorial does not replace required CI gates or project AGENTS.md rules.

## 1. Concepts

| Concept | Responsibility |
|---|---|
| Skill | Reusable role procedure (SKILL.md) |
| Agent | Model, tools, permissions and execution context |
| Workflow | Task sequencing and decision gates |
| Harness | Runtime, resource constraints and monitoring |
| CI | Executable deterministic quality checks |

Gems, skills and subagents are not exact equivalents. Version canonical skills in Git and maintain platform settings separately.

```mermaid
flowchart TD
  S[Git: canonical skills] --> A[Antigravity]
  S --> B[Claude Code]
  S --> C[Codex]
  A --> R[Independent reports]
  B --> R
  C --> R
  T[Deterministic CI evidence] --> G[Evidence review]
  R --> G
  G --> H[Human decision]
```

## 2. Create an example skill

In a disposable training project, create a branch without changing existing instructions, locked tests or CI configuration.

```bash
git switch -c tutorial/portable-agent-skills
mkdir -p skills/verification-engineer
```

Create `skills/verification-engineer/SKILL.md`:

```markdown
---
name: verification-engineer
description: Verify artifacts against requirements and executable evidence.
---

# Procedure
- Map requirements to tests and report missing checks.
- Review an immutable artifact; do not edit it.
- Cite file paths, line numbers and actual CI evidence.
- Distinguish observations from assumptions.

# Report
PASS / FAIL / INCONCLUSIVE
Include findings, evidence, uncertainty, and resource usage.
```

Instructions alone do not enforce authorization. Configure reviewer sandbox permissions separately.

## 3. Platform adaptation

| Platform | Project skill location (verify installed version) | Project instructions |
|---|---|---|
| Antigravity | .agents/skills/ where supported | GEMINI.md / project rules |
| Claude Code | .claude/skills/ | CLAUDE.md |
| Codex | .agents/skills/ | AGENTS.md |

Copy only the new skill directory without overwriting existing files. Antigravity and Codex may share the destination in a common workspace. Verify skill discovery and invocation. Migrate the reusable procedure from a Gem into SKILL.md and configure permissions and workflows separately.

Official references: [Antigravity Skills](https://antigravity.google/docs/ide/skills/), [Claude Code Skills](https://code.claude.com/docs/en/skills), [Codex Skills](https://developers.openai.com/codex/skills/). Product versions may differ.

## 4. Cross-model review exercise

1. Select a small synthetic artifact, written acceptance criteria and human-authored tests.
2. Assign a generator and record the artifact's Git commit SHA.
3. Open clean, preferably read-only sessions in two other models. Supply identical requirements, skill and artifact; keep initial reports independent.
4. Execute the existing CI tests and record outputs and exit codes.
5. Combine evidence through human review. Use INCONCLUSIVE for insufficient evidence, FAIL for demonstrated violations, and scoped PASS when required evidence is satisfied. Agreement alone is not proof.
6. Rotate roles and repeat. Set token, time, cost and retry budgets in advance; record missing telemetry explicitly.

## 5. Deliverables

- Skill file and Git revision.
- Two independent review reports, CI output and final decision.
- Model/version, artifact SHA, duration, available token/cost telemetry, findings and uncertainty.
- A one-page comparison of self-review, same-family review and cross-family review, including false acceptance, common misses and cost.
- A brief agent-free oral defense explaining one finding and one test.

Use synthetic or explicitly approved material only. Do not transmit credentials, confidential institutional information or patent-sensitive artifacts. This tutorial is a proposed training scaffold; cross-platform execution and runtime enforcement have not been validated.

## What cross-model review establishes

Porting a skill preserves its intended task while adapting how a platform supplies context and tools. Use one fixed input across platforms so that differences in output can be traced to the adaptation.

A second model may repeat the first model's assumptions. Knight and Leveson observed dependent failures in independently written software. Their experiment did not measure language models; it motivates testing independence rather than assuming it.

For the exercise, retain the input, expected result and observed output for each platform. If both reviewers accept a wrong result, inspect the common acceptance criterion before attributing failure to either adapter.

[Knight & Leveson, An experimental evaluation of the assumption of independence in multi-version programming](https://doi.org/10.18130/V3P499)

## Next tutorial

[Capability-Based Agent Design & Skill Matrix](capability-based-agent-design-tutorial.en.md): design roles and permissions from required capabilities, rotate models and plan continuous assurance.
