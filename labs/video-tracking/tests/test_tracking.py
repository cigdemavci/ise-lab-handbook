"""Requirement tests for the video tracking starter.

Each test states its justification: the quality requirement (QR) it supports,
its oracle, what it proves, and what it does not prove. The quality model,
the requirement IDs and the mutation evidence behind the "does not prove"
notes are in ../../video-tracking-quality-model.md (English: .en.md).
Re-run the mutation evidence with: python quality/hand_mutants.py
"""
from dataclasses import FrozenInstanceError
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import cv2

from demo import export
from src.tracking import (
    ColorDetector, DescriptorPool, Detection, EventBus, LimitedSource, SyntheticSource,
    Tracker, TrackingFacade, canny, sobel,
)


class TrackingRequirements(unittest.TestCase):
    def test_p1_001_frame_limit(self):
        """        QR-F4 (functional correctness): no more frames than requested are processed.
        Oracle: an 8-frame source limited to 3 yields exactly 3 frames.
        Proves: LimitedSource truncates its source.
        Does not prove: that export() applies the limit; this test calls
        LimitedSource directly (mutant M14 survives).
        """
        self.assertEqual(len(list(LimitedSource(SyntheticSource(8), 3))), 3)

    def test_p1_002_both_strategies_detect_three_objects(self):
        """        QR-F1 (functional correctness): both detection strategies find the scene.
        Oracle: ground truth of the synthetic frame, two apples and one pear.
        Proves: Canny and Sobel each detect three objects with the right fruit type.
        Does not prove: position accuracy, robustness to noise, or the need for
        the 8x8 size filter (mutant M13 survives).
        """
        frame = next(iter(SyntheticSource(1)))
        for edges in (canny, sobel):
            with self.subTest(edges=edges.__name__):
                detections = ColorDetector(edges).detect(frame)
                self.assertCountEqual([item.fruit for item in detections], ["apple", "apple", "pear"])

    def test_p1_003_switch_preserves_tracks(self):
        """        QR-F2 (identity continuity); QR-M1 (Strategy) only in part.
        Oracle: track IDs are [1, 2, 3] on every frame, before and after the call
        to change_algorithm("sobel") on frame 3.
        Proves: calling change_algorithm does not reset or renumber tracks.
        Does not prove: that the switch took effect. The test still passes when
        change_algorithm is ignored (mutant M07 survives), so it is not on its
        own evidence for the Strategy claim.
        """
        facade = TrackingFacade()
        for number, frame in enumerate(SyntheticSource(6)):
            if number == 3:
                facade.change_algorithm("sobel")
            self.assertEqual([t.track_id for t in facade.process(number, frame)], [1, 2, 3])

    def test_p2_001_flyweight_identity(self):
        """        QR-P1 (resource utilisation, Flyweight): one descriptor per fruit type.
        Oracle: object identity (is / is not).
        Proves: the same type shares one descriptor; different types do not.
        Does not prove: how much memory is saved; that is not measured.
        """
        pool = DescriptorPool()
        self.assertIs(pool.get("apple"), pool.get("apple"))
        self.assertIsNot(pool.get("apple"), pool.get("pear"))

    def test_p2_002_scene_stays_active(self):
        """        QR-F2 (identity continuity) without an algorithm switch.
        Oracle: three active tracks with IDs [1, 2, 3] on every frame.
        Proves: continuity on the unswitched reference run.
        Does not prove: anything p1_003 misses; it killed no extra mutant and is
        kept as the reference run for p1_003 (removal is a human decision).
        """
        facade = TrackingFacade()
        for number, frame in enumerate(SyntheticSource(6)):
            tracks = facade.process(number, frame)
            self.assertEqual(len(tracks), 3)
            self.assertEqual([t.track_id for t in tracks], [1, 2, 3])

    def test_p2_003_lost_recovered_removed(self):
        """        QR-F3 (lifecycle completeness) and QR-R1 (fault tolerance).
        Oracle: the hand-written event sequence for max_missed=1:
        created, lost, recovered, lost, removed, all for track 1.
        Proves: a single missed frame keeps the identity; exceeding the budget
        removes the track.
        Does not prove: that the removed track is deleted from scene state
        (active() hides it either way; mutant M11 survives), or behaviour with
        several similar objects (QR-R2, untested).
        """
        bus = EventBus()
        events = []
        bus.subscribe(events.append)
        tracker = Tracker(bus, max_missed=1)
        fruit = Detection(25, 30, "apple")
        for number, detections in enumerate(([fruit], [], [fruit], [], [])):
            tracker.update(number, detections)
        self.assertEqual([e.kind for e in events], ["created", "lost", "recovered", "lost", "removed"])
        self.assertEqual({e.track_id for e in events}, {1})
        self.assertEqual(tracker.scene.active(), ())

    def test_p3_001_event_fields_and_immutability(self):
        """        QR-C2 (event contract, immutability) and QR-F2.
        Oracle: event kinds, frame set, field ranges, FrozenInstanceError on write.
        Proves: events carry the agreed fields and subscribers cannot alter them.
        Does not prove: delivery order across several subscribers.
        """
        facade = TrackingFacade()
        events = []
        facade.subscribe(events.append)
        for number, frame in enumerate(SyntheticSource(2)):
            facade.process(number, frame)
        self.assertEqual([e.kind for e in events], ["created"] * 3 + ["moved"] * 3)
        self.assertEqual({e.frame for e in events}, {0, 1})
        self.assertTrue(all(e.track_id > 0 and e.fruit in {"apple", "pear"} for e in events))
        with self.assertRaises(FrozenInstanceError):
            events[0].track_id = 99

    def test_p3_002_unsubscribe_stops_delivery(self):
        """        QR-M2 (modularity, Observer): unsubscribing stops delivery.
        Oracle: 3 events before unsubscribe, still 3 after the second frame.
        Proves: removal through the facade reaches the event bus. This is the
        workshop's worked requirement -> decision -> evidence example.
        Does not prove: that duplicate subscriptions are rejected (mutant M09
        survives). The final ValueError expectation comes from list.remove and
        is a design decision, not a written requirement; changing it needs
        human approval.
        """
        facade = TrackingFacade()
        events = []
        callback = events.append
        facade.subscribe(callback)
        first, second = SyntheticSource(2)
        facade.process(0, first)
        self.assertEqual(len(events), 3)
        facade.unsubscribe(callback)
        facade.process(1, second)
        self.assertEqual(len(events), 3)
        with self.assertRaises(ValueError):
            facade.unsubscribe(callback)

    def test_p3_003_mp4_decodes_and_jsonl_has_valid_fields(self):
        """        QR-C1 (interoperability) and QR-F4 in part.
        Oracle: OpenCV read-back gives 12 frames of 120x240x3; the JSONL has 36
        records with the agreed fields, types and value sets.
        Proves: the Canny export is readable and matches the event schema.
        Does not prove: the Sobel export, the frame limit for counts other than 12
        (mutant M14 survives), or zero-frame behaviour (QR-F5, the open
        student task).
        """
        with TemporaryDirectory() as directory:
            video = Path(directory) / "out.mp4"
            events = Path(directory) / "out.jsonl"
            export("canny", 12, video, events)
            capture = cv2.VideoCapture(str(video))
            count = 0
            try:
                self.assertTrue(capture.isOpened())
                while True:
                    ok, frame = capture.read()
                    if not ok:
                        break
                    self.assertEqual(frame.shape, (120, 240, 3))
                    count += 1
            finally:
                capture.release()
            self.assertEqual(count, 12)
            records = [json.loads(row) for row in events.read_text().splitlines()]
            self.assertEqual(len(records), 36)
            self.assertEqual({r["frame"] for r in records}, set(range(12)))
            self.assertEqual({r["kind"] for r in records}, {"created", "moved"})
            self.assertTrue(all(type(r["track_id"]) is int and r["track_id"] > 0 for r in records))
            self.assertTrue(all(type(r[k]) is int for r in records for k in ("frame", "x", "y")))
            self.assertTrue(all(r["fruit"] in {"apple", "pear"} for r in records))
