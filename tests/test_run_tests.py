"""`tools/run_tests.py` runs the suite in several processes, and this is what keeps it honest (T-290).

A runner that loses a test prints the same green line as one that ran them all, so each case here
gives it a small suite in which something goes wrong and reads what it says about it.
"""

import os
import re
import subprocess
import sys
import tempfile
import textwrap
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNNER = os.path.join(ROOT, "tools", "run_tests.py")

GOOD = """
    import unittest

    class Good(unittest.TestCase):
        def test_one(self):
            pass

        def test_two(self):
            pass

        def test_three(self):
            pass
"""


class TheRunner(unittest.TestCase):
    def run_on(self, *options, **modules):
        """The exit code and the output for a suite made of these modules."""
        with tempfile.TemporaryDirectory() as folder:
            for name, source in modules.items():
                with open(os.path.join(folder, name + ".py"), "w", encoding="utf-8") as fh:
                    fh.write(textwrap.dedent(source))
            done = subprocess.run([sys.executable, RUNNER, folder] + list(options), stdin=subprocess.DEVNULL,
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        return done.returncode, done.stdout.decode("utf-8", "replace").replace("\r\n", "\n")

    def assertCounts(self, out, found, passed, failed, skipped, not_run):
        said = "%d tests found: %d passed, %d failed, %d skipped, %d not run." % (
            found, passed, failed, skipped, not_run)
        self.assertIn(said, out)

    def test_every_test_runs_once_however_many_processes_share_them(self):
        for processes in ("1", "2", "9"):
            with self.subTest(processes=processes):
                code, out = self.run_on("--processes", processes, test_a=GOOD, test_b=GOOD)
                self.assertEqual(0, code, out)
                self.assertCounts(out, 6, 6, 0, 0, 0)
                self.assertEqual([("test_a.py", "3"), ("test_b.py", "3")],
                                 re.findall(r"^(test_\w+\.py) +(\d+)$", out, re.M))

    def test_a_failing_test_is_named_with_its_traceback_and_fails_the_run(self):
        code, out = self.run_on(test_a=GOOD, test_bad="""
            import unittest

            class Bad(unittest.TestCase):
                def test_wrong(self):
                    self.assertEqual("this", "that")

                def test_broken(self):
                    raise KeyError("lost")
        """)
        self.assertEqual(1, code, out)
        self.assertCounts(out, 5, 3, 2, 0, 0)
        self.assertIn("FAILED   test_bad.Bad.test_wrong", out)
        self.assertIn("'this' != 'that'", out)
        self.assertIn("FAILED   test_bad.Bad.test_broken", out)
        self.assertIn("KeyError: 'lost'", out)

    def test_a_skipped_test_is_named_with_its_reason_and_does_not_fail_the_run(self):
        code, out = self.run_on(test_a=GOOD, test_skips="""
            import unittest

            class Skips(unittest.TestCase):
                @unittest.skip("no shell here")
                def test_by_its_decorator(self):
                    pass

                def test_while_it_runs(self):
                    self.skipTest("only on another system")
        """)
        self.assertEqual(0, code, out)
        self.assertCounts(out, 5, 3, 0, 2, 0)
        self.assertIn("SKIPPED  test_skips.Skips.test_by_its_decorator: no shell here", out)
        self.assertIn("SKIPPED  test_skips.Skips.test_while_it_runs: only on another system", out)

    def test_a_test_with_failing_parts_counts_once(self):
        code, out = self.run_on(test_parts="""
            import unittest

            class Parts(unittest.TestCase):
                def test_parts(self):
                    for n in range(3):
                        with self.subTest(n=n):
                            self.assertEqual(1, n)
        """)
        self.assertEqual(1, code, out)
        self.assertCounts(out, 1, 0, 1, 0, 0)
        self.assertIn("(n=0)", out)
        self.assertIn("(n=2)", out)

    def test_a_test_with_a_skipped_part_counts_as_skipped(self):
        """unittest reports the part, and says nothing about the test it belongs to."""
        code, out = self.run_on(test_parts="""
            import unittest

            class Parts(unittest.TestCase):
                def test_parts(self):
                    for shell in ("sh", "cmd"):
                        with self.subTest(shell=shell):
                            if shell == "cmd":
                                self.skipTest("only on Windows")
        """)
        self.assertEqual(0, code, out)
        self.assertCounts(out, 1, 0, 0, 1, 0)
        self.assertIn("SKIPPED  test_parts.Parts.test_parts: (shell='cmd') only on Windows", out)

    def test_expected_failures_pass_and_unexpected_successes_fail(self):
        code, out = self.run_on(test_expects="""
            import unittest

            class Expects(unittest.TestCase):
                @unittest.expectedFailure
                def test_still_broken(self):
                    self.fail("known")

                @unittest.expectedFailure
                def test_repaired(self):
                    pass
        """)
        self.assertEqual(1, code, out)
        self.assertCounts(out, 2, 1, 1, 0, 0)
        self.assertIn("FAILED   test_expects.Expects.test_repaired", out)

    def test_a_process_that_ends_early_is_reported_with_the_test_that_ended_it(self):
        """What it finished before that still counts, and the rest is named as not run."""
        code, out = self.run_on("--processes", "1", test_ends="""
            import os
            import unittest

            class Ends(unittest.TestCase):
                def test_a(self):
                    self.fail("before the end")

                def test_b(self):
                    os._exit(0)

                def test_c(self):
                    pass
        """)
        self.assertEqual(1, code, out)
        self.assertCounts(out, 3, 0, 1, 0, 2)
        for name in "bc":
            self.assertIn("NOT RUN  test_ends.Ends.test_%s" % name, out)
        self.assertIn("ended with exit code 0 in test_ends.Ends.test_b", out)

    def test_a_process_that_fails_after_its_last_test_fails_the_run(self):
        code, out = self.run_on("--processes", "1", test_late="""
            import atexit
            import os
            import unittest

            class Late(unittest.TestCase):
                def test_a(self):
                    atexit.register(lambda: os._exit(7))
        """)
        self.assertEqual(1, code, out)
        self.assertCounts(out, 1, 1, 0, 0, 0)
        self.assertIn("ended with exit code 7", out)

    def test_a_setup_that_a_class_shares_is_reported(self):
        """A failure there belongs to no test, so a count of tests alone would not show it."""
        shared = """
            import unittest

            class Shared(unittest.TestCase):
                @classmethod
                def %s(cls):
                    %s

                def test_a(self):
                    pass

                def test_b(self):
                    pass
        """
        for hook, body, code_expected, counts, said in (
                ("setUpClass", "raise KeyError('no room')", 1, (2, 0, 0, 0, 2), "FAILED   setUpClass (test_shared.Shared)"),
                ("setUpClass", "raise unittest.SkipTest('no shell')", 0, (2, 0, 0, 2, 0),
                 "SKIPPED  test_shared.Shared.test_a: no shell"),
                ("tearDownClass", "raise KeyError('no broom')", 1, (2, 2, 0, 0, 0),
                 "FAILED   tearDownClass (test_shared.Shared)")):
            for processes in ("1", "2"):
                with self.subTest(hook=hook, body=body, processes=processes):
                    code, out = self.run_on("--processes", processes, test_shared=shared % (hook, body))
                    self.assertEqual(code_expected, code, out)
                    self.assertCounts(out, *counts)
                    self.assertIn(said, out)

    def test_a_module_that_cannot_be_imported_fails_the_run(self):
        code, out = self.run_on(test_a=GOOD, test_typo="import no_such_module_anywhere\n")
        self.assertEqual(1, code, out)
        self.assertCounts(out, 4, 3, 1, 0, 0)
        self.assertIn("no_such_module_anywhere", out)

    def test_a_module_without_a_test_fails_the_run(self):
        """`python test_empty.py` prints a zero that nobody reads. A module is there to hold tests."""
        code, out = self.run_on(test_a=GOOD, test_empty="import unittest\n")
        self.assertEqual(1, code, out)
        self.assertIn("NO TESTS test_empty.py", out)

    def test_a_folder_without_test_modules_is_no_pass(self):
        code, out = self.run_on(helper="x = 1\n")
        self.assertEqual(2, code, out)
        self.assertIn("no test_*.py", out)

    def test_a_number_of_processes_that_makes_no_sense_is_refused(self):
        for wrong in ("0", "-1", "many"):
            with self.subTest(wrong=wrong):
                code, out = self.run_on("--processes", wrong, test_a=GOOD)
                self.assertEqual(2, code, out)
                self.assertIn("--processes", out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
