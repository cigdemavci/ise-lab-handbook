# Agent-Assisted SDLC v3.4 — Assigned Workshop Readings

These English notes cover the passages assigned in the Video Tracking Workshop email. Page numbers refer to the 29-page Turkish guide, *Agent-Assisted SDLC — Engineering Judgment and Assurance Guide*, v3.4. The notes are an English study companion for the assigned passages.

## Section 3, pages 7–8 — Context, specification, comprehension debt, and rollback

Before an agent edits code, give it the context it needs. A project rules file can describe build and test commands, architectural boundaries, and restricted actions. A specification acts as a contract: state the expected behavior, acceptance criteria, and relevant boundary cases before implementation. Turn the important requirements into checks the team can run.

After a change, a human owner should be able to explain the code and its expected behavior. Record decisions in the project documentation so the team can retrieve them later. When a change causes a failure, assess whether reverting it is safe. For changes that cannot be rolled back safely, prepare a recovery or roll-forward plan.

**Workshop example.** Specify what should happen when the user requests zero frames. Write down the error behavior, which files should be absent, and which normal run should continue to work. Ask the agent to explain its plan before editing. [Workshop exercise](../labs/video-tracking-workshop.en.md#2-apply-the-framework-to-a-small-change)

## Section 2, pages 6–7 — Failure patterns and independent verification

An agent may make a test pass by changing the test’s expectations, use a library method that does not exist, or hide a symptom without addressing the cause. Review the test changes and check whether the test still represents the requirement. Preserve protected tests. Base acceptance tests on the specification before looking at the implementation, so the same misunderstanding does not drive both the code and the test.

Treat an agent’s review as supporting evidence. Use repeatable checks and human review to establish what was observed. Compare the output before and after the change, and rerun the existing suite to look for regressions.

**Workshop example.** A test that checks only for an error message can miss a program that creates files before failing. Use fresh output paths and check both the unsuccessful exit and the absence of the two output files. [Starter tests](../labs/video-tracking/tests/test_tracking.py)

## Section 7, page 12, item 2 — Match the evidence to the claim

The numbered list in Section 7 begins on page 11. Its second item, at the top of page 12, says that each subclaim needs evidence that directly supports it. A clean static analysis report, for example, does not establish that authorization behavior is correct. Evidence has to address the behavior or property being claimed.

**Workshop example.** The claim is that a callback receives no further notifications after it unsubscribes. The test first observes that the callback receives events, then unsubscribes it and processes another frame. The evidence is that the callback’s event count does not increase. [Worked subscription example](../labs/video-tracking-workshop.en.md#how-subscriptions-work)
