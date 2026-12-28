---
id: T-284
title: Do not offer a task that only waits for its child as the next one
type: decision
status: proposed
phase: specify
parent: T-244
blocked_by: []
related: []
work_package: M7
owner: the project owner
business_value: medium
effort: s
created: 2026-12-28
updated: 2026-12-28
deliverables: []
---

# T-284 — Do not offer a task that only waits for its child as the next one

## 1. Specify

**Outcome**
`list --open --limit 1` never names a task that can only wait for an open child, or the texts say why it does.

**Why this one**
Findings TM-10 in [the register](../docs/audits/2026-12-28-before-1-0-0.md). An umbrella of an audit is this case each time, and this audit's own umbrella is one.

**Scope**
- In: whether an open child puts its parent last, always or only once the parent is in review. A parent may still have work of its own
- In: the mark in the last column, which says `blocked` today
- Out: the four other steps of the order

**Acceptance criteria**
- [ ] The rule is stated in *Ordering* of the settings, with what was rejected
- [ ] On this backlog and two live projects each task that moves is named, and each move is right

**Open questions**
- none for the owner yet; the plan brings the measured moves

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
