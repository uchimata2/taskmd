---
id: T-266
title: Refuse a flag where a list filter expects its value
type: fix
status: done
phase: review
parent: null
blocked_by: []
related: [T-113, T-268]
work_package: M7
owner: the project owner
business_value: high
effort: xs
created: 2026-12-22
updated: 2026-12-22
adopter_visible: yes
deliverables:
  - plugin/skills/taskmd/taskmd/cli.py
  - tests/test_list.py
---

# T-266 — Refuse a flag where a list filter expects its value

## 1. Specify

**Outcome**
`list` answers `--<field> needs a value` when the next argument is another flag, instead of taking
that flag as the value and reporting that nothing matches.

**Why this one**
Found on 2026-12-22 while testing an outside suggestion
([T-268](T-268-decide-the-six-suggestions-from-a-non-software-adopter.md)). PowerShell drops an empty
argument on its way to the launcher, so a caller who writes `--waiting_on '' --open` sends
`--waiting_on --open`. Before the fix, on 7 and on 5.1, over a project where four tasks match:

```text
taskmd list --waiting_on '' --open       (no output)   rc=0
taskmd list --open --waiting_on ''       --waiting_on needs a value   rc=2
```

The same request answered differently by argument order, and the silent answer was the wrong one.

**Scope**
- In: every filter kind — a vocabulary, a link and a plain field
- Out: making an empty value arrive from PowerShell. It is lost before taskmd runs, which is why
  [T-267](T-267-let-list-select-the-tasks-that-carry-nothing-in-a-field.md) exists

**Acceptance criteria**
- [x] A flag after a filter is refused with exit 2, for one filter of each kind
- [x] An empty value that does arrive still selects the tasks with nothing in that field
- [x] The original PowerShell case is rerun on both versions

**Open questions**
- none

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Write both tests and see the first fail on the unfixed code | a red run |
| 2 | Refuse a value beginning with `--` in `parse_filters` | the fix |
| 3 | Run the suite, then the original case from PowerShell 7 and 5.1 | evidence |

## 3. Implement

**Decisions & assumptions**
- Any value beginning with `--` is refused, not only the flags this project knows. A misspelled flag
  is the same mistake, and no field here holds such a value — 2026-12-22

**Before**, one failure per kind. The vocabulary already refused it, with a message about the wrong
thing; the other two were silent:

```text
--status        '--status does not take '--open'. This project's status values are: …'
--work_package  0 != 2
--parent        0 != 2
```

**After**: `tests/test_list.py` runs 41 tests, OK, and every test module passes. From PowerShell 7 and
from 5.1, `--waiting_on '' --open` prints `--waiting_on needs a value`, exit 2.

**Outputs produced**
- `plugin/skills/taskmd/taskmd/cli.py` — one condition in `parse_filters`
- `tests/test_list.py` — the refusal, and the control for the empty value

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| A flag after a filter is refused with exit 2, for one filter of each kind | met | Shown failing on the unfixed code first |
| An empty value that does arrive still selects the tasks with nothing in that field | met | The control passed before and after, so the fix did not narrow it |
| The original PowerShell case is rerun on both versions | met | 7 and 5.1, exit 2 on both |

**Adopter-visible?** yes — `list` refuses a call it used to answer with nothing.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-22 | → done | Raised and closed in one session on the owner's instruction of 2026-12-22, *fix the bug*, which covers this task's whole lifecycle and nothing else. Not released: §8 of `docs/PUBLISHING.md` spends one version per batch. |
