# W16 — Risk-adaptive quality gates

[Türkçe](w16-quality-gates.md) · [Wiki](../../WIKI_TOC.en.md)

**Status:** Educational reading and exercise, 2026-12-09. Not a production or compliance claim.

## Concept

A quality gate is the set of conditions a change must meet to move to the next stage: tests passing, code review approved, a security scan coming back clean, and so on. In the classical approach gates are usually uniform; every change goes through the same checks. This has two problems. Low-risk changes (fixing a typo) are slowed down for no reason. High-risk changes (changing a security policy) go through the same scrutiny as an ordinary change and are therefore not examined closely enough.

Risk-adaptive quality gates apply different levels of scrutiny depending on the risk of the change. Risk is usually assessed along two dimensions. **Impact** is how much harm the change would do if it were wrong: does it affect only a document, or the security boundary of the whole system? **Reversibility** is how easily the error can be corrected: is reverting a commit enough, or is published data or a result already sent to a user involved? Changes with high impact that are hard to reverse should pass through the strictest gate.

In AI-native development this approach is a necessity. Agents produce large numbers of changes; applying the same intensity of human review to all of them is impossible. Applying none is unacceptable. Classification by risk is how human attention is directed to where it is needed most. The A/B/C classes in the Lab's Human-on-the-Loop workflow are a concrete application of this principle: class A changes merge automatically once the gates are green and the veto window has elapsed, class B needs a CODEOWNER approval, and class C (policy, thresholds, CI configuration) changes only by human decision.

## Place in the literature

The counterpart of this idea in software testing is **risk-based testing**. The taxonomy by Felderer and Schieferdecker groups risk-based testing approaches into three top-level classes: the sources of risk (risk drivers), how risk is assessed (risk assessment), and how the assessment steers the test process (risk-based test process). The taxonomy gives an orderly set of questions to ask when designing a quality gate: what do we base risk on, how do we measure it, and how do we change the scrutiny according to the result?

For the "how bad could it be" dimension of risk, the dependability literature provides a common vocabulary. The taxonomy by Avizienis et al. distinguishes the concepts of fault, error and failure, and defines a system's dependability through the attributes of availability, reliability, safety, confidentiality, integrity and maintainability. When assessing a change's impact, asking "which attribute does this change put at risk?" turns classification from intuition into something that can be justified. In domains such as space and aviation, different verification requirements are defined according to the criticality category of each component; the Lab's ECSS tailoring table is an educational example of this approach. NIST SSDF likewise defines secure development practices to be tailored to risk.

## Practical guideline

Classify changes by impact and reversibility, and write down explicitly which gates each class requires. Tie the classification as far as possible to machine-checkable rules such as file paths, but always make the default the stricter class for cases a rule does not cover. An unknown path should fall into a class that requires approval, not into the auto-merge class. If a change touches several files, it takes the class of the highest-risk file.

Require independent approval for high-risk changes. Independence means that the approver is not the person or agent that wrote the change and, where possible, brings a different perspective. Changes to the gates themselves (thresholds, CI configuration, classification rules) must always be in the highest class. Otherwise an agent could loosen a gate so that its own change gets through.

## Exercise

- **Task:** Assess the six changes below for impact and reversibility, and place each into class A, B or C. For each, write which gates it needs.
  1. Fixing a typo in `README.md`.
  2. Adding a new test under `labs/video-tracking/tests/`.
  3. Changing the expected value in an existing test.
  4. Raising the matching threshold in `Tracker` from `25 ** 2` to `40 ** 2`.
  5. Adding a new dependency to `requirements.txt`.
  6. Lowering the mutation threshold in the CI workflow from 0.80 to 0.70.

  Then compare your classification with the `policy/autonomy.json` file in the `agentic-pattern-library` repository. How would the policy classify these six cases? Where does it differ from yours, and which is more defensible? Finally, find a scenario in which one of these six changes could fall into the wrong class in a way the rules do not anticipate.
- **Deliverable:** A justified classification table (change, impact, reversibility, class, required gates); the comparison with the policy; a description of the scenario the rules leave open, and a proposed rule to close that gap.
- **Assessment criteria:** Each classification is justified in terms of impact and reversibility, not intuition alone. It is explained why changes 3 and 6 (changing an existing test and a threshold) are riskier than an ordinary code change. The gap found is realistic and the proposed rule is machine-checkable.
- **Common rules:** Record the initial revision and environment. Never include credentials, private data or unpublished research. Mark claims without evidence as INCONCLUSIVE.

## References

- Felderer, M., Schieferdecker, I. (2014). [A Taxonomy of Risk-Based Testing](https://doi.org/10.1007/s10009-014-0332-3). *International Journal on Software Tools for Technology Transfer*, 16, 559–568. — A framework for classifying risk-based testing approaches.
- Avizienis, A., Laprie, J.-C., Randell, B., Landwehr, C. (2004). [Basic Concepts and Taxonomy of Dependable and Secure Computing](https://ieeexplore.ieee.org/document/1335465). *IEEE Transactions on Dependable and Secure Computing*, 1(1), 11–33. — Dependability attributes and the fault/error/failure distinction for assessing impact.
- NIST (2022). [Secure Software Development Framework (SSDF) Version 1.1, SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final). — Government guidance (not a peer-reviewed publication); tailoring secure development practices to risk.

The exercise is a teaching suggestion, not a reported experimental result. The references provide conceptual and empirical background; they are not proof that the exercise is effective in every context.
