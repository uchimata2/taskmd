---
id: T-275
title: Let a project mark a table of task ids as intentional
type: deliverable
status: done
phase: review
parent: null
blocked_by: []
related: [T-269]
work_package: M7
owner: the project owner
business_value: medium
effort: s
created: 2026-12-28
updated: 2026-12-28
adopter_visible: yes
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
- [x] A marked table is quiet, and the same table without the mark is reported
- [x] A real second index, a hand-kept copy of the generated one, is still reported
- [x] The message says how to mark a table

**Open questions**
- none for the owner

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Skip a document that carries the mark | `check_duplicate_index` in `cli.py` |
| 2 | Put the mark in the message | the line a reader meets |

## 3. Implement

**Decisions & assumptions**
- The mark is `<!-- taskmd:reader-table -->`, anywhere in the document outside code. A comment shows nothing to a
  reader, and the page that holds the table is where somebody looks for the reason it is quiet.
- It covers the whole document. The price is that a real second index added to a marked page is missed.
- Rejected: staying quiet when the table holds words no task file has. A stale copy has words around it too, so the
  guess would be quiet in the case the class exists for.
- Rejected: a list of pages in the config. A new key breaks every existing config ([T-106](T-106-say-that-the-shipped-config-cannot-gain-a-key.md)).

**Checked by using it**
- One page, three times: without the mark it is reported, with it it is quiet, and a page that only quotes the mark in
  code is reported.

**Outputs produced**
- `plugin/skills/taskmd/taskmd/cli.py`, `README.md`, `tests/test_cli.py`

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| A marked table is quiet, and the same one without the mark is reported | met | A test, on one page |
| A real second index is still reported | met | The tests of the class, which copy the generated index, are unchanged and pass |
| The message says how to mark a table | met | `If it is there for a reader, put <the mark> in that file` |

**Adopter-visible?** yes — the message differs, and a page can be marked.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) step 11. The owner agreed to the recommendation on 2026-12-28; the criteria above are drafted and not yet agreed. No phase has been requested. |
| 2026-12-28 | no change | **Approved for its whole lifecycle, specify through review, by the owner on 2026-12-28**: *Let's implement as many tasks we can before publishing taskmd*. It covers every task open on that day and none raised later. The criteria above were agreed by the same words. Nothing is pushed under it. |
| 2026-12-28 | → done | Built, tested both ways and judged. The two live projects have not marked their pages yet; that is their own edit. |
