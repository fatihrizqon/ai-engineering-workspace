import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import issue_queue


class QueueTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        self.addCleanup(os.umask, os.umask(0o077))
        os.chdir(tmp.name)
        subprocess.run(["git", "init", "-q"], check=True)
        subprocess.run(["git", "remote", "add", "origin", "https://github.com/test/app.git"], check=True)
        Path(".gitignore").write_text(".ai/issue-queue/\n")

    def invoke(self, *args, repo="test/app"):
        with patch.object(sys, "argv", ["queue", repo, *args]):
            issue_queue.main()

    @patch("issue_queue.api")
    def test_recovery(self, api):
        self.invoke("start", "Task", "Scope")
        self.invoke("comment", "Task", "Done")
        api.side_effect = OSError("offline")
        with self.assertRaises(OSError):
            self.invoke("sync")
        issues, comments = [], []

        def remote(path, **fields):
            items = comments if "/comments" in path else issues
            if fields:
                items.append(dict(fields, number=7, state="open"))
                raise TimeoutError()
            return items

        api.side_effect = remote
        for _ in range(2):
            with self.assertRaises(TimeoutError):
                self.invoke("sync")
        self.invoke("sync")
        self.invoke("sync")
        self.assertEqual((len(issues), len(comments)), (1, 1))
        self.assertTrue(comments[0]["body"].startswith("Done"))

    @patch("issue_queue.api")
    def test_wrong_repo(self, api):
        with self.assertRaises(SystemExit):
            self.invoke("sync", repo="other/app")
        api.assert_not_called()

    @patch("issue_queue.api")
    def test_existing(self, api):
        self.invoke("start", "Task", "Scope")
        api.side_effect = [[dict(title="Task", number=3, state="open", body="")], [], {}]
        self.invoke("sync")
        self.assertEqual(api.call_args.args[0], "repos/test/app/issues/3/comments")


if __name__ == "__main__":
    unittest.main()
