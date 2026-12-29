---
id: T-293
title: Find the index by its own markers, and say exactly which notes are reported
type: fix
status: done
phase: review
parent: T-244
blocked_by: []
related: [T-292, T-121]
work_package: M7
owner: the project owner
business_value: high
effort: s
created: 2026-12-28
updated: 2026-12-29
adopter_visible: yes
deliverables: []
---

# T-293 — Find the index by its own markers, and say exactly which notes are reported

## 1. Specify

**Outcome**
`index` never deletes or duplicates what somebody wrote around the index, and the sixth assumption of `local-markdown.md` is true of every note.

**Why this one**
Findings TM-52, High, and TM-53, Low, in [the register](../docs/audits/2026-12-28-before-1-0-0.md), each with its proof. The review of
[T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md) found them. The owner decided on 2026-12-28 that every finding is corrected before the release, so this task holds
T-244 open, and through it the release in [T-246](T-246-cut-1-0-0-once-the-audit-s-findings-are-applied.md).

**All four phases were asked for at once**, by the owner on 2026-12-29: *All of T-293, then close T-244 with the new wording; no release*. So that
request agrees to the criteria below. A push to `next` was part of the question. `master`, a tag and the release are not covered.

**One task for two remedies**, because both are small and one session does both.

**What to do about each is a guess until somebody tries it.** What was chosen instead is in section 2.

| Finding | A guess |
| :-- | :--- |
| TM-52 | a marker counts where it stands alone on its line, and only a file without such a pair is read as today. So a project whose marker shares a line keeps working, which is why [T-292](T-292-correct-the-five-small-faults-that-grading-the-audit-found.md) refused the plain form of this rule. Taking the last pair and not the first is no remedy: a marker quoted *below* the index does no harm today, and then it would |
| TM-53 | name the encoding beside the other notes that are reported, and say that a note with a fitting id is silent only if it has a status too |

**Scope**
- In: the two findings. Three places in `cli.py` look for the markers: `cmd_index`, `check_stale_index` and `check_duplicate_index`
- Out: the texts of the other assumptions

**Acceptance criteria**
- [x] With the begin marker, the end marker or both quoted above the index, and below it, `index` keeps every word outside the index, writes one index, and changes nothing at the second run
- [x] A file whose own marker shares a line with other text gives the same result as before
- [x] Each of the two has a test that fails on the version before it, where the program changed
- [x] Each kind of note that the sixth assumption names, and one it does not, was run and does what the sentence says
- [x] The record says by how much `local-markdown.md`, which sessions load, changed after the paid rule tests

**Open questions**
- none

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Look at how every version wrote the markers, and how they stand in real index files | the form of the rule, below |
| 2 | Write the tests for TM-52 and see them fail | `tests/test_cli.py` |
| 3 | Put the search for the index into one function, and use it in the three places | `cli.py` |
| 4 | Correct the sixth assumption, and run each kind of note against it | `local-markdown.md` |
| 5 | Run the version before and this one on real projects, on invented files with markers in unusual places, and on 999 tasks for the time | the evidence in section 3 |
| 6 | Write the outcomes into the register | the register, *What became of the small findings* |

**The form of TM-52**
- **The index begins at a begin marker that ends its line, and ends at the first end marker after it that starts its line.** `index` has written
  them so in every version, whatever else shares the line. A marker quoted in a sentence has text on that side.
- **A marker in a code block or a code span is quoted**, by the rule that the reader's mark and the links follow already.
- **Three things count, in this order**: an index with its generated heading; the same inside a code block; two markers with anything between them. The
  second is there because a code block that nobody closed would hide the index, and each run would write another one. The third is an index that
  somebody edited.
- Rejected: a marker that stands alone on its line, which was the guess in section 1. It needs the old rule as a fallback for a project whose marker
  shares a line, and that fallback deletes the quoted sentence in a file that has no index yet.
- Rejected: the last pair of markers. One quoted below the index does no harm today, and then it would.
- Rejected: refusing to write where a marker occurs twice. The person who wrote a true sentence would have to change it.

## 3. Implement

**Decisions & assumptions**, all of 2026-12-29
- **The generated heading is looked for first.** The plan had it as the exception, for an index inside a code block. 60,000 invented files showed 25 that
  this made worse than before: a code block that nobody closed above the index, and a quoted sample below it. So the order in section 2 was changed.
- **One case is left and accepted**: a file that holds no index yet, a code block that nobody closed, and a quoted sample after it. By Markdown's own rule
  that sample is then not in code, so it is taken for the index. The version before did the same.
- **Two markers that somebody put on one line, with nothing between them, are no longer a place for the index.** It is written at the end of the
  file instead, and nothing is lost. No text ever told anybody to do that.
- **The finding left something out.** With both markers quoted, `check` did say OK, and it also printed a line of advice, `DUPLICATE INDEX`. That line
  recommended to mark the file as one for a reader, which would have silenced it. The outcome in the register says so.

**Evidence**
- *The tests*: five new ones. On the version before, 18 cases in two of them fail: each of six ways to quote a marker, above an index and in a file without one. The
  cases that must not change passed before and pass now: a marker quoted below the index, one that shares its line, an index inside a code block
  and one whose heading was edited.
- *60,000 invented index files*, put together at random from quoted markers, code blocks, stray fences and titles with a marker in them. Right means
  that every word outside the index is kept, there is one index, and a second run changes nothing:

  | Files | Right before | Right now |
  | :-- | ---: | ---: |
  | without a stray fence, 40,000 | 8,317 | 40,000 |
  | with stray fences, 20,000 | 4,881 | 19,948 |

  No file that was right before is wrong now. The other 52 are the case accepted above.
- *Both versions on five real projects*, without writing: `list`, `list --json`, `check --counts` and the index they would write are the same on all five.
- *The sixth assumption*: 13 kinds of note were run, and each does what the sentence says. The two of TM-53 are among them.
- *Time*: `check` on 999 small tasks takes 0.60 seconds with both, the middle of five runs.

**A text that sessions load changed after the paid rule tests** of [T-285](T-285-correct-six-sentences-that-send-a-session-the-wrong-way.md). `local-markdown.md` grew from 7,273 to 7,297
characters, all in its sixth assumption. It tells a session to do nothing else than before, and the tests were not run again.

**Outputs produced**, in commit `cd774fb`
- `index_region` in `plugin/skills/taskmd/taskmd/cli.py`, which the three places now use
- the sixth assumption in `docs/bindings/local-markdown.md` of the same skill
- the class `OnlyTheIndexItselfIsRewritten` in `tests/test_cli.py`
- the outcome of each finding, in [the register](../docs/audits/2026-12-28-before-1-0-0.md) under *What became of the small findings*

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| With the begin marker, the end marker or both quoted above the index, and below it, `index` keeps every word outside the index, writes one index, and changes nothing at the second run | met | six ways to quote, each above, below and on both sides, in the tests. 40,000 of 40,000 invented files without a stray fence, and every one of those with a stray fence that holds an index. The case accepted in section 3 is a file without one |
| A file whose own marker shares a line with other text gives the same result as before | met | its test passes on both versions, and no invented file that was right before is wrong now |
| Each of the two has a test that fails on the version before it, where the program changed | met | 18 cases fail there for TM-52. For TM-53 only a text changed |
| Each kind of note that the sixth assumption names, and one it does not, was run and does what the sentence says | met | 13 kinds, five of which it does not name |
| The record says by how much `local-markdown.md`, which sessions load, changed after the paid rule tests | met | 24 characters, in section 3 |

**What this did not check**: a session that works with the changed sentence, and an index file that another tool writes to as well.

**Adopter-visible?** yes: `index` no longer deletes what stands above the index, and a sentence of the binding is exact.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by the review of [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md). No phase has been asked for, and the owner's leave to run the fixes through all four phases names T-280 to T-287 only |
| 2026-12-29 | proposed → in_progress | The owner asked for all four phases. What that covers is in section 1. |
| 2026-12-29 | in_progress → done | All four phases in one session, as the owner asked. Both findings are corrected. The guess for TM-52 was replaced by a rule taken from how `index` has always written its markers. |
