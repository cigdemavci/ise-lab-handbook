# Git Governance Policy (SCM Baseline)

[Türkçe](git-governance-policy.md)

This document defines how people and AI agents use Git in the lab's repositories. This is the central policy. Executable scripts and CI checks live in `ise-project-template` (SPEC-002). Generalised patterns live in `agentic-pattern-library`.

> **Status:** Proposed. Approval is given in the GitHub Issue titled SCM-BASELINE-001 and in the review of the PR that introduces this document. This document does not hold approval state.

## 1. Responsibilities

| Repository | Responsibility |
| --- | --- |
| `ise-lab-handbook` | Central Git governance policy (this document) |
| `ise-project-template` | Reusable Git configuration, scripts and CI checks |
| `agentic-pattern-library` | Generalisable software configuration management patterns |

## 2. Where each kind of work happens

| Tool | Used for |
| --- | --- |
| **GitHub Issue** | Decisions that need human approval. Only the owner ticks a decision. |
| **Pull Request** | Proposed configuration and policy changes. |
| **CI** | Independent technical verification. A CI result is not an approval. |
| **Native PR review** | Human approval. The "Approve" review is the approval itself. |
| **Ruleset** | Binding control where supported and enabled. |
| **Markdown** | Policy, technical documentation and decision rationale. |

A Markdown file is not a second copy of live approval state. Whether a decision is approved is read from its Issue and the PR review. Writing "approved" in a file is not an approval.

## 3. Ground rules

1. No direct push or direct merge to `main`. Every change arrives on a branch through a PR.
2. An agent cannot approve its own PR, tick approval boxes, or bypass rules with admin rights.
3. An agent does not modify the user's local `~/.gitconfig`.
4. If a Ruleset is not actually enabled on a repository, the rules there are conduct rules only and are not binding. This is stated explicitly.
5. Entitlements under GitHub Education or any other plan are not assumed active until verified on the real account. For example, Ruleset support on private repositories depends on the plan.

## 4. Assurance requirements

| ID | Control | Priority | Template counterpart |
| --- | --- | --- | --- |
| SCM-01 | Worktree-based agent identity isolation | Must-have | `scripts/new_agent_worktree.py` |
| SCM-02 | Separation of signature, provenance and human approval | Must-have | Section 5; `verify_provenance_trailer.py` |
| SCM-03 | Append-only log integrity: unique IDs, past entries preserved | Must-have | `scripts/check_append_only_log.py` |
| SCM-04 | Native GitHub approval workflow (Issue + PR review + Ruleset) | Must-have | Section 2; `approval-gate.yml` |
| SCM-05 | Preventing vacuous passes (`PASS_VACUOUS`) | Must-have | `run_diff_mutation.py --source-dir` |
| SCM-06 | Secure Git configuration baseline | Should-have | `profiles/git/gitconfig-baseline` |
| SCM-07 | Automated worktree creation script | Should-have | `scripts/new_agent_worktree.py` |
| SCM-08 | Git aliases and maintenance settings | Nice-to-have | `profiles/git/gitconfig-baseline` |

## 5. Requirements explained

### SCM-01 — Each agent works in its own worktree
- Each agent task runs in a separate `git worktree` on a separate branch.
- The agent's name and e-mail are written to that worktree only (`git config --worktree`).
- Commits in the main checkout keep the owner's identity; the agent's commits keep the agent's identity.

### SCM-02 — Signature, provenance and approval are different things
- **Signature:** shows which key created a commit. It is not approval.
- **Provenance:** lines such as `Co-Authored-By` record AI contribution. They are not a signature.
- **Human approval:** only the PR review and the approval Issue.
- A signed agent commit is not approved. A commit without a provenance line is not thereby human-authored.

### SCM-03 — Logs are append-only
- Each entry in files such as the agent work log has a unique ID (e.g. `LOG-0026`).
- Past entries are not edited, deleted or reordered, and nothing is inserted between them.
- Corrections are made with a new entry that cites the old entry's number.
- CI checks this. The list of protected files is read from the PR's base commit, so a PR cannot remove its own log from protection.

### SCM-04 — Approval uses GitHub's own tools
- A decision is opened as an Issue, with options and rationale.
- The change is proposed in a PR linked to the Issue.
- Approval is the review approval on the PR. With a Ruleset enabled, merging depends on it.

### SCM-04a — A lab with a single human

If the lab has only one human (the lab lead), a two-person rule cannot be set up. This section does not replace it; it
states the strongest arrangement one human can reach and where it stops.

1. **The author and the approver are separated.** The agent works under its own GitHub account (a separate automation
   account or a GitHub App), not the lab lead's. The lab lead only approves. Until this holds, approvals on agent PRs
   are invalid on GitHub, because an author cannot approve their own PR.
2. **The agent's approval never counts.** The agent account is listed in the approval gate's `agent_accounts`.
3. **Two extra conditions stand in for the second human (template SPEC-003, "single-human mode"):**
   - an independent review from a different model family, recorded on the PR with an
     `Independent-Review: <commit> <model family>` line;
   - a waiting period of at least 24 hours after the PR is opened before approving.
   These are evidence, not approval. The mode is off by default; turning it on is the lab lead's decision.
4. **If the lab lead writes code themselves,** single-human mode does not apply. Either a second human (co-author,
   student, assistant) reviews it, or the Ruleset bypass is used and the reason is written in the SCM-BASELINE-001 issue.
5. **Where other people are already involved, the second approval comes from them:** papers (co-authors), patent and
   technology-transfer documents (the technology transfer office).
6. **Plain statement:** this does not meet the two-person review at the top level of the SLSA source track. The lab
   declares a lower level.

### SCM-05 — A check that inspected nothing has not passed
- If a gate finds nothing to check (e.g. the source directory is missing or empty), the result is **evidence-less** (KANITSIZ), not a pass, and CI fails.
- This happened in the ai-native-os Phase 0 verdict. The mutation gate only looked at `src/`, the repository had no `src/`, and the result was recorded as a pass.
- Each project states its source directory explicitly (`MUTATION_SOURCE_DIR`).

### SCM-06 — Secure configuration
- The template's `profiles/git/gitconfig-baseline` is optional and included **at repository level**.
- It enables object integrity checks, blocks silent merge commits (`pull.ff=only`) and prunes deleted remote branches.
- It contains no identity, password or signing key.

### SCM-07 — Worktrees are created by script
- `new_agent_worktree.py` refuses protected branches (`main`, `master`), an existing branch and an existing directory.
- The e-mail is given explicitly; the script never guesses it.

### SCM-08 — Aliases and maintenance
- Only read-only aliases are suggested; none rewrites history.
- `git maintenance start` installs a scheduled task on the user's machine, so it is documented only and never run automatically.

## 6. Rollout order

1. This policy and the template's SPEC-002 are proposed in separate PRs; both wait for review.
2. The owner ticks the decisions in the SCM-BASELINE-001 Issue.
3. The PRs are merged after the owner's review.
4. The owner enables Rulesets on repositories where support has been verified.
5. Projects define `MUTATION_SOURCE_DIR` and their protected log files in their own repositories.

## 7. Known limits

- Without an enabled Ruleset, CI gates only warn; they do not block merging.
- Worktree identity is a convenience against mistakes, not a security boundary. Who someone is, is decided by their GitHub account and the review.
- The append-only check alone does not prevent history rewriting (force-push). A Ruleset on `main` does.
