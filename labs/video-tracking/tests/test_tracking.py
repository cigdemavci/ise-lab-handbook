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
        self.assertEqual(len(list(LimitedSource(SyntheticSource(8), 3))), 3)

    def test_p1_002_both_strategies_detect_three_objects(self):
        frame = next(iter(SyntheticSource(1)))
        for edges in (canny, sobel):
            with self.subTest(edges=edges.__name__):
                detections = ColorDetector(edges).detect(frame)
                self.assertCountEqual([item.fruit for item in detections], ["apple", "apple", "pear"])

    def test_p1_003_switch_preserves_tracks(self):
        facade = TrackingFacade()
        for number, frame in enumerate(SyntheticSource(6)):
            if number == 3:
                facade.change_algorithm("sobel")
            self.assertEqual([t.track_id for t in facade.process(number, frame)], [1, 2, 3])

    def test_p2_001_flyweight_identity(self):
        pool = DescriptorPool()
        self.assertIs(pool.get("apple"), pool.get("apple"))
        self.assertIsNot(pool.get("apple"), pool.get("pear"))

    def test_p2_002_scene_stays_active(self):
        facade = TrackingFacade()
        for number, frame in enumerate(SyntheticSource(6)):
            tracks = facade.process(number, frame)
            self.assertEqual(len(tracks), 3)
            self.assertEqual([t.track_id for t in tracks], [1, 2, 3])

    def test_p2_003_lost_recovered_removed(self):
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
