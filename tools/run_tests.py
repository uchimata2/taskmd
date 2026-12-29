"""Run every test of this repository in several processes at once, and account for each one (T-290).

unittest finds the tests, and each process loads all of them and takes every nth. That works because
no module and no class here has a setup its tests share. One that gets one is set up in each process.

**Every test that was found ends as passed, failed, skipped or not run, by name.** A runner that only
adds up what its processes report cannot see a test that none of them ran, and prints the same green
line. A skipped test is named with its reason for the same cause: it reads like a pass.

The test workflow does not use this. It runs the modules one by one, so that each has its own group
in the log. This is repository machinery, outside `plugin/`, so an install never copies it.

Usage:

    python tools/run_tests.py                 # every tests/test_*.py
    python tools/run_tests.py --processes 4   # fewer at once
    python tools/run_tests.py some/folder     # the test_*.py of another folder

Exit code: 0 if every test passed or was skipped, 1 if not, 2 if there was nothing to run.
"""

import argparse
import glob
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import unittest
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PASSED, FAILED, SKIPPED, NOT_RUN = "passed", "failed", "skipped", "not run"
END = "end of the share"        # the last line of the notes, and a process that ended early has none

# Half the processors, because most tests here start programs of their own.
PROCESSES = max(1, (os.cpu_count() or 2) // 2)


# --------------------------------------------------------------------------- finding the tests

def flat(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from flat(item)
        else:
            yield item


def tests_of(folder, module):
    """The tests of one module. unittest turns a module that cannot be imported into a failing test."""
    return list(flat(unittest.TestLoader().discover(folder, module, folder)))


def modules_in(folder):
    return sorted(os.path.basename(path) for path in glob.glob(os.path.join(glob.escape(folder), "test_*.py")))


# ----------------------------------------------------------------------------- inside a process

class Record(unittest.TestResult):
    """Writes down what becomes of each test at once, a line for each report, so that a process which
    ends early leaves behind what it had finished."""

    def __init__(self, notes):
        super().__init__()
        self.notes = notes

    def note(self, test, outcome, detail=""):
        self.notes.write(json.dumps([test.id(), outcome, detail]) + "\n")
        self.notes.flush()

    def addSuccess(self, test):
        self.note(test, PASSED)

    def addFailure(self, test, err):
        self.note(test, FAILED, self._exc_info_to_string(err, test))

    addError = addFailure

    def addSkip(self, test, reason):
        whole = getattr(test, "test_case", test)        # a part of a test, as with subTest, knows its test
        self.note(whole, SKIPPED, (test.id()[len(whole.id()):] + " " + reason).strip())

    def addExpectedFailure(self, test, err):
        self.note(test, PASSED)

    def addUnexpectedSuccess(self, test):
        self.note(test, FAILED, "It is marked as an expected failure, and it passed.\n")

    def addSubTest(self, test, subtest, err):
        if err is not None:
            self.note(test, FAILED, "%s\n%s" % (subtest, self._exc_info_to_string(err, test)))


def run_share(folder, share_file, notes_file):
    """Run the tests whose ids are in one file, and write what becomes of them into another."""
    with open(share_file, encoding="utf-8") as fh:
        wanted = set(json.load(fh))
    with open(notes_file, "w", encoding="utf-8") as notes:
        record = Record(notes)
        for module in modules_in(folder):
            unittest.TestSuite(test for test in tests_of(folder, module) if test.id() in wanted).run(record)
        notes.write(json.dumps([END, PASSED, ""]) + "\n")


# ------------------------------------------------------------------------------ around them all

def start_share(folder, share):
    """Run one share in a process of its own. Returns its notes, and a complaint if it did not end well."""
    with tempfile.TemporaryDirectory() as desk:
        share_file, notes_file = os.path.join(desk, "share.json"), os.path.join(desk, "notes.jsonl")
        with open(share_file, "w", encoding="utf-8") as fh:
            json.dump(share, fh)
        done = subprocess.run([sys.executable, os.path.abspath(__file__), folder, "--share", share_file, notes_file],
                              cwd=os.path.dirname(folder), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT)
        notes = []
        if os.path.exists(notes_file):
            with open(notes_file, encoding="utf-8") as fh:
                notes = [json.loads(line) for line in fh if line.endswith("\n")]   # the last may be cut short
    reported = {note[0] for note in notes}
    if END in reported and done.returncode == 0:
        return notes, ""
    left = [] if END in reported else [test for test in share if test not in reported]
    return notes, "A process ended with exit code %d%s. It printed:\n%s" % (
        done.returncode, " in " + left[0] if left else "", done.stdout.decode("utf-8", "replace"))


# ---------------------------------------------------------------------------- reading the notes

def shared_skip(test, notes):
    """The reason, if the setup of the test's class or module skipped it. unittest reports that under
    a name such as `setUpClass (test_x.Class)`, and says nothing about the tests."""
    for name, outcome, reason in notes:
        where = re.match(r"setUp(?:Class|Module) \((.+)\)$", name)
        if where and outcome == SKIPPED and test.startswith(where.group(1) + "."):
            return reason
    return None


def outcomes_in(notes):
    """id -> outcome and details. A test reports more than once if it has parts, as with subTest. Then a
    failure decides, and after it a skip: a test that left something out did not simply pass."""
    out = {}
    for name, outcome, detail in notes:
        before, details = out.get(name, (PASSED, []))
        out[name] = (max(before, outcome, key=(PASSED, SKIPPED, FAILED).index), details + ([detail] if detail else []))
    return out


def report(name, outcome, details):
    if outcome == SKIPPED:
        print("SKIPPED  %s: %s" % (name, "; ".join(details)))
    elif outcome != PASSED:
        print("%-8s %s" % (outcome.upper(), name))
        for line in "\n".join(details).rstrip().splitlines():
            print("    " + line)


def run_all(folder, processes):
    began = time.time()
    found = {module: [test.id() for test in tests_of(folder, module)] for module in modules_in(folder)}
    if not found:
        print("There is no test_*.py in %s" % folder)
        return 2
    every = [test for tests in found.values() for test in tests]
    shares = [share for share in (every[n::processes] for n in range(processes)) if share]
    notes, complaints = [], []
    with ThreadPoolExecutor(len(shares) or 1) as pool:
        for some, complaint in pool.map(lambda share: start_share(folder, share), shares):
            notes += some
            if complaint:
                complaints.append(complaint)
    outcomes = outcomes_in(notes)

    for module, tests in found.items():
        print("%-28s %4d" % (module, len(tests)))
    print()
    count = dict.fromkeys((PASSED, FAILED, SKIPPED, NOT_RUN), 0)
    for test in every:
        outcome, details = outcomes.pop(test, (NOT_RUN, []))
        reason = shared_skip(test, notes) if outcome == NOT_RUN else None
        if reason is not None:
            outcome, details = SKIPPED, [reason]
        count[outcome] += 1
        report(test, outcome, details)
    # What is left belongs to no single test: the setup or the teardown of a class or a module.
    shared = {name: what for name, what in outcomes.items() if what[0] == FAILED}
    for name, (outcome, details) in shared.items():
        report(name, outcome, details)
    for complaint in complaints:
        print(complaint)
    empty = [module for module, tests in found.items() if not tests]
    for module in empty:
        print("NO TESTS %s" % module)
    print("%d tests found: %d passed, %d failed, %d skipped, %d not run. %.0f seconds, %d processes."
          % (len(every), count[PASSED], count[FAILED], count[SKIPPED], count[NOT_RUN], time.time() - began, len(shares)))
    return 1 if count[FAILED] or count[NOT_RUN] or shared or complaints or empty else 0


def at_least_one(text):
    if not text.isdigit() or int(text) < 1:
        raise argparse.ArgumentTypeError("%r is not a number of processes, 1 or more" % text)
    return int(text)


def main():
    parser = argparse.ArgumentParser(description="Run every test at once, and account for each one.")
    parser.add_argument("folder", nargs="?", default=os.path.join(ROOT, "tests"),
                        help="where the test_*.py are (default: tests/ of this repository)")
    parser.add_argument("--processes", type=at_least_one, default=PROCESSES, metavar="N",
                        help="how many run at once (default: half the processors, here %(default)s)")
    parser.add_argument("--share", nargs=2, help=argparse.SUPPRESS)     # how it starts its own processes
    args = parser.parse_args()
    folder = os.path.abspath(args.folder)
    if args.share:
        return run_share(folder, *args.share)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")   # a traceback may hold what a console cannot show
    return run_all(folder, args.processes)


if __name__ == "__main__":
    sys.exit(main())
