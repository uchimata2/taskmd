---
id: T-283
title: Show every title whole, in the list and in the index
type: fix
status: proposed
phase: specify
parent: T-244
blocked_by: []
related: []
work_package: M7
owner: the project owner
business_value: high
effort: s
created: 2026-12-28
updated: 2026-12-28
deliverables: []
---

# T-283 — Show every title whole, in the list and in the index

## 1. Specify

**Outcome**
A title appears in `list`, in the index and in `context` as it was written, also with ` #` or `|` in it.

**Why this one**
Findings TM-11, TM-12 in [the register](../docs/audits/2026-12-28-before-1-0-0.md). The first says something false without notice. The second makes a project fail on a generated file.

Two more, seen on 2026-12-28 after [T-280](T-280-report-a-task-file-that-cannot-be-read-instead-of-dropping-it.md): `title: [Draft,v2]` is listed as `[Draft, v2]`, because it is read as a list, and
`title: none` is listed as an empty title.

**Scope**
- In: titles, and other plain values that a view shows
- In: whether ` # ` starts a comment in a task file at all. The settings file needs it; a task file may not
- Out: YAML quoting, unless it turns out to be the smaller answer

**Acceptance criteria**
- [ ] `Answer issue #12 for Ann` and `Yes | no` appear whole in all three views, and `index` exits 0
- [ ] A comment after a value in the settings still works, and what happens in a task file is stated
- [ ] The index of this backlog changes only where a title was cut, and each change is right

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
| 2026-12-28 | no change | Two more titles that are not shown as written, added to section 1. Found while closing [T-280](T-280-report-a-task-file-that-cannot-be-read-instead-of-dropping-it.md). |
