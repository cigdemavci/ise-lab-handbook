# TRACK-001 — Occlusion and association contract proposal

Status: proposed, for human design/oracle approval; starter behavior unchanged. Source: [case study](multi-agent-sdlc-case-study.en.md), [starter](../labs/video-tracking/src/tracking.py), [baseline tests](../labs/video-tracking/tests/test_tracking.py). Baseline revision: 9c461d92d0bc15bf7b4712888df061151a56ffc5.

## Distinguish teaching baseline from new feature
The starter already emits "lost" on the first missed frame, retains up to max_missed=1, and emits "removed" when that budget is exceeded. The proposed TRACK-001 state model uses Occluded during grace and Lost when the budget expires. These meanings differ; renaming a public event without a versioned interface would break consumers.

| Decision | Observed baseline | Proposed TRACK-001 behavior (not approved) |
|---|---|---|
| Timeout | max_missed=1, configurable | example N=2 consecutive absent frames; at third absence expire, never reuse old ID |
| Events | created/moved/lost/recovered/removed | versioned contract: occluded first miss, recovered valid return, lost at expiry; v1 compatibility adapter or separate advanced exercise |
| Association | nearest same fruit within 25 pixels; tie picks lowest ID | only unique admissible association; ambiguous detection explicitly emits uncertainty; do not update or silently merge either candidate; count candidates as missed according to approved policy |
| Distance | squared Euclidean <=25² | configurable illustrative 25 px; unit/scale and inclusive threshold need human approval |
| State cleanup | remove after max_missed | expiry removes old state and IDs remain monotonic; invalid configuration rejected |

## Acceptance candidates
| ID | Input | Expected (pending approval) |
|---|---|---|
| TR-01 | visible, missing 1, return within tolerance | same ID; occluded then recovered |
| TR-02 | visible, missing 2, return within tolerance | same ID |
| TR-03 | visible, missing 3, return | expired, new ID |
| TR-04 | two equal-distance admissible candidates | uncertainty, neither identity silently selected |
| TR-05 | distances 24,25,26 pixels | accept 24/25 only if unique, reject 26; explicit parameter boundary |
| TR-06 | switch Canny/Sobel with unambiguous identity | existing behavior retained |
| TR-07 | many expired tracks | no retained expired state; IDs monotonic |
| TR-08 | negative/noninteger timeout or negative threshold | clear rejection before mutation |
| TR-09 | ambiguous associations with two detections competing for one track | no duplicate assignment; define global or conservative matching before implementation |

## Required decision
Approve N, threshold, ambiguity handling, event compatibility, oracle revisions and finite execution limits before implementing the feature. Baseline CI runs existing teaching tests only; passing results cannot be interpreted as TRACK-001 acceptance. This maintains the starter as an exercise. No camera/personal data needed.
