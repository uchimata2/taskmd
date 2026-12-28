---
id: T-286
title: Correct the small findings of the audit before 1.0.0
type: fix
status: done
phase: review
parent: T-244
blocked_by: []
related: []
work_package: M7
owner: the project owner
business_value: medium
effort: m
created: 2026-12-28
updated: 2026-12-28
adopter_visible: yes
deliverables: []
---

# T-286 — Correct the small findings of the audit before 1.0.0

## 1. Specify

**Outcome**
Each Low finding of the audit is corrected, or accepted in the register with a reason and a date.

**Why this one**
Findings TM-16, TM-17, TM-18, TM-19, TM-20, TM-21, TM-22, TM-23, TM-24, TM-25, TM-26, TM-27, TM-28, TM-29, TM-30, TM-31, TM-32, TM-33, TM-34, TM-35, TM-36, TM-37, TM-38, TM-39, TM-40, TM-41, TM-42, TM-43, TM-44, TM-45, TM-46 in [the register](../docs/audits/2026-12-28-before-1-0-0.md). One task for all of them, because a record for each would cost more than the corrections.

**What changed after the register was written.** Tried again on 2026-12-28, after [T-281](T-281-make-the-documented-windows-commands-work-under-the-default-script-policy.md) to [T-285](T-285-correct-six-sentences-that-send-a-session-the-wrong-way.md) and [T-287](T-287-shorten-the-pre-release-audit-and-apply-what-its-first-run-taught.md):
- TM-45 is corrected. The pointer went when [T-287](T-287-shorten-the-pre-release-audit-and-apply-what-its-first-run-taught.md) shortened that document. The register still has to say so.
- TM-43 is not as described. `list --open --closed` does print: the flag that comes last wins, and nothing says so.
- TM-19 happens more often. The last column now also comes when a task has an open child ([T-284](T-284-do-not-offer-a-task-that-only-waits-for-its-child-as-the-next-one.md)).
- TM-22 is half done. The refusal now says what to add to the settings. The settings still state that condition for filters only.
- TM-17: without `schema.py` the copy stops with a Python traceback. Without `classes.py`, `version.py`, `__init__.py` or the launcher
  that was not used, `check` says OK.
- Two fresh readers met TM-17, TM-19, TM-26, TM-27, TM-31, TM-34, TM-36, TM-37, TM-39, TM-41 and TM-46 again, without knowing the
  register ([T-285](T-285-correct-six-sentences-that-send-a-session-the-wrong-way.md) section 3).
- [T-289](T-289-judge-the-small-faults-that-two-fresh-readers-reported-in-the-shipped-texts.md) has 19 more reports on the same files. One pass over each file can serve both.

**Scope**
- In: each finding listed above. Most are one sentence; TM-42, TM-43 and TM-44 are behaviour
- In: the two that quote numbers, which should be measured again or cut
- Out: anything found on the way, which is a new finding

**Acceptance criteria**
- [x] The register says for each one: corrected, with the commit, or accepted, with the reason
- [x] Texts that a session loads are changed before the paid test of T-285, or not until the next one
- [x] Each behaviour that changes has a test that fails on the version before it
- [x] The owner's own projects get the same answers before and after, or the difference is one of the findings

**Open questions**
- none

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Run every finding that a command can show against a frozen copy of the current version | the printed answers, before |
| 2 | Change the four behaviours: TM-29, TM-42, TM-43, TM-44, each with a test that fails first | `cli.py`, `schema.py`, tests, one fixture |
| 3 | Correct the sentences, one file at a time, together with the lines of [T-289](T-289-judge-the-small-faults-that-two-fresh-readers-reported-in-the-shipped-texts.md) on the same file | the texts under `plugin/`, and `README.md` |
| 4 | Measure the figures of TM-16 again, and cut those of TM-33 | `README.md`, `BINDING.md` |
| 5 | Run step 1 again on the new version, and `check` and `list` of both versions on the owner's projects | the printed answers, after |
| 6 | Write the outcome of each finding into the register | the register |

**The form of each remedy**
- **A sentence is corrected where the tool is right, and the tool where the sentence is right.** TM-42 and TM-43 are of the second kind.
- **TM-29 changes the tool too.** Better words in the message would still leave three lines for one wrong status, which `check` reports already.
- **TM-44 becomes one new class, `SECOND VALUE`**, for a second parent and for a field written twice. Two classes were refused: a second
  parent cannot occur on GitHub, a second value of a field can, and one class keeps the list in `github-issues.md` true as it is.
- **TM-19 and TM-20 stay as they behave.** An always present last column would change what every script reads today.

## 3. Implement

**Decisions & assumptions**, all of 2026-12-28
- **A finished task neither lends a value nor borrows one.** The finding names the first half only. The second is the same rule on the
  other end of the same link: `list --closed` ordered a finished task by the open one that it once blocked.
- **`SECOND VALUE` says that one of the two is used, and not which.** A list wins over a line, and between two lines the first wins.
  Nobody should have to know that.
- **A field written twice is reported even if both say the same.** The next edit changes one of them.
- **An unknown status is passed over by the slot check only.** `CLOSED PARENT` and `MISSING OUTPUT` print the status or the path as it is,
  and claim nothing false.
- **TM-39 and TM-46 were in the README too**, and are corrected there.
- **TM-16 was measured and not cut**, because somebody with 5000 tasks needs to know it. The text says which machine and which day.

**Evidence**
- *Tests first.* Of the nine new tests seven fail on the old program. The other two are controls and pass on both: an **open** task still
  lends its value, and `--open` given twice is no contradiction. With the change the whole suite passes: 454 tests, none skipped, which is
  the number that loading the modules gives.
- *Each finding that a command can show* was run on invented projects with both versions. The differences are the four behaviours and
  nothing else:

  | | Before | After |
  | :--- | :--- | :--- |
  | TM-29 | `VOCABULARY T-003.status is 'doing'` and two lines `ABANDONED SLOT` | the first line only |
  | TM-42 | a low task comes before a high one because of a critical task that is done | the high one comes first |
  | TM-43 | `list --open --closed`: exit 0, the closed ones | `--open and --closed cannot be given together. Without either, every task is listed`, exit 2 |
  | TM-44 | `OK - 7 task(s)` | `SECOND VALUE  T-003 names T-001, T-002 in 'parent', which holds one. Only T-001 is used`, exit 1 |

- *Both versions on eight real projects of the owner*, read-only: `check --counts` and `list --open` print the same on all eight.
  `list` and `list --closed` change the order of finished tasks on three. `SECOND VALUE` reports nothing there, so it is no new failure for them.
- *The figures of TM-16*, middle of three runs with the tasks of `tests/scale.py`, Python 3.12, Windows:

  | Tasks | `check` | `index` | `list` | `context` |
  | ---: | ---: | ---: | ---: | ---: |
  | 999 | 1.49 s | 1.52 s | 0.53 s | 0.47 s |
  | 2000 | 2.54 s | 2.65 s | 0.60 s | 0.59 s |
  | 5000 | 7.33 s | 6.39 s | 1.14 s | 1.07 s |

- *The texts* were given to a reader who was not involved, together with those of
  [T-289](T-289-judge-the-small-faults-that-two-fresh-readers-reported-in-the-shipped-texts.md). What came out is in its section 3.

**Outputs produced**
- the outcome of each finding, in [the register](../docs/audits/2026-12-28-before-1-0-0.md) under *What became of the small findings*
- `cli.py` and `schema.py` with the class `SECOND VALUE`, nine tests, and the fixture `broken-second-value`
- the corrected texts under `plugin/`, and `README.md`

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| The register says for each one: corrected, with the commit, or accepted, with the reason | met | 31 rows, compared by id with TM-16 to TM-46: none missing and none twice. One commit holds all of them, and it is named above the table |
| Texts that a session loads are changed before the paid test of T-285, or not until the next one | met | T-285 is still in review and its test has not run |
| Each behaviour that changes has a test that fails on the version before it | met | seven tests fail there: one for TM-29, two for TM-42, one for TM-43, one for TM-44, and two for line 19 of T-289 |
| The owner's own projects get the same answers before and after, or the difference is one of the findings | met | eight projects. The only difference is the order of finished tasks, which is TM-42 |

**What this did not check**: the texts on a session that does real work with them. That is the paid test of T-282 and T-285.

**Adopter-visible?** yes: `check` has a new problem, `SECOND VALUE`, `list` refuses `--open` with `--closed`, and finished tasks no longer lift others.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by the audit, [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md). The remedy named here is a guess until somebody tries it. Not started: no phase has been requested. |
| 2026-12-28 | no change | **The owner allowed this task to run through all four phases without a stop**, together with the other fixes of the audit. What that covers, and what it does not, is in [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md) section 3. |
| 2026-12-28 | no change | Section 1 says what the other fixes changed for these findings. The owner named this task and [T-289](T-289-judge-the-small-faults-that-two-fresh-readers-reported-in-the-shipped-texts.md) as the subject of the next session's handoff. |
| 2026-12-28 | proposed → done | All four phases in one session, as the owner allowed. The four behaviours are in the program and the other 27 findings in the texts, TM-45 among them, which was done already. |
