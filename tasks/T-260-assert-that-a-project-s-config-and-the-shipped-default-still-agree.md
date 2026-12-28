---
id: T-260
title: Keep only the settings in this project's config, so its text cannot drift
type: fix
status: done
phase: review
parent: null
blocked_by: []
related: [T-247, T-106, T-267, T-269, T-271]
work_package: M7
owner: the project owner
business_value: medium
effort: s
created: 2026-08-23
updated: 2026-12-28
adopter_visible: no
deliverables: []
---

# T-260 — Keep only the settings in this project's config, so its text cannot drift

## 1. Specify

**Outcome**
This project's `.taskmd/config.md` holds the settings and tables the tool reads, and a pointer to the shipped
file for what they mean. There is no second copy of the explanation, so nothing can come apart.

**Why this one**
Replaced on 2026-12-28, agreed by the owner on 2026-12-28, on the list of [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) step 8. Until then this task was *Assert that this project's config and the shipped default still agree*: a check that fails when this
project's config and the shipped default differ. Run on 2026-12-28, the two differ in one line, on purpose, and
about 24 KB of explanation is identical. The live projects already keep only the settings, in about 2 KB, and have
nothing to compare.

**Scope**
- In: `.taskmd/config.md` of this repository
- Out: the shipped file, whose text [T-271](T-271-shorten-what-a-session-loads-and-fix-the-rules-sessions-ignore.md) shortens
- Out: a check that compares the two files. `CONFIG DRIFT` already reports a table row that lacks a shipped value

**Inputs**
- `.taskmd/config.md` and `plugin/skills/taskmd/taskmd/defaults/config.md`

**Acceptance criteria**
- [x] The file holds settings, tables and one pointer
- [x] `list`, `check`, `context` and `index` print the same before and after
- [x] A shipped table value left out here is still reported, shown by leaving one out
- [x] The suite passes, and any test that read the removed text is named

**Open questions**
- none for the owner

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Keep the outputs of every command | five texts, before |
| 2 | Cut the file to its settings and tables | `.taskmd/config.md` |
| 3 | Compare, and leave a shipped value out once | five texts, after, and the drift line |

## 3. Implement

**Decisions & assumptions**
- Two tables stay, `Edges` and `Vocabularies`, because the tool reads them. The third table explains the kinds of
  edge, and nothing reads it.
- [T-258](T-258-report-a-declared-output-a-clone-never-receives-as-excluded-not-missing.md), closed, links this file for a paragraph that now stands only in the shipped one. Left as it is: the record says
  what was true when it was written.

**Checked by using it**
- 1,102 bytes instead of 27,498. `list`, `list --json`, `check`, `context` and the generated index are identical
  before and after.
- With `audit` left out of the `type` row, `check` names each task that uses it.

**Outputs produced**
- `.taskmd/config.md`

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| The file holds settings, tables and one pointer | met | 36 lines |
| The commands print the same before and after | met | Five comparisons, all equal |
| A shipped value left out is still reported | met | Here as `VOCABULARY`, because tasks use the value. `CONFIG DRIFT` covers a value nobody uses, and its own tests pass |
| The suite passes, and a test that read the removed text is named | met | It passes, and no test read it |

**Adopter-visible?** no — this repository's own file.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-22 | no change | **Approved for its whole lifecycle, specify through review, by the owner**, first on 2026-09-03 (*work on all 261, 260, 254, 253, 240 in one batch*) and confirmed on 2026-12-22. It covers this outcome as written on that day, and no task this one raises. [T-267](T-267-let-list-select-the-tasks-that-carry-nothing-in-a-field.md) will edit both files. |
| 2026-08-23 | → proposed | **Raised while closing [T-247](T-247-decide-whether-taskmd-validates-a-finding-field-against-a-register.md)**, which required the same paragraph in both files. Raised rather than fixed there: T-247's outcome is a decision about a `finding:` field, and a check over two config files is not part of it. The measurement is in that record's §3. |
| 2026-12-28 | no change | **Replaced, agreed by the owner on 2026-12-28, on the list of [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) step 8.** The approval in the row above covered the old outcome, a check, and does not cover this one: no phase is approved |
| 2026-12-28 | no change | **Approved for its whole lifecycle, specify through review, by the owner on 2026-12-28**: *Let's implement as many tasks we can before publishing taskmd*. It covers every task open on that day and none raised later. The criteria above were agreed by the same words. Nothing is pushed under it. |
| 2026-12-28 | → done | Cut, compared and judged. |
