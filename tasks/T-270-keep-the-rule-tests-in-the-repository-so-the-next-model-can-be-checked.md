---
id: T-270
title: Keep the rule tests in the repository so the next model can be checked
type: deliverable
status: proposed
phase: specify
parent: null
blocked_by: []
related: [T-269, T-213, T-240]
work_package: M7
owner: the project owner
business_value: high
effort: s
created: 2026-12-28
updated: 2026-12-28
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
- [ ] One command runs one test on a named model, and the output names the model each session reported
- [ ] Every measure is shown to pass and to fail on a prepared folder, without starting a session
- [ ] It touches no installed plugin and no user setting, shown by comparing them before and after
- [ ] It states what a run costs before it starts one, and has a limit on the number of runs
- [ ] Nothing in it ships to an adopter

**Open questions**
- none for the owner

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 |  |  |
| 2 |  |  |

## 3. Implement

**Decisions & assumptions**
- <decision — rationale — date>

**Outputs produced**
- `deliverables/...`

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
|  |  |  |

**Adopter-visible?** <yes or no - then set adopter_visible in the front matter, per the test in docs/PUBLISHING.md section 7>

**Child fix tasks raised**
- <T-NNN or "none">

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) step 11. The owner agreed to the recommendation on 2026-12-28; the criteria above are drafted and not yet agreed. No phase has been requested. |
