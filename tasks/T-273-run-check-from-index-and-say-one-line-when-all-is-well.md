---
id: T-273
title: Run check from index, and say one line when all is well
type: deliverable
status: proposed
phase: specify
parent: null
blocked_by: []
related: [T-269, T-271]
work_package: M7
owner: the project owner
business_value: high
effort: s
created: 2026-12-28
updated: 2026-12-28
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
- [ ] `index` exits non-zero on a planted problem and names it, and still writes the index
- [ ] A clean run prints one line, from both commands
- [ ] The full counts can still be had, and a reader is told how. A clean line must still say how many tasks it read
- [ ] Nothing that reads the old output breaks, shown by running it

**Open questions**
- none for the owner

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 |  |  |
| 2 |  |  |

## 3. Implement

**Decisions & assumptions**
- <decision — rationale — date>

**Outputs produced**
- `deliverables/...`

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
|  |  |  |

**Adopter-visible?** <yes or no - then set adopter_visible in the front matter, per the test in docs/PUBLISHING.md section 7>

**Child fix tasks raised**
- <T-NNN or "none">

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-28 | → proposed | Raised by [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) step 11. The owner agreed to the recommendation on 2026-12-28; the criteria above are drafted and not yet agreed. No phase has been requested. |
