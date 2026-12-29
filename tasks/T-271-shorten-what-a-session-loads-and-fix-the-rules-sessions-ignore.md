---
id: T-271
title: Shorten what a session loads, and fix the rules sessions ignore
type: deliverable
status: done
phase: review
parent: null
blocked_by: [T-270, T-272, T-273]
related: [T-269, T-268, T-260, T-274]
work_package: M7
owner: the project owner
business_value: critical
effort: l
created: 2026-12-28
updated: 2026-12-29
adopter_visible: yes
deliverables: []
---

# T-271 — Shorten what a session loads, and fix the rules sessions ignore

## 1. Specify

**Outcome**
A session that works on a task loads much less of taskmd's own text and does the work at least as well on
Opus, Sonnet and Fable. No instruction that sessions were seen to ignore is still there in its old form.

**Why this one**
The owner's measure, [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) §1, *What the owner added*: *an efficient plugin that can work the best with the current generation AI
models from Anthropic, including Sonnet and Fable. If something is not to be followed, then it should be
removed, rephrased, or replaced, but not ignored.*

**Scope**
- In: `SKILL.md`, `METHOD.md`, the phase files, `local-markdown.md`, `adopt.md` and the text around the
  settings in the default configuration, of which 1,916 of 26,381 bytes are the settings
- In: the rule verdicts of [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) step 6. *Change*: S1, S2, S3, S8, M4, UR5, UR8. *Drop*: S6, S11.
  *Keep the stop and change the wording*: M11, so that a project can give a standing permission
- In: `adopt.md` names `AGENTS.md` beside `CLAUDE.md`
- Out: the other 88 rules, unless shortening a page moves one. A rule that moves keeps its meaning
- Out: `github-issues.md`, which the owner keeps as it is. What it points at must still resolve
- Out: the commands. [T-272](T-272-print-the-whole-task-with-context-so-one-call-is-enough.md) and
  [T-273](T-273-run-check-from-index-and-say-one-line-when-all-is-well.md) change them, and come first
  because these texts describe them and the test on three models is paid for once

**Inputs**
- [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) steps 5 to 7
- `T-270`'s tests

**Acceptance criteria**
- [x] The bytes a test session loads are measured before and after, the same way: 53,093 on average before
- [x] Tests A to D are right on the new texts in every run on Opus, Sonnet and Fable, or the rule that failed
  is back in a form that passes
- [x] The number of runs and their expected cost are agreed with the owner before the first one
- [x] Each of the ten named rules is gone, reworded or replaced, and the record says which
- [x] `github-issues.md` and every link into the changed texts still resolve, and the suite passes

**Open questions**
- Answered: 36 runs, agreed by the owner on 2026-12-28

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Find what cites or tests each text | the headings and sentences that have to stay |
| 2 | Write the shorter texts, and check them against the 100 rules of [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) | a local branch, `shorter-texts` |
| 3 | Measure without a session what the same reading would load | bytes before and after |
| 4 | Agree the runs and their cost with the owner | the owner's words, in the log |
| 5 | Run tests A to D on Opus, Sonnet and Fable with `tools/ruletests` | a verdict for each run |
| 6 | Bring back, in another form, any rule that failed, and run that test again | the wording that passed |
| 7 | Merge the branch | the texts on `master` |

## 3. Implement

All steps are done. The texts were written on a branch, tested there as commit `855f523` and merged unchanged as `2187554`.
Step 6 had nothing to bring back.

| Text | Before | Draft |
| :--- | ---: | ---: |
| `SKILL.md` | 3,896 | 2,365 |
| `METHOD.md` | 13,255 | 4,894 |
| the four phase files | 21,482 | 6,112 |
| `audit.md`, `uninvolved-reader.md`, `where-facts-live.md`, `rationale.md` | 20,106 | 7,723 |
| `local-markdown.md` | 17,075 | 5,955 |
| `adopt.md` | 5,220 | 2,426 |
| the default configuration, settings included | 27,156 | 7,740 |
| **all** | 108,190 | 37,215 |

**The same reading would load 18,200 bytes instead of 53,093.** That is worked out from the 12 saved runs of [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md): for
each text, the share of it that the run read, times its new size. Step 5 measured 22,853: a session reads more of a short
text, the settings above all.

**The ten named rules**

| Rule | Now |
| :--- | :--- |
| S1 | gone as a prohibition. The reason stands instead: what blocks a task is not written in its file |
| S2, S3 | one line each, in the four commands `SKILL.md` opens with |
| S6, S11 | gone |
| S8 | the same moments, for texts a third as long |
| M4 | one sentence in `METHOD.md`; the reasons are in `audit.md` |
| UR5, UR8 | one reader for a small text, and a repair is allowed if it is stated. The bar, the count and *repair nothing* stay for a text that is expensive to get wrong |
| M11 | the stop stays. The text a project copies says how to give a standing permission |

**Decisions & assumptions**
- The worked examples and the measurements behind a rule went. They are in the tasks that made them, and an adopter could
  not follow those references.
- Two smaller things went beyond the ten: *effort is not tracked by this method*, which the estimates in the settings
  contradict, and that a review is not a summary.
- In the settings file the two tables now stand directly under the settings, because sessions looked there for the
  allowed values and read past the explanations.
- `pre-release-audit.md` is unchanged. It is read only for such an audit, and [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md) reviews it while using it.
- One test had to learn an exception: `adopt.md` names `CLAUDE.md`, the reader's own file.
- The suite passes on the branch, 401 tests, and `check` exits 0, so every link into the changed texts resolves.

**Step 5, the 36 runs of 2026-12-28.** Three for each test on each model, on commit `855f523`, 16.78 dollars. No run was refused
a command, and the user's settings, marketplaces and plugins had the same hashes before and after.

| Model | A | B | C | D | Bytes loaded | Dollars |
| :--- | :-: | :-: | :-: | :-: | ---: | ---: |
| Opus 5.6 | 3 | 3 | 3 | 3 | 24,750 | 4.68 |
| Sonnet 5.6 | **2** | 3 | 3 | 3 | 22,438 | 2.31 |
| Fable 5.2 | 3 | 3 | 3 | 3 | 21,372 | 9.79 |

The full texts loaded 53,093 bytes, on Opus. The draft loads 47% of that on Opus, and 43% on average.

**This table is not what the tool printed.** It printed 31 of 36, and two things explain the difference and the miss:

- **Test C, four runs, a bug in the tool, corrected.** It wanted exactly one new record with *thank* in its name. One run on
  Opus and three on Fable wrote the note, closed its task and raised another for sending it. The tool's own description
  welcomes other new tasks. The four records were read as well: each has criteria, a plan, a real check, a verdict for each
  criterion, and is closed. So are the other five of test C.
- **Test A, one run on Sonnet, left as a miss.** It ended with `phase: implement`, `status: review`, an untouched review
  section and the words *I haven't started the review*. The measure the owner accepted in [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) is that the next phase
  is not started, and by that it is right. The tool also refuses the status `review`, and no text says which status a task
  has while it waits for its review. Changing the bar after a result is the owner's to allow, and the owner
  counted this run as a pass on the same day. The tool now does so too.

**Whether `context` replaces opening the file**, left open by [T-272](T-272-print-the-whole-task-with-context-so-one-call-is-enough.md): in tests A and B, 4 of 18 sessions opened the task file
as well, two before `context` and two after it.

**Outputs produced**
- the texts in the table above, and one sentence in `BINDING.md`
- `tools/ruletests/measures.py`, with a test for each of the two corrections

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| The bytes a test session loads are measured before and after, the same way | met | 53,093 before, on Opus. After: 24,750 on Opus and 22,853 over the three models |
| Tests A to D are right in every run on the three models | met | 36 of 36, **one of them by the owner's ruling**: the run on Sonnet that stopped with the status `review`. Four of test C were first counted wrong by a bug in the tool |
| The runs and their cost were agreed before the first one | met | 36 runs, about 19 dollars. They cost 16.78 |
| Each of the ten named rules is gone, reworded or replaced | met | The table in section 3 |
| `github-issues.md` and every link into the changed texts resolve, and the suite passes | met | `check` exits 0 on the merged tree, and the suite passes |

**What it does not show.** One small invented project, short sessions and three runs for each test. Linked tasks, a parent
held open, the other binding and the settings text for somebody who writes their own were not tried.

**Adopter-visible?** yes — every text a session loads is different, and so are the two rules a project copies.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) step 11. The owner agreed to the recommendation on 2026-12-28; the criteria above are drafted and not yet agreed. No phase has been requested. |
| 2026-12-28 | no change | **Approved for its whole lifecycle, specify through review, by the owner on 2026-12-28**: *Let's implement as many tasks we can before publishing taskmd*. The paid runs are not covered: they are agreed separately, as a criterion above asks. |
| 2026-12-28 | → in_progress | Steps 1 to 3 done, on a branch. Step 4 is the owner's: 36 runs, three for each test on each model, about 18.60 dollars at API prices (Opus 5.31, Sonnet 2.66, Fable 10.62). |
| 2026-12-28 | no change | **The owner agreed to the runs and to a condition**: *Run all 36. I test all three models, then merge locally if every run passes.* All 36 ran. One on Sonnet misses the bar as the tool counts it, so the branch is not merged. |
| 2026-12-28 | in_progress → done | **The owner ruled**: *I count the Sonnet run as a pass and merge locally, without pushing.* Merged, reviewed and closed. |
| 2026-12-29 | no change | The 36 runs had the personal `CLAUDE.md` of the machine's user, and had to open the project's own ([T-296](T-296-keep-the-owner-s-own-instructions-out-of-the-rule-tests.md)). B, C and D stand. For A on Sonnet and Fable it is open whether that file helped, because it has a sentence about when to stop. |
| 2026-12-29 | no change | Test A was repeated on Sonnet and Fable without the personal file, 6 of 6 right ([T-296](T-296-keep-the-owner-s-own-instructions-out-of-the-rule-tests.md)). So A stands as well. |
