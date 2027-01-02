#!/usr/bin/env python3
"""Tests for the run ledger and the share tool. Usage: python3 scripts/test_tools.py"""
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import make_share_copy


class Ledger(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.file = str(pathlib.Path(self.dir.name) / "run.json")

    def tearDown(self):
        self.dir.cleanup()

    def run_it(self, cmd, *args, ok=True):
        r = subprocess.run([sys.executable, str(HERE / "run_ledger.py"), cmd, self.file, *map(str, args)],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode == 0, ok, r.stdout + r.stderr)
        return (r.stdout + r.stderr).strip()

    def send(self, pid, channel, end="sent"):
        self.run_it("mark", pid, channel, "sending")
        self.run_it("mark", pid, channel, end)

    def test_never_sends_twice(self):
        self.run_it("init", "--goal", 5)
        self.run_it("add", 1)
        self.send(1, "text")
        self.assertIn("Do not send again", self.run_it("mark", 1, "text", "sending", ok=False))

    def test_cut_off_send_is_flagged(self):
        self.run_it("init", "--goal", 5)
        self.run_it("add", 1, 2)
        self.run_it("mark", 1, "text", "sending")
        self.assertIn("CHECK TIMELINE: 1 text", self.run_it("status"))
        self.assertIn("Do not send again", self.run_it("mark", 1, "text", "sending", ok=False))

    def test_duplicates_by_phone_or_email(self):
        self.run_it("init", "--goal", 5)
        self.run_it("add", 1, 2, 3)
        self.assertEqual(self.run_it("check", 1, "--phone", "(555) 010-2000", "--email", "A@x.test"), "OK")
        self.assertEqual(self.run_it("check", 1, "--phone", "555-010-2000"), "OK")
        self.assertIn("DUPLICATE of 1", self.run_it("check", 2, "--phone", "+1 555 010 2000"))
        self.assertIn("DUPLICATE of 1", self.run_it("check", 3, "--email", "a@x.test"))
        self.assertNotIn("0102000", pathlib.Path(self.file).read_text())

    def test_skips_do_not_count_and_new_leads_go_first(self):
        self.run_it("init", "--goal", 2)
        self.run_it("add", 1, 2, 3)
        self.run_it("add", 9, "--front")
        self.assertEqual(self.run_it("next", "--n", 1), "9")
        self.run_it("skip", 9, "sold")
        self.send(1, "text")
        self.assertEqual(self.run_it("next"), "2")
        self.send(2, "email")
        self.assertIn("GOAL REACHED", self.run_it("next"))

    def test_limits(self):
        self.run_it("init", "--goal", 251, ok=False)
        self.run_it("init", "--goal", 250)
        self.run_it("init", "--goal", 50, ok=False)

    def test_safety_stops(self):
        self.run_it("init", "--goal", 50)
        self.run_it("add", *range(40))
        for i in range(3):
            self.assertEqual(self.run_it("health"), "OK")
            self.send(i, "text", "failed")
        self.assertIn("STOP", self.run_it("health"))
        for i in range(3, 21):
            self.send(i, "email")
        self.assertEqual(self.run_it("health"), "OK")
        for i in range(21, 23):
            self.send(i, "email", "bounced")
        self.assertIn("bounced", self.run_it("health"))

    def test_opt_outs(self):
        self.run_it("init", "--goal", 50)
        self.run_it("add", 1, 2, 3)
        for i in (1, 1, 2):
            self.run_it("optout", i)
        self.assertEqual(self.run_it("health"), "OK")
        self.run_it("mark", 1, "text", "sending", ok=False)
        self.run_it("optout", 3)
        self.assertIn("STOP", self.run_it("health"))

    def test_full_run_of_250(self):
        self.run_it("init", "--goal", 250)
        self.run_it("add", *range(1000, 1300))
        seen = []
        while True:
            out = self.run_it("next")
            if "GOAL" in out:
                break
            for pid in out.split():
                self.assertNotIn(pid, seen)
                seen.append(pid)
                if int(pid) % 10 == 0:
                    self.run_it("skip", pid, "hold")
                else:
                    self.send(pid, "text")
        self.assertIn("250 of 250", self.run_it("status"))
        self.assertIn("250 calls in line, at least 500 minutes", self.run_it("calls"))
        self.assertEqual(self.run_it("report").count("🟡"), 250)


class Share(unittest.TestCase):
    def test_clean_copy_builds(self):
        with tempfile.TemporaryDirectory() as d:
            made, issues = make_share_copy.build(ROOT, d)
            self.assertEqual(issues, [])
            self.assertTrue(made.exists())

    def test_leaks_are_refused(self):
        for leak in ("Zebulon", "call (555) 010-2000", "12 at 4455 Main St", "me@store.test", "https://store.test/list/9"):
            with tempfile.TemporaryDirectory() as d:
                src = pathlib.Path(d) / "src"
                shutil.copytree(ROOT, src)
                with open(src / "references/my-setup.md", "a", encoding="utf-8") as f:
                    f.write("\n, Zebulon\n")
                with open(src / "references/lessons.md", "a", encoding="utf-8") as f:
                    f.write(leak + "\n")
                made, issues = make_share_copy.build(src, pathlib.Path(d) / "out")
                self.assertIsNone(made, leak)
                self.assertTrue(issues)


if __name__ == "__main__":
    unittest.main()
