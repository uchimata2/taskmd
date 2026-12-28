---
id: T-276
title: Decide what an install between two releases is called
type: decision
status: done
phase: review
parent: null
blocked_by: []
related: [T-253, T-265]
work_package: M7
owner: the project owner
business_value: medium
effort: xs
created: 2026-12-28
updated: 2026-12-28
adopter_visible: no
deliverables: []
---

# T-276 — Decide what an install between two releases is called

## 1. Specify

**Outcome**
The project has decided what somebody gets, and which version it is called, when they install from the marketplace
while `master` is ahead of the last release.

**Why this one**
[T-253](T-253-exercise-the-plugin-install-route-against-a-published-release.md) ran the route on 2026-12-28. It installs the current `master` and calls it 0.6.1, although `plugin.json` and
`cli.py` differ from the tag `v0.6.1`. Two installs of different code then carry one version number, and
`claude plugin update` compares version numbers, so the older one is told it is up to date.

**Scope**
- In: one rule, and where it is written
- Out: the shared directory of Anthropic, which serves what passed its own check

**Inputs**
- `.claude-plugin/marketplace.json`, whose `source` is `./plugin`, so it names no release
- `docs/PUBLISHING.md` section 8, on when a version number is spent

**Acceptance criteria**
- [x] One of the routes below is chosen, with its reason
- [x] The chosen rule is written where somebody meets it before a push

**Open questions**
- Answered: the owner chose the first route on 2026-12-28. The other two are in section 3

## 2. Plan

Put the three routes to the owner with a recommendation, and write the chosen one where a push is prepared.

## 3. Implement

**Decision, by the owner on 2026-12-28: push `master` only together with a release.** It needs no code, and the number an
install carries is then always true. Its price is that unreleased work stays on another branch or on one machine.

Rejected:
- **Naming the release tag in `marketplace.json`.** `master` could then move freely, but the version number would be kept
  by hand in one more place.
- **Leaving it as it is.** Some installs would run unreleased code under an old number.

The rule is not enforced by a tool. Until the next release the published `master` still differs from the tag `v0.6.1`,
and that release ends it.

**Outputs produced**
- `docs/PUBLISHING.md`: the rule in section 8, and one line at the top of section 6, the check that is run before a push

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| One of the routes is chosen, with its reason | met | Section 3 |
| The rule is written where somebody meets it before a push | met | Section 6 opens with it, and `CLAUDE.md` sends a session there before it publishes |

**Adopter-visible?** no — it changes when this project pushes, and nothing in what is installed.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by [T-253](T-253-exercise-the-plugin-install-route-against-a-published-release.md), whose outcome was the route itself. Not started: no phase has been requested. |
| 2026-12-28 | proposed → done | **The owner agreed to the rule and to closing this**: *I add it to the publishing guide, close T-276 and commit locally, no push.* |
