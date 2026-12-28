---
id: T-293
title: Find the index by its own markers, and say exactly which notes are reported
type: fix
status: proposed
phase: specify
parent: T-244
blocked_by: []
related: [T-292, T-121]
work_package: M7
owner: the project owner
business_value: high
effort: s
created: 2026-12-28
updated: 2026-12-28
deliverables: []
---

# T-293 — Find the index by its own markers, and say exactly which notes are reported

## 1. Specify

**Outcome**
`index` never deletes or duplicates what somebody wrote around the index, and the sixth assumption of `local-markdown.md` is true of every note.

**Why this one**
Findings TM-52, High, and TM-53, Low, in [the register](../docs/audits/2026-12-28-before-1-0-0.md), each with its proof. The review of
[T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md) found them. The owner decided on 2026-12-28 that every finding is corrected before the release, so this task holds
T-244 open, and through it the release in [T-246](T-246-cut-1-0-0-once-the-audit-s-findings-are-applied.md).

**One task for two remedies**, because both are small and one session does both.

**What to do about each is a guess until somebody tries it**

| Finding | A guess |
| :-- | :--- |
| TM-52 | a marker counts where it stands alone on its line, and only a file without such a pair is read as today. So a project whose marker shares a line keeps working, which is why [T-292](T-292-correct-the-five-small-faults-that-grading-the-audit-found.md) refused the plain form of this rule. Taking the last pair and not the first is no remedy: a marker quoted *below* the index does no harm today, and then it would |
| TM-53 | name the encoding beside the other notes that are reported, and say that a note with a fitting id is silent only if it has a status too |

**Scope**
- In: the two findings. Three places in `cli.py` look for the markers: `cmd_index`, `check_stale_index` and `check_duplicate_index`
- Out: the texts of the other assumptions

**Acceptance criteria**
- [ ] With the begin marker, the end marker or both quoted above the index, and below it, `index` keeps every word outside the index, writes one index, and changes nothing at the second run
- [ ] A file whose own marker shares a line with other text gives the same result as before
- [ ] Each of the two has a test that fails on the version before it, where the program changed
- [ ] Each kind of note that the sixth assumption names, and one it does not, was run and does what the sentence says
- [ ] The record says by how much `local-markdown.md`, which sessions load, changed after the paid rule tests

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

**Child fix tasks raised**
- none yet

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by the review of [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md). No phase has been asked for, and the owner's leave to run the fixes through all four phases names T-280 to T-287 only |
