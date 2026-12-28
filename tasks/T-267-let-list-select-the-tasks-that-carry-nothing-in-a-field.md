---
id: T-267
title: Let list select the tasks that carry nothing in a field
type: deliverable
status: done
phase: review
parent: null
blocked_by: []
related: [T-230, T-266, T-268, T-260]
work_package: M7
owner: the project owner
business_value: high
effort: s
created: 2026-12-22
updated: 2026-12-28
adopter_visible: yes
deliverables: []
---

# T-267 — Let list select the tasks that carry nothing in a field

## 1. Specify

**Outcome**
`taskmd list --without <field>` prints the tasks whose field is empty or absent, and gives the same
answer from every shell.

**Why this one**
[T-230](T-230-a-task-gated-on-an-external-event-has-no-field-and-sorts-as-startable.md) chose a
per-project `waiting_on` field. It shows who a task waits for, and nothing selects the tasks that wait
for nobody. In an outside project of 43 open tasks, 10 carried `waiting_on` and 9 of those were not
blocked, so `list` presented them as startable.

**What an empty value can and cannot do today**, run on 2026-12-22:

| Call | Answer |
| :--- | :--- |
| `list --waiting_on ""` from sh | works |
| the same from PowerShell 7 or 5.1 | refused: the empty argument never arrives |
| `list --parent ""`, a link | no rows, although tasks with no parent exist |
| `list --effort ""`, a vocabulary | refused: `effort does not take ''` |

So the gap is wider than `waiting_on`: tasks with no parent and tasks with no estimate cannot be
selected from any shell.

**Scope**
- In: the three kinds of field — vocabulary, link and plain — and more than one `--without` in a call
- In: the shipped description of `list`. The config carries one, and it has two copies to edit in step
  ([T-260](T-260-assert-that-a-project-s-config-and-the-shipped-default-still-agree.md))
- Out: a *not before* date. `waiting_on` plus this flag covers it, and T-268 records the refusal
- Out: sorting, also T-268

**Inputs**
- `plugin/skills/taskmd/taskmd/cli.py` — `LIST_OPTIONS`, `parse_filters`, `matches`. A comment there
  says `--limit` is the only option that takes a value, which this makes false
- `docs/SCOPE.md` §4, non-goal 11: selecting a subset by stored value or edge is inside its carve-out

**Acceptance criteria**
- [x] `list --open --without waiting_on` gives the same rows from sh, PowerShell 7 and 5.1
- [x] It works on one field of each kind, each shown on a case where a filter could not
- [x] An unknown field gets the existing `unknown filter` message, and a missing one `needs a value`
- [x] A project with a field named `without` is told what happens, in the place that names the flags

**Open questions**
- none for the owner

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Add the flag, repeatable | `LIST_OPTIONS` and `parse_filters` in `cli.py` |
| 2 | Describe it once | the shipped config and the README |
| 3 | Run it from three shells | the rows from each |

## 3. Implement

**Decisions & assumptions**
- A link counts from either end, as every view shows it: `--without children` leaves out a parent, although nothing
  in its own file says it is one.
- Empty means absent, blank, `none`, `null` or `[]`, the words the tool already reads as nothing.
- A project whose own field is named `without` cannot filter on it, and `list --help` says so there. Rejected:
  another name for the flag, because every name can be somebody's field.
- The config of this repository no longer holds a copy of the description ([T-260](T-260-assert-that-a-project-s-config-and-the-shipped-default-still-agree.md)), so there was one text to edit.

**Checked by using it**
- `waiting_on`, `parent` and `effort`, one field of each kind, on this repository and on the first live project. Each
  gave the same rows from sh, PowerShell 7 and Windows PowerShell 5.1. On the live project 30 of 42 open tasks wait for
  nobody.

**Outputs produced**
- `plugin/skills/taskmd/taskmd/cli.py`, `taskmd/defaults/config.md`, `README.md`, `tests/test_list.py`

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| The same rows from the three shells | met | Six comparisons, all equal |
| It works on one field of each kind, where a filter could not | met | A test for each: `effort` refuses an empty value, and `--parent ""` finds nothing |
| An unknown field and a missing one get the existing messages | met | `unknown filter: --colour` and `needs a value` |
| A project with a field named `without` is told | met | One `note:` line in `list --help`, and none in a project without such a field |

**Adopter-visible?** yes — a new flag.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-22 | → proposed | The owner accepted the feature on 2026-12-22 ([T-268](T-268-decide-the-six-suggestions-from-a-non-software-adopter.md)). That settles whether, not when: no phase has been requested yet. |
| 2026-12-28 | no change | **Approved for its whole lifecycle, specify through review, by the owner on 2026-12-28**: *Let's implement as many tasks we can before publishing taskmd*. It covers every task open on that day and none raised later. The criteria above were agreed by the same words. Nothing is pushed under it. |
| 2026-12-28 | → done | Built, run from three shells and judged. |
