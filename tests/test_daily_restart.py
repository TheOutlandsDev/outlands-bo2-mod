import contextlib
from datetime import datetime, timezone
import io
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

if os.name != "posix":
    raise unittest.SkipTest("The restart job uses Unix file locking")

from hosting import daily_restart as restart


def idle_samples():
    return [(stamp, {"humans": 0, "map": "mp_hijacked", "mode": "conf",
                     "state": "playing", "clock": stamp * 1000})
            for stamp in range(695, 1000, 5)]


class IdleEvidenceTests(unittest.TestCase):
    def test_fresh_continuously_idle_match_is_eligible(self):
        samples = idle_samples()
        self.assertEqual(restart.idle_match(samples, 1000), samples[-1][1])

    def test_recent_human_even_if_now_disconnected_blocks_maintenance(self):
        samples = idle_samples()
        samples[20][1]["humans"] = 1
        self.assertIsNone(restart.idle_match(samples, 1000))

    def test_stale_truncated_and_interrupted_logs_block_maintenance(self):
        samples = idle_samples()
        for evidence in ([], samples[2:], samples[:-2], samples[:20] + samples[25:]):
            with self.subTest(records=len(evidence)):
                self.assertIsNone(restart.idle_match(evidence, 1000))

    def test_pause_in_samples_allowed_at_map_transition(self):
        samples = idle_samples()
        for _, match in samples[30:]:
            match["map"] = "mp_raid"
        self.assertIsNotNone(restart.idle_match(samples[:20] + samples[30:], 1000))

    def test_frozen_match_blocks_maintenance(self):
        samples = idle_samples()
        samples[-1][1]["clock"] = samples[-2][1]["clock"]
        self.assertIsNone(restart.idle_match(samples, 1000))

    def test_parse_accepts_only_current_unembedded_native_records(self):
        stamp = datetime.fromtimestamp(995, timezone.utc).isoformat()
        marker = (
            "OUTLANDS_PORTAL_V1|mp_hijacked|conf|playing|10000|0|16|8|8|0|0|0"
            "|none|0|0|0|none|0|0|0"
        )
        log = f"{stamp} chat: {marker}\n{stamp} \x1b[32m{marker}\x1b[0m"
        samples = restart.parse_samples(log, 990, 1000)
        self.assertEqual(len(samples), 1)
        self.assertEqual(samples[0][1]["bots"], 16)
        self.assertEqual(restart.parse_samples(log, 996, 1000), [])


class RestartWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.addCleanup(self.tempdir.cleanup)
        self.state_dir = Path(self.tempdir.name)
        for name in ("instance", "safe_to_restart", "backup", "docker", "verify_recovery"):
            patcher = patch.object(restart, name)
            setattr(self, name, patcher.start())
            self.addCleanup(patcher.stop)
        self.instance.return_value = ("container-id", 100, True, "healthy")

    def run_job(self, apply=True):
        with contextlib.redirect_stdout(io.StringIO()):
            restart.run(apply, self.state_dir)

    def test_read_only_check_never_backs_up_or_restarts(self):
        self.run_job(apply=False)
        self.backup.assert_not_called()
        self.docker.assert_not_called()

    def test_occupancy_change_after_backup_prevents_restart(self):
        self.safe_to_restart.side_effect = [True, False]
        self.run_job()
        self.backup.assert_called_once()
        self.docker.assert_not_called()

    def test_backup_failure_prevents_restart(self):
        self.backup.side_effect = restart.MaintenanceError("backup failed")
        with self.assertRaises(restart.MaintenanceError):
            self.run_job()
        self.docker.assert_not_called()

    def test_restarts_exact_instance_once_and_surfaces_failed_recovery(self):
        self.verify_recovery.return_value = False
        with self.assertRaisesRegex(restart.MaintenanceError, "Post-restart"):
            self.run_job()
        self.docker.assert_called_once_with("restart", "--time", "30", "container-id", timeout=70)
        self.verify_recovery.assert_called_once_with("container-id", 100)
