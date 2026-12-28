---
id: T-280
title: Report a task file that cannot be read, instead of dropping it
type: fix
status: proposed
phase: specify
parent: T-244
blocked_by: []
related: []
work_package: M7
owner: the project owner
business_value: critical
effort: m
created: 2026-12-28
updated: 2026-12-28
deliverables: []
---

# T-280 — Report a task file that cannot be read, instead of dropping it

## 1. Specify

**Outcome**
No file that is meant to be a task leaves every view without a line that names it, and no single file stops the commands.

**Why this one**
Findings TM-01, TM-02, TM-03 in [the register](../docs/audits/2026-12-28-before-1-0-0.md). All three lose work from sight while `check` says OK, or stop everything without naming the file. Windows PowerShell writes two of the shapes by default. They are older than 0.7.0.

**Scope**
- In: a byte-order mark, an empty first line, no closing `---`, no `id`, a file that is not UTF-8, a missing or empty `status`
- In: which files count as *meant to be a task*. A guess: named like one, `<id>-*.md`, or with front-matter that has a title
- Out: repairing a file. taskmd never writes a task file

**Acceptance criteria**
- [ ] Each shape above gives a line that names the file, from `check` and `index`, or the task is simply read, as with a byte-order mark
- [ ] One unreadable file does not stop `list` and `context` for the others
- [ ] A note without front-matter, and a template, stay quiet
- [ ] No new line appears on this backlog and two live projects, or each one is right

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

**Adopter-visible?** <yes or no - then set adopter_visible in the front matter, per the test in docs/PUBLISHING.md section 7>

**Child fix tasks raised**
- none yet

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by the audit, [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md). The remedy named here is a guess until somebody tries it. Not started: no phase has been requested. |
| 2026-12-28 | no change | **The owner allowed this task to run through all four phases without a stop**, together with the other fixes of the audit. What that covers, and what it does not, is in [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md) section 3. |
