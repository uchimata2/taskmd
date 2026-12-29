---
id: T-297
title: Do not take a command in a table for a document of the same name
type: fix
status: proposed
phase: specify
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
deliverables: []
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
- [ ] The row above gives no line, in a project that has the file
- [ ] `CHECK.md` §3, written with its ending, still gives one
- [ ] On this repository and on the owner's other projects, no line is lost that was right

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
| 2026-12-29 | → proposed | Found while T-295 wrote a page about `check`. It is advice and does not change the exit code, so the value is low. No phase has been requested. |
