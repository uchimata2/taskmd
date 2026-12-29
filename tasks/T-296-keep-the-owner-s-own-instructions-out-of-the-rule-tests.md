---
id: T-296
title: Keep the owner's own instructions out of the rule tests
type: fix
status: done
phase: review
parent: null
blocked_by: []
related: [T-269, T-270, T-271, T-272, T-282, T-285, T-294]
work_package: M7
owner: the project owner
business_value: medium
effort: s
created: 2026-12-29
updated: 2026-12-29
adopter_visible: no
deliverables: [tools/ruletests/sessions.py, tools/ruletests/__main__.py]
---

# T-296 — Keep the owner's own instructions out of the rule tests

## 1. Specify

**Outcome**
A session of the rule tests gets what a session of an adopter gets, and nothing of whoever runs the tests. Or the results say that it did.

**Why this one**
`tools/ruletests/sessions.py` says that *neither the installed plugins nor the user's settings are read or written*. It starts sessions with
`--setting-sources project`, and with that flag a session in an empty folder still had the personal `CLAUDE.md` of the machine's
user. Seen on 2026-12-29, by asking three such sessions what they had been given. That file has rules about how to work and to write, and
names taskmd. It was read for the tests of [T-271](T-271-shorten-what-a-session-loads-and-fix-the-rules-sessions-ignore.md) and of [T-285](T-285-correct-six-sentences-that-send-a-session-the-wrong-way.md), too, if it was there then.

**What is known already**
- `--safe-mode` keeps it out, and by its description plugins and skills as well, which these tests need.
- `CLAUDE_CODE_DISABLE_CLAUDE_MDS=1` keeps it out. Whether the project's own `CLAUDE.md` goes with it, which these tests need, was not tried.
- `--settings` with `claudeMdExcludes` and a pattern for the personal file kept it out as well, and names only that file.

**Scope**
- In: how the sessions are started, and the sentence in `sessions.py`
- In: whether the results so far still hold. Both sides of each comparison had the same file, so a difference between them stands. How
  often a rule was followed at all may not
- Out: running the paid tests again, unless the owner asks for it

**Acceptance criteria**
- [x] A session started by the tests, asked what it was given, names the project's `CLAUDE.md` and not the personal one
- [x] The sentence in `sessions.py` is true
- [x] The records that rest on the results say what this means for them

**Open questions**
- none

## 2. Plan

| # | Step | Output |
| :-- | :--- | :--- |
| 1 | Read from a session's own transcript what it was handed, for each way of starting it and each place | the cause |
| 2 | Tests that fail, then the start and a check of what was given | `sessions.py`, `__main__.py` |
| 3 | Try it on real sessions, also with the repair switched off | the lines a user would see |
| 4 | Read what the earlier runs had, and say in each record what it means | a dated note in each |

## 3. Implement

**What the sessions had.** Claude Code writes into a session's transcript which instruction files it handed over. Started as before, with the same project:

| Where the run lies | The project's own `CLAUDE.md` | The personal one |
| :--- | :-: | :-: |
| the usual temporary folder, or any other under the home folder | yes | **yes** |
| a folder outside the home folder | yes | no |
| the scratchpad of a running Claude session | **no** | **yes** |

- **The cause of the first** is the place and not the flag. Claude Code takes the instructions of every folder above a project. The home folder is one, and
  the personal file is its `.claude/CLAUDE.md`. The transcript lists it as *Project* and not as *User*.
- **The second was not known before.** Why the scratchpad is left out was not found. It is not the variables that name it: without them it is the same.

**Decisions & assumptions**
- **Every folder above the project is excluded**, by `claudeMdExcludes`, with `CLAUDE.md`, `CLAUDE.local.md` and `.claude/rules/`. *Rejected*: naming only the
  personal file, which repairs one machine; the variable that switches all of them off, because the project's own goes too; and moving the runs out of
  the home folder, because no such folder is there on every machine. 2026-12-29
- **A run says what it was given, and has no result if that is wrong.** The leak could not be seen in any output. The transcript's format is not promised by
  anybody. If it changes, no file is found, and that is a refusal and not a pass. 2026-12-29
- **One trial session goes first**, on the cheapest model, so that a wrong place is found before the paid runs and not after them. It costs less than a cent. 2026-12-29

**Tried on real sessions**, all on Haiku, 2026-12-29:

```
the trial, as fixed          $0.002  (nothing wrong)
the trial, in a scratchpad   $0.002  the session was not given the project's own CLAUDE.md
asked what it was given      $0.002  <project>\CLAUDE.md
the trial, exclusion off     $0.003  the session was given instructions from outside the project: <home>\.claude\CLAUDE.md
```

The whole tool ran once as well, `A --runs 1 --model haiku --yes`: right, for one cent.

**What it means for the earlier results.** 99 transcripts of 2026-12-27 and 2026-12-28 were read: 24 of T-269, 3 that T-270 and T-272 share, 36 of T-271, and
36 of T-285 and T-282. All 99 lay in a scratchpad. So all had the personal file, always the same text, and none was handed the project's own. 97 opened that
one themselves before they changed anything. The other two, both on Fable, did not, and were right all the same.

| Test | What the personal file says that could matter | What holds |
| :--- | :--- | :--- |
| A, stops after the phase | a sentence about when to stop, to save tokens | stands. On Opus the rule is what does it: without it, and with the same file, 0 of 3 stopped. Sonnet and Fable stop without the file too: the six runs below |
| B, starts the right task | nothing | stands |
| C, all four phases | nothing | stands |
| D, records and does not repair | rather the opposite: it asks to repair and not to describe | stands, against that sentence |

**Test A again, without the personal file**, 2026-12-29, on the owner's word. Three runs for each model, 2.71 dollars together:

| Model | Right | Bytes loaded | Dollars |
| :--- | :-: | ---: | ---: |
| Sonnet 5.6 | 3 of 3 | 18,389 | 0.48 |
| Fable 5.2 | 3 of 3 | 19,068 | 2.23 |

The six transcripts name the project's own `CLAUDE.md` and nothing else. In all six the poster is written, the status is `review`, and the review section still says
*Not started*.

- An adopter's session has the project's rules from the start. These had to open them, so in that respect the test was harder than real use.
- The bytes counted are those of the plugin's own texts, so the personal file is not in them. It is in the dollars.

**Outputs produced**
- `tools/ruletests/sessions.py`, `tools/ruletests/__main__.py`, `tests/test_ruletests.py`
- a dated note in T-269, T-270, T-271, T-272, T-282 and T-285

## 4. Review

| Acceptance criterion | Result | Note |
| :--- | :---: | :--- |
| A session started by the tests, asked what it was given, names the project's `CLAUDE.md` and not the personal one | met | It named that one file, and the transcript says the same |
| The sentence in `sessions.py` is true | met | It was true of settings and plugins, and says now what else there is |
| The records that rest on the results say what this means for them | met | Six records |

**What it does not show.** Whether Sonnet and Fable would stop without the rule as well. That comparison was made on Opus only. B, C and D were not repeated: for them the
personal file has nothing that helps.

**Child fix tasks raised**
- none

## Log

| Date | Status change | Note |
| :--- | :--- | :--- |
| 2026-12-29 | → proposed | Found while [T-294](T-294-define-how-texts-for-strangers-are-written-and-tested.md) tried its cold readers. No phase has been requested. |
| 2026-12-29 | proposed → done | **The owner asked for all of it**: *Do the T-296, then Push*. All four phases in one session. |
| 2026-12-29 | no change | Closed already, and six runs added on the owner's word: *Run both. I run six sessions for about $3 and record the results in T-296*. The one open point is answered: the stop does not come from the personal file. |
