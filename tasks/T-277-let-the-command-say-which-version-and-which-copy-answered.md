---
id: T-277
title: Let the command say which version and which copy answered
type: deliverable
status: proposed
phase: specify
parent: null
blocked_by: []
related: [T-261, T-276]
work_package: M7
owner: the project owner
business_value: low
effort: xs
created: 2026-12-28
updated: 2026-12-28
deliverables: []
---

# T-277 — Let the command say which version and which copy answered

## 1. Specify

**Outcome**
`taskmd --version` prints the version and the folder of the copy that ran.

**Why this one**
Accepted from [an outside report](../docs/adopter-reports/claimai/002-the-cli-is-unreachable-when-taskmd-is-installed-as-a-plugin.md)
by [T-261](T-261-triage-the-claimai-adopter-report.md). The plugin cache keeps every version it installed, and today nothing says which one just ran:
`taskmd --version` prints the usage line and exits 2.

**Scope**
- In: the flag, and what it says for a copied skill, which has no `plugin.json` beside it
- Out: a second home for the version number. `plugin.json` is the one that exists

**Inputs**
- `plugin/.claude-plugin/plugin.json` and `plugin/skills/taskmd/taskmd/cli.py`

**Acceptance criteria**
- [ ] It prints the version in `plugin.json` and the folder, from both launchers and from any directory
- [ ] In a copied skill it prints the folder, and says that the version is not known there
- [ ] It works in a project whose config is broken, because that is when somebody asks

**Open questions**
- none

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
| 2026-12-28 | → proposed | Raised by [T-261](T-261-triage-the-claimai-adopter-report.md), which accepted the third request of finding `002`. Not started: no phase has been requested. |
