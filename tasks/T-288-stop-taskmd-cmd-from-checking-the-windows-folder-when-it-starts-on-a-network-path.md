---
id: T-288
title: Stop taskmd.cmd from checking the Windows folder when it starts on a network path
type: fix
status: done
phase: review
parent: null
blocked_by: []
related: [T-281]
work_package: M7
owner: the project owner
business_value: high
effort: s
created: 2026-12-28
updated: 2026-12-28
deliverables: []
adopter_visible: yes
---

# T-288 — Stop taskmd.cmd from checking the Windows folder when it starts on a network path

## 1. Specify

**Outcome**
Started from a network folder, `taskmd` on Windows reads the project in that folder, or says that it cannot. It never reports on another one.

**Why this one**
Found on 2026-12-28 while [T-281](T-281-make-the-documented-windows-commands-work-under-the-default-script-policy.md) compared two remedies. `cmd.exe` cannot
have a network path as its current folder, so it goes to the Windows folder instead. That folder has a subfolder `Tasks`, which taskmd
takes for a project. One project with one broken link, checked twice with the shipped `bin/taskmd.cmd`:

- from its local path: `1 problem(s) - 1 task(s)`, exit 1
- from the same folder by its network path: `UNC paths are not supported.  Defaulting to Windows directory.`, then `OK - 0 task(s)`, exit 0

A gate that reads the exit code passes. `taskmd.ps1`, started directly, gives the right answer from both.

**Scope**
- In: `plugin/bin/taskmd.cmd`, which is what `taskmd` starts in PowerShell and cmd for an installed plugin
- In: whether any folder named `tasks` should be enough to make a project, if that is the better place for the remedy
- In: a start in `System32`, found while this was tried. Section 3 has it
- Out: making cmd read a project from a network folder. It cannot stand in one

**Acceptance criteria**
- [ ] From a network folder, the command gives the same answer as from the local path of the same folder, or stops with an exit code that is not 0 and a line that says why
- [ ] A test fails on the behaviour of today
- [ ] From a local folder nothing changes, exit codes and arguments with spaces included

**Open questions**
- none. **Does this go in before the next release?** Yes, by the owner's request of 2026-12-28, in the log

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Find out what `taskmd.cmd` can still know about the folder it was started in | the place of the remedy, in section 3 |
| 2 | Write the case down as tests, with a made-up Windows folder and with the real one, and see them fail | tests in `tests/test_runtime.py` |
| 3 | Correct it | `discovery.py` |
| 4 | Repeat the reported case by hand, and compare a local folder before and after | the result, in section 3 |

## 3. Implement

**Decisions & assumptions**
- **The remedy is in how a project is found, and not in `taskmd.cmd`.** cmd has left the network folder before the first line of that file runs,
  and nothing it can read names the folder. So the command says that it cannot, which the outcome allows. 2026-12-28
- **The Windows folder, and one directly in it, is a project only with a `.taskmd/config.md`.** A folder named `Tasks` proves nothing there:
  `System32` and `SysWOW64` have one as well. Deeper folders are judged as before, because a build service may work in the `Temp` there. 2026-12-28
- Rejected: a check in `taskmd.cmd` that refuses to run in the Windows folder. It would refuse `--root <network folder>` too, which works,
  and would leave the other three launchers as they were. 2026-12-28
- Rejected: a `.taskmd/config.md` for every project. That breaks each one that runs on the defaults. 2026-12-28
- **It is wider than reported.** Every launcher, started in `System32`, said `OK - 0 task(s)`, exit 0. An elevated terminal starts there, and so
  does a scheduled task that names no folder. `index` would have written its file into the `Tasks` folder of Windows. 2026-12-28

**Checked by using it**
- The case of section 1 again, by hand. `taskmd.cmd check` from the network folder: `No taskmd project here. This is the Windows folder or a
  folder in it ...`, exit 2. It said `OK`, exit 0, before. With `--root` and the network path, as the message advises: `1 problem(s) - 1 task(s)`,
  exit 1, which is the right answer.
- A test starts all four launchers in the real Windows folder, in the real `System32`, and in a network folder where the machine offers one.
  My first version failed it: it knew the Windows folder and not `System32`, and the test with a made-up folder had not noticed.
- From a local folder, the old and the new `taskmd.cmd` with four sets of arguments, one with a space and one that is refused: the same output
  and the same exit codes.
- The whole suite passes on Windows.

**Outputs produced**
- `plugin/skills/taskmd/taskmd/discovery.py`
- `tests/test_runtime.py`

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| From a network folder, the command gives the same answer as from the local path of the same folder, or stops with an exit code that is not 0 and a line that says why | met | The second half: exit 2, and the line names two ways out. One of them was run |
| A test fails on the behaviour of today | met | Nine failures on the old code with a made-up folder. On the real folders the old behaviour was shown by hand, because the old code reads the whole Windows folder and a test of it does not end in two minutes |
| From a local folder nothing changes, exit codes and arguments with spaces included | met | Four sets of arguments, compared |

**Adopter-visible?** yes: the commands stop where they said `OK` before.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by [T-281](T-281-make-the-documented-windows-commands-work-under-the-default-script-policy.md). It is not one of the audit's findings, so the owner's go-ahead for those does not cover it. |
| 2026-12-28 | proposed → done | All four phases in one session, on the owner's request of 2026-12-28: *Do all S-sized tasks, spec, plan, implement, review/test, commit, push*. That covers this task and answers its open question: it goes in before the next release. |
