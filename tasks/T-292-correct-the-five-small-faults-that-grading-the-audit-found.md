---
id: T-292
title: Correct the five small faults that grading the audit found
type: fix
status: in_progress
phase: implement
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

**All four phases were asked for at once**, by the owner on 2026-12-28: *All four phases. I fix all five faults, test and push to next; no
T-244 review or release*. So that request agrees to the criteria below, and the review of T-244, `master`, a tag and the release are not covered.

**What to do about each is a guess until somebody tries it.** What was done instead is in section 3.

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

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Run the three figures of the README again at the commit that wrote them. If one is not reproduced there, all are cut | the numbers in section 3 |
| 2 | Write the tests for TM-50 and TM-51 and see them fail | `tests/test_cli.py` |
| 3 | Correct the program | `cli.py` |
| 4 | Correct the texts: TM-47, TM-48, TM-49, and the sentence in `pre-release-audit.md` | `local-markdown.md`, `README.md`, `pre-release-audit.md` |
| 5 | Run the proof of each finding again, on the version before and on this one, and compare both on this backlog | the evidence in section 3 |
| 6 | Write the outcomes into the register | the register, *What became of the small findings* |

**The form of each**
- **TM-50 is corrected where the index is written, and only for taskmd's own markers.** Rejected: finding the end marker only where it stands
  alone on its line. A project whose marker shares a line with other text works today, and would get a second index. Rejected: every `<!--`
  in a title, because inside backticks a reader would then see the replacement.
- **TM-51 is one message for both cases, with both repairs.** Rejected: guessing from the file whether it is a note, because a template with a
  title looks the same.
- **No fresh reader.** The three sentences are facts, and a run settles each.

## 3. Implement

Not started.

## 4. Review

Not started.

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by cycle 10 of [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md). No phase has been asked for. The owner's leave of that day to run the fixes through all four phases names T-280 to T-287, and not this one |
| 2026-12-28 | proposed → in_progress | The owner asked for all four phases. What that covers is in section 1. |
