---
id: T-291
title: Correct three faults in the texts for GitHub and for setting a project up
type: fix
status: proposed
phase: specify
parent: null
blocked_by: []
related: [T-289]
work_package: M7
owner: the project owner
business_value: low
effort: xs
created: 2026-12-28
updated: 2026-12-28
deliverables: []
---

# T-291 — Correct three faults in the texts for GitHub and for setting a project up

## 1. Specify

**Outcome**
Each of the three passages says what is so, and somebody can follow it.

**Why this one**
The reader of [T-289](T-289-judge-the-small-faults-that-two-fresh-readers-reported-in-the-shipped-texts.md) reported them on 2026-12-28. They were in none of its 19 lines, so they are not corrected there. Each was
checked before it was written here.

| # | Where | What is wrong | Shown by |
| :-- | :--- | :--- | :--- |
| 1 | `github-issues.md`, *What this does not cover* | *Declared output that is gone: still local. Run it there.* On a project whose tasks moved, that check does not run | `run_checks` calls it only where the task files can be read, and `check` prints *no task file was read* |
| 2 | `github-issues.md`, *Mapping* | The property block is named throughout, and neither its form nor that of its `Related` line is ever shown | the eight code blocks of that document |
| 3 | `adopt.md` | Step 1 makes the task folder and step 3 reads the assumptions. If one is false, a folder is left that makes the project look set up | the order of the two steps |

**Scope**
- In: the three passages
- Out: a second reader. These are three facts, and a run or a look settles each

**Acceptance criteria**
- [ ] The row for declared outputs says what happens on a moved project, and a run shows it
- [ ] The document shows one property block, with a `Related` line, that agrees with what its procedures read
- [ ] In `adopt.md` nothing is created before the assumptions are answered

**Open questions**
- Does the release wait for this? The owner decides. The proposal is no: each is small, and two concern only projects on GitHub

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
| 2026-12-28 | → proposed | Raised by [T-289](T-289-judge-the-small-faults-that-two-fresh-readers-reported-in-the-shipped-texts.md) from what its reader reported. No phase has been requested. |
