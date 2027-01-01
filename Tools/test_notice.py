"""Use real local file events and a fake host. Never invoke a model or a real session."""
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import notice
import pilot
import test_mail
from company import read


class Notice(unittest.TestCase):
    def setUp(self):
        trial = test_mail.Mail()
        trial.setUp()
        self.addCleanup(trial.doCleanups)
        self.trial = trial
        self.company = read(trial.company / "Config/Company.toml")["company"]["id"]
        self.employee = read(trial.company / "Registry.toml")["employees"]["EMP-0002"]["uuid"]
        now = datetime.now(timezone.utc)
        self.args = SimpleNamespace(company=self.company, actor="EMP-0002", employee=self.employee,
                                    appointment="APT-0002", until=(now + timedelta(minutes=5)).isoformat(),
                                    sender="FOUNDER", since=now.isoformat(), action="inbox",
                                    unread=True, project=None)
        self.enterContext(patch.object(pilot, "ROOT", trial.root.resolve()))

    def test_scoped_one_shot(self):
        args = self.args
        self.trial.cli("dm --as EMP-0003 --to EMP-0002 --id MSG-peer")
        target = dict(model="fixture", port=1234)
        response = dict(model="fixture", done=True, response="Proposed answer")
        with patch.object(notice, "available", return_value=target), \
                patch.object(notice, "api", return_value=response) as model:
            notice.wake_once(args)
            model.assert_not_called()
            self.trial.cli("dm --as FOUNDER --to EMP-0002 --id MSG-first")
            self.assertEqual(notice.pending(args), 2)
            model.assert_not_called()
            notice.wake_once(args)
            self.trial.cli("dm --as FOUNDER --to EMP-0002 --id MSG-second")
            notice.wake_once(args)
            model.assert_called_once()
            self.assertIn("Proposed answer", self.trial.cli("inbox --as EMP-0002"))
            self.assertFalse(self.trial.cli("inbox --as FOUNDER"))
        for field in ("company", "employee", "appointment", "until"):
            with patch.object(args, field, "invalid"), self.assertRaises((ValueError, KeyError)):
                notice.pending(args)

    def test_listener(self):
        binding = dict(root=str(self.trial.root), python=sys.executable, sessionID="ses_trial",
                       **vars(self.args))
        subprocess.run(["node", str(Path(__file__).with_name("test_listener.mjs"))],
                       env={**os.environ, "TRIAL": json.dumps(binding)}, check=True, timeout=20)


if __name__ == "__main__":
    unittest.main()
