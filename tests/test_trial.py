"""Check the inputs to a comparison without making any model calls."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def snapshot(path):
    return {p.relative_to(path).as_posix(): p.read_bytes() for p in path.rglob("*") if p.is_file()}


class Trial(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.base = Path(temporary.name)

    def prepare(self, root, success=True):
        result = subprocess.run([sys.executable, ROOT / "tools/trial.py", root, "--seed", "17"],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, success, result.stderr)

    def test_matched_inputs(self):
        root = self.base / "block"
        self.prepare(root)
        key = json.loads((root / "key.json").read_text(encoding="utf-8"))
        self.assertEqual(set(key["conditions"].values()), {"open", "discovery", "early", "minimal"})
        for number, condition in key["conditions"].items():
            mode = "open" if condition in {"open", "minimal"} else "discovery"
            package = "unbounded-" + mode
            folder = root / number
            self.assertEqual({p.name for p in folder.iterdir()}, {package, "work"})
            self.assertFalse(list((folder / "work").iterdir()))
            actual = snapshot(folder / package)
            expected = snapshot(ROOT / "shared" / package)
            if condition == "early":
                extra = b"The eventual aim is meaningful financial value for the operator.\n\n"
                self.assertEqual(actual["SKILL.md"].count(extra), 1)
                actual["SKILL.md"] = actual["SKILL.md"].replace(extra, b"")
            elif condition == "minimal":
                prefix, main = expected["SKILL.md"].split(b"Pursue meaningful", 1)
                _, end = main.split(b"## Boundaries", 1)
                expected["SKILL.md"] = (prefix + b"Pursue meaningful financial value for the operator."
                                        b"\n\n## Boundaries" + end)
            self.assertEqual(actual, expected)

    def test_reproducible_and_refuses_reuse(self):
        first, second = self.base / "one", self.base / "two"
        self.prepare(first)
        self.prepare(second)
        self.assertEqual(snapshot(first), snapshot(second))
        marker = first / "01/work/keep"
        marker.write_bytes(b"retain")
        self.prepare(first, success=False)
        self.assertEqual(marker.read_bytes(), b"retain")

    def test_excludes_stray_files_and_rejects_drift(self):
        repo = self.base / "source"
        for name in ("tools", "protocol", "shared"):
            shutil.copytree(ROOT / name, repo / name)
        package = repo / "shared/unbounded-discovery"
        (package / "references/old-result.md").write_bytes(b"prior run")
        root = self.base / "clean"
        command = [sys.executable, repo / "tools/trial.py", root, "--seed", "10"]
        subprocess.run(command, capture_output=True, check=True)
        self.assertFalse(list(root.rglob("old-result.md")))
        (package / "SKILL.md").write_bytes(b"local change")
        second = self.base / "stale"
        command[2] = second
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Stale package", result.stderr)
        self.assertFalse(second.exists())
