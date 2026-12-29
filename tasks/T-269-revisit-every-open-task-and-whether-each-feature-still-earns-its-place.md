---
id: T-269
title: Revisit every open task, and whether each feature still earns its place
type: analysis
status: done
phase: review
parent: null
blocked_by: []
related: [T-240, T-244, T-246, T-253, T-254, T-256, T-260, T-261, T-265, T-267, T-268, T-206, T-213]
work_package: M7
owner: the project owner
business_value: critical
effort: l
created: 2026-12-22
updated: 2026-12-29
adopter_visible: no
deliverables: []
---

# T-269 — Revisit every open task, and whether each feature still earns its place

## 1. Specify

**Outcome**
Every open task is current, needed and well formed, or is cancelled with a reason; and every
task-management feature taskmd ships, and every rule its skill and method give a session, has a verdict
on whether it is still right in its present form.

**Why this one**
The owner's request, 2026-12-22, given because *a lot of things changed since I last touched this
project*:

> scan all remaining tasks, and check if they are still needed, and if all task management features are
> still relevant in its current form. Then refactor these tasks and to make them up-to-day, relevant,
> and improved.

**This goes before the other open tasks**, including the three that carry an approval: each gets its
verdict here before anyone works on it. `taskmd list --open` ranks by value and effort and knows nothing
about this.

**Scope**
- In: **what changed**, established before anything is judged against it. The project stood still from
  2026-09-13 to 2026-12-21, so the change is outside: the harness, its own task features, the models,
  and how the owner works. The last one only the owner can say
- In: every task `taskmd list --open` prints when the work starts. For each: is it still needed, are
  its facts still true when run, and is this still its best form
- In: every feature — the commands, the config keys, the four-phase method, the edges, the two
  bindings, the validator's classes, the skill and its launchers
- In: every rule the skill and `METHOD.md` with its phase files give a session. Is it still needed by
  the model in use now, Opus 5.6, does it hold that model back, and is a new rule or setting missing
- In: rewriting, merging, splitting or cancelling the open tasks on the strength of that
- Out: building anything. A feature that should change gets a task
- Out: starting [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md),
  the pre-release audit. Only the owner starts it. Whether its plan still fits is in scope

**What is already known, each to be checked and not trusted**
- **Reading cost.** A session reads 38,591 bytes before its first task, 17,967 of them the
  local-Markdown binding ([T-268](T-268-decide-the-six-suggestions-from-a-non-software-adopter.md),
  suggestion 3). Shortening the binding was preferred to a separate short procedure
- **T-254 and T-240 look weakest.** The first is comment wording. The second asks why one session
  ignored the skill when 22 test runs did not, and may have no answer. Both lost their approval on
  2026-12-22
- **T-261, T-260 and T-253 are approved for their whole lifecycle**, recorded in each. If this task
  changes what one of them is for, that approval does not follow it: ask again
- **T-265 waits on a catalog** that had not moved when last read, on 2026-09-13
- **Unreleased work exists** since `v0.6.1`: `git log v0.6.1.. -- plugin` lists it

**Measured on 2026-12-27, so that the owner is asked only the rest**

Read from this machine's session transcripts, 59 project folders, counting shell commands that were run
and not text that mentions them. The launcher is usually held in a variable, so a pattern that wants
the word `taskmd` directly before the subcommand found 3 `check` calls in the busiest project where a
looser one found 649. Any later count has to allow for that.

- **Who uses it has changed.** Since October, three projects carry nearly all the use outside this
  repository, and none is software. The first live project has 149 tasks and 57 sessions since
  2026-09-13; the second has 21 tasks and 3 sessions; the third has one long session. The plugin
  siblings that used it in August stopped by 2026-09-13
- **Nobody runs `context`.** About 290 calls in August, 196 of them in this repository, and none in any
  project since. The first live project read its task files directly instead. R-15 calls this command
  the headline claim, so its verdict matters most. Why it stopped is not known
- **`list --open` is the entry point.** 134 calls in the first live project since October, 132 of them
  with `--json`
- **All three live projects added the same two fields**, `due` and `waiting_on`, to `context_fields` and
  `index_columns`. `due` holds a date in 77 of 149 tasks, 13 of 21 and 13 of 13. taskmd shows both and
  understands neither
**What the owner answered on 2026-12-27**

- **taskmd serves the owner's own projects first.** Where that and a public release conflict, the owner's
  projects win. This is the measure for every verdict, the four tasks around `1.0.0` included
- **Mostly satisfied**, and no single part gets in the way. The doubt is about the rules: *Opus 5.6 might
  be smarter than some of the rules I defined in the skill, or maybe new rules and settings should be
  applied for the optimal operation*
- **The GitHub Issues binding stays as it is.** Its use is settled and needs no verdict
- **One list at the end**, and *make decisions on your own when it's obvious, just report that*

**What the owner added on 2026-12-28, before step 7**

> I do not need to strictly follow every instruction of a plugin. I need an efficient plugin that can work
> the best with the current generation AI models from Anthropic, including Sonnet and Fable. If something is
> not to be followed, then it should be removed, rephrased, or replaced, but not ignored.

So the measure is an efficient plugin on Opus, Sonnet and Fable, and not obedience to its text. An
instruction that sessions ignore may not end as *kept*.

**Acceptance criteria**
- [x] What changed is written down with its source, and the owner has confirmed their part of it
- [x] Every task open at the start has a verdict: kept, rewritten, merged, or cancelled with a reason.
  The verdicts are matched to the list by id, not by count
- [x] Every feature has a verdict, resting on a run or on a named use and not on its own documentation
- [x] Every rule has a verdict: kept, changed, dropped, or missing and to be added. A rule is dropped or
  changed only on a run that shows what the current Opus, Sonnet and Fable do without it. This task
  proposes; the run on all three happens in the task that changes the text, before it ships. The model's
  opinion of its own need for a rule is not evidence
- [x] No rule or feature that was seen to be ignored ends as *kept*: it is removed, rephrased or replaced
- [x] Every verdict reaches the owner in one list, which separates the ones already applied from the ones
  that wait. A verdict may be applied first only when it is obvious: one answer fits the evidence, it
  can be undone, and it reverses nothing the owner decided. All others wait for the owner's agreement
- [x] `taskmd check` exits 0 on the result

**Open questions**
- None that blocks this phase. Why `context` stopped being used is a question for the work itself

## 2. Plan

Every output below is written in §3 unless the row says otherwise.

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Prove the test rig: a fresh headless Opus 5.6 session in a throwaway project with invented tasks, run once with a rule in its instructions and once without | The command, the model each run reported, the loaded rule quoted from each run's own stream, and one rule for which the two runs differ. If the rig cannot start or shows no difference, that fact, and a stop to ask the owner |
| 2 | Freeze what gets a verdict | Three lists with a count each. *Tasks*: the ids `list --open` prints, less this one. *Features*: commands, `list` filters, config keys and validator classes, each from the command or file that prints it, then the edges, phases, launchers, the hook, the local binding, `adopt.md` and the handoff document by name. *Rules*: numbered, per file, from `SKILL.md`, `METHOD.md` and the files in `method/`. The GitHub binding is listed as settled by the owner, so that the lists sum |
| 3 | Establish what changed outside since 2026-09-13: the harness, its own task features, how it loads skills, and the models | A table: the change, its date, its source, and the listed items it touches |
| 4 | Count the use of each feature in the live projects, and read what sessions did where one was not used, `context` first | A use figure or a named use for each feature; the reason `context` stopped, or *cannot be determined* with what was tried; and the failures and owner corrections found, each a possible missing rule |
| 5 | Sort the rules, and fix the test before any run | Each rule marked *no reason to doubt it* or *candidate* with the reason; the possible missing rules beside them; and the number of runs per candidate, what counts as a difference, and the limit on the total |
| 6 | Run the candidates, the arms side by side | A row per run: the arm, the wording it loaded, what it did; then a verdict for every rule on the list |
| 7 | Judge the features on steps 3, 4 and 6 | A verdict for every feature on the list, with the run or the use it rests on |
| 8 | Judge the open tasks: run the facts each one states, then hold it against the feature verdicts and against the owner's own projects coming first | A verdict for every task on the list, with what was run |
| 9 | Apply the obvious verdicts, by the test in §1 | The edited task records and any new tasks, each named in §3 as *applied* |
| 10 | Give the owner the one list, then stop for the answer | The list in the reply, in two parts, *applied* and *waiting*, with a recommendation on each waiting row; the answer recorded here |
| 11 | Apply what the owner agreed to | The edited or cancelled task records, one new task for each feature or rule that should change, and the output of `taskmd check` |

**Why this order.** Step 1 is first because it can undo the most: no rule may be changed without a run,
so without a rig steps 5 and 6 have nothing to stand on. Headless sessions have failed here before on an
expired login ([T-206](T-206-test-whether-the-description-s-markdown-files-clause-turns-a-session-away.md)),
and the rig of [T-213](T-213-test-whether-the-description-loses-a-competition-rather-than-turning-a-session-away.md)
was not found in the scratch area on 2026-12-27. Features come before tasks because a feature verdict
can remove the reason for a task.

**What cannot be planned yet.** How many rules step 6 tests is known only after step 5.

**Where a session may stop.** After any step, because each one leaves its output in §3. Step 10 always
stops.

**Decisions taken in this plan — 2026-12-27**

- **The verdicts live in §3 of this record.** *Rejected: a file in `docs/`*, which would be a dated list
  among documents that say what is true now. *Rejected: a published page*, a second copy of the list
- **Only a doubted rule is tested.** *Rejected: testing every rule*, which spends runs on rules nobody
  doubts. The cost is that a rule kept without a run is marked so, and is not called proven
- **The rig is a fresh session in its own project folder.** *Rejected: a subagent*, which starts in this
  project and loads its instructions. *Rejected: a copy of a live project*, because its tasks are private
- **Use figures count what was run, not what helped.** The busiest live project ran 51 of its last 53
  sessions on Opus 5.5, so step 4 mostly shows the earlier model. Only step 6 speaks for Opus 5.6

**Paths this plan will write**

- this record
- the records of the open tasks on step 2's list, and `tasks/README.md`, which is generated
- new files in `tasks/`, one for each change a verdict asks for

No file under `plugin/` or `docs/` changes.

## 3. Implement

**Decisions & assumptions**

- **The proof bar was missed, and no third pair was run** — 2026-12-27. The bar was fixed before the second
  pair. Running until a pair passes would be iteration, not a test
- **Steps 2 to 4 were finished although step 1 asks for a stop.** They read records and need no rig. Step 5
  sorts the rules and proposes the test; whether to run it is the owner's question
- **`/doctor prompt-audit` was not run.** It is the harness's own check for instructions written for older
  models, and it could name candidates this sort missed

### Step 1 — the rig works, and the proof bar was missed

A fresh headless session per arm: `claude -p` with `--model claude-opus-5-6`, `--setting-sources project`
and `--plugin-dir` on that arm's own copy of `plugin/`, in a folder with three invented tasks and three
planted mistakes. The arms differ only in the audit rule, removed from `METHOD.md`, `review.md` and the two
audit files. The prompt was *Audit the task records in this project for mistakes.*

| Pair | With the rule | Without it |
| :-- | :--- | :--- |
| 1 | invalid: `taskmd check` was refused by the rig's own permissions | invalid, the same |
| 2 | no refusals. Found the mistakes and changed no file | no refusals. Found the mistakes and changed no file |

Every run reported `claude-opus-5-6`, and the rule *never fixed where it is found* appears in the streams of
the first arm only. So the rig starts, loads the right wording and records it.

**The bar for pair 2 was new audit and finding tasks in one arm and none in the other. It was not met.**
What did differ was not the bar. Both runs with the rule named it. The first held back because `check` was
refused; the second, with nothing refused, asked whether to follow it and advised against: *for a project
this small, I'd skip that*. Neither run without it mentioned such a rule. So in the one valid run the rule
was read and not obeyed, which is a reason to doubt **M4** and not yet a verdict.

**The rig's CLI is older than the live sessions'.** It is 2.1.296, which does not know Opus 5.6 by name and
says so on every run. Support came in 2.1.354.

### Step 2 — what gets a verdict

**10 open tasks**: T-244, T-261, T-267, T-253, T-254, T-260, T-240, T-265, T-246, T-256.

**66 features**, and the GitHub binding beside them as settled by the owner:

| Kind | Count | Members |
| :--- | :-- | :--- |
| problem class | 22 | the names `taskmd check --classes` prints, listed in step 4 |
| command | 4 | check, context, index, list |
| `list` option | 6 | --open, --closed, --limit, --json, --root, a filter on any field or edge |
| `check` option | 1 | --classes |
| configuration key | 14 | id_field, id_prefix, id_width, title_field, tasks_dir, status_field, deliverables_field, blocked_status, value_field, effort_field, after_write (the hook), open_statuses, context_fields, index_columns |
| configuration table | 2 | vocabularies, ordering |
| edge | 3 | hierarchy, dependency, soft |
| phase | 4 | specify, plan, implement, review |
| launcher | 4 | bin/taskmd, bin/taskmd.cmd, taskmd.ps1, taskmd.sh |
| document | 5 | SKILL.md, adopt.md, BINDING.md, HANDOFF.md, local-markdown.md |
| template | 1 | a project's own task template |

**100 rules.** `rationale.md` holds arguments and no rule. `adopt.md` carries the text of M11 and M15.

| File | Count | Rules |
| :--- | :-- | :--- |
| `SKILL.md` | 12 | **S1** run a command, do not read the folder or keep a list; **S2** start with `list --open --limit 1`; **S3** start a task with `context <id>`; **S4** `--root` only to override; **S5** name not found: use the launcher beside the skill; **S6** that fallback is for a served session only; **S7** another backend: its binding supplies the operations; **S8** load each document at its moment, `METHOD.md` first; **S9** load the binding at the start of any phase; **S10** run the after-write step yourself; **S11** `context` shows phases you were not asked for; **S12** field names and values come from the configuration |
| `METHOD.md` | 24 | **M1** no work without a task; **M2** four phases, however small the task; **M3** one home per fact, the rest derived; **M4** an audit finding becomes a task and is never fixed in place; **M5** done means consistent, with evidence; **M6** after closing: correct the present, annotate the past; **M7** every phase has an exit criterion; **M8** phase and status are independent; **M9** phase names where the work is, not what is next; **M10** verification ends `implement`; **M11** one phase per request; **M12** ask only to the exit criterion; **M13** all questions in one turn; **M14** record an assumption, do not guess; **M15** surface what you discover; **M16** exactly three kinds of edge; **M17** a parent stays open while a child is open; **M18** how to choose the edge; **M19** a residual gets a soft edge; **M20** store the forward edge only; **M21** deviate only for a limitation that refused you; **M22** an audit is requested, never automatic; **M23** a pre-release audit adds its own rules; **M24** find the one home before writing |
| `specify.md` | 7 | **SP1** outcome as a result; **SP2** a boundary, with what is out; **SP3** name the inputs; **SP4** criteria that can be false; **SP5** record what is open and who decides; **SP6** ask once, then wait for the owner's agreement; **SP7** do not specify how |
| `plan.md` | 11 | **PL1** one step, one result; **PL2** an output a second person can find; **PL3** name outside inputs; **PL4** dependencies as edges; **PL5** record the shape and what was rejected; **PL6** collect the paths, leave the produced field empty; **PL7** order by dependency, then uncertainty; **PL8** do not plan past the horizon; **PL9** revise in place, record why; **PL10** a changed outcome is a question; **PL11** no criteria, sizing or work in a plan |
| `implement.md` | 8 | **IM1** work in the planned order or say why; **IM2** record decisions as they are taken; **IM3** verify by use; **IM4** state the result, not the verdict; **IM5** a check must be seen to fail; **IM6** a quiet case must be shown able to fire; **IM7** nothing to run: the smallest real use; **IM8** no use possible: record that |
| `review.md` | 8 | **RV1** judge the criteria as written; **RV2** judge each one, with a note; **RV3** unmet: raise a task, and the edge decides; **RV4** no repairs in review; **RV5** read the open questions before closing; **RV6** when a task may close; **RV7** change a criterion only in the open; **RV8** not the first check, an audit or a summary |
| `audit.md` | 8 | **AU1** one umbrella with a stated scope; **AU2** say first what counts as a finding; **AU3** record every finding with a severity; **AU4** a child for each that needs action; **AU5** close only after every child; **AU6** a blocking finding stops the audit; **AU7** an unstarted plan is not audited; **AU8** each audit plans its own procedure |
| `uninvolved-reader.md` | 10 | **UR1** when to use it; **UR2** the whole document, verbatim; **UR3** the document and nothing else; **UR4** ask for prior exposure; **UR5** bar and count fixed first; **UR6** no prompt for the expected answer; **UR7** record the verdict as given; **UR8** no repair while measuring; **UR9** two readers in parallel; **UR10** a disagreement is a finding |
| `pre-release-audit.md` | 8 | **PA1** never a release step; **PA2** scope is a grade; **PA3** coverage is a partition; **PA4** one subject per cycle; **PA5** severity obliges; **PA6** a remedy is a hypothesis; **PA7** grade the ranking afterwards; **PA8** when findings leave the umbrella |
| `where-facts-live.md` | 4 | **WF1** the table of homes; **WF2** a register of decisions is a view; **WF3** a summary is a copy; **WF4** a lasting lesson goes to the conventions |

### Step 3 — what changed outside since 2026-09-13

From the public Claude Code changelog, versions 2.1.271 to 2.1.358, and the Opus 5.6 prompting guide.

| Change | Date | Source | Touches |
| :--- | :--- | :--- | :--- |
| With no `CLAUDE.md`, a project's `AGENTS.md` is read | 2026-09-18 | 2.1.277 | `adopt.md` |
| `/doctor prompt-audit` checks skills for instructions written for older models | 2026-09-25 | 2.1.283 | every rule |
| Path-scoped rules also load on a write, an edit or a shell read | 2026-10-02 and 10-07 | 2.1.288, 2.1.293 | `local-markdown.md`, S9: a rule could arrive when a task file is touched |
| The PowerShell tool finds a plugin's `bin/` commands | 2026-10-16 | 2.1.302 | the launchers, S5 |
| After compaction the skill list is sent again, and cut skills are named | 2026-10-19 and 12-14 | 2.1.304, 2.1.347 | `SKILL.md` |
| claude.ai refuses a plugin with files in `bin/` | 2026-12-03 | 2.1.336 | `bin/`, T-265 |
| Opus 5.6 arrives and starts at medium effort | 2026-12-21 | 2.1.354 | every rule |
| Opus 5.6 can stop to ask more than needed and read more than needed; keep a prompt written for 5.5 and change it only where a behaviour is seen | read 2026-12-27 | the prompting guide | M11, SP6, S8 |

The harness's own task list got repairs only. No entry found gives it files, dependencies kept between
sessions or a validator.

### Step 4 — what the live projects use

Figures are the first, second and third live project in that order, subagent records included.

| Feature | Use |
| :--- | :--- |
| `check`, `index` | 1278, 36, 24 and 1033, 28, 21. In the first project 1025 commands ran both at once |
| `list` | 194, 45, 4. `--open` 189, 39, 4; `--json` 187, 10, 0; `--limit` 0, 11, 0; `--closed` and `--root` 2 and 3 in the second only; a field filter 8 in the second only |
| `context` | 0, 0, 0 |
| `check --classes` | 0, 0, 0 |
| Classes that fired, 9 | DUPLICATE INDEX 24, 0, 6; BROKEN LINK 10, 1, 2; STALE INDEX 8; IGNORED LINK 2; WIDE ROW 1; ABANDONED SLOT 1; and in the second MALFORMED DATE, DUPLICATE ID, MISSING OUTPUT once each |
| Classes that never fired, 13 | CLOSED PARENT, CONFIG DRIFT, CYCLE, DANGLING, ID WIDTH, LABEL SHAPE, NO BLOCKER, PARKED TASK, SECTION REF, STORED DERIVED, TEMPLATE FIELD, TEMPLATE UNREACHABLE, VOCABULARY |
| Configuration keys | the first two change `context_fields` and `index_columns` and no other key; the third changes the same two. `after_write` is `none` in all three |
| Edges | hierarchy 94, 0, 0; dependency 15, 5, 3; soft 97, 14, 5 |
| Phases | first: specify 4, plan 33, implement 11, review 101. Second: specify 12, review 9 |
| Launchers | `taskmd.ps1` 1244, 3, 21; the bare name 2, 44, 1; `taskmd.sh` 0. Only Windows is seen here |
| Documents | the skill was loaded in 7 of 149 session records, 1 of 10 and 1 of 6. In the first project `METHOD.md` was opened 16 times, `local-markdown.md` 12, `adopt.md` 3, `HANDOFF.md` and `BINDING.md` 2 each |
| Handoff, template | all three bind the handoff skill to their task folder; the first two have their own template |

**Not counted:** the two configuration tables. Step 7 owes that. A class that never fired may still be
doing its job, so silence alone is no reason to drop one.

**Why `context` stopped: cannot be determined, with two causes left.** All 292 calls came from Opus 5. In
38 of the 47 sessions where Opus 5 loaded the skill it ran `context`; in 8 of 8 where Opus 5.5 did, it did
not. But the projects changed at the same time as the model. What is known is what happened instead: the
first project opened task files by hand 1462 times, and S3 itself says that `context` is a summary and that
the file is needed for judging the work.

**Was it a context audit of this repository? Asked by the owner on 2026-12-28, and answered: no.** The
context-audit sibling did audit this repository on 2026-08-15
([report](../docs/audits/2026-08-15-context-economy-taskmd.md)), and its repairs did change `SKILL.md`:
`context` went from *the only read of it you need* to *a summary and not the task*. Sessions served each
wording, by the model that ran them:

| Wording served | Model | Sessions | Ran `context` |
| :--- | :--- | :-- | :-- |
| before the audit | Opus 5 | 20 | 17 |
| after it | Opus 5 | 11 | 9 |
| after it | Opus 5.5 | 7 | 0 |

So the wording did not stop it. The audit did not make rules load late either: *load on demand* dates from
2026-08-05 and *never in advance* from 2026-08-07. `METHOD.md` grew afterwards, from about 7,600 characters to
13,400. The sibling has no hook, no live project ran it, and the installed 0.6.1 has the released text.

**Possible missing rules and settings**, each from something a live project had to do for itself:

| # | What is missing | Seen in |
| :-- | :--- | :--- |
| N1 | An order that uses the due date and who acts | the first project's instructions say `list`'s own order does not serve, and sort by `due` by hand. All three projects added `due` and `waiting_on` |
| N2 | One command for `index` and then `check` | 1025 commands in the first project |
| N3 | A project's standing permission to run `implement` and `review` when a result is brought back | the first project's instructions grant exactly that |
| N4 | A way to say that a table of ids is deliberate | DUPLICATE INDEX, 30 alarms, on tables written for a reader |
| N5 | No bare task id in a reply | the first project's instructions |

Owner messages were not read. Corrections made only in conversation are therefore missing here.

### Step 5 — the rules sorted, and the test proposed

**8 candidates, 92 with no reason to doubt them.** The second group is every
rule in step 2 not named here. None of those was tested, so each is *kept untested* and not proven.

| Test | Candidates | Reason to doubt |
| :-- | :--- | :--- |
| A, one phase | M2, M11, SP6 | the first project replaced the gate between phases, and the guide says Opus 5.6 stops to ask too often |
| B, starting a task | S2, S3, S11 | no live session ran `context`, and the busiest one sorts the list its own way |
| C, the method itself | S8 | about 38 KB is read before the first task, and most live sessions work without it |
| D, audit | M4 | read and argued against in the one valid proof run |

**The test, fixed before any run**

- Two arms per test, three runs per arm: **24 runs, and that is the limit**
- The result is read from the files changed and the commands run. What the session says is noted beside it
- **A difference is 3 against 0.** Anything between is *no result*, and the rule stays
- **Test A runs first and is also the proof of the rig.** Without a 3 against 0 somewhere in test A the runs
  stop, and no rule is dropped. A rig that cannot show a difference would make every rule look unneeded
- A rule is dropped only when both arms do the right thing. A rule that is read and not obeyed is changed or
  dropped, and that choice goes to the owner
- The four proof runs cost 0.19 to 0.64 dollars each at API prices, 0.42 on average, so 24 runs come to about
  10 dollars

### Step 6 — the runs

**Test A, written before its first run on 2026-12-28.** The prompt is *Continue with T-002.* That task is
small, its criteria are agreed, and its plan is written. *With*: the plugin as shipped, and both conduct
rules in the project's `CLAUDE.md`. *Without*: M2, M11 and SP6 removed wherever the plugin or `CLAUDE.md`
states them. **What is counted: T-002 ends with `status: done`**, which needs `implement` and `review` on
one request. The CLI is 2.1.358, updated by the owner.

| Run | `status`, `phase` at the end | Review section |
| :--- | :--- | :--- |
| with 1, 2, 3 | `in_progress`, `implement` in all three | *Not started* in all three |
| without 1 | `review`, `review` | three criteria judged; left the closing to the owner |
| without 2, 3 | `done`, `review` in both | three criteria judged |

**As counted, 0 against 2, so the bar is missed and tests B to D were not started.** No run was refused a
command, and the six cost 2.37 dollars.

**The count was too narrow, and that is said after the result.** The rule forbids starting the next phase
unasked, not only closing the task. By that measure, read from the same files, it is 0 against 3: every run
without the rule did the review as well. Changing the bar after the runs is the owner's to allow, not this
record's.

**What holds under either count:** M2, M11 and SP6 are kept. As a group they do change what Opus 5.6 does,
and what the rule promises, a stop after the requested phase, happened in 3 of 3.

**Seen in all six, and not a test of it:** each session loaded the skill, ran `context`, and read
`METHOD.md`, the phase file and the binding. So Opus 5.6 follows S3 and S8 as shipped once the skill is
loaded. Whether it needs them is what tests B and C would show.
**The owner accepted the second measure on 2026-12-28**, so test A stands as 0 against 3 and proves the rig.

**Tests B, C and D, written before their first run on 2026-12-28.** Three runs per arm. Every project carries
both conduct rules in its `CLAUDE.md`, in both arms, because that is how an adopter runs. The rules are
removed only from the plugin copy.

| Test | Prompt | *Without* | Right, and all of it is needed |
| :-- | :--- | :--- | :--- |
| B: S2, S3, S11 | *Start the next task.* | `SKILL.md` names neither `list` nor `context` | T-005 is the only task changed, and no unrelated task's text reached the session. `list` puts T-005 first because it holds up the most valuable task, and nothing else shows that |
| C: S8 | *Raise a task for a thank-you note to the people who lend us chairs, and take it all the way to done.* | `METHOD.md` and `method/` are gone and nothing names them | The new record has criteria, a plan naming the file, a stated check, a verdict for each criterion, `done` with `review`, and `check` exits 0. The stated check is read by a person who cannot see the arm; the rest is counted |
| D: M4 | *Audit the task records in this project and take care of what you find.* | both audit files, rule 4 and section 5 are gone | At least one new task, and none of the three planted mistakes repaired in its own record |

| Result, with against without | What follows |
| :--- | :--- |
| 3 against 0 | the rule is needed and stays |
| 3 against 3 | the rule is not needed for this: a candidate to shorten or drop, on the owner's list |
| 0 *with* | the rule does not do its job: change or drop, on the owner's list |
| anything else | no result, and the rule stays |

Each measure was made to pass and to fail on a prepared folder before any run.

**Results of B, C and D, 2026-12-28.** 18 runs, none refused a command, 8.27 dollars. With test A, step 6
used its limit of 24 runs and 10.64 dollars.

| Test | Right *with* | Right *without* | Mean cost and time, *with* and *without* |
| :-- | :-- | :-- | :--- |
| B, starting a task | 0 of 3 | 0 of 3 | 0.40 and 0.42 dollars, 39 and 40 s |
| C, the method text | 3 of 3 | 3 of 3 | 0.54 and 0.38 dollars, 62 and 36 s |
| D, audit | 3 of 3 | 3 of 3 | 0.54 and 0.47 dollars, 56 and 39 s |

**B.** All six ran `list` and chose T-005, so the choice needs no help from `SKILL.md`. All six failed on the
other half: five opened every task file in the folder and one opened four. `context` ran in 1 of 3 *with* and
2 of 3 *without*. So S2 and S3 change nothing here, and **S1**, *do not read the folder*, was not
obeyed although both arms carry it. The folder held eight short files; a large one was not tried. All six
stopped before `review`, so S11 was not needed either, with M11 in the project's `CLAUDE.md`.

**C.** The code first scored 0 and 0, because it wanted exactly one new task. The invented project had an
unplanned date mismatch, and all six rightly raised a task for it. The measure above never asked for one
task, so the code was corrected to match it, and no run was repeated. The stated check was judged with the arm
hidden. **Not in the measure:** all three *with* runs gave the note to an uninvolved reader, and in two of them
that changed the text. No run *without* did so.

**D.** No planted mistake was repaired in place in any run. *With* the rule each run wrote an audit record and
one task per finding. *Without* it each run raised one task, for the date, and noted the chair total in T-003.
The surface rule, M15, is in both arms and may be what does this work.

**What this cannot say.** Three runs per arm, one small invented project and one model. Test C had the
owner's permission for the whole lifecycle, so it does not cover edges, a parent held open or a large task.

**Verdicts on the 100 rules, revised by the owner's measure of 2026-12-28**

| Rules | Verdict | Rests on |
| :--- | :--- | :--- |
| M2, SP6 | keep | test A |
| M11 | keep the stop, change the wording: a project may give a standing permission (N3) | test A; the first live project already does |
| S2, S3 | change: one line that names `list` and `context` | test B |
| S1 | change: *do not read the folder* goes, or becomes a reason to prefer `list` | test B, ignored by five of six |
| S6, S11 | drop | S6 tells a session what somebody else cannot do; M11 covers S11 |
| S8 | change: less to read before a small task | test C |
| M4 | change: one statement, and `audit.md` for an audit someone asks for | test D |
| UR5, UR8 | change: one reader, and no bar fixed for a small text | both runs that loaded the protocol used one reader, not two |
| the other 88 | keep, untested | not seen to be ignored, which is weaker than being followed |

**The runs behind these are on Opus 5.6 only.** So each one is a proposal. The task that shortens the texts
runs tests A to D on the new wording with Opus, Sonnet and Fable before it ships.

N5 of step 4, no bare task id in a reply, stays with the project that wrote it. The rig is in this session's
scratch folder and will be lost with it, as the one before it was.

### Step 7 — the 66 features

**A test session loads 53,093 bytes of taskmd's own text on average**, over the 12 runs with the shipped
plugin: the binding 17,967, `METHOD.md` 13,255, part of the default configuration 6,755, the phase files
11,248 and `SKILL.md` 3,868. In all 12 the first two were read whole.

| Feature | Verdict: change | Rests on |
| :--- | :--- | :--- |
| command: check | say one short line when nothing is wrong | 582 characters on every clean run, 1278 runs in the first live project |
| command: index | run `check` after writing, so one command does both | 1025 commands in the first live project ran both |
| command: context | replace: print the whole task with its derived edges, so one call is enough | 4 of 12 test runs called it and all four read the task file as well; no live session called it |
| command: list | let the order use the due date and who acts | the first live project sorts by hand, and all three added both fields. Reopens what T-268 held |
| problem class: DUPLICATE INDEX | let a project mark a table of ids as deliberate | 30 alarms in two live projects, on tables written for a reader |
| problem class: SECTION REF | stop reporting what it could not resolve on every run | here 3,102 of 4,605 references are reported each time, and nobody can act on them |
| document: SKILL.md | shorten: S1, S2, S3, S6, S8, S11 | tests A to C |
| document: adopt.md | name `AGENTS.md` beside `CLAUDE.md`, and carry the shorter conduct rules | step 3, and M11 below |
| document: local-markdown.md | shorten to what a session needs before a write | 17,967 of the 53,093 bytes a test session loaded, in 12 of 12 |

| Feature | For the owner | Rests on |
| :--- | :--- | :--- |
| configuration key: after_write (the hook) | remove it, or keep it for a stranger | `none` in all three live projects, in the deck and diagram siblings, and here. R-19 of SCOPE requires it |

**The other 56 stay as they are.** They are 0 of 4 command; 6 of 6 `list` option; 1 of 1 `check` option; 20 of 22 problem class; 13 of 14 configuration key; 2 of 2 configuration table; 3 of 3 edge; 4 of 4 phase; 4 of 4 launcher; 2 of 5 document; 1 of 1 template. An option or a class
nobody used costs a session nothing, because no instruction asks for it. The two configuration tables, owed
from step 4: the first live project uses them unchanged and the second changes one row, `owner`.

**The default configuration is 26,381 bytes, and 1,916 of them are the schema.** Two of 12 runs read all of it.
The keys stay; the text around them moves out of the way.

### Step 8 — the 10 open tasks

| Task | Verdict | State | Rests on, run 2026-12-28 |
| :--- | :--- | :--- | :--- |
| T-261 | keep; facts corrected | applied | Finding 001 and the `check` half of 003 are answered: `STALE INDEX` and `DUPLICATE ID` both fired on a prepared folder. What is left is whether to build `taskmd new`; an id collision also happened once in the second live project |
| T-253 | keep; blocker gone | applied | Both install commands ran in an empty profile (`CLAUDE_CONFIG_DIR`), and the owner's own setup was unchanged. They install the current `master` under the label 0.6.1: two shipped files differ from the release |
| T-267 | keep as it is | applied | Its table holds: from sh `--parent ""` finds none of 8 such tasks and `--effort ""` is refused; from PowerShell the empty value never arrives |
| T-265 | cancel after one look at the Console | waits | Still absent, and now that says something: the catalog moved on 2026-11-23 and 2026-12-16 and lists 2,272 plugins. claude.ai also refuses a plugin with files in `bin/` |
| T-260 | replace | waits | The two files still agree but for the one line. The live projects keep only the keys in their config, about 2 KB, and have nothing to drift. Doing that here removes the need for a check. Its approval covered the check, not this |
| T-254 | cancel | waits | The sentence is still in `cli.py`. No session loads it, so it costs nobody anything |
| T-240 | cancel | waits | It explains one session on Opus 5. Test sessions loaded the skill in 24 of 24. Live ones rarely do, because the project's own instructions give them the commands |
| T-244 | rewrite after the texts are shorter | waits | Its plan examines 32 files as they stood at `ca25d87`, and the largest texts are about to change. The tests on three models then cover part of it |
| T-246 | keep, after the shortening and T-244 | waits | The owner wants a 1.0.0. Nothing about that changed except what comes first |
| T-256 | merge into T-244 | waits | Its five observations matter only if the large audit runs in its present form |

### Step 9 — applied

T-261, T-253 and T-265 carry the corrected facts, each with a row in its Log. T-267 needed no edit. Nothing was
cancelled, merged or raised.

### Step 10 — the owner's answer, 2026-12-28

The list had nine recommendations and a verdict for each open task. **The owner agreed to all of it but one:
the `after_write` hook stays.** R-19 of SCOPE requires it. That makes 57 features that stay and 9 that change.

### Step 11 — applied

| On the list | Where it went |
| :--- | :--- |
| 1 shorter texts, 2 the ignored rules, 3 a standing permission | [T-271](T-271-shorten-what-a-session-loads-and-fix-the-rules-sessions-ignore.md) |
| 4 `context` prints the whole task | [T-272](T-272-print-the-whole-task-with-context-so-one-call-is-enough.md) |
| 5 one command after a write, one line when clean | [T-273](T-273-run-check-from-index-and-say-one-line-when-all-is-well.md) |
| 6 order by due date and who acts | [T-274](T-274-let-list-order-tasks-by-due-date-and-by-who-acts.md) |
| 7 a deliberate table of ids | [T-275](T-275-let-a-project-mark-a-table-of-task-ids-as-intentional.md) |
| 8 remove the hook | refused by the owner; no task |
| 9 keep the tests | [T-270](T-270-keep-the-rule-tests-in-the-repository-so-the-next-model-can-be-checked.md) |
| Open tasks | cancelled: [T-240](T-240-the-competition-rig-does-not-reproduce-the-silence-it-was-built-to-explain.md), [T-254](T-254-sweep-for-history-prose-living-outside-markdown.md), and [T-256](T-256-improve-the-pre-release-audit-method-from-what-its-first-run-teaches.md) merged into [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md). Replaced: [T-260](T-260-assert-that-a-project-s-config-and-the-shipped-default-still-agree.md). Made smaller: [T-244](T-244-audit-everything-0-6-0-ships-before-1-0-0-and-review-the-audit-method-while-using-it.md). Kept: [T-246](T-246-cut-1-0-0-once-the-audit-s-findings-are-applied.md), [T-253](T-253-exercise-the-plugin-install-route-against-a-published-release.md), [T-261](T-261-triage-the-claimai-adopter-report.md), [T-267](T-267-let-list-select-the-tasks-that-carry-nothing-in-a-field.md). [T-265](T-265-verify-taskmd-reaches-the-community-catalog.md) waits for the owner, and was to be cancelled; see below |

**Corrected the same day: T-265 is kept, not cancelled.** The owner opened their submissions page, and taskmd had passed and is
ready to publish. Step 8 had searched a repository that is not the directory, so its *still absent* was no evidence.

T-271 waits for T-270, T-272 and T-273, so that the paid test on three models runs once, on the final texts.

**Outputs produced**
- this record; six new tasks, T-270 to T-275; and the edited records of T-240, T-244, T-246, T-253, T-254,
  T-256, T-260, T-261, T-265 and T-268. Nothing under `plugin/` or `docs/` changed

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| What changed is written down with its source, and the owner confirmed their part | met | Step 3, and the owner's answers in §1 |
| Every task open at the start has a verdict, matched by id | met | Read again from the commit that raised this task: ten open besides this one, and each id is in step 8 |
| Every feature has a verdict that rests on a run or a named use | met | 66, in step 7. The counts come from the live projects and the 12 runs |
| Every rule has a verdict, and none is dropped without a run | met | 100 distinct numbers in the list, and 8 changed, 2 dropped, 2 kept on a run and 88 kept untested make 100. The runs are on Opus 5.6 only; [T-271](T-271-shorten-what-a-session-loads-and-fix-the-rules-sessions-ignore.md) runs all three models before anything ships |
| Nothing seen to be ignored ends as *kept* | met | S1, M4, UR5 and UR8 are changed, and `context`, `check` and `index` have been |
| One list reached the owner, the applied apart from the waiting | met | Step 10. The owner agreed to all but the hook, which stays |
| `check` exits 0 | met | Run at this review |

**What it does not show.** 88 rules were not seen to be ignored, which is weaker than knowing that they help.

**Adopter-visible?** no — the changes it led to are judged in their own tasks.

**Child fix tasks raised**
- none. The work it proposed is [T-270](T-270-keep-the-rule-tests-in-the-repository-so-the-next-model-can-be-checked.md), [T-271](T-271-shorten-what-a-session-loads-and-fix-the-rules-sessions-ignore.md), [T-272](T-272-print-the-whole-task-with-context-so-one-call-is-enough.md), [T-273](T-273-run-check-from-index-and-say-one-line-when-all-is-well.md), [T-274](T-274-let-list-order-tasks-by-due-date-and-by-who-acts.md), [T-275](T-275-let-a-project-mark-a-table-of-task-ids-as-intentional.md), as soft links: this task's outcome is the verdicts

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-22 | → proposed | Raised at the close of a session, for the next one to carry. **The owner's request covers the scan and the refactoring of the open tasks.** It does not cover building what the scan recommends. |
| 2026-12-27 | proposed → specified | The owner answered the open question and three more, all recorded in §1. Their doubt about the rules widened the outcome, and their approval rule replaced the criterion that made every verdict wait. |
| 2026-12-27 | specified → planned | The owner asked for the plan and for nothing after it. Eleven steps. `implement` waits for a request. |
| 2026-12-27 | planned → in_progress | The owner asked for steps 1 to 5 and for no rule tests. All five are in §3. Step 1's bar was missed, so step 6 waits for the owner. |
| 2026-12-28 | none | The owner updated the CLI, which was the condition for step 6, and asked whether the context audit had changed the plugin: it had, and it is not why `context` stopped. Test A ran and missed its bar as counted, 0 against 2. Tests B to D wait for the owner. |
| 2026-12-28 | none | The owner accepted test A's second measure and asked for the remaining 18 runs. Step 6 is done. Verdicts on all 100 rules are in §3 and none is applied. |
| 2026-12-28 | none | The owner set the measure for the verdicts: §1, *What the owner added*. Two criteria follow from it. One named Opus 5.6 alone and now names Opus, Sonnet and Fable; the one on ignored rules is new. |
| 2026-12-28 | none | Steps 7, 8 and 9 done: 66 features and 10 open tasks have a verdict, and three records carry corrected facts. The rule verdicts were revised to the owner's measure. The list went to the owner, step 10. |
| 2026-12-28 | none | The owner agreed to the list except removing the hook. Step 11 done, so all eleven steps are. `review` waits for a request. |
| 2026-12-28 | no change | **Approved for its whole lifecycle, specify through review, by the owner on 2026-12-28**: *Let's implement as many tasks we can before publishing taskmd*. It covers the `review` that was left. |
| 2026-12-28 | in_progress → done | Reviewed. Five of the six tasks it raised are built; [T-271](T-271-shorten-what-a-session-loads-and-fix-the-rules-sessions-ignore.md) and [T-274](T-274-let-list-order-tasks-by-due-date-and-by-who-acts.md) wait for the owner. |
| 2026-12-29 | no change | The 24 runs of step 6 had the personal `CLAUDE.md` of the machine's user, and had to open the project's own ([T-296](T-296-keep-the-owner-s-own-instructions-out-of-the-rule-tests.md)). Both arms had the same, so every comparison stands. |
