---
id: T-288
title: Stop taskmd.cmd from checking the Windows folder when it starts on a network path
type: fix
status: proposed
phase: specify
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
- Out: the launchers of a copied skill, which do not go through cmd

**Acceptance criteria**
- [ ] From a network folder, the command gives the same answer as from the local path of the same folder, or stops with an exit code that is not 0 and a line that says why
- [ ] A test fails on the behaviour of today
- [ ] From a local folder nothing changes, exit codes and arguments with spaces included

**Open questions**
- Does this go in before the next release, like the findings of the audit? The owner decides. Nobody has asked for it yet.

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

**Adopter-visible?** <yes or no - then set adopter_visible in the front matter, per the test in docs/PUBLISHING.md section 7>

**Child fix tasks raised**
- none yet

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by [T-281](T-281-make-the-documented-windows-commands-work-under-the-default-script-policy.md). It is not one of the audit's findings, so the owner's go-ahead for those does not cover it. |
