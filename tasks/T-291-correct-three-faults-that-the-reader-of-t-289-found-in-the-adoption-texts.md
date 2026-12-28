---
id: T-291
title: Correct three faults in the texts for GitHub and for setting a project up
type: fix
status: done
phase: review
parent: null
blocked_by: []
related: [T-289]
work_package: M7
owner: the project owner
business_value: low
effort: xs
created: 2026-12-28
updated: 2026-12-28
adopter_visible: yes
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
- [x] The row for declared outputs says what happens on a moved project, and a run shows it
- [x] The document shows one property block, with a `Related` line, that agrees with what its procedures read
- [x] In `adopt.md` nothing is created before the assumptions are answered

**Open questions**
- ~~Does the release wait for this?~~ It is done before the paid rule tests, which come before the release. Answered by the owner on
  2026-12-28: *Fix T-291 first. Correct the three small text faults; the paid tests wait until after*

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Correct the row for declared outputs after running it: one project with its task folder, and the same one moved | `github-issues.md`, *What this does not cover* |
| 2 | Show one property block, in the form the live runs used | `github-issues.md`, *Mapping* |
| 3 | Put the choice of a binding before the folder and the settings | `adopt.md`, and the fifth assumption of `local-markdown.md` |

**The form of each**
- **The block has the form that [T-041](T-041-prove-the-github-bindings-body-rewrite-rule.md) and [T-193](T-193-make-the-standing-github-check-fail-before-trusting-it.md) wrote to live issues**: `Related: #1`, more ids after a comma, and every other field under
  its own name. A new form was refused, because issues in the old one may exist.
- **The two rules stay section 4 of `adopt.md`**, because METHOD cites it by that number. Only sections 1 to 3 change places.
- **The fifth assumption says who makes the folder**, and no longer that it exists. Read before the folder is made it would be false, and
  `adopt.md` says to stop at the first that is not true.

## 3. Implement

**Decisions & assumptions**, all of 2026-12-28
- **The third assumption of `github-issues.md` changed as well.** *Every label already exists* is false for whoever reads it before the
  setup, as the folder sentence was. Both now say who makes the thing, and when. The new order is what brought this out.
- **The row for declared outputs went next to the other two that nothing reports.** The row above its old place points at *the row
  below*, and means the checks that still run.
- **No row was added to the standing check** for a declared path that is gone. That document asks for a run on a real backlog first.

**Evidence**
- *Fault 1.* A finished task that declares a missing file: `MISSING OUTPUT T-001 declares 'out/report.md', which does not exist`, exit 1.
  The same project without its task folder and with `id_width: none`: `OK`, exit 0, and *no task file was read*.
- *Fault 2.* The block was read back out of the document and held against its own rules: the first thing in the body, one field on each
  line, nothing that is a label, native or derived, and `Related` with issue numbers only. It agrees. Broken in four ways, a `status`
  line, a local id, no `Related` line and a heading above the block, it was reported each time.
- *Fault 3.* `adopt.md` read from the top: section 1 asks for the assumptions *before you create anything*, and the folder is
  section 2. No assumption of either binding asks for something that a later step makes. The folder made and nothing else: `OK - 0 task(s)`.
- The whole suite passes: 454 tests, none skipped.

**Outputs produced**
- `github-issues.md`, `adopt.md` and the fifth assumption of `local-markdown.md`
- a comment in `tests/test_cli.py` that still quoted `adopt.md` as [T-286](T-286-correct-the-small-findings-of-the-pre-1-0-0-audit.md) had found it

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| The row for declared outputs says what happens on a moved project, and a run shows it | met | reported before the move, silent after it |
| The document shows one property block, with a `Related` line, that agrees with what its procedures read | met | by its own rules, and in the form of the live runs. It was not written to a live issue again |
| In `adopt.md` nothing is created before the assumptions are answered | met | the first thing made is the folder, in section 2 |

**Adopter-visible?** yes: setting a project up has another order, and the GitHub binding shows its property block.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by [T-289](T-289-judge-the-small-faults-that-two-fresh-readers-reported-in-the-shipped-texts.md) from what its reader reported. No phase has been requested. |
| 2026-12-28 | proposed → done | All four phases in one session, on the owner's request: *Fix T-291 first*. The paid rule tests were not run, as the same message says. |
