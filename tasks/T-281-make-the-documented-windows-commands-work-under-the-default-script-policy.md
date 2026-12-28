---
id: T-281
title: Make the documented Windows commands work under the default script policy
type: fix
status: done
phase: review
parent: T-244
blocked_by: []
related: []
work_package: M7
owner: the project owner
business_value: critical
effort: xs
created: 2026-12-28
updated: 2026-12-28
deliverables: []
adopter_visible: yes
---

# T-281 — Make the documented Windows commands work under the default script policy

## 1. Specify

**Outcome**
Every command that `SKILL.md` and `README.md` give for Windows runs on a Windows machine whose script policy nobody has changed.

**Why this one**
Findings TM-04 in [the register](../docs/audits/2026-12-28-before-1-0-0.md). It was not seen here because this machine's policy is loosened. A copied skill is what the README recommends for release gates and hooks.

**Scope**
- In: `SKILL.md`, `README.md`, and the test that reads the launcher's name out of `SKILL.md`
- In: a second cause, found while the first was reproduced. In Windows PowerShell 5.1 the README's second command fails under any
  policy, with `No such directory: ~\.claude\skills\taskmd`, because 5.1 does not replace a `~` in an argument. PowerShell 7 does
- Out: changing anybody's policy
- Out: a policy that an administrator sets for the machine. It overrules every form a command can take
- Out: `bin/taskmd.cmd` reading the wrong project from a network folder, [T-288](T-288-stop-taskmd-cmd-from-checking-the-windows-folder-when-it-starts-on-a-network-path.md)

**Acceptance criteria**
- [ ] Each documented command runs with `-ExecutionPolicy Restricted` around it, shown on the old form failing
- [ ] A test fails if a documented form stops working under that policy
- [ ] Both hold in Windows PowerShell 5.1, which every Windows machine has, and in PowerShell 7

**Open questions**
- none

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Run each documented command word for word on a copied skill, in 5.1 and 7, under `Restricted` and under a loosened policy | the result, in section 3 |
| 2 | Try both remedies the task was raised with, from each shell, with a space in the path, and from a network folder | the choice, in section 3 |
| 3 | Write a test that reads the commands out of the two documents and runs them, and see it fail | a test in `tests/test_runtime.py` |
| 4 | Correct the commands | `SKILL.md`, `README.md` |
| 5 | Break each corrected command again, one at a time, and see the test name it | the result, in section 3 |

## 3. Implement

**Decisions & assumptions**
- **The commands carry `-NoProfile -ExecutionPolicy Bypass`, the words `bin/taskmd.cmd` already uses.** Rejected: a `taskmd.cmd` beside the
  skill's launchers, which gives a shorter command. It was built and tried, and it works from cmd, PowerShell and Git Bash. But from a
  network folder cmd goes to the Windows folder, and taskmd then says `OK` about that one. Nothing else that was tried separates the two. 2026-12-28
- **Paths start with `$HOME` and not with `~`.** Windows PowerShell 5.1 passes a `~` in an argument on as it is. 2026-12-28
- **`-NoProfile` is in the documented form too.** Without it, the policy for this one run would let a profile script run that the machine
  refuses otherwise, and what it prints would mix with the answer. 2026-12-28
- **The README's PowerShell block makes the `tasks` folder**, as its bash block does. Without it the command ended with `No taskmd project
  here`, exit 2, in a new project. 2026-12-28
- **The README says why the line is long**, in two sentences. Otherwise somebody shortens it, or takes it for an attack. 2026-12-28
- **The test runs only on Windows.** The test workflow runs on Linux, where there is no script policy, and skips it there. 2026-12-28

**Checked by using it**
- A copied skill in a home folder with a space in its name, the commands word for word, in 5.1.26100 and 7.7.1. Under `Restricted` all three
  old commands were refused in both: `cannot be loaded because running scripts is disabled`. Under a loosened policy the README's second one
  still failed in 5.1, with `No such directory: ~\.claude\skills\taskmd`, exit 2.
- The guess of this task with a `~`, `-File ~\.claude\...`, fails in 5.1 as well: `The argument ... to the -File parameter does not exist`.
- The corrected commands, under `Restricted`: `OK - 0 task(s)`, exit 0, all three in both. The form of `SKILL.md` also from cmd and from Git
  Bash. From a network folder it reports the one broken link that is there, exit 1, as from the local path.
- The new test failed on the old documents in 6 cases of 6. Then each correction was taken back alone, in a copy of the repository:

  | Taken back | Failures | In |
  | :--- | :---: | :--- |
  | the policy, in the README's first command | 2 | 5.1 and 7 |
  | the policy, in the README's second command | 2 | 5.1 and 7 |
  | `$HOME`, in the README's `--root` | 1 | 5.1 only, as expected |
  | `mkdir tasks`, in the README | 4 | 5.1 and 7, with the command of `SKILL.md`, which then has no project |
  | the policy, in `SKILL.md` | 2 | 5.1 and 7 |
  | the Windows form, in `SKILL.md` | 1 | it finds no command and says so |
  | nothing | 0 | |

- The test first runs a script file directly, which the policy must refuse. If it runs, the test fails and says that it proves nothing.
- The whole suite, 425 tests, passes on Windows.

**Outputs produced**
- `README.md`, `plugin/skills/taskmd/SKILL.md`
- `tests/test_runtime.py`
- [T-288](T-288-stop-taskmd-cmd-from-checking-the-windows-folder-when-it-starts-on-a-network-path.md), for what the comparison of the two remedies found

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| Each documented command runs with `-ExecutionPolicy Restricted` around it, shown on the old form failing | met | Three commands, read out of the two documents. Refused before, `OK` and exit 0 after |
| A test fails if a documented form stops working under that policy | met | Six ways to break one, each made to fail by itself. It runs on Windows only, so the test workflow does not see it |
| Both hold in Windows PowerShell 5.1 and in PowerShell 7 | met | Every case ran in both. One of them fails in 5.1 alone |

**Adopter-visible?** yes: other commands in the README and in `SKILL.md`.

**Child fix tasks raised**
- none. [T-288](T-288-stop-taskmd-cmd-from-checking-the-windows-folder-when-it-starts-on-a-network-path.md) is a soft link: `bin/taskmd.cmd` is not one of the documented commands of this task

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by the audit, [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md). The remedy named here is a guess until somebody tries it. Not started: no phase has been requested. |
| 2026-12-28 | no change | **The owner allowed this task to run through all four phases without a stop**, together with the other fixes of the audit. What that covers, and what it does not, is in [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md) section 3. |
| 2026-12-28 | proposed → done | All four phases in one session, as the owner allowed in the row above. The third criterion was added in specify, when the second cause was found. The first two are as they were raised. |
