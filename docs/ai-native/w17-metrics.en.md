# W17 — AI-native software metrics

[Türkçe](w17-metrics.md) · [Wiki](../../WIKI_TOC.en.md)

**Status:** Educational reading and exercise, 2026-12-09. Not a production or compliance claim.

## Concept

Most discussions of how AI tools affect software development come down to one question: "Are we developing faster?" That question is both incomplete and misleading. It is incomplete because speed is only one dimension of software development; quality, maintainability, the team's knowledge and developers' workload matter at least as much. It is misleading because "speed" is usually measured in the wrong place. If an agent writes code in two minutes but reviewing it, fixing it and correcting the defects it causes in production takes two days, what should be measured is the total, not the two minutes.

A good set of metrics therefore measures **end to end**. It tracks together the time from when a change is requested until it works correctly in production; the effort spent on review and rework; defects that escape to production; and whether the code stays understandable over time. It also records the task mix. A tool that brings large gains on simple, well-defined tasks may do harm on complex, ambiguous ones. An average taken without knowing the task type hides that difference.

Metrics also have a behavioural effect. When what is measured becomes a target, people and agents start optimising that metric, and the metric stops measuring what it was meant to measure (Goodhart's law). A metric such as "lines accepted" rewards needlessly long code; "issues closed" rewards small, easy work. Metrics should therefore be used not alone but in groups that balance each other.

## Place in the literature

In the software measurement literature, the most established method for choosing metrics is the **Goal-Question-Metric (GQM)** approach of Basili et al. First a goal is defined ("understand the effect of agent assistance on our team's delivery quality"), then questions are written that would show whether the goal is met ("has the number of defects escaping to production changed?"), and finally metrics are chosen to answer each question. This order prevents starting from "what data do we have?" and attaching meaning afterwards.

For developer productivity, the **SPACE** framework of Forsgren et al. proposes five dimensions: satisfaction and well-being, performance, activity, communication and collaboration, and efficiency and flow. Its central claim is that productivity cannot be reduced to a single metric. Two controlled experiments on AI tools show why this claim matters. In the experiment by Peng et al., developers using GitHub Copilot completed a simple, well-defined task (writing an HTTP server in JavaScript) about 56% faster. In METR's 2025 experiment, by contrast, experienced developers working on real tasks in large open-source repositories they knew well took about 19% **longer** to complete tasks with AI tools, while feeling about 20% faster. The two results do not contradict each other; they measure different kinds of task in different contexts. Read together, they show why it is important to record the task mix and not to confuse perception with measurement.

## Practical guideline

Choose metrics starting from a goal, and write down which question each metric answers. Measure end-to-end time including review and rework. Balance every metric that measures speed with at least one metric that measures quality (defects escaping to production, rate of reverted changes) and one that measures maintainability. Record the task type (new feature, bug fix, refactoring, exploration) and its difficulty with every measurement.

Measure developers' perception separately, but do not substitute it for measured performance. The gap between perception and measurement is an important finding in itself. Tell the team explicitly that the metrics are used to understand the process, not to assess individuals; otherwise the Goodhart effect is unavoidable.

## Exercise

- **Task:** Using the GQM method, prepare a metrics plan for a project team in the Lab (your own group, or a hypothetical team working on `labs/video-tracking`). Let the goal be: "Understand the effect of agent assistance on our team's delivery speed and quality." Define at least four questions for this goal and at least one metric for each question. The metrics should cover at least three dimensions of SPACE. For each metric, write the data source (git history, PR records, CI results, a survey) and how often it is collected. Then try the plan on two small tasks: one well-defined (for example, adding a new event field) and one ambiguous (for example, "make the tracker more robust on noisy images"). Do each task with an agent; before starting, estimate how long it will take, and when finished, record the actual time including review and fixes.
- **Deliverable:** The GQM table (goal, questions, metrics, data sources); estimated and actual times and quality observations for the two tasks; a short analysis of how each metric could be gamed (Goodhart); a note of at most one page.
- **Assessment criteria:** Every metric is linked to a question and every question to the goal. Speed metrics are balanced with quality and maintainability metrics. The task type is recorded and the results of the two tasks are interpreted separately. The difference between estimate and actual is reported, and no general conclusion is drawn from two examples.
- **Common rules:** Record the initial revision and environment. Never include credentials, private data or unpublished research. Do not share individual performance data outside the team. Mark claims without evidence as INCONCLUSIVE.

## References

- Basili, V. R., Caldiera, G., Rombach, H. D. (1994). The Goal Question Metric Approach. *Encyclopedia of Software Engineering*, Wiley. — A method for choosing metrics starting from a goal.
- Forsgren, N., Storey, M.-A., Maddila, C., Zimmermann, T., Houck, B., Butler, J. (2021). [The SPACE of Developer Productivity: There's More to It than You Think](https://doi.org/10.1145/3454122.3454124). *ACM Queue*, 19(1), 20–48. — A multi-dimensional framework for developer productivity.
- Becker, J., Rush, N., Barnes, E., Rein, D. (2025). [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://arxiv.org/abs/2507.09089). arXiv:2507.09089 (METR). — A randomised controlled trial showing the gap between perceived and measured speed.
- Peng, S., Kalliamvakou, E., Cihon, P., Demirer, M. (2023). [The Impact of AI on Developer Productivity: Evidence from GitHub Copilot](https://arxiv.org/abs/2302.06590). arXiv:2302.06590. — Speed gains measured on a well-defined task.

The exercise is a teaching suggestion, not a reported experimental result. The references provide conceptual and empirical background; they are not proof that the exercise is effective in every context.
