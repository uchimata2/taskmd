---
id: T-277
title: Let the command say which version and which copy answered
type: deliverable
status: done
phase: review
parent: null
blocked_by: []
related: [T-261, T-276]
work_package: M7
owner: the project owner
business_value: low
effort: xs
created: 2026-12-28
updated: 2026-12-28
adopter_visible: yes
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
- [x] It prints the version in `plugin.json` and the folder, from both launchers and from any directory
- [x] In a copied skill it prints the folder, and says that the version is not known there
- [x] It works in a project whose config is broken, because that is when somebody asks

**Open questions**
- none

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Read the number from the manifest and name the folder | `taskmd/version.py` |
| 2 | Answer before the project and its settings are looked for | `main` in `cli.py` |
| 3 | Run it through every launcher from a folder that is no project | a test |

## 3. Implement

**Decisions & assumptions**
- It is a question of its own and not a switch, so `check --version` is refused like any unknown argument.
- The number is read from `plugin.json` each time. A copied skill has none, and says that the version is not known.
- A manifest with another name gives no number. A skill copied into another plugin would otherwise report that plugin's.
- The folder is the skill's, where the launchers are.

**Checked by using it**
- `taskmd --version` printed `taskmd 0.6.1` and this checkout's skill folder, with exit 0. It is 0.6.1 until the release raises it.

**Outputs produced**
- `plugin/skills/taskmd/taskmd/version.py`, `cli.py`, `README.md`, `tests/test_cli.py`, `tests/test_runtime.py`

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| It prints the version and the folder, from both launchers and any directory | met | A test runs every entry point that the machine can run, from an empty folder |
| In a copied skill it prints the folder and says that the version is not known | met | A test, and two more for a manifest that is another plugin's or cannot be read |
| It works in a project whose config is broken | met | A test: `check` exits 2 there and `--version` exits 0 |

**Adopter-visible?** yes — a new command-line flag.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by [T-261](T-261-triage-the-claimai-adopter-report.md), which accepted the third request of finding `002`. Not started: no phase has been requested. |
| 2026-12-28 | proposed → done | **Approved by the owner on 2026-12-28**, for this task and the preparation of the next release on the branch `next`: *Push, then keep pushing*, in answer to a plan that named both. |
