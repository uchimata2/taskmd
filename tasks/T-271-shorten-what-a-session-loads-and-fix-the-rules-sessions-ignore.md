---
id: T-271
title: Shorten what a session loads, and fix the rules sessions ignore
type: deliverable
status: proposed
phase: specify
parent: null
blocked_by: [T-270, T-272, T-273]
related: [T-269, T-268, T-260, T-274]
work_package: M7
owner: the project owner
business_value: critical
effort: l
created: 2026-12-28
updated: 2026-12-28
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
