---
id: T-276
title: Decide what an install between two releases is called
type: decision
status: proposed
phase: specify
parent: null
blocked_by: []
related: [T-253, T-265]
work_package: M7
owner: the project owner
business_value: medium
effort: xs
created: 2026-12-28
updated: 2026-12-28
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
- [ ] One of the routes below is chosen, with its reason
- [ ] The chosen rule is written where somebody meets it before a push

**Open questions**
- **Which route?** — the project owner. **Recommendation: push `master` only together with a release**, and keep
  unreleased work on a branch. It needs no code and no second copy of the version number. The alternatives: name
  the release tag in `marketplace.json`, which writes the version a third time; or leave it as it is, and accept
  that an install between two releases is unreleased code under an old number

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
| 2026-12-28 | → proposed | Raised by [T-253](T-253-exercise-the-plugin-install-route-against-a-published-release.md), whose outcome was the route itself. Not started: no phase has been requested. |
