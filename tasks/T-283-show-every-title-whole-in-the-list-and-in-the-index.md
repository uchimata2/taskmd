---
id: T-283
title: Show every title whole, in the list and in the index
type: fix
status: done
phase: review
parent: T-244
blocked_by: []
related: []
work_package: M7
owner: the project owner
business_value: high
effort: s
created: 2026-12-28
updated: 2026-12-28
deliverables: []
adopter_visible: yes
---

# T-283 — Show every title whole, in the list and in the index

## 1. Specify

**Outcome**
A title appears in `list`, in the index and in `context` as it was written, also with ` #` or `|` in it.

**Why this one**
Findings TM-11, TM-12 in [the register](../docs/audits/2026-12-28-before-1-0-0.md). The first says something false without notice. The second makes a project fail on a generated file.

Two more, seen on 2026-12-28 after [T-280](T-280-report-a-task-file-that-cannot-be-read-instead-of-dropping-it.md): `title: [Draft,v2]` is listed as `[Draft, v2]`, because it is read as a list, and
`title: none` is listed as an empty title.

**Scope**
- In: titles, and other plain values that a view shows
- In: whether ` # ` starts a comment in a task file at all. The settings file needs it; a task file may not
- Out: YAML quoting, unless it turns out to be the smaller answer

**Acceptance criteria**
- [ ] `Answer issue #12 for Ann` and `Yes | no` appear whole in all three views, and `index` exits 0
- [ ] A comment after a value in the settings still works, and what happens in a task file is stated
- [ ] The index of this backlog changes only where a title was cut, and each change is right

**Open questions**
- none

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Count what the task files of the live projects hold after ` #`, and which titles look like a list or like nothing | the result, in section 3 |
| 2 | Write each case down as a test and see it fail | a class in `tests/test_cli.py` |
| 3 | Read a title as it stands, and decide where ` #` is a comment | `parse_fields` in `schema.py` |
| 4 | Escape a `\|` in a cell of the index | `table` in `cli.py` |
| 5 | State the rule | *Task files* in the settings |
| 6 | Compare every view of the old and the new version on the live projects | the result, in section 3 |

## 3. Implement

**Decisions & assumptions**
- **A title is taken as it stands**, also where it looks like a list or like `none`. 2026-12-28
- **In a task file ` #` starts a comment only after something taskmd reads**: an id, a link, a path, a listed value, a date, a list, an empty
  value. In other text it belongs to the text. Showing too much can be seen and cutting cannot. Rejected: the title alone, because
  `waiting_on: Ann, about #12` lost its end in the same way. Rejected: no comments in a task file, because one live template has one after
  a listed value, and it would have become a problem. 2026-12-28
- **A `|` is escaped in every cell of the index**, not only in titles. One that is escaped by hand already is left alone. 2026-12-28
- **A list in a text field is shown as `[a, b]`** in the index and in `context`, as `list` does. Both showed Python's `['a', 'b']`. 2026-12-28
- **Quotes around a title are shown**, as before. One live project writes them. YAML quoting is out, as section 1 says. 2026-12-28

**Checked by using it**
- Counted first, in 795 files of the five live projects that keep task files: no title and no other text has a ` #`. One template has a comment, after a listed value.
- Nine titles through `index`, `list`, `list --json` and `context`, among them the two of the criterion, `[Draft,v2]`, `none`, and a `|` inside
  backticks: each comes back as written, and `index` exits 0. Before the change 6 of the 9 did not.
- Comments kept: after a link, a listed value, an empty value and a date. `due: 2026-13-40  # moved` is still a `MALFORMED DATE`.
- Every view of the old and the new version on those five and four more that have settings and no task files, 840
  views, `context` of each task and the generated index among them: none differs. The same comparison shows the difference on a project with the title of the criterion.

**Outputs produced**
- `plugin/skills/taskmd/taskmd/schema.py`, `cli.py` and `defaults/config.md`
- `tests/test_cli.py`

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| `Answer issue #12 for Ann` and `Yes \| no` appear whole in all three views, and `index` exits 0 | met | A test for each, with seven more |
| A comment after a value in the settings still works, and what happens in a task file is stated | met | The settings are read as before, and the test for it is unchanged. The rule is in the settings under *Task files* |
| The index of this backlog changes only where a title was cut, and each change is right | met | No title here was cut, and no line of the index changes |

**Adopter-visible?** yes: titles and other text that were cut are whole, and a title with a `|` no longer makes `index` fail.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by the audit, [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md). The remedy named here is a guess until somebody tries it. Not started: no phase has been requested. |
| 2026-12-28 | no change | **The owner allowed this task to run through all four phases without a stop**, together with the other fixes of the audit. What that covers, and what it does not, is in [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md) section 3. |
| 2026-12-28 | no change | Two more titles that are not shown as written, added to section 1. Found while closing [T-280](T-280-report-a-task-file-that-cannot-be-read-instead-of-dropping-it.md). |
| 2026-12-28 | proposed → done | All four phases in one session. The owner asked for it again on 2026-12-28: *Do all S-sized tasks*. |
