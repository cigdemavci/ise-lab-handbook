# W13 — Independent oracle engineering

[Türkçe](w13-oracle.md) · [Wiki](../../WIKI_TOC.en.md)

**Status:** Educational reading and exercise, 2026-12-09. Not a production or compliance claim.

## Concept

A test has two parts: giving the system an input, and deciding whether the result is correct. The mechanism that makes the second decision is called the **test oracle**. An `assert` line, a hand-computed expected value, a reference implementation and a person inspecting the output are all oracles. Generating inputs is comparatively easy and largely automatable. The hard part is knowing what the "correct result" is for each input. The literature calls this the **oracle problem**.

An oracle is only as valuable as it is **independent** of the code under test. If the expected value is written by looking at what the code currently outputs, the test only says "whatever the code does today, it should keep doing tomorrow". That is a regression check, not a correctness check. If the code was wrong from the start, the test silently approves the defect and locks it in. An independent oracle derives the expected behaviour not from the code but from an approved specification, a physical or mathematical rule, or the judgement of someone who did not write the code.

In AI-native development this distinction becomes critical. When an agent writes both the code and the tests in the same session, the tests are usually derived from the behaviour of the code the agent just wrote. The tests pass and coverage looks high, but the oracle is circular: a wrong assumption enters the code and the test at the same time, and each confirms the other. A green test suite then shows only that the code is consistent with itself, not that it is correct. This is why, in the Lab, acceptance criteria and expected results are fixed before the code, during specification, and where possible by someone who does not write the code.

## Place in the literature

The survey by Barr et al. groups oracles into four families. **Specified oracles** derive expected behaviour from a formal or semi-formal specification, contracts or acceptance criteria. **Derived oracles** use another source of information: the output of a previous version (regression), another implementation of the same function (differential testing), or relations between inputs (metamorphic testing). **Implicit oracles** check general rules that hold for every program: no crashes, no infinite loops, no memory leaks. The **human oracle** steps in when the others are not enough, and it is the most expensive.

Two things change in the AI-native setting. First, generating tests has become almost free, so the bottleneck has moved entirely to the oracle side. The EvalPlus study by Liu et al. is a concrete example: the tests in widely used code-generation benchmarks are so weak that, once they are strengthened, a significant share of solutions counted as "correct" turn out to be wrong. Second, many AI outputs have no single correct answer. Specified oracles are then hard to build, and derived oracles, such as the metamorphic relations reviewed by Chen et al., come to the fore (see W41, planned).

## Practical guideline

Derive expected behaviour from the approved specification without looking at the generated implementation. In practice this means following a fixed order: write the acceptance criterion first, compute the expected result for each criterion from the specification, and only then run the code and compare. Label every case where you copied the expected value from the code's output explicitly as a "regression oracle", and do not count it as evidence of correctness.

To see whether the oracle actually catches anything, deliberately introduce a defect into the code (a seeded defect). A good oracle should catch it. If it does not, either the oracle is weak or the defect broke behaviour that the criteria do not cover; both are findings worth recording. This is a small, manual version of the mutation testing covered in W15.

## Exercise

- **Task:** In the `labs/video-tracking` repository, `SyntheticSource` draws objects at known positions: the apples start at `(32, 32)` and `(105, 78)`, the pear at `(177, 40)`, and each moves one pixel to the right per frame. This is a ground truth known **outside** the code. Using only this information, and without looking at any `Tracker` output, write an oracle function that computes the expected object positions and identities for every frame. Then write two kinds of test:
  1. **Independent oracle test:** compares the facade's output with the expected values you computed (with a reasonable pixel tolerance).
  2. **Snapshot test:** saves the facade's current output to a file and compares later runs against that file.

  Then introduce a defect into `Tracker.update`. For example, change the matching condition from `distance <= 25 ** 2` to `distance <= 0`; because the objects move one pixel per frame, this assigns new identities on every frame (IDs become 4, 5, 6, … instead of 1, 2, 3). Note: a small but non-zero threshold such as `2 ** 2` does not produce this defect; first confirm that the defect you choose really breaks behaviour. Regenerate the snapshot **after** introducing the defect, and compare whether each test catches it.
- **Deliverable:** the oracle function and both tests (under `tests/`), test output for the version with and without the defect, and an ADR of at most one page. The ADR must explain which test caught the defect, why the other could not, and for what purpose (under what label) the snapshot test should be kept in the project.
- **Assessment criteria:** The oracle computes expected values only from the scene definition and does not use `Tracker` or `TrackingFacade` output. The independent oracle test catches the seeded defect. The ADR explains, using the concept of oracle independence, why the snapshot test approved the defect. If an agent was used, the ADR states whether the oracle was written before or after the agent wrote the code.
- **Common rules:** Record the initial revision and environment. Never include credentials, private data or unpublished research. Mark claims without evidence as INCONCLUSIVE.

## References

- Barr, E. T., Harman, M., McMinn, P., Shahbaz, M., Yoo, S. (2015). [The Oracle Problem in Software Testing: A Survey](https://doi.org/10.1109/TSE.2014.2372785). *IEEE Transactions on Software Engineering*, 41(5), 507–525. — Classification of oracle types and the conceptual basis for this section.
- Chen, T. Y., Kuo, F.-C., Liu, H., Poon, P.-L., Towey, D., Tse, T. H., Zhou, Z. Q. (2018). [Metamorphic Testing: A Review of Challenges and Opportunities](https://doi.org/10.1145/3143561). *ACM Computing Surveys*, 51(1), Article 4. — The main method for building derived oracles when the correct answer is unknown.
- Liu, J., Xia, C. S., Wang, Y., Zhang, L. (2023). [Is Your Code Generated by ChatGPT Really Correct? Rigorous Evaluation of Large Language Models for Code Generation](https://arxiv.org/abs/2305.01210). *NeurIPS 2023*. — Empirical evidence that weak oracles make AI-generated code look better than it is.

The exercise is a teaching suggestion, not a reported experimental result. The references provide conceptual and empirical background; they are not proof that the exercise is effective in every context.
