---
id: T-272
title: Print the whole task with context, so one call is enough
type: deliverable
status: proposed
phase: specify
parent: null
blocked_by: []
related: [T-269, T-271]
work_package: M7
owner: the project owner
business_value: high
effort: s
created: 2026-12-28
updated: 2026-12-28
deliverables: []
---

# T-272 — Print the whole task with context, so one call is enough

## 1. Specify

**Outcome**
`taskmd context <id>` prints the task's own text together with its derived edges, and a session that ran it has
no reason to open the file.

**Why this one**
The owner agreed to it on 2026-12-28. In [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) 4 of 12 test sessions ran `context`, and all four read the
task file as well. No live session has run it since August. On one test task it printed 487 characters
of a file of 2,196.

**Scope**
- In: the task's text, its edges in both directions with title and status, and its declared outputs
- In: what happens with a very long record, such as one of 40 KB
- Out: the wording in `SKILL.md`, which is [T-271](T-271-shorten-what-a-session-loads-and-fix-the-rules-sessions-ignore.md)

**Inputs**
- `docs/SCOPE.md` R-15: *everything needed to start one task and nothing else*
- `plugin/skills/taskmd/docs/bindings/local-markdown.md`, which says today that `context` is not the *read*

**Acceptance criteria**
- [ ] The output holds the whole body and both directions of every edge, shown on a task whose inverse edge is
  written only on the other side
- [ ] The binding no longer says that `context` leaves the text out
- [ ] In a fresh session that runs it, the task file is not opened as well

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
