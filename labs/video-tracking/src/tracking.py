from dataclasses import dataclass
from itertools import islice
from typing import Callable, Iterable

import cv2
import numpy as np


COLORS = {"apple": (0, 0, 255), "pear": (0, 255, 0)}


class SyntheticSource:
    def __init__(self, frames: int):
        self.frames = frames

    def __iter__(self):
        for number in range(self.frames):
            frame = np.zeros((120, 240, 3), dtype=np.uint8)
            for x, y, fruit in ((32, 32, "apple"), (105, 78, "apple"), (177, 40, "pear")):
                cv2.circle(frame, (x + number, y), 10, COLORS[fruit], -1)
            yield frame


class LimitedSource:
    def __init__(self, source: Iterable, limit: int):
        self.source, self.limit = source, limit

    def __iter__(self):
        yield from islice(self.source, self.limit)


@dataclass(frozen=True)
class Descriptor:
    name: str
    color: tuple[int, int, int]


class DescriptorPool:
    def __init__(self):
        self._cache = {}

    def get(self, name: str) -> Descriptor:
        if name not in self._cache:
            self._cache[name] = Descriptor(name, COLORS[name])
        return self._cache[name]


@dataclass(frozen=True, order=True)
class Detection:
    x: int
    y: int
    fruit: str


class ColorDetector:
    def __init__(self, edges: Callable):
        self.edges = edges

    def detect(self, frame) -> list[Detection]:
        detections = []
        for fruit, color in COLORS.items():
            mask = cv2.inRange(frame, np.array(color), np.array(color))
            contours, _ = cv2.findContours(self.edges(mask), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            for contour in contours:
                x, y, width, height = cv2.boundingRect(contour)
                if width >= 8 and height >= 8:
                    detections.append(Detection(x + width // 2, y + height // 2, fruit))
        return sorted(detections)


def canny(mask):
    return cv2.Canny(mask, 50, 150)


def sobel(mask):
    dx = cv2.Sobel(mask, cv2.CV_32F, 1, 0)
    dy = cv2.Sobel(mask, cv2.CV_32F, 0, 1)
    return (cv2.magnitude(dx, dy) > 100).astype(np.uint8) * 255


@dataclass(frozen=True)
class TrackEvent:
    frame: int
    track_id: int
    kind: str
    x: int
    y: int
    fruit: str


class EventBus:
    def __init__(self):
        self._subscribers = []

    def subscribe(self, callback):
        if callback not in self._subscribers:
            self._subscribers.append(callback)

    def unsubscribe(self, callback):
        self._subscribers.remove(callback)

    def publish(self, event):
        for callback in tuple(self._subscribers):
            callback(event)


@dataclass
class Track:
    track_id: int
    descriptor: Descriptor
    x: int
    y: int
    missed: int = 0


class SceneGroup:
    def __init__(self):
        self.tracks: dict[int, Track] = {}

    def active(self):
        return tuple(track for track in self.tracks.values() if track.missed == 0)


class Tracker:
    def __init__(self, bus: EventBus, max_missed: int = 1):
        self.bus = bus
        self.max_missed = max_missed
        self.descriptors = DescriptorPool()
        self.scene = SceneGroup()
        self.next_id = 1

    def _publish(self, track: Track, frame: int, kind: str):
        self.bus.publish(TrackEvent(frame, track.track_id, kind, track.x, track.y, track.descriptor.name))

    def update(self, frame: int, detections: list[Detection]):
        unmatched = set(self.scene.tracks)
        for detection in detections:
            candidates = [
                ((track.x - detection.x) ** 2 + (track.y - detection.y) ** 2, track_id)
                for track_id in unmatched
                if (track := self.scene.tracks[track_id]).descriptor.name == detection.fruit
            ]
            distance, track_id = min(candidates, default=(float("inf"), 0))
            if distance <= 25 ** 2:
                unmatched.remove(track_id)
                track = self.scene.tracks[track_id]
                kind = "recovered" if track.missed else "moved"
                track.x, track.y, track.missed = detection.x, detection.y, 0
            else:
                track = Track(self.next_id, self.descriptors.get(detection.fruit), detection.x, detection.y)
                self.scene.tracks[track.track_id] = track
                self.next_id += 1
                kind = "created"
            self._publish(track, frame, kind)
        for track_id in sorted(unmatched):
            track = self.scene.tracks[track_id]
            track.missed += 1
            if track.missed > self.max_missed:
                del self.scene.tracks[track_id]
                self._publish(track, frame, "removed")
            elif track.missed == 1:
                self._publish(track, frame, "lost")
        return self.scene.active()


class TrackingFacade:
    def __init__(self, algorithm="canny", max_missed=1):
        self.bus = EventBus()
        self.tracker = Tracker(self.bus, max_missed)
        self.change_algorithm(algorithm)

    def change_algorithm(self, name):
        self.detector = ColorDetector({"canny": canny, "sobel": sobel}[name])

    def subscribe(self, callback):
        self.bus.subscribe(callback)

    def unsubscribe(self, callback):
        self.bus.unsubscribe(callback)

    def process(self, frame_number, frame):
        return self.tracker.update(frame_number, self.detector.detect(frame))
