---
id: T-273
title: Run check from index, and say one line when all is well
type: deliverable
status: done
phase: review
parent: null
blocked_by: []
related: [T-269, T-271]
work_package: M7
owner: the project owner
business_value: high
effort: s
created: 2026-12-28
updated: 2026-12-28
adopter_visible: yes
deliverables: []
---

# T-273 — Run check from index, and say one line when all is well

## 1. Specify

**Outcome**
After a write a session runs one command. It rebuilds the index and reports every problem, and when there is none
it prints one short line.

**Why this one**
The owner agreed to it on 2026-12-28. In the first live project of [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) 1025 commands ran `index` and
`check` together. A clean `check` prints 582 characters there, and it ran 1278 times.

**Scope**
- In: `index` reporting what `check` reports, with the same exit code
- In: the clean output. The counts and the *Scope* lines stay available to somebody who asks for them
- In: the line about section references that could not be resolved. Here it counts 3,104 of 4,607 on every run,
  and nobody can act on it
- Out: removing `check`. A gate has to be able to ask without writing

**Inputs**
- `docs/PUBLISHING.md` and `.github/`, which may read the present output or exit codes

**Acceptance criteria**
- [x] `index` exits non-zero on a planted problem and names it, and still writes the index
- [x] A clean run prints one line, from both commands
- [x] The full counts can still be had, and a reader is told how. A clean line must still say how many tasks it read
- [x] Nothing that reads the old output breaks, shown by running it

**Open questions**
- none for the owner

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Split running the checks from printing them | `run_checks` and `report` in `cli.py` |
| 2 | Let `index` report through the same function | one report, two commands |
| 3 | Move the counts behind a switch | `--counts` on both |
| 4 | Correct every text that quotes the old output | README, binding, `HANDOFF.md`, default config |

## 3. Implement

**Decisions & assumptions**
- `index` writes first, runs the project's own `after_write` command second and reports third, so the report covers
  what that command changed. The exit code is the worse of the two.
- `--counts` prints what every run used to print. Rejected: dropping the counts, because they are how somebody sees
  that a scan got smaller. Advisory lines still always print.
- The note that no task file was read prints without the switch. A project whose tasks moved elsewhere would
  otherwise see one clean line about nothing.
- **A switch a command does not take is now refused with exit 2.** It used to be ignored in silence, so
  `index --counts` would have looked as if it worked.
- **What this changes for a script**: `index` can now exit 1. It did not fail before on a project with problems.

**Checked by using it**
- On this repository: `OK - 275 task(s); structure and references only, not whether a spec or an outcome is good`
- Three fresh sessions ended their writes with `index` alone, and none ran `check` after it.
- Two files with one id: `index` prints `DUPLICATE ID` and exits 1, in the command that ends the write.

**Outputs produced**
- `plugin/skills/taskmd/taskmd/cli.py`, the texts of step 4, `tests/test_cli.py`

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| `index` exits non-zero on a planted problem, names it and still writes | met | A test, with a status outside the vocabulary |
| A clean run is one line from both commands | met | A test counts the lines |
| The counts can still be had, and the clean line says how many tasks it read | met | `--counts`, named by `--help` and in the binding |
| Nothing that reads the old output breaks | met | The workflow runs the test suite and reads no output. 28 tests read the counts and now ask for them. The README sample is compared with a real run |

**Adopter-visible?** yes — both commands print and exit differently.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) step 11. The owner agreed to the recommendation on 2026-12-28; the criteria above are drafted and not yet agreed. No phase has been requested. |
| 2026-12-28 | no change | **Approved for its whole lifecycle, specify through review, by the owner on 2026-12-28**: *Let's implement as many tasks we can before publishing taskmd*. It covers every task open on that day and none raised later. The criteria above were agreed by the same words. Nothing is pushed under it. |
| 2026-12-28 | → done | Built, used and judged in one session. |
