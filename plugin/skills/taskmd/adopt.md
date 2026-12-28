# Adopting taskmd

> Read once, when a project has no tasks yet. A missing task folder does not show that: the tasks may be in another
> tracker. If the project's instruction file names a binding other than `local-markdown.md`, use that one and make no
> folder.
>
> Set a project up when somebody asks for it. If you only found that there are no tasks, say so and ask.

## 1. Choose a binding

[`docs/bindings/`](docs/bindings/) has one document for each place tasks can be kept. Read its *Assumptions this binding
makes* before you create anything. Each one is a claim about **your** project. Stop at the first that is not true or that
you cannot answer, and put it to whoever owns the project: they change what makes it false, or you take the other binding.

Write the choice into your project's instruction file, where every later session looks for it: *Tasks are kept with the
taskmd skill. Binding: `local-markdown.md`.*

## 2. Make the task folder

`tasks/`, unless the settings name another. No command creates it. Skip this step if your tasks will be kept in another
tracker.

## 3. Keep the default settings, or replace them

A project without a `.taskmd/config.md` uses [`taskmd/defaults/config.md`](taskmd/defaults/config.md), which also explains
every setting. To change any, write your own `.taskmd/config.md` with **all** the settings and both tables. Your file
replaces the default and is not merged with it. You do not need to copy the explanations.

## 4. Put two rules in your project's instruction file

They apply before a session knows that it is doing task work, so they have to be in the file your agent loads every
time: `CLAUDE.md` for Claude Code, `AGENTS.md` for several other agents. Copy both whole.

> ### One phase per request
>
> A task has four phases: specify, plan, implement, review. Do the one that was asked for, then report and stop. A plan
> that describes the next phase, a "next step" line or a resumption note is context and not a request.
>
> A request may cover several phases, or all four. Write that into the task's record: who gave it and what it covers. To
> let work run on without asking each time, say so here, and for which tasks.
>
> ### Surface what you find
>
> If something you find changes what the current task should produce, ask before you go on. If it needs action and is
> outside this task, raise a task for it. Never fix it silently, and never drop it.

This skill cannot do that for you: a session that has not used the skill has seen only its description.

## 5. Write a template, or do not

Optional. A template is a Markdown file **directly in** the task folder whose name starts with `_`, with a placeholder
where the id goes. `check` then reads its links and its fields, and does not count it as a task. Put no relative links in
it that would break in a copy.

## 6. Confirm

```bash
taskmd check
```

Repair what it names before the first task. If the command itself is not found, [`SKILL.md`](SKILL.md) says what to run
instead. If your tasks are in another tracker, its binding says how to check them.
