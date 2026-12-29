---
id: T-296
title: Keep the owner's own instructions out of the rule tests
type: fix
status: proposed
phase: specify
parent: null
blocked_by: []
related: [T-271, T-285, T-294]
work_package: M7
owner: the project owner
business_value: medium
effort: s
created: 2026-12-29
updated: 2026-12-29
adopter_visible: no
deliverables: []
---

# T-296 — Keep the owner's own instructions out of the rule tests

## 1. Specify

**Outcome**
A session of the rule tests gets what a session of an adopter gets, and nothing of whoever runs the tests. Or the results say that it did.

**Why this one**
`tools/ruletests/sessions.py` says that *neither the installed plugins nor the user's settings are read or written*. It starts sessions with
`--setting-sources project`, and with that flag a session in an empty folder still had the personal `CLAUDE.md` of the machine's
user. Seen on 2026-12-29, by asking three such sessions what they had been given. That file has rules about how to work and to write, and
names taskmd. It was read for the tests of [T-271](T-271-shorten-what-a-session-loads-and-fix-the-rules-sessions-ignore.md) and of [T-285](T-285-correct-six-sentences-that-send-a-session-the-wrong-way.md), too, if it was there then.

**What is known already**
- `--safe-mode` keeps it out, and by its description plugins and skills as well, which these tests need.
- `CLAUDE_CODE_DISABLE_CLAUDE_MDS=1` keeps it out. Whether the project's own `CLAUDE.md` goes with it, which these tests need, was not tried.
- `--settings` with `claudeMdExcludes` and a pattern for the personal file kept it out as well, and names only that file.

**Scope**
- In: how the sessions are started, and the sentence in `sessions.py`
- In: whether the results so far still hold. Both sides of each comparison had the same file, so a difference between them stands. How
  often a rule was followed at all may not
- Out: running the paid tests again, unless the owner asks for it

**Acceptance criteria**
- [ ] A session started by the tests, asked what it was given, names the project's `CLAUDE.md` and not the personal one
- [ ] The sentence in `sessions.py` is true
- [ ] The records that rest on the results say what this means for them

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
| 2026-12-29 | → proposed | Found while [T-294](T-294-define-how-texts-for-strangers-are-written-and-tested.md) tried its cold readers. No phase has been requested. |
