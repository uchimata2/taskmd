---
id: T-295
title: Review and enrich what taskmd shows on GitHub
type: deliverable
status: done
phase: review
parent: null
blocked_by: [T-294]
related: [T-079, T-296]
work_package: M7
owner: the project owner
business_value: high
effort: m
created: 2026-12-29
updated: 2026-12-29
adopter_visible: no
deliverables: []
---

# T-295 — Review and enrich what taskmd shows on GitHub

## 1. Specify

**Outcome**
Somebody who lands on taskmd's pages on GitHub understands in half a minute what it is and whether it is for them, sees it run, and can try
it.

**Why this one**
The owner asked for it on 2026-12-29: *Review the entire github pages of taskmd and enrich it as much as possible*, with the method of
[T-294](T-294-define-how-texts-for-strangers-are-written-and-tested.md).

**What is there**, read on 2026-12-29:

| Page | State |
| :--- | :--- |
| *About* | a description; no topics, no website |
| Preview image, which other sites show for a link | GitHub's own |
| README | 24 KB, no image. Installing starts in line 137 |
| Releases | eight, from 0.1.0 to 1.0.0 |
| Issues | one open, an adopter's report of 2026-08-15 |
| Wiki and projects | switched on. The wiki has no page, and no project belongs to this repository |
| Community profile | 42%: no contributing guide, no code of conduct, no templates for issues and pull requests |

**What four cold readers said about the README**

| | |
| :--- | :--- |
| Where they stopped, all four | *Which documents `check` reads*, which defends decisions about the validator before anything is installed |
| What they looked for, all four | real output of `list` and `context`, or an example project |
| Missing at the install steps | that Python is needed, and which version; whether a new session is needed; how to update and remove it |
| Words that stopped them | *the far end of every link*, *forward edge*, *binding*, *quarantined material*, and the ids of our tasks |
| Read as arguing | *a decision rather than a gap nobody noticed*; *a validator that cries wolf gets ignored* |
| Read as false | *no list can be wrong* |
| What put two of them off | *Four phases, mandatory however small the task* |
| What they liked | the start, and the table of what you say and what happens |

**Scope**
- In: every page in the table above
- In: a page for somebody who looks up what `check` reports, so that the README can lose it
- In: a small example project, because all four readers looked for one
- Out: the descriptions in the two manifests. They ship with the plugin and change with a release
- Out: what taskmd does. If a page is hard to write because the tool is hard to use, that is a task of its own

**Inputs**
- [`docs/WRITING.md`](../docs/WRITING.md), and [`docs/PUBLISHING.md`](../docs/PUBLISHING.md) §1 to §6
- The tests that read parts of the README: `tests/test_publishing.py` and `tests/test_cli.py`

**Acceptance criteria**
- [x] Each page in the table is changed, or is left as it is with a reason
- [x] Cold readers can say what it is, when not to use it, what they need and what they would see
- [x] Every output on a page was copied from a run of the released version
- [x] No fact of the old README is lost by accident: each is on a page, or left out on purpose
- [x] The owner has seen each public change before it was made
- [x] What the README quotes from a command is run and compared by a test, and so is the example

**Open questions**
- none. **How does the new README reach `master`?** Without a release, the owner decided on 2026-12-29, because nothing that an install copies has
  changed. [`docs/PUBLISHING.md`](../docs/PUBLISHING.md) §8 has the exception now.

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Measure what no page says: which Python, how to update and remove | the facts in section 3 |
| 2 | Make the example, by using taskmd on it | `examples/newsletter/` |
| 3 | Move what the README says about `check` to a page of its own, for a reader who looks something up | `docs/MESSAGES.md` |
| 4 | Move the way without the plugin to a page of its own | `docs/INSTALL.md` |
| 5 | Write the README anew, with output of the example | `README.md` |
| 6 | Let the tests follow the text that moved, and run what the README quotes | `tests/test_publishing.py`, `tests/test_cli.py`, `tests/test_runtime.py` |
| 7 | Draw a picture for the README and for the preview | `docs/images/` |
| 8 | Write what a contributor needs | `CONTRIBUTING.md`, `SECURITY.md`, `.github/` |
| 9 | Write the *About* line, the topics, and the words that close the issue | `docs/repo-description.txt`, and section 3 |
| 10 | Test the README on cold readers, two rounds, and the page about `check` on one | their answers in section 3 |
| 11 | Compare the old README with the new pages, fact by fact | the list in section 3 |
| 12 | Show the owner everything, and ask | their words, in the log |

**Nothing is pushed before step 12**, not even to `next`, because that branch is public too.

- Rejected: **a page made with GitHub Pages.** It would be a second front door to keep true, and nobody has asked for one.
- Rejected: **a picture of a terminal.** Its text is a copy of output that no test can compare. A code block can be.

## 3. Implement

**Decisions & assumptions**
- **The README is for somebody who has never heard of taskmd**, and went from 22.5 to 7.7 KB. Whoever looks something up has two pages of
  their own, `docs/MESSAGES.md` and `docs/INSTALL.md`. 2026-12-29
- **`docs/MESSAGES.md` holds every message of `check`**, 21 problems and 4 lines of advice, where the README had nine. A test compares both tables
  with the program. 2026-12-29
- **What the README quotes is run by a test** on `examples/newsletter`, and a test holds that the example has no problem. 2026-12-29
- **The two sessions the README tells about took place**, on 2026-12-29 with Sonnet, in folders of their own and without the owner's `CLAUDE.md`. The first
  got one sentence in an empty folder and was through after 13 seconds. The second worked on a copy of the example for 26. 2026-12-29
- **Python 3.12 to 3.14, because that is what was tried.** The whole suite passed with each. The syntax would do for 3.4, and older versions were not run. 2026-12-29
- **The releases stay as they are.** A dated public record is not rewritten
  ([T-133](T-133-decide-what-to-do-about-a-published-release-note-that-breaks-the-rule.md)). 2026-12-29
- **No code of conduct.** The usual text needs an address for complaints, and this repository names nobody. 2026-12-29
- **No website, no discussions.** There is nothing to link to that the page does not say, and an empty forum puts people off. 2026-12-29

**The cold readers**, two rounds of two and one for the page of messages, all started with `--safe-mode`:

| | README before | Round 1 | Round 2 |
| :--- | :--- | :--- | :--- |
| Where they stopped | the section on what `check` reads | before installing; at the four phases | before installing; at the four phases |
| When not to use it | not asked in this form | both right | both right |
| What they need, and what they would see | in part | both right | both right |
| Want to try it, 1 to 10 | 4 and 4 | 3 and 5 | 4 and 5 |

- *The number hardly moved, and what is behind it did.* Before, it was the text. Now both miss a sign that anybody else uses it. One wants to
  read what the plugin may touch before installing it, and the other does not want four phases for small tasks. The page says those two openly.
- *Repaired after round 1*: why the photos come first; who writes which file; what the commands may touch; what the table is; why files and not GitHub
  Issues; and a second session, which both had missed.
- *Repaired after round 2, and not read again*: *looks after the rest*, *while that's cheap* and *with a few hundred it can't*, which sounded like selling;
  *both conditions*; what a session costs that has nothing to do with tasks; and that every task has the four phases, under *The catch*.
- *Still open after round 2*: one reader wanted a whole task file on the page and not behind a link, and one asked whether Claude can turn a TODO.md into
  tasks. That was not tried.
- *The page of messages*: the reader knew for four lines what was wrong and what to do, and which of them fail a script. Seven sentences were made plainer.

**The old README against the new pages.** Left out on purpose, because it is a reason or a history and stands in the task it came from: how each check was found,
what was measured for it and what was rejected; how the output became the same on Windows and Linux. Left to the document that has it anyway: that phase
and status are two things, what ends a phase, and that a link is stored once (`METHOD.md`); the two estimated fields (`config.md`); the full list of what
taskmd is not (`SCOPE.md`). Moved: everything about `check`, the way without the plugin, and the times for more than 999 tasks. Corrected: *you type `taskmd`*. The
plugin gives it to Claude's shell and not to one's own terminal.

**What the owner was asked, word for word**, and said yes to on 2026-12-29

- *About*: the text in `docs/repo-description.txt`
- *Topics*: `claude-code`, `claude-code-plugin`, `claude`, `agent-skills`, `ai-agents`, `task-management`, `task-tracker`, `todo`, `project-management`,
  `productivity`, `markdown`, `plain-text`, `cli`, `python`
- *Switched off*: the wiki, which has no page, and the tab for projects, which has none
- *Switched on*: private reports of vulnerabilities, because `SECURITY.md` sends people there
- *Preview image*: `docs/images/taskmd.png`. GitHub takes it only in the settings of the repository, on the page
- *Issue 1*, to be closed with: *Everything in this report was settled in August 2026, and what it led to has been released since. Thank you, the row about wide
  tables became a check of its own. I'm closing it. If something from it is still open for you, a new issue is the best place.*
- *The way to `master`*, see section 1

**Published on 2026-12-29, and read back from GitHub**
- `master` and `next` at `a8b1dd1`, after the Linux job had passed on it. `plugin/` and the two manifests are those of `v1.0.0`.
- The *About* line is the text of the file, 14 topics are set, the wiki and the tab for projects are off, private reports are on, issue 1 is closed.
- All 26 links of the seven pages answer. The picture shows, the marks in the comments do not, and GitHub draws `problem.yml` as a form. Its
  overview of the community profile counts no form, and the interface lists none for two large projects that have some either.
- **One fault seen there**: GitHub lays its buttons for zooming over the last box of the diagram with the four phases. A list of four lines took its
  place. The owner said yes to `master` on 2026-12-29.

**Outputs produced**
- `README.md`, `CONTRIBUTING.md`, `SECURITY.md`, `docs/MESSAGES.md`, `docs/INSTALL.md`, `docs/repo-description.txt`
- `examples/newsletter/`, `docs/images/`, `.github/ISSUE_TEMPLATE/`, `.github/pull_request_template.md`
- the tests that follow the text, in `tests/test_publishing.py`, `tests/test_cli.py` and `tests/test_runtime.py`

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| Each page in the table is changed, or is left as it is with a reason | met | The preview image too. The owner uploaded it on 2026-12-29, and GitHub serves the same bytes as `docs/images/taskmd.png` |
| Cold readers can say what it is, when not to use it, what they need and what they would see | met | Both of round 2. The repairs after it were not read again |
| Every output on a page was copied from a run of the released version | met | A test runs them. `plugin/` is that of 1.0.0 |
| No fact of the old README is lost by accident | met | The comparison in section 3 |
| The owner has seen each public change before it was made | met | The log |
| What the README quotes from a command is run and compared by a test, and so is the example | met | `tests/test_publishing.py` |

**Child fix tasks raised**
- none. [T-297](T-297-do-not-take-a-command-in-a-table-for-a-document-of-the-same-name.md) was found on the way and stands alone

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-29 | → proposed | Raised on the owner's request, quoted in section 1. It waits for the method, because the owner said: *only then we can move on*. |
| 2026-12-29 | → in_progress | **The owner asked for it**: *Agree, start the pages. I start T-295 on all pages and show you drafts before anything goes public*. So specify, plan and implement run without a stop up to step 12. |
| 2026-12-29 | no change | Steps 1 to 11 of the plan are done, and nothing has been pushed. It waits for the owner, who sees the drafts now. [T-297](T-297-do-not-take-a-command-in-a-table-for-a-document-of-the-same-name.md) was found on the way. |
| 2026-12-29 | no change | **The owner said yes**: *Publish everything. Pages go to master without a release; settings change, issue 1 closes*, in answer to a question that named each of these. |
| 2026-12-29 | in_progress → review | Published and read back. It stays open for the preview image. |
| 2026-12-29 | review → done | **The owner**: *Picture uploaded. Do the T-296, then Push*, in answer to the question whether the four lines go to `master`. The image is there, and nothing else was open. |
