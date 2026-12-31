# Video Tracking Workshop

[Turkish version](video-tracking-workshop.md) · [English table of contents](../WIKI_TOC.en.md)

In this workshop, you will manage an **agent-assisted change** in an existing Python project. You will describe the expected behavior, review the agent’s plan, test the change, and record evidence for a pull request. The example tracks fruit in synthetic video. It requires no camera or personal data.

## Starter files

- [Tracking code](video-tracking/src/tracking.py) · [Tests](video-tracking/tests/test_tracking.py)
- [Demo script](video-tracking/demo.py) · [Dependencies](video-tracking/requirements.txt)
- [English student handbook](../README.en.md) · [English readings from the SDLC guide](../docs/video-tracking-sdlc-readings.en.md)

## 1. Run the starter project

Clone the handbook repository and open `labs/video-tracking/`. You can also download the four files above and arrange them as shown. The reference run used Python 3.12. Dependency versions are pinned in `requirements.txt`.

```text
labs/video-tracking/
├── demo.py
├── requirements.txt
├── src/
│   └── tracking.py
└── tests/
    └── test_tracking.py
```

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
mkdir -p out
python demo.py --algorithm canny --frames 12 --output out/canny.mp4 --events out/canny.jsonl
python demo.py --algorithm sobel --frames 12 --output out/sobel.mp4 --events out/sobel.jsonl
```

In Windows PowerShell, activate the environment with `.venv\Scripts\Activate.ps1` and create the output directory with `mkdir out`. Run the same test and demo commands.

Open each MP4 with OpenCV and count the decoded frames. Check the frame numbers, event types, and track IDs in the JSONL file. The reference run produced 12 readable frames, 36 events, and track IDs 1–3 for each algorithm.

## Connect the architecture patterns to the code

The [Quality Model and Test Justifications](video-tracking-quality-model.en.md) and the test docstrings state, for each test, the quality requirement it supports, its oracle, and what it does not prove.

| Pattern | Where to look | What the test checks |
| --- | --- | --- |
| Strategy | `TrackingFacade.change_algorithm` switches between Canny and Sobel. | `test_p1_002_both_strategies_detect_three_objects` checks that both strategies find the scene. `test_p1_003_switch_preserves_tracks` checks that track IDs survive the call to switch. It does not show that the switch took effect: the test still passes if the call is ignored ([quality model](video-tracking-quality-model.en.md#5-open-findings-awaiting-a-human-decision), M07). |
| Flyweight | `DescriptorPool.get` reuses one descriptor for a given fruit type. | `test_p2_001_flyweight_identity` checks sharing for the same type and distinct objects across types. |
| Observer | `EventBus.publish` notifies registered callbacks. `TrackingFacade.unsubscribe` removes a callback. | `test_p3_002_unsubscribe_stops_delivery` checks delivery before removal and no further delivery after removal. |

### How subscriptions work

A subscriber is a function registered to receive an event. For example, the demo registers a function that writes events to a JSONL file. When the tracker first sees a fruit or updates its position, it emits an event. The event bus sends it to the registered functions. Removing a subscriber stops future notifications to that function. Tracking continues.

In the subscription test, the first frame produces three events for the recording function. The test then removes the function and processes the second frame. The test passes if the recording function’s list still contains exactly three events.

Run the example by itself with `python -m unittest discover -s tests -k unsubscribe -v`. The requirement is to stop notifying an unsubscribed function. The design decision is to let the facade forward removal to the event bus. The evidence is the unchanged event count after processing the next frame. The starter already includes this fix.

## 2. Apply the framework to a small change

A frame is one image in a video. The option `--frames 12` asks the program to process twelve images. The demo writes the images to an MP4 and the tracking events to a JSONL file.

Your task is to make the program reject a request for zero frames before it creates either output file. You will plan and implement the change with an agent.

### Observe the existing behavior

After setup, run:

```bash
python demo.py --algorithm canny --frames 0 --output out/before-zero.mp4 --events out/before-zero.jsonl
```

The starter accepts the input and creates both files. Record what you observe. Then write the acceptance criterion: **the command should show a clear error, exit unsuccessfully, and create neither output file.** A run with 12 frames should still work.

### Ask the agent to inspect and plan

Open `labs/video-tracking/` in your coding agent. You can start with this prompt:

> Leave the files unchanged for now. Read `demo.py`. Show where the frame count is read and where the MP4 and JSONL files are created. Propose a small change that rejects zero frames before either file is created. Explain how you would test the invalid input and a normal run.

Review the plan. The check should happen before output files are created. Confirm that the plan addresses the reported behavior and includes a valid input case.

### Run a failing test, then make the change

Ask the agent to add a test for the zero-frame input first. The test should check both the unsuccessful exit and the absence of both files. Observe why the test fails on the starter. Then let the agent implement the small change. Review the diff and keep the existing test expectations in place.

> **Why may the agent write this test?** [Lab Rules v2, DEC-01](../docs/decisions/lab-rules-v2.en.md): zero-frame behaviour belongs to the export risk (R4, Medium), so it is not critical. The agent's test is supporting evidence; you review the code. The acceptance tests for identity, gate and detection behaviour (v2.1 AC01–AC09) are written **by you**; see [quality model, Section 7](video-tracking-quality-model.en.md#7-mapping-to-the-ai-native-test-engineering-v21-acceptance-criteria-lab-rules-v2).

### Verify both cases yourself

Use fresh output paths, then run:

```bash
python -m unittest discover -s tests -v
python demo.py --algorithm canny --frames 0 --output out/check-zero.mp4 --events out/check-zero.jsonl
python demo.py --algorithm canny --frames 12 --output out/check-twelve.mp4 --events out/check-twelve.jsonl
```

The zero-frame command should show an error and create neither `check-zero` file. The twelve-frame command should produce the video and event files. The error message supports only one part of the claim. Checking the output paths supports the other part.

## 3. What to submit

- Your small code change and the new test.
- Your first prompt and one decision you accepted or changed in the agent’s plan.
- Your observations before and after the fix, including the commands you ran and how you checked the results.

Report code coverage and explainability coverage as separate measures. Code coverage shows which code ran during testing. Explainability coverage concerns which decisions can be traced from a requirement to evidence. The unsubscribe test supports a specific behavioral claim.

## Advanced tutorial

[End-to-End Multi-Agent SDLC Case Study](../docs/multi-agent-sdlc-case-study.en.md) — a separate proposed design exercise for identity retention after temporary occlusion.

## How to interpret the tracking evidence

A detector can locate two objects correctly in every frame while a tracker swaps their identities when their paths cross. Luiten and colleagues distinguish detection, association and localization in their HOTA evaluation framework. This distinction helps explain why a visually plausible frame can belong to an incorrect trajectory.

In the workshop, switching the image-processing strategy raises a narrower engineering question. Record each object's track ID before switching and compare it with the ID assigned to the same object afterwards. Counting the visible objects alone would miss an identity swap.

A passing regression test provides evidence for the chosen sequence and configuration. To investigate generalization, vary the crossing angle or introduce a temporary occlusion and inspect where the trajectories diverge. Reporting HOTA would additionally require annotated ground truth and an evaluation procedure.

```mermaid
flowchart TD
A["Two objects cross"] --> B["Check positions"]
A --> C["Compare identities across frames"]
B --> D["Both objects detected"]
C --> E["Identity retained or swapped"]
```

**Reference** — Luiten et al., [HOTA: A Higher Order Metric for Evaluating Multi-Object Tracking](https://arxiv.org/abs/2009.07736).

[Software architectures of the video tracker and its agent-assisted engineering system](../docs/video-tracker-system-architectures.en.md)
