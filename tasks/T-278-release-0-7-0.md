---
id: T-278
title: Release 0.7.0
type: deliverable
status: done
phase: review
parent: null
blocked_by: []
related: [T-265, T-276, T-279]
work_package: M7
owner: the project owner
business_value: high
effort: s
created: 2026-12-28
updated: 2026-12-28
adopter_visible: no
deliverables: []
---

# T-278 — Release 0.7.0

## 1. Specify

**Outcome**
Version 0.7.0 is on `master` and tagged, with a release note, and an install from the marketplace gets it under that
number.

**Scope**
- In: everything on `next` since `v0.6.1`
- Out: publishing in Anthropic's directory, which is [T-265](T-265-verify-taskmd-reaches-the-community-catalog.md) and the owner's own click
- Out: the audit before 1.0.0, [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md)

**Acceptance criteria**
- [x] The number is raised once, in `plugin.json`
- [x] The suite passes on Windows and on Linux, and the pre-publish check prints only the accepted lines
- [x] An install from the branch reports 0.7.0 and works, before `master` moves
- [x] Every visible task that ships is in the note or waived by name
- [x] The owner said yes to the push of `master` and the tag
- [x] An install from the marketplace, after the push, reports 0.7.0

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Raise the number and write the note | `plugin.json`, and the note in section 3 |
| 2 | Run the checks, and install from `next` into a throwaway profile | the results |
| 3 | Ask the owner | their words, in the log |
| 4 | Merge `next` into `master`, tag, push both, publish the note | the release on GitHub |
| 5 | Install from the marketplace into a new throwaway profile | the version it reports |

## 3. Implement

**Decisions & assumptions**
- **0.7.0 and not 0.6.2**, because commands behave differently: `index` can fail, `check` prints less, and an argument a
  command does not take is refused.
- The note names no task that closed without a visible change. **Waived**: the author line that the plugin manifest gained.
- [T-271](T-271-shorten-what-a-session-loads-and-fix-the-rules-sessions-ignore.md) is in the note although the command of section 7 did not list it; [T-279](T-279-let-the-release-rule-see-a-task-whose-record-and-files-changed-in-different-commits.md) is about that.

**The release note**

> taskmd costs a session less to use. The shorter texts were tried in 36 fresh sessions on Claude Opus 5.6, Sonnet 5.6 and
> Fable 5.2 before they went in.
>
> **Before you update**
>
> - `taskmd index` now also checks the project, and exits 1 when it finds a problem. If you ran `index` and then `check`, run
>   `index` alone. A script that expects `index` always to succeed needs a look.
> - A clean `check` prints one line. Everything it used to print about what it read is behind `--counts`. Its exit codes have
>   not changed.
> - An argument that a command does not take is refused, where some were ignored: `index --classes`, for example, or a flag
>   where a `list` filter expects its value.
> - Your `.taskmd/config.md` needs no change. No setting was added.
>
> **New**
>
> - `taskmd context <id>` prints the whole task: its links in both directions, then its file.
> - `taskmd list --without <field>` selects the tasks that carry nothing in a field. It works in every shell, where an empty
>   value does not.
> - `taskmd list --sort <field>` puts one field first, such as a due date. A task without a value takes the earliest one among
>   the open tasks it holds up, marked with `*`.
> - A page that lists task ids on purpose is no longer reported as a second index once it holds
>   `<!-- taskmd:reader-table -->`.
> - `taskmd --version` prints the version and the folder of the copy that ran.
>
> **Less to read**
>
> - The skill, the method, the local-files binding and the text around the default settings are about a third as long. On
>   Opus 5.6 a test session loaded 25 KB of them instead of 53 KB.
> - The two rules a project copies into its own instruction file are shorter, and say how to let work run on without asking
>   each time. If you copied the old ones, they still hold.
> - One outside reader is now enough to check a small document.

**Checked so far**
- Two live projects with their own settings: `check` exits 0 under 0.6.1 and under this version, and the list of open tasks is
  identical.
- The suite passes on Windows, 411 tests, and the pre-publish check prints only the two accepted lines. The Linux job passed
  on every commit of `next` since the branch exists.
- **Installed from the branch into a throwaway profile**, with `uchimata2/taskmd#next` as the marketplace. Claude Code lists
  version 0.7.0, `taskmd --version` in the installed copy prints 0.7.0 and its folder, its `check` exits 0 on this
  repository, and every installed file is the one on `next`. The owner's own settings and plugins did not change.

**Released on 2026-12-28**
- Commit `37995b0`, after the Linux job passed on it. `master` and the tag `v0.7.0` were pushed in one step.
- The note is published at <https://github.com/uchimata2/taskmd/releases/tag/v0.7.0>, word for word the one above.
- **Installed from the marketplace into a new throwaway profile**, with no branch named: version 0.7.0, and all 29 files are
  those of the tag. The installed `check` exits 0 on this repository.
- The publishing tests had been skipped on Windows whenever `sh` was not on the path, which is so in PowerShell. Linux ran
  them each time. Before the release all 413 tests ran on Windows with `sh` available.

**Outputs produced**
- `plugin/.claude-plugin/plugin.json`, the tag, and the release on GitHub

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| The number is raised once, in `plugin.json` | met | No other shipped file holds it |
| The suite passes on both systems, and the pre-publish check prints only the accepted lines | met | 413 tests; two accepted lines |
| An install from the branch reports 0.7.0 and works, before `master` moves | met | Section 3 |
| Every visible task that ships is in the note or waived by name | met | Eight say `yes` in the list of [T-279](T-279-let-the-release-rule-see-a-task-whose-record-and-files-changed-in-different-commits.md), and each is in the note |
| The owner said yes to the push of `master` and the tag | met | The log |
| An install from the marketplace, after the push, reports 0.7.0 | met | Section 3 |

**What it does not show.** No session has worked with the plugin as installed this way. The 36 test sessions loaded the same
texts from a folder.

**Adopter-visible?** no — the note says what changed, and this record adds nothing to it.

**Child fix tasks raised**
- [T-279](T-279-let-the-release-rule-see-a-task-whose-record-and-files-changed-in-different-commits.md), closed before the release

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → in_progress | **Approved by the owner on 2026-12-28 up to the push of `master`**: *Push, then keep pushing: I push next now and after each finished task; master waits for your yes*, in answer to a plan that named the preparation of 0.7.0. |
| 2026-12-28 | no change | **The owner agreed to the release**: *Fix T-279 and then release*, in answer to the question whether to push 0.7.0 to the public `master` with its tag and publish the note. |
| 2026-12-28 | in_progress → done | Released, installed from the marketplace and checked. This closing is on `next`, because `master` moves only with a release. |
