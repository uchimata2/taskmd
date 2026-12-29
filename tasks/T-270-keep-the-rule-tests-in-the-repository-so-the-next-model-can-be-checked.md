---
id: T-270
title: Keep the rule tests in the repository so the next model can be checked
type: deliverable
status: done
phase: review
parent: null
blocked_by: []
related: [T-269, T-213, T-240]
work_package: M7
owner: the project owner
business_value: high
effort: s
created: 2026-12-28
updated: 2026-12-29
adopter_visible: no
deliverables: []
---

# T-270 — Keep the rule tests in the repository so the next model can be checked

## 1. Specify

**Outcome**
The four tests of [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) step 6 run from this repository with one command, on a model named in the
call, and print for each run what the session did and whether it was right.

**Why this one**
The owner agreed to it on 2026-12-28. The rig was built twice and lost twice, because it lived in a session's
scratch folder. The plugin has to work on Opus, Sonnet and Fable, and on whatever follows them.

**Scope**
- In: the invented project, tests A to D with their prompts and measures, and the model as an argument
- In: a run of the measures alone, on prepared folders, that starts no session and costs nothing
- In: how a wording under test is supplied, so that a draft can be compared with the shipped text
- Out: running it on three models. That is T-271
- Out: running it in CI, which has no login and must not spend money

**Inputs**
- [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) step 6: the prompts, the measures and the two mistakes made in them. Test C's code wanted
  exactly one new task, and test A counted closing a task where the rule forbids starting the review

**Acceptance criteria**
- [x] One command runs one test on a named model, and the output names the model each session reported
- [x] Every measure is shown to pass and to fail on a prepared folder, without starting a session
- [x] It touches no installed plugin and no user setting, shown by comparing them before and after
- [x] It states what a run costs before it starts one, and has a limit on the number of runs
- [x] Nothing in it ships to an adopter

**Open questions**
- none for the owner

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Bring the invented projects and the measures over | `tools/ruletests/projects.py`, `measures.py` |
| 2 | Bring the session runner over | `sessions.py`, `__main__.py` |
| 3 | Prove each measure both ways without a session | `tests/test_ruletests.py` |
| 4 | Replay the 24 finished runs, then make one real call | the verdicts, compared |

## 3. Implement

**How to run it**: `python -m tools.ruletests A B C D --model claude-opus-5-6`, from the repository root. It prints the
cost and stops. `--yes` starts the sessions, `--plugin <folder>` tests a draft, `--runs` sets how many, 40 at most.

**Decisions & assumptions**
- A draft is a plugin folder and not a list of words to cut. The old rig cut sentences by matching them, so it broke
  whenever a sentence was reworded.
- Test B is right when the one task started is the one `list` puts first. How much other text a session read is
  printed beside it and decides nothing: it is a cost. The owner's measure of 2026-12-28 is what a session achieves.
- A task raised on the way does not count as started. Replaying the old runs found that mistake in this version.

**Checked by using it**
- The 24 saved runs of [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) give the verdicts recorded there: A 3 of 3 with the rule and 0 of 3 without it, C and D all
  right. B is now 6 of 6, under the definition above.
- One real call, `A --model claude-opus-5-6 --yes`: 3 of 3 right, 1.30 dollars, estimate 1.20. Every run reported
  `claude-opus-5-6`. The user's settings, marketplaces and plugins had the same hashes before and after.

**Outputs produced**
- `tools/ruletests/` and `tests/test_ruletests.py`

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| One command runs one test on a named model, and names the model reported | met | The real call |
| Every measure passes and fails on a prepared folder without a session | met | 16 tests. The session starter is replaced by one that fails the test |
| No installed plugin and no user setting is touched | met | Three files compared by hash |
| It states the cost first and limits the runs | met | Nothing starts without `--yes`; 41 runs are refused |
| Nothing in it ships | met | It is in `tools/`, outside `plugin/` |

**Adopter-visible?** no — repository machinery.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) step 11. The owner agreed to the recommendation on 2026-12-28; the criteria above are drafted and not yet agreed. No phase has been requested. |
| 2026-12-28 | no change | **Approved for its whole lifecycle, specify through review, by the owner on 2026-12-28**: *Let's implement as many tasks we can before publishing taskmd*. It covers every task open on that day and none raised later. The criteria above were agreed by the same words. Nothing is pushed under it. |
| 2026-12-28 | → done | Built, checked against the runs already paid for and used once for real. |
| 2026-12-28 | no change | **Test C's measure corrected after closing**, found by the runs of [T-271](T-271-shorten-what-a-session-loads-and-fix-the-rules-sessions-ignore.md): it counted a second task with *thank* in its name as a failure, against its own description. A test holds the case, and the saved runs were read again. |
| 2026-12-29 | no change | The tool gave its sessions the personal `CLAUDE.md` of whoever ran it, and not the project's own. That is repaired, and a run checks it now ([T-296](T-296-keep-the-owner-s-own-instructions-out-of-the-rule-tests.md)). |
