# W14 — Stochastic regression

[Türkçe](w14-stochastic.md) · [Wiki](../../WIKI_TOC.en.md)

**Status:** Educational reading and exercise, 2026-12-09. Not a production or compliance claim.

## Concept

Classical regression testing rests on a deterministic assumption: the same code with the same input produces the same result every time it runs. So if a test passed once, it is expected to keep passing as long as the code does not change. In systems that contain a language model or an agent, this assumption does not hold. The same task, with the same prompt and the same model, run five times, may succeed three times and fail twice. Setting the temperature to zero does not remove this, because provider-side batching, hardware differences and model updates can all change the output.

The question "is there a regression?" therefore becomes a statistical question. The result of a single run says almost nothing. If a task failed once with a new prompt, that could be a regression or just an unlucky attempt. The right question is: what is the success rate over repeated attempts under the same conditions, how uncertain is that rate, and is the new configuration meaningfully worse than the old one?

Two different measures must be kept apart here. **pass@k** is the probability that **at least one** of k attempts succeeds; it answers "can the system do this task?". **pass^k** is the probability that **all** k attempts succeed; it answers "can I rely on the system to do this task every time?". In production an agent usually works with a single attempt and the user expects a correct result every time, so the relevant reliability measure is pass^k. A system that succeeds 85% of the time on a single attempt succeeds on all of five consecutive attempts only 0.85⁵ ≈ 44% of the time, if attempts are independent.

## Place in the literature

In classical software engineering the close relative of this problem is **flaky tests**: tests that sometimes pass and sometimes fail although the code has not changed. The survey by Parry et al. systematically reviews the typical causes of flakiness (concurrency, test-order dependency, timing, external resources) and detection methods (re-running the test repeatedly, changing the order). The most important lesson this literature offers the AI-native setting is that when a test result varies, you must first find the source of the variation. Does the variation come from the test itself (a flaky test) or from the nature of the system under test (a stochastic system)? They need different remedies: a flaky test is fixed, while a stochastic system is assessed statistically.

On the AI side, Chen et al. defined the pass@k metric and its unbiased estimator. The τ-bench work of Yao et al. proposed the pass^k metric for reliability and showed that even the strongest models solved fewer than half of the tasks on a single attempt, and that the rate of succeeding on all eight attempts fell below 25% in some domains. This result makes concrete how large the gap between "the model can do this task" and "the model does this task reliably" can be.

## Practical guideline

Run repeated trials with a fixed configuration (model version, prompt, tools, environment). For each task, report not just the best result but the outcome of every attempt: the success rate, a confidence interval for that rate, and how often all attempts succeeded. With few attempts the rates are very noisy; 4 successes in 5 attempts is consistent with a true success rate anywhere between about 38% and 96% (95% Wilson interval). Reporting this uncertainty is more honest than giving a single percentage.

When building a regression gate, set the threshold with this uncertainty in mind. A rule such as "reject if pass^5 falls below the baseline" can raise false alarms if the difference between baseline and candidate is not larger than the noise. Measure the variability first, then set the threshold. Computing pass^k as the k-th power of pass@1 assumes that attempts are independent; in reality failures on the same task can be correlated (if the model always misunderstands a task in the same way), so where possible compute pass^k directly from the observed sequences.

## Exercise

- **Task:** Make a two-stage measurement.
  1. **Deterministic baseline:** Run the `labs/video-tracking` test suite 20 times without any change and record each test's result. This suite should be deterministic; if any test gives a different result even once, that is a flaky-test finding and its cause must be investigated.
  2. **Stochastic measurement:** Using the eval runner from Lab-04 or a simple script of your own, have an agent perform the same task (for example, a behaviour change from the W11 eval set) 5 times with the same configuration, and record whether each attempt passes the acceptance tests. Then change exactly one thing in the configuration (add a sentence to the prompt, use a different model) and repeat the measurement.
- **Deliverable:** The deterministic baseline results; raw per-attempt results for both configurations; the observed pass@1, pass@5 and pass^5; a confidence interval for pass@1 (for example a Wilson interval); an ADR of at most one page.
- **Assessment criteria:** The deterministic baseline and the stochastic measurement are reported separately, and the source of variability is explained for each. pass^5 is computed both from the observed sequences and under the independence assumption, and the two values are compared. The ADR discusses, on the basis of the confidence intervals, whether the difference between the two configurations can be distinguished from noise, and does not draw a conclusion from a single attempt.
- **Common rules:** Record the initial revision and environment. Never include credentials, private data or unpublished research. Mark claims without evidence as INCONCLUSIVE.

## References

- Yao, S., Shinn, N., Razavi, P., Narasimhan, K. (2025). [τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](https://arxiv.org/abs/2406.12045). *ICLR 2025*. — pass^k as a reliability metric and findings on agents' inconsistency across repeated attempts.
- Parry, O., Kapfhammer, G. M., Hilton, M., McMinn, P. (2021). [A Survey of Flaky Tests](https://doi.org/10.1145/3476105). *ACM Transactions on Software Engineering and Methodology*, 31(1), Article 17. — Causes of flaky tests and methods for detecting them.
- Chen, M. et al. (2021). [Evaluating Large Language Models Trained on Code](https://arxiv.org/abs/2107.03374). arXiv:2107.03374. — The pass@k metric and its unbiased estimator.

The exercise is a teaching suggestion, not a reported experimental result. The references provide conceptual and empirical background; they are not proof that the exercise is effective in every context.
