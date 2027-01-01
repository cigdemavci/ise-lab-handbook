# Lab infrastructure and how to read research results

[Türkçe](lab-infrastructure.md) · [Student handbook](../README.en.md) · [Wiki index](../WIKI_TOC.en.md)

**1 January 2027** · In selected pilot projects, the workflow brings experiment results and open review items together in a dashboard. Each report covers a single run. The researcher reviews the evidence and the reasoning behind each recommendation before deciding what to do next.

## Which record should I use?

| Record | Question it answers |
| --- | --- |
| Task or pull request | What behavior will change? What evidence is missing? |
| Workflow review request | Which draft needs review, and by whom? The request itself grants no approval. |
| Experiment report | Which conditions ran? Where did the measurements meet the criterion? |
| Researcher's decision | Why did the researcher accept, modify or defer the recommendation? |

Before reusing a method in another project, check its version, conditions of use and required approvals.

## How to follow a change

1. **State your expectation.** Describe the behavior you plan to change and how you will measure success in the task record. Identify the version you will use for comparison.
2. **Review the checks.** Run the project tests. Check the continuous integration (CI) results on your pull request (PR). List the checks that passed separately from those that did not run.
3. **Check experiment coverage.** If you have access to the pilot, open the run for the relevant revision in GitHub Actions. Download the report package. Match the run number on the dashboard to GitHub Actions and confirm the code revision on the run page. Record any missing report or experiment that the workflow did not select. Keep earlier results clearly dated.
4. **Prepare for review.** Record your expectation, observation, open question and proposed next step in the project workspace. If your project has no dashboard, use the test report and experiment records to collect the same information.

## What does the recommendation mean?

| Recommendation | What to bring to the review |
| --- | --- |
| Advance | Identify the conditions that met the criterion and the assumption to test next. |
| Revise | Identify what changed. Separate differences in the environment, method and results. |
| Run another experiment | Pick a missing condition or one with inconsistent results. Define the comparison criterion before repeating the experiment. |
| Pause the experiment | Preserve the failed run record. Explain what needs to be resolved before resuming. |

**Example.** A video tracker passed its tests, but the run skipped low light. You could report “We have yet to measure tracking performance in low light. I propose comparing the same scene under two lighting conditions.”

CI enforces the project's required technical checks. Researchers interpret the scientific findings. Dashboard recommendations grant no permission to merge code or publish results. Use only examples cleared for public sharing on open pages. Keep run logs, personal information and restricted links within the project.

[Video tracking workshop](../labs/video-tracking-workshop.en.md) · [Human oversight of workflows](human-on-the-loop-tutorial.en.md)
