# W12 — Benchmark engineering

[Türkçe](w12-benchmark.md) · [Wiki](../../WIKI_TOC.en.md)

**Status:** Educational reading and exercise, 2026-12-09. Not a production or compliance claim.

## Concept

A benchmark is a fixed set of tasks and evaluations designed to compare several systems under the same conditions. The eval set in W11 is an internal tool a team uses while developing its own system; a benchmark is usually shared, published and used to rank systems against each other. That difference raises the stakes: a flaw in a benchmark misleads not just one team but everyone who makes decisions based on it.

Benchmark engineering is the work of making sure a benchmark really measures what it claims to measure. There are three typical problems. **Validity:** the task statement may be ambiguous, and the acceptance tests may reject a correct solution or accept a wrong one. **Leakage and contamination:** the solutions to the tasks may have been part of the evaluated model's training data, in which case the benchmark measures memorisation rather than capability. **Oracle ambiguity:** for tasks with more than one correct solution, the tests may accept only one of them.

These problems are both more frequent and more important in the AI-native setting. Much of what is publicly claimed about agents and models rests on scores from a handful of benchmarks. Those scores appear in company announcements, purchasing decisions and research papers. The first question a student should ask when reading a benchmark result is: "what does this score measure, and what does it not measure?"

## Place in the literature

Software engineering has a long benchmark culture: collections of real faults built for fault localisation and repair research are examples. The lesson from those collections is that every task must be reproducible (pinned revision, pinned environment) and validated by tests that "fail before the fix and pass after it".

The most influential coding benchmark of the AI-native era is SWE-bench. Jimenez et al. used real GitHub issues and the pull requests that closed them in 12 popular Python repositories to build about 2,300 tasks, each validated by tests that fail before the fix and pass after it. In the same period, the EvalPlus work of Liu et al. extended the tests of a widely used code-generation benchmark by about 80 times with automatically generated inputs, showing that a significant share of solutions counted as "correct" were in fact wrong, with pass@k scores dropping by up to 19–29%. Sainz et al. argue that the extent of data contamination is usually unknown and must be measured separately for each benchmark. Read together, these three works lead to one conclusion: a benchmark's value depends as much on the strength of its tests and the "cleanliness" of its data as on the realism of its tasks.

## Practical guideline

Before adding a task to a benchmark, audit its validity: is the task statement understandable on its own; do the acceptance tests pass with the reference solution and fail without it; is there a test that unfairly rejects a reasonable alternative solution? Record the leakage risk: has the task's solution been published in a public repository or on the web, and since when? For tasks with oracle ambiguity, either fix them by extending the tests or remove them from the benchmark and report why.

Version the benchmark. When a task is added or removed or a test changes, the version number should change, and scores should be compared only on the same version. In every results report, state the benchmark version, the excluded tasks and the reasons for excluding them.

## Exercise

- **Task:** Build a small 5-task benchmark for the `labs/video-tracking` repository. Each task consists of an issue text, a pinned starting revision, a reference solution and acceptance tests that are kept hidden. The tasks should be realistic: a bug fix, a behaviour change, a new event type, and so on. Then audit each task:
  1. Do the acceptance tests fail at the starting revision and pass with the reference solution?
  2. Is there a detail the tests expect that the task text does not state?
  3. Can you write a reasonable alternative solution that the tests reject? Try to write one for at least one task.
  4. Contamination risk: because this repository is public, could the reference solution or a similar change have been part of a model's training data?
- **Deliverable:** The benchmark files (task texts, revisions, tests), an audit table completed for each task, a version number and the reasons for any excluded tasks. A note of at most one page explaining what the benchmark measures and what it does not.
- **Assessment criteria:** Each task has "fails before, passes after" evidence. The audit found at least one problem and records how it was resolved (extending tests, clarifying the text, or excluding the task). Contamination risk was not ignored but explicitly assessed. The note states which claims this benchmark's results cannot support.
- **Common rules:** Record the initial revision and environment. Never include credentials, private data or unpublished research. Mark claims without evidence as INCONCLUSIVE.

## References

- Jimenez, C. E., Yang, J., Wettig, A., Yao, S., Pei, K., Press, O., Narasimhan, K. (2024). [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://arxiv.org/abs/2310.06770) *ICLR 2024*. — A method for building repository-level benchmarks from real issues.
- Liu, J., Xia, C. S., Wang, Y., Zhang, L. (2023). [Is Your Code Generated by ChatGPT Really Correct? Rigorous Evaluation of Large Language Models for Code Generation](https://arxiv.org/abs/2305.01210). *NeurIPS 2023*. — Empirical evidence of how weak benchmark tests inflate scores.
- Sainz, O., Campos, J., García-Ferrero, I., Etxaniz, J., Lopez de Lacalle, O., Agirre, E. (2023). [NLP Evaluation in trouble: On the Need to Measure LLM Data Contamination for each Benchmark](https://doi.org/10.18653/v1/2023.findings-emnlp.722). *Findings of EMNLP 2023*. — Definition of contamination and the case for measuring it per benchmark.

The exercise is a teaching suggestion, not a reported experimental result. The references provide conceptual and empirical background; they are not proof that the exercise is effective in every context.
