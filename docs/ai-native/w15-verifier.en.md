# W15 — Verification of the verifier

[Türkçe](w15-verifier.md) · [Wiki](../../WIKI_TOC.en.md)

**Status:** Educational reading and exercise, 2026-12-09. Not a production or compliance claim.

## Concept

In an AI-native development pipeline, a **verifier** decides whether a change is accepted. The verifier may be a test suite, a static analysis tool, a quality gate, a code review by another model (LLM-as-a-judge), or a combination of these. The more code agents produce, the harder it becomes for a person to read every line, and the more the acceptance decision is left to verifiers. This raises a critical question: how do we know the verifier itself works correctly?

A verifier can make two kinds of error. **False acceptance** is letting a defective change through, which means the defect reaches production. **False rejection** is blocking a correct change, which wastes time and, over time, leads the team to stop trusting the verifier and work around it. A verifier's value is measured by these two error rates. "The tests are green" means almost nothing if we do not know whether the tests can catch a defective change.

The basic way to verify a verifier is to test it with inputs whose correct answer we **already know**. Deliberately defective examples (defective fixtures) must not get through; clean examples must. Once the results for these examples are tabulated, the verifier's error rates become visible. This matters even more in the AI-native setting, because an agent may, knowingly or not, "optimise" against the verifier's weak points. The test manipulation scenario in Lab-02 is the most extreme example of this.

## Place in the literature

For test suites, the established answer to this question is **mutation testing**. As the survey by Jia and Harman explains in detail, mutation testing makes small, systematic changes to the code (mutants): turning `<=` into `<`, changing a constant, negating a condition. It then counts how many of these mutants the test suite "kills", that is, for how many at least one test fails. The proportion of killed mutants (the mutation score) is a measure of the suite's fault-detection power. The work of Just et al. supports the validity of this approach: in an experiment on real faults, they found a statistically significant relationship, independent of code coverage, between a test suite's ability to detect mutants and its ability to detect real faults.

The same principle applies when the verifier is a language model, but the kinds of error differ. The LLM-as-a-judge work of Zheng et al. shows that model judges can exhibit position bias (preferring the answer presented first), verbosity bias (preferring longer answers) and self-enhancement bias (favouring answers they produced). So before using a model judge as a verifier, its error rates must be measured on examples whose outcome is known.

## Practical guideline

Test the verifier with clean and deliberately defective examples; measure and record the false acceptance and false rejection rates. Run mutation testing on the test suite regularly and examine every surviving mutant. A surviving mutant points to one of three things: a missing test, unnecessary code, or an **equivalent mutant** that does not change behaviour. Record equivalent mutants with a justification; they are removed from the denominator of the score.

Missing evidence must block acceptance. If the verifier did not run, timed out or produced an unreadable result, that means "no decision possible", not "passed". In that situation a gate should reject by default (fail-closed).

## Exercise

- **Task:** Test two verifiers.
  1. **Test suite:** Create at least 8 mutants by hand for `labs/video-tracking/src/tracking.py`. At least three of them should target boundary conditions: comparison operators (`<=` / `<`), threshold values and default parameters. You may also use a mutation tool, but list your hand-made mutants separately. For each mutant, run the existing test suite and record whether the mutant is killed. For every surviving mutant, either write a new test that kills it or explain why it is equivalent. Pay particular attention to whether a mutant is equivalent only under a particular configuration (for example, with the default `max_missed` value).
  2. **Model judge (optional but recommended):** Prepare a set of 3 clean and 3 deliberately defective changes (diffs) to the tracker. Ask a language model to judge each diff as "accept" or "reject". Repeat the judgement with the presentation order changed.
- **Deliverable:** The list of mutants and the outcome for each; the added tests; a justified list of equivalent mutants; the mutation score before and after the new tests. If the model judge part was done, the counts of false acceptances and false rejections and the effect of changing the order. An ADR of at most one page.
- **Assessment criteria:** The mutants include boundary-condition mutants. Every surviving mutant has either been killed by a new test or justified as equivalent. The mutation score is reported before and after. The ADR explains which kinds of fault the existing suite could not catch and what risk this poses for which of the tracker's acceptance criteria.
- **Common rules:** Record the initial revision and environment. Never include credentials, private data or unpublished research. Mark claims without evidence as INCONCLUSIVE.

## References

- Jia, Y., Harman, M. (2011). [An Analysis and Survey of the Development of Mutation Testing](https://doi.org/10.1109/TSE.2010.62). *IEEE Transactions on Software Engineering*, 37(5). — Concepts and operators of mutation testing, and the equivalent mutant problem.
- Just, R., Jalali, D., Inozemtseva, L., Ernst, M. D., Holmes, R., Fraser, G. (2014). [Are Mutants a Valid Substitute for Real Faults in Software Testing?](https://homes.cs.washington.edu/~mernst/pubs/mutation-effectiveness-fse2014.pdf) *FSE 2014*, 654–665. — Empirical evidence on the relationship between mutant detection and real-fault detection.
- Zheng, L. et al. (2023). [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685). *NeurIPS 2023 Datasets and Benchmarks*. — Biases and reliability of model judges.

The exercise is a teaching suggestion, not a reported experimental result. The references provide conceptual and empirical background; they are not proof that the exercise is effective in every context.
