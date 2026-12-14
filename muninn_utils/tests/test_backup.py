"""Tests for muninn_utils.backup's credential checks — no network, no Turso."""
import unittest
from unittest import mock

from muninn_utils import backup, gh_proxy

REAL_PAT = "github_pat_" + "x" * 40


class TestCheckTokenLive(unittest.TestCase):
    def test_200_passes(self):
        backup.check_token_live("o/r", lambda p: (200, {"full_name": "o/r"}))

    def test_401_names_github_env(self):
        with self.assertRaises(backup.BackupError) as cm:
            backup.check_token_live("o/r", lambda p: (401, {"message": "Bad credentials"}))
        msg = str(cm.exception)
        self.assertIn("401", msg)
        self.assertIn("GitHub.env", msg)

    def test_other_status_raises(self):
        with self.assertRaises(backup.BackupError) as cm:
            backup.check_token_live("o/r", lambda p: (404, {"message": "Not Found"}))
        self.assertIn("HTTP 404", str(cm.exception))


class TestRunBackupStopsBeforeDump(unittest.TestCase):
    """A revoked token must fail before the full table dump, not after it."""

    def test_revoked_token_skips_dump(self):
        with (
            mock.patch.dict("os.environ", {"GH_TOKEN": REAL_PAT}),
            mock.patch.object(backup, "days_since_last_backup", return_value=8.0),
            mock.patch.object(gh_proxy, "rest",
                              return_value=(401, {"message": "Bad credentials"})),
            mock.patch.object(backup, "dump_tables") as dump,
            self.assertRaises(backup.BackupError),
        ):
            backup.run_backup(store=False)
        dump.assert_not_called()


if __name__ == "__main__":
    unittest.main()
