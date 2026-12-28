---
id: T-279
title: Let the release rule see a task whose record and files changed in different commits
type: fix
status: done
phase: review
parent: null
blocked_by: []
related: [T-278, T-243]
work_package: M7
owner: the project owner
business_value: medium
effort: s
created: 2026-12-28
updated: 2026-12-28
adopter_visible: no
deliverables: []
---

# T-279 — Let the release rule see a task whose record and files changed in different commits

## 1. Specify

**Outcome**
The command in `docs/PUBLISHING.md` section 7 lists every closed task whose files a release ships, also when no single
commit changed both the record and the files.

**Why this one**
Found while preparing 0.7.0. The command did not list [T-271](T-271-shorten-what-a-session-loads-and-fix-the-rules-sessions-ignore.md), the largest change of that release. Its texts were committed on
a branch and its record on `master`, so no commit held both. The release note covers it because somebody remembered, and
the rule exists so that nobody has to.

**Scope**
- In: the command and the sentence that says when a task ships
- Out: the release note of 0.7.0, which was checked by hand

**Inputs**
- `docs/PUBLISHING.md` section 7, and [T-243](T-243-key-the-release-note-rule-on-what-the-release-ships-not-on-a-milestone-label.md), which chose the present rule

**Acceptance criteria**
- [x] For the range from `v0.6.1` to 0.7.0 it lists T-271
- [x] For the range that [T-243](T-243-key-the-release-note-rule-on-what-the-release-ships-not-on-a-milestone-label.md) measured it still lists everything it did
- [x] A case it still cannot see is named in the section

**Open questions**
- none

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Write the case as a test, and see the present rule fail it | a test in `tests/test_publishing.py` |
| 2 | Add the tasks that were closed inside the range | the command in `docs/PUBLISHING.md` section 7 |
| 3 | Compare both rules on two real releases, by task | what was added and what was lost |

## 3. Implement

**Decisions & assumptions**
- A task is listed when a commit joins its record to a shipped file, as before, **or when it was closed inside the range**:
  closed at the end of it and not at the start.
- This is not the rule that [T-243](T-243-key-the-release-note-rule-on-what-the-release-ships-not-on-a-milestone-label.md) rejected, *every closed task whose record changed in the range*. That one brought in 81
  old records that a sweep had only touched. A test holds the difference.
- It lists some tasks that ship nothing. They say `no`, and a list that is too long loses nothing.
- The loop that started six programs for each record is one pass now, because the tests of this rule took 165 seconds on
  Windows. The output is the same on both releases.

**Checked by using it**

| Range | Old rule | New rule | Lost | Added |
| :--- | ---: | ---: | ---: | :--- |
| `v0.5.0..v0.6.0` | 156 | 164 | 0 | T-129, unmarked, and seven that say `no` |
| `v0.6.1` to 0.7.0 | 14 | 20 | 0 | `yes` T-271, and five that say `no` |

- The new test fails on the old rule: `'yes T-271' not found`.
- On the second range nothing is unmarked, and each of the eight that say `yes` is in the note of [T-278](T-278-release-0-7-0.md).

**Outputs produced**
- `docs/PUBLISHING.md` section 7, `tests/test_publishing.py`

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| For the range from `v0.6.1` to 0.7.0 it lists T-271 | met | `yes T-271` |
| For the range that T-243 measured it still lists everything it did | met | Nothing lost, compared by task |
| A case it still cannot see is named in the section | met | A file that changes after its task was closed and released |

**Adopter-visible?** no — a rule of this repository.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised while preparing the release 0.7.0. Not started: no phase has been requested. |
| 2026-12-28 | proposed → done | **Approved by the owner**: *Fix T-279 and then release.* |
