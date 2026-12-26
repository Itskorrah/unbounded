"""Exercise the installer against disposable home directories."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Installation(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="test home ")
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.skills = self.home / ".agents/skills"

    def install(self, *args, success=True):
        result = subprocess.run(
            [sys.executable, ROOT / "install.py", *args],
            cwd=self.home, capture_output=True, text=True,
            env=dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home),
                     CODEX_HOME=str(self.home / "custom path")),
        )
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result

    def test_preview_and_repeat(self):
        self.install("--dry-run")
        self.assertFalse(self.skills.exists())
        self.install()
        expected = ROOT / "shared"
        installed = [p for p in self.skills.rglob("*") if p.is_file()]
        self.assertEqual(len(installed), 16)
        for p in installed:
            self.assertEqual(p.read_bytes(), (expected / p.relative_to(self.skills)).read_bytes())
        self.assertEqual(self.install().stdout.count("Already present"), 5)

    def test_single_mode(self):
        self.install("--only", "open")
        self.assertEqual([p.name for p in self.skills.iterdir()], ["unbounded-open"])
        self.assertTrue((self.skills / "unbounded-open/references/skills.md").is_file())

    def test_coexistence(self):
        for name in ("unscripted", "unscripted-open", "unscripted-free", "unscripted-guided"):
            legacy = self.skills / name
            legacy.mkdir(parents=True)
            (legacy / "SKILL.md").write_bytes(b"local edit")
        self.install()
        self.assertEqual(len(list(self.skills.glob("*/SKILL.md"))), 9)
        for legacy in self.skills.glob("unscripted*"):
            self.assertEqual(list(legacy.iterdir()), [legacy / "SKILL.md"])
            self.assertEqual((legacy / "SKILL.md").read_bytes(), b"local edit")

    def test_codex_only(self):
        self.install("--codex", "--only", "open")
        directory = self.home / "custom path/skills"
        self.assertEqual([p.name for p in directory.iterdir()], ["unbounded-open"])
        self.assertTrue((directory / "unbounded-open/agents/openai.yaml").is_file())
        self.assertFalse(self.skills.exists())

    def test_claude(self):
        self.install("--claude", "--antigravity-ide", success=False)
        self.install("--claude", "--only", "discovery")
        target = self.home / ".claude/skills"
        self.assertEqual([p.name for p in target.iterdir()], ["unbounded-discovery"])
        self.assertTrue((target / "unbounded-discovery/references/next.md").is_file())
        self.install("--claude")
        installed = [p for p in target.rglob("*") if p.is_file()]
        self.assertEqual(len(installed), 11)
        for p in installed:
            self.assertEqual(p.read_bytes(), (ROOT / "claude" / p.relative_to(target)).read_bytes())
        self.assertFalse(self.skills.exists())
        self.assertFalse((self.home / ".gemini").exists())

    def test_standalone_ide(self):
        target = self.home / ".gemini/config/skills"
        self.install("--antigravity-ide", "--dry-run")
        self.assertFalse(target.exists())
        self.install("--antigravity-ide", "--only", "open")
        self.assertFalse(self.skills.exists())
        self.assertEqual([p.name for p in target.iterdir()], ["unbounded-open"])
        self.install("--antigravity-ide")
        self.assertEqual(len(list(target.glob("*/SKILL.md"))), 5)
        self.assertFalse(self.skills.exists())

    def test_conflicting_install_preserves_everything(self):
        existing = self.skills / "unbounded-exploit"
        existing.mkdir(parents=True)
        old = existing / "SKILL.md"
        old.write_text("local edit", encoding="utf-8")
        self.install(success=False)
        self.assertEqual(old.read_text(encoding="utf-8"), "local edit")
        self.assertEqual(list(self.skills.iterdir()), [existing])

    def test_modified_continuation_prevents_partial_install(self):
        self.install("--only", "discovery")
        entry = self.skills / "unbounded-discovery/references/next.md"
        entry.write_bytes(b"local edit")
        self.install(success=False)
        self.assertEqual(entry.read_bytes(), b"local edit")
        self.assertEqual(list(self.skills.iterdir()), [entry.parent.parent])

    def test_dangling_link(self):
        self.skills.mkdir(parents=True)
        target = self.home / "elsewhere"
        try:
            (self.skills / "unbounded-exploit").symlink_to(target, target_is_directory=True)
        except OSError as e:
            if getattr(e, "winerror", None) == 1314:
                self.skipTest("Windows symlink privilege unavailable")
            raise
        self.install(success=False)
        self.assertFalse(target.exists())
        self.assertFalse((self.skills / "unbounded-open").exists())


if __name__ == "__main__":
    unittest.main()
