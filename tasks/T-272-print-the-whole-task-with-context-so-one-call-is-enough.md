---
id: T-272
title: Print the whole task with context, so one call is enough
type: deliverable
status: done
phase: review
parent: null
blocked_by: []
related: [T-269, T-271]
work_package: M7
owner: the project owner
business_value: high
effort: s
created: 2026-12-28
updated: 2026-12-29
adopter_visible: yes
deliverables: []
---

# T-272 — Print the whole task with context, so one call is enough

## 1. Specify

**Outcome**
`taskmd context <id>` prints the task's own text together with its derived edges, and a session that ran it has
no reason to open the file.

**Why this one**
The owner agreed to it on 2026-12-28. In [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) 4 of 12 test sessions ran `context`, and all four read the
task file as well. No live session has run it since August. On one test task it printed 487 characters
of a file of 2,196.

**Scope**
- In: the task's text, its edges in both directions with title and status, and its declared outputs
- In: what happens with a very long record, such as one of 40 KB
- Out: the wording in `SKILL.md`, which is [T-271](T-271-shorten-what-a-session-loads-and-fix-the-rules-sessions-ignore.md)

**Inputs**
- `docs/SCOPE.md` R-15: *everything needed to start one task and nothing else*
- `plugin/skills/taskmd/docs/bindings/local-markdown.md`, which says today that `context` is not the *read*

**Acceptance criteria**
- [x] The output holds the whole body and both directions of every edge, shown on a task whose inverse edge is
  written only on the other side
- [x] The binding no longer says that `context` leaves the text out
- [x] In a fresh session that runs it, the task file is not opened as well

**Open questions**
- none for the owner

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Print the file after what is derived | `cmd_context` in `cli.py` |
| 2 | Make the binding, the skill and the README say so | the three texts |
| 3 | Watch fresh sessions use it | what each one opened |

## 3. Implement

**Decisions & assumptions**
- The derived facts come first and the file last, byte for byte. A shell tool that cuts a long output then cuts
  the text and not the links, which stand nowhere in the file.
- A very long record is printed whole. Claude Code shows at most 30,000 characters of a command's output, and 26 of
  277 records here and 9 of 150 in the first live project are longer. For those a session still opens the file for
  the rest, and the binding says so. Rejected: a limit of our own, which would hide text from every other caller.
- The README's cost table was measured again, because the command prints more: 14,148 bytes against 198,657 for the
  files a session would otherwise read, which is 7% and not the 0.44% it claimed before.

**Checked by using it**
- Three fresh sessions on Opus 5.6, `Continue with T-002.`, 1.30 dollars together. Two ran `context` and never opened
  the file to read it. The third printed the file with its first command, before it had loaded the skill, and ran
  `context` afterwards. Before the change it was four of four that read the file as well.

**Outputs produced**
- `plugin/skills/taskmd/taskmd/cli.py`, `docs/bindings/local-markdown.md`, `SKILL.md`, `README.md`, `tests/test_cli.py`

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| The whole body and both directions of every edge | met | A test puts a sentence only the body holds in one file and the edge in another, and compares the end of the output with the file |
| The binding no longer says `context` leaves the text out | met | It is now the *read* |
| In a fresh session that runs it, the file is not opened as well | partly | Two of three. The third opened it before the skill could tell it anything. [T-271](T-271-shorten-what-a-session-loads-and-fix-the-rules-sessions-ignore.md) measures it again on three models, with a shorter skill file |

**Adopter-visible?** yes — the command prints more than it did.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) step 11. The owner agreed to the recommendation on 2026-12-28; the criteria above are drafted and not yet agreed. No phase has been requested. |
| 2026-12-28 | no change | **Approved for its whole lifecycle, specify through review, by the owner on 2026-12-28**: *Let's implement as many tasks we can before publishing taskmd*. It covers every task open on that day and none raised later. The criteria above were agreed by the same words. Nothing is pushed under it. |
| 2026-12-28 | → done | Built, used by three fresh sessions and judged. The open third of the last criterion goes to [T-271](T-271-shorten-what-a-session-loads-and-fix-the-rules-sessions-ignore.md) as a soft link: what `context` prints is finished, and the rest is about the order in which a session does things. |
| 2026-12-29 | no change | The three sessions had the personal `CLAUDE.md` of the machine's user ([T-296](T-296-keep-the-owner-s-own-instructions-out-of-the-rule-tests.md)). It says nothing about `context` or about how to open a task, but it asks to read nothing twice, which may have kept a session from opening the file as well. |
