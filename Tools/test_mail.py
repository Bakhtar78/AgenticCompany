"""Offline mail regressions, using disposable fictional records only."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from company import ROOT, start


class Mail(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "trial"
        start(self.root, "Trial")
        self.company = self.root / "Company"
        demo = ROOT / "Examples/Pilot"
        registry = self.company / "Registry.toml"
        staff = (demo / "Staff.toml").read_text()
        peer = staff.replace("0002", "0003").replace("POS-0001", "FOUNDER").replace(
            "c65ea1c4", "a65ea1c4").replace("Casey", "Avery")
        registry.write_text(registry.read_text() + "\n" + staff + "\n" + peer)
        for employee in ("EMP-0002", "EMP-0003"):
            directory = self.company / "Employees" / employee
            shutil.copytree(ROOT / "Framework/Templates/Agent", directory)
            cfg = directory / "Config.toml"
            cfg.write_text(cfg.read_text().replace("EMP-REPLACE", employee))
        shutil.copytree(demo / "Projects", self.company / "Projects", dirs_exist_ok=True)
        shutil.copy(demo / "TaskIndex.md", self.company)
        self.tasks = self.company / "Projects/PRJ-0001/Tasks.md"

    def cli(self, command, text="hello", ok=True):
        result = subprocess.run([sys.executable, "-B", "Tools/pilot.py", *command.split()],
                                cwd=self.root, input=text, capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, ok, result.stderr or result.stdout)
        self.assertNotIn("Traceback", result.stderr)
        return result.stdout if ok else result.stderr

    def test_states(self):
        original = self.tasks.read_text()
        send = "send PRJ-0001 TSK-0001-001 --as EMP-0001 --to EMP-0002 --id MSG-"
        self.cli(send + "draft --work")
        self.assertIn("queued", self.cli("inbox PRJ-0001 --as EMP-0001"))
        for i, state in enumerate(("Review", "Completed", "Cancelled", "Created", "In Progress", "Assigned")):
            data = original.replace("In Progress", "Completed").replace("Assigned", state)
            self.tasks.write_text(data)
            self.cli(send + str(i))
            self.cli(send + str(i) + "w --work", ok=False)
            self.assertEqual(data, self.tasks.read_text())
        self.assertIn("Parent is not open", self.cli("run PRJ-0001 --as EMP-0002 --id MSG-draft", ok=False))
        self.tasks.write_text(original.replace("Assigned", "Review"))
        self.cli("send PRJ-0001 TSK-0001-001 --as EMP-0002 --to FOUNDER --id MSG-review")
        self.assertIn("MSG-review", self.cli("inbox --as FOUNDER"))
        self.assertIn("Task cannot run", self.cli("run PRJ-0001 --as EMP-0002 --id MSG-draft", ok=False))
        self.cli(send.replace("EMP-0002", "EMP-0003") + "private", ok=False)
        self.cli("ack PRJ-0001 --as EMP-0002 --id MSG-0 --read")
        self.assertNotIn("MSG-0", self.cli("inbox --as EMP-0002 --unread"))
        self.assertIn("MSG-0", self.cli("inbox PRJ-0001 --as EMP-0002"))

    def test_direct(self):
        shutil.rmtree(self.company / "Communications", ignore_errors=True)
        dm = "dm --as EMP-0002 --to EMP-0003 --id MSG-a"
        with ThreadPoolExecutor(4) as pool:
            list(pool.map(self.cli, [dm, dm, dm + "2", dm + "3"]))
        self.cli(dm, "different", ok=False)
        self.cli(dm + " --work", ok=False)
        self.cli(dm.replace("0003", "9999"), ok=False)
        self.assertFalse(self.cli("inbox --as EMP-0001"))
        self.assertEqual(len(self.cli("inbox --as EMP-0003").splitlines()), 3)
        self.cli("ack --as EMP-0002 --id MSG-a --read", ok=False)
        status = "status --as EMP-0002 --id MSG-a"
        for flag, expected in (("", "queued"), ("--delivered", "delivered"),
                               ("--read", "read"), ("--delivered", "read")):
            if flag:
                self.cli("ack --as EMP-0003 --id MSG-a " + flag)
            self.assertEqual(json.loads(self.cli(status))["state"], expected)
        self.assertEqual(len(self.cli("inbox --as EMP-0003 --unread").splitlines()), 2)
        self.cli("dm --as EMP-0003 --to FOUNDER --id MSG-b")
        self.cli("dm --as FOUNDER --to EMP-0002 --id MSG-c")
        self.assertIn("MSG-b", self.cli("inbox --as FOUNDER"))
        self.assertIn("MSG-c", self.cli("inbox --as EMP-0002"))
        self.cli("run PRJ-0001 --as EMP-0003 --id MSG-a", ok=False)


if __name__ == "__main__":
    unittest.main()
