from datetime import date
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from memory_check import assess, packet


class Checks(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.notes = self.root / "Employee/MEMORY.md"
        self.notes.parent.mkdir()
        self.source = self.root / "Index.md"
        self.source.write_text("# A decision\n## Status\n## Status\n", encoding="utf-8")

    def findings(self, *extra):
        return "\n".join(assess(self.root, ["Employee/MEMORY.md", *extra], date(2027, 1, 1)))

    def test_scoped_references(self):
        self.notes.write_text("[A](../Index.md#status-1)\n```\n[x](fake)\n```\n"
                              "[B](https://example.invalid)\n`[C](missing)`\n")
        self.assertIn("not checked", self.findings())
        self.assertEqual(self.findings("Index.md"), "")
        self.notes.write_text("[old](../Index.md#lost)\n[x](absent.md)\n")
        results = self.findings("Index.md", "gone.md")
        for token in ("missing heading", "missing local target", "missing or invalid"):
            self.assertIn(token, results)

    def test_restricted_paths(self):
        (self.root / "alias").symlink_to(self.source)
        self.notes.write_text("[outside](../../secret.md)\n[alias](../alias)\n[encoded](%2Fetc%2Fpasswd)")
        results = self.findings("../secret.md", "alias")
        self.assertEqual(results.count("unsafe"), 5)
        self.assertNotIn("secret", results)

    def test_review(self):
        self.notes.write_text("Pending review\nNext review: 2027-01-02\nNext review: 2027-02-31")
        self.source.write_text("| Lesson | Company | sample | approved | 2027-01-01 |\n")
        results = self.findings("Index.md")
        self.assertIn("review marker", results)
        self.assertIn("invalid review date", results)
        self.assertEqual(results.count("review due"), 1)

    def test_cli_no_writes_or_body_output(self):
        self.notes.write_text("Private statement [ref](../Index.md#a-decision)")
        command = [sys.executable, "-B", str(ROOT / "memory_check.py"), "--root", str(self.root),
                   "Employee/MEMORY.md", "Index.md"]
        before = {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        for extra, code in (([], 0), (["absent.md"], 1)):
            result = subprocess.run(command + extra, capture_output=True, text=True)
            self.assertEqual(result.returncode, code)
            self.assertNotIn("Private statement", result.stdout + result.stderr)
        self.assertEqual(before, {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()})

    def test_packets(self):
        for stage in ("baseline", "captured", "revised"):
            text = packet(stage)
            self.assertLessEqual(len((text + "\n").encode()), 2048)
            self.assertNotIn("Evaluator", text)
            self.assertNotIn("AC-", text)
            self.assertIn("approved unit price", text)
        self.assertNotIn("limited materials", packet("baseline"))
        self.assertIn("limited materials", packet("captured"))
        self.assertIn("completed", packet("revised"))


if __name__ == "__main__":
    unittest.main()
