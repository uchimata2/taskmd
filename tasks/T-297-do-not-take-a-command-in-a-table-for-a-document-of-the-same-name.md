---
id: T-297
title: Do not take a command in a table for a document of the same name
type: fix
status: done
phase: review
parent: null
blocked_by: []
related: [T-295]
work_package: M7
owner: the project owner
business_value: low
effort: xs
created: 2026-12-29
updated: 2026-12-29
adopter_visible: yes
deliverables:
  - plugin/skills/taskmd/taskmd/cli.py
  - docs/MESSAGES.md
---

# T-297 — Do not take a command in a table for a document of the same name

## 1. Specify

**Outcome**
`SECTION REF` names a document only where the text names it, and not where a command or a word in code has the same name as a file.

**Why this one**
A project with a file `docs/CHECK.md` and this row in a task got `SECTION REF  docs/CHECK.md has no section 3; 1 reference(s) name it`:

```markdown
| Run `index` and `check` | §3 |
```

Two things come together. The word `check` in code counts as the file `CHECK.md`, without its ending and in other letters. And the mark
stands in the next cell of the table, and still counts as right beside it. Found on 2026-12-29 with five such rows here, when
[T-295](T-295-review-and-enrich-what-taskmd-shows-on-github.md) made a page of that name. The page has another name now.

**Scope**
- In: when a word in code names a document, and whether a cell of a table ends what stands beside a mark
- Out: guessing. What cannot be told apart is counted, as today

**Acceptance criteria**
- [x] The row above gives no line, in a project that has the file
- [x] `CHECK.md` §3, written with its ending, still gives one
- [x] On this repository and on the owner's other projects, no line is lost that was right

**Open questions**
- none

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Count how the marks of real projects name their documents | the forms that are right, and those that are not |
| 2 | Tests for both halves, seen to fail | `tests/test_cli.py` |
| 3 | The rule | `cli.py`, and its sentence in `docs/MESSAGES.md` |
| 4 | Compare 1.0.0 with the new version on every project on this machine | the lines that changed |

## 3. Implement

**How documents are named**, counted in this repository and in the deck-building sibling, 3,034 marks that name one:

| Written as | Marks | Names a document |
| :--- | ---: | :--- |
| a link, a path, or a file name with its ending | 2,141 | all |
| in capitals without the ending, or as an id | 892 | all |
| in code, in small letters and without the ending | 1 | **none**: `harness`, a word in a list, taken for `harness.md` |
| with the border of a table cell between the name and the mark | 2, counted above as well | both |

**Decisions & assumptions**
- **Without its ending, a name counts only in capitals or as an id**, in code as well as outside it, where that was the rule already. 2026-12-29
- **The border of a cell does not end what stands beside a mark.** Both cases that were found are right, a page in one cell and its section in the next. Ending
  it there would have repaired the row of section 1 and lost those two. 2026-12-29
- **What is given up**: `handbook` in code, meant as `handbook.md`, is no longer looked at. Nobody wrote it so in any of the projects, and nothing in the text tells it
  from a command. 2026-12-29

**1.0.0 and the new version side by side**, `check --counts` on nine projects: eight print the same. In the ninth the one false line is gone, and nothing else changed.

**Outputs produced**
- `plugin/skills/taskmd/taskmd/cli.py`, `docs/MESSAGES.md`, and two tests with 18 cases

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| The row above gives no line, in a project that has the file | met | A test, which failed before the change |
| `CHECK.md` §3, written with its ending, still gives one | met | A test, with 13 other ways to name a document |
| On this repository and on the owner's other projects, no line is lost that was right | met | One line is lost, and it was wrong |

**Adopter-visible?** yes: `check` leaves out a line that was false.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-29 | → proposed | Found while T-295 wrote a page about `check`. It is advice and does not change the exit code, so the value is low. No phase has been requested. |
| 2026-12-29 | proposed → done | **The owner asked for it**: *Fix what's wrong and let me know only when you need me. I want a clean and complete version released.* All four phases in one session. It is released by [T-298](T-298-release-1-0-1.md). |
