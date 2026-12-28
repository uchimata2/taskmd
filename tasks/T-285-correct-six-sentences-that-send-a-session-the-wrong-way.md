---
id: T-285
title: Correct the sentences that send a session the wrong way
type: fix
status: proposed
phase: specify
parent: T-244
blocked_by: []
related: [T-282]
work_package: M7
owner: the project owner
business_value: high
effort: s
created: 2026-12-28
updated: 2026-12-28
deliverables: []
---

# T-285 — Correct the sentences that send a session the wrong way

## 1. Specify

**Outcome**
None of the passages named in these findings sends a session or an adopter somewhere wrong.

**Why this one**
Findings TM-05, TM-08, TM-09, TM-13, TM-14, TM-15 in [the register](../docs/audits/2026-12-28-before-1-0-0.md). Each is one or two sentences in a text that every session or every adopter reads.

**Scope**
- In: `SKILL.md`, `adopt.md`, `METHOD.md` §4, `specify.md` and one paragraph of the README
- In: where a project writes down which binding it uses. A guess: one line in its instruction file, which `adopt.md` §4 already has it edit
- Out: the passage on statuses, which is [T-282](T-282-say-which-status-to-write-when-and-how-to-wait-for-a-person.md). Both change what a session loads, so the test on three models is paid for once, for both

**Acceptance criteria**
- [ ] For each finding the old and the new sentence are in the record
- [ ] A fresh reader who gets the new texts does not report any of them again
- [ ] The rule tests pass on three models, together with T-282. The cost is agreed with the owner first: 16.78 dollars the last time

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
