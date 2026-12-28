---
id: T-279
title: Let the release rule see a task whose record and files changed in different commits
type: fix
status: proposed
phase: specify
parent: null
blocked_by: []
related: [T-278, T-243]
work_package: M7
owner: the project owner
business_value: medium
effort: s
created: 2026-12-28
updated: 2026-12-28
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
- [ ] For the range from `v0.6.1` to 0.7.0 it lists T-271
- [ ] For the range that [T-243](T-243-key-the-release-note-rule-on-what-the-release-ships-not-on-a-milestone-label.md) measured it still lists everything it did
- [ ] A case it still cannot see is named in the section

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
| 2026-12-28 | → proposed | Raised while preparing the release 0.7.0. Not started: no phase has been requested. |
