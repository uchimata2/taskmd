---
id: T-280
title: Report a task file that cannot be read, instead of dropping it
type: fix
status: done
phase: review
parent: T-244
blocked_by: []
related: []
work_package: M7
owner: the project owner
business_value: critical
effort: m
created: 2026-12-28
updated: 2026-12-28
deliverables: []
adopter_visible: yes
---

# T-280 — Report a task file that cannot be read, instead of dropping it

## 1. Specify

**Outcome**
No file that is meant to be a task leaves every view without a line that names it, and no single file stops the commands.

**Why this one**
Findings TM-01, TM-02, TM-03 in [the register](../docs/audits/2026-12-28-before-1-0-0.md). All three lose work from sight while `check` says OK, or stop everything without naming the file. Windows PowerShell writes two of the shapes by default. They are older than 0.7.0.

**Scope**
- In: a byte-order mark, an empty first line, no closing `---`, no `id`, a file that is not UTF-8, a missing or empty `status`
- In: which files count as *meant to be a task*. Measured on 2026-12-28 in seven projects that use taskmd, about 800 files: every
  file that is not a task is a note without front-matter, or a template whose name starts with `_`. So a file is meant as a task if
  its front-matter names an id or a title, or if it is named `<id>-*.md` and no other file has that id
- In: every document that `check` reads, because one that is not UTF-8 stops it wherever it lies, and the config
- Out: repairing a file. taskmd never writes a task file

**Acceptance criteria**
- [ ] Each shape above gives a line that names the file, from `check` and `index`, or the task is simply read, as with a byte-order mark
- [ ] One unreadable file does not stop `list` and `context` for the others
- [ ] A note without front-matter, and a template, stay quiet
- [ ] No new line appears on this backlog and two live projects, or each one is right

**Open questions**
- none

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Write each shape to disk and record what the four commands do today | failing tests in `tests/test_cli.py` |
| 2 | Read a byte-order mark and an empty first line as if they were not there | `split_front_matter` and `read` in `schema.py` |
| 3 | Record a file that is meant as a task and is not loaded, and a task without a status, beside the three kinds the loader records already | two kinds in `schema.py`, two classes of `check`: `NOT LOADED` and `NO STATUS` |
| 4 | Let no document stop a command: skip it and name it | `check` and `index` in `cli.py` |
| 5 | Try combinations of the shapes on all four commands, looking for a traceback | the result, in section 3 |
| 6 | Correct the texts that list the kinds | the two bindings, `tests/fixtures/README.md` |
| 7 | Run the old and the new version on the live projects and compare | the result, in section 3 |

## 3. Implement

**Decisions & assumptions**
- **A byte-order mark and empty lines before the first `---` are read, and not reported.** What was meant is not in doubt, and the
  owner cannot see either of them. Rejected: a line for each, which is work for a person and gains nothing. 2026-12-28
- **One class, `NOT LOADED`, for every reason a file is no task**, with the reason in the line. Rejected: a class for each reason,
  because every binding has to declare every class. 2026-12-28
- **A task without a status is still loaded, and still counts as closed.** Only the silence was wrong. Rejected: counting it as open,
  because a misspelt status counts as closed too and is reported. 2026-12-28
- **A document outside the task folder that is not UTF-8 gets a `Scope` line and does not fail `check`.** It may come from somebody
  else, and taskmd does not judge the encoding of a project. That its links were not checked has to be said. 2026-12-28

- **A list where a word belongs is shown in its brackets again**, `[WIP]`. Found by the tests of this task: `title: [WIP]` stopped `index`
  and `list` with a traceback, which the outcome rules out. How a title is read otherwise is
  [T-283](T-283-show-every-title-whole-in-the-list-and-in-the-index.md). 2026-12-28
- **An index file that cannot be read is not written.** Writing it would lose what somebody wrote around the index. 2026-12-28
- **`index` writes its file without a byte-order mark**, also where there was one. 2026-12-28

**Checked by using it**
- Windows PowerShell 5.1 wrote four task files with `Set-Content` and `>`, and the shipped `taskmd.cmd` read them. 0.7.0 ended all three
  commands with `UnicodeDecodeError`, and named no file. Now `index` prints `2 active, 0 closed`, `list` shows the two that can be read, and
  `check` prints `NOT LOADED    tasks/T-003-set-content.md is in no view: it is not UTF-8. Save it again as UTF-8`, and the same for the fourth.
- 26 kinds of damage, alone and in pairs, in up to 9 encodings and 3 file names: 3,654 files through all four commands, 0 tracebacks. The
  first run had 12, all from a list in a template. No file named like a task stayed silent. 285 with another name did: 281 had no
  front-matter left, or none that opens, and 4 had neither an id nor a title.
- `check --counts`, `list` and `list --open --json` on seven live projects, 0.7.0 against this version: no line differs. The same comparison on
  `broken-no-status` gives `OK - 4 task(s)` against three problems, so it can see a difference.
- The new tests failed before the change. The whole suite, 424 tests, passes on Windows.

**Outputs produced**
- `plugin/skills/taskmd/taskmd/schema.py`, `cli.py`; `docs/bindings/local-markdown.md` and `github-issues.md` in the same skill
- `tests/test_cli.py`, `tests/fixtures/broken-not-loaded`, `tests/fixtures/broken-no-status`, `tests/fixtures/README.md`

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| Each shape gives a line that names the file, or the task is read | met | Read: a byte-order mark, an empty first line. Named by `check` and `index`: no closing `---`, no `id`, not UTF-8, no `status`. A test for each |
| One unreadable file does not stop `list` and `context` for the others | met | A test with two encodings, and the run with files from Windows PowerShell |
| A note without front-matter, and a template, stay quiet | met | The fixture has four quiet files beside four that are reported, and the test compares the exact set. A note *named like a task* whose id nobody has is reported on purpose |
| No new line on this backlog and two live projects, or each one is right | met | No line differs on seven projects |

**Adopter-visible?** yes: two new problems that `check` and `index` report, and files that are read now and were not before.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by the audit, [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md). The remedy named here is a guess until somebody tries it. Not started: no phase has been requested. |
| 2026-12-28 | no change | **The owner allowed this task to run through all four phases without a stop**, together with the other fixes of the audit. What that covers, and what it does not, is in [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md) section 3. |
| 2026-12-28 | proposed → done | All four phases in one session, as the owner allowed in the row above. The guess of what is *meant to be a task* was measured first and then written into section 1. |
| 2026-12-28 | no change | Corrected one sentence of section 3. It said that such a value is shown *as it was written*, and `[Draft,v2]` is shown as `[Draft, v2]`. [T-283](T-283-show-every-title-whole-in-the-list-and-in-the-index.md) has it. |
