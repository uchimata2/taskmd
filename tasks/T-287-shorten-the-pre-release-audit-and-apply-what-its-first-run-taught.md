---
id: T-287
title: Shorten the pre-release audit and apply what its first run taught
type: deliverable
status: done
phase: review
parent: null
blocked_by: []
related: [T-244, T-256]
work_package: M7
owner: the project owner
business_value: low
effort: s
created: 2026-12-28
updated: 2026-12-28
deliverables: []
adopter_visible: yes
---

# T-287 — Shorten the pre-release audit and apply what its first run taught

## 1. Specify

**Outcome**
`pre-release-audit.md` is about a third as long, like the texts beside it, and says what running it showed.

**Why this one**
Judged in [the audit's document](../docs/audits/2026-12-28-before-1-0-0.md), *The method on trial*. It keeps its place: it is read only when somebody asks for such an audit, and three of its rules did the work of this one.

**Scope**
- In: what that section calls *applied*
- Out: what it refused, with the reason given there

**Acceptance criteria**
- [ ] Each change names what the run showed
- [ ] The rules on scope, coverage and severity keep their meaning
- [ ] TM-45, a pointer in this file, is gone

**Open questions**
- none

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | List what the section *The method on trial* applied and refused | the table in section 3 |
| 2 | Write the document anew, with the six numbered headings, because other records cite them by number | `pre-release-audit.md` |
| 3 | Let a reader who was not involved plan an invented audit from it | the result, in section 3 |

## 3. Implement

**Decisions & assumptions**
- **What changed, and what the run showed.** The run is in [the audit's document](../docs/audits/2026-12-28-before-1-0-0.md), *The method on trial*. 2026-12-28

  | Rule | Change | What the run showed |
  | :--- | :--- | :--- |
  | 1. Scope | Kept. *Instrument only* now says to try damaged input | Three of four High findings came from that grade, and the worst were cases nobody had written a check for |
  | 1. Aspects | Gone | The plan named four. No finding, and no place in the order, came from them |
  | 2. Coverage | Kept. A command assigns the items, and fails | Nothing was missed, and that could be checked. Two projects had typed the list by hand, and one lost four files |
  | 3. Cycles | *A session for each* is gone. *Start where you expect most* stays | Nine cycles fitted in one session. The engine came seventh and had most of the serious findings |
  | 3. The densest cycle twice | Now: examine again what a remedy changed | The plan had moved it into the grading, after the remedies |
  | 3. Who examines | New: not the author, and what a reader reports is a claim | Two fresh readers brought more than half of the findings, and each case was run before it was accepted |
  | 4. Severity | Kept. A task for each remedy, and not for each finding | 15 findings had 6 remedies |
  | 4. Threshold | New: *any contradiction* is too wide | 31 of 46 findings were Low |
  | 5 and 6 | Kept, shorter | Open until the remedies are graded, in cycle 10 |
  | The worked example | Gone | One table was enough for the plan |

- **Refused, as that section says**: naming a grade without members, telling aspects and stages apart, a worked display. A size for a cycle is not
  given. 2026-12-28
- **The figures stand in the text**, with one line that says where they come from, because a rule with its evidence is easier to refuse
  than one without. 2026-12-28

**Checked by using it**
- 11,371 bytes before, 4,249 after.
- A reader who had not seen it got this case, among nine others on other texts: an audit of about 40 items before a first release, by the
  person who wrote them, with 35 findings. The reader answered from the text alone: uninvolved readers examine; each item gets a grade and
  a cycle, and ends in one of three states; 35 findings get a document of their own, and the umbrella keeps the counts; a task for each
  remedy; every High closed, and every Medium closed or put off with a reason. That is what the rules say.
- The same reader found that *All of that document holds* was false, because three rules here differ from `audit.md` on purpose. The sentence
  now says so. Also corrected: the examination may end before the release checks, but it is the remedies that have to.

**Outputs produced**
- `plugin/skills/taskmd/docs/method/pre-release-audit.md`

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| Each change names what the run showed | met | The table in section 3, a line for each |
| The rules on scope, coverage and severity keep their meaning | met | Three grades, three states and three severities with the same duties. The reader gave back all of them |
| TM-45, a pointer in this file, is gone | met | The sentence that pointed to *Procedure* went with the aspects, and `check` finds no broken pointer |

**Adopter-visible?** yes: a shorter document, with two new rules.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by the audit, [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md). The remedy named here is a guess until somebody tries it. Not started: no phase has been requested. |
| 2026-12-28 | no change | **The owner allowed this task to run through all four phases without a stop**, together with the other fixes of the audit. What that covers, and what it does not, is in [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md) section 3. |
| 2026-12-28 | proposed → done | All four phases in one session, on the owner's request of 2026-12-28: *Do all S-sized tasks*. |
