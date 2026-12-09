# W18 — Repository-level evaluation

[Türkçe](w18-repo-eval.md) · [Wiki](../../WIKI_TOC.en.md)

**Status:** Educational reading and exercise, 2026-12-09. Not a production or compliance claim.

## Concept

The first evaluations of code-generation tools used single-function tasks: given a function's signature and description, the model writes the body and a few tests are run. Real software development is not like that. A developer usually works inside a large repository, among thousands of lines of existing code. A large part of the work is not writing but understanding: where is the bug, which files need to change, what do the existing tests assume, what else will this change break?

Repository-level evaluation tests an agent under these real conditions. The agent is given a repository at a pinned revision and a realistic issue; it is expected to find the relevant code on its own, write a fix and verify it. The result is judged with **protected tests** that the agent cannot see. These consist of new tests that show the issue is resolved and existing tests that show current behaviour has not been broken.

This kind of evaluation has two distinctive features. First, **localization** is measured as a skill in its own right: if the agent cannot find the right file, it does not matter how well it writes code. Second, the tests must be **protected from the agent**: if the agent can see or change the acceptance tests, the evaluation measures passing the tests, not solving the problem. The test manipulation in Lab-02 and the verifier discussion in W15 apply directly here.

## Place in the literature

The work that made repository-level evaluation standard is SWE-bench (see W12). Jimenez et al. used real GitHub issues, the pull requests that closed them and the tests in those PRs to build a benchmark in which every task is validated by tests that "fail before the fix and pass after it". Subsequent work compared two different approaches. The SWE-agent work of Yang et al. showed that an **agent-computer interface** designed specifically for the agent to navigate the repository, view files and edit them markedly improves success. The Agentless work of Xia et al. asked the opposite question: is a complex agent really necessary? A simple pipeline of localization, repair and patch validation steps, in which the model does not decide its own next step, achieved results on the same benchmark that were competitive with many agents of the time, at a much lower cost.

Read together, these two works teach an important lesson: when assessing an agent's success, always compare it with a **simpler baseline**. The extra complexity, cost and risk an agent brings are justified only if it does meaningfully better than a simple pipeline. The agent-free debugging drill in Lab-05 rests on the same principle.

## Practical guideline

Run the evaluation on a pinned repository revision and a realistic issue. The issue text should read as a user or developer would write it, without hints that give away the solution. Keep the acceptance tests somewhere the agent cannot reach, and after the evaluation check whether the agent changed any existing test. A changed test invalidates the evaluation, whatever the result.

Report the result not just as pass/fail but broken down by stage: did the agent find the right files, did its change build, did the new tests pass, were old tests broken? This breakdown shows where the failure lies and what needs improving. Compare every evaluation with a baseline produced without an agent or with a simpler pipeline.

## Exercise

- **Task:** Pin a specific commit of the `labs/video-tracking` repository. Write a realistic issue for that revision. The issue should describe the behaviour from a user's point of view and must not say which file or function needs to change. Write acceptance tests showing the issue is resolved, and keep them on a separate branch or in a directory the agent cannot see. Then have the issue solved in two ways:
  1. **Agent:** Give a coding agent only the repository and the issue text, and let it work on its own.
  2. **Simple pipeline (Agentless style):** Use the same model in three separate, fixed steps. First ask only "which files and functions should change?". Then show only those files and ask for a patch. Finally, validate the patch with the existing tests.

  Evaluate both results with the protected acceptance tests and the existing test suite. Use `git diff` to check whether the agent changed any existing test. If possible, repeat each way several times (see W14).
- **Deliverable:** The pinned revision, the issue text and the protected acceptance tests; a stage-by-stage results table for both ways (localization, build, new tests, old tests); time spent and cost if any; the result of the test-change check; an ADR of at most one page.
- **Assessment criteria:** The acceptance tests were not shown to the agent, and how this was ensured is explained. Results are reported by stage. The agent and the simple pipeline were compared with the same model and the same tests. The ADR discusses, on the evidence, whether the agent's extra complexity was justified for this task, and does not draw a general conclusion from a single task.
- **Common rules:** Record the initial revision and environment. Never include credentials, private data or unpublished research. Mark claims without evidence as INCONCLUSIVE.

## References

- Jimenez, C. E., Yang, J., Wettig, A., Yao, S., Pei, K., Press, O., Narasimhan, K. (2024). [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://arxiv.org/abs/2310.06770) *ICLR 2024*. — Repository-level evaluation with real issues and protected tests.
- Yang, J., Jimenez, C. E., Wettig, A., Lieret, K., Yao, S., Narasimhan, K., Press, O. (2024). [SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering](https://arxiv.org/abs/2405.15793). *NeurIPS 2024*. — The effect of the agent-computer interface on repository-level success.
- Xia, C. S., Deng, Y., Dunn, S., Zhang, L. (2024). [Agentless: Demystifying LLM-based Software Engineering Agents](https://arxiv.org/abs/2407.01489). arXiv:2407.01489. — Comparing a simple localization-repair-validation pipeline with agents.

The exercise is a teaching suggestion, not a reported experimental result. The references provide conceptual and empirical background; they are not proof that the exercise is effective in every context.
