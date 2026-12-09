# Software architectures of the video tracker and its agent-assisted engineering system

[Türkçe](video-tracker-system-architectures.md)

The first system processes frames. The second proposes, implements and verifies changes to a version of the tracker. Their shared artifacts are a candidate code revision, a requirement and test evidence.

## 1. Tracker at runtime

![tracker UML](uml/tracker-architecture/tracker.en.png)

[PlantUML](uml/tracker-architecture/tracker.en.puml)

Components represent logical responsibilities in the Python program. The demo submits each frame to `TrackingFacade.process`. The facade runs detection, then passes the detections to `Tracker.update`. Subscribers receive tracking events.

| Pattern | Design decision | Test evidence |
|---|---|---|
| Strategy | Canny/Sobel can change while the tracker instance persists. | `test_p1_003_switch_preserves_tracks` |
| Flyweight | DescriptorPool shares a descriptor for the same fruit type. | `test_p2_001_flyweight_identity` |
| Observer | EventBus decouples subscribers from the tracker. | `test_p3_002_unsubscribe_stops_delivery` |

[tracking.py](../labs/video-tracking/src/tracking.py) · [test_tracking.py](../labs/video-tracking/tests/test_tracking.py)

## 2. Outer engineering and assurance system

![engineering UML](uml/tracker-architecture/engineering.en.png)

[PlantUML](uml/tracker-architecture/engineering.en.puml)

In the proposed case-study architecture, a human approves the requirement and locked test baseline. The developer receives the design and produces a candidate revision. CI runs tests; an independent reviewer assesses that revision and its evidence. A human owns final acceptance.

| Architectural relationship | Catalogue mapping |
|---|---|
| Overall engineering system | [AP-15](patterns/AP-15.md) Human-Governed Engineering Workflow |
| Contractual handoff from architect to developer | [DP-09](patterns/DP-09.md) Handoff |
| Human design approval | [DP-20](patterns/DP-20.md) Human-in-the-Loop |
| Independent review of a fixed SHA | [DP-21](patterns/DP-21.md) Independent Verification |
| Acceptance decision based on required evidence | [DP-23](patterns/DP-23.md) Evidence-Based Acceptance |

**Read the views together.** In the workshop subscription example, the Observer contract is checked by confirming that the event count stays fixed after unsubscription. The outer system can run that test on a specific SHA and give the result to the reviewer. The result supports that behavior only. The proposed TRACK-001 reidentification feature needs a separate requirement-specific test.

[Workshop](../labs/video-tracking-workshop.en.md) · [Case study](multi-agent-sdlc-case-study.en.md)
