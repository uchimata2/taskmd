---
id: T-286
title: Correct the small findings of the audit before 1.0.0
type: fix
status: proposed
phase: specify
parent: T-244
blocked_by: []
related: []
work_package: M7
owner: the project owner
business_value: medium
effort: m
created: 2026-12-28
updated: 2026-12-28
deliverables: []
---

# T-286 — Correct the small findings of the audit before 1.0.0

## 1. Specify

**Outcome**
Each Low finding of the audit is corrected, or accepted in the register with a reason and a date.

**Why this one**
Findings TM-16, TM-17, TM-18, TM-19, TM-20, TM-21, TM-22, TM-23, TM-24, TM-25, TM-26, TM-27, TM-28, TM-29, TM-30, TM-31, TM-32, TM-33, TM-34, TM-35, TM-36, TM-37, TM-38, TM-39, TM-40, TM-41, TM-42, TM-43, TM-44, TM-45, TM-46 in [the register](../docs/audits/2026-12-28-before-1-0-0.md). One task for all of them, because a record for each would cost more than the corrections.

**What changed after the register was written.** Tried again on 2026-12-28, after [T-281](T-281-make-the-documented-windows-commands-work-under-the-default-script-policy.md) to [T-285](T-285-correct-six-sentences-that-send-a-session-the-wrong-way.md) and [T-287](T-287-shorten-the-pre-release-audit-and-apply-what-its-first-run-taught.md):
- TM-45 is corrected. The pointer went when [T-287](T-287-shorten-the-pre-release-audit-and-apply-what-its-first-run-taught.md) shortened that document. The register still has to say so.
- TM-43 is not as described. `list --open --closed` does print: the flag that comes last wins, and nothing says so.
- TM-19 happens more often. The last column now also comes when a task has an open child ([T-284](T-284-do-not-offer-a-task-that-only-waits-for-its-child-as-the-next-one.md)).
- TM-22 is half done. The refusal now says what to add to the settings. The settings still state that condition for filters only.
- TM-17: without `schema.py` the copy stops with a Python traceback. Without `classes.py`, `version.py`, `__init__.py` or the launcher
  that was not used, `check` says OK.
- Two fresh readers met TM-17, TM-19, TM-26, TM-27, TM-31, TM-34, TM-36, TM-37, TM-39, TM-41 and TM-46 again, without knowing the
  register ([T-285](T-285-correct-six-sentences-that-send-a-session-the-wrong-way.md) section 3).
- [T-289](T-289-judge-the-small-faults-that-two-fresh-readers-reported-in-the-shipped-texts.md) has 19 more reports on the same files. One pass over each file can serve both.

**Scope**
- In: each finding listed above. Most are one sentence; TM-42, TM-43 and TM-44 are behaviour
- In: the two that quote numbers, which should be measured again or cut
- Out: anything found on the way, which is a new finding

**Acceptance criteria**
- [ ] The register says for each one: corrected, with the commit, or accepted, with the reason
- [ ] Texts that a session loads are changed before the paid test of T-285, or not until the next one

**Open questions**
- none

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
| 2026-12-28 | → proposed | Raised by the audit, [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md). The remedy named here is a guess until somebody tries it. Not started: no phase has been requested. |
| 2026-12-28 | no change | **The owner allowed this task to run through all four phases without a stop**, together with the other fixes of the audit. What that covers, and what it does not, is in [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md) section 3. |
| 2026-12-28 | no change | Section 1 says what the other fixes changed for these findings. The owner named this task and [T-289](T-289-judge-the-small-faults-that-two-fresh-readers-reported-in-the-shipped-texts.md) as the subject of the next session's handoff. |
