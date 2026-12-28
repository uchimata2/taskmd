---
id: T-268
title: Decide the six suggestions from a non-software adopter
type: decision
status: done
phase: review
parent: null
blocked_by: []
related: [T-261, T-266, T-267, T-022, T-087, T-230, T-026]
work_package: M7
owner: the project owner
business_value: medium
effort: s
created: 2026-12-22
updated: 2026-12-28
adopter_visible: no
deliverables: []
---

# T-268 — Decide the six suggestions from a non-software adopter

## 1. Specify

**Outcome**
Each of six outside suggestions has the owner's decision and its reason, here or in the task that
carries it.

**Where they came from**
A report received on 2026-12-21, written against 0.6.1 from two non-software projects: one of 11
tasks, and one of 147 with 43 open, run around outside parties and deadlines. **The report is not
kept**, on the owner's instruction, so this record holds what is worth keeping from it.

**Acceptance criteria**
- [x] Each suggestion carries a decision and a reason
- [x] The claims a decision rests on were run, not read
- [x] Each accepted one names its task

## 2. Plan

Run the report's claims against the current code, put a recommendation on each to the owner, and record
the answers.

## 3. Implement

**The owner agreed to all six on 2026-12-22.**

| # | Suggestion | Decision | Home |
| :-- | :--- | :--- | :--- |
| 1 | `list --sort <field>` | held | below |
| 2 | `list --without <field>` | accepted | [T-267](T-267-let-list-select-the-tasks-that-carry-nothing-in-a-field.md) |
| 3 | A short procedure for one-off tasks | held | below |
| 4 | `taskmd new` | decide with finding `003` | [T-261](T-261-triage-the-claimai-adopter-report.md) |
| 5 | A *not before* date | rejected | below |
| 6 | Unescaped accents in `--json` | rejected | below |

Testing 2 also exposed a defect the report did not name, fixed in
[T-266](T-266-refuse-a-flag-where-a-list-filter-expects-its-value.md).

**1, held: a cheaper route exists.** The need is real, because `list` never looks at a deadline. The
case for a flag was that sorting outside it means `--json`, five times the output. It does not: a
project that adds `due` to `index_columns` gets the date in the line form, and sorting those lines by
that column gives the order. Run on 2026-12-22. Sorting is also what T-022 and T-087 left out under
non-goal 11.
*Reopen when* a project working that way still picks the wrong task. The flag must then print the field
it sorts on, which the line form omits unless `index_columns` names it, and place a blocked task by its
date: a blocker with no date of its own would otherwise be the last thing anyone sees.

**3, held: the problem is right and the remedy copies.** A session reads 38,591 bytes before its first
task, and the counts were confirmed. That is paid per session and not per task, and one request may
already cover all four phases. A page that stands alone would restate `METHOD.md` and the binding, and
the copies would drift. The larger saving is the binding itself, 17,967 of those bytes, where every
task gains.
[T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) takes it from
there. T-026's N-5 dropped the same idea for want of cost evidence; the evidence now exists, and points
at the reading rather than at the phases.

**5, rejected.** Non-goal 10 excludes scheduling, and the output would depend on the day it is run.
`waiting_on` with T-267 covers the need. The cost is that a hidden task can be forgotten, so the
unfiltered list still has to be read now and then.

**6, rejected, on the report's own measurement**, which was not rerun here. Unescaped output came back
damaged on a code page 437 console, while the escaped form survives any code page. The saving was 8%.

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| Each suggestion carries a decision and a reason | met | Six rows; 2 and 4 carry their reasons in their own tasks |
| The claims a decision rests on were run, not read | met | All but 6, which says so |
| Each accepted one names its task | met | T-267, with T-261 for the one still to decide |

**Adopter-visible?** no — a decision changes nothing an install does.

**Child fix tasks raised**
- T-266, closed, and T-267

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-22 | → done | Raised, answered and closed in one session. The owner asked for an opinion on each before anything was built, and agreed to every recommendation. |
| 2026-12-28 | no change | Two held suggestions moved, on the owner's agreement of 2026-12-28. Number 1, ordering, is reopened as [T-274](T-274-let-list-order-tasks-by-due-date-and-by-who-acts.md). Number 3, the reading before a first task, is taken by [T-271](T-271-shorten-what-a-session-loads-and-fix-the-rules-sessions-ignore.md) |
