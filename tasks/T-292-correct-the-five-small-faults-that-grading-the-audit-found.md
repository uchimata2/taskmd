---
id: T-292
title: Correct the five small faults that grading the audit found
type: fix
status: proposed
phase: specify
parent: T-244
blocked_by: []
related: [T-280, T-286, T-287]
work_package: M7
owner: the project owner
business_value: low
effort: s
created: 2026-12-28
updated: 2026-12-28
deliverables: []
---

# T-292 — Correct the five small faults that grading the audit found

## 1. Specify

**Outcome**
Each of the five findings is corrected, or accepted in the register with a reason and a date.

**Why this one**
Findings TM-47, TM-48, TM-49, TM-50 and TM-51 in [the register](../docs/audits/2026-12-28-before-1-0-0.md), each with its proof. Cycle 10 of
[T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md) found them. The owner decided on 2026-12-28 that every finding is corrected before the release, so this task holds
T-244 open, and through it the release in [T-246](T-246-cut-1-0-0-once-the-audit-s-findings-are-applied.md).

**What to do about each is a guess until somebody tries it**

| Finding | A guess |
| :-- | :--- |
| TM-47 | one more clause in the sixth assumption of `local-markdown.md`: a note is not named like a task |
| TM-48 | one more clause in *After any write* of the same document |
| TM-49 | give the figure its date and its commit, or cut it. The two in the table above it have no date either |
| TM-50 | write `<` as `&lt;` where a title holds one of the markers, or accept it: nobody has met such a title |
| TM-51 | a message that says what is known, that the id is not one of this project's, and names both repairs |

**Scope**
- In: the five findings
- In: one sentence in [`pre-release-audit.md`](../plugin/skills/taskmd/docs/method/pre-release-audit.md) §5. It says that in another project *every error of an audit was in a remedy and none in a
  finding*. This run had three findings that were wrong or half of it, so a finding is run again before it is repaired
- Out: the figures of the first run in that document. They are of cycles 1 to 9, and the register says so

**Inputs**
- the section *The grading* of [the register](../docs/audits/2026-12-28-before-1-0-0.md)

**Acceptance criteria**
- [ ] The register says for each of the five: corrected, with the commit, or accepted, with the reason
- [ ] The proof of each corrected finding is run again and shows the new behaviour or the new text
- [ ] A changed message or behaviour has a test that fails on the version before it
- [ ] The record says that `local-markdown.md`, which sessions load, changed after the paid rule tests of [T-285](T-285-correct-six-sentences-that-send-a-session-the-wrong-way.md), and by how much

**Open questions**
- none

## 2. Plan

Not started.

## 3. Implement

Not started.

## 4. Review

Not started.

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by cycle 10 of [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md). No phase has been asked for. The owner's leave of that day to run the fixes through all four phases names T-280 to T-287, and not this one |
