# W11 — Eval-driven development

[Türkçe](w11-eval-driven.md) · [Wiki](../../WIKI_TOC.en.md)

**Status:** Educational reading and exercise, 2026-12-09. Not a production or compliance claim.

## Concept

Eval-driven development is test-driven development (TDD) adapted to probabilistic systems. In TDD you first write a failing test and then the code that makes it pass. In eval-driven development you first fix an **evaluation set** and an **acceptance threshold**; every change to the system (a prompt, a model, a tool, an agent instruction) is measured on that set, and a change that does not meet the threshold is not accepted. The difference is that a unit test either passes or fails, whereas an eval set produces a rate. "On what share of tasks is the result correct?" replaces a single true/false question.

The strength of the approach comes from ordering. If the eval set and the threshold are frozen **before** any change is made, the measurement cannot be tailored after the fact. In the opposite case, where we first improve the system and then choose a criterion, we tend, without noticing, to pick the examples on which the system looks good. For the same reason the eval set is split in two: a **development set** that we look at while working, and a **held-out set** that is run only once, at the very end. Improving repeatedly on the development set fits the system to those examples (overfitting); the only way to notice is to measure performance on examples nobody has looked at.

This discipline matters especially in AI-native development, because most changes made when working with agents are not code but text: one sentence of a prompt, a rule in `AGENTS.md`, a tool description. The effect of such changes cannot be predicted by intuition. Adding a sentence can raise success on one task and lower it on another. The eval set is the instrument for judging these changes with measured evidence instead of "it feels better".

## Place in the literature

In classical software engineering the counterparts of this idea are acceptance testing and regression testing: acceptance criteria are written in advance, and the regression suite runs after every change. In machine learning, the training/validation/test split and the rule of looking at the test set only at the end are practices that are decades old. Eval-driven development combines the two.

The evaluation literature for large language models offers two important lessons. First, success in code generation must be measured over several samples, not a single attempt; the HumanEval work of Chen et al. proposes the pass@k metric and an unbiased way to estimate it. Second, a single metric is misleading; the HELM work of Liang et al. argues for reporting several dimensions together, such as calibration, robustness, fairness and efficiency alongside accuracy. NIST's Generative AI profile likewise treats evaluation not as a one-off activity but as a risk management activity that continues throughout the life cycle.

## Practical guideline

Freeze and version a labelled evaluation set and an acceptance threshold before making any improvement. Split the set into development and held-out parts; run the held-out set only for the final decision, and only once. For each eval case, record the input, the expected result (or the rule that checks it) and the source of that expectation (which specification item).

When setting the threshold, do not look only at average success. Add a separate rule for critical cases, such as "these cases must always pass"; an average of 90% can hide failure on all three of the most important scenarios. For stochastic systems, run every case several times (see W14).

## Exercise

- **Task:** In the `labs/video-tracking` repository, build a small eval set describing tracking behaviour. Each case consists of a scene (a sequence of frames and the detections in each frame) and the expected sequence of events (`created`, `moved`, `lost`, `recovered`, `removed`). You can produce cases by passing detection lists directly to `Tracker.update`. Write at least 10 cases: a single object, two objects of the same kind, an object that disappears for one frame and comes back, an object that exceeds the `max_missed` limit, two objects passing close to each other, and so on. Derive the expected events only from the specification and the event definitions. Split the set into 6 development and 4 held-out cases and commit it. Then ask an agent, showing it only the development set, to improve one tracker behaviour (for example, keeping identities from swapping when objects pass close to each other). After the agent's change, run the development set first, and finally run the held-out set once.
- **Deliverable:** The eval set file and its runner; the commit that froze the eval set and the commit of the agent's change (evidence of ordering); development and held-out results; an ADR of at most one page.
- **Assessment criteria:** The eval set was frozen in a commit before the agent's change. Each case's expected result is linked to a specification item. The held-out set was run only once and its result was reported unchanged, even if it was poor. The ADR interprets the difference between development and held-out results and decides, against the threshold, whether to accept the change.
- **Common rules:** Record the initial revision and environment. Never include credentials, private data or unpublished research. Mark claims without evidence as INCONCLUSIVE.

## References

- Chen, M. et al. (2021). [Evaluating Large Language Models Trained on Code](https://arxiv.org/abs/2107.03374). arXiv:2107.03374. — HumanEval and the pass@k metric; the basis for multi-sample evaluation of code generation.
- Liang, P. et al. (2023). [Holistic Evaluation of Language Models](https://arxiv.org/abs/2211.09110). *Transactions on Machine Learning Research*. — Principles of multi-dimensional, standardized evaluation.
- NIST (2024). [Artificial Intelligence Risk Management Framework: Generative AI Profile (NIST AI 600-1)](https://doi.org/10.6028/NIST.AI.600-1). — Government guidance (not a peer-reviewed publication); positions evaluation as a risk management activity across the life cycle.

The exercise is a teaching suggestion, not a reported experimental result. The references provide conceptual and empirical background; they are not proof that the exercise is effective in every context.
