import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "skills/big-learn/scripts/learn.py"


class Tracking(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.ws = Path(tmp.name) / "learn"

    def cli(self, command, *args):
        return subprocess.check_output(
            [sys.executable, SCRIPT, command, self.ws, *args], stderr=subprocess.PIPE, text=True
        ).strip()

    def test_sessions(self):
        a = self.cli("session", "--summary", "Initial", "--aigen", "--next", "Resume")
        b = self.cli("session", "--summary", "Second")
        self.cli("session", "--id", a, "--summary", "Updated")
        log = (self.ws / "sessions-aigen.md").read_text()
        self.assertEqual(log.count("## "), 2)
        self.assertIn(b, log)
        self.assertIn("Updated", self.cli("progress"))
        self.assertNotIn("Resume", log)
        self.assertNotIn("Initial", log)
        self.assertFalse((self.ws / "map.md").exists())

    def record(self, day, style, result="unaided"):
        return self.cli("log", "--node", "a", "--date", f"2027-01-{day:02}",
                        "--style", style, "--question", "Why?", "--source", "own",
                        "--result", result, *(["--type", "slip", "--why", "sign"]
                                              if result == "failed" else []))

    def make_map(self, tests=""):
        self.ws.mkdir()
        (self.ws / "map.md").write_text("# Map\n\n## a: Attention\n" + tests + "- Status: untested\n")

    def test_legacy(self):
        self.make_map()
        self.record(1, "recall")
        self.assertIn("passed", self.record(3, "recall"))
        self.assertIn("non-recall", self.cli("progress"))
        self.assertIn("mastered", self.record(5, "apply"))
        self.assertIn("due 2027-01-26", self.cli("next", "--date", "2027-01-26"))

    def test_backdated_win(self):
        self.make_map()
        self.record(5, "apply")
        self.record(6, "apply")
        before = self.cli("progress")
        with self.assertRaises(subprocess.CalledProcessError):
            self.record(5, "apply")
        self.assertEqual(self.cli("progress"), before)
        self.assertIn("wins 2", self.record(6, "apply"))

    def test_required_skills(self):
        self.make_map("- Tests: derive, apply\n")
        self.record(1, "derive")
        self.assertIn("passed", self.record(1, "apply"))
        self.assertIn("mastered", self.record(3, "apply"))
        self.record(4, "apply", "failed")
        self.record(5, "apply")
        self.assertIn("passed", self.record(6, "apply"))
        self.assertIn("still need: derive", self.cli("progress"))
        self.assertIn("mastered", self.record(7, "derive"))
        self.assertIn("1 not unaided", self.cli("gaps"))


if __name__ == "__main__":
    unittest.main()
