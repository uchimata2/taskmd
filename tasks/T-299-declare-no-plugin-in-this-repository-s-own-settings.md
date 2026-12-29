---
id: T-299
title: Declare no plugin in this repository's own settings
type: fix
status: done
phase: review
parent: null
blocked_by: []
related: [T-003, T-052, T-067]
work_package: M7
owner: the project owner
business_value: medium
effort: xs
created: 2026-12-30
updated: 2026-12-30
adopter_visible: no
deliverables:
  - .gitignore
---

# T-299 — Declare no plugin in this repository's own settings

## 1. Specify

**Outcome**
Opening this repository installs nothing, and does not change where the user's own taskmd comes from.

**Why this one**
The owner on 2026-12-30: *I should have taskmd installed once for my user, not for each folder individually.* The tracked file `.claude/settings.json` enabled the plugin
from this folder, by [T-003](T-003-write-the-skill-that-teaches-the-agent-to-use-the-cl.md) D3. It had two effects:

- a second install, for this repository only, beside the one for the user
- **a switch for every project.** Claude Code keeps one source for each marketplace name. The user's settings name GitHub, and this file named the folder.
  While the folder was the source, a session in another project loaded the plugin from this working folder, unfinished changes included. A few sessions later the
  source was GitHub again, with nobody having asked for either.

**Acceptance criteria**
- [x] There is one install, the one for the user
- [x] A session started here leaves the source as the user's settings name it, and so does one elsewhere
- [x] `check` and the suite pass without the file

**Open questions**
- none

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Remove the install for the project, then the file | `.claude/settings.json` gone, `.gitignore` shorter |
| 2 | Start sessions here and elsewhere, and read what they load and what the registry says | section 3 |

## 3. Implement

**Decisions & assumptions**
- **The file goes, and is not left empty.** An empty one says nothing, and Claude Code writes into it whenever an install changes here
  ([T-067](T-067-prove-the-install-route-an-adopter-actually-takes.md) saw that too). 2026-12-30
- **What is given up**: a session here has the skill as it was released and not as it is in the tree. The commands are not affected, because they are run by
  path, as `CLAUDE.md` says. Whoever wants to try a changed skill starts a session with `claude --plugin-dir plugin`, as the rule tests do. 2026-12-30

**Every folder that Claude Code knows on this machine was searched**, 37 of them, and everything under the owner's work folder. This was the only separate install, and no
project holds a copy of the skill.

**Three new sessions after the change**, one after the other, read from each session's own first record and from the registry:

| Session | Loads | Registry |
| :--- | :--- | :--- |
| in this repository | the installed 1.0.1 | one install, for the user; source GitHub |
| in an empty folder | the installed 1.0.1 | the same |
| in this repository again | the installed 1.0.1 | the same |

**Outputs produced**
- `.gitignore`, and `.claude/settings.json` removed

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| There is one install, the one for the user | met | Section 3 |
| A session started here leaves the source as the user's settings name it, and so does one elsewhere | met | Section 3, in both orders |
| `check` and the suite pass without the file | met | 482 tests, and `check` exits 0 |

**Adopter-visible?** no: an install copies `plugin/` only.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-30 | → done | **The owner asked for it**: *Can you please fix if I had taskmd installed separately in any of my projects/repos?* All four phases in one session. |
