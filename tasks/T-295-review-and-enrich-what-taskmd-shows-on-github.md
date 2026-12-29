---
id: T-295
title: Review and enrich what taskmd shows on GitHub
type: deliverable
status: proposed
phase: specify
parent: null
blocked_by: [T-294]
related: [T-079, T-296]
work_package: M7
owner: the project owner
business_value: high
effort: m
created: 2026-12-29
updated: 2026-12-29
adopter_visible: no
deliverables: []
---

# T-295 — Review and enrich what taskmd shows on GitHub

## 1. Specify

**Outcome**
Somebody who lands on taskmd's pages on GitHub understands in half a minute what it is and whether it is for them, sees it run, and can try
it.

**Why this one**
The owner asked for it on 2026-12-29: *Review the entire github pages of taskmd and enrich it as much as possible*, with the method of
[T-294](T-294-define-how-texts-for-strangers-are-written-and-tested.md).

**What is there**, read on 2026-12-29:

| Page | State |
| :--- | :--- |
| *About* | a description; no topics, no website |
| Preview image, which other sites show for a link | GitHub's own |
| README | 24 KB, no image. Installing starts in line 137 |
| Releases | eight, from 0.1.0 to 1.0.0 |
| Issues | one open, an adopter's report of 2026-08-15 |
| Wiki and projects | switched on; what is in them has not been read |
| Community profile | 42%: no contributing guide, no code of conduct, no templates for issues and pull requests |

**What four cold readers said about the README**

| | |
| :--- | :--- |
| Where they stopped, all four | *Which documents `check` reads*, which defends decisions about the validator before anything is installed |
| What they looked for, all four | real output of `list` and `context`, or an example project |
| Missing at the install steps | that Python is needed, and which version; whether a new session is needed; how to update and remove it |
| Words that stopped them | *the far end of every link*, *forward edge*, *binding*, *quarantined material*, and the ids of our tasks |
| Read as arguing | *a decision rather than a gap nobody noticed*; *a validator that cries wolf gets ignored* |
| Read as false | *no list can be wrong* |
| What put two of them off | *Four phases, mandatory however small the task* |
| What they liked | the start, and the table of what you say and what happens |

**Scope**
- In: every page in the table above
- In: a page for somebody who looks up what `check` reports, so that the README can lose it
- Out: what taskmd does. If a page is hard to write because the tool is hard to use, that is a task of its own

**Inputs**
- [`docs/WRITING.md`](../docs/WRITING.md), and [`docs/PUBLISHING.md`](../docs/PUBLISHING.md) §1 to §6
- The tests that read parts of the README: `tests/test_publishing.py` and `tests/test_cli.py`

**Acceptance criteria**
- [ ] Each page in the table is changed, or is left as it is with a reason
- [ ] Cold readers can say what it is, when not to use it, what they need and what they would see
- [ ] Every output on a page was copied from a run of the released version
- [ ] No fact of the old README is lost by accident: each is on a page, or left out on purpose
- [ ] The owner has seen each public change before it was made

**Open questions**
- For the phase specify, when it is asked for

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
| 2026-12-29 | → proposed | Raised on the owner's request, quoted in section 1. It waits for the method, because the owner said: *only then we can move on*. |
