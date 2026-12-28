# The taskmd Method

How work is tracked, wherever the tasks are kept and whatever the work is. This document names no field and no command,
and does not say where a task is kept. The project's *binding* does, for the tracker it uses.

## 1. Core rules

1. **No work without a task.** The task exists, and says what it is for, before the work starts.
2. **Every task goes through four phases**: specify, plan, implement, review (§2). In a small task each may take a
   line or two.
3. **One home per fact.** What can be derived is never written down as well (§4).
4. **What an audit finds is never fixed where it is found.** If it needs action, it becomes a task (§5).
5. **Done means consistent.** A task is done when its outcome exists, its record is current, and the evidence from
   `implement` is written down. After that, correct what the record says about the **present**. Never rewrite what it
   says about the **past**; add a note instead.

## 2. The lifecycle

| Phase | What happens | It ends when |
| :--- | :--- | :--- |
| [specify](method/specify.md) | Say what the outcome is and how it will be judged | The acceptance criteria are written, and whoever owns the outcome agrees |
| [plan](method/plan.md) | Break the work into steps | Every step names an output that somebody else could look for |
| [implement](method/implement.md) | Do the work, and record decisions as they are taken | **The outcome has been checked by using it, and the evidence is recorded.** Where nobody can use it yet, what was not checked, and why |
| [review](method/review.md) | Judge the outcome against the criteria | Every criterion is met, or a task carries it. §4 says whether this task may then close |

That the planned outputs exist does not end `implement`: a wrong output exists as well. Somebody has to have used the
outcome and written down what happened.

**Phase says where the work is, and status says whether it can move.** One can change without the other. A task that
waits for somebody keeps its phase. A task that has finished a phase stays at that phase until the next one is asked for.

These are the statuses of the default settings. A project with other words uses its own for the same moments.

| What is true | Status |
| :--- | :--- |
| Nothing has begun | `proposed` |
| A phase is running | `in_progress` |
| Specify, plan or implement has ended, and nobody has asked for the next phase | `specified`, `planned` or `review` |
| Review has ended | `done`, or `review` for as long as §4 does not let the task close |
| Nobody will finish it | `cancelled`, with the reason in its record |
| It waits for another task | The link says so. `blocked` may be added to the link, and never stands without one |
| It waits for a person | As it was. The task names the person, and the binding says where |

## 3. Conduct

### 3.1 One phase per request

The project's own instruction file states this rule, because it applies before anybody reads this document.
[`../adopt.md`](../adopt.md) §4 has the text.

### 3.2 Ask what the phase needs, in one turn

What ends a phase (§2) says how much detail is enough. Work out everything that is missing for it and ask once. An
assumption may stand in for an answer if it is recorded as one and the work would survive its being wrong.

### 3.3 Surface what you find

Stated in the project's own instruction file, like 3.1.

## 4. Links between tasks

There are three kinds. The project chooses their names.

| Kind | Shape | Meaning |
| :--- | :--- | :--- |
| **hierarchy** | at most one per task | This task is part of that one, its parent |
| **dependency** | a list | This task cannot be finished until those close |
| **soft** | a list | Worth knowing from both sides. It holds nothing up |

**A task may not close while a child of it is open**: a part of its outcome is still missing. Cancelling closes it too, so
cancel its open children first, or give them another parent.

**Which one to use**

- The other task is part of this one's outcome → hierarchy.
- This work cannot be finished while the other is open → dependency. If a part of it could start now, make that part a
  child of this task. Otherwise it waits with the rest.
- Somebody would decide worse here without knowing about it → soft.
- None of these → no link.

Work often leaves something that is *about* a finished task and not *part* of it: a stronger test, a use that waits
for an outside event. That is a soft link. As a child it would hold a finished task open.

**Store the forward edge; derive the rest.** Write a link once, on the task that is constrained: the child, the
blocked one, or either end of a soft link. The other direction is computed. Writing both ends of a soft link is
allowed. A design that *requires* a fact to be written twice is the wrong design, with one exception: a system that
was tried and refused the single write. Then write it twice, and say beside the second copy what forces it.

## 5. Audit

An audit is a type of task and not a phase. Somebody asks for it. Procedure: [audit](method/audit.md). For everything
a project is about to release: [pre-release audit](method/pre-release-audit.md).

## 6. Where each kind of fact lives

Before you write something down, find its one home: [where facts live](method/where-facts-live.md). Where two seem to
fit, the more durable one holds it and the other points there.

## 7. Load on demand

Read one when you need it, and not before.

| Document | When |
| :--- | :--- |
| the four phase files in §2 | Beginning that phase |
| [audit](method/audit.md), [pre-release audit](method/pre-release-audit.md) | Somebody asked for one |
| [the uninvolved reader](method/uninvolved-reader.md) | The outcome is a document that others have to act on |
| [where facts live](method/where-facts-live.md) | You are not sure where something belongs |
| [rationale](method/rationale.md) | A rule looks wrong, or somebody wants to change one |
