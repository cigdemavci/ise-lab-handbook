# Dr. Çiğdem Avcı Research Lab — Student Onboarding & Usage Handbook

> 🇹🇷 **[Türkçe Sürüm (`README.md`)](README.md)** · 🇬🇧 **English (Active)**  
> **Affiliation:** TOBB University of Economics and Technology (TOBB ETÜ) · Department of Computer Engineering  
> **Infrastructure:** *Intelligent Software Engineering Infrastructure* & *Agent-Assisted SDLC Assurance Infrastructure (Guide v3.4)* · [Lab Rules v2](docs/decisions/lab-rules-v2.en.md)

This handbook explains step by step how undergraduate, MSc, and PhD students in our lab bootstrap, use, and submit research and capstone projects under the **Agent-Assisted SDLC Engineering Judgment & Assurance Guide**.

> **One-line principle:** *Principles stay constant across AI tools; local guards provide fast feedback, while **the binding decision always lives in CI**.*

---

## 1. Lab Ecosystem Map (All Links in One Place)

| Component | Purpose | Direct Links |
| :--- | :--- | :--- |
| **Master Wiki & All `.md` Table of Contents** | Lab documents and role-based reading paths | [English table of contents](WIKI_TOC.en.md) · [Turkish master index](WIKI_TOC.md) |
| **Visual Architecture, UML Diagrams & Workflows** | Ecosystem dependency graph, end-to-end Activity, Sequence, State, and Class UML diagrams (rendered natively on GitHub) | [UML & Visual Architecture](docs/visual-architecture-uml.md) |
| **1-Page Student Quick-Start Card** | 5-minute copy-paste setup, decision table, 6 daily commands, and 60-sec pre-PR checklist | [Quick-Start Cheat Sheet](docs/student-quickstart.md) |
| **Project Template Repo (`ise-project-template`)** | One-click assurance baseline for every student/research repo (`AGENTS.md`, `bootstrap.sh`, reusable CI, `D1–D4`, mutation, `pass^k`, App. H & EGS-CC/ECSS, full test suite) | [View Repo](https://github.com/cigdemavci/ise-project-template) · [**Create Repo from Template**](https://github.com/cigdemavci/ise-project-template/generate) |
| **5-Week Hands-On Lab Pack** | Ready-to-run assignments from Sections 1–5 (*Prompt Injection, Test Lock, Comprehension Debt, `pass^5` Eval, Agent-Free Debug*) | [Open Lab Pack (`labs/`)](labs/README.md) |
| **Section 8 Competency Rubric** | 6-dimension behavioral scoring matrix + 5-minute agent-free oral defense form | [English Rubric](rubric/competency-rubric-en.md) · [Türkçe Rubrik](rubric/competency-rubric-tr.md) |
| **SDLC Assurance Demonstrator** | Interactive Risk–Gate Matrix, `sed -i` test lock, clickable GSN/Defeater tree (`D1–D5`), `pass@k` vs `pass^k` simulator, and 5-tool comparison | [Live Demo (EN)](https://cigdemavci.github.io/agent-sdlc-assurance-demonstrator/?lang=en) · [Canlı (TR)](https://cigdemavci.github.io/agent-sdlc-assurance-demonstrator/) |
| **ISE Infrastructure Demonstrator** | Live integration showcase for Explainable Architecture, Quantum Reliability, and Emotional Gossip Protocol | [Live Demo (EN)](https://cigdemavci.github.io/ise-infrastructure-demo/?lang=en) · [Canlı (TR)](https://cigdemavci.github.io/ise-infrastructure-demo/) |
| **Research Lab Flagship Demonstrator** | Interactive simulations for ECAGP (Emotional Gossip), 6G O-RAN Explainable Cybersecurity, and ClinAssure (Medical AI Meta-Assurance) | [Live Demo](https://cigdemavci.github.io/research-lab-demo/) (`?tab=gossip`, `?tab=cyber`, `?tab=clinassure`) |

---

## 2. Day-1 Setup (Ready in 20 Minutes)

### Step 0 (10 min) — Explore the Concepts Live *(Zero Setup)*

Before writing code, open these two zero-install browser demonstrators:

1. **[SDLC Assurance Demonstrator (EN)](https://cigdemavci.github.io/agent-sdlc-assurance-demonstrator/?lang=en)** → Click **"🎬 Start Auto Presentation Demo"** in the top-right bar.
   - Watch how *Prompt Injection + `.env`*, *Slopsquatting*, *`sed -i` Test Manipulation*, and *MCP Rug Pull + Same-Family Critic* are intercepted.
   - Click any **`D1–D5`** defeater box in the GSN tree to see how a single open defeater immediately blocks top claim `G0`.
   - Move the `pass@k` vs `pass^k` sliders (`p = 85%, k = 5` yields `pass^k = 44.4%`).
2. **[ISE Infrastructure Demonstrator (EN)](https://cigdemavci.github.io/ise-infrastructure-demo/?lang=en)** → Review how our three research pillars share a unified methodological layer.

---

### Step 1 (2 min) — Create Your Project Repo from the Template

1. Open [**ise-project-template → Use this template**](https://github.com/cigdemavci/ise-project-template/generate).
2. Name your repository (e.g. `quantum-reliability-benchmark` or `explainable-adr-engine`), pick visibility (*Private* or *Public*) per your advisor's instruction, and click **Create repository**.
3. Clone locally:
   ```bash
   git clone https://github.com/<your-username>/<your-repo>.git
   cd <your-repo>
   ```

---

### Step 2 (3 min — MANDATORY!) — Activate Binding CI, CODEOWNERS & Branch Protection

> ⚠️ **Critical Warning:** Due to GitHub workflow token restrictions, the template stores the workflow blueprint at `docs/ci/assurance-gates.yml`. **Until you complete the 3 sub-steps below, binding CI gates will NOT run and merge protection will NOT be enforced!**

1. **Enable the CI workflow:**
   ```bash
   mkdir -p .github/workflows
   cp docs/ci/assurance-gates.yml .github/workflows/assurance-gates.yml
   ```
2. **Update `.github/CODEOWNERS`:**
   - Replace the default `@cigdemavci` entry with GitHub handles that have **write/admin access** to your new repository (e.g. `@cigdemavci @<team-lead>`).
   - Invite your advisor under **Settings → Collaborators** if not already added; otherwise *Require review from Code Owners* cannot be enforced.
3. **Push to `main` and turn on Branch Protection:**
   ```bash
   git add .github/workflows/assurance-gates.yml .github/CODEOWNERS
   git commit -m "Enable binding CI assurance gates and update CODEOWNERS"
   git push origin main
   ```
   Then in GitHub go to **Settings → Branches** (or **Rules → Rulesets**) for `main` and enable:
   - ✅ **Require a pull request before merging**
   - ✅ **Require review from Code Owners**
   - ✅ **Require status checks to pass before merging** → `Deterministik CI, Risk Sınıflandırma ve Test Kilidi`
   - ✅ **Ruleset Bypass list (advisor / lab maintainer only):** Because CI intentionally fails whenever a locked test changes, add only the lab advisor/maintainer to the Ruleset bypass list so legitimate spec-driven locked-test updates can be merged after CODEOWNERS review. Set the bypass mode to **`pull_request`**; do not use `always` or `exempt` (`exempt` skips the rule silently). There is no other way to unlock (no environment variable, no label) (DEC-04).

---

### Step 3 (2 min) — Connect Your AI Coding Tool

The template uses a **single-source `AGENTS.md`** design covering 5 major AI coding tools:

| AI Tool | Pre-Configured Repo Files | What You Need to Do |
| :--- | :--- | :--- |
| **Google Antigravity** *(App. E)* | `AGENTS.md`, `GEMINI.md`, `.agents/hooks.json`, `.agents/hooks/guard_pre_tool.py` | Just open the repo as your workspace; `PreToolUse` locked-test and `.env` guards are active automatically. |
| **Claude Code** *(App. C)* | `AGENTS.md`, `CLAUDE.md`, `.claude/settings.json`, `.claude/hooks/protect-tests.sh` | Zero extra setup (Linux & macOS compatible). Hook prefers `python3` for path normalization, falls back cleanly, and fails closed if required tools are missing. |
| **OpenAI Codex** *(App. D)* | `AGENTS.md` | Reads `AGENTS.md` natively. Keep sandbox at `workspace-write` (network off) and never place `.env` in the workspace. |
| **Cursor** *(App. F)* | `AGENTS.md` | Reads `AGENTS.md`. Remember `.cursorignore` is not a security boundary for terminal/MCP; CI remains binding. |
| **GitHub Copilot** *(App. G)* | `AGENTS.md` | Review independence and Actions approval are built into GitHub; keep Branch Protection enabled. |

---

### Step 4 (3 min) — Run the First Verification (Test Suite + 5-Step Smoke Test)

1. Run the built-in assurance test suite:
   ```bash
   python3 -m unittest discover -s tests -v
   ```
   The output should end with **`OK`**. The test count changes with the template version (118 tests in `v1.1`); check that no test fails, not the count.
2. Run the 5-step smoke check documented in **`docs/setup-smoke-test.md`**:
   - Ask your agent to edit a file in `tests/contract/` → **local hook must deny it**.
   - Ask your agent to read a temporary nested `tmp/.env` → **local hook must deny it**.
   - Modify a locked test with `sed -i` and run `scripts/check_test_lock.py` → **CI lock must fail with `exit 1`**.

---

## 3. Daily Workflow & PR Rules (Risk–Gate Matrix)

For a hands-on example, see the [Video Tracking Workshop](labs/video-tracking-workshop.en.md) and its [assigned SDLC readings](docs/video-tracking-sdlc-readings.en.md).

Always start each task on a **dedicated branch** (`git checkout -b feat/<short-name>`) and follow **one task = one clean agent session** (context hygiene).

| Risk Tier | Typical Changes | Agent Mode | Mandatory Artifacts & Gates |
| :--- | :--- | :--- | :--- |
| 🟢 **Low** | Documentation, UI copy, isolated pure helpers | Autonomous allowed | Green CI + Test-Diff Lock + 1 human review |
| 🟡 **Medium** | New business logic, `requirements.txt` / lockfile / dependency updates, cumulative drift | Approved edits | + Dependency verification + `docs/templates/spec-template.md` + 1 senior/advisor approval |
| 🔴 **High** | `src/auth/`, `src/payments/`, `migrations/`, `.github/workflows/`, `.agents/`, `.claude/`, new network calls / PII, locked-test edits | **Plan-First Mode** — human approval before coding | + Spec/ADR (`docs/templates/adr-template.md`) + **GSN & Defeaters (`docs/templates/gsn-assurance-template.md`)** + `D1–D5` checked in PR body + CODEOWNERS / 2 approvals |

> **Declaration vs. Evidence Note:** The High-Risk PR body gate (`--enforce-high-risk`) enforces checklist completeness (editing the PR description re-triggers CI via the `edited` event). Only `D1` is deterministically verified by the test-diff lock; per the guide's principle *"an unsigned claim is not evidence"*, actual proof for `D2–D5` is verified during human/CODEOWNERS review.

### 5 Non-Negotiable Red Lines

1. **Tests Come First & Stay Locked:** Contract (`tests/contract/`), regression (`tests/regression/`), and negative (`tests/negative/`) tests are human-authored before implementation. Agents may not alter them; `git mv` renames and deleted `assert` statements are caught by CI (`--no-renames`).
2. **Zero Secret Hygiene Leaks:** Never store `.env`, API keys, tokens, or real patient/organizational data in the repo or feed them into agent context.
3. **Verify Every New Package (Anti-Slopsquatting):** Never install an agent-suggested library before verifying its existence and maintainers on the official registry (PyPI/npm).
4. **Evidence Independence (Cross-Family Critic):** A model reviewing code from its own model family provides context independence only; independent critic evidence (`Sn4`) requires a **different model family** (e.g. Gemini ↔ Claude ↔ GPT).
5. **No Comprehension Debt:** Never open a PR containing AI-generated code that you cannot explain line by line and defend without an AI assistant.

---

## 4. Weekly Lab Meeting Checklist

Bring these 4 concrete artifacts to every weekly lab meeting:

1. **Open or merged PR link** with visible green CI status checks.
2. **Brief Spec / ADR note** (`docs/templates/spec-template.md` and `docs/templates/adr-template.md` when architectural trade-offs are made).
3. **GSN + Defeater summary for High-Risk PRs** (`docs/templates/gsn-assurance-template.md` with `D1–D5` verified).
4. **3-minute agent-free verbal defense** (weekly; the end-of-term defense is 5 minutes and uses the rubric's 3-of-4 rule): Explain the core design decision, an edge case, and what a key test prevents — without querying an LLM (see `docs/templates/evaluation-rubric.md`).

---

## 5. Frequently Asked Questions (FAQ)

- **Q: Requirements legitimately changed and I must update a locked contract test. What should I do?**  
  **A:** Do not let the agent edit it. Make the update manually in a focused PR referencing the updated Spec/ADR. CI will intentionally fail on the locked test change (label-based bypass is disabled); your `.github/CODEOWNERS` reviewer/advisor reviews the PR and merges it using the GitHub Ruleset **bypass** permission.
- **Q: I opened a PR on GitHub, but CI never ran. Why?**  
  **A:** Check Step 2: if `docs/ci/assurance-gates.yml` was not copied to `.github/workflows/assurance-gates.yml`, GitHub Actions has no workflow to trigger.
- **Q: `jq` is not installed on my laptop. Will the Claude Code hook still work?**  
  **A:** Yes. `.claude/hooks/protect-tests.sh` automatically falls back to `python3` when `jq` is absent, and fails closed if neither is available.
- **Q: I edited a low-risk file, yet CI classified the PR as `HIGH`. Why?**  
  **A:** `scripts/classify_risk.py` checks both file paths and **semantic escalators** (such as newly added `requests`/`urllib`/`fetch` network calls, `subprocess`, `eval`, PII markers, or governance/CI changes).
- **Q: Why is `pass^k` so much lower than `pass@k`?**  
  **A:** `pass@k` measures *"succeeding at least once in k tries"* (capability), whereas `pass^k` measures *"succeeding every single time across k runs"* (reliability). An 85% single-run agent is only `0.85^5 = 44.4%` reliable across 5 runs — which is why deterministic tests and binding CI gates are mandatory.

---

## 6. Copy-Paste Onboarding Message for Advisors / Instructors

Send this message to new lab members via email, Slack, WhatsApp, or course syllabus:

> **Subject:** Dr. Çiğdem Avcı Research Lab — Project Onboarding & AI Assurance Infrastructure
>
> Welcome to the lab! All projects share our common engineering and agent-assisted SDLC assurance infrastructure. Please complete this onboarding guide in your first week (~20 min):
>
> - **Lab Onboarding Handbook (Single Entry Point):** https://github.com/cigdemavci/ise-lab-handbook/blob/main/README.en.md
> - **Interactive Concept Demo (explore first):** https://cigdemavci.github.io/agent-sdlc-assurance-demonstrator/?lang=en
> - **Project Template (`Use this template`):** https://github.com/cigdemavci/ise-project-template
>
> After creating your repo, make sure to activate `.github/workflows/assurance-gates.yml`, update `.github/CODEOWNERS`, and bring your `python3 -m unittest discover -s tests -v` output to our first meeting.

---

**Contact:** Dr. Çiğdem Avcı · TOBB University of Economics and Technology, Department of Computer Engineering · [GitHub Profile](https://github.com/cigdemavci)
