---
id: T-289
title: Judge the small faults that two fresh readers reported in the shipped texts
type: fix
status: proposed
phase: specify
parent: null
blocked_by: []
related: [T-285, T-286]
work_package: M7
owner: the project owner
business_value: low
effort: s
created: 2026-12-28
updated: 2026-12-28
deliverables: []
---

# T-289 — Judge the small faults that two fresh readers reported in the shipped texts

## 1. Specify

**Outcome**
Each report below is shown to be true and corrected, or refused with a reason.

**Why this one**
Two readers read the texts of [T-285](T-285-correct-six-sentences-that-send-a-session-the-wrong-way.md) on 2026-12-28 and reported more than that task asked about. What the audit's register
has already is not repeated here, and [T-286](T-286-correct-the-small-findings-of-the-pre-1-0-0-audit.md) takes no new findings. **Each line is a claim until somebody shows it**, by running the tool or
by two passages side by side.

| # | Where | Reported |
| :-- | :--- | :--- |
| 1 | `adopt.md` §3 | *Stop at the first that is not true* names no next step. Both readers met it, and one went on |
| 2 | `adopt.md` | It does not say whether a session may set a project up unasked, when it finds no tasks and no binding |
| 3 | `adopt.md` §6 | `taskmd check` is the last step also where the tasks are in another tracker, and there it does not run |
| 4 | `SKILL.md` | It speaks of a message that *the task folder is missing*. The message is `No taskmd project here` |
| 5 | `local-markdown.md`, *create* | It does not say which fields a new task needs, nor its phase before anything has begun |
| 6 | `local-markdown.md` | The name of the generated index, `README.md`, is not given |
| 7 | `local-markdown.md` | *One line and exit 0, or a line for each problem and exit 1* leaves out the lines that are advice |
| 8 | `local-markdown.md` | `CLOSED PARENT` is described for `done` only, and `cancelled` counts too |
| 9 | `github-issues.md` | It says `check` exits 1 and reports real problems. In a project with no settings and no folder it exits 2 and reads nothing |
| 10 | `github-issues.md` | It calls `tasks_dir` unused, and leaving the setting out is an error |
| 11 | `github-issues.md`, *order* | It does not say what to do with an issue that waits for a person |
| 12 | `METHOD.md` | *This document names no field, file or command*, and it names `adopt.md` |
| 13 | `METHOD.md` §1 | A task closes *when its outcome exists*. A cancelled one closes without |
| 14 | `specify.md`, step 6 | An owner who writes the criteria has nobody to agree to them |
| 15 | `audit.md`, step 3 | It asks for a severity and gives no scale |
| 16 | `implement.md` | *One that you have shown could make it speak* was not understood |
| 17 | `uninvolved-reader.md` | *Nothing else* beside a document, where an auditor has to compare it with what is true |
| 18 | `README.md` | *The template is copied*, and none is shipped |
| 19 | `list --closed` | A finished task is marked `blocked` while its blocker is open. Not from the readers: seen by running it on 2026-12-28 |

**Scope**
- In: the 19 lines above
- Out: what the register has, which is T-286

**Acceptance criteria**
- [ ] The record says for each line: shown and corrected, or refused with the reason
- [ ] Texts that a session loads are changed before the paid rule tests, or not until the next ones

**Open questions**
- ~~Does this go in before the next release?~~ **Yes, the release waits for it**, answered by the owner on 2026-12-28. [T-246](T-246-cut-1-0-0-once-the-audit-s-findings-are-applied.md) has the link
- ~~How many phases may run without a stop?~~ **All four**, answered by the owner on 2026-12-28. The limits are those of [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md) section 3:
  not the paid tests, `master`, a tag, the directory, `docs/SCOPE.md` or the release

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
| 2026-12-28 | → proposed | Raised by [T-285](T-285-correct-six-sentences-that-send-a-session-the-wrong-way.md) from the reports of its two readers. No phase has been requested. |
| 2026-12-28 | no change | The owner named this task and [T-286](T-286-correct-the-small-findings-of-the-pre-1-0-0-audit.md) as the subject of the next session's handoff. Line 19 was added. |
| 2026-12-28 | no change | **The owner allowed this task to run through all four phases without a stop**: *Yes, all four phases*. The limits are in section 1. Not started. |
| 2026-12-28 | no change | The owner decided that the release waits for this task: *Yes, it waits*. Both open questions are answered. |
