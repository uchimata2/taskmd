---
id: T-274
title: Let list order tasks by due date and by who acts
type: deliverable
status: done
phase: review
parent: null
blocked_by: []
related: [T-269, T-268, T-267, T-230]
work_package: M7
owner: the project owner
business_value: high
effort: m
created: 2026-12-28
updated: 2026-12-28
adopter_visible: yes
deliverables: []
---

# T-274 — Let list order tasks by due date and by who acts

## 1. Specify

**Outcome**
`taskmd list --open` can answer *what is due next, and who has to act*, without a session sorting the rows itself.

**Why this one**
The owner agreed to it on 2026-12-28, which reopens suggestion 1 of
[T-268](T-268-decide-the-six-suggestions-from-a-non-software-adopter.md), held on 2026-12-22. New since then: all
three live projects of [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) added `due` and `waiting_on`, and the first one's own instructions say that
`list`'s order does not serve and sort `--json` by hand. It did so in 132 of 134 calls, although `due` is
already in its `index_columns`.

**Scope**
- In: how a project says which field is the date and which names the person who acts
- In: where a task with no date goes, and a blocker with no date of its own that holds up a dated task
- In: whether this is a setting, a flag or both
- Out: reminders, recurrence and anything that depends on today's date, which non-goal 10 excludes

**Inputs**
- `docs/SCOPE.md` non-goals 1, 10 and 11. Ordering is allowed there for value and effort only, so this needs an
  amendment, and that is the owner's
- [T-106](T-106-say-that-the-shipped-config-cannot-gain-a-key.md): a new configuration key breaks existing configs

**Acceptance criteria**
- [x] On a project with `due` and `waiting_on`, one call gives the order the first live project sorts by hand
- [x] A project that sets nothing sees the order it sees today, byte for byte
- [x] A blocker without a date is placed by the date of what it holds up, shown on a case
- [x] The non-goal that forbids this is amended, or the design is shown to fit inside it

**Open questions**
- Answered: the owner agreed to the amendment on 2026-12-28

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Choose between a setting and a flag | a decision, below |
| 2 | Build it, with a blocker taking the date of what it holds up | `sort_values` in `cli.py` |
| 3 | Compare it with the order the first live project makes by hand | the rows of both |
| 4 | Draft the change to the scope document | the text, for the owner |

## 3. Implement

**Decisions & assumptions**
- **A flag and no setting**: `list --sort <field>`. A new key would break every existing config ([T-106](T-106-say-that-the-shipped-config-cannot-gain-a-key.md)), and a flag already
  says which field is the date. The person who acts needs no rule of its own, because `--without waiting_on` leaves out
  what waits for somebody else ([T-267](T-267-let-list-select-the-tasks-that-carry-nothing-in-a-field.md)).
- Smallest first, and tasks without a value last. The existing order breaks ties.
- A task with no date takes the earliest date among the open tasks it holds up, shown with a `*`. A finished task lends
  nothing, or its past date would put its blocker first for ever.
- A blocked task is placed by its date and is still marked `blocked`.
- A task with a value of its own keeps it, even if it holds up something earlier. The first version moved such a task too,
  with nothing on the line to say why. Found on this backlog while closing, fixed before the commit, and held by a test.
- Nothing compares a date with today, so non-goal 10 is not touched.

**Checked by using it**
- On the first live project, 42 open tasks and 32 with a date: the dates come in order, in 4,901 bytes where the
  `--json` that project sorts by hand has 26,357. No blocker there lacks a date, so the `*` is shown by a test.
- Without the flag, the output is the same byte for byte as before the change, on this backlog and on two live projects.

**Change to `docs/SCOPE.md`, non-goal 11, agreed by the owner on 2026-12-28.** It follows *The carve-out is exactly that*, and
nothing else in the document changed:

> **Amended 2026-12-28 by the maintainer**: the listing may also be put in the order of one field the caller names, with
> `list --sort <field>`. A project with due dates sorted the `--json` form by hand in 132 of 134 calls, which is the token
> cost this carve-out exists to avoid. It stays one field, smallest first. A second key, a direction, an order kept in
> the config, and any comparison with today are still out.

**Outputs produced**
- `plugin/skills/taskmd/taskmd/cli.py`, `taskmd/defaults/config.md`, `README.md`, `tests/test_list.py`,
  `docs/SCOPE.md`

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| One call gives the order the first live project sorts by hand | met | `list --open --sort due`, and with `--without waiting_on` only what it can act on |
| A project that sets nothing sees today's order, byte for byte | met | Three projects compared |
| A blocker without a date is placed by what it holds up | met | A test, with the borrowed date marked |
| The non-goal is amended, or the design fits inside it | met | Amended in the words of section 3, which the owner agreed to |

**Adopter-visible?** yes — a new flag.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) step 11. The owner agreed to the recommendation on 2026-12-28; the criteria above are drafted and not yet agreed. No phase has been requested. |
| 2026-12-28 | no change | **Approved for its whole lifecycle, specify through review, by the owner on 2026-12-28**: *Let's implement as many tasks we can before publishing taskmd*. It covers every task open on that day and none raised later. The criteria above were agreed by the same words. Nothing is pushed under it. |
| 2026-12-28 | → review | Built and committed locally. It stays open until the owner agrees to the scope change or refuses it. On a refusal the flag is taken out again. |
| 2026-12-28 | review → done | **The owner agreed**: *I add the text to the scope, close the due-date task and commit locally, no push.* The last criterion is met. |
