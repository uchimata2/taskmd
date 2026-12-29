---
id: T-244
title: Audit everything 1.0.0 will ship, and review the audit method while using it
type: audit
status: done
phase: review
parent: null
blocked_by: [T-243, T-245, T-250, T-255, T-271]
related: [T-223, T-231, T-152, T-254, T-256, T-269]
work_package: M7
owner: the project owner
business_value: critical
effort: xl
created: 2026-08-23
updated: 2026-12-29
adopter_visible: no
deliverables: []
---

# T-244 — Audit everything 1.0.0 will ship, and review the audit method while using it

## 1. Specify

**Made smaller on 2026-12-28, agreed by the owner** on the list of [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) step 8, after the texts it reads were cut to a third
([T-271](T-271-shorten-what-a-session-loads-and-fix-the-rules-sessions-ignore.md)). §2 was cut again on that day, under these limits: what the 36 test sessions show is not examined a second time; the
subject is what ships after the shortening; the five observations of [T-256](T-256-improve-the-pre-release-audit-method-from-what-its-first-run-teaches.md) are each applied or refused here; and whether the
pre-release audit document still ships is decided here.

**Outcome**
Everything `1.0.0` will ship has been examined, every item in scope ends in exactly one
of the three states [`pre-release-audit`](../plugin/skills/taskmd/docs/method/pre-release-audit.md) §2
names, and the findings are ranked and raised. Second, a recorded judgement on **the audit method
itself**, which has never been run.

**The subject is the working tree, not the `v0.6.0` tag** — the owner's instruction of 2026-08-23,
recorded in the Log. The tag was §1's original subject and the tree has moved past it in files an
install copies, so the two are different sets. The plan pins which commit the first pass reads and
says how the subject moving under the audit is handled.

**Why this one**
The owner asked for it on 2026-08-23, immediately after `v0.6.0` was published, and set the frame:

- **`0.6.0` is a beta, or a release candidate.** It is published and it is the latest release on
  GitHub, which the owner chose on 2026-08-23 over flagging it a prerelease, because that would show
  `v0.5.0` as latest and point a visitor at older software. The beta framing lives here and in the
  backlog rather than on the release page.
- **`1.0.0` follows this audit and the application of its findings**, and is carried by
  [T-246](T-246-cut-1-0-0-once-the-audit-s-findings-are-applied.md), which is blocked by this record.
- **The audit machinery is under review at the same time as the subject.** This is its first run.
  [T-223](T-223-ship-the-pre-release-audit-as-a-method-document.md) shipped
  `pre-release-audit.md` to every adopter on the strength of one project's practice and no execution,
  so the document is currently a claim. This record is the case that tests it.

**Two things this repository already knows about auditing itself, and neither is optional here**

- **A finding is never fixed where it is found** ([`METHOD.md`](../plugin/skills/taskmd/docs/METHOD.md)
  §5). The temptation is highest in an audit whose findings are small.
- **Coverage is a partition, and it fails** (§2 of the method). An item in none of the three states is
  a gap in the audit, not a clean item. A summary that merges denominators re-creates the blindness
  it was built to show, so each cycle reports its own.

**Scope**
- In: everything inside `plugin/`, which is exactly what an install copies
  ([T-053](T-053-decide-the-plugin-s-boundary-and-what-its-skill-may-p.md)), graded per §1 of the
  method rather than trimmed
- In: `README.md`, the repository description, both manifests and `LICENSE`, which are what a stranger
  reads before installing. `LICENSE` is named here because the plan had to assign every item to a
  cycle and this clause's own test — *what a stranger reads before installing* — answers for it; it is
  this bullet applied, not a widening of it
- In: **a judgement on the method document itself** — which of its six rules earned their place on a
  real run, which were dead weight, and which were missing. Recorded either way, including *it worked
  as written*
- In: the §6 grading pass, run **after** the remedies exist rather than at ranking time
- Out: applying the findings. Each becomes its own record, per METHOD §5
- Out: cutting `1.0.0`. That is [T-246](T-246-cut-1-0-0-once-the-audit-s-findings-are-applied.md)
- Out: this repository's own tests, backlog and instruction files, except where a finding about the
  shipped product traces back into them

**Inputs**
- [`pre-release-audit`](../plugin/skills/taskmd/docs/method/pre-release-audit.md) — the six rules, and
  the subject of the second half of this record
- [`audit`](../plugin/skills/taskmd/docs/method/audit.md) — the ordinary procedure the above extends
- [T-152](T-152-audit-what-this-repository-costs-a-session-on-every-turn.md) — the last audit this
  project ran, for what its findings looked like and how they were raised

**Acceptance criteria**
- [x] The scope is graded, the aspects are named in the plan, and every item in scope ends in exactly
      one of §2's three states
- [x] Each cycle reports its own coverage, and no cycle's denominator is merged into another's
- [x] Every actionable finding has a severity that obliges something, a row and an id of its own in the register, and a task
      that carries it. *As first written: "Every actionable finding has a severity that obliges something, and a record of its own".
      Changed with the owner's agreement on 2026-12-29, for the reason in section 4*
- [x] The §6 grading pass has been run after the remedies exist, and names at least one prediction
      that was wrong or says honestly that none was
- [x] The record says which of the method's six rules earned their place, which did not, and what was
      missing — including *nothing was missing*, stated plainly
- [x] Any change the method needs is a separate task, not an edit made here

**Open questions**
- ~~**How many cycles, and which subjects?**~~ — answered in §2 on 2026-08-23: eight cycles over 32
  items, under four aspects. The subject question §1 could not settle was answered by the owner the
  same day and is recorded in the Log.

## 2. Plan

**The subject is what `v0.7.0` installs, and what a stranger reads before installing it**: the 29 files under `plugin/`,
`README.md`, `LICENSE`, `.claude-plugin/marketplace.json`, and the GitHub description. 33 items, read at `285f538`, where
`plugin/` is the same as at the tag. `python tools/audit_cycles.py --plan` prints which item belongs to which cycle, and
fails if one belongs to none.

### What counts as a finding, fixed before looking

1. **A claim about the product that running it contradicts**: a count, a command, an exit code, a described behaviour.
2. **An instruction an adopter cannot follow as written**, with only what is installed or on the landing page.
3. **Two shipped statements that contradict each other**, where a reader cannot tell which is true.
4. **A breach of a publishing constraint** ([`docs/SCOPE.md`](../docs/SCOPE.md) §5).
5. **A pointer that does not resolve** for somebody who has only what is installed.

Taste, length, wording and disagreement with a rule are not findings. Every finding carries the command or the two quotes
that prove it.

### The cycles

Each has its own denominator, and none is merged with another. The aspects: **A** it runs, **B** it is true about itself,
**C** a stranger can follow it, **D** it agrees with itself.

| # | Subject | Asp | How it is examined | Status |
| :-- | :--- | :-: | :--- | :--- |
| 1 | The entry points | A | Run from the copy that the marketplace installed, and from a copied skill, in three shells, from folders with a space in the name, inside and outside a project | done |
| 2 | The landing surface | B | Every claim that can be run is run | done |
| 3 | The adoption path | C | One fresh reader sets up an invented project with the installed copy only. The author of these texts cannot judge them | done |
| 4 | The bindings and their contract | D | Read, against the shorter method and binding. `github-issues.md` and `BINDING.md` were not shortened, so they may cite what is gone. What can be run without a live repository is run | done |
| 5, 6 | The method and its supporting documents | D | One fresh reader looks for contradictions and dead pointers. That sessions can work with them is what the 36 runs showed, and is not asked again | done |
| 7 | The engine | A | Not read. Every class that `check` reports is made to fire once, and each command is run on input that is damaged or unusual | done |
| 8 | `pre-release-audit.md` | B | Against what this run did | done |
| 9 | Synthesis | | Rank, raise a task for each High and Medium finding, batch the Low ones. Judge the six rules and the five observations of [T-256](T-256-improve-the-pre-release-audit-method-from-what-its-first-run-teaches.md) | done |
| 10 | Grading | | After the remedies exist: predicted against actual, for each finding. Not in the session that raises them | done |

### Decisions

- **The findings are not fixed here**, and an umbrella with open children stays open. So this run ends with cycle 9, and
  cycle 10 and the review come after the fixes.
- **What a fresh reader says is a claim.** It is recorded as a finding only after a command, or the two passages side by
  side, show it.
- **One reader for each of the two texts**, each told only what to do and which folder to use. The count is fixed here.
- **More than 20 findings move to a document of their own.** Below that, section 3 is the register. Ids are `TM-nn` and are
  never used again. Both from the first plan.
- **The first plan is replaced**, and git holds it at `v0.7.0`. It had eight cycles, each a session of its own, over 379 KB of
  which most was guidance. That guidance is now a third as long, so one session can read a cycle and still judge it. What
  went with it: re-reading the densest cycle, which returns as part of cycle 10, and the argument over the number of cycles.

### Outputs

- section 3 of this record: the ledger of 33 items, and the findings
- section 4: the judgement on the method, and later the grading
- one task for each High or Medium finding, and one for all the Low ones

## 3. Implement

**All ten cycles ran on 2026-12-28.** The findings, the ledger of 33 items, the grading and the judgement on the method are in
[`docs/audits/2026-12-28-before-1-0-0.md`](../docs/audits/2026-12-28-before-1-0-0.md), because there are more than 20. That is their only home.

| Severity | Raised | Tasked | Accepted | Open |
| :--- | ---: | ---: | ---: | ---: |
| High | 5 | 5 | 0 | 0 |
| Medium | 11 | 11 | 0 | 0 |
| Low | 37 | 37 | 0 | 0 |

**Decisions**
- **One task for each remedy, and not for each finding.** 15 High and Medium findings have 6 remedies. A task names its
  findings, and cycle 10 grades each finding by its id.
- **Two readers and not one session's own reading**, because the texts were rewritten by the same session on the same day.
- [T-287](T-287-shorten-the-pre-release-audit-and-apply-what-its-first-run-taught.md) is a soft link. It improves the instrument, and the audit is complete without it.

**The order of the remedies.** The owner wants all of them before the next release, so nothing goes out in between.
1. [T-280](T-280-report-a-task-file-that-cannot-be-read-instead-of-dropping-it.md) and [T-281](T-281-make-the-documented-windows-commands-work-under-the-default-script-policy.md), the serious ones, then [T-283](T-283-show-every-title-whole-in-the-list-and-in-the-index.md) and [T-284](T-284-do-not-offer-a-task-that-only-waits-for-its-child-as-the-next-one.md). They change what the commands do, and need no paid test.
2. [T-282](T-282-say-which-status-to-write-when-and-how-to-wait-for-a-person.md), once the owner has answered its question, with [T-285](T-285-correct-six-sentences-that-send-a-session-the-wrong-way.md). Both change what every session reads. The texts among the small
   findings of [T-286](T-286-correct-the-small-findings-of-the-pre-1-0-0-audit.md), and [T-287](T-287-shorten-the-pre-release-audit-and-apply-what-its-first-run-taught.md), go in before the test too.
3. The rule tests on three models, once for all of these texts. Done on 2026-12-28: 36 of 36 right, in [T-285](T-285-correct-six-sentences-that-send-a-session-the-wrong-way.md) section 3.
   [T-289](T-289-judge-the-small-faults-that-two-fresh-readers-reported-in-the-shipped-texts.md) changed texts of the same kind and went in before them, because the release waits for it.
4. Cycle 10, the grading, which raised [T-292](T-292-correct-the-five-small-faults-that-grading-the-audit-found.md) for five small faults.
5. T-292, done on 2026-12-28, and then the review here, which raised [T-293](T-293-find-the-index-by-its-own-markers-and-say-exactly-which-notes-are-reported.md).
6. T-293, done on 2026-12-29, and with it this task. Then [T-246](T-246-cut-1-0-0-once-the-audit-s-findings-are-applied.md), on a request of its own.

**Cycle 10, the grading**, 2026-12-28
- **Every finding was tried again, and none is back**: 25 by running its proof on the audited version and on today's, 21 by reading the
  passages. 32 went as expected, for 8 more was needed, 3 findings were wrong or half of it, and 3 remedies were wrong at first.
- **All 20 files that the remedies changed were examined again.** That found five faults, TM-47 to TM-51, all Low. TM-47 and TM-48 came with
  the remedies of TM-01 and TM-02.
- **The five are a child of this task and not accepted**, because the owner decided that every finding is corrected before the release. The leave
  to run through all four phases, below, names T-280 to T-287 and does not cover it.
- **Severity was not changed for any finding.** TM-11 and TM-12 were ranked Medium, and [T-283](T-283-show-every-title-whole-in-the-list-and-in-the-index.md) met
  neither in 795 real files. They stay Medium, because the second stops a project on a file nobody may edit.
- **No fresh reader was used.** This session wrote none of the texts and none of the remedies.
- The whole suite passes on Windows with `sh` on the path: 454 tests, none skipped. The scripts of this cycle were temporary.

**The fixes may run through all four phases without a stop.** The owner said so on 2026-12-28, asked whether that may be: *Yes to both*.
- It covers [T-280](T-280-report-a-task-file-that-cannot-be-read-instead-of-dropping-it.md) to [T-287](T-287-shorten-the-pre-release-audit-and-apply-what-its-first-run-taught.md), each from specify to review.
- It does not cover the paid rule tests, a push to `master`, a tag, the directory, a change to
  [`docs/SCOPE.md`](../docs/SCOPE.md), or the release in [T-246](T-246-cut-1-0-0-once-the-audit-s-findings-are-applied.md). Each of those needs its own yes.
- A question that only the owner can answer still stops the task it belongs to, and not the others.

**Outputs produced**
- the document above
- children, which hold this task open: [T-280](T-280-report-a-task-file-that-cannot-be-read-instead-of-dropping-it.md): TM-01, TM-02, TM-03; [T-281](T-281-make-the-documented-windows-commands-work-under-the-default-script-policy.md): TM-04; [T-282](T-282-say-which-status-to-write-when-and-how-to-wait-for-a-person.md): TM-06, TM-07; [T-283](T-283-show-every-title-whole-in-the-list-and-in-the-index.md): TM-11, TM-12; [T-284](T-284-do-not-offer-a-task-that-only-waits-for-its-child-as-the-next-one.md): TM-10; [T-285](T-285-correct-six-sentences-that-send-a-session-the-wrong-way.md): TM-05, TM-08, TM-09, TM-13, TM-14, TM-15; [T-286](T-286-correct-the-small-findings-of-the-pre-1-0-0-audit.md): TM-16, TM-17, TM-18, TM-19, TM-20, TM-21, TM-22, TM-23, TM-24, TM-25, TM-26, TM-27, TM-28, TM-29, TM-30, TM-31, TM-32, TM-33, TM-34, TM-35, TM-36, TM-37, TM-38, TM-39, TM-40, TM-41, TM-42, TM-43, TM-44, TM-45, TM-46; [T-292](T-292-correct-the-five-small-faults-that-grading-the-audit-found.md): TM-47, TM-48, TM-49, TM-50, TM-51; [T-293](T-293-find-the-index-by-its-own-markers-and-say-exactly-which-notes-are-reported.md): TM-52, TM-53

## 4. Review

Done on 2026-12-28, by a session that wrote none of the texts, the remedies or the grading. **Five criteria were met, and the third was not met as
it was written.** One fault that the review found was High. On 2026-12-29 the owner agreed to the new wording of the third, and [T-293](T-293-find-the-index-by-its-own-markers-and-say-exactly-which-notes-are-reported.md)
corrected both faults. So all six are met and this task is closed.

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| The scope is graded, the aspects are named in the plan, and every item in scope ends in exactly one of §2's three states | met | `python tools/audit_cycles.py --plan` gives 33 items in 8 cycles, and the ledger names the same 33, each once. No item marked clean has a finding against it. The plan names the four aspects. It does not use the names of the grades: it says for each cycle how it is examined, and *not read* for the engine is the third grade |
| Each cycle reports its own coverage, and no cycle's denominator is merged into another's | met | the ledger is by cycle. Cycle 10 has a list of its own, and its 20 files are those of `git diff --name-only 285f538 417f439` for `plugin/` and `README.md` |
| Every actionable finding has a severity that obliges something, a row and an id of its own in the register, and a task that carries it | met, as reworded | all 53 have a severity, an id, a row and a task. As first written it was not met: they have 9 tasks and not 53, because one task was raised for each remedy, and one for the small ones. See below |
| The §6 grading pass has been run after the remedies exist, and names at least one prediction that was wrong or says honestly that none was | met | it names three wrong remedies, three wrong findings and eight that needed more, and the totals are those of its rows. The proofs of 12 findings, all four High ones among them, were run again on `v0.7.0` and on today's version, and each did what the grading says |
| The record says which of the method's six rules earned their place, which did not, and what was missing | met | three earned it, three in part, none failed, and four things were missing. One claim there could not be checked from the register: that two readers brought more than half. Their reports hold 45 cases, and 32 of the 46 findings are among them |
| Any change the method needs is a separate task, not an edit made here | met | three commits changed `pre-release-audit.md` after the audit began, and they belong to [T-287](T-287-shorten-the-pre-release-audit-and-apply-what-its-first-run-taught.md), T-286 with T-289, and T-292. The commits of this task changed no file that ships |

**The third criterion, and what was agreed**
- As first written: *Every actionable finding has a severity that obliges something, and a record of its own.*
- Agreed: *Every actionable finding has a severity that obliges something, a row and an id of its own in the register, and a task that carries it.*
- Why: 15 High and Medium findings had 6 remedies, and a task for each finding would have made nine tasks with nothing of their own to do. The plan
  already put all the small ones into one task. The method says so today, in `pre-release-audit.md` §4. The owner agreed to the first wording, so
  only the owner could agree to the second. The answer of 2026-12-29: *All of T-293, then close T-244 with the new wording; no release*.

**What the last remedy changed was examined**, as `pre-release-audit.md` §3 asks: the diff of [T-292](T-292-correct-the-five-small-faults-that-grading-the-audit-found.md), read and run.
- Its two new tests fail in four cases on the version before it and pass today. The three figures of the README are exact at the commit it names.
- 15 kinds of note, and 10 markers in titles and other fields, were run on both versions. That found TM-53.
- The program code that all the remedies changed was read. Cycles 7 and 10 had only run it. That led to TM-52, which is in `v0.7.0` as well.

**One case of a reader had been lost.** The register said why each case that is no finding was refused, and one of the 45 was in neither list. It is
refused there now, with the reason.

**What this audit could not see**
- whether a text is pleasant to read, and anything on macOS
- a live GitHub repository, and the index as GitHub shows it
- a session that works for days
- a stranger. Every reader, and each session that judged, had the instructions and the memory index of this repository loaded

**The audit is not examined once more after T-293**, which is a decision of this review: each round finds something, and the last remedy is judged
in the review of its own task. Rejected: another round here, because it has no natural end.

**Adopter-visible?** no. What adopters see is in the tasks of the remedies.

**Child fix tasks raised**
- [T-293](T-293-find-the-index-by-its-own-markers-and-say-exactly-which-notes-are-reported.md): TM-52, TM-53

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-08-23 | (no change) | **The Files, Bytes and Items columns were cut from §2's two tables on the owner's instruction**, 2026-08-23. Replacing the typed figures with derived ones earlier the same day bought about three hours before they drifted again, which is the argument for holding none at all. `python tools/audit_cycles.py --plan` answers when asked, and `tests/test_audit_cycles.py` asserts the partition on every change. **One figure no command emits is a grade-level total**, because the grades split cycle 7 and the membership rules do not know that. The *Eight cycles, not fewer* decision keeps its own numbers as dated evidence, per METHOD rule 5. |
| 2026-08-23 | (no change) | **Unblocked: [T-255](T-255-derive-the-audit-cycle-membership-instead-of-typing-it.md) closed on 2026-08-23**, so §2’s figures are printed by a command and its *how to run one cycle* step 2 resolves. **The audit is still not started, and the owner confirmed that boundary when asked directly on 2026-08-23** — offered the whole audit, one cycle, or neither, they chose to stop before it. So starting it remains a request they make, unchanged by the unblocking. |
| 2026-08-23 | (no change) | **Step 11's brief now names the five observations banked in [T-256](T-256-improve-the-pre-release-audit-method-from-what-its-first-run-teaches.md)**, on the owner's instruction of 2026-08-23. Without it a session reaching step 11 would not know they exist and would judge the six rules against that session's own reading alone. **Their statements were not copied.** The brief carries a one-line handle each and points at T-256 §1, because the method's own umbrella rule is that a finding has exactly one home and two copies disagree the first time either is edited — the same rule this record applies to its own findings. What the brief adds beyond the handles is the obligation: each of the five ends **applied, refused with a reason, or superseded**, so none can be quietly left out of the judgement. |
| 2026-08-23 | (no change) | **Blocked by [T-255](T-255-derive-the-audit-cycle-membership-instead-of-typing-it.md), on the owner's instruction of 2026-08-23.** The session had recommended only that the generator *should probably* land first and left it a soft link; the owner made it a gate, so no cycle now runs against a membership no command has verified. **`status` stays `planned` and is deliberately not set to `blocked`** — `list` already derives that column from the graph and prints it for this record, so writing the value would be the same fact in two homes, which is the one design rule. `check` guards only the opposite error, a `blocked` status with no edge behind it. **Three statements the edge falsified were corrected, not left standing:** §2 no longer says the defect is shipped knowingly, *how to run one cycle* step 2 no longer describes a manual check that will never run, and T-255's own criterion and Log row were updated. Its `related` edge back to here was dropped as duplication of the dependency. |
| 2026-08-23 | (no change) | **The plan was compared against htmldeck's `T-219` on the owner's instruction, and the better of the two shapes taken.** That project is 12 cycles into the first and only execution of this method anywhere, so its display is evidence rather than preference. **Adopted:** the coverage-grade table with a totals row, stage separators that argue their own placement, per-cycle Files, Bytes and Status columns, a reserved `TM-nn` register id space, the Severity × Raised/Tasked/Accepted/Open summary, *how to run one cycle in a fresh session*, and the requirement that every finding carry the command that proves it. **Not adopted:** its stages in place of aspects — stages order work, aspects are lenses, and the method asks for the second. **What the comparison returned that was not a preference:** its Files and Bytes are printed by a command that fails when a tracked path belongs to no cycle, and this plan's are typed. Raised as [T-255](T-255-derive-the-audit-cycle-membership-instead-of-typing-it.md) rather than fixed here. **Two decisions the owner then accepted, both recorded in §2 with what was rejected:** eight cycles rather than fewer, and the register stays in the umbrella below 20 findings. |
| 2026-08-23 | proposed → planned | **The owner settled the subject and the record was planned.** The instruction, 2026-08-23: *"audit what 1.0.0 will ship, not the tag"* — which answers the question the row below flagged as the plan's, and it is recorded here because it changed §1 rather than only §2. **What moved in §1:** the Outcome and the title now name `1.0.0` instead of `v0.6.0`, and `LICENSE` is named in the Scope's stranger-reads clause, which is that clause applied rather than widened. **What the plan added:** the subject pinned at `ca25d87` and re-derived rather than copied, a finding threshold of five items stated before looking, four aspects, and eight examining cycles over **32 items** whose per-cycle counts sum to the pinned total. **The filename still says `0-6-0` and was deliberately not changed** — 13 references across 9 files point at it, three of them archived handoffs, which are records and are not edited. The id is what resolves. |
| 2026-08-23 | (no change) | **The owner is beginning this record in the next session**, stated 2026-08-23: *"isn't this the right moment to start the T-244 (audit)? … let me start the new session with that."* Recorded here because the standing rule is that a session starts no audit, so **this is the owner beginning it and not a session deciding to** — and a pointer in a handoff is context rather than authorisation. **What this row is:** the owner opening the record. **What it is not:** a grant of phases. No lifecycle beyond what that session asks for is authorised by it, and anything wider belongs in a row of its own. **All three `blocked_by` are closed** — T-243, T-245 and T-250 — so nothing mechanical holds it. |
| 2026-08-23 | (no change) | **The subject moved after this record was written, and the plan has to settle it before grading anything.** §1 scopes the audit to *everything an adopter receives at `v0.6.0`*, and the working tree is now **27 commits ahead of that tag**, four of them in files an install copies: `README.md`, `docs/BINDING.md`, `docs/bindings/github-issues.md` and `docs/method/uninvolved-reader.md` — the first from [T-252](T-252-correct-the-readme-s-file-count-for-the-copied-skill.md), the rest from [T-250](T-250-give-the-context-registers-the-permitted-shape-for-history.md). So *audit the tag* and *audit what `1.0.0` will ship* are now different sets, and this record's purpose — gating [T-246](T-246-cut-1-0-0-once-the-audit-s-findings-are-applied.md) — argues for the second while its §1 says the first. Not decided here: it is the plan's, and it changes what every coverage denominator counts. |
| 2026-08-23 | (no change) | **Ordered behind [T-250](T-250-give-the-context-registers-the-permitted-shape-for-history.md)** on the owner's instruction, 2026-08-23. T-250 rewrites three shipped binding documents, which are inside `plugin/` and therefore inside this record's subject. Auditing text already scheduled to change costs a child task per finding that T-250 would have removed anyway, and METHOD §5 forbids fixing them here. The edge is the ordering; nothing is written down to keep in step. |
| 2026-08-23 | (no change) | **Blocked by [T-243](T-243-key-the-release-note-rule-on-what-the-release-ships-not-on-a-milestone-label.md) and [T-245](T-245-prompt-the-adopter-visible-judgement-at-the-moment-a-record-closes.md), on the owner's instruction of 2026-08-23 that both land before the audit.** **Recorded as edges rather than as a sentence**, which is this project's own lesson twice over: the ordering that put the release before its note lived in prose and was invisible to every view until somebody ran the rule. Both change something this record would audit — §7's release-note rule and the task template — so auditing first would judge a shape about to change and re-find what is already known. **This is a sequencing edge, not a scope change**: §1 is untouched, and the record is still `proposed` for the owner to start. |
| 2026-08-23 | → proposed | **Raised on the owner's instruction of 2026-08-23**, given as a survey answer minutes after `v0.6.0` was published: raise the task, do not start it. The standing rule that a session starts no audit is unchanged, and this record is deliberately left at `proposed` for the owner to start. **Three things came with the instruction and are recorded in §1 rather than here**: `0.6.0` is to be read as a beta, `1.0.0` follows the audit and its fixes, and **the audit feature itself is under review** because it has never been run. The last is the reason this is not an ordinary audit umbrella: [T-223](T-223-ship-the-pre-release-audit-as-a-method-document.md) shipped the method to every adopter without it having been executed once, so the subject and the instrument are both on trial. **The owner also chose not to flag the published release as a prerelease** on the same exchange, because GitHub would then show `v0.5.0` as latest and point a visitor at older software. |
| 2026-12-28 | no change | Made smaller and put behind [T-271](T-271-shorten-what-a-session-loads-and-fix-the-rules-sessions-ignore.md), agreed by the owner on 2026-12-28, on the list of [T-269](T-269-revisit-every-open-task-and-whether-each-feature-still-earns-its-place.md) step 8. [T-256](T-256-improve-the-pre-release-audit-method-from-what-its-first-run-teaches.md) is merged into it. §2 is to be cut again and not run as written |
| 2026-12-28 | planned → in_progress | **The owner started it**: *Do the T-244*. Read as: cut the plan again as section 1 asks, run the audit, rank and raise. Not as leave to fix what it finds, which this record puts out of scope. |
| 2026-12-28 | no change | Cycles 1 to 9 done: 46 findings, 4 High, 11 Medium, 31 Low. This task stays open until its children close and cycle 10 has graded them. |
| 2026-12-28 | no change | **The owner decided**: *We fix all issues before the release.* This refuses a small release with only the two serious remedies, which the session had proposed. The order is in section 3. |
| 2026-12-28 | no change | The owner allowed the fixes to run through all four phases without a stop. What it covers is in section 3. |
| 2026-12-28 | no change | [T-281](T-281-make-the-documented-windows-commands-work-under-the-default-script-policy.md), [T-283](T-283-show-every-title-whole-in-the-list-and-in-the-index.md), [T-284](T-284-do-not-offer-a-task-that-only-waits-for-its-child-as-the-next-one.md) and [T-287](T-287-shorten-the-pre-release-audit-and-apply-what-its-first-run-taught.md) are closed, and with them the High findings and three Medium ones. [T-282](T-282-say-which-status-to-write-when-and-how-to-wait-for-a-person.md) and [T-285](T-285-correct-six-sentences-that-send-a-session-the-wrong-way.md) wait for the paid tests. [T-286](T-286-correct-the-small-findings-of-the-pre-1-0-0-audit.md) is the last child that has not begun. |
| 2026-12-28 | no change | [T-286](T-286-correct-the-small-findings-of-the-pre-1-0-0-audit.md) is closed, and with it all 31 Low findings. Two children are left, [T-282](T-282-say-which-status-to-write-when-and-how-to-wait-for-a-person.md) and [T-285](T-285-correct-six-sentences-that-send-a-session-the-wrong-way.md), and both wait only for the paid rule tests. The order from here is step 3 of section 3. |
| 2026-12-28 | no change | [T-282](T-282-say-which-status-to-write-when-and-how-to-wait-for-a-person.md) and [T-285](T-285-correct-six-sentences-that-send-a-session-the-wrong-way.md) are closed, after the 36 paid rule tests. **No child is open**, and every finding has its remedy. What is left here is cycle 10, the grading, and the review. |
| 2026-12-28 | no change | **The owner asked for a handoff, so that a fresh session does the grading**: *Write the handoff. I write the handoff and stop. The grading and the release stay open*. Section 3 says where that session finds what it needs. |
| 2026-12-28 | in_progress → review | Cycle 10 is done, in a session that wrote none of the remedies, and with it the phase implement. No finding is back. Five small new ones are in [T-292](T-292-correct-the-five-small-faults-that-grading-the-audit-found.md). The review has not been asked for. |
| 2026-12-28 | no change | [T-292](T-292-correct-the-five-small-faults-that-grading-the-audit-found.md) is closed, and with it the five findings of cycle 10. No child is open. The owner asked for that task only, and named the review here and the release as not covered. |
| 2026-12-28 | no change | **The owner asked for a handoff, so that a fresh session does the review**: *Write the handoff. I write it and stop; the T-244 review and the release stay open*. Section 4 says where that session finds the evidence. |
| 2026-12-28 | review → in_progress | The owner resumed the handoff whose next action is this review. That covers the review and nothing after it. |
| 2026-12-28 | in_progress → review | The review is done: five criteria met, and the third not as it was written. It found two faults, one of them High, which are in [T-293](T-293-find-the-index-by-its-own-markers-and-say-exactly-which-notes-are-reported.md). This task closes when that one has, and when the owner has agreed to the new wording. |
| 2026-12-29 | review → done | The owner agreed to the new wording of the third criterion, and [T-293](T-293-find-the-index-by-its-own-markers-and-say-exactly-which-notes-are-reported.md) is closed. No child is open. The owner's words exclude the release, so [T-246](T-246-cut-1-0-0-once-the-audit-s-findings-are-applied.md) waits for a request of its own. |
