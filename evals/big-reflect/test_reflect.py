import os
import subprocess
import tempfile
import unittest
from pathlib import Path


helper = Path(__file__).resolve().parents[2] / "skills/big-reflect/scripts/reflect.py"


class Review(unittest.TestCase):
    def setUp(self):
        home = tempfile.TemporaryDirectory()
        self.addCleanup(home.cleanup)
        self.root = Path(home.name)
        self.env = dict(HOME=home.name, PATH=os.environ["PATH"])
        self.source = self.root / ".codex/sessions/chat.jsonl"
        self.source.parent.mkdir(parents=True)
        self.source.write_text("{}\n")

    def call(self, *args, text="", success=True):
        result = subprocess.run([helper, *args], env=self.env, text=True,
                                input=text, capture_output=True)
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result.stdout.strip()

    def test_resume(self):
        self.assertIn("1 pending", self.call("scan"))
        self.call("note", "1", "99", text="partial", success=False)
        self.assertIn("1 pending", self.call("pending"))
        self.call("note", "1", text="observed")
        self.assertEqual("0 pending", self.call("scan"))
        self.assertIn(str(self.source), self.call("show", "1"))
        self.call("report", text="word " * 501, success=False)
        self.assertIn("observed", self.call("history"))
        report = Path(self.call("report", text="word " * 500))
        self.assertEqual(report.stat().st_mode & 0o777, 0o600)
        (report.parent / "lessons.md").write_text("Approved lesson")
        self.assertIn(str(report), self.call("history"))
        self.assertNotIn("observed", self.call("history"))
        self.assertIn("observed", self.call("history", "--all"))
        self.source.write_text("{}\n{}\n")
        self.assertIn("updated", self.call("scan"))

    def test_scope(self):
        scope = ("--scope", "course")
        self.assertEqual("0 pending", self.call(*scope, "scan"))
        repo = self.root / "course"
        subprocess.run(["git", "init", "-q", repo], check=True, env=self.env)
        subprocess.run(["git", "-C", repo, "-c", "user.name=A", "-c", "user.email=a@example.org",
                        "commit", "-qm", "first", "--allow-empty"], check=True, env=self.env)
        (repo / "learn").mkdir()
        (repo / "learn/sessions.md").touch()
        self.assertIn("2 pending", self.call(*scope, "scan", repo))
        for name in ("attempts.md", "sessions-aigen.md", "attempts-aigen.md", "map-aigen.md"):
            (repo / "learn" / name).touch()
        scan = self.call(*scope, "scan")
        self.assertIn("5 pending", scan)
        self.assertIn("sessions-aigen.md", scan)
        self.assertIn("attempts-aigen.md", scan)
        self.assertNotIn("map-aigen.md", scan)
        self.assertIn("5 pending", self.call(*scope, "scan", repo / "learn/sessions-aigen.md"))
        self.assertIn("1 pending", self.call("scan"))


if __name__ == "__main__":
    unittest.main()
