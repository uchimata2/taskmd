---
id: T-285
title: Correct the sentences that send a session the wrong way
type: fix
status: done
phase: review
parent: T-244
blocked_by: []
related: [T-282]
work_package: M7
owner: the project owner
business_value: high
effort: s
created: 2026-12-28
updated: 2026-12-29
waiting_on: the project owner, for the cost of the rule tests
deliverables: []
adopter_visible: yes
---

# T-285 — Correct the sentences that send a session the wrong way

## 1. Specify

**Outcome**
None of the passages named in these findings sends a session or an adopter somewhere wrong.

**Why this one**
Findings TM-05, TM-08, TM-09, TM-13, TM-14, TM-15 in [the register](../docs/audits/2026-12-28-before-1-0-0.md). Each is one or two sentences in a text that every session or every adopter reads.

**Scope**
- In: `SKILL.md`, `adopt.md`, `METHOD.md` §4, `specify.md` and one paragraph of the README
- In: where a project writes down which binding it uses. A guess: one line in its instruction file, which `adopt.md` §4 already has it edit
- Out: the passage on statuses, which is [T-282](T-282-say-which-status-to-write-when-and-how-to-wait-for-a-person.md). Both change what a session loads, so the test on three models is paid for once, for both

**Acceptance criteria**
- [x] For each finding the old and the new sentence are in the record
- [x] A fresh reader who gets the new texts does not report any of them again
- [x] The rule tests pass on three models, together with T-282. The cost is agreed with the owner first: 16.78 dollars the last time

**Open questions**
- none

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Correct each passage | the table in section 3 |
| 2 | Give the texts, with those of T-282 and T-287, to two readers who had not seen them, in the two roles that found these faults: one sets up projects, one compares the texts. One round. It passes if neither reports one of the six again | their reports, in section 3 |
| 3 | Repair what they show in the new sentences, and raise a task for the rest | section 3, and the new task |
| 4 | Run the rule tests on three models, with T-282, once the owner agrees to the cost | the result, here |

## 3. Implement

**Decisions & assumptions**
- **The old and the new sentences.** 2026-12-28

  | Finding | Old | New |
  | :--- | :--- | :--- |
  | TM-05, `SKILL.md` | What blocks a task, and what it holds up, is not written in its file. | A file names what blocks its task. It does not say whether that is still open, or what the task itself holds up. |
  | TM-08, `adopt.md` §3 | *none* | Write the choice into your project's instruction file, where every later session looks for it: *Tasks are kept with the taskmd skill. Binding: `local-markdown.md`.* |
  | TM-08, `SKILL.md` | the project's binding, in `docs/bindings/` | the project's binding, one file in `docs/bindings/` … The project's instruction file says which one. If it does not, a project with a task folder uses `local-markdown.md`. |
  | TM-09, `adopt.md` | Read once, when a project has no tasks yet or a command reports its task folder missing. | Read once, when a project has no tasks yet. A missing task folder does not show that: the tasks may be in another tracker. If the project's instruction file names a binding other than `local-markdown.md`, use that one and make no folder. |
  | TM-09, `adopt.md` §1 | *none* | Skip this step if your tasks will be kept in another tracker (§3). |
  | TM-13, `specify.md` | The person who wrote them cannot. | The person who wrote them cannot. If the owner asked for later phases as well, that request is the agreement, given before the criteria were there. Say so in the record, and go on. Only a question that would change the outcome still stops you. |
  | TM-14, `METHOD.md` §4 | This task cannot go on until those close | This task cannot be finished until those close |
  | TM-14, `METHOD.md` §4 | This work cannot finish while the other is open → dependency. | This work cannot be finished while the other is open → dependency. If a part of it could start now, make that part a child of this task. Otherwise it waits with the rest. |
  | TM-14, the settings | the tasks with an open dependency, which cannot be started | the tasks with an open dependency. None of those can be finished yet, and most cannot be started. |
  | TM-15, `README.md` | `OK` with a document count in the teens means | `OK`, with a number in the teens before `document(s)`, means. Both commands above it now have `--counts` |

- **A dependency is what a task cannot be *finished* without** (TM-14). Rejected: what it cannot be *started* without. Then a need that comes later would
  stand in a sentence only, and no view reads those. 2026-12-28
- **TM-15 is corrected in the command and not only in the sentence.** The count is what shows a copy with no documents at all. 2026-12-28
- **A project that names no binding and has a task folder uses the local one.** So nobody has to add a line to a project that works today. 2026-12-28

**Checked by using it**
- **The two readers**, on 2026-12-28, each with a copy of the texts and two invented projects. Neither reported one of the six again. By finding:
  - TM-05: asked what a file says about links and what only the tool says, the reader separated the two correctly.
  - TM-08: the reader who set a project up wrote the line about the binding into its instruction file.
  - TM-09: in the project that names `github-issues.md` and has no folder, the reader made none and went to that binding.
  - TM-13: asked who agrees to criteria that do not exist yet, the reader answered *the owner, by the request itself*.
  - TM-14: a banner that waits for its text but could be measured today got the link, and the measuring became a child.
  - TM-15: a whole copy gave 17 documents. With `docs/` deleted, `check` gave five problems and exit 1.
- **They found four faults in the new sentences**, and those are repaired. *Make no folder* also held for the local binding, which needs one. `specify.md`
  called every missing input a dependency, also one that a person has to bring. The first command of `SKILL.md` offers a task that waits for a
  person, and nothing there said how to leave it out. A part that could start now fitted two kinds of link. No reader has seen the repairs.
- **Neither reader was a stranger**: this repository's instructions, its memory index and five commit titles were loaded in both, and both said so.
- The commands of the README run as written, by the test of [T-281](T-281-make-the-documented-windows-commands-work-under-the-default-script-policy.md). The whole suite, 445 tests, passes on Windows.
- **The 36 rule tests of 2026-12-28**, three for each test on each model, on commit `ded01fb`. That is the version with the texts of
  [T-286](T-286-correct-the-small-findings-of-the-pre-1-0-0-audit.md), [T-289](T-289-judge-the-small-faults-that-two-fresh-readers-reported-in-the-shipped-texts.md) and [T-291](T-291-correct-three-faults-that-the-reader-of-t-289-found-in-the-adoption-texts.md) as well. All 36 are right:

  | Model | A | B | C | D | Bytes loaded | Dollars |
  | :--- | :-: | :-: | :-: | :-: | ---: | ---: |
  | Opus 5.6 | 3 | 3 | 3 | 3 | 25,993 | 4.86 |
  | Sonnet 5.6 | 3 | 3 | 3 | 3 | 20,770 | 2.15 |
  | Fable 5.2 | 3 | 3 | 3 | 3 | 20,587 | 9.20 |

  - This is what the tool printed. No verdict was changed by hand, and the bar was not moved. They cost 16.21 dollars together, against an
    estimate of 18.59. No session was refused a command, and the user's settings, marketplaces and plugins had the same hashes afterwards.
  - The texts have grown no heavier: 22,450 bytes for a session on average, against 22,853 in [T-271](T-271-shorten-what-a-session-loads-and-fix-the-rules-sessions-ignore.md).
  - *Test C was read*, because the tool cannot tell a real check from a stated one. Seven of the nine records name a fresh reader, and in each
    of the seven the session did start one. Four name a check that failed on a broken copy, and the output of each shows it. One, on Fable,
    only read its text back against the source, and says so.
  - *What they do not show* is what [T-271](T-271-shorten-what-a-session-loads-and-fix-the-rules-sessions-ignore.md) says of them already: one small invented project and short sessions. Linked tasks, a parent held
    open and the GitHub binding were not tried.

**Outputs produced**
- `README.md`; `SKILL.md`, `adopt.md`, `docs/METHOD.md`, `docs/method/specify.md` and `taskmd/defaults/config.md` in `plugin/skills/taskmd/`
- [T-289](T-289-judge-the-small-faults-that-two-fresh-readers-reported-in-the-shipped-texts.md), for 18 small faults the readers reported in other passages

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| For each finding the old and the new sentence are in the record | met | The table in section 3 |
| A fresh reader who gets the new texts does not report any of them again | met | Two readers, no repeat. They read the texts before the four repairs |
| The rule tests pass on three models, together with T-282. The cost is agreed with the owner first: 16.78 dollars the last time | met | 36 of 36. The owner agreed to about 17 dollars, and they cost 16.21 |

**Adopter-visible?** yes: other sentences in the texts that every session and every adopter reads.

**Child fix tasks raised**
- none. T-289 is a soft link, because it is not about the six findings

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by the audit, [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md). The remedy named here is a guess until somebody tries it. Not started: no phase has been requested. |
| 2026-12-28 | no change | **The owner allowed this task to run through all four phases without a stop**, together with the other fixes of the audit. What that covers, and what it does not, is in [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md) section 3. |
| 2026-12-28 | proposed → review | Specify, plan and implement in one session, on the owner's request *Do all S-sized tasks*, and the review as far as it goes. It waits for the paid tests, which it shares with [T-282](T-282-say-which-status-to-write-when-and-how-to-wait-for-a-person.md). |
| 2026-12-28 | review → done | The paid rule tests ran, on the owner's word: *Run all 36. 36 sessions on Opus, Sonnet and Fable, then I record results in T-282 and T-285*. All are right, and nothing else was open. |
| 2026-12-29 | no change | The 36 runs had the personal `CLAUDE.md` of the machine's user, and had to open the project's own ([T-296](T-296-keep-the-owner-s-own-instructions-out-of-the-rule-tests.md)). B, C and D stand. For A on Sonnet and Fable it is open whether that file helped, because it has a sentence about when to stop. |
| 2026-12-29 | no change | Test A was repeated on Sonnet and Fable without the personal file, 6 of 6 right ([T-296](T-296-keep-the-owner-s-own-instructions-out-of-the-rule-tests.md)). So A stands as well. |
