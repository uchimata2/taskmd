---
id: T-281
title: Make the documented Windows commands work under the default script policy
type: fix
status: proposed
phase: specify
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
---

# T-281 — Make the documented Windows commands work under the default script policy

## 1. Specify

**Outcome**
Every command that `SKILL.md` and `README.md` give for Windows runs on a Windows machine whose script policy nobody has changed.

**Why this one**
Findings TM-04 in [the register](../docs/audits/2026-12-28-before-1-0-0.md). It was not seen here because this machine's policy is loosened. A copied skill is what the README recommends for release gates and hooks.

**Scope**
- In: `SKILL.md`, `README.md`, and the test that reads the launcher's name out of `SKILL.md`
- In: a guess at the remedy, `-ExecutionPolicy Bypass` as `bin/taskmd.cmd` has it, or a `taskmd.cmd` beside the skill's launchers
- Out: changing anybody's policy

**Acceptance criteria**
- [ ] Each documented command runs with `-ExecutionPolicy Restricted` around it, shown on the old form failing
- [ ] A test fails if a documented form stops working under that policy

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
