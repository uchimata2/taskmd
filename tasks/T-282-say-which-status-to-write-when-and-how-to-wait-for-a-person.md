---
id: T-282
title: Say which status to write when, and how to wait for a person
type: decision
status: proposed
phase: specify
parent: T-244
blocked_by: []
related: [T-274, T-230]
work_package: M7
owner: the project owner
business_value: high
effort: s
created: 2026-12-28
updated: 2026-12-28
deliverables: []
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
- [ ] The passage answers all five cases above, and `check` accepts each answer
- [ ] Test A of the rule tests, on three models, ends with the status the passage names

**Open questions**
- none. **How does a task say that it waits for a person?** Answered by the owner on 2026-12-28: a plain field, `waiting_on`, as the live
  projects do. No new setting

**What the recommendation got wrong, for the plan.** It said that `list --without waiting_on` already leaves such tasks out. That holds only
where the settings name the field in a view. With the default settings the command is refused: `unknown filter: --waiting_on`, exit 2
(run on 2026-12-28). The plan has to close that, for a project that copied the settings too. It is the same condition as in TM-22.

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
| 2026-12-28 | → proposed | Raised by the audit, [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md). The remedy named here is a guess until somebody tries it. Not started: no phase has been requested. |
| 2026-12-28 | no change | **The owner allowed this task to run through all four phases without a stop**, together with the other fixes of the audit. What that covers, and what it does not, is in [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md) section 3. The open question is answered too, in section 1. |
