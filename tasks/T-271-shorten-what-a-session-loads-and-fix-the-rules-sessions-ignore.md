---
id: T-271
title: Shorten what a session loads, and fix the rules sessions ignore
type: deliverable
status: in_progress
phase: implement
parent: null
blocked_by: [T-270, T-272, T-273]
related: [T-269, T-268, T-260, T-274]
work_package: M7
owner: the project owner
business_value: critical
effort: l
created: 2026-12-28
updated: 2026-12-28
waiting_on: the owner, on 36 paid test runs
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
- [ ] The bytes a test session loads are measured before and after, the same way: 53,093 on average before
- [ ] Tests A to D are right on the new texts in every run on Opus, Sonnet and Fable, or the rule that failed
  is back in a form that passes
- [ ] The number of runs and their expected cost are agreed with the owner before the first one
- [ ] Each of the ten named rules is gone, reworded or replaced, and the record says which
- [ ] `github-issues.md` and every link into the changed texts still resolve, and the suite passes

**Open questions**
- How many runs to pay for: the owner, when the draft exists. Three per test on three models is 36 runs, about
  19 dollars at API prices if each model uses as many tokens as Opus did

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

Steps 1 to 3 are done. The draft is commit `855f523` on the local branch `shorter-texts`. `master` still has the old texts.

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
each text, the share of it that the run read, times its new size. A run may read more of a short text, so step 5
measures it.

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

**Outputs produced**
- the branch; nothing on `master` yet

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
| 2026-12-28 | → proposed | Raised by [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) step 11. The owner agreed to the recommendation on 2026-12-28; the criteria above are drafted and not yet agreed. No phase has been requested. |
| 2026-12-28 | no change | **Approved for its whole lifecycle, specify through review, by the owner on 2026-12-28**: *Let's implement as many tasks we can before publishing taskmd*. The paid runs are not covered: they are agreed separately, as a criterion above asks. |
| 2026-12-28 | → in_progress | Steps 1 to 3 done, on a branch. Step 4 is the owner's: 36 runs, three for each test on each model, about 18.60 dollars at API prices (Opus 5.31, Sonnet 2.66, Fable 10.62). |
