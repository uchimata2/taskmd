---
id: T-275
title: Let a project mark a table of task ids as intentional
type: deliverable
status: proposed
phase: specify
parent: null
blocked_by: []
related: [T-269]
work_package: M7
owner: the project owner
business_value: medium
effort: s
created: 2026-12-28
updated: 2026-12-28
deliverables: []
---

# T-275 — Let a project mark a table of task ids as intentional

## 1. Specify

**Outcome**
A project can say that a table of task ids is written for a reader, and `check` then stops reporting it as a
second index.

**Why this one**
The owner agreed to it on 2026-12-28. `DUPLICATE INDEX` was printed 30 times in two live projects of [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md),
more than any other problem, on tables the owner wanted. An alarm that is always wrong teaches a session to
ignore `check`.

**Scope**
- In: how the mark is written, in the document that holds the table
- In: whether the class should fire on such a table at all when it holds text that no task file has
- Out: the other 21 classes

**Inputs**
- `plugin/skills/taskmd/taskmd/cli.py`, the `DUPLICATE INDEX` check and its reason

**Acceptance criteria**
- [ ] A marked table is quiet, and the same table without the mark is reported
- [ ] A real second index, a hand-kept copy of the generated one, is still reported
- [ ] The message says how to mark a table

**Open questions**
- none for the owner

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 |  |  |
| 2 |  |  |

## 3. Implement

**Decisions & assumptions**
- <decision — rationale — date>

**Outputs produced**
- `deliverables/...`

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
|  |  |  |

**Adopter-visible?** <yes or no - then set adopter_visible in the front matter, per the test in docs/PUBLISHING.md section 7>

**Child fix tasks raised**
- <T-NNN or "none">

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) step 11. The owner agreed to the recommendation on 2026-12-28; the criteria above are drafted and not yet agreed. No phase has been requested. |
