# Video Tracking — Quality Model and Test Justifications

[Türkçe sürüm](video-tracking-quality-model.md) · [Workshop guide](video-tracking-workshop.en.md) · [Tests](video-tracking/tests/test_tracking.py) · [English index](../WIKI_TOC.en.md)

This document defines the quality model for the [Video Tracking Workshop](video-tracking-workshop.en.md) starter project. It links each quality requirement (QR) to a test, a test oracle and a piece of evidence. It also states, for each test, what it proves and **what it does not prove**.

Sources:

- **Agent-Assisted SDLC — Engineering Judgment and Assurance Guide v3.4:** Section 2 (independent verification and test manipulation), Section 3 (a specification is a contract) and Section 7, item 2 (evidence must match the claim).
- **Testing and Continuous Assurance of AI-Native SE Systems** (internal draft, 8 December 2026): L1 product testing, test oracle engineering, measuring requirements, code and assurance-evidence coverage separately, and the TRACK-001 test specification.
- **ISO/IEC 25010:2023** product quality model. Characteristic names come from the standard; the scope is narrowed to this project.

> **Scope.** The model covers the `labs/video-tracking/` starter: the synthetic source, colour-based detection, tracking, event publishing and the MP4/JSONL export. Agent runtime, multi-agent integration and verifier reliability (L2–L6 in the draft) are out of scope. Identity retention after temporary occlusion (TRACK-001) is a separate design exercise ([case study](../docs/multi-agent-sdlc-case-study.en.md)); the starter is not assumed to provide it.

## 1. Risk level

Under the guide's risk–gate matrix the starter is **low risk**. It has no personal data, no network access and no production environment, and every change can be reverted at once. The required gates at this level are deterministic CI and a test-file lock. The mutation analysis below is not a required gate; it is used for teaching, to test the tests' justifications.

## 2. Quality characteristics and requirements

| QR | ISO/IEC 25010 characteristic → sub-characteristic | Requirement | Measurable property / oracle |
| --- | --- | --- | --- |
| **QR-F1** | Functional suitability → correctness | Both detection strategies find the three fruits in the synthetic frame with the right type. | Known scene: 2 apples + 1 pear (ground truth). |
| **QR-F2** | Functional suitability → correctness | Every continuously visible object keeps the same track ID throughout the video. | IDs are `[1, 2, 3]` and do not change between frames. |
| **QR-F3** | Functional suitability → completeness | The track lifecycle is defined: `created → lost → recovered → lost → removed`. | Expected event sequence with `max_missed=1`. |
| **QR-F4** | Functional suitability → correctness | The frame limit holds: no more frames are processed than requested. | Frames produced and readable = frames requested. |
| **QR-F5** | Functional suitability → appropriateness | A zero-frame request is rejected before any file is created. | Unsuccessful exit code **and** neither output file exists. |
| **QR-C1** | Compatibility → interoperability | The MP4 reads back in OpenCV; every JSONL line carries the defined fields and types. | Frame count, frame shape, field types and value sets. |
| **QR-C2** | Compatibility → interoperability | Events are immutable records; one subscriber cannot alter what another sees. | `FrozenInstanceError` on field assignment. |
| **QR-M1** | Maintainability → modifiability | The detection algorithm can be switched at run time (Strategy) while track state is kept. | After the switch, the new strategy is **actually** used and IDs are kept. |
| **QR-M2** | Maintainability → modularity | Event consumers are decoupled from tracking (Observer); unsubscribing stops delivery. | Event count before and after removal. |
| **QR-M3** | Maintainability → testability | Tests are deterministic: no camera, network or randomness. | Same result on repeated runs with the same input. |
| **QR-P1** | Performance efficiency → resource utilisation | Each fruit type shares one descriptor (Flyweight). | Object identity (`is`). |
| **QR-P2** | Performance efficiency → resource utilisation | Removed tracks are deleted from scene state; state does not grow without bound. | No track left in `scene.tracks` after `removed`. |
| **QR-R1** | Reliability → fault tolerance | One missed detection does not break the identity; the track is removed once the budget is exceeded. | Same event sequence as QR-F3. |
| **QR-R2** | Reliability → fault tolerance | Track association is limited by a distance gate; a detection outside it does not inherit an old ID. | A distant detection gets a new ID. |

**Out-of-scope characteristics.** *Security* is out of scope: the project handles no network access, secrets or personal data. *Usability* is represented only by the error message in QR-F5. For *portability*, the pilot was verified on Python 3.12 with pinned dependencies; this review reproduced 9/9 on Python 3.13.18 and, on 31 December 2026, on Python 3.12.3 (same pinned versions); the hand mutant result was 9/15 on both. Other platforms were not measured.

## 3. Test justifications

Each row states which requirement the test supports, its oracle, what it proves and what it does not prove. The same justification is in each test's docstring.

| Test | QR | Oracle | Proves | Does not prove |
| --- | --- | --- | --- | --- |
| `test_p1_001_frame_limit` | QR-F4 | Fixed count: 3 frames from an 8-frame source. | `LimitedSource` truncates its source. | That `export()` applies the frame limit. The test calls `LimitedSource` directly (see M14). |
| `test_p1_002_both_strategies_detect_three_objects` | QR-F1 | Known scene (ground truth). | Canny and Sobel each find three objects of the right type in the same frame. | Position accuracy, robustness to noise, or the need for the size filter (see M13). |
| `test_p1_003_switch_preserves_tracks` | QR-F2, QR-M1 (in part) | ID list is `[1, 2, 3]` on every frame. | Track IDs survive the call to switch algorithms. | **That the switch took effect.** The test passes even when `change_algorithm` is ignored (M07). On its own it is not enough evidence for the Strategy claim. |
| `test_p2_001_flyweight_identity` | QR-P1 | Object identity (`is` / `is not`). | One descriptor per type; different types do not share. | How much memory is saved. Not measured. |
| `test_p2_002_scene_stays_active` | QR-F2 | 3 active tracks and `[1, 2, 3]` on every frame. | Identity continuity without an algorithm switch. | Largely overlaps `p1_003`; it killed no extra mutant. Kept as the unswitched reference run. |
| `test_p2_003_lost_recovered_removed` | QR-F3, QR-R1 | Hand-written event sequence. | The lifecycle and one-frame loss tolerance. | That the removed track is deleted from memory (`active()` returns visible tracks only; M11). Ambiguous association with several objects. |
| `test_p3_001_event_fields_and_immutability` | QR-C2, QR-F2 | Event kinds, frame set, field values, `FrozenInstanceError`. | The event contract and immutability. | Consistent event order across subscribers. |
| `test_p3_002_unsubscribe_stops_delivery` | QR-M2 | 3 events before removal, still 3 after. | Unsubscribing through the facade stops delivery. This is the workshop's **requirement → decision → evidence** example. | The rule that blocks duplicate subscriptions (M09). The final `ValueError` expectation is a design decision, not a written requirement (see Section 5). |
| `test_p3_003_mp4_decodes_and_jsonl_has_valid_fields` | QR-C1, QR-F4 (in part) | OpenCV read-back, 12 frames, 36 records, field types. | The end-to-end export is readable and matches the schema (Canny). | Export with Sobel. The frame limit for `frames ≠ 12` (M14). Zero-frame behaviour (QR-F5). |

**Requirement-to-test coverage.** Of 14 QRs, 8 are fully supported by at least one test (QR-F1, F2, F3, C1, C2, M2, P1, R1). 3 are supported in part: QR-F4 (12 frames only), QR-M1 (the switch is not shown to take effect) and QR-M3 (the input is deterministic, but repeat runs are not measured in CI; in this review the suite passed 9/9 five times in a row). QR-P2 and QR-R2 have no test. QR-F5 is the open student task, left open on purpose.

## 4. Evidence for the tests themselves: hand-written mutation analysis

Under Section 2 of the guide, a green test is not enough on its own: the test must also be shown to catch a defect. The 15 mutants below each inject one realistic defect into a copy of the code and run the test suite. Script: [`video-tracking/quality/hand_mutants.py`](video-tracking/quality/hand_mutants.py).

```bash
cd labs/video-tracking
python quality/hand_mutants.py
```

| Mutant | Injected defect | Result | Tests that caught it |
| --- | --- | --- | --- |
| M01 | Association distance gate removed | **Survived** | — |
| M02 | Gate set to zero (nothing matches) | Killed | p1_003, p2_002, p3_001, p3_003 |
| M03 | Off-by-one at the `max_missed` limit | Killed | p2_003 |
| M04 | `recovered` reported as `moved` | Killed | p2_003 |
| M05 | Facade `unsubscribe` does nothing | Killed | p3_002 |
| M06 | Flyweight cache disabled | Killed | p2_001 |
| M07 | `change_algorithm` ignored | **Survived** | — |
| M08 | Sobel strategy broken | Killed | p1_002, p1_003 |
| M09 | Same subscriber can be added twice | **Survived** | — |
| M10 | `lost` event not published | Killed | p2_003 |
| M11 | Removed track kept in the scene | **Survived** | — |
| M12 | Track ID never incremented | Killed | p1_003, p2_002, p3_001, p3_003 |
| M13 | 8×8 size filter removed | **Survived** | — |
| M14 | Export ignores the frame limit | **Survived** | — |
| M15 | IDs start at 0 | Killed | p1_003, p2_002, p2_003, p3_001, p3_003 |

**Result: 9 of 15 mutants killed (60%); 6 survived.** Measured at commit `0c9c4ea` with the `requirements.txt` versions on Python 3.13.18. The ratio applies to this hand-picked set. It is not a general mutation score and should not be compared with the guide's thresholds (e.g. 85%). Its value is in showing which claims lack evidence.

## 5. Open findings awaiting a human decision

This review changed no existing test expectation and added no test. Under the guide, acceptance tests are written by a human from the specification. The proposals below are therefore listed for a decision.

1. **The Strategy evidence does not match the claim (M07).** The workshop table cited `p1_003` as Strategy evidence. The test only shows that IDs are kept. *Proposal:* an assert that the detector's edge function is `sobel` after the switch, or a frame on which the two strategies give different intermediate output. In this change the workshop table text was corrected to what the test actually proves.
2. **The association gate is untested (M01, QR-R2).** Objects in the synthetic scene move 1 pixel per frame, so the gate never comes into play. *Proposal:* a test in which a detection jumps outside the gate and gets a new ID. This is also a prerequisite for TRACK-001 scenarios T05/T06.
3. **State clean-up is untested (M11, QR-P2).** *Proposal:* check `tracker.scene.tracks == {}` after `p2_003` (in line with TRACK-001 T10).
4. **The export frame limit is observed only for 12 frames (M14).** *Proposal:* `export(..., frames=5, ...)` gives 5 frames and 15 events. This test does not solve the zero-frame task (QR-F5) and does not overlap with it.
5. **Single subscription (M09) and the size filter (M13).** These are behaviours in the code that are not written as requirements. *Decision:* turn them into requirements and test them, or remove them?
6. **The `ValueError` expectation in `p3_002`.** A second `unsubscribe` raising comes from `list.remove`. *Decision:* is it a contract (stays in the test) or an implementation detail (removed from the test)? Changing it touches locked tests and needs human approval.
7. **Overlap between `p2_002` and `p1_003`.** `p2_002` caught no extra mutant. Keeping it as the unswitched reference run is recommended; removing it is a human decision.

## 6. Coverage measures are reported separately

Following the draft, the three measures do not stand in for each other:

| Measure | Value for this project | Note |
| --- | --- | --- |
| Requirements coverage | 8 full, 3 partial, 2 none, 1 open task (14 QRs) | Section 3 |
| Code coverage | 93% with branch coverage: `src/tracking.py` 98%, `demo.py` 72% (the MP4-writer failure path and the command-line entry point do not run in the tests). `coverage` 7.18.1, Python 3.12.3, 31 December 2026 | Although `src/tracking.py` is 98% covered, 6 of 15 mutants survive: a coverage percentage is not evidence on its own (workshop, Section 3) |
| Assurance-evidence coverage | 9/15 hand-written mutants killed | Section 4; shows which claims lack evidence |

## 7. Mapping to the AI-Native Test Engineering v2.1 acceptance criteria (Lab Rules v2)

Under [Lab Rules v2](../docs/decisions/lab-rules-v2.en.md) DEC-01, AC01–AC09 are **critical** (their risks R1, R2, R3 are High priority in v2.1 §13.3): the student writes these tests and the agent only proposes. AC10 (export, R4 Medium) and the zero-frame task are not critical; the agent may write them. AC definitions are taken from v2.1 §14.

| v2.1 AC / risk | What it checks | Related QR | Effect on open findings |
| --- | --- | --- | --- |
| AC01 / R2 | `max_missed=1`, one blank frame: `lost`, then `recovered` with the same ID | QR-F3, QR-R1 | None (overlaps `p2_003`) |
| AC02 / R2 | Two blank frames: `lost`, `removed`; the returning object gets a new ID | QR-P2, QR-R1 | Closes finding 3 (kills M11) |
| AC03 / R2 | `max_missed=3`, exactly three missing frames: same ID, `lost` once | QR-F3, QR-R1 | None |
| AC04 / R2 | Exactly 25 px displacement: same ID, `moved` | QR-R2 | Boundary value for finding 2 |
| AC05 / R2 | 26 px displacement: new ID, old track `lost` | QR-R2 | Closes finding 2 (kills M01) |
| AC06 / R1 | Different fruit at the same position: new ID | QR-F2 | None |
| AC07 / R1 | Two same-class candidates at equal distance: current code picks the lower ID | QR-F2 | Observes the ambiguous-association case that `p2_003` does not prove; an ambiguity signal would need a new contract |
| AC08 / R3 | All-black frame, both strategies: no detection | QR-F1 | None |
| AC09 / R1 | Canny → Sobel at frame 3: IDs 1, 2, 3 on the right objects in frames 0–5 | QR-F2, QR-M1 (in part) | **Does not close finding 1.** It checks that IDs are kept, not that the switch took effect (M07 still survives) |
| AC10 / R4 | 12-frame export: 12 frames, 36 events, frame 0 `created`, 1–11 `moved` | QR-C1, QR-F4 | In part (12 frames only; M14 needs `frames ≠ 12`) |

**In-lab measurement (decision record, "In-lab evidence"):** the 7 candidate tests from v2.1 §16 (AC01–AC06, AC08) were run on a scratch copy: 16/16 tests passed and the hand mutant set went from **9/15 to 11/15** killed (AC05 → M01, AC02 → M11). Survivors: M07, M09, M13, M14. The candidate tests were **not** added to this repository: they are critical, so the student writes them. The 9/15 result in Section 4 is the repository's state.
