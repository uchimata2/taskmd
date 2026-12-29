---
id: T-290
title: Run the whole test suite side by side with one command
type: admin
status: proposed
phase: specify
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
deliverables: []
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
- In: a script under `tools/`, with the longest modules split by test class, and one line in `docs/PUBLISHING.md` §6
- In: the same section says that the proof of the leak check prints five lines of the fixture, which holds nine. It prints six, and the
  fixture holds ten, since a line was added on 2026-09-03. Seen by running it on 2026-12-28
- In: one sentence in §1 of the same document: GitHub shows a line break where a release note has one, so the file for
  `--notes-file` has each paragraph on one line. Shown on 2026-12-29 with GitHub's own renderer
- Out: the test workflow, which runs the modules one by one so that each has its own group in the log

**Acceptance criteria**
- [ ] It runs as many tests as the modules do one by one, and says so
- [ ] A failing test, and a skipped one, each show in what it prints, and a failing one in the exit code

**Open questions**
- none

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 |  |  |

## 3. Implement

**Decisions & assumptions**
- <decision — rationale — date>

**Outputs produced**
- none yet

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
|  |  |  |

**Child fix tasks raised**
- none yet

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised while the session that closed T-283 to T-288 was handed off. No phase has been requested. |
| 2026-12-28 | no change | One line was added to the scope: two numbers in `docs/PUBLISHING.md` §6 that are out of date. Found while closing [T-289](T-289-judge-the-small-faults-that-two-fresh-readers-reported-in-the-shipped-texts.md). |
| 2026-12-28 | no change | Section 1 has a faster measurement: the slowest class has to be split by test. |
| 2026-12-28 | no change | Section 1 counts a fourth session that wrote the script for itself, while it graded the audit. |
| 2026-12-29 | no change | A sixth session wrote the script for itself, for the release of 1.0.0. With `test_cli.py` split by test into six parts, `test_runtime.py` into four, and eight processes, the 461 tests took 29 seconds. Whole modules with six processes took 45. |
| 2026-12-29 | no change | One line was added to the scope: how the paragraphs of a release note are written. Found while publishing [T-246](T-246-cut-1-0-0-once-the-audit-s-findings-are-applied.md). |
