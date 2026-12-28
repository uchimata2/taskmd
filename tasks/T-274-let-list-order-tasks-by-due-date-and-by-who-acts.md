---
id: T-274
title: Let list order tasks by due date and by who acts
type: deliverable
status: proposed
phase: specify
parent: null
blocked_by: []
related: [T-269, T-268, T-267, T-230]
work_package: M7
owner: the project owner
business_value: high
effort: m
created: 2026-12-28
updated: 2026-12-28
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
- [ ] On a project with `due` and `waiting_on`, one call gives the order the first live project sorts by hand
- [ ] A project that sets nothing sees the order it sees today, byte for byte
- [ ] A blocker without a date is placed by the date of what it holds up, shown on a case
- [ ] The non-goal that forbids this is amended, or the design is shown to fit inside it

**Open questions**
- none yet. The amendment goes to the owner with a proposed text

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
