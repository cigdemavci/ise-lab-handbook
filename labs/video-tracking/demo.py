import argparse
from dataclasses import asdict
import json
from pathlib import Path

import cv2

from src.tracking import LimitedSource, SyntheticSource, TrackingFacade


def export(algorithm: str, frames: int, output: Path, events: Path) -> None:
    facade = TrackingFacade(algorithm)
    writer = cv2.VideoWriter(str(output), cv2.VideoWriter_fourcc(*"mp4v"), 10, (240, 120))
    if not writer.isOpened():
        raise RuntimeError("Cannot open MP4 writer")
    try:
        with events.open("w", encoding="utf-8") as stream:
            facade.subscribe(lambda event: stream.write(json.dumps(asdict(event)) + "\n"))
            for number, frame in enumerate(LimitedSource(SyntheticSource(frames), frames)):
                for track in facade.process(number, frame):
                    cv2.rectangle(frame, (track.x - 12, track.y - 12), (track.x + 12, track.y + 12),
                                  (255, 255, 255), 1)
                    cv2.putText(frame, str(track.track_id), (track.x, track.y - 13),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255))
                writer.write(frame)
    finally:
        writer.release()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--algorithm", choices=["canny", "sobel"], default="canny")
    parser.add_argument("--frames", type=int, default=12)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--events", type=Path, required=True)
    args = parser.parse_args()
    export(args.algorithm, args.frames, args.output, args.events)
