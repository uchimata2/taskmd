---
id: T-246
title: Cut 1.0.0 once the audit's findings are applied
type: deliverable
status: proposed
phase: specify
parent: null
blocked_by: [T-244, T-289]
related: [T-231, T-243, T-241, T-265]
work_package: M7
owner: the project owner
business_value: high
effort: m
created: 2026-08-23
updated: 2026-12-29
adopter_visible: no
deliverables:
  - plugin/.claude-plugin/plugin.json
---

# T-246 — Cut 1.0.0 once the audit's findings are applied

## 1. Specify

**Outcome**
A tagged and published `1.0.0` whose manifest, tag and release note agree, cut by
[`docs/PUBLISHING.md`](../docs/PUBLISHING.md), after
[T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md)
closes and its findings have been applied.

**Why this one**
The owner said on 2026-08-23, in the same breath as asking for the audit: *"After the audit and all
findings applied I want a v1.0.0 live."* This record exists so that wish is not held only in a survey
answer inside a closed exchange.

**That is exactly why [T-231](T-231-cut-the-next-release.md) was raised**, and the reason is worth
repeating rather than pointing at: on 2026-08-22 a survey of the open backlog found no task carried
the release the owner wanted, and the two things that had gone wrong at previous releases had both
gone wrong *around* the act rather than in it. An act with no record repeats them.

**What is already known and does not need rediscovering**
- **The `0.6.0` cut was stopped by its own release-note rule**, which found 78 unjudged tasks. What it
  cost is in [T-182](T-182-write-the-next-release-note-to-the-rule-and-say-what-it-caught.md).
- **That rule was changed twice since**, by [T-243](T-243-key-the-release-note-rule-on-what-the-release-ships-not-on-a-milestone-label.md) and by [T-279](T-279-let-the-release-rule-see-a-task-whose-record-and-files-changed-in-different-commits.md). The release of 0.7.0 ran it.
- **`master` moves only together with a release** ([T-276](T-276-decide-what-an-install-between-two-releases-is-called.md)), and work waits on the branch `next`. How 0.7.0 was released, step by
  step, is in [T-278](T-278-release-0-7-0.md): the checks on `next`, an install from the branch, one push for `master` and the tag, the note, and an
  install from the marketplace.
- **The proof run of §6 prints six lines of the fixture, and §6 says five.** The fixture is right, and [T-290](T-290-run-the-whole-test-suite-side-by-side-with-one-command.md) corrects the text. If that task is
  not done by then, six is no finding.
- **The audit is finished**, on 2026-12-29, and every finding is corrected on `next`. It examined 0.7.0, so users of 0.7.0 have all of them. Five are
  High, TM-01 to TM-04 and TM-52 in [the register](../docs/audits/2026-12-28-before-1-0-0.md), and they need to read about those in the note.
- **What changed after the paid rule tests** of [T-285](T-285-correct-six-sentences-that-send-a-session-the-wrong-way.md) is in `git diff --stat ded01fb HEAD -- plugin`. The only text there that
  ordinary task work loads is `local-markdown.md`. Section 3 of [T-292](T-292-correct-the-five-small-faults-that-grading-the-audit-found.md) and of [T-293](T-293-find-the-index-by-its-own-markers-and-say-exactly-which-notes-are-reported.md) say by how
  much it changed, and why the tests were not run again.
- **A push to `master` is also a new version for Anthropic's directory**, and [T-265](T-265-verify-taskmd-reaches-the-community-catalog.md) recommends to publish there after this release.
- **A release is not the last step of a release.** Whether `1.0.0` is verified from outside is a
  decision this record has to take, not inherit.

**Scope**
- In: the version bump to `1.0.0`, `docs/PUBLISHING.md` end to end, the tag and the published release
- In: whether `0.6.0`'s beta framing is stated anywhere at `1.0.0`, given that it was never put on the
  release page
- In: what the cut was stopped for, or how *nothing* was checked
- Out: the audit and its findings. Those are
  [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md)
  and the records it raises
- Out: anything a session may do unattended. Tagging and publishing are outward-facing and the
  owner's to authorise, as they were for `0.6.0`

**Inputs**
- [`docs/PUBLISHING.md`](../docs/PUBLISHING.md) — the procedure, §5's gate, §6's check, §7's rule
- [T-231](T-231-cut-the-next-release.md) — the last cut, its plan, and the two gates' real output
- [T-182](T-182-write-the-next-release-note-to-the-rule-and-say-what-it-caught.md) — the four
  behavioural claims that were false until they were run, and why a note is read back from where it
  lands

**Acceptance criteria**
- [ ] The manifest version, the tag and the published release all name `1.0.0`
- [ ] Every finding [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md)
      raised is closed, or is consciously carried with the reason named
- [ ] §5's gate, §6's check and §7's rule were all run, and their output recorded
- [ ] Whether `1.0.0` is verified from outside is decided and recorded either way
- [ ] What the cut was stopped for is recorded, and if the answer is *nothing*, how that was checked

**Open questions**
- **Does a verification-from-outside task follow this one, as [T-241](T-241-verify-the-published-0-6-0-from-outside-and-record-what-cannot-be-reached.md) follows `0.6.0`?**
  — the project owner. The recommendation is **yes**, on the same grounds as last time. *Against:
  T-085 found half of that verification unreachable from any machine here and T-241 inherits the same
  boundary, so a third run buys less again.*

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
| 2026-08-23 | → proposed | **Raised from the owner's answer of 2026-08-23**, which asked for the audit and said `1.0.0` should follow it once the findings are applied. **Raised now rather than when the audit closes**, for the reason [T-231](T-231-cut-the-next-release.md) records: a wanted release that no task carries is invisible to every view, and that is how the last one came to have no record until somebody swept the backlog looking. **`blocked_by` names the audit**, so the tool reports this held rather than a sentence here doing it. **Grouped under `M7`**, a label raised with this record: the digit-equals-version rule already carries two named exceptions, and this is a third — `M7` ships as `1.0.0`. Chosen over stretching `M6`, which closes on membership and would then never close. |
| 2026-12-28 | no change | Kept, agreed by the owner on 2026-12-28, on the list of [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) step 8. The order before it is [T-271](T-271-shorten-what-a-session-loads-and-fix-the-rules-sessions-ignore.md), then [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md) in its smaller form, then this |
| 2026-12-28 | no change | **The owner decided**: *We fix all issues before the release.* With the wish in section 1, *after the audit and all findings applied I want a v1.0.0 live*, the next release is this one, and there is none between 0.7.0 and it. If the owner wants another number, that is theirs to say when it is cut. |
| 2026-12-28 | no change | **Also blocked by [T-289](T-289-judge-the-small-faults-that-two-fresh-readers-reported-in-the-shipped-texts.md)**, on the owner's word of 2026-12-28, asked whether the release must wait for it: *Yes, it waits*. |
| 2026-12-29 | no change | **The owner asked for a handoff**: *write the handoff for T-246, the 1.0.0 release*. That names the task and the number. It is not a request for a phase, and not the yes for `master`, the tag or the note. On the same day the owner had closed the audit with the words *no release*. |
