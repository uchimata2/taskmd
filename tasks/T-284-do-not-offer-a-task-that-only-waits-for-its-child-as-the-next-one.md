---
id: T-284
title: Do not offer a task that only waits for its child as the next one
type: decision
status: done
phase: review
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
adopter_visible: yes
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
| 1 | Name each task that would move, on every live project, under each possible rule | the result, in section 3 |
| 2 | Choose the rule, and write it down as tests that fail | a class in `tests/test_list.py` |
| 3 | Change the order and the mark | `order` and `cmd_list` in `cli.py` |
| 4 | State the rule in the settings, and where a binding repeats it | *Ordering*; *order* in `github-issues.md` |
| 5 | Compare every view of the old and the new version on the live projects | the result, in section 3 |

## 3. Implement

**Decisions & assumptions**
- **Three groups: what can be started, then tasks with an open child, then blocked ones.** Within a group the order is as it was. 2026-12-28
- Rejected: **directly behind its last open child.** It names the same task first, and puts an umbrella with one blocked child behind tasks
  that are blocked themselves. 2026-12-28
- Rejected: **only while the parent is in review.** No setting says which status or phase that is, and a new setting breaks every
  existing one. 2026-12-28
- **An umbrella with work of its own is moved back too**, because taskmd cannot see that. It stays in the list, and the mark says why. 2026-12-28
- **The mark is `child open`**, and `blocked` stays what it was, also in `--json`, where a script may read it. `--json` gains `child_open`. 2026-12-28
- **A child does not take over the value of its parent.** That is step 2 of the order, which section 1 leaves out. Here it would put a medium
  child of the critical umbrella before three tasks of high value. Nobody has asked for it. 2026-12-28

**Checked by using it**
- Every open task of the five live projects that keep task files, 70 tasks: two have an open child. Both are umbrellas, and both are the
  only ones that move.

  | Task | From place | To place | Is the move right? |
  | :--- | :---: | :---: | :--- |
  | [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md), here | 1 of 9 | 8 | yes: what is left is cycle 10, which grades the remedies of its children |
  | the umbrella of another project | 7 of 42 | 37 | yes: it has 23 open children, and its own plan is empty |

- `list --open --limit 1` gave T-244 here before. Now it gives [T-282](T-282-say-which-status-to-write-when-and-how-to-wait-for-a-person.md), its child.
- The new tests failed before the change. Two older tests expected the old order in projects that hold such a parent. One now expects the new
  order. The other needs a project with nothing to mark, and uses another fixture.
- Every view of the old and the new version on nine live projects: only `list` differs, and only by the two moves, the mark, and `child_open`.

**Outputs produced**
- `plugin/skills/taskmd/taskmd/cli.py` and `defaults/config.md`; `docs/bindings/github-issues.md` in the same skill
- `tests/test_list.py`

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| The rule is stated in *Ordering* of the settings, with what was rejected | met | Step 1 of the list there. It names the one rejected rule that a reader would ask for; the other is in section 3 |
| On this backlog and two live projects each task that moves is named, and each move is right | met | Five projects, two moves, both in the table of section 3. The other project's task is not named, because this repository is public |

**Adopter-visible?** yes: `list` has another order and another mark, and `--json` one more key.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by the audit, [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md). The remedy named here is a guess until somebody tries it. Not started: no phase has been requested. |
| 2026-12-28 | no change | **The owner allowed this task to run through all four phases without a stop**, together with the other fixes of the audit. What that covers, and what it does not, is in [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md) section 3. |
| 2026-12-28 | proposed → done | All four phases in one session. The owner asked for it again on 2026-12-28: *Do all S-sized tasks*. |
