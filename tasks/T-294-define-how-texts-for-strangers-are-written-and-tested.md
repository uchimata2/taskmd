---
id: T-294
title: Define how texts for strangers are written and tested
type: decision
status: done
phase: review
parent: null
blocked_by: []
related: [T-295, T-296, T-079]
work_package: M7
owner: the project owner
business_value: medium
effort: s
created: 2026-12-29
updated: 2026-12-29
adopter_visible: no
deliverables: 
  - docs/WRITING.md
  - docs/cold-reader-questions.txt
---

# T-294 — Define how texts for strangers are written and tested

## 1. Specify

**Outcome**
This repository says how a text for strangers is written and tested, so that a session can do it without asking and the owner agrees
with the way.

**Why this one**
The owner asked for the method they use for outward texts in another, private project, before the pages on GitHub are
reworked: *Please check it first, define the method here, and only then we can move on to the github.* Until now this repository had one
step, the humanizer, and a check for dashes.

**Scope**
- In: the method, for the texts that [`docs/PUBLISHING.md`](../docs/PUBLISHING.md) §1 covers
- Out: using it on those texts, which is [T-295](T-295-review-and-enrich-what-taskmd-shows-on-github.md)
- Out: the texts that agents read. They have their own measure

**Acceptance criteria**
- [x] The method says who the reader is, what the steps are, what the voice is and how a text is tested, each in a way that can be followed
- [x] What was not taken over from the other project is named, with the reason
- [x] The method was tried on a real text of this repository, and the result is here
- [x] The owner agrees with it

**Open questions**
- none

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Read the method where it is in use | the list in section 3 |
| 2 | Try its main step on the README as it is | what two readers said |
| 3 | Write the opening of the README anew in a scratch file, and test the old and the new one | the comparison in section 3 |
| 4 | Write the method down | `docs/WRITING.md`, `docs/cold-reader-questions.txt`, a pointer in `docs/PUBLISHING.md` §2 |
| 5 | Show the owner | their words, in the log |

## 3. Implement

**Taken over from the other project**: its guide wins over the humanizer; the concrete verb; *you* and contractions; the reason in a few words
and not the lesson; answer what the reader asks; no exact counts where the count is not the point; varied sentences and few
colons; no note of the author to the reader; the hidden joke; and the cold reader on a small model, with its open questions.

**Not taken over, and why**
- **Dashes.** Over there they are welcome. Here the owner decided on 2026-08-09 to cut them, and a test holds the rule.
- **The idiom of its field**, and vivid words at the cost of precision. That is right for a game. Here somebody acts on the text.
- **Selling the finished product.** It has an exception for pages from which people download, and this is such a page.
- **As many rounds of readers as it takes.** The guide shipped here says that going on until somebody agrees proves nothing. So two rounds.

**Decisions & assumptions**
- **A document of its own**, and not §2 of `PUBLISHING.md`. That one is read when something is published, and this one when something is
  written. §2 keeps the humanizer, and points here. 2026-12-29
- **The questions are a file**, because they are fed to the reader. In the document they would be a second copy. 2026-12-29
- **Where the maker speaks, it is *I*.** One person maintains this. No name is given, by [`docs/SCOPE.md`](../docs/SCOPE.md) §5. 2026-12-29

**The trial**, on 2026-12-29:
- *The README as it is, four readings.* All four stopped at the section on which documents `check` reads. All four looked for real output or an
  example project. None found at the install steps that Python is needed. They wanted to try it with 3, 4, 4 and 4 out of 10. The
  details are in [T-295](T-295-review-and-enrich-what-taskmd-shows-on-github.md).
- *Two of the four were not cold.* They were started in an empty folder with project settings only, and still had the owner's personal
  `CLAUDE.md`, which names taskmd. With `--safe-mode` the readers had nothing about the project. They saw the account's address and
  the path of the folder.
- *Two openings, two readers each*:

  | | As it is, 18 lines | Written anew |
  | :--- | :--- | :--- |
  | How does one task wait for another? | one could not say, one in part | both right |
  | When would you not use it? | neither could say | both right |
  | What do you need? | neither could say in full | both: Claude Code and Python 3 |
  | Scroll on, 1 to 10 | 5 and 6 | 6 and 7 |

- *What the new one got wrong*: *Now look at the photos* was read as real photos, and *proposed* in the output is not explained. The
  author had seen neither.

**What it does not show.** Four openings and two models are not many readers, and none of them is a person.

**Outputs produced**
- `docs/WRITING.md`, `docs/cold-reader-questions.txt`
- the first sentence of §2 in `docs/PUBLISHING.md`

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| Reader, steps, voice and test | met | §1 to §4 of `docs/WRITING.md` |
| What was not taken over is named | met | Section 3 |
| Tried on a real text | met | Section 3 |
| The owner agrees with it | met | The log |

**Child fix tasks raised**
- none. [T-296](T-296-keep-the-owner-s-own-instructions-out-of-the-rule-tests.md) was found on the way and stands alone

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-29 | → review | Raised and written on the owner's request, quoted in section 1. It ends here until the owner has said what they think of the method. |
| 2026-12-29 | review → done | **The owner agreed**: *Agree, start the pages. I start T-295 on all pages and show you drafts before anything goes public*. |
