"""Hand-written mutation check for the video tracking starter.

Each mutant injects one realistic defect into a temporary copy of the project
and runs the unchanged test suite. A mutant is KILLED when at least one test
fails, and SURVIVED when the whole suite still passes. Survivors point to
claims that the tests do not yet support. See ../../video-tracking-quality-model.md.

Run from labs/video-tracking/:  python quality/hand_mutants.py
The project files are never modified in place.
"""
import pathlib
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TRACKING, DEMO = "src/tracking.py", "demo.py"

MUTANTS = [
    ("M01", "association distance gate removed", TRACKING,
     "if distance <= 25 ** 2:", "if distance < float('inf'):"),
    ("M02", "gate too tight, nothing matches", TRACKING,
     "if distance <= 25 ** 2:", "if distance <= 0:"),
    ("M03", "max_missed off-by-one", TRACKING,
     "if track.missed > self.max_missed:", "if track.missed >= self.max_missed:"),
    ("M04", "recovered reported as moved", TRACKING,
     'kind = "recovered" if track.missed else "moved"', 'kind = "moved"'),
    ("M05", "facade unsubscribe is a no-op", TRACKING,
     "        self.bus.unsubscribe(callback)", "        pass"),
    ("M06", "flyweight cache disabled", TRACKING,
     "        if name not in self._cache:\n            self._cache[name]",
     "        if True:\n            self._cache[name]"),
    ("M07", "change_algorithm ignored", TRACKING,
     '        self.detector = ColorDetector({"canny": canny, "sobel": sobel}[name])',
     "        self.detector = getattr(self, 'detector', None) or ColorDetector(canny)"),
    ("M08", "sobel strategy broken", TRACKING,
     "> 100).astype", "> 10**9).astype"),
    ("M09", "duplicate subscription allowed", TRACKING,
     "        if callback not in self._subscribers:\n            self._subscribers.append(callback)",
     "        self._subscribers.append(callback)"),
    ("M10", "lost event not published", TRACKING,
     '            elif track.missed == 1:\n                self._publish(track, frame, "lost")',
     "            elif track.missed == 1:\n                pass"),
    ("M11", "removed track kept in scene", TRACKING,
     "                del self.scene.tracks[track_id]\n", ""),
    ("M12", "track id never incremented", TRACKING,
     "                self.next_id += 1\n", ""),
    ("M13", "8x8 size filter dropped", TRACKING,
     "if width >= 8 and height >= 8:", "if True:"),
    ("M14", "export ignores frame limit", DEMO,
     "LimitedSource(SyntheticSource(frames), frames)", "SyntheticSource(12)"),
    ("M15", "track ids start at 0", TRACKING,
     "self.next_id = 1", "self.next_id = 0"),
]


def run(mutant):
    code, _, path, old, new = mutant
    with tempfile.TemporaryDirectory() as tmp:
        work = pathlib.Path(tmp) / "work"
        shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns("out", "__pycache__", ".venv", "quality"))
        target = work / path
        text = target.read_text(encoding="utf-8")
        if text.count(old) != 1:
            raise SystemExit(f"{code}: anchor not found exactly once in {path}; update the mutant list")
        target.write_text(text.replace(old, new), encoding="utf-8")
        result = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"],
                                cwd=work, capture_output=True, text=True)
    failed = sorted({line.split()[1] for line in result.stderr.splitlines()
                     if line.startswith(("FAIL:", "ERROR:"))})
    return result.returncode != 0, failed


def main():
    killed = 0
    for mutant in MUTANTS:
        was_killed, failed = run(mutant)
        killed += was_killed
        status = "KILLED  " if was_killed else "SURVIVED"
        print(f"{mutant[0]} {mutant[1]:36s} {status} {', '.join(failed)}")
    print(f"\n{killed}/{len(MUTANTS)} mutants killed")


if __name__ == "__main__":
    main()
