---
id: T-246
title: Cut 1.0.0 once the audit's findings are applied
type: deliverable
status: done
phase: review
parent: null
blocked_by: [T-244, T-289]
related: [T-231, T-243, T-241, T-265]
work_package: M7
owner: the project owner
business_value: high
effort: m
created: 2026-08-23
updated: 2026-12-29
adopter_visible: no
deliverables:
  - plugin/.claude-plugin/plugin.json
---

# T-246 — Cut 1.0.0 once the audit's findings are applied

## 1. Specify

**Outcome**
A tagged and published `1.0.0` whose manifest, tag and release note agree, cut by
[`docs/PUBLISHING.md`](../docs/PUBLISHING.md), after
[T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md)
closes and its findings have been applied.

**Why this one**
The owner said on 2026-08-23, in the same breath as asking for the audit: *"After the audit and all
findings applied I want a v1.0.0 live."* This record exists so that wish is not held only in a survey
answer inside a closed exchange.

**That is exactly why [T-231](T-231-cut-the-next-release.md) was raised**, and the reason is worth
repeating rather than pointing at: on 2026-08-22 a survey of the open backlog found no task carried
the release the owner wanted, and the two things that had gone wrong at previous releases had both
gone wrong *around* the act rather than in it. An act with no record repeats them.

**What is already known and does not need rediscovering**
- **The `0.6.0` cut was stopped by its own release-note rule**, which found 78 unjudged tasks. What it
  cost is in [T-182](T-182-write-the-next-release-note-to-the-rule-and-say-what-it-caught.md).
- **That rule was changed twice since**, by [T-243](T-243-key-the-release-note-rule-on-what-the-release-ships-not-on-a-milestone-label.md) and by [T-279](T-279-let-the-release-rule-see-a-task-whose-record-and-files-changed-in-different-commits.md). The release of 0.7.0 ran it.
- **`master` moves only together with a release** ([T-276](T-276-decide-what-an-install-between-two-releases-is-called.md)), and work waits on the branch `next`. How 0.7.0 was released, step by
  step, is in [T-278](T-278-release-0-7-0.md): the checks on `next`, an install from the branch, one push for `master` and the tag, the note, and an
  install from the marketplace.
- **The proof run of §6 prints six lines of the fixture, and §6 says five.** The fixture is right, and [T-290](T-290-run-the-whole-test-suite-side-by-side-with-one-command.md) corrects the text. If that task is
  not done by then, six is no finding.
- **The audit is finished**, on 2026-12-29, and every finding is corrected on `next`. It examined 0.7.0, so users of 0.7.0 have all of them. Five are
  High, TM-01 to TM-04 and TM-52 in [the register](../docs/audits/2026-12-28-before-1-0-0.md), and they need to read about those in the note.
- **What changed after the paid rule tests** of [T-285](T-285-correct-six-sentences-that-send-a-session-the-wrong-way.md) is in `git diff --stat ded01fb HEAD -- plugin`. The only text there that
  ordinary task work loads is `local-markdown.md`. Section 3 of [T-292](T-292-correct-the-five-small-faults-that-grading-the-audit-found.md) and of [T-293](T-293-find-the-index-by-its-own-markers-and-say-exactly-which-notes-are-reported.md) say by how
  much it changed, and why the tests were not run again.
- **A push to `master` is also a new version for Anthropic's directory**, and [T-265](T-265-verify-taskmd-reaches-the-community-catalog.md) recommends to publish there after this release.
- **A release is not the last step of a release.** Whether `1.0.0` is verified from outside is a
  decision this record has to take, not inherit.

**Scope**
- In: the version bump to `1.0.0`, `docs/PUBLISHING.md` end to end, the tag and the published release
- In: whether `0.6.0`'s beta framing is stated anywhere at `1.0.0`, given that it was never put on the
  release page. **It is not**: the word is in no shipped file, nor in the README, the repository description or a
  manifest, searched on 2026-12-29. So there is nothing to take back
- In: what the cut was stopped for, or how *nothing* was checked
- Out: the audit and its findings. Those are
  [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md)
  and the records it raises
- Out: a promise about compatibility. The owner decided on 2026-12-29 that the note says nothing about one
- Out: anything a session may do unattended. Tagging and publishing are outward-facing and the
  owner's to authorise, as they were for `0.6.0`

**Inputs**
- [`docs/PUBLISHING.md`](../docs/PUBLISHING.md) — the procedure, §5's gate, §6's check, §7's rule
- [T-231](T-231-cut-the-next-release.md) — the last cut, its plan, and the two gates' real output
- [T-182](T-182-write-the-next-release-note-to-the-rule-and-say-what-it-caught.md) — the four
  behavioural claims that were false until they were run, and why a note is read back from where it
  lands

**Acceptance criteria**
- [x] The manifest version, the tag and the published release all name `1.0.0`
- [x] Every finding [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md)
      raised is closed, or is consciously carried with the reason named
- [x] §5's gate, §6's check and §7's rule were all run, and their output recorded
- [x] Every task that §7's rule marks `yes` is in the note or waived by name, and the note names the five High findings
- [x] Every statement of the note about what a command does was seen, on 0.7.0 and on this version
- [x] The suite passes on Windows with no test skipped for want of `sh`, and on Linux
- [x] An install from the branch `next` reports 1.0.0 and works, before `master` moves
- [x] The owner said yes to `master`, the tag and the note, after seeing the note
- [x] Whether `1.0.0` is verified from outside is decided and recorded either way
- [x] What the cut was stopped for is recorded, and if the answer is *nothing*, how that was checked

**Open questions**
- none. **Does a verification from outside follow this release?** No, the owner decided on 2026-12-29. Recommended was a test
  install from the marketplace as the last step of this task, as for 0.7.0. The other alternative was a task of its own, as
  [T-241](T-241-verify-the-published-0-6-0-from-outside-and-record-what-cannot-be-reached.md) was for 0.6.0. So the install
  from `next` is the last one anybody sees before a user's own, and what it cannot show is that the marketplace serves the same.

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Run each case the note will speak of on 0.7.0 and on this version | a table in section 3 |
| 2 | Raise the number | `plugin/.claude-plugin/plugin.json` |
| 3 | Write the note to §7, then to §2 | the note in section 3 |
| 4 | Run the suite and the checks of §5 to §7 | their output in section 3 |
| 5 | Push `next`, wait for the Linux job, and install from the branch into a throwaway profile | the version it reports, and a comparison of the files |
| 6 | Show the owner the note, and ask | their words, in the log |
| 7 | Move `master` to `next` and push it with the tag, publish the note, and read it back from its page | the release on GitHub |

**The comparison comes first**, because a statement that proves false changes the note, and one that shows a fault stops the
release. **The note is kept in section 3 only.** The file for `git tag -F` and `gh release --notes-file` is made from it by a
program, so it never crosses a shell and there is no second copy to correct.

## 3. Implement

**Decisions & assumptions**
- **The five High findings come first in the note**, because users of 0.7.0 have them and they are the reason to update. What can
  make a passing project fail comes second. 2026-12-29
- **The findings are not counted in the note.** A number of faults says how hard somebody looked, and a reader cannot use it.
  2026-12-29
- **Nothing is waived.** All thirteen tasks marked `yes` are in the note, some of them together in one line. 2026-12-29

**0.7.0 and this version, on the same files**, run on 2026-12-29 through `taskmd.cmd` of both:

| Case | 0.7.0 | This version |
| :--- | :--- | :--- |
| a byte-order mark, or an empty first line | not in `list`; `check` says `OK - 1 task(s)`, and there are two | in `list`; `OK - 2 task(s)` |
| no closing `---`, or no `id` in a file named like a task | not in `list`; `check` says OK | `NOT LOADED`, exit 1 |
| a file that is not UTF-8 | `list`, `check` and `index` end in a traceback that does not name it | `NOT LOADED` with its name, and `list` shows the others |
| no `status` | `1 active, 1 closed`, OK | the same count, and `NO STATUS`, exit 1 |
| the begin marker quoted above the index | the sentence behind it is gone after `index`; `check` says OK | the sentence is there |
| ` #` in a title | cut there | whole |
| a vertical bar in a title | `index` exits 1, `WIDE ROW` | exits 0 |
| the end marker in a title | `STALE INDEX` after each `index` | exits 0 |
| a field written twice, or a second parent | OK | `SECOND VALUE`, exit 1 |
| a parent with an open child | first in `list --open` | after its child, marked `child open` |
| a finished task with an open dependency | `blocked` is true in `--json` | false |
| a finished critical task that an open one of low value held up | the open one comes before one of medium value | after it |
| `list --open --closed` | prints nothing, exit 0 | refused, exit 2 |
| `check` started in `System32` | `OK - 0 task(s)` | `No taskmd project here`, exit 2 |
| `--without waiting_on`, default settings | `unknown filter` | works, and `context` shows the field |
| a project that copied the settings of 0.7.0 | OK | OK. `--without waiting_on` is refused, and the message says what to add |
| a clean project | OK | the same output |

Not run again here: the refused Windows commands, which a test of the suite runs under the policy `Restricted`
([T-281](T-281-make-the-documented-windows-commands-work-under-the-default-script-policy.md)), and the network folder
([T-288](T-288-stop-taskmd-cmd-from-checking-the-windows-folder-when-it-starts-on-a-network-path.md)).

**The release note**

<!-- note:begin -->
> Most of what changed since 0.7.0 comes from an audit of that version.
>
> **Five serious faults in 0.7.0, now corrected**
>
> - A task file could be missing from every list while `check` said `OK`. This happened when the file began with a byte-order
>   mark or an empty line, had no closing `---`, or was named like a task and had no `id`. The first two are now read as normal
>   tasks. The other two are reported as `NOT LOADED`.
> - One task file that was not saved as UTF-8 stopped every command with a Python error that did not name the file. It is now
>   reported by name, and the other tasks stay in view.
> - A task without a `status` counted as closed, and `check` said `OK`. It still counts as closed, but `check` reports it as
>   `NO STATUS`.
> - Windows with its default script policy refused the documented commands for a copied skill. The README and the skill now
>   give commands that run there.
> - `index` could delete text you had written above the index, if that text quoted the marker the index starts with.
>
> **Before you update**
>
> - `check` and `index` can fail on a project that passed before. Besides the two reports above there is `SECOND VALUE`, for a
>   field written twice or a second parent. Each line names the task or the file.
> - `taskmd list` puts a task with an open child behind everything you can start, and marks it `child open`. In 0.7.0,
>   `list --open --limit 1` could offer such a task as the next one.
> - `list --json` has a new key, `child_open`, and never calls a finished task `blocked`. A finished task no longer changes the
>   place of an open one.
> - `list` refuses `--open` together with `--closed`.
> - On Windows, a command started in the Windows folder stops and asks for `--root`. So does `taskmd.cmd` started from a
>   network folder. In 0.7.0 both could say `OK` about the wrong folder.
> - Your `.taskmd/config.md` needs no change.
>
> **New**
>
> - A task that waits for a person can say so in the field `waiting_on`, and `taskmd list --open --without waiting_on` leaves it
>   out. If your project has its own settings, add the field to `context_fields` first.
> - Titles appear as you wrote them. A ` #` used to cut the title off, and a `|` made `index` fail.
> - The method says which status to write when a phase begins, and which when it ends.
> - Setup starts with the choice of where your tasks are kept, and makes the task folder only if you need one. The binding for
>   GitHub issues shows the block of properties that an issue carries.
> - The procedure for an audit before a release is a little over a third of its old length.
> - Sentences in the skill, the method and the README that sent a reader the wrong way are corrected. The README's times for
>   large projects were measured again and are longer than it used to say.
<!-- note:end -->

**Where each task is in it**

| Task | In the note |
| :--- | :--- |
| [T-280](T-280-report-a-task-file-that-cannot-be-read-instead-of-dropping-it.md) | the first three faults |
| [T-281](T-281-make-the-documented-windows-commands-work-under-the-default-script-policy.md) | the fourth |
| [T-293](T-293-find-the-index-by-its-own-markers-and-say-exactly-which-notes-are-reported.md) | the fifth, and *sentences* |
| [T-282](T-282-say-which-status-to-write-when-and-how-to-wait-for-a-person.md) | `waiting_on`, and which status to write |
| [T-283](T-283-show-every-title-whole-in-the-list-and-in-the-index.md) | titles |
| [T-284](T-284-do-not-offer-a-task-that-only-waits-for-its-child-as-the-next-one.md) | `child open` |
| [T-285](T-285-correct-six-sentences-that-send-a-session-the-wrong-way.md) | setup, and *sentences* |
| [T-286](T-286-correct-the-small-findings-of-the-pre-1-0-0-audit.md) | `SECOND VALUE`, the refused pair, the place of an open task, the times |
| [T-287](T-287-shorten-the-pre-release-audit-and-apply-what-its-first-run-taught.md) | the audit procedure |
| [T-288](T-288-stop-taskmd-cmd-from-checking-the-windows-folder-when-it-starts-on-a-network-path.md) | the Windows folder |
| [T-289](T-289-judge-the-small-faults-that-two-fresh-readers-reported-in-the-shipped-texts.md) | a finished task is never `blocked`, and *sentences* |
| [T-291](T-291-correct-three-faults-that-the-reader-of-t-289-found-in-the-adoption-texts.md) | setup, and the block of an issue |
| [T-292](T-292-correct-the-five-small-faults-that-grading-the-audit-found.md) | titles, and *sentences* |

**The suite and the checks**, on 2026-12-29 with the number raised and the note written:

| What | Result |
| :--- | :--- |
| The suite on Windows, with Git's `bin` on the path | 9 modules, 461 tests, 0 skipped, 0 failed |
| §5, dashes in the covered texts | `4 file(s) covered`, nothing below it, exit 1, which is clean |
| §6, the leak check | 2 lines, both in T-085, which is the accepted set |
| §6 without its exclusion | those 2 and 6 of the fixture. §6 says five, and [T-290](T-290-run-the-whole-test-suite-side-by-side-with-one-command.md) corrects that |
| §7, what the note has to cover | 15 lines: 13 `yes`, 2 `no`, 0 `UNMARKED`. The 13 are those of the table above, compared by a program |
| The commits that changed `plugin/` since the tag | 12, and each belongs to one of the 13 tasks or to several |
| `claude plugin validate .` | passed, with no warning |

**What the cut was stopped for: nothing.** Shown by the table above: each check that can stop it was run, and §7 found no task that
nobody had judged. The cut of 0.6.0 was stopped by 78 of those.

**Installed from the branch into a throwaway profile**, on 2026-12-29, with `uchimata2/taskmd#next` as the marketplace, at commit
`6b164cc`:
- Claude Code lists `taskmd@taskmd`, version 1.0.0. `taskmd --version` of the installed copy prints 1.0.0 and its own folder.
- Its `check` exits 0 on this repository, 293 tasks. In a new project with an empty task folder, `index` and
  `list --open --without waiting_on` exit 0.
- All 29 installed files are those of the commit, compared by their git hashes, and there is no other file.
- The owner's own settings and plugin records did not change, compared by hash before and after.
- The Linux job passed on the same commit: 461 tests, 3 skipped. All three need Windows, and they ran there.

**What was not checked.** No session has worked with the plugin as installed this way. Nobody will look at the install from the
marketplace after the release, by the owner's decision in section 1.

**For step 7**: `master` can move forward to `next` without a merge commit, and no tag `v1` exists on GitHub. The tag's message is
`taskmd 1.0.0`, as for 0.7.0, and the page carries the note.

**Released on 2026-12-29**, step 7:
- `master` went from `37995b0` to `ccae681`, the commit the owner had been shown, in one push with the tag `v1.0.0`.
- The note is at <https://github.com/uchimata2/taskmd/releases/tag/v1.0.0>. Read back from there, it is the file that was
  sent, character for character, and that file has the words of the note above. **Its paragraphs are one line each**, as on the
  page of 0.7.0: GitHub shows a line break where a note has one, and the note above is wrapped.
- The Linux job passed on `master` as well.

**Outputs produced**
- `plugin/.claude-plugin/plugin.json`, the tag, and the release on GitHub

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| The manifest version, the tag and the published release all name `1.0.0` | met | Each read from GitHub after the push |
| Every finding T-244 raised is closed, or is consciously carried | met | 53 findings, and each names a task that is `done`. None was accepted as it was |
| §5's gate, §6's check and §7's rule were all run, and their output recorded | met | Section 3 |
| Every task that §7's rule marks `yes` is in the note or waived, and the note names the five High findings | met | 13 of 13, none waived. The five come first |
| Every statement of the note about what a command does was seen, on 0.7.0 and on this version | met | Section 3. Two were seen in earlier tasks and not again here: the refused Windows commands in T-281 and the network folder in T-288 |
| The suite passes on Windows with no test skipped for want of `sh`, and on Linux | met | 461 tests on both. Linux skipped the 3 that need Windows |
| An install from the branch `next` reports 1.0.0 and works, before `master` moves | met | Section 3 |
| The owner said yes to `master`, the tag and the note, after seeing the note | met | The log |
| Whether `1.0.0` is verified from outside is decided and recorded either way | met | It is not, by the owner's decision |
| What the cut was stopped for is recorded | met | Nothing, and section 3 says how that was checked |

**What it does not show.** That the marketplace serves what the branch served, and that a session works well with the installed
plugin. The first was left out by decision, the second was not among the criteria.

**Adopter-visible?** no: the note says what changed, and this record adds nothing to it.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-08-23 | → proposed | **Raised from the owner's answer of 2026-08-23**, which asked for the audit and said `1.0.0` should follow it once the findings are applied. **Raised now rather than when the audit closes**, for the reason [T-231](T-231-cut-the-next-release.md) records: a wanted release that no task carries is invisible to every view, and that is how the last one came to have no record until somebody swept the backlog looking. **`blocked_by` names the audit**, so the tool reports this held rather than a sentence here doing it. **Grouped under `M7`**, a label raised with this record: the digit-equals-version rule already carries two named exceptions, and this is a third — `M7` ships as `1.0.0`. Chosen over stretching `M6`, which closes on membership and would then never close. |
| 2026-12-28 | no change | Kept, agreed by the owner on 2026-12-28, on the list of [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) step 8. The order before it is [T-271](T-271-shorten-what-a-session-loads-and-fix-the-rules-sessions-ignore.md), then [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md) in its smaller form, then this |
| 2026-12-28 | no change | **The owner decided**: *We fix all issues before the release.* With the wish in section 1, *after the audit and all findings applied I want a v1.0.0 live*, the next release is this one, and there is none between 0.7.0 and it. If the owner wants another number, that is theirs to say when it is cut. |
| 2026-12-28 | no change | **Also blocked by [T-289](T-289-judge-the-small-faults-that-two-fresh-readers-reported-in-the-shipped-texts.md)**, on the owner's word of 2026-12-28, asked whether the release must wait for it: *Yes, it waits*. |
| 2026-12-29 | no change | **The owner asked for a handoff**: *write the handoff for T-246, the 1.0.0 release*. That names the task and the number. It is not a request for a phase, and not the yes for `master`, the tag or the note. On the same day the owner had closed the audit with the words *no release*. |
| 2026-12-29 | → in_progress | **The owner asked for the release**: *Let's do the v1.0.0*, and answered three questions. *How far may I go*: *Prepare everything*, which was described as raising the number, writing the note, running all checks, pushing `next` and installing from it, and then asking once. So specify, plan and implement run without a stop up to step 6, and the criteria are agreed by that request. *After 1.0.0 is public, how should we check that it works for a new user*: *No check*. *Should the note say something about a promise*: *Say nothing*. `master`, the tag and the published note still need a yes of their own. |
| 2026-12-29 | no change | Steps 1 to 5 of the plan are done, and nothing they found stands against the release. It waits for the owner's yes to `master`, the tag and the note. |
| 2026-12-29 | no change | **The owner said yes**: *Release 1.0.0. I push master and the tag, publish the note, and close T-246*, in answer to the question whether to move `master` to the current `next`, push the tag `v1.0.0` and publish the note, which stood above the question in full. |
| 2026-12-29 | in_progress → done | Released, read back and reviewed. This closing is on `next`, because `master` moves only with a release. |
