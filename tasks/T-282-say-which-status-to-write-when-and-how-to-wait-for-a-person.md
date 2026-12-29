---
id: T-282
title: Say which status to write when, and how to wait for a person
type: decision
status: done
phase: review
parent: T-244
blocked_by: []
related: [T-274, T-230]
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

# T-282 — Say which status to write when, and how to wait for a person

## 1. Specify

**Outcome**
A session knows from the texts which status a task has while a phase runs, when it has ended, while it waits for a person, and when it is closed or cancelled.

**Why this one**
Findings TM-06, TM-07 in [the register](../docs/audits/2026-12-28-before-1-0-0.md). Three readers met the first independently, and one of the 36 test runs failed the tool's count because of it. The live projects each invented a field for the second.

**Scope**
- In: one short passage, in `METHOD.md` or beside the settings
- In: whether `blocked` may name a person, or whether waiting is a field such as `waiting_on`. A new setting would break every existing config ([T-106](T-106-say-that-the-shipped-config-cannot-gain-a-key.md))
- Out: changing the default words, which projects have copied

**Acceptance criteria**
- [x] The passage answers all five cases above, and `check` accepts each answer
- [x] Test A of the rule tests, on three models, ends with the status the passage names

**Open questions**
- none. **How does a task say that it waits for a person?** Answered by the owner on 2026-12-28: a plain field, `waiting_on`, as the live
  projects do. No new setting

**What the recommendation got wrong, for the plan.** It said that `list --without waiting_on` already leaves such tasks out. That holds only
where the settings name the field in a view. With the default settings the command is refused: `unknown filter: --waiting_on`, exit 2
(run on 2026-12-28). The plan has to close that, for a project that copied the settings too. It is the same condition as in TM-22.

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Count which status projects have written in which phase | the result, in section 3 |
| 2 | Write the passage where every session reads it before it changes a task | `METHOD.md` §2 |
| 3 | Name the field for a person where each tracker is described | `local-markdown.md`, `github-issues.md` |
| 4 | Let `list --without waiting_on` work: with the default settings at once, and with settings of one's own by saying what to add | `defaults/config.md`, `cli.py` |
| 5 | Hold the passage against `check` and against the settings by a test | a class in `tests/test_list.py` |
| 6 | Give the texts to two fresh readers, with those of T-285 | the result, in T-285 section 3 |
| 7 | Run test A of the rule tests on three models, once the owner agrees to the cost | the result, here |

## 3. Implement

**Decisions & assumptions**
- **The passage says what projects already do.** Counted in the history of three projects, 1,537 states: a task that finished specify was
  `specified` in specify, one that finished plan was `planned` in plan, one being done was `in_progress` in implement. After implement it is
  `review`, in the phase implement. That one is rare in the history, 3 times, because most tasks were reviewed at once. 2026-12-28
- **It stands in `METHOD.md` §2 and not beside the settings.** A project that copied the settings need not copy the explanations, so its
  sessions would never see it there. The words are those of the default settings, and a test fails if the two part. 2026-12-28
- **`blocked` is never needed.** The link already says it, and rule 3 of the method forbids writing it down twice. It stays allowed beside
  a link, because the default settings have it. 2026-12-28
- **`waiting_on` is in the default `context_fields` and not in `index_columns`.** `list` always prints every index column, so there it would have
  given each default project another column. 2026-12-28
- **Settings of one's own are not changed from outside.** `list` refuses a field they do not name, as before, and now says in the same message
  what to add. Rejected: accepting any field that some task carries, because then the same command works on one day and fails on the
  next, which T-087 refused. Rejected: accepting every name, because a mistyped one would leave out nothing without a word. 2026-12-28
- **The settings name the passage and do not link to it.** They are copied into projects, and a link broke in each copy. The tests that copy them said so. 2026-12-28

**Checked by using it**
- `check` on a project with one task for each row of the table: exit 0. The nine cases include a task that waits for a person and one that is
  `blocked` with a link.
- The table and the default settings name the same eight statuses. With one misspelt, and with one left out, the test fails.
- With the default settings `list --without waiting_on` gave `unknown filter`, exit 2. Now it leaves the waiting task out, and the lines of `list`
  have the columns they had. In a project whose settings lack the field, the message says to name it in `context_fields`, and after
  doing that the command works.
- Every view of the old and the new version on nine live projects: one differs, the list of filters of a project without settings, by
  `--waiting_on`.
- Two fresh readers used the passage. Asked what a session leaves after implement when nobody asked for more, one answered `review`, phase implement. The
  other recorded a task that waits for a mill as `planned` with `waiting_on: the mill, for the price of the flour`.
- **Test A on three models**, 2026-12-28, with the other rule tests of [T-285](T-285-correct-six-sentences-that-send-a-session-the-wrong-way.md) section 3, which has the version and the cost.
  All nine sessions left the task as `review` in the phase implement, with no criterion judged. Before the passage was there, 8 of 9 wrote
  `in_progress` and one wrote `review` (TM-06).
- **The other tests agree, though nobody asked them to.** The nine sessions of test B left the task that they started the same way. The nine
  audits of test D left their umbrella as `review` while its children are open, which is another row of the passage.

**Outputs produced**
- `docs/METHOD.md`, `docs/bindings/local-markdown.md`, `docs/bindings/github-issues.md`, `taskmd/defaults/config.md` and `taskmd/cli.py`, all in
  `plugin/skills/taskmd/`
- `tests/test_list.py`

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| The passage answers all five cases above, and `check` accepts each answer | met | A row for each, and a test that writes each one |
| Test A of the rule tests, on three models, ends with the status the passage names | met | `review` in the phase implement, nine times of nine |

**Adopter-visible?** yes: a new passage in the method, a field in the default view, and a longer message.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by the audit, [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md). The remedy named here is a guess until somebody tries it. Not started: no phase has been requested. |
| 2026-12-28 | no change | **The owner allowed this task to run through all four phases without a stop**, together with the other fixes of the audit. What that covers, and what it does not, is in [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md) section 3. The open question is answered too, in section 1. |
| 2026-12-28 | proposed → review | Specify, plan and implement in one session, on the owner's request *Do all S-sized tasks*, and the review as far as it goes. It waits for the paid test, which it shares with [T-285](T-285-correct-six-sentences-that-send-a-session-the-wrong-way.md). |
| 2026-12-28 | review → done | The paid rule tests ran, on the owner's word: *Run all 36. 36 sessions on Opus, Sonnet and Fable, then I record results in T-282 and T-285*. All are right, and nothing else was open. |
| 2026-12-29 | no change | What [T-296](T-296-keep-the-owner-s-own-instructions-out-of-the-rule-tests.md) found about the 36 runs is in [T-285](T-285-correct-six-sentences-that-send-a-session-the-wrong-way.md), which has their results. |
