---
id: T-298
title: Release 1.0.1
type: deliverable
status: done
phase: review
parent: null
blocked_by: [T-297]
related: [T-246]
work_package: M7
owner: the project owner
business_value: high
effort: s
created: 2026-12-29
updated: 2026-12-29
adopter_visible: no
deliverables:
  - plugin/.claude-plugin/plugin.json
---

# T-298 — Release 1.0.1

## 1. Specify

**Outcome**
Whoever installs or updates taskmd gets 1.0.1, with everything that was finished since 1.0.0, and no task is left open.

**Why this one**
The owner on 2026-12-29: *Fix what's wrong and let me know only when you need me. I want a clean and complete version released. Nothing less, nothing more.*
That is the yes to `master`, the tag and the published note, for this one release and without a question in between.

**Scope**
- In: what is on `next`: [T-297](T-297-do-not-take-a-command-in-a-table-for-a-document-of-the-same-name.md) is the only change that an install receives
- Out: anything new

**Acceptance criteria**
- [x] The manifest, the tag and the published release all name 1.0.1
- [x] The checks of [`docs/PUBLISHING.md`](../docs/PUBLISHING.md) §5 to §7 were run on the released commit, and the suite passes on Windows and Linux
- [x] Every statement of the note about what a command does was seen on 1.0.0 and on 1.0.1
- [x] An install from GitHub reports 1.0.1 and holds the files of the tag, before `master` moves and after it
- [x] No task is open

**Open questions**
- none

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Raise the number, write the note, try its statements on both versions | section 3 |
| 2 | Run the suite and the checks | their output in section 3 |
| 3 | Push `next`, wait for Linux, install from the branch | the version it reports |
| 4 | Push `master` with the tag, publish the note, read it back | the release on GitHub |
| 5 | Install from the marketplace, and update an install of 1.0.0 | what both report |

## 3. Implement

**Decisions & assumptions**
- **1.0.1 and not 1.1.0**: it corrects one line of output, and there is nothing to learn or to change. 2026-12-29

**The release note**

<!-- note:begin -->
> One small correction to `taskmd check`.
>
> It could print `SECTION REF` for a section that nobody had cited. In a project with a page `CHECK.md`, the command `check` in code with a section mark after it
> was taken for that page. The line was advice, so no `check` failed because of it.
>
> A page named without its ending now counts only in capitals or by an id, as in `METHOD` §4 or `T-045` §2. Links and file names with their ending count as before.
> If you cite a page in code, in small letters and without the ending, as in `handbook` §4, `check` no longer looks at it. Write `handbook.md` §4 instead.
>
> Nothing else that you install has changed. The pages on GitHub are new: [the README](https://github.com/uchimata2/taskmd#readme), and
> [every line that `check` can print, with what to do about it](https://github.com/uchimata2/taskmd/blob/master/docs/MESSAGES.md).
>
> To update, run `claude plugin marketplace update taskmd`, then `claude plugin update taskmd@taskmd`, and start a new session.
<!-- note:end -->

**Its statements on both versions**, each in a project of its own that has the page and not the section:

| In a task | 1.0.0 | 1.0.1 |
| :--- | :--- | :--- |
| the command `check` in code, and the mark in the next cell | `SECTION REF`, exit 0 | no line |
| a page in capitals or an id, in code and outside | `SECTION REF`, exit 0 | the same |
| `handbook.md` in code, or a link to it | `SECTION REF`, exit 0 | the same |
| `handbook` in code | `SECTION REF`, exit 0 | no line |

**The checks**, on `abcae53`, the released commit, or on its files right before it:

| What | Result |
| :--- | :--- |
| The suite on Windows | 482 found, 482 passed, 0 skipped |
| The Linux job, on `next` and on `master` | passed |
| §5, dashes in the covered texts | `19 file(s) covered`, nothing below it, exit 1, which is clean |
| §6, the leak check | 2 lines, both in T-085, which is the accepted set |
| §7, what the note has to cover | 7 lines: 1 `yes`, 6 `no`, 0 `UNMARKED`. The `yes` is T-297, and the note is about it |
| `claude plugin validate .` | passed |

**Released on 2026-12-29**
- `master` went from `6143fab` to `abcae53` in one push with the tag `v1.0.1`.
- The note is at <https://github.com/uchimata2/taskmd/releases/tag/v1.0.1>. Read back from there, it is the file that was sent. That file has the words of the
  note above, with each paragraph on one line.

**Installed into throwaway profiles**, from GitHub each time:

| How | Reports | Files |
| :--- | :--- | :--- |
| from the branch `next`, before `master` moved | 1.0.1 | the 29 of the commit, compared by their git hashes |
| fresh from the marketplace, after the release | 1.0.1 | the same 29 |
| 1.0.0 from the marketplace, then the two update commands of the note | `updated from 1.0.0 to 1.0.1` | the same 29 |

Each copy's own `check` exits 0 on this repository. The owner's settings and plugin records did not change, compared by hash.

**Outputs produced**
- `plugin/.claude-plugin/plugin.json`, the tag, and the release on GitHub

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| The manifest, the tag and the published release all name 1.0.1 | met | Each read from GitHub after the push |
| The checks of §5 to §7 were run on the released commit, and the suite passes on Windows and Linux | met | Section 3 |
| Every statement of the note about what a command does was seen on 1.0.0 and on 1.0.1 | met | Section 3 |
| An install from GitHub reports 1.0.1 and holds the files of the tag, before `master` moves and after it | met | Section 3, and the update from 1.0.0 as well |
| No task is open | met | This was the last one |

**Adopter-visible?** no: the note says what changed, and this record adds nothing to it.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-29 | → in_progress | **The owner asked for the release**, quoted in section 1. It covers all four phases, `master`, the tag and the note. |
| 2026-12-29 | in_progress → done | Released, installed, updated and read back. This closing goes to `master` too, by the second case of [`docs/PUBLISHING.md`](../docs/PUBLISHING.md) §8: an install stays the same. |
