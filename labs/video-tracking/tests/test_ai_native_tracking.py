"""Candidate AI-native tests for the video-tracking lab (AC01-AC10).

Source: AI-Native Test Engineering Reference Guide v2.3, sections 14-17.
The AC identifiers are tutorial-local candidate acceptance criteria, not approved
lab requirements. AC07 documents observed tie-breaking (lower track ID wins),
not a requirement. Expected values come from the AC contract, not from
Tracker.update output. Do not weaken assertions to make a failing test pass.
"""
import unittest
import numpy as np
from src.tracking import Detection, EventBus, Tracker
from src.tracking import ColorDetector, canny, sobel

class AINativeTrackingTests(unittest.TestCase):
    def setup_tracker(self, max_missed=1):
        events = []
        bus = EventBus()
        bus.subscribe(events.append)
        return Tracker(bus, max_missed=max_missed), events

    def test_ac01_single_loss_recovery(self):
        tracker, events = self.setup_tracker()
        fruit = Detection(30, 30, "apple")
        tracker.update(0, [fruit])
        self.assertFalse(tracker.update(1, []))
        active = tracker.update(2, [fruit])
        self.assertEqual([t.track_id for t in active], [1])
        self.assertEqual([(e.frame,e.kind,e.track_id) for e in events],
                         [(0,"created",1),(1,"lost",1),(2,"recovered",1)])

    def test_ac04_radius_inclusive(self):
        tracker, events = self.setup_tracker()
        tracker.update(0, [Detection(30, 30, "apple")])
        active = tracker.update(1, [Detection(55, 30, "apple")])
        self.assertEqual([t.track_id for t in active], [1])
        self.assertEqual([e.kind for e in events], ["created", "moved"])

    def test_ac05_outside_radius(self):
        tracker, events = self.setup_tracker()
        tracker.update(0, [Detection(30, 30, "apple")])
        active = tracker.update(1, [Detection(56, 30, "apple")])
        self.assertEqual([t.track_id for t in active], [2])
        self.assertCountEqual([(e.frame,e.kind,e.track_id) for e in events],
                              [(0,"created",1),(1,"created",2),(1,"lost",1)])

    def test_ac03_three_missing_frames(self):
        tracker, events = self.setup_tracker(3)
        fruit = Detection(30, 30, "apple")
        tracker.update(0, [fruit])
        for frame in range(1, 4):
            self.assertFalse(tracker.update(frame, []))
        self.assertEqual([t.track_id for t in tracker.update(4,[fruit])],[1])
        self.assertEqual([(e.frame,e.kind) for e in events],
                         [(0,"created"),(1,"lost"),(4,"recovered")])

    def test_ac06_class_isolation(self):
        tracker, events = self.setup_tracker()
        tracker.update(0, [Detection(30, 30, "apple")])
        active = tracker.update(1, [Detection(30, 30, "pear")])
        self.assertEqual([(t.track_id,t.descriptor.name) for t in active],
                         [(2,"pear")])
        self.assertCountEqual([(e.frame,e.kind,e.track_id,e.fruit) for e in events],
            [(0,"created",1,"apple"),(1,"created",2,"pear"),(1,"lost",1,"apple")])

    def test_ac08_blank_frame(self):
        frame = np.zeros((120, 240, 3), dtype=np.uint8)
        for strategy in (canny, sobel):
            with self.subTest(strategy=strategy.__name__):
                self.assertFalse(ColorDetector(strategy).detect(frame))

    def test_ac02_expiry_then_new_id(self):
        tracker, events = self.setup_tracker()
        fruit = Detection(30, 30, "apple")
        for n, ds in enumerate(([fruit], [], [], [fruit])):
            active = tracker.update(n, ds)
        self.assertEqual([t.track_id for t in active], [2])
        self.assertEqual([(e.kind,e.track_id) for e in events],
            [("created",1),("lost",1),("removed",1),("created",2)])

    def test_ac07_equal_distance_tie_break(self):
        # Observed-design oracle (AC07): documents tie-breaking, not a requirement.
        tracker, events = self.setup_tracker()
        tracker.update(0, [Detection(20, 30, "apple"), Detection(40, 30, "apple")])
        active = tracker.update(1, [Detection(30, 30, "apple")])
        self.assertEqual([t.track_id for t in active], [1])
        self.assertCountEqual([(e.frame,e.kind,e.track_id) for e in events],
            [(0,"created",1),(0,"created",2),(1,"moved",1),(1,"lost",2)])

    def test_ac09_switch_keeps_object_identity(self):
        from src.tracking import SyntheticSource, TrackingFacade
        facade = TrackingFacade()
        expected = {1: "apple", 2: "apple", 3: "pear"}
        for number, frame in enumerate(SyntheticSource(6)):
            if number == 3:
                facade.change_algorithm("sobel")
            active = facade.process(number, frame)
            self.assertEqual({t.track_id: t.descriptor.name for t in active}, expected)
            xs = {t.track_id: t.x for t in active}
            self.assertLess(xs[1], xs[2])
            self.assertLess(xs[2], xs[3])

    def test_ac10_export_event_contract(self):
        import json
        from pathlib import Path
        from tempfile import TemporaryDirectory
        from demo import export
        with TemporaryDirectory() as directory:
            events = Path(directory) / "out.jsonl"
            export("canny", 12, Path(directory) / "out.mp4", events)
            records = [json.loads(r) for r in events.read_text().splitlines()]
        for frame in range(12):
            rows = [r for r in records if r["frame"] == frame]
            kind = "created" if frame == 0 else "moved"
            self.assertEqual(sorted((r["track_id"], r["kind"], r["fruit"]) for r in rows),
                             [(1, kind, "apple"), (2, kind, "apple"), (3, kind, "pear")])
