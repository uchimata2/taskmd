# pre-release audit

> An [audit](audit.md) of everything a project is about to put in front of people. That document holds, except where a rule
> here says otherwise. These are the rules that matter only at this size.

Somebody asks for one. Never make it a step of the release procedure: it is too dear for every release, and a step
nobody can refuse gets skipped. When it runs, its remedies are in before the release checks begin, because they change what
those judge.

The figures below are from the first audit by these rules: 33 items, 46 findings, 4 of them High.

## 1. Scope is a grade

Nobody knows yet where the problem is, so leave nothing out. Grade each item instead.

| Grade | For | How it is examined |
| :--- | :--- | :--- |
| **Wide** | what people meet first, what is new, what changes fast | against everything you count as a finding |
| **Narrow** | the settled record | one question: does it contradict what is true today? |
| **Instrument only** | what cannot be read whole, or must not be | by measuring or using it, never by reading |

**The third is the one that gets left out.** It brought three of the four High findings. Try damaged and unusual input:
every check worked on the case it was written for, and the worst faults were in cases nobody had thought of.

## 2. Coverage is a partition

Every item in scope ends in one of three states, and the record says which: **examined, with a finding**; **examined and
clean**, with what was checked; **not examined**, with the reason. An item in none of them is a gap, and not a clean item.

If the items can be listed by a command, let one assign them to the cycles, and fail on an item that belongs to none or
to two. A list kept by hand loses items without a word.

## 3. Cycles, and who examines

- **One subject for each cycle**, small enough to read and still judge. Several fit in one session.
- **A cycle ends with its record written**, also one that was cut short.
- **Start where you expect most.** An audit that is stopped early must have been worth it.
- **Nobody audits their own text.** Give it to [a reader who was not involved](uninvolved-reader.md). Two of them brought
  more than half of the findings, some in texts finished hours before.
- **What a reader reports is a claim.** It counts once running the thing shows it, or two passages side by side.
- **Examine again what a remedy changed**, after the last one is in. Remedies bring findings of their own.

## 4. Severity obliges

| Severity | Test | What it requires |
| :--- | :--- | :--- |
| **High** | misleads people, breaks what they rely on, loses work, or a procedure cannot be followed | a task, and no release while it is open |
| **Medium** | costs effort each time somebody meets it, or becomes High at the next change | a task, closed before the release or put off with a recorded reason |
| **Low** | true and small, and nothing depends on it | one task for all of them, or accepted in the record with a reason |

Severity measures what a fault costs people, and not what the repair costs. One wrong character in the first instruction
is High.

**Raise a task for each remedy**, and not for each finding as in an ordinary audit: 15 findings had 6 remedies. The task
names its findings. If most findings are Low, what counts as one was defined too widely. *Any contradiction* let in 31.

## 5. A remedy is a hypothesis

The finding says what is wrong. What to do about it is a guess until somebody tries it, so keep the two apart and let
whoever repairs it measure first. In another project measuring refused four remedies of thirteen. Findings can be wrong
too: in the first audit three of 46 were wrong or half right. So run the proof of a finding again before you repair it.

## 6. Grade it afterwards

Once the remedies exist, write one line for each finding: what was expected, and what happened. Otherwise the next audit
starts from the same wrong expectations. If none was wrong, say how you checked.

## The record

More than about 20 findings bury the umbrella. Then they get a document of their own, which is their only home. The
umbrella keeps the counts and the link, and each finding has an id that is never used again.

Say in the review what the audit could not see: taste, what only a certain person would notice, and what its own remedies
broke.
