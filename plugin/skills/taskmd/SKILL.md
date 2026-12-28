---
name: taskmd
description: Work with tasks kept as Markdown files — one per task, plus a generated index, real dependency links and a validator — for any kind of work, not only software. Use in a project that tracks tasks this way (a folder of Markdown task files, or a .taskmd config) when asked what to work on next, or to start, specify, plan, implement, review, audit or close a task. Also whenever the user says taskmd.
---

# taskmd

Each task is one Markdown file. taskmd works out the rest: the index, both ends of every link, what is
blocked and what comes next.

```bash
taskmd list --open --limit 1    # the task to work on next; without --limit, all of them in order
taskmd context <id>             # one task whole: its links in both directions, then its file
taskmd index                    # after every write to a task: rebuilds the index, reports what is wrong
taskmd check                    # the same report, and writes nothing
```

Ask these before opening task files. A file names what blocks its task. It does not say whether that is still open, or
what the task itself holds up.
A task that waits for a person is in the list too, and `--without waiting_on` leaves it out.
`taskmd list --help` names the filters. The commands work from any folder of the project; `--root <path>` is only for
another one.

**If `taskmd` is not found**, use the launcher beside this file: `sh <this folder>/taskmd.sh <command>`, or
`powershell -NoProfile -ExecutionPolicy Bypass -File <this folder>\taskmd.ps1 <command>` on Windows.

## What to read, and when

| Read | When |
| :--- | :--- |
| [`docs/METHOD.md`](docs/METHOD.md) | Before you change a task: the four phases, the links, and what closing takes |
| one file in [`docs/method/`](docs/method/) | When you begin the phase it is named after |
| the project's binding, one file in [`docs/bindings/`](docs/bindings/) | When you begin any phase: how a task is created, changed and closed where this project keeps its tasks. The project's instruction file says which one. If it does not, a project with a task folder uses `local-markdown.md`. Also when a command says `No taskmd project here`, or that the task folder is missing: the tasks may have moved to another tracker. Its binding then replaces the commands above |
| [`adopt.md`](adopt.md) | The project has no tasks yet |
| [`docs/HANDOFF.md`](docs/HANDOFF.md) | Setting up the handoff skill for this project |

Field names and allowed values are the project's settings: `.taskmd/config.md`, or
[`taskmd/defaults/config.md`](taskmd/defaults/config.md) if it has none. `index` and `check` name every value that is
not allowed. Do not copy the settings into a task.
