---
id: T-269
title: Revisit every open task, and whether each feature still earns its place
type: analysis
status: proposed
phase: specify
parent: null
blocked_by: []
related: [T-240, T-244, T-246, T-253, T-254, T-256, T-260, T-261, T-265, T-267, T-268]
work_package: M7
owner: the project owner
business_value: critical
effort: l
created: 2026-12-22
updated: 2026-12-22
adopter_visible: no
deliverables: []
---

# T-269 — Revisit every open task, and whether each feature still earns its place

## 1. Specify

**Outcome**
Every open task is current, needed and well formed, or is cancelled with a reason; and every
task-management feature taskmd ships has a verdict on whether it is still right in its present form.

**Why this one**
The owner's request, 2026-12-22, given because *a lot of things changed since I last touched this
project*:

> scan all remaining tasks, and check if they are still needed, and if all task management features are
> still relevant in its current form. Then refactor these tasks and to make them up-to-day, relevant,
> and improved.

**This goes before the other open tasks**, including the three that carry an approval: each gets its
verdict here before anyone works on it. `taskmd list --open` ranks by value and effort and knows nothing
about this.

**Scope**
- In: **what changed**, established before anything is judged against it. The project stood still from
  2026-09-13 to 2026-12-21, so the change is outside: the harness, its own task features, the models,
  and how the owner works. The last one only the owner can say
- In: every task `taskmd list --open` prints when the work starts. For each: is it still needed, are
  its facts still true when run, and is this still its best form
- In: every feature — the commands, the config keys, the four-phase method, the edges, the two
  bindings, the validator's classes, the skill and its launchers
- In: rewriting, merging, splitting or cancelling the open tasks on the strength of that
- Out: building anything. A feature that should change gets a task
- Out: starting [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md),
  the pre-release audit. Only the owner starts it. Whether its plan still fits is in scope

**What is already known, each to be checked and not trusted**
- **Reading cost.** A session reads 38,591 bytes before its first task, 17,967 of them the
  local-Markdown binding ([T-268](T-268-decide-the-six-suggestions-from-a-non-software-adopter.md),
  suggestion 3). Shortening the binding was preferred to a separate short procedure
- **T-254 and T-240 look weakest.** The first is comment wording. The second asks why one session
  ignored the skill when 22 test runs did not, and may have no answer. Both lost their approval on
  2026-12-22
- **T-261, T-260 and T-253 are approved for their whole lifecycle**, recorded in each. If this task
  changes what one of them is for, that approval does not follow it: ask again
- **T-265 waits on a catalog** that had not moved when last read, on 2026-09-13
- **Unreleased work exists** since `v0.6.1`: `git log v0.6.1.. -- plugin` lists it

**Acceptance criteria**
- [ ] What changed is written down with its source, and the owner has confirmed their part of it
- [ ] Every task open at the start has a verdict: kept, rewritten, merged, or cancelled with a reason.
  The verdicts are matched to the list by id, not by count
- [ ] Every feature has a verdict, resting on a run or on a named use and not on its own documentation
- [ ] The owner has agreed to each cancellation and each feature verdict before it is applied
- [ ] `taskmd check` exits 0 on the result

**Open questions**
- What changed on the owner's side: which projects use taskmd now, which parts they use, and which get
  in the way — the owner

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 |  |  |

## 3. Implement

**Decisions & assumptions**
- <not started>

**Outputs produced**
- <not started>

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
| 2026-12-22 | → proposed | Raised at the close of a session, for the next one to carry. **The owner's request covers the scan and the refactoring of the open tasks.** It does not cover building what the scan recommends. |
