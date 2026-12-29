---
id: T-290
title: Run the whole test suite side by side with one command
type: admin
status: done
phase: review
parent: null
blocked_by: []
related: []
work_package: M7
owner: the project owner
business_value: low
effort: xs
created: 2026-12-28
updated: 2026-12-29
adopter_visible: no
deliverables:
  - tools/run_tests.py
  - tests/test_run_tests.py
---

# T-290 — Run the whole test suite side by side with one command

## 1. Specify

**Outcome**
One command in this repository runs every test module at the same time and says how many tests ran, how many were skipped and what failed.

**Why this one**
Two sessions in a row wrote such a script for themselves and threw it away. On 2026-12-28 the modules
added up to about 86 seconds, and took 37 side by side with the three longest split. A third session wrote it again on the same day: with
the class `Launchers` split by test as well, and eight processes, the 454 tests took 21 seconds. A fourth wrote it that day too, with whole
modules and six processes: 39 seconds, against 81 in one run. A fifth, on 2026-12-29, tried both: 38 seconds with whole modules and six processes, and 39
with the three longest split by class and ten. So splitting by class alone gains nothing.
The count matters as much as the time: without Git's `bin` folder on the path some tests are skipped, and that reads like a pass
([`docs/PUBLISHING.md`](../docs/PUBLISHING.md) §6).

**Scope**
- In: a script under `tools/`, and one line in `docs/PUBLISHING.md` §6. How it divides the tests is for the plan
- In: the same section says that the proof of the leak check prints five lines of the fixture, which holds nine. It prints six, and the
  fixture holds ten, since a line was added on 2026-09-03. Seen by running it on 2026-12-28
- In: one sentence in §1 of the same document: GitHub shows a line break where a release note has one, so the file for
  `--notes-file` has each paragraph on one line. Shown on 2026-12-29 with GitHub's own renderer
- Out: the test workflow, which runs the modules one by one so that each has its own group in the log

**Acceptance criteria**
- [x] It runs as many tests as the modules do one by one, and says so
- [x] A failing test, and a skipped one, each show in what it prints, and a failing one in the exit code
- [x] A test that was found and never ran is named and fails the run, also when its process ends early
- [x] §6 says what the proof of the leak check prints, and §1 how the paragraphs of a note are written, and a run agrees

**Open questions**
- none

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Write the tests, and see them fail | `tests/test_run_tests.py` |
| 2 | Write the script | `tools/run_tests.py` |
| 3 | Compare it with the modules one by one, and time it with several numbers of processes | the figures in section 3 |
| 4 | Break a test, skip some and end a process early, in this repository's own suite | what it prints, in section 3 |
| 5 | Correct §1 and §6 | `docs/PUBLISHING.md` |

**Every process loads all modules and takes every nth test.** Loading them takes 0.3 seconds, and no module or class of the suite has a
setup that its tests share, so a test may run anywhere. The slow tests stand side by side in their classes, and dealing them
out one by one spreads them.

- Rejected: **a process for each module.** The slowest one takes 45 seconds alone, and nothing is faster than that.
- Rejected: **a table of the slow modules and how to split each.** The scripts that were thrown away had one. It is right until
  somebody writes another slow test.
- Rejected: **a pool of processes that each take the next test.** It balances better, and a test that ends its process
  would take the pool with it.

**It counts by name and not by number.** The list of tests comes from unittest before anything runs, and each one ends as
passed, failed, skipped or not run. So the four add up, and a missing test has a name.

## 3. Implement

**Decisions & assumptions**
- **Half the processors by default**, because most tests here start programs of their own. `--processes` changes it. 2026-12-29
- **Each process writes down every result at once, and a last line when it is through.** The first version wrote them all at the
  end, so a process that died took its finished tests with it, and nothing said which one had ended it. 2026-12-29
- **A test of which a part was skipped counts as skipped.** unittest reports the part and says nothing about the test, and the
  first version would have called it *not run*. This suite has one. 2026-12-29
- **A setup that a class shares is reported although no class here has one**: a failure in it, a skip, and a failure in the
  teardown belong to no test, so a count of tests does not show them. 2026-12-29
- **Skips do not change the exit code**, as with unittest. Three tests cannot run on Linux, so a skip is not a fault by itself. It is
  named with its reason, where a module prints a number. Rejected: putting Git's `bin` on the path from the script, because some
  tests are about which shells the path offers. 2026-12-29
- **§6 no longer says how many lines the fixture holds.** Each line says of itself what must become of it, and a test compares
  that with what the check catches. The numbers were a second copy, and went out of date when a line was added. 2026-12-29

**Evidence**, on 2026-12-29:
- *The same tests*: with `test_run_tests.py` at 10 tests, the script found and passed 471, and the ten modules started one by one, as
  the workflow starts them, ran the same number each, 471 together. It has 13 tests now, so there are 474.
- *Time*: 28 seconds with 8 processes and 23 with 12, on a machine with 16. Whole modules side by side took 45 on the same day.
- *Without `sh`*, in PowerShell: `466 passed, 0 failed, 8 skipped, 0 not run`, exit 0, each of the 8 with its reason. The two modules
  they are in say `skipped=6` and `skipped=3`: one test skips two parts.
- *With faults, in a copy of this repository*: a message of `check` was changed, and one test ended its process. `444 passed, 1 failed, 0
  skipped, 29 not run`, exit 1. The failed test is the one about that message, the 29 are named, and the line `A process ended with exit
  code 3 in` names the test that did it.
- *Its own tests* were each seen to fail: 10 without the script, and the later ones on the version before the change they are for.
- *§6 as it is written now*: the check prints the two accepted lines. Without its exclusion it prints those and 6 of the fixture, and
  these are the 6 that are marked `must be caught`, compared by a program.
- *§1*: GitHub's renderer turns the line break in a text of two lines into `<br>`.

**Outputs produced**
- `tools/run_tests.py`, `tests/test_run_tests.py`
- §1 and §6 of `docs/PUBLISHING.md`

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| It runs as many tests as the modules do one by one, and says so | met | The same number for each module. It prints them, and the sum |
| A failing test, and a skipped one, each show in what it prints, and a failing one in the exit code | met | Seen in this suite and not only in invented ones |
| A test that was found and never ran is named and fails the run, also when its process ends early | met | 29 of them, exit 1 |
| §6 says what the proof of the leak check prints, and §1 how the paragraphs of a note are written, and a run agrees | met | Section 3 |

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised while the session that closed T-283 to T-288 was handed off. No phase has been requested. |
| 2026-12-28 | no change | One line was added to the scope: two numbers in `docs/PUBLISHING.md` §6 that are out of date. Found while closing [T-289](T-289-judge-the-small-faults-that-two-fresh-readers-reported-in-the-shipped-texts.md). |
| 2026-12-28 | no change | Section 1 has a faster measurement: the slowest class has to be split by test. |
| 2026-12-28 | no change | Section 1 counts a fourth session that wrote the script for itself, while it graded the audit. |
| 2026-12-29 | no change | A sixth session wrote the script for itself, for the release of 1.0.0. With `test_cli.py` split by test into six parts, `test_runtime.py` into four, and eight processes, the 461 tests took 29 seconds. Whole modules with six processes took 45. |
| 2026-12-29 | no change | One line was added to the scope: how the paragraphs of a release note are written. Found while publishing [T-246](T-246-cut-1-0-0-once-the-audit-s-findings-are-applied.md). |
| 2026-12-29 | → in_progress | **The owner asked for the task**: *Let's do T-290, the one-command test run*. Read as a request for all four phases, because the criteria were written and the task is small. It touches no `plugin/` file and nothing public but the branch `next`. Two criteria were added to the two that stood here, for the scope lines that had none. |
| 2026-12-29 | in_progress → done | Built, used on this suite and on a broken copy of it, and reviewed. |
