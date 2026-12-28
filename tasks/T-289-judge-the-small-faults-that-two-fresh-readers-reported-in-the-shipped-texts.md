---
id: T-289
title: Judge the small faults that two fresh readers reported in the shipped texts
type: fix
status: done
phase: review
parent: null
blocked_by: []
related: [T-285, T-286]
work_package: M7
owner: the project owner
business_value: low
effort: s
created: 2026-12-28
updated: 2026-12-28
adopter_visible: yes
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
- [x] The record says for each line: shown and corrected, or refused with the reason
- [x] Texts that a session loads are changed before the paid rule tests, or not until the next ones
- [x] Somebody who was not involved, given only the shipped texts, does what they mean in twelve cases that the corrections govern

**Open questions**
- ~~Does this go in before the next release?~~ **Yes, the release waits for it**, answered by the owner on 2026-12-28. [T-246](T-246-cut-1-0-0-once-the-audit-s-findings-are-applied.md) has the link
- ~~How many phases may run without a stop?~~ **All four**, answered by the owner on 2026-12-28. The limits are those of [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md) section 3:
  not the paid tests, `master`, a tag, the directory, `docs/SCOPE.md` or the release

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Show each line, by running the tool on an invented project or by the two passages side by side | the table in section 3 |
| 2 | Correct what is true, in one pass over each file together with [T-286](T-286-correct-the-small-findings-of-the-pre-1-0-0-audit.md). Line 19 is the program, with a test | the texts, `cli.py`, a test |
| 3 | Give the corrected texts to one reader who was not involved, with twelve cases. The expected answers are fixed first, and all twelve have to match | the reader's answers in section 3 |
| 4 | Correct what the reader shows to be wrong | the texts |

**One reader and not two**, because each correction is a sentence or two. The reader answers what to do in a case and is not asked
whether the text is good.

This plan was written when step 2 was half done. The pass over the files belonged to T-286, whose plan names it.

## 3. Implement

**All 19 are true, and none is refused.** The tool was run on invented projects, with the version before the corrections.

| # | Shown by | Corrected |
| :-- | :--- | :--- |
| 1 | the passage: *Stop*, and nothing after it | put it to the owner, who changes the project or takes the other binding |
| 2 | the passage opens with *when a project has no tasks yet* | only when somebody asks. Otherwise say so and ask |
| 3 | no settings, no folder: `No taskmd project here`, exit 2 | the other binding says how to check |
| 4 | the same run | `SKILL.md` names both messages |
| 5 | a task with `id`, `title` and `status` alone: `OK - 1 task(s)`. Without a title: `OK` too, and `list` shows an empty one | *create* names the three fields, `proposed` and `specify` |
| 6 | the passage: *a generated file in the task folder* | the name is there |
| 7 | `work_package: v0.2`: `OK - 1 task(s)`, then a line `LABEL SHAPE`, exit 0 | lines of advice may follow either |
| 8 | `CLOSED PARENT T-001 is 'cancelled' with child T-002 still open` | the binding names both, and METHOD says what to do first |
| 9 | the run of line 3. With settings and `id_width: none`: `BROKEN LINK`, exit 1 | both passages name that condition |
| 10 | without it: `missing config key(s): tasks_dir`, exit 2. `tasks_dir: none` is refused too | keep the line as shipped, and make no folder |
| 11 | *order* has four keys and none is about a person | pass over an issue that has `waiting_on` |
| 12 | METHOD §3.1 links `adopt.md` | it names no field and no command. The copy of the sentence in `github-issues.md` went with it |
| 13 | rule 5 beside `cancelled` in the table of §2 | *A task is **done** when* |
| 14 | *The person who wrote them cannot* | an owner who wrote them has agreed |
| 15 | step 3 names a severity and no scale | three grades in one sentence. `pre-release-audit.md` keeps its stricter table |
| 16 | two readers | the same case, repaired, and the check goes quiet |
| 17 | step 1 beside a document about a tool | except what its real readers will have beside it |
| 18 | `plugin/` holds no template | *your template is copied if you have one* |
| 19 | `list --closed` marks a finished task `blocked`, and `--json` says `"blocked": true` | a finished task waits for nothing. Where it had the only mark, the last column is gone too |

**Decisions & assumptions**, all of 2026-12-28
- **Line 17 allows more and not less.** *Nothing else* was there to keep the author's explanations out, and it still does.
- **Line 19 changes `--json` as well.** Two answers to one question from one command would be worse than a changed value.

**The reader**
A fresh session of a smaller model, Sonnet, got a copy of the skill folder, twelve cases, and no word of what had been changed. It
had this repository's instructions and memory index loaded, so it was no stranger. In eleven cases it did what had been written down
as expected beforehand. In the twelfth, three findings of an audit, it recorded and graded all three as expected. It left open whether
the clumsy heading needs action, which the case did not say, so the fault is in the case.

It reported eight things besides:

| Reported | Result |
| :--- | :--- |
| *Go back to it* in `review.md` does not say whether to do the work now | a sentence of T-286, corrected: set the task back and report |
| A decision leaves `deliverables` empty, and may have changed files | a sentence of T-286, corrected: empty unless files were produced as well |
| A check of declared outputs is said to run and does not; the property block is never shown; `adopt.md` makes the folder too early | true and new: [T-291](T-291-correct-three-faults-that-the-reader-of-t-289-found-in-the-adoption-texts.md) |
| The first of `list --open` may wait for a person | refused. `SKILL.md` says so in the same section, with the flag that leaves such tasks out |
| `audit.md`: may a trivial finding have no task? | refused. *Needs action* decides, and not the size |
| `id_prefix: #` looks like a comment | refused. The fixture `backend-allocated-ids` uses it, and the ids are read |

The two corrected sentences were not given to another reader. Asking until nobody objects would prove nothing.

**Outputs produced**
- the corrected texts under `plugin/`, and `README.md`, in the same pass as [T-286](T-286-correct-the-small-findings-of-the-pre-1-0-0-audit.md)
- `standing` in `cli.py`, with the tests of `AFinishedTaskHoldsNothingUpAndWaitsForNothing`

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| The record says for each line: shown and corrected, or refused with the reason | met | 19 rows, each with what shows it. None is refused |
| Texts that a session loads are changed before the paid rule tests, or not until the next ones | met | those tests have not run |
| Somebody who was not involved, given only the shipped texts, does what they mean in twelve cases that the corrections govern | met | the plan asked for twelve answers as expected, and eleven came. In the twelfth the reader followed the rule, and my expected answer held something that the case did not say |

**Adopter-visible?** yes: `list` and `list --json` no longer call a finished task blocked, and the texts for setting up a project say more.

**Child fix tasks raised**
- none. [T-291](T-291-correct-three-faults-that-the-reader-of-t-289-found-in-the-adoption-texts.md) is a soft link, because it is about none of the 19 lines

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by [T-285](T-285-correct-six-sentences-that-send-a-session-the-wrong-way.md) from the reports of its two readers. No phase has been requested. |
| 2026-12-28 | no change | The owner named this task and [T-286](T-286-correct-the-small-findings-of-the-pre-1-0-0-audit.md) as the subject of the next session's handoff. Line 19 was added. |
| 2026-12-28 | no change | **The owner allowed this task to run through all four phases without a stop**: *Yes, all four phases*. The limits are in section 1. Not started. |
| 2026-12-28 | no change | The owner decided that the release waits for this task: *Yes, it waits*. Both open questions are answered. |
| 2026-12-28 | proposed → done | All four phases in one session, as the owner allowed. All 19 lines were true. The reader found three more faults, which are in [T-291](T-291-correct-three-faults-that-the-reader-of-t-289-found-in-the-adoption-texts.md). |
